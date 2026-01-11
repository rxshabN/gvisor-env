import asyncio
import logging
import os
import subprocess
import shutil
from pathlib import Path
from typing import Any

try:
    from .manual_dinit import ServiceLoader, SimpleDinit
except ImportError:
    ServiceLoader = None
    SimpleDinit = None

logger = logging.getLogger(__name__)

def subprocess_run(cmd, cwd=None, check=True, shell=False):
    """Helper to run shell commands with logging."""
    try:
        result = subprocess.run(
            cmd, cwd=cwd, check=check, capture_output=True, text=True, shell=shell
        )
        return result
    except subprocess.CalledProcessError as e:
        logger.error(f"Command failed: {cmd}\nStderr: {e.stderr}\nStdout: {e.stdout}")
        raise e

async def start_dinit():
    """
    Starts background services (GUI, etc) if configured.
    """
    dinit_dir = Path("/etc/dinit.d")
    
    if not dinit_dir.exists():
        logger.info("/etc/dinit.d not found. Skipping service startup.")
        return

    if ServiceLoader is None:
        logger.warning("manual_dinit module not found. Skipping services.")
        return

    logger.info("Starting dinit services...")
    loader = ServiceLoader(dinit_dir)
    services = loader.load_all()
    if services:
        engine = SimpleDinit(services)
        engine.start("boot")
    else:
        logger.info("No services found to start.")

def setup_codebase(base: str, test: str, golden: str):
    repo_path = os.environ.get("REPO_PATH", "/home/ubuntu/repo")
    secure_git = os.environ.get("SECURE_GIT_DIR", "/evaluation/secure_git/repo.git")
    
    logger.info("=" * 50)
    logger.info(f"SETTING UP GO TASK (Baked Image Strategy)")
    logger.info(f"   Image State: {base[:8]} (Pre-Built)")
    logger.info("=" * 50)
    
    try:
        # 1. SKIP REPO WIPE
        # The repo is already there, populated, and built. Do not delete it.

        # 2. Inject Golden Tests
        # We overlay the tests from the golden commit onto the existing repo
        if golden:
            logger.info(f"Injecting tests from golden commit {golden[:8]}...")
            test_archive_cmd = (
                f"git --git-dir={secure_git} archive {golden} -- test/ 2>/dev/null | "
                f"tar -x -C {repo_path} 2>/dev/null || true"
            )
            subprocess_run(test_archive_cmd, shell=True)

        # 3. Initialize Git for the Agent
        # The agent expects a git repo to work with (e.g. for creating patches)
        logger.info("Initializing git environment for agent...")
        if not os.path.exists(os.path.join(repo_path, ".git")):
            subprocess_run(["git", "init"], cwd=repo_path)
            subprocess_run(["git", "add", "."], cwd=repo_path)
            subprocess_run(
                ["git", "commit", "-m", "Initial state (Pre-built image)"],
                cwd=repo_path
            )
        
        subprocess_run(["chown", "-R", "ubuntu:ubuntu", repo_path])

        logger.info("=" * 50)
        logger.info("SETUP COMPLETE (Instant Start)")
        
    except Exception as e:
        logger.error(f"Setup failed: {e}")
        raise

async def default_setup(template: dict[str, Any]) -> None:
    logger.info("=== ENVIRONMENT SETUP ===")
    logger.info(f"Task: {template.get('id', 'unknown')}")

    await start_dinit()

    await asyncio.to_thread(
        setup_codebase,
        base=template["base"],
        test=template["test"],
        golden=template["golden"],
    )
    
    logger.info("Environment ready for agent.")