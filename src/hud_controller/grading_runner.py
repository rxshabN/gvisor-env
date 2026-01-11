#!/usr/bin/env python3

import logging
import os
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
import time
import re

logger = logging.getLogger(__name__)

# Maximum characters to return in the JUnit XML payload to avoid 413 errors
MAX_XML_OUTPUT_CHARS = 100_000  # 100KB limit for LLM context

class GradingRunner:
    """Handles the grading workflow for gVisor (Go/Bazel) tasks."""

    def __init__(
        self,
        base: str,
        test: str,
        golden: str,
        test_files: list[str] | None = None,
        test_targets: list[str] | None = None,
        test_patch_path: str = "/home/ubuntu/test.patch",
        golden_patch_path: str = "/home/ubuntu/golden.patch",
        only_server: bool = False,
        playwright_test_files: list[str] | None = None,
        mocha_test_files: list[str] | None = None,
    ):
        self.use_base = base
        self.use_test = test
        self.use_golden = golden
        self.test_patch_path = test_patch_path
        self.golden_patch_path = golden_patch_path
        self.test_files = test_files or []
        self.test_targets = test_targets or []
        
        self.repo_path = os.environ.get("REPO_PATH", "/home/ubuntu/repo")
        self.build_dir = Path(self.repo_path)
        self.secure_git = os.environ.get("SECURE_GIT_DIR", "/evaluation/secure_git/repo.git")

    def _reset_test_files(self):
        """Anti-cheat: Reset test files from golden commit."""
        if not self.use_golden:
            return
        logger.info("Anti-cheat: Resetting test files...")
        try:
            # Reset test directories
            for test_dir in ["test/", "pkg/"]:
                cmd = f"git --git-dir={self.secure_git} archive {self.use_golden} -- {test_dir} 2>/dev/null | tar -x -C {self.repo_path} 2>/dev/null || true"
                subprocess.run(cmd, shell=True, capture_output=True)
            logger.info("Test files reset successfully")
        except subprocess.CalledProcessError as e:
            logger.warning(f"Could not reset test files: {e}")

    def _files_to_bazel_targets(self) -> list[str]:
        """Convert file paths to Bazel test targets."""
        if self.test_targets:
            return self.test_targets
            
        if not self.test_files:
            return ["//pkg/..."]
        
        targets = set()
        for filepath in self.test_files:
            # Handle Go and C++ source/test files
            if filepath.endswith(('.go', '.cc', '.h', '.s')):
                directory = os.path.dirname(filepath)
                if directory:
                    if directory.startswith("./"):
                        directory = directory[2:]
                    
                    # --- FIX: Redirect syscall binary paths to the actual test wrapper ---
                    if directory.startswith("test/syscalls/linux"):
                        # The runnable tests are in the parent directory
                        targets.add("//test/syscalls:all")
                    else:
                        # Standard logic for other packages
                        targets.add(f"//{directory}:all") 
                        targets.add(f"//{directory}/...")
        
        return sorted(list(targets)) if targets else ["//pkg/..."]

    def _run_tests(self) -> tuple[str, float, float]:
        """Run Bazel tests and collect results."""
        start_time = time.time()
        
        targets = self._files_to_bazel_targets()
        logger.info(f"Testing Bazel targets: {targets}")
        
        xml_output_dir = Path(self.repo_path) / "test-results"
        xml_output_dir.mkdir(exist_ok=True)
        
        cmd = [
            "bazel", 
            "test",
            "--test_output=errors",
            "--test_summary=detailed",
            "--keep_going",
            "--nocache_test_results",
            "--nokeep_state_after_build",
            "--test_verbose_timeout_warnings",
            "--nobuild_runfile_links",
            "--color=no",
            "--curses=no",
        ] + targets
        
        logger.info(f"Running: {' '.join(cmd)}")
        
        result = subprocess.run(
            cmd,
            cwd=str(self.repo_path),
            capture_output=True,
            text=True,
        )
        
        if result.stdout:
            logger.info(f"--- Bazel stdout (last 100 lines) ---")
            logger.info(result.stdout[-5000:])
        if result.stderr:
            logger.warning(f"--- Bazel stderr (last 100 lines) ---")
            logger.warning(result.stderr[-5000:])
        
        duration = time.time() - start_time
        
        score, junit_xml = self._parse_bazel_output(result.stdout, result.stderr, result.returncode)
        
        return junit_xml, duration, score

    def _parse_bazel_output(self, stdout: str, stderr: str, returncode: int) -> tuple[float, str]:
        """Parse Bazel test output to extract pass/fail counts."""
        
        combined = stdout + "\n" + stderr
        
        # Robust regex for finding test target status
        # Example: //pkg/sentry/vfs:file_description_test   PASSED in 0.4s
        test_regex = r'(\/\/[a-zA-Z0-9_\-\/\.:]+)\s+(PASSED|FAILED|TIMEOUT|ERROR)'
        
        matches = re.findall(test_regex, combined)
        
        passed_tests = set()
        failed_tests = set()
        
        for target, status in matches:
            if status == "PASSED":
                passed_tests.add(target)
            else:
                failed_tests.add(target)
        
        passed = len(passed_tests)
        failed = len(failed_tests)
        total = passed + failed
        
        if total == 0:
            if returncode == 0:
                score = 1.0
            else:
                score = 0.0
        else:
            score = passed / total
        
        logger.info(f"Bazel Test Analysis: {passed} Passed, {failed} Failed. Score: {score}")
        
        junit_xml = self._generate_junit_from_bazel(combined, passed, failed, failed_tests)
        
        return score, junit_xml

    def _generate_junit_from_bazel(self, output: str, passed: int, failed: int, failed_targets: set) -> str:
        """Generate optimized JUnit XML from Bazel output. Only details failures."""
        
        test_cases = []
        
        # Only create detailed entries for FAILED tests to save space
        for match in re.finditer(r'(//[^\s]+)\s+(FAILED|TIMEOUT|ERROR)\s+in\s+([\d.]+)s', output):
            target, status, duration = match.groups()
            
            # Try to capture the error log for this target if available in output
            error_log = "Check logs for details."
            log_match = re.search(fr'FAIL: {re.escape(target)} \(see (.*?)\)', output)
            if log_match:
                log_file = log_match.group(1)
                error_log = f"Log file: {log_file}"

            test_cases.append(f'''    <testcase classname="{target}" name="test" time="{duration}">
      <failure type="{status}">{error_log}</failure>
    </testcase>''')
        
        # Add a summary test case for all passing tests
        if passed > 0:
            test_cases.append(f'''    <testcase classname="global" name="{passed}_tests_passed" time="0.0"/>''')

        total = passed + failed
        
        xml_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<testsuites>
  <testsuite name="bazel_tests" tests="{total}" failures="{failed}" errors="0" skipped="0">
{chr(10).join(test_cases)}
  </testsuite>
</testsuites>'''

        # HARD LIMIT: Truncate if still too large (though unlikely with this optimization)
        if len(xml_content) > MAX_XML_OUTPUT_CHARS:
            xml_content = xml_content[:MAX_XML_OUTPUT_CHARS] + "\n... [TRUNCATED] ..."

        return xml_content

    # Removed _try_collect_bazel_xml because it recursively cat's all XML files
    # which causes the 50MB payload issue. The summary XML generated above is sufficient.

    def run_grading(self) -> tuple[float, dict]:
        """Run the complete grading workflow."""
        total_start = time.time()
        logger.info("=" * 60)
        logger.info("GRADING STARTED (gVisor/Bazel)")
        logger.info("=" * 60)

        try:
            # Anti-cheat: reset test files
            self._reset_test_files()

            # Apply test patch if exists
            if os.path.exists(self.test_patch_path):
                subprocess.run(
                    ["git", "apply", "--allow-empty"],
                    cwd=self.repo_path,
                    input=open(self.test_patch_path, 'rb').read(),
                    check=False
                )

            # Run tests
            junit_xml, test_duration, score = self._run_tests()
            
            total_duration = time.time() - total_start
            
            logger.info("=" * 60)
            logger.info(f"GRADING COMPLETE")
            logger.info(f"   Score: {score:.4f}")
            logger.info(f"   Duration: {total_duration:.1f}s")
            logger.info("=" * 60)

            return score, {
                "junit": junit_xml,
                "test_duration": test_duration,
                "total_duration": total_duration
            }
            
        except subprocess.TimeoutExpired:
            total_duration = time.time() - total_start
            logger.error("Bazel tests timed out")
            return 0.0, {
                "error": "Tests timed out after 600 seconds",
                "total_duration": total_duration
            }
        except Exception as e:
            total_duration = time.time() - total_start
            logger.exception(f"Grading failed: {e}")
            return 0.0, {
                "error": str(e),
                "total_duration": total_duration
            }