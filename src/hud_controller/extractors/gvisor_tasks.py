import logging
from hud_controller.spec import EnvironmentState, Grade, problem
from hud_controller.graders import AgentPatchGrader

logger = logging.getLogger(__name__)

# AUTOMATICALLY GENERATED TASK FILE

@problem(
    id="gvisor-issue-11925",
    description="""
Task: st_nlinks semantics broken
Type: Bug (Difficulty: 1/5)

Bug Description:
st_nlinks semantics is broken when running under gvisor (Issue #11925). nlinks always returns 2.

Files to Modify:
  - pkg/sentry/fsimpl/overlay/overlay.go\n  - test/syscalls/linux/stat.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="1",
    task_type="coding",
    review_level="no-review",
    base="7da12540e1b5deb4d755c91b2d0f390809b3a400",
    test="3b6e02d2631666d2c81240fe2452b4fc3e3997ec",
    golden="3b6e02d2631666d2c81240fe2452b4fc3e3997ec",
)
def gvisor_issue_11925(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="7da12540e1b5deb4d755c91b2d0f390809b3a400",
            test="3b6e02d2631666d2c81240fe2452b4fc3e3997ec",
            golden="3b6e02d2631666d2c81240fe2452b4fc3e3997ec",
            jest_test_files=["pkg/sentry/fsimpl/overlay/overlay.go", "test/syscalls/linux/stat.cc"],
        )
    ])

@problem(
    id="gvisor-o-async-panic",
    description="""
Task: Panic in vfs.FileDescription.Decref
Type: Bug (Difficulty: 3/5)

Bug Description:
When O_ASYNC is enabled on a file FD and the FD is closed, the gVisor sentry panics in vfs.FileDescription.Decref() => EventUnregister().

Files to Modify:
  - pkg/sentry/vfs/file_description.go\n  - test/syscalls/linux/fcntl.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="3",
    task_type="coding",
    review_level="no-review",
    base="d693cf4637f2127cb69c8fcb516f935a97433807",
    test="8a89a2fab4a2edff85a36edc673e08887d84e57c",
    golden="8a89a2fab4a2edff85a36edc673e08887d84e57c",
)
def gvisor_o_async_panic(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d693cf4637f2127cb69c8fcb516f935a97433807",
            test="8a89a2fab4a2edff85a36edc673e08887d84e57c",
            golden="8a89a2fab4a2edff85a36edc673e08887d84e57c",
            jest_test_files=["pkg/sentry/vfs/file_description.go", "test/syscalls/linux/fcntl.cc"],
        )
    ])

@problem(
    id="gvisor-procfs-inode",
    description="""
Task: Procfs root inode incorrect
Type: Bug (Difficulty: 2/5)

Bug Description:
The root directory of a procfs mountpoint is expected to have inode number 1. However, in gVisor, it does not.

Files to Modify:
  - pkg/sentry/fsimpl/proc/tasks.go\n  - test/syscalls/linux/proc.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="2",
    task_type="coding",
    review_level="no-review",
    base="b602afb7647546148cab820775aba3b57e767213",
    test="86abc85f37d555409273b38ca67dd47afe093857",
    golden="86abc85f37d555409273b38ca67dd47afe093857",
)
def gvisor_procfs_inode(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="b602afb7647546148cab820775aba3b57e767213",
            test="86abc85f37d555409273b38ca67dd47afe093857",
            golden="86abc85f37d555409273b38ca67dd47afe093857",
            jest_test_files=["pkg/sentry/fsimpl/proc/tasks.go", "test/syscalls/linux/proc.cc"],
        )
    ])

@problem(
    id="gvisor-pr-set-vma",
    description="""
Task: Implement prctl(PR_SET_VMA)
Type: Feature (Difficulty: 5/5)

Bug Description:
Memory Manager: implement prctl(PR_SET_VMA, PR_SET_VMA_ANON_NAME) syscall in gVisor.

Files to Modify:
  - pkg/abi/linux/prctl.go\n  - pkg/sentry/fsimpl/tmpfs/regular_file.go\n  - pkg/sentry/memmap/memmap.go\n  - pkg/sentry/mm/mm.go\n  - pkg/sentry/mm/procfs.go\n  - pkg/sentry/mm/syscalls.go\n  - pkg/sentry/mm/vma.go\n  - pkg/sentry/platform/systrap/usertrap/usertrap_amd64.go\n  - pkg/sentry/syscalls/linux/sys_mmap.go\n  - pkg/sentry/syscalls/linux/sys_prctl.go\n  - test/syscalls/linux/proc.cc\n  - test/util/BUILD\n  - test/util/proc_util.cc\n  - test/util/proc_util.h

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="5",
    task_type="coding",
    review_level="no-review",
    base="0659b6035a8483055220eedb1a2c30780dbae1e2",
    test="cf5841ba663961fad8a55b3692da36e7cd1a4f2c",
    golden="cf5841ba663961fad8a55b3692da36e7cd1a4f2c",
)
def gvisor_pr_set_vma(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="0659b6035a8483055220eedb1a2c30780dbae1e2",
            test="cf5841ba663961fad8a55b3692da36e7cd1a4f2c",
            golden="cf5841ba663961fad8a55b3692da36e7cd1a4f2c",
            jest_test_files=["pkg/abi/linux/prctl.go", "pkg/sentry/fsimpl/tmpfs/regular_file.go", "pkg/sentry/memmap/memmap.go", "pkg/sentry/mm/mm.go", "pkg/sentry/mm/procfs.go", "pkg/sentry/mm/syscalls.go", "pkg/sentry/mm/vma.go", "pkg/sentry/platform/systrap/usertrap/usertrap_amd64.go", "pkg/sentry/syscalls/linux/sys_mmap.go", "pkg/sentry/syscalls/linux/sys_prctl.go", "test/syscalls/linux/proc.cc", "test/util/BUILD", "test/util/proc_util.cc", "test/util/proc_util.h"],
        )
    ])

@problem(
    id="gvisor-rlimit-cpu-timers",
    description="""
Task: RLIMIT_CPU timers not initialized
Type: Bug (Difficulty: 4/5)

Bug Description:
RLIMIT_CPU timers are not initialized in new ThreadGroups (fork), causing unenforced limits.

Files to Modify:
  - pkg/sentry/kernel/task_acct.go\n  - pkg/sentry/kernel/thread_group.go\n  - test/syscalls/linux/timers.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="4",
    task_type="coding",
    review_level="no-review",
    base="45b346e8fd424c9219fd67a0c992d08ddfb56263",
    test="94aa652d102731bcf6555f1a82d8a95d9656dfaa",
    golden="94aa652d102731bcf6555f1a82d8a95d9656dfaa",
)
def gvisor_rlimit_cpu_timers(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="45b346e8fd424c9219fd67a0c992d08ddfb56263",
            test="94aa652d102731bcf6555f1a82d8a95d9656dfaa",
            golden="94aa652d102731bcf6555f1a82d8a95d9656dfaa",
            jest_test_files=["pkg/sentry/kernel/task_acct.go", "pkg/sentry/kernel/thread_group.go", "test/syscalls/linux/timers.cc"],
        )
    ])

@problem(
    id="gvisor-fuse-write-validation",
    description="""
Task: FUSE write length validation
Type: Bug (Difficulty: 2/5)

Bug Description:
FUSE device write validation is missing length checks. DeviceFD.Write does not sufficiently validate the length of incoming data.

Files to Modify:
  - pkg/sentry/fsimpl/fuse/dev.go\n  - test/syscalls/linux/fuse.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="2",
    task_type="coding",
    review_level="no-review",
    base="b1d7ceafb1d39159c3247c404225d6c3f72e20cf",
    test="474878635025df289b63e488b6c6b7e1513cc9c1",
    golden="474878635025df289b63e488b6c6b7e1513cc9c1",
)
def gvisor_fuse_write_validation(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="b1d7ceafb1d39159c3247c404225d6c3f72e20cf",
            test="474878635025df289b63e488b6c6b7e1513cc9c1",
            golden="474878635025df289b63e488b6c6b7e1513cc9c1",
            jest_test_files=["pkg/sentry/fsimpl/fuse/dev.go", "test/syscalls/linux/fuse.cc"],
        )
    ])

@problem(
    id="gvisor-issue-10205",
    description="""
Task: PyTorch CPU utilization issue
Type: Bug (Difficulty: 5/5)

Bug Description:
PyTorch CPU doesn't take advantage of all cores unless set_num_threads is called. Missing procfs topology fields.

Files to Modify:
  - pkg/cpuid/cpuid_amd64.go\n  - pkg/cpuid/cpuid_arm64.go\n  - pkg/sentry/fsimpl/proc/tasks.go\n  - test/syscalls/linux/proc.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="5",
    task_type="coding",
    review_level="no-review",
    base="eb0505cdf1e38b16dcf0e66ead91a5140abb9819",
    test="f84a0134072cfd50496a98b125f7290484a8f51c",
    golden="f84a0134072cfd50496a98b125f7290484a8f51c",
)
def gvisor_issue_10205(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="eb0505cdf1e38b16dcf0e66ead91a5140abb9819",
            test="f84a0134072cfd50496a98b125f7290484a8f51c",
            golden="f84a0134072cfd50496a98b125f7290484a8f51c",
            jest_test_files=["pkg/cpuid/cpuid_amd64.go", "pkg/cpuid/cpuid_arm64.go", "pkg/sentry/fsimpl/proc/tasks.go", "test/syscalls/linux/proc.cc"],
        )
    ])

@problem(
    id="gvisor-issue-10046",
    description="""
Task: Regression in grep > /dev/null
Type: Bug (Difficulty: 3/5)

Bug Description:
Regression in handling of 'grep > /dev/null'. The respective call seems to never return at all and just hang.

Files to Modify:
  - pkg/sentry/kernel/pipe/pipe.go\n  - pkg/sentry/kernel/pipe/pipe_util.go\n  - pkg/sentry/kernel/pipe/vfs.go\n  - test/syscalls/linux/splice.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="3",
    task_type="coding",
    review_level="no-review",
    base="fa0adadccb9c585282e3b8a00ddb6047ac15366b",
    test="da3eb80271d6f23ac4830fefd200c809936e4639",
    golden="da3eb80271d6f23ac4830fefd200c809936e4639",
)
def gvisor_issue_10046(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="fa0adadccb9c585282e3b8a00ddb6047ac15366b",
            test="da3eb80271d6f23ac4830fefd200c809936e4639",
            golden="da3eb80271d6f23ac4830fefd200c809936e4639",
            jest_test_files=["pkg/sentry/kernel/pipe/pipe.go", "pkg/sentry/kernel/pipe/pipe_util.go", "pkg/sentry/kernel/pipe/vfs.go", "test/syscalls/linux/splice.cc"],
        )
    ])

@problem(
    id="gvisor-process-vm-readv",
    description="""
Task: process_vm_readv incorrect TGL requirement
Type: Bug (Difficulty: 4/5)

Bug Description:
process_vm_readv/writev syscalls incorrectly require thread group leader and fail on exiting threads.

Files to Modify:
  - pkg/sentry/syscalls/linux/sys_process_vm.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/process_vm_read_write.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="4",
    task_type="coding",
    review_level="no-review",
    base="91c0286ce3a065fde43ab21cdcb666a633dbed30",
    test="d307bff77a59a639d4236bb706c492a82ac7f7c9",
    golden="d307bff77a59a639d4236bb706c492a82ac7f7c9",
)
def gvisor_process_vm_readv(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="91c0286ce3a065fde43ab21cdcb666a633dbed30",
            test="d307bff77a59a639d4236bb706c492a82ac7f7c9",
            golden="d307bff77a59a639d4236bb706c492a82ac7f7c9",
            jest_test_files=["pkg/sentry/syscalls/linux/sys_process_vm.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/process_vm_read_write.cc"],
        )
    ])

@problem(
    id="gvisor-issue-9932",
    description="""
Task: Corrupt data in io.Copy
Type: Bug (Difficulty: 4/5)

Bug Description:
Corrupt data when transferring data using io.Copy in a Golang program. Caused by splice logic issues.

Files to Modify:
  - pkg/sentry/fsimpl/fuse/dev.go\n  - pkg/sentry/kernel/pipe/BUILD\n  - pkg/sentry/kernel/pipe/vfs.go\n  - test/syscalls/linux/socket_ip_tcp_generic.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="4",
    task_type="coding",
    review_level="no-review",
    base="e91eb3cf2b8c27521c949bd88b509468351ae109",
    test="94f3d8a792d16db42df7b3e4bea2a451ad86dd0c",
    golden="94f3d8a792d16db42df7b3e4bea2a451ad86dd0c",
)
def gvisor_issue_9932(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="e91eb3cf2b8c27521c949bd88b509468351ae109",
            test="94f3d8a792d16db42df7b3e4bea2a451ad86dd0c",
            golden="94f3d8a792d16db42df7b3e4bea2a451ad86dd0c",
            jest_test_files=["pkg/sentry/fsimpl/fuse/dev.go", "pkg/sentry/kernel/pipe/BUILD", "pkg/sentry/kernel/pipe/vfs.go", "test/syscalls/linux/socket_ip_tcp_generic.cc"],
        )
    ])

@problem(
    id="gvisor-uds-epollet-mismatch",
    description="""
Task: Unix Domain Socket Event Notification Mismatch with Linux (EPOLLET)
Type: Bug (Difficulty: 3/5)

Bug Description:
The current gVisor implementation of Unix domain socket notifications does not accurately replicate Linux's behavior, particularly regarding Edge-Triggered (EPOLLET) mode.

In gVisor, notifications for readability are only triggered when the receive queue transitions from empty to non-empty. Similarly, writability notifications are only triggered when the send buffer transitions from full to non-full.

While the epoll documentation suggests that EPOLLET should only notify on state transitions (e.g., "not-readable to readable"), the Linux kernel's implementation for Unix domain sockets is more aggressive. In Linux, a readability notification is triggered on every successful send to a Unix socket, regardless of whether the queue was already non-empty. Popular applications like nginx rely on this specific Linux behavior; nginx may not read until EAGAIN or a short read, expecting subsequent incoming data to trigger another notification even if data was already present in the buffer.

In Linux (net/unix/af_unix.c), unix_stream_sendmsg calls sk_data_ready on the receiving socket for every message sent. This ensures that an epoll instance waiting on the receiver's file descriptor is notified of every incoming packet, even if the socket was already in a readable state.

Expected Behavior
- Readability: Every Enqueue operation on a Unix domain socket queue should signal that data is ready, rather than only signaling when the queue transitions from empty to non-empty.
- Writability: A Dequeue operation should signal writability as long as the buffer is currently writable, ensuring that the sender is notified they can continue writing.

Files to Modify:
  - pkg/sentry/socket/unix/transport/queue.go

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="3",
    task_type="coding",
    review_level="no-review",
    base="5998060243fb4d8265a71a959b70a57e1caa3338",
    test="aa8e121e8d3441e1356cfee11910648bc95cc61a",
    golden="a9bdef23522b5a2ff2a7ec07c3e0573885b46ecb",
)
def gvisor_uds_epollet_mismatch(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="5998060243fb4d8265a71a959b70a57e1caa3338",
            test="aa8e121e8d3441e1356cfee11910648bc95cc61a",
            golden="a9bdef23522b5a2ff2a7ec07c3e0573885b46ecb",
            jest_test_files=["pkg/sentry/socket/unix/transport/queue.go"],
        )
    ])

@problem(
    id="gvisor-grep-dev-null-fail",
    description="""
Task: grep to /dev/null randomly fails #9736
Type: Bug (Difficulty: 3/5)

Bug Description:
In an image based on the Heroku PHP CNB there's a check that runs httpd -t -D DUMP_MODULES | grep 'proxy_fcgi_module' > /dev/null to find out if a necessary module is loaded. That check randomly fails at runtime even though the module is there.
Upon investigation, we found a remark on that specific incantation of grep not working in the compatibility docs. After doing some triaging, it seems like VFS2 is the culprit here. We're updating from an old version and have still ben using --vfs2=false in that old version. The issue doesn't exist there. When enabling --vfs2=true the old version produces the same behavior of failing.
The remark on grep not working in this scenario has been present since 2019. Is there a fundamental reason for why this can't work in gVisor? It feels like piping into grep to look for something and then not writing that to the output is a common enough pattern that's worth supporting.

Files to Modify:
  - g3doc/user_guide/compatibility.md\n  - pkg/sentry/kernel/pipe/vfs.go\n  - test/syscalls/linux/splice.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="3",
    task_type="coding",
    review_level="no-review",
    base="88d35cd8f13a335dfcca628b080ee01d15594403",
    test="704543b8f338ad2a18a3ec5c89918f1016ad8b7c",
    golden="704543b8f338ad2a18a3ec5c89918f1016ad8b7c",
)
def gvisor_grep_dev_null_fail(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="88d35cd8f13a335dfcca628b080ee01d15594403",
            test="704543b8f338ad2a18a3ec5c89918f1016ad8b7c",
            golden="704543b8f338ad2a18a3ec5c89918f1016ad8b7c",
            jest_test_files=["g3doc/user_guide/compatibility.md", "pkg/sentry/kernel/pipe/vfs.go", "test/syscalls/linux/splice.cc"],
        )
    ])

@problem(
    id="gvisor-faccessat-vfs2-ro",
    description="""
Task: faccessat fails to check mount writability in VFS2
Type: Bug (Difficulty: 1/5)

Bug Description:
In the gVisor VFS2 implementation, the access family of system calls (faccessat, faccessat2, access) only verifies inode-level permissions. It does not check whether the underlying mount is marked as read-only.

While a user might have the correct file-level permissions to write to a file, if that file resides on a read-only mount, any operation requesting write access (W_OK) should return EROFS (Read-only file system). Currently, gVisor's VFS2 implementations for several file systems�including gofer, tmpfs, kernfs, and overlay�permit W_OK checks on read-only mounts, which is inconsistent with Linux behavior.

In the Linux kernel, fs/open.c:do_faccessat() performs a check against the mount's flags. Even if the file's mode allows writing, the kernel returns EROFS if the mount is read-only. Linux does provide an exemption for "special" files (sockets, FIFOs, and device nodes) because "writing" to them typically refers to the underlying communication channel rather than the filesystem data itself; however, gVisor's existing open and VFS1 paths do not currently implement this exemption, so the VFS2 access implementation should remain consistent with gVisor's current behavior by enforcing the check globally.

Expected Behavior: When calling faccessat (or related calls) with the W_OK flag:
- The system should first check standard inode/credential permissions.
- If permissions pass but W_OK is requested, the system must check if the mount (rp.Mount()) is read-only.
- If the mount is read-only, the syscall must return EROFS.

Files to Modify:
  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/overlay/filesystem.go\n  - pkg/sentry/fsimpl/tmpfs/filesystem.go\n  - test/syscalls/linux/mount.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="1",
    task_type="coding",
    review_level="no-review",
    base="47fbf57a832139af24d3caa485ec531ad33a23b1",
    test="fa8f71f2ec5a5c701ac498b027915d39d8a0147f",
    golden="fa8f71f2ec5a5c701ac498b027915d39d8a0147f",
)
def gvisor_faccessat_vfs2_ro(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="47fbf57a832139af24d3caa485ec531ad33a23b1",
            test="fa8f71f2ec5a5c701ac498b027915d39d8a0147f",
            golden="fa8f71f2ec5a5c701ac498b027915d39d8a0147f",
            jest_test_files=["pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/overlay/filesystem.go", "pkg/sentry/fsimpl/tmpfs/filesystem.go", "test/syscalls/linux/mount.cc"],
        )
    ])

@problem(
    id="gvisor-epoll-deadlock-readiness",
    description="""
Task: Deadlock in Epoll Due to Lock Inversion with FileDescription.Readiness()
Type: Bug (Difficulty: 4/5)

Bug Description:
A deadlock was identified in the gVisor epoll implementation (both VFS1 and VFS2) caused by a lock order circularity involving the internal epoll mutex and file description readiness checks.

The EpollInstance holds its primary lock (mu) while calling FileDescription.Readiness(). However, certain file implementations (such as signalfd or others involving complex synchronization) might acquire their own internal locks during a readiness check and potentially trigger a notification that tries to re-acquire the EpollInstance lock. This circular dependency creates a classic "lock inversion" deadlock scenario.

Reproduction: The issue is most reliably observed in high-concurrency scenarios involving signalfd. If you trigger frequent signal notifications (tgkill) while simultaneously calling epoll_wait on a signalfd, the sentry hangs as threads become deadlocked between the epoll lock and the signal delivery locks.

Files to Modify:
  - pkg/ilist/list.go\n  - pkg/sentry/kernel/epoll/epoll.go\n  - pkg/sentry/vfs/epoll.go\n  - pkg/sentry/vfs/vfs.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/epoll.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="4",
    task_type="coding",
    review_level="no-review",
    base="c8b0aadfa9c3698b595dbcfc1e259af21e32dc8f",
    test="5e6fc2f225c4c9811b6086578149be4944364dde",
    golden="5e6fc2f225c4c9811b6086578149be4944364dde",
)
def gvisor_epoll_deadlock_readiness(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="c8b0aadfa9c3698b595dbcfc1e259af21e32dc8f",
            test="5e6fc2f225c4c9811b6086578149be4944364dde",
            golden="5e6fc2f225c4c9811b6086578149be4944364dde",
            jest_test_files=["pkg/ilist/list.go", "pkg/sentry/kernel/epoll/epoll.go", "pkg/sentry/vfs/epoll.go", "pkg/sentry/vfs/vfs.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/epoll.cc"],
        )
    ])

@problem(
    id="gvisor-amd64-fp-signal",
    description="""
Task: AMD64 Floating Point State Not Preserved in Signal Frames
Type: Bug (Difficulty: 4/5)

Bug Description:
On the AMD64 architecture, the sentry�s signal handling logic currently fails to correctly expose and restore the application's floating-point (FP) state during signal delivery and return.

When a signal is delivered to a task, the kernel is expected to save the current CPU state, including floating-point registers (e.g., XMM registers via FXSAVE or XSAVE), onto the user�s signal stack within the ucontext_t structure. This allows the signal handler to inspect or even modify the interrupted context's registers. When the signal handler returns via sigreturn, the kernel should restore the registers from that stack frame back to the CPU.

Currently, the gVisor implementation does not populate the fpstate pointer in the signal frame with the actual register values. Instead, it maintains a separate internal side-channel for FP state, which prevents the application from:
- Observing state: Signal handlers cannot read the values of floating-point registers that were active at the moment the signal was triggered.
- Mutating state: Changes made by a signal handler to the fpregs in the provided ucontext are ignored. Upon sigreturn, the process resumes with its previous internal state rather than the modified state on the stack.
- Clean execution: Signal handlers should ideally start with a reset/clean floating-point state to prevent data leakage or unexpected behavior within the handler.

Expected Behavior The implementation should align with the standard Linux ABI for x86_64:
- Signal Setup: The task's current floating-point state must be copied onto the user stack. The uc_mcontext.fpregs pointer must point to this valid state.
- Signal Execution: The CPU's floating-point registers should be initialized to a clean state before the handler begins.
- Signal Restore: During sigreturn, the system must copy the state back from the user stack into the task's context, ensuring the state is "sanitized" (i.e., verifying that reserved bits in control registers like MXCSR or XCR0 are not set to illegal values that would cause a processor fault).

Acceptance Criteria
- A signal handler must be able to read a known value from an XMM register via the ucontext argument.
- A signal handler must be able to change a value in the ucontext's FP state, and that change must be reflected in the CPU registers after the handler returns.
- The FP state must be correctly aligned on the stack according to architecture requirements (e.g., 16-byte or 64-byte alignment depending on whether XSAVE is used).

Files to Modify:
  - pkg/sentry/arch/arch.go\n  - pkg/sentry/arch/arch_amd64.go\n  - pkg/sentry/arch/arch_x86.go\n  - pkg/sentry/arch/fpu/fpu_amd64.go\n  - pkg/sentry/arch/signal_amd64.go\n  - pkg/sentry/arch/signal_arm64.go\n  - pkg/sentry/kernel/task_signals.go\n  - test/syscalls/BUILD\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/fpsig_mut_amd64.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="4",
    task_type="coding",
    review_level="no-review",
    base="d96b1860ba05238d0f5196e5e8611ea5bdb137c5",
    test="44644d9c19499b9e32bedbf5ddca223e8f18002f",
    golden="44644d9c19499b9e32bedbf5ddca223e8f18002f",
)
def gvisor_amd64_fp_signal(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d96b1860ba05238d0f5196e5e8611ea5bdb137c5",
            test="44644d9c19499b9e32bedbf5ddca223e8f18002f",
            golden="44644d9c19499b9e32bedbf5ddca223e8f18002f",
            jest_test_files=["pkg/sentry/arch/arch.go", "pkg/sentry/arch/arch_amd64.go", "pkg/sentry/arch/arch_x86.go", "pkg/sentry/arch/fpu/fpu_amd64.go", "pkg/sentry/arch/signal_amd64.go", "pkg/sentry/arch/signal_arm64.go", "pkg/sentry/kernel/task_signals.go", "test/syscalls/BUILD", "test/syscalls/linux/BUILD", "test/syscalls/linux/fpsig_mut_amd64.cc"],
        )
    ])

@problem(
    id="gvisor-implement-faccessat2",
    description="""
Task: Implement faccessat2(2) syscall
Type: Feature (Difficulty: 5/5)

Bug Description:
Implement faccessat2(2) syscall in gVisor. The gVisor sentry currently only supports faccessat(2) syscall.

The faccessat2(2) syscall additionally supports a flag argument. Add support for the following flags:
- AT_EACCESS
- AT_SYMLINK_NOFOLLOW
- AT_EMPTY_PATH

Files to Modify:
  - pkg/abi/linux/file.go\n  - pkg/sentry/syscalls/linux/vfs2/stat.go\n  - pkg/sentry/syscalls/linux/vfs2/vfs2.go\n  - test/syscalls/linux/access.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="5",
    task_type="coding",
    review_level="no-review",
    base="2a3d59997fb9731bae6f0dd3b23d4b17455fed29",
    test="5ef032d4df2810ec9dfe2d8c9ed13f8cd4eb4a33",
    golden="5ef032d4df2810ec9dfe2d8c9ed13f8cd4eb4a33",
)
def gvisor_implement_faccessat2(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="2a3d59997fb9731bae6f0dd3b23d4b17455fed29",
            test="5ef032d4df2810ec9dfe2d8c9ed13f8cd4eb4a33",
            golden="5ef032d4df2810ec9dfe2d8c9ed13f8cd4eb4a33",
            jest_test_files=["pkg/abi/linux/file.go", "pkg/sentry/syscalls/linux/vfs2/stat.go", "pkg/sentry/syscalls/linux/vfs2/vfs2.go", "test/syscalls/linux/access.cc"],
        )
    ])

@problem(
    id="gvisor-pipe-mm-deadlock",
    description="""
Task: Deadlock due to Circular Lock Ordering between Pipe Mutex and Memory Manager
Type: Bug (Difficulty: 2/5)

Bug Description:
A lock inversion deadlock has been identified in the Sentry�s pipe implementation. The deadlock occurs when concurrent I/O operations involving pipes, regular files, and memory management tasks are executed simultaneously.

The root cause is an inconsistent ordering of Pipe.mu relative to other system locks. Specifically:
- File/Pipe Operations: Certain paths (like splice) may acquire a regular file's mutex (to protect the file offset) and then attempt to acquire Pipe.mu.
- Memory Management: I/O operations (Read/Write) typically acquire Pipe.mu first, but then trigger memory copying routines that acquire the Memory Manager's (MM) internal locks, such as activeMu, to pin or validate user pages.
- Contention: If a third thread is performing an operation that requires exclusive access to the Memory Manager (like madvise(MADV_DONTNEED)), a circular dependency can form between the pipe's internal state and the memory subsystem.

In gVisor, there is a strict global lock hierarchy. When this hierarchy is violated, threads can become permanently stuck if Thread A holds Lock 1 and waits for Lock 2, while Thread B holds Lock 2 and waits for Lock 1.

The current implementation of Pipe.Read and Pipe.Write relies on high-level IOSequence methods (CopyOutFrom / CopyInTo). These methods are convenient but opaque; they may take memory management locks before calling Pipe.ReadToBlocks/Pipe.WriteFromBlocks implementations, that take Pipe.mu. This creates a scenario where Pipe.mu is held for a long duration and is ordered "below" memory management locks, which contradicts other paths in the kernel.

Expected Behavior: The Pipe locking strategy must be consistent across all code paths. Specifically, Pipe.mu should be ordered before (above) other file-related mutexes and the Memory Manager's activeMu. To achieve this safely, the pipe's Read/Write logic should be refactored to perform the locking explicitly.

Reproducer: This issue can be reproduced in a "stress" environment with three threads:
- A thread splicing from a file to a pipe.
- A thread reading from that file.
- A thread repeatedly calling madvise to force MM lock contention.

Files to Modify:
  - pkg/sentry/kernel/pipe/pipe_util.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/splice.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="2",
    task_type="coding",
    review_level="no-review",
    base="0e492a2b5e6dde1cda03f962420ffcbba6b0d56d",
    test="8e22ce50198bef6ce182cb1426b012400a348ef3",
    golden="8e22ce50198bef6ce182cb1426b012400a348ef3",
)
def gvisor_pipe_mm_deadlock(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="0e492a2b5e6dde1cda03f962420ffcbba6b0d56d",
            test="8e22ce50198bef6ce182cb1426b012400a348ef3",
            golden="8e22ce50198bef6ce182cb1426b012400a348ef3",
            jest_test_files=["pkg/sentry/kernel/pipe/pipe_util.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/splice.cc"],
        )
    ])

@problem(
    id="gvisor-gofer-namelen",
    description="""
Task: VFS2 Gofer implementation does not always set statfs::f_namelen
Type: Bug (Difficulty: 1/5)

Bug Description:
VFS2 Gofer implementation (in pkg/sentry/fsimpl/gofer/ directory) does not always set statfs::f_namelen.
If the remote fiilesystem does not provide Namelen information, then it should default to `maxFilenameLen`.

Files to Modify:
  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - test/syscalls/linux/statfs.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="1",
    task_type="coding",
    review_level="no-review",
    base="4d07fc952d6bb5aa70b4bc9ff5e6457987f1721c",
    test="12480f1c4b49234a3761856e40d4d122695b610f",
    golden="12480f1c4b49234a3761856e40d4d122695b610f",
)
def gvisor_gofer_namelen(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="4d07fc952d6bb5aa70b4bc9ff5e6457987f1721c",
            test="12480f1c4b49234a3761856e40d4d122695b610f",
            golden="12480f1c4b49234a3761856e40d4d122695b610f",
            jest_test_files=["pkg/sentry/fsimpl/gofer/filesystem.go", "test/syscalls/linux/statfs.cc"],
        )
    ])

@problem(
    id="gvisor-eventfd-write-len",
    description="""
Task: eventfd writes do not strictly enforce 8-byte count
Type: Bug (Difficulty: 1/5)

Bug Description:
The current eventfd implementation in gVisor is too permissive regarding the size of the buffer passed during a write operation.

Historically, the Linux kernel allowed users to write buffers larger than 8 bytes to an eventfd file descriptor, simply ignoring any data beyond the first 8 bytes. However, to prevent the accidental input of illegal strings and to ensure stricter API compliance, recent Linux kernels (starting with version 6.9) have tightened this check. In these newer versions, any attempt to write a buffer that is not exactly 8 bytes results in an error.

Currently, gVisor only rejects writes smaller than 8 bytes but continues to allow writes larger than 8 bytes. This discrepancy can lead to application behavior differences when moving workloads between gVisor and modern Linux hosts.

Reference Behavior (Linux) As of Linux 6.9 (commit d31563b5f9bb), eventfd_write strictly validates the count parameter.
- If count < 8: Returns EINVAL.
- If count > 8: Returns EINVAL.
- If count == 8: Proceeds with the write.

Expected Behavior: The eventfd write implementation should be updated to match the strict enforcement found in modern Linux. Any write operation where the source buffer length is anything other than exactly 8 bytes must be rejected immediately.

Note that "big reads" remain unaffected, as Linux still permits reading more than 8 bytes from an eventfd (where only the first 8 bytes are populated).

Files to Modify:
  - pkg/sentry/fsimpl/eventfd/eventfd.go\n  - test/syscalls/linux/eventfd.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="1",
    task_type="coding",
    review_level="no-review",
    base="bcdd0d00f033ecab99a6edcc7ce5d43cc8bb90f7",
    test="a2af0eaa541296d5c0641947240de9ed382f2746",
    golden="a2af0eaa541296d5c0641947240de9ed382f2746",
)
def gvisor_eventfd_write_len(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="bcdd0d00f033ecab99a6edcc7ce5d43cc8bb90f7",
            test="a2af0eaa541296d5c0641947240de9ed382f2746",
            golden="a2af0eaa541296d5c0641947240de9ed382f2746",
            jest_test_files=["pkg/sentry/fsimpl/eventfd/eventfd.go", "test/syscalls/linux/eventfd.cc"],
        )
    ])

@problem(
    id="gvisor-saverestore-deleted-fd",
    description="""
Task: Save/Restore Fails for Open File Descriptors to Deleted Files and Directories
Type: Feature (Difficulty: 5/5)

Bug Description:
The filesystem save/restore mechanism does not correctly handle cases where an application holds open file descriptors to files or directories that have been deleted prior to checkpointing. As a result, checkpoint or restore operations can fail, or restored applications may observe incorrect filesystem state. This issue affects writable gofer-backed filesystems and manifests across several related edge cases involving deleted filesystem objects that remain accessible via open file descriptors.

On Linux, deleting (unlinking or removing) a file or directory does not immediately invalidate existing open file descriptors. Processes may continue to read from, write to, or otherwise interact with these objects until the last reference is closed. A correct checkpoint/restore implementation must preserve this behavior across save and restore boundaries.

The existing implementation exhibits multiple failures in these scenarios:
1. Deleted Objects Are Not Serializable
2. Loss of File Data for Deleted Files
3. Directories Are Not Supported
4. Path Reuse Conflicts During Restore
5. Nested Deleted Directories
6. Incorrect Handle Rebinding

This issue only occurs when running gVisor with --overlay2=none flag.

Files to Modify:
  - .buildkite/hooks/pre-command\n  - .buildkite/pgo.yaml\n  - .buildkite/pipeline.yaml\n  - .buildkite/release.yaml\n  - .buildkite/scripts/pgo/commit-update.sh\n  - .buildkite/scripts/pgo/maybe-skip.sh\n  - .github/workflows/build.yml\n  - .github/workflows/codeql.yml\n  - .github/workflows/go.yml\n  - Makefile\n  - SECURITY.md\n  - WORKSPACE\n  - external/tools/plugin-stack/plugin-stack.BUILD\n  - g3doc/architecture_guide/BUILD\n  - g3doc/architecture_guide/intro_to_gvisor.md\n  - g3doc/architecture_guide/isolation_with_gvisor.svg\n  - g3doc/architecture_guide/isolation_with_linux_security_primitives.svg\n  - g3doc/architecture_guide/isolation_with_virtualization.svg\n  - g3doc/user_guide/containerd/configuration.md\n  - g3doc/user_guide/filesystem.md\n  - g3doc/user_guide/gpu.md\n  - g3doc/user_guide/tutorials/docker-in-gke-sandbox.md\n  - g3doc/user_guide/tutorials/docker-in-gvisor.md\n  - g3doc/user_guide/tutorials/falco.md\n  - g3doc/user_guide/tutorials/knative.md\n  - go.mod\n  - go.sum\n  - images/basic/docker/Dockerfile\n  - images/basic/filecap/Dockerfile\n  - images/basic/integrationtest/Dockerfile\n  - images/basic/integrationtest/tcp_stress_server.c\n  - images/gpu/cuda-tests-12-8/Dockerfile\n  - images/gpu/cuda-tests-12-8/cuda_malloc.cu\n  - images/gpu/cuda-tests-12-8/cuda_test_util.h\n  - images/gpu/cuda-tests-12-8/install_go.sh\n  - images/gpu/cuda-tests-12-8/list_features.cu\n  - images/gpu/cuda-tests-12-8/list_features.sh\n  - images/gpu/cuda-tests-12-8/list_sample_tests.sh\n  - images/gpu/cuda-tests-12-8/run_sample.go\n  - images/gpu/cuda-tests-12-8/run_smoke.sh\n  - images/gpu/cuda-tests-12-8/unsupported_ioctl.cc\n  - images/gpu/cuda-tests/Dockerfile\n  - images/gpu/cuda-tests/run_sample.go\n  - images/gpu/nccl-tests/Dockerfile\n  - nogo.yaml\n  - pkg/abi/linux/BUILD\n  - pkg/abi/linux/capability.go\n  - pkg/abi/linux/ioctl.go\n  - pkg/abi/linux/ioctl_tun.go\n  - pkg/abi/linux/ip.go\n  - pkg/abi/linux/netlink.go\n  - pkg/abi/linux/netlink_netfilter.go\n  - pkg/abi/linux/nf_tables.go\n  - pkg/abi/linux/seccomp.go\n  - pkg/abi/linux/signal.go\n  - pkg/abi/linux/socket.go\n  - pkg/abi/linux/tcp.go\n  - pkg/abi/linux/vfio.go\n  - pkg/abi/linux/xattr.go\n  - pkg/abi/nvgpu/classes.go\n  - pkg/abi/nvgpu/ctrl.go\n  - pkg/abi/nvgpu/frontend.go\n  - pkg/abi/nvgpu/nvgpu.go\n  - pkg/abi/nvgpu/status.go\n  - pkg/abi/nvgpu/uvm.go\n  - pkg/abi/tpu/tpu.go\n  - pkg/aio/BUILD\n  - pkg/aio/aio.go\n  - pkg/compressio/compressio.go\n  - pkg/compressio/compressio_test.go\n  - pkg/compressio/nocompressio.go\n  - pkg/compressio/nocompressio_test.go\n  - pkg/context/context.go\n  - pkg/cpuid/static_amd64.go\n  - pkg/eventfd/BUILD\n  - pkg/eventfd/eventfd.go\n  - pkg/eventfd/eventfd_unsafe.go\n  - pkg/goid/BUILD\n  - pkg/goid/goid_123_amd64.s\n  - pkg/goid/goid_123_arm64.s\n  - pkg/goid/goid_125_amd64.s\n  - pkg/goid/goid_125_arm64.s\n  - pkg/gomaxprocs/BUILD\n  - pkg/gomaxprocs/gomaxprocs.go\n  - pkg/gomaxprocs/gomaxprocs_test.go\n  - pkg/gvisordetect/BUILD\n  - pkg/gvisordetect/gvisordetect.go\n  - pkg/hostarch/BUILD\n  - pkg/hostarch/memory_type.go\n  - pkg/hosttid/BUILD\n  - pkg/hosttid/hosttid_124_amd64.s\n  - pkg/hosttid/hosttid_124_arm64.s\n  - pkg/hosttid/hosttid_125_amd64.s\n  - pkg/hosttid/hosttid_125_arm64.s\n  - pkg/lisafs/BUILD\n  - pkg/lisafs/connection.go\n  - pkg/lisafs/handlers.go\n  - pkg/lisafs/testsuite/BUILD\n  - pkg/lisafs/testsuite/testsuite.go\n  - pkg/p9/BUILD\n  - pkg/p9/buffer.go\n  - pkg/p9/client.go\n  - pkg/p9/client_file.go\n  - pkg/p9/client_test.go\n  - pkg/p9/file.go\n  - pkg/p9/handlers.go\n  - pkg/p9/messages.go\n  - pkg/p9/messages_test.go\n  - pkg/p9/p9.go\n  - pkg/p9/p9_test.go\n  - pkg/p9/p9test/BUILD\n  - pkg/p9/p9test/client_test.go\n  - pkg/p9/p9test/p9test.go\n  - pkg/p9/path_tree.go\n  - pkg/p9/server.go\n  - pkg/p9/transport.go\n  - pkg/p9/transport_flipcall.go\n  - pkg/p9/transport_test.go\n  - pkg/p9/version.go\n  - pkg/p9/version_test.go\n  - pkg/ring0/kernel_amd64.go\n  - pkg/ring0/pagetables/pagetables_aarch64.go\n  - pkg/ring0/pagetables/pagetables_amd64_test.go\n  - pkg/ring0/pagetables/pagetables_arm64_test.go\n  - pkg/ring0/pagetables/pagetables_x86.go\n  - pkg/ring0/x86.go\n  - pkg/seccomp/victim/seccomp_test_victim.go\n  - pkg/sentry/arch/fpu/fpu_amd64.s\n  - pkg/sentry/control/BUILD\n  - pkg/sentry/control/control.proto\n  - pkg/sentry/control/fs.go\n  - pkg/sentry/control/lifecycle.go\n  - pkg/sentry/control/proc.go\n  - pkg/sentry/control/state.go\n  - pkg/sentry/control/state_impl.go\n  - pkg/sentry/devices/memdev/null.go\n  - pkg/sentry/devices/nvproxy/BUILD\n  - pkg/sentry/devices/nvproxy/README.md\n  - pkg/sentry/devices/nvproxy/frontend.go\n  - pkg/sentry/devices/nvproxy/frontend_mmap.go\n  - pkg/sentry/devices/nvproxy/frontend_mmap_unsafe.go\n  - pkg/sentry/devices/nvproxy/frontend_unsafe.go\n  - pkg/sentry/devices/nvproxy/nvconf/BUILD\n  - pkg/sentry/devices/nvproxy/nvconf/version.go\n  - pkg/sentry/devices/nvproxy/nvproxy.go\n  - pkg/sentry/devices/nvproxy/nvproxy_driver_parity_test.go\n  - pkg/sentry/devices/nvproxy/nvproxy_test.go\n  - pkg/sentry/devices/nvproxy/object.go\n  - pkg/sentry/devices/nvproxy/save_restore.go\n  - pkg/sentry/devices/nvproxy/save_restore_impl.go\n  - pkg/sentry/devices/nvproxy/seccomp_filters.go\n  - pkg/sentry/devices/nvproxy/uvm.go\n  - pkg/sentry/devices/nvproxy/uvm_mmap.go\n  - pkg/sentry/devices/nvproxy/uvm_unsafe.go\n  - pkg/sentry/devices/nvproxy/version.go\n  - pkg/sentry/devices/tpuproxy/accel/accel_fd_mmap.go\n  - pkg/sentry/devices/tpuproxy/seccomp_filter.go\n  - pkg/sentry/devices/tpuproxy/vfio/BUILD\n  - pkg/sentry/devices/tpuproxy/vfio/pci_device_fd.go\n  - pkg/sentry/devices/tpuproxy/vfio/pci_device_fd_mmap.go\n  - pkg/sentry/devices/tpuproxy/vfio/save_restore.go\n  - pkg/sentry/devices/tpuproxy/vfio/tpu_fd.go\n  - pkg/sentry/devices/tpuproxy/vfio/tpu_fd_mmap.go\n  - pkg/sentry/devices/tpuproxy/vfio/vfio.go\n  - pkg/sentry/devices/tpuproxy/vfio/vfio_fd.go\n  - pkg/sentry/devices/tpuproxy/vfio/vfio_fd_mmap.go\n  - pkg/sentry/devices/ttydev/ttydev.go\n  - pkg/sentry/devices/tundev/BUILD\n  - pkg/sentry/devices/tundev/tundev.go\n  - pkg/sentry/fdcollector/BUILD\n  - pkg/sentry/fdcollector/fdcollector.go\n  - pkg/sentry/fsimpl/devpts/line_discipline.go\n  - pkg/sentry/fsimpl/devpts/master.go\n  - pkg/sentry/fsimpl/devpts/queue.go\n  - pkg/sentry/fsimpl/devpts/replica.go\n  - pkg/sentry/fsimpl/devpts/terminal.go\n  - pkg/sentry/fsimpl/erofs/regular_file.go\n  - pkg/sentry/fsimpl/eventfd/BUILD\n  - pkg/sentry/fsimpl/eventfd/eventfd.go\n  - pkg/sentry/fsimpl/eventfd/save_restore.go\n  - pkg/sentry/fsimpl/fuse/inode.go\n  - pkg/sentry/fsimpl/gofer/BUILD\n  - pkg/sentry/fsimpl/gofer/dentry_impl.go\n  - pkg/sentry/fsimpl/gofer/directfs_dentry.go\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/lisafs_dentry.go\n  - pkg/sentry/fsimpl/gofer/regular_file.go\n  - pkg/sentry/fsimpl/gofer/save_restore.go\n  - pkg/sentry/fsimpl/gofer/special_file.go\n  - pkg/sentry/fsimpl/host/host.go\n  - pkg/sentry/fsimpl/host/tty.go\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/kernfs/kernfs.go\n  - pkg/sentry/fsimpl/kernfs/mmap_util.go\n  - pkg/sentry/fsimpl/overlay/BUILD\n  - pkg/sentry/fsimpl/overlay/directory.go\n  - pkg/sentry/fsimpl/overlay/filesystem.go\n  - pkg/sentry/fsimpl/overlay/overlay.go\n  - pkg/sentry/fsimpl/proc/filesystem.go\n  - pkg/sentry/fsimpl/proc/proc_impl.go\n  - pkg/sentry/fsimpl/proc/task.go\n  - pkg/sentry/fsimpl/proc/task_files.go\n  - pkg/sentry/fsimpl/proc/task_net.go\n  - pkg/sentry/fsimpl/sys/BUILD\n  - pkg/sentry/fsimpl/sys/pci.go\n  - pkg/sentry/fsimpl/sys/save_restore.go\n  - pkg/sentry/fsimpl/sys/sys.go\n  - pkg/sentry/fsimpl/testutil/kernel.go\n  - pkg/sentry/fsimpl/tmpfs/BUILD\n  - pkg/sentry/fsimpl/tmpfs/filesystem.go\n  - pkg/sentry/fsimpl/tmpfs/regular_file.go\n  - pkg/sentry/fsimpl/tmpfs/tar.go\n  - pkg/sentry/fsimpl/tmpfs/tmpfs.go\n  - pkg/sentry/fsutil/file_range_set.go\n  - pkg/sentry/fsutil/host_file_mapper.go\n  - pkg/sentry/fsutil/precise_host_file_mapper.go\n  - pkg/sentry/kernel/BUILD\n  - pkg/sentry/kernel/auth/BUILD\n  - pkg/sentry/kernel/auth/capability_set.go\n  - pkg/sentry/kernel/auth/capability_set_test.go\n  - pkg/sentry/kernel/auth/credentials.go\n  - pkg/sentry/kernel/auth/id_map.go\n  - pkg/sentry/kernel/auth/user_namespace.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/kernel_restore.go\n  - pkg/sentry/kernel/pending_signals.go\n  - pkg/sentry/kernel/ptrace.go\n  - pkg/sentry/kernel/syslog.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/kernel/task_block.go\n  - pkg/sentry/kernel/task_cgroup.go\n  - pkg/sentry/kernel/task_clone.go\n  - pkg/sentry/kernel/task_exec.go\n  - pkg/sentry/kernel/task_exit.go\n  - pkg/sentry/kernel/task_identity.go\n  - pkg/sentry/kernel/task_run.go\n  - pkg/sentry/kernel/task_sched.go\n  - pkg/sentry/kernel/task_signals.go\n  - pkg/sentry/kernel/task_syscall.go\n  - pkg/sentry/kernel/thread_group.go\n  - pkg/sentry/kernel/threads.go\n  - pkg/sentry/kernel/tty.go\n  - pkg/sentry/loader/elf.go\n  - pkg/sentry/loader/loader.go\n  - pkg/sentry/memmap/BUILD\n  - pkg/sentry/memmap/memmap.go\n  - pkg/sentry/mm/address_space.go\n  - pkg/sentry/mm/debug.go\n  - pkg/sentry/mm/io.go\n  - pkg/sentry/mm/syscalls.go\n  - pkg/sentry/pgalloc/BUILD\n  - pkg/sentry/pgalloc/pgalloc.go\n  - pkg/sentry/pgalloc/save_restore.go\n  - pkg/sentry/platform/kvm/BUILD\n  - pkg/sentry/platform/kvm/address_space.go\n  - pkg/sentry/platform/kvm/bluepill.go\n  - pkg/sentry/platform/kvm/bluepill_amd64.go\n  - pkg/sentry/platform/kvm/bluepill_amd64.s\n  - pkg/sentry/platform/kvm/bluepill_amd64_unsafe.go\n  - pkg/sentry/platform/kvm/bluepill_arm64.go\n  - pkg/sentry/platform/kvm/bluepill_arm64.s\n  - pkg/sentry/platform/kvm/bluepill_arm64_unsafe.go\n  - pkg/sentry/platform/kvm/bluepill_unsafe.go\n  - pkg/sentry/platform/kvm/filters.go\n  - pkg/sentry/platform/kvm/ioeventfd.go\n  - pkg/sentry/platform/kvm/ioeventfd_unsafe.go\n  - pkg/sentry/platform/kvm/kvm.go\n  - pkg/sentry/platform/kvm/kvm_const.go\n  - pkg/sentry/platform/kvm/kvm_const_arm64.go\n  - pkg/sentry/platform/kvm/kvm_safecopy_test.go\n  - pkg/sentry/platform/kvm/kvm_test.go\n  - pkg/sentry/platform/kvm/machine.go\n  - pkg/sentry/platform/kvm/machine_amd64.go\n  - pkg/sentry/platform/kvm/machine_amd64_unsafe.go\n  - pkg/sentry/platform/kvm/machine_arm64.go\n  - pkg/sentry/platform/kvm/machine_arm64_unsafe.go\n  - pkg/sentry/platform/kvm/physical_map.go\n  - pkg/sentry/platform/kvm/virtual_map.go\n  - pkg/sentry/platform/platform.go\n  - pkg/sentry/platform/ptrace/BUILD\n  - pkg/sentry/platform/ptrace/filters.go\n  - pkg/sentry/platform/ptrace/ptrace.go\n  - pkg/sentry/platform/ptrace/subprocess.go\n  - pkg/sentry/platform/systrap/BUILD\n  - pkg/sentry/platform/systrap/filters.go\n  - pkg/sentry/platform/systrap/shared_context.go\n  - pkg/sentry/platform/systrap/stub_unsafe.go\n  - pkg/sentry/platform/systrap/subprocess.go\n  - pkg/sentry/platform/systrap/subprocess_amd64.go\n  - pkg/sentry/platform/systrap/subprocess_arm64.go\n  - pkg/sentry/platform/systrap/subprocess_linux.go\n  - pkg/sentry/platform/systrap/syscall_thread.go\n  - pkg/sentry/platform/systrap/sysmsg/sighandler_amd64.c\n  - pkg/sentry/platform/systrap/sysmsg/sighandler_arm64.c\n  - pkg/sentry/platform/systrap/sysmsg/sysmsg.go\n  - pkg/sentry/platform/systrap/sysmsg/sysmsg.h\n  - pkg/sentry/platform/systrap/systrap.go\n  - pkg/sentry/seccheck/metadata.go\n  - pkg/sentry/socket/hostinet/socket_unsafe.go\n  - pkg/sentry/socket/hostinet/sockopt.go\n  - pkg/sentry/socket/netlink/netfilter/BUILD\n  - pkg/sentry/socket/netlink/netfilter/protocol.go\n  - pkg/sentry/socket/netlink/nlmsg/BUILD\n  - pkg/sentry/socket/netlink/nlmsg/message.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/netstack/packetmmap/endpoint.go\n  - pkg/sentry/socket/netstack/packetmmap/ring_buffer.go\n  - pkg/sentry/socket/netstack/socketopt_custom.go\n  - pkg/sentry/socket/netstack/tun.go\n  - pkg/sentry/socket/plugin/stack/stack.go\n  - pkg/sentry/state/BUILD\n  - pkg/sentry/state/state.go\n  - pkg/sentry/syscalls/linux/sys_prctl.go\n  - pkg/sentry/vfs/BUILD\n  - pkg/sentry/vfs/debug_impl.go\n  - pkg/sentry/vfs/filesystem.go\n  - pkg/sentry/vfs/memxattr/xattr.go\n  - pkg/sentry/vfs/mount.go\n  - pkg/sentry/vfs/permissions.go\n  - pkg/sentry/vfs/vfs.go\n  - pkg/sentry/watchdog/watchdog.go\n  - pkg/shim/v1/utils/BUILD\n  - pkg/shim/v1/utils/volumes.go\n  - pkg/shim/v1/utils/volumes_test.go\n  - pkg/sighandling/sighandling_linux_unsafe.go\n  - pkg/state/BUILD\n  - pkg/state/decode.go\n  - pkg/state/statefile/statefile.go\n  - pkg/state/statefile/statefile_test.go\n  - pkg/sync/BUILD\n  - pkg/sync/runtime_constants_go125.go\n  - pkg/sync/runtime_constants_not_go125.go\n  - pkg/sync/runtime_spinning_amd64.s\n  - pkg/sync/runtime_spinning_go125_amd64.s\n  - pkg/syserr/syserr.go\n  - pkg/tcpip/adapters/gonet/gonet_test.go\n  - pkg/tcpip/link/nested/nested.go\n  - pkg/tcpip/link/packetsocket/packetsocket.go\n  - pkg/tcpip/link/pipe/pipe.go\n  - pkg/tcpip/link/tun/BUILD\n  - pkg/tcpip/link/tun/device.go\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/nftables/BUILD\n  - pkg/tcpip/nftables/nft_bitwise.go\n  - pkg/tcpip/nftables/nft_byteorder.go\n  - pkg/tcpip/nftables/nft_comparison.go\n  - pkg/tcpip/nftables/nft_counter.go\n  - pkg/tcpip/nftables/nft_immediate.go\n  - pkg/tcpip/nftables/nft_last.go\n  - pkg/tcpip/nftables/nft_metaload.go\n  - pkg/tcpip/nftables/nft_metaset.go\n  - pkg/tcpip/nftables/nft_payload_load.go\n  - pkg/tcpip/nftables/nft_payload_set.go\n  - pkg/tcpip/nftables/nft_ranged.go\n  - pkg/tcpip/nftables/nft_route.go\n  - pkg/tcpip/nftables/nftables.go\n  - pkg/tcpip/nftables/nftables_test.go\n  - pkg/tcpip/nftables/nftables_types.go\n  - pkg/tcpip/nftables/nftinterp.go\n  - pkg/tcpip/nftables/nftinterp_test.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/addressable_endpoint_state.go\n  - pkg/tcpip/stack/nftables_types.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/multicast_forward_test.go\n  - pkg/tcpip/transport/packet/BUILD\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint_state.go\n  - pkg/tcpip/transport/tcp/BUILD\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/dispatcher.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/forwarder.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/segment_queue.go\n  - pkg/tcpip/transport/tcp/snd.go\n  - pkg/tcpip/transport/udp/forwarder.go\n  - pkg/test/dockerutil/BUILD\n  - pkg/test/dockerutil/container.go\n  - pkg/test/dockerutil/exec.go\n  - pkg/test/dockerutil/gpu.go\n  - pkg/test/dockerutil/network.go\n  - pkg/test/testutil/testutil.go\n  - pkg/timing/BUILD\n  - pkg/timing/timing.go\n  - pkg/urpc/urpc.go\n  - runsc/boot/BUILD\n  - runsc/boot/autosave.go\n  - runsc/boot/controller.go\n  - runsc/boot/filter/config/config_main.go\n  - runsc/boot/gofer_conf.go\n  - runsc/boot/gofer_conf_test.go\n  - runsc/boot/loader.go\n  - runsc/boot/loader_test.go\n  - runsc/boot/mount_hints.go\n  - runsc/boot/mount_hints_test.go\n  - runsc/boot/network.go\n  - runsc/boot/restore.go\n  - runsc/boot/restore_impl.go\n  - runsc/boot/vfs.go\n  - runsc/cgroup/cgroup_v2.go\n  - runsc/cli/BUILD\n  - runsc/cli/cli_test.go\n  - runsc/cli/main.go\n  - runsc/cmd/BUILD\n  - runsc/cmd/boot.go\n  - runsc/cmd/capability.go\n  - runsc/cmd/capability_test.go\n  - runsc/cmd/checkpoint.go\n  - runsc/cmd/cmd.go\n  - runsc/cmd/do.go\n  - runsc/cmd/exec.go\n  - runsc/cmd/exec_test.go\n  - runsc/cmd/gofer.go\n  - runsc/cmd/restore.go\n  - runsc/cmd/run.go\n  - runsc/cmd/statefile.go\n  - runsc/cmd/tar.go\n  - runsc/cmd/util/tpu.go\n  - runsc/cmd/wait.go\n  - runsc/config/config.go\n  - runsc/config/config_test.go\n  - runsc/config/flags.go\n  - runsc/container/BUILD\n  - runsc/container/container.go\n  - runsc/container/container_test.go\n  - runsc/container/multi_container_test.go\n  - runsc/fsgofer/filter/config.go\n  - runsc/fsgofer/lisafs.go\n  - runsc/hostsettings/hostsettings.go\n  - runsc/profiles/data/go1.24.1-linux-amd64_kvm/ffmpeg.pgo.pkg_commithash\n  - runsc/profiles/data/go1.24.1-linux-amd64_kvm/ffmpeg.pgo.pprof.pb.gz\n  - runsc/profiles/data/go1.24.1-linux-amd64_systrap/ffmpeg.pgo.pkg_commithash\n  - runsc/profiles/data/go1.24.1-linux-amd64_systrap/ffmpeg.pgo.pprof.pb.gz\n  - runsc/sandbox/BUILD\n  - runsc/sandbox/network.go\n  - runsc/sandbox/sandbox.go\n  - runsc/specutils/BUILD\n  - runsc/specutils/fs.go\n  - runsc/specutils/namespace.go\n  - runsc/specutils/restore.go\n  - runsc/specutils/specutils.go\n  - runsc/specutils/specutils_test.go\n  - runsc/starttime/BUILD\n  - runsc/starttime/starttime.go\n  - shim/v2/BUILD\n  - shim/v2/main.go\n  - test/benchmarks/base/BUILD\n  - test/benchmarks/base/usage_test.go\n  - test/benchmarks/database/BUILD\n  - test/benchmarks/database/redis_test.go\n  - test/benchmarks/fs/BUILD\n  - test/benchmarks/network/BUILD\n  - test/benchmarks/network/httpd_test.go\n  - test/benchmarks/network/iperf_test.go\n  - test/benchmarks/network/nginx_test.go\n  - test/benchmarks/network/node_test.go\n  - test/benchmarks/network/ruby_test.go\n  - test/cmd/test_app/BUILD\n  - test/cmd/test_app/main.go\n  - test/e2e/BUILD\n  - test/e2e/exec_test.go\n  - test/e2e/integration_runtime_test.go\n  - test/e2e/integration_test.go\n  - test/gpu/BUILD\n  - test/gpu/cuda/BUILD\n  - test/gpu/cuda/cuda.go\n  - test/gpu/cuda_12_8_test.go\n  - test/gpu/cuda_test.go\n  - test/gpu/smoke_test.go\n  - test/gpu/sr_test.go\n  - test/image/image_test.go\n  - test/iptables/nftables_test.sh\n  - test/kubernetes/benchmarks/README.md\n  - test/kubernetes/benchmarks/nginx.go\n  - test/kubernetes/benchmarks/wordpress.go\n  - test/kubernetes/test_range_config.proto\n  - test/kubernetes/testcluster/objects.go\n  - test/kubernetes/testcluster/testcluster.go\n  - test/kubernetes/tests/BUILD\n  - test/kubernetes/tests/cuda_test.go\n  - test/kubernetes/tests/cuda_test_lib.go\n  - test/kubernetes/tests/driver_version.go\n  - test/kubernetes/tests/driver_version_test.go\n  - test/packetimpact/tests/tcp_syncookie_test.go\n  - test/root/BUILD\n  - test/root/main_test.go\n  - test/root/portforward_test.go\n  - test/root/runsc_test.go\n  - test/runner/BUILD\n  - test/runner/defs.bzl\n  - test/runner/main.go\n  - test/runtimes/exclude/java21.csv\n  - test/runtimes/proctor/lib/python.go\n  - test/syscalls/BUILD\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/mmap.cc\n  - test/syscalls/linux/mount.cc\n  - test/syscalls/linux/open.cc\n  - test/syscalls/linux/packet_socket_dgram.cc\n  - test/syscalls/linux/packet_socket_raw.cc\n  - test/syscalls/linux/proc.cc\n  - test/syscalls/linux/ptrace.cc\n  - test/syscalls/linux/pty.cc\n  - test/syscalls/linux/raw_socket_hdrincl.cc\n  - test/syscalls/linux/rename.cc\n  - test/syscalls/linux/setns.cc\n  - test/syscalls/linux/socket_inet_loopback_isolated.cc\n  - test/syscalls/linux/socket_netdevice.cc\n  - test/syscalls/linux/socket_netlink_netfilter.cc\n  - test/syscalls/linux/socket_netlink_netfilter_util.cc\n  - test/syscalls/linux/socket_netlink_netfilter_util.h\n  - test/syscalls/linux/socket_netlink_route.cc\n  - test/syscalls/linux/socket_netlink_util.cc\n  - test/syscalls/linux/socket_netlink_util.h\n  - test/syscalls/linux/stat.cc\n  - test/syscalls/linux/tuntap.cc\n  - test/syscalls/linux/unlink.cc\n  - test/trace/trace_test.go\n  - test/util/BUILD\n  - test/util/fs_util.cc\n  - test/util/fs_util.h\n  - test/util/socket_util.h\n  - test/util/test_util.cc\n  - test/util/test_util.h\n  - tools/bazeldefs/BUILD\n  - tools/builkite-check-paths.sh\n  - tools/checklocks/README.md\n  - tools/go_generics/globals/globals_visitor.go\n  - tools/go_marshal/gomarshal/generator_interfaces.go\n  - tools/go_marshal/test/marshal_test.go\n  - tools/gpu/BUILD\n  - tools/gpu/drivers/BUILD\n  - tools/gpu/drivers/install_driver.go\n  - tools/gpu/drivers/install_driver_test.go\n  - tools/gpu/main.go\n  - tools/grpc_extra_deps.patch\n  - tools/install_containerd.sh\n  - tools/ioctl_sniffer/sniffer/BUILD\n  - tools/ioctl_sniffer/sniffer/sniffer.go\n  - tools/nogo/defs.bzl\n  - tools/nvidia_driver_differ/BUILD\n  - tools/nvidia_driver_differ/parser/BUILD\n  - tools/nvidia_driver_differ/parser/auxiliary_files.go\n  - tools/nvidia_driver_differ/parser/runner.go\n  - tools/nvidia_driver_differ/parser/sources.go\n  - tools/nvidia_driver_differ/run_differ.go\n  - tools/profiletool/profiletool.go\n  - tools/rules_cgo.patch\n  - tools/rules_go_export.patch\n  - tools/rules_go_facts.patch\n  - tools/rules_go_sdk.patch\n  - website/BUILD

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="5",
    task_type="coding",
    review_level="no-review",
    base="c822fc9ed0da955b08bd6b0d0483ae844355cb6a",
    test="128211909518e94a57659411be3aac4140d29fc6",
    golden="128211909518e94a57659411be3aac4140d29fc6",
)
def gvisor_saverestore_deleted_fd(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="c822fc9ed0da955b08bd6b0d0483ae844355cb6a",
            test="128211909518e94a57659411be3aac4140d29fc6",
            golden="128211909518e94a57659411be3aac4140d29fc6",
            jest_test_files=[".buildkite/hooks/pre-command", ".buildkite/pgo.yaml", ".buildkite/pipeline.yaml", ".buildkite/release.yaml", ".buildkite/scripts/pgo/commit-update.sh", ".buildkite/scripts/pgo/maybe-skip.sh", ".github/workflows/build.yml", ".github/workflows/codeql.yml", ".github/workflows/go.yml", "Makefile", "SECURITY.md", "WORKSPACE", "external/tools/plugin-stack/plugin-stack.BUILD", "g3doc/architecture_guide/BUILD", "g3doc/architecture_guide/intro_to_gvisor.md", "g3doc/architecture_guide/isolation_with_gvisor.svg", "g3doc/architecture_guide/isolation_with_linux_security_primitives.svg", "g3doc/architecture_guide/isolation_with_virtualization.svg", "g3doc/user_guide/containerd/configuration.md", "g3doc/user_guide/filesystem.md", "g3doc/user_guide/gpu.md", "g3doc/user_guide/tutorials/docker-in-gke-sandbox.md", "g3doc/user_guide/tutorials/docker-in-gvisor.md", "g3doc/user_guide/tutorials/falco.md", "g3doc/user_guide/tutorials/knative.md", "go.mod", "go.sum", "images/basic/docker/Dockerfile", "images/basic/filecap/Dockerfile", "images/basic/integrationtest/Dockerfile", "images/basic/integrationtest/tcp_stress_server.c", "images/gpu/cuda-tests-12-8/Dockerfile", "images/gpu/cuda-tests-12-8/cuda_malloc.cu", "images/gpu/cuda-tests-12-8/cuda_test_util.h", "images/gpu/cuda-tests-12-8/install_go.sh", "images/gpu/cuda-tests-12-8/list_features.cu", "images/gpu/cuda-tests-12-8/list_features.sh", "images/gpu/cuda-tests-12-8/list_sample_tests.sh", "images/gpu/cuda-tests-12-8/run_sample.go", "images/gpu/cuda-tests-12-8/run_smoke.sh", "images/gpu/cuda-tests-12-8/unsupported_ioctl.cc", "images/gpu/cuda-tests/Dockerfile", "images/gpu/cuda-tests/run_sample.go", "images/gpu/nccl-tests/Dockerfile", "nogo.yaml", "pkg/abi/linux/BUILD", "pkg/abi/linux/capability.go", "pkg/abi/linux/ioctl.go", "pkg/abi/linux/ioctl_tun.go", "pkg/abi/linux/ip.go", "pkg/abi/linux/netlink.go", "pkg/abi/linux/netlink_netfilter.go", "pkg/abi/linux/nf_tables.go", "pkg/abi/linux/seccomp.go", "pkg/abi/linux/signal.go", "pkg/abi/linux/socket.go", "pkg/abi/linux/tcp.go", "pkg/abi/linux/vfio.go", "pkg/abi/linux/xattr.go", "pkg/abi/nvgpu/classes.go", "pkg/abi/nvgpu/ctrl.go", "pkg/abi/nvgpu/frontend.go", "pkg/abi/nvgpu/nvgpu.go", "pkg/abi/nvgpu/status.go", "pkg/abi/nvgpu/uvm.go", "pkg/abi/tpu/tpu.go", "pkg/aio/BUILD", "pkg/aio/aio.go", "pkg/compressio/compressio.go", "pkg/compressio/compressio_test.go", "pkg/compressio/nocompressio.go", "pkg/compressio/nocompressio_test.go", "pkg/context/context.go", "pkg/cpuid/static_amd64.go", "pkg/eventfd/BUILD", "pkg/eventfd/eventfd.go", "pkg/eventfd/eventfd_unsafe.go", "pkg/goid/BUILD", "pkg/goid/goid_123_amd64.s", "pkg/goid/goid_123_arm64.s", "pkg/goid/goid_125_amd64.s", "pkg/goid/goid_125_arm64.s", "pkg/gomaxprocs/BUILD", "pkg/gomaxprocs/gomaxprocs.go", "pkg/gomaxprocs/gomaxprocs_test.go", "pkg/gvisordetect/BUILD", "pkg/gvisordetect/gvisordetect.go", "pkg/hostarch/BUILD", "pkg/hostarch/memory_type.go", "pkg/hosttid/BUILD", "pkg/hosttid/hosttid_124_amd64.s", "pkg/hosttid/hosttid_124_arm64.s", "pkg/hosttid/hosttid_125_amd64.s", "pkg/hosttid/hosttid_125_arm64.s", "pkg/lisafs/BUILD", "pkg/lisafs/connection.go", "pkg/lisafs/handlers.go", "pkg/lisafs/testsuite/BUILD", "pkg/lisafs/testsuite/testsuite.go", "pkg/p9/BUILD", "pkg/p9/buffer.go", "pkg/p9/client.go", "pkg/p9/client_file.go", "pkg/p9/client_test.go", "pkg/p9/file.go", "pkg/p9/handlers.go", "pkg/p9/messages.go", "pkg/p9/messages_test.go", "pkg/p9/p9.go", "pkg/p9/p9_test.go", "pkg/p9/p9test/BUILD", "pkg/p9/p9test/client_test.go", "pkg/p9/p9test/p9test.go", "pkg/p9/path_tree.go", "pkg/p9/server.go", "pkg/p9/transport.go", "pkg/p9/transport_flipcall.go", "pkg/p9/transport_test.go", "pkg/p9/version.go", "pkg/p9/version_test.go", "pkg/ring0/kernel_amd64.go", "pkg/ring0/pagetables/pagetables_aarch64.go", "pkg/ring0/pagetables/pagetables_amd64_test.go", "pkg/ring0/pagetables/pagetables_arm64_test.go", "pkg/ring0/pagetables/pagetables_x86.go", "pkg/ring0/x86.go", "pkg/seccomp/victim/seccomp_test_victim.go", "pkg/sentry/arch/fpu/fpu_amd64.s", "pkg/sentry/control/BUILD", "pkg/sentry/control/control.proto", "pkg/sentry/control/fs.go", "pkg/sentry/control/lifecycle.go", "pkg/sentry/control/proc.go", "pkg/sentry/control/state.go", "pkg/sentry/control/state_impl.go", "pkg/sentry/devices/memdev/null.go", "pkg/sentry/devices/nvproxy/BUILD", "pkg/sentry/devices/nvproxy/README.md", "pkg/sentry/devices/nvproxy/frontend.go", "pkg/sentry/devices/nvproxy/frontend_mmap.go", "pkg/sentry/devices/nvproxy/frontend_mmap_unsafe.go", "pkg/sentry/devices/nvproxy/frontend_unsafe.go", "pkg/sentry/devices/nvproxy/nvconf/BUILD", "pkg/sentry/devices/nvproxy/nvconf/version.go", "pkg/sentry/devices/nvproxy/nvproxy.go", "pkg/sentry/devices/nvproxy/nvproxy_driver_parity_test.go", "pkg/sentry/devices/nvproxy/nvproxy_test.go", "pkg/sentry/devices/nvproxy/object.go", "pkg/sentry/devices/nvproxy/save_restore.go", "pkg/sentry/devices/nvproxy/save_restore_impl.go", "pkg/sentry/devices/nvproxy/seccomp_filters.go", "pkg/sentry/devices/nvproxy/uvm.go", "pkg/sentry/devices/nvproxy/uvm_mmap.go", "pkg/sentry/devices/nvproxy/uvm_unsafe.go", "pkg/sentry/devices/nvproxy/version.go", "pkg/sentry/devices/tpuproxy/accel/accel_fd_mmap.go", "pkg/sentry/devices/tpuproxy/seccomp_filter.go", "pkg/sentry/devices/tpuproxy/vfio/BUILD", "pkg/sentry/devices/tpuproxy/vfio/pci_device_fd.go", "pkg/sentry/devices/tpuproxy/vfio/pci_device_fd_mmap.go", "pkg/sentry/devices/tpuproxy/vfio/save_restore.go", "pkg/sentry/devices/tpuproxy/vfio/tpu_fd.go", "pkg/sentry/devices/tpuproxy/vfio/tpu_fd_mmap.go", "pkg/sentry/devices/tpuproxy/vfio/vfio.go", "pkg/sentry/devices/tpuproxy/vfio/vfio_fd.go", "pkg/sentry/devices/tpuproxy/vfio/vfio_fd_mmap.go", "pkg/sentry/devices/ttydev/ttydev.go", "pkg/sentry/devices/tundev/BUILD", "pkg/sentry/devices/tundev/tundev.go", "pkg/sentry/fdcollector/BUILD", "pkg/sentry/fdcollector/fdcollector.go", "pkg/sentry/fsimpl/devpts/line_discipline.go", "pkg/sentry/fsimpl/devpts/master.go", "pkg/sentry/fsimpl/devpts/queue.go", "pkg/sentry/fsimpl/devpts/replica.go", "pkg/sentry/fsimpl/devpts/terminal.go", "pkg/sentry/fsimpl/erofs/regular_file.go", "pkg/sentry/fsimpl/eventfd/BUILD", "pkg/sentry/fsimpl/eventfd/eventfd.go", "pkg/sentry/fsimpl/eventfd/save_restore.go", "pkg/sentry/fsimpl/fuse/inode.go", "pkg/sentry/fsimpl/gofer/BUILD", "pkg/sentry/fsimpl/gofer/dentry_impl.go", "pkg/sentry/fsimpl/gofer/directfs_dentry.go", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/lisafs_dentry.go", "pkg/sentry/fsimpl/gofer/regular_file.go", "pkg/sentry/fsimpl/gofer/save_restore.go", "pkg/sentry/fsimpl/gofer/special_file.go", "pkg/sentry/fsimpl/host/host.go", "pkg/sentry/fsimpl/host/tty.go", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/kernfs/kernfs.go", "pkg/sentry/fsimpl/kernfs/mmap_util.go", "pkg/sentry/fsimpl/overlay/BUILD", "pkg/sentry/fsimpl/overlay/directory.go", "pkg/sentry/fsimpl/overlay/filesystem.go", "pkg/sentry/fsimpl/overlay/overlay.go", "pkg/sentry/fsimpl/proc/filesystem.go", "pkg/sentry/fsimpl/proc/proc_impl.go", "pkg/sentry/fsimpl/proc/task.go", "pkg/sentry/fsimpl/proc/task_files.go", "pkg/sentry/fsimpl/proc/task_net.go", "pkg/sentry/fsimpl/sys/BUILD", "pkg/sentry/fsimpl/sys/pci.go", "pkg/sentry/fsimpl/sys/save_restore.go", "pkg/sentry/fsimpl/sys/sys.go", "pkg/sentry/fsimpl/testutil/kernel.go", "pkg/sentry/fsimpl/tmpfs/BUILD", "pkg/sentry/fsimpl/tmpfs/filesystem.go", "pkg/sentry/fsimpl/tmpfs/regular_file.go", "pkg/sentry/fsimpl/tmpfs/tar.go", "pkg/sentry/fsimpl/tmpfs/tmpfs.go", "pkg/sentry/fsutil/file_range_set.go", "pkg/sentry/fsutil/host_file_mapper.go", "pkg/sentry/fsutil/precise_host_file_mapper.go", "pkg/sentry/kernel/BUILD", "pkg/sentry/kernel/auth/BUILD", "pkg/sentry/kernel/auth/capability_set.go", "pkg/sentry/kernel/auth/capability_set_test.go", "pkg/sentry/kernel/auth/credentials.go", "pkg/sentry/kernel/auth/id_map.go", "pkg/sentry/kernel/auth/user_namespace.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/kernel_restore.go", "pkg/sentry/kernel/pending_signals.go", "pkg/sentry/kernel/ptrace.go", "pkg/sentry/kernel/syslog.go", "pkg/sentry/kernel/task.go", "pkg/sentry/kernel/task_block.go", "pkg/sentry/kernel/task_cgroup.go", "pkg/sentry/kernel/task_clone.go", "pkg/sentry/kernel/task_exec.go", "pkg/sentry/kernel/task_exit.go", "pkg/sentry/kernel/task_identity.go", "pkg/sentry/kernel/task_run.go", "pkg/sentry/kernel/task_sched.go", "pkg/sentry/kernel/task_signals.go", "pkg/sentry/kernel/task_syscall.go", "pkg/sentry/kernel/thread_group.go", "pkg/sentry/kernel/threads.go", "pkg/sentry/kernel/tty.go", "pkg/sentry/loader/elf.go", "pkg/sentry/loader/loader.go", "pkg/sentry/memmap/BUILD", "pkg/sentry/memmap/memmap.go", "pkg/sentry/mm/address_space.go", "pkg/sentry/mm/debug.go", "pkg/sentry/mm/io.go", "pkg/sentry/mm/syscalls.go", "pkg/sentry/pgalloc/BUILD", "pkg/sentry/pgalloc/pgalloc.go", "pkg/sentry/pgalloc/save_restore.go", "pkg/sentry/platform/kvm/BUILD", "pkg/sentry/platform/kvm/address_space.go", "pkg/sentry/platform/kvm/bluepill.go", "pkg/sentry/platform/kvm/bluepill_amd64.go", "pkg/sentry/platform/kvm/bluepill_amd64.s", "pkg/sentry/platform/kvm/bluepill_amd64_unsafe.go", "pkg/sentry/platform/kvm/bluepill_arm64.go", "pkg/sentry/platform/kvm/bluepill_arm64.s", "pkg/sentry/platform/kvm/bluepill_arm64_unsafe.go", "pkg/sentry/platform/kvm/bluepill_unsafe.go", "pkg/sentry/platform/kvm/filters.go", "pkg/sentry/platform/kvm/ioeventfd.go", "pkg/sentry/platform/kvm/ioeventfd_unsafe.go", "pkg/sentry/platform/kvm/kvm.go", "pkg/sentry/platform/kvm/kvm_const.go", "pkg/sentry/platform/kvm/kvm_const_arm64.go", "pkg/sentry/platform/kvm/kvm_safecopy_test.go", "pkg/sentry/platform/kvm/kvm_test.go", "pkg/sentry/platform/kvm/machine.go", "pkg/sentry/platform/kvm/machine_amd64.go", "pkg/sentry/platform/kvm/machine_amd64_unsafe.go", "pkg/sentry/platform/kvm/machine_arm64.go", "pkg/sentry/platform/kvm/machine_arm64_unsafe.go", "pkg/sentry/platform/kvm/physical_map.go", "pkg/sentry/platform/kvm/virtual_map.go", "pkg/sentry/platform/platform.go", "pkg/sentry/platform/ptrace/BUILD", "pkg/sentry/platform/ptrace/filters.go", "pkg/sentry/platform/ptrace/ptrace.go", "pkg/sentry/platform/ptrace/subprocess.go", "pkg/sentry/platform/systrap/BUILD", "pkg/sentry/platform/systrap/filters.go", "pkg/sentry/platform/systrap/shared_context.go", "pkg/sentry/platform/systrap/stub_unsafe.go", "pkg/sentry/platform/systrap/subprocess.go", "pkg/sentry/platform/systrap/subprocess_amd64.go", "pkg/sentry/platform/systrap/subprocess_arm64.go", "pkg/sentry/platform/systrap/subprocess_linux.go", "pkg/sentry/platform/systrap/syscall_thread.go", "pkg/sentry/platform/systrap/sysmsg/sighandler_amd64.c", "pkg/sentry/platform/systrap/sysmsg/sighandler_arm64.c", "pkg/sentry/platform/systrap/sysmsg/sysmsg.go", "pkg/sentry/platform/systrap/sysmsg/sysmsg.h", "pkg/sentry/platform/systrap/systrap.go", "pkg/sentry/seccheck/metadata.go", "pkg/sentry/socket/hostinet/socket_unsafe.go", "pkg/sentry/socket/hostinet/sockopt.go", "pkg/sentry/socket/netlink/netfilter/BUILD", "pkg/sentry/socket/netlink/netfilter/protocol.go", "pkg/sentry/socket/netlink/nlmsg/BUILD", "pkg/sentry/socket/netlink/nlmsg/message.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/netstack/packetmmap/endpoint.go", "pkg/sentry/socket/netstack/packetmmap/ring_buffer.go", "pkg/sentry/socket/netstack/socketopt_custom.go", "pkg/sentry/socket/netstack/tun.go", "pkg/sentry/socket/plugin/stack/stack.go", "pkg/sentry/state/BUILD", "pkg/sentry/state/state.go", "pkg/sentry/syscalls/linux/sys_prctl.go", "pkg/sentry/vfs/BUILD", "pkg/sentry/vfs/debug_impl.go", "pkg/sentry/vfs/filesystem.go", "pkg/sentry/vfs/memxattr/xattr.go", "pkg/sentry/vfs/mount.go", "pkg/sentry/vfs/permissions.go", "pkg/sentry/vfs/vfs.go", "pkg/sentry/watchdog/watchdog.go", "pkg/shim/v1/utils/BUILD", "pkg/shim/v1/utils/volumes.go", "pkg/shim/v1/utils/volumes_test.go", "pkg/sighandling/sighandling_linux_unsafe.go", "pkg/state/BUILD", "pkg/state/decode.go", "pkg/state/statefile/statefile.go", "pkg/state/statefile/statefile_test.go", "pkg/sync/BUILD", "pkg/sync/runtime_constants_go125.go", "pkg/sync/runtime_constants_not_go125.go", "pkg/sync/runtime_spinning_amd64.s", "pkg/sync/runtime_spinning_go125_amd64.s", "pkg/syserr/syserr.go", "pkg/tcpip/adapters/gonet/gonet_test.go", "pkg/tcpip/link/nested/nested.go", "pkg/tcpip/link/packetsocket/packetsocket.go", "pkg/tcpip/link/pipe/pipe.go", "pkg/tcpip/link/tun/BUILD", "pkg/tcpip/link/tun/device.go", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/nftables/BUILD", "pkg/tcpip/nftables/nft_bitwise.go", "pkg/tcpip/nftables/nft_byteorder.go", "pkg/tcpip/nftables/nft_comparison.go", "pkg/tcpip/nftables/nft_counter.go", "pkg/tcpip/nftables/nft_immediate.go", "pkg/tcpip/nftables/nft_last.go", "pkg/tcpip/nftables/nft_metaload.go", "pkg/tcpip/nftables/nft_metaset.go", "pkg/tcpip/nftables/nft_payload_load.go", "pkg/tcpip/nftables/nft_payload_set.go", "pkg/tcpip/nftables/nft_ranged.go", "pkg/tcpip/nftables/nft_route.go", "pkg/tcpip/nftables/nftables.go", "pkg/tcpip/nftables/nftables_test.go", "pkg/tcpip/nftables/nftables_types.go", "pkg/tcpip/nftables/nftinterp.go", "pkg/tcpip/nftables/nftinterp_test.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/addressable_endpoint_state.go", "pkg/tcpip/stack/nftables_types.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/multicast_forward_test.go", "pkg/tcpip/transport/packet/BUILD", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/packet/endpoint_state.go", "pkg/tcpip/transport/tcp/BUILD", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/dispatcher.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/forwarder.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/segment_queue.go", "pkg/tcpip/transport/tcp/snd.go", "pkg/tcpip/transport/udp/forwarder.go", "pkg/test/dockerutil/BUILD", "pkg/test/dockerutil/container.go", "pkg/test/dockerutil/exec.go", "pkg/test/dockerutil/gpu.go", "pkg/test/dockerutil/network.go", "pkg/test/testutil/testutil.go", "pkg/timing/BUILD", "pkg/timing/timing.go", "pkg/urpc/urpc.go", "runsc/boot/BUILD", "runsc/boot/autosave.go", "runsc/boot/controller.go", "runsc/boot/filter/config/config_main.go", "runsc/boot/gofer_conf.go", "runsc/boot/gofer_conf_test.go", "runsc/boot/loader.go", "runsc/boot/loader_test.go", "runsc/boot/mount_hints.go", "runsc/boot/mount_hints_test.go", "runsc/boot/network.go", "runsc/boot/restore.go", "runsc/boot/restore_impl.go", "runsc/boot/vfs.go", "runsc/cgroup/cgroup_v2.go", "runsc/cli/BUILD", "runsc/cli/cli_test.go", "runsc/cli/main.go", "runsc/cmd/BUILD", "runsc/cmd/boot.go", "runsc/cmd/capability.go", "runsc/cmd/capability_test.go", "runsc/cmd/checkpoint.go", "runsc/cmd/cmd.go", "runsc/cmd/do.go", "runsc/cmd/exec.go", "runsc/cmd/exec_test.go", "runsc/cmd/gofer.go", "runsc/cmd/restore.go", "runsc/cmd/run.go", "runsc/cmd/statefile.go", "runsc/cmd/tar.go", "runsc/cmd/util/tpu.go", "runsc/cmd/wait.go", "runsc/config/config.go", "runsc/config/config_test.go", "runsc/config/flags.go", "runsc/container/BUILD", "runsc/container/container.go", "runsc/container/container_test.go", "runsc/container/multi_container_test.go", "runsc/fsgofer/filter/config.go", "runsc/fsgofer/lisafs.go", "runsc/hostsettings/hostsettings.go", "runsc/profiles/data/go1.24.1-linux-amd64_kvm/ffmpeg.pgo.pkg_commithash", "runsc/profiles/data/go1.24.1-linux-amd64_kvm/ffmpeg.pgo.pprof.pb.gz", "runsc/profiles/data/go1.24.1-linux-amd64_systrap/ffmpeg.pgo.pkg_commithash", "runsc/profiles/data/go1.24.1-linux-amd64_systrap/ffmpeg.pgo.pprof.pb.gz", "runsc/sandbox/BUILD", "runsc/sandbox/network.go", "runsc/sandbox/sandbox.go", "runsc/specutils/BUILD", "runsc/specutils/fs.go", "runsc/specutils/namespace.go", "runsc/specutils/restore.go", "runsc/specutils/specutils.go", "runsc/specutils/specutils_test.go", "runsc/starttime/BUILD", "runsc/starttime/starttime.go", "shim/v2/BUILD", "shim/v2/main.go", "test/benchmarks/base/BUILD", "test/benchmarks/base/usage_test.go", "test/benchmarks/database/BUILD", "test/benchmarks/database/redis_test.go", "test/benchmarks/fs/BUILD", "test/benchmarks/network/BUILD", "test/benchmarks/network/httpd_test.go", "test/benchmarks/network/iperf_test.go", "test/benchmarks/network/nginx_test.go", "test/benchmarks/network/node_test.go", "test/benchmarks/network/ruby_test.go", "test/cmd/test_app/BUILD", "test/cmd/test_app/main.go", "test/e2e/BUILD", "test/e2e/exec_test.go", "test/e2e/integration_runtime_test.go", "test/e2e/integration_test.go", "test/gpu/BUILD", "test/gpu/cuda/BUILD", "test/gpu/cuda/cuda.go", "test/gpu/cuda_12_8_test.go", "test/gpu/cuda_test.go", "test/gpu/smoke_test.go", "test/gpu/sr_test.go", "test/image/image_test.go", "test/iptables/nftables_test.sh", "test/kubernetes/benchmarks/README.md", "test/kubernetes/benchmarks/nginx.go", "test/kubernetes/benchmarks/wordpress.go", "test/kubernetes/test_range_config.proto", "test/kubernetes/testcluster/objects.go", "test/kubernetes/testcluster/testcluster.go", "test/kubernetes/tests/BUILD", "test/kubernetes/tests/cuda_test.go", "test/kubernetes/tests/cuda_test_lib.go", "test/kubernetes/tests/driver_version.go", "test/kubernetes/tests/driver_version_test.go", "test/packetimpact/tests/tcp_syncookie_test.go", "test/root/BUILD", "test/root/main_test.go", "test/root/portforward_test.go", "test/root/runsc_test.go", "test/runner/BUILD", "test/runner/defs.bzl", "test/runner/main.go", "test/runtimes/exclude/java21.csv", "test/runtimes/proctor/lib/python.go", "test/syscalls/BUILD", "test/syscalls/linux/BUILD", "test/syscalls/linux/mmap.cc", "test/syscalls/linux/mount.cc", "test/syscalls/linux/open.cc", "test/syscalls/linux/packet_socket_dgram.cc", "test/syscalls/linux/packet_socket_raw.cc", "test/syscalls/linux/proc.cc", "test/syscalls/linux/ptrace.cc", "test/syscalls/linux/pty.cc", "test/syscalls/linux/raw_socket_hdrincl.cc", "test/syscalls/linux/rename.cc", "test/syscalls/linux/setns.cc", "test/syscalls/linux/socket_inet_loopback_isolated.cc", "test/syscalls/linux/socket_netdevice.cc", "test/syscalls/linux/socket_netlink_netfilter.cc", "test/syscalls/linux/socket_netlink_netfilter_util.cc", "test/syscalls/linux/socket_netlink_netfilter_util.h", "test/syscalls/linux/socket_netlink_route.cc", "test/syscalls/linux/socket_netlink_util.cc", "test/syscalls/linux/socket_netlink_util.h", "test/syscalls/linux/stat.cc", "test/syscalls/linux/tuntap.cc", "test/syscalls/linux/unlink.cc", "test/trace/trace_test.go", "test/util/BUILD", "test/util/fs_util.cc", "test/util/fs_util.h", "test/util/socket_util.h", "test/util/test_util.cc", "test/util/test_util.h", "tools/bazeldefs/BUILD", "tools/builkite-check-paths.sh", "tools/checklocks/README.md", "tools/go_generics/globals/globals_visitor.go", "tools/go_marshal/gomarshal/generator_interfaces.go", "tools/go_marshal/test/marshal_test.go", "tools/gpu/BUILD", "tools/gpu/drivers/BUILD", "tools/gpu/drivers/install_driver.go", "tools/gpu/drivers/install_driver_test.go", "tools/gpu/main.go", "tools/grpc_extra_deps.patch", "tools/install_containerd.sh", "tools/ioctl_sniffer/sniffer/BUILD", "tools/ioctl_sniffer/sniffer/sniffer.go", "tools/nogo/defs.bzl", "tools/nvidia_driver_differ/BUILD", "tools/nvidia_driver_differ/parser/BUILD", "tools/nvidia_driver_differ/parser/auxiliary_files.go", "tools/nvidia_driver_differ/parser/runner.go", "tools/nvidia_driver_differ/parser/sources.go", "tools/nvidia_driver_differ/run_differ.go", "tools/profiletool/profiletool.go", "tools/rules_cgo.patch", "tools/rules_go_export.patch", "tools/rules_go_facts.patch", "tools/rules_go_sdk.patch", "website/BUILD"],
        )
    ])

@problem(
    id="gvisor-forkpty-select-hang",
    description="""
Task: selecting a forkpty'ed master file descriptor does not return when the child process exits #9951
Type: Bug (Difficulty: 5/5)

Bug Description:
I think this is related to #9333.
If I:
Call forkpty()
In the child, wait a bit and exit
In the parent, select() to read data from the master file descriptor
The select() call will not return even after the child process exits, causing the program to hang indefinitely. In runc (and normal ubuntu), I believe the select() function call will return with the master file descriptor set, and attempting to read from the file descriptor will either return 0 bytes read or return an error (I forgot which).
I'm not sure what the "correct" behavior for what should happen is if a select()ed file descriptor is closed during the select() call; it seems like it's possible that this is undefined behavior: stackoverflow.com/questions/543541/what-does-select2-do-if-you-close2-a-file-descriptor-in-a-separate-thread Regardless, it seems like a nonzero number of programs rely on select() exiting when the file descriptor is closed, notably pty.spawn() in python.
As a workaround, the parent process can listen for SIGCHILD, which will cause select() to return with an error when the child exits.
I think this might be related to why #9333 hangs -- I believe pty.spawn() internally executes a select() function call on the master file descriptor that never returns.

Files to Modify:
  - pkg/sentry/fsimpl/devpts/line_discipline.go\n  - test/syscalls/linux/pty.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="5",
    task_type="coding",
    review_level="no-review",
    base="ca695a9e0855d91574f1f52bd442d3e4bdc8b2bf",
    test="cdededb79232594e754bed28f5a1f6bbd73595dd",
    golden="cdededb79232594e754bed28f5a1f6bbd73595dd",
)
def gvisor_forkpty_select_hang(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="ca695a9e0855d91574f1f52bd442d3e4bdc8b2bf",
            test="cdededb79232594e754bed28f5a1f6bbd73595dd",
            golden="cdededb79232594e754bed28f5a1f6bbd73595dd",
            jest_test_files=["pkg/sentry/fsimpl/devpts/line_discipline.go", "test/syscalls/linux/pty.cc"],
        )
    ])

@problem(
    id="gvisor-pty-ctrl-c",
    description="""
Task: Ctrl+C does not work in PTY's #9898
Type: Bug (Difficulty: 4/5)

Bug Description:
At Modal, we ran into an issue where Ctrl+C does not work consistently when a binary creates a new PTY.
Specifically, I created a script shell.c that:
Creates a PTY with forkpty()
In the child process, runs /bin/bash
In the parent process, pipes stdin/stdout to the pty's master file descriptor
When running shell.c, Ctrl+C stops working after the first command has finished executing in /bin/bash.
I do not observe this issue when running shell.c with runc.

Files to Modify:
  - pkg/sentry/kernel/thread_group.go\n  - test/syscalls/linux/pty.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="4",
    task_type="coding",
    review_level="no-review",
    base="ff8ea9b2b9776695809edac0a338e05f6aaaa058",
    test="f82d97c9ee1a120965d9ec589ca3de8dd547acb3",
    golden="f82d97c9ee1a120965d9ec589ca3de8dd547acb3",
)
def gvisor_pty_ctrl_c(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="ff8ea9b2b9776695809edac0a338e05f6aaaa058",
            test="f82d97c9ee1a120965d9ec589ca3de8dd547acb3",
            golden="f82d97c9ee1a120965d9ec589ca3de8dd547acb3",
            jest_test_files=["pkg/sentry/kernel/thread_group.go", "test/syscalls/linux/pty.cc"],
        )
    ])

@problem(
    id="gvisor-mongodb-uds-connect",
    description="""
Task: Unable to connect to sandbox-created Unix domain socket when waiting for connection using epoll_ctl #9848
Type: Bug (Difficulty: 5/5)

Bug Description:
I'm trying to run MongoDB using gVisor in a way that MongoDB will listen on a Unix-domain socket and a connection to it will be made outside of the sandbox. This simple setup does not work on any version of MongoDB I tried so far, but works on pretty much any other application I've tried.
This reproduces easily on the latest gVisor version (20231218.0), and happens also when invoked under podman or directly using runsc with the default OCI spec emitted by runsc spec with the addition of the following block under mounts:
        {            "destination": "/shared",            "type": "bind",            "source": "shared",            "options": [                "rbind"            ]        }

One thing I've noticed that is specific to MongoDB is that the UDS is marked non-blocking, and that the socket is wrapped using the ASIO library. I was able to reproduce this failure when writing a C program that mimics the behavior demonstrated by MongoDB, as observed by strace (see following comment). Another thing to note is that connecting to the shared socket from within the sandbox works as expected.
Any help or guidance will be highly appreciated.

I was able to further narrow it down, and create a simple C reproducer that demonstrates the issue. It seems as if MongoDB Unix-domain sockets are marked non-blocking, and then epoll_wait is used to wait for a new client (before calling accept). It also seems like MongoDB uses epoll_ctl to track the socket, and it does so immediately after creating the socket, and before calling bind on the socket. When re-ordering the calls, moving the epoll_ctl call after bind, everything seems to work perfectly. I'm not entirely certain what component in the gVisor code base is responsible for this, but I'll try and take a look.

Files to Modify:
  - pkg/fdnotifier/fdnotifier.go

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="5",
    task_type="coding",
    review_level="no-review",
    base="de71aae89aedec8e005c5999ab046d4d67677e91",
    test="5c8be5da4d34c74dcebb978cea44402a3d24e0c9",
    golden="65783256ca99c40e393182f8bae8aeb22a79997b",
)
def gvisor_mongodb_uds_connect(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="de71aae89aedec8e005c5999ab046d4d67677e91",
            test="5c8be5da4d34c74dcebb978cea44402a3d24e0c9",
            golden="65783256ca99c40e393182f8bae8aeb22a79997b",
            jest_test_files=["pkg/fdnotifier/fdnotifier.go"],
        )
    ])

@problem(
    id="gvisor-fchownat-opath",
    description="""
Task: fchownat not respecting AT_EMPTY_PATH on file descriptors opened with O_PATH #9453
Type: Bug (Difficulty: 3/5)

Bug Description:
apt-get install systemd was failing within gvisor, and using the debugger I think I've tracked it down to a failed fchownat syscall.
fchownat(0x4 /var/log/journal, 0x55937991a725 , 0x0, 0x66, 0x1000) = 0 (0x0) errno=9 (bad file number)
To implement the syscall gvisor is using the gvisor.dev/gvisor/pkg/sentry/vfs.opathFD FD implementation (which expectedly doesn't support the operation) even though the AT_EMPTY_PATH flag has been passed. Per fchownat (2) I think gvisor should operate on the file referred to be by the FD in order to fulfil the fchownat operation successfully.
The fix should not break utimensat(2) behavior. Linux explicitly disallows timestamp updates via O_PATH descriptors and returns EBADF.

Files to Modify:
  - pkg/sentry/syscalls/linux/sys_file.go\n  - test/syscalls/linux/chown.cc\n  - test/syscalls/linux/utimes.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="3",
    task_type="coding",
    review_level="no-review",
    base="41208411847841af2dbe9daa36189b35d191b9b2",
    test="f3de61deed6a01ac9d7d7d6a64cefc36f66fb59c",
    golden="f3de61deed6a01ac9d7d7d6a64cefc36f66fb59c",
)
def gvisor_fchownat_opath(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="41208411847841af2dbe9daa36189b35d191b9b2",
            test="f3de61deed6a01ac9d7d7d6a64cefc36f66fb59c",
            golden="f3de61deed6a01ac9d7d7d6a64cefc36f66fb59c",
            jest_test_files=["pkg/sentry/syscalls/linux/sys_file.go", "test/syscalls/linux/chown.cc", "test/syscalls/linux/utimes.cc"],
        )
    ])

@problem(
    id="gvisor-lseek-eof-boundary",
    description="""
Task: Incorrect EOF Boundary Handling for SEEK_DATA and SEEK_HOLE in Gofer Client
Type: Bug (Difficulty: 1/5)

Bug Description:
The gofer client�s implementation (pkg/sentry/fsimpl/gofer/) of lseek(2) incorrectly handled end-of-file (EOF) boundary conditions for SEEK_DATA and SEEK_HOLE. Specifically, when the seek offset was exactly equal to the file size, the implementation allowed the operation to succeed. Linux semantics require such calls to fail with ENXIO.

Files to Modify:
  - pkg/sentry/fsimpl/gofer/regular_file.go\n  - test/runtimes/proctor/lib/python.go\n  - test/syscalls/linux/lseek.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="1",
    task_type="coding",
    review_level="no-review",
    base="eed95da2755e7e7ebe017f4ad61496f4e9594bed",
    test="3b537e7f0c3900404f81ab3f5cc6cda6ab0d2392",
    golden="3b537e7f0c3900404f81ab3f5cc6cda6ab0d2392",
)
def gvisor_lseek_eof_boundary(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="eed95da2755e7e7ebe017f4ad61496f4e9594bed",
            test="3b537e7f0c3900404f81ab3f5cc6cda6ab0d2392",
            golden="3b537e7f0c3900404f81ab3f5cc6cda6ab0d2392",
            jest_test_files=["pkg/sentry/fsimpl/gofer/regular_file.go", "test/runtimes/proctor/lib/python.go", "test/syscalls/linux/lseek.cc"],
        )
    ])

@problem(
    id="gvisor-hardlink-cross-fs-panic",
    description="""
Task: Panic when creating hard link across filesystems
Type: Bug (Difficulty: 2/5)

Bug Description:
When trying to create a hard link a file across filesystems (example, create a file locally and try to hard link it into /sys/newfile), the gVisor sentry panics.

The panic message is:
panic: interface conversion: vfs.DentryImpl is *tmpfs.dentry, not kernfs.Dentry

This panic occurs at pkg/sentry/fsimpl/kernfs/filesystem.go:367

Files to Modify:
  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - test/syscalls/linux/link.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="2",
    task_type="coding",
    review_level="no-review",
    base="be42cbb51a57a9b8ef3c4e5e72f70e667d2c1633",
    test="1beb3e2b251df5b59d817d90831805ba7d44b7ff",
    golden="1beb3e2b251df5b59d817d90831805ba7d44b7ff",
)
def gvisor_hardlink_cross_fs_panic(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="be42cbb51a57a9b8ef3c4e5e72f70e667d2c1633",
            test="1beb3e2b251df5b59d817d90831805ba7d44b7ff",
            golden="1beb3e2b251df5b59d817d90831805ba7d44b7ff",
            jest_test_files=["pkg/sentry/fsimpl/kernfs/filesystem.go", "test/syscalls/linux/link.cc"],
        )
    ])

@problem(
    id="gvisor-symlink-root-panic",
    description="""
Task: Panic when creating symlink with target "/"
Type: Bug (Difficulty: 2/5)

Bug Description:
When trying to create a symlink with target "/", the gVisor sentry panics. The panic is:

panic: runtime error: index out of range [0] with length 0

Files to Modify:
  - pkg/sentry/fsimpl/gofer/dentry_impl.go\n  - pkg/sentry/fsimpl/gofer/lisafs_dentry.go\n  - pkg/sentry/vfs/resolving_path.go\n  - test/syscalls/linux/symlink.cc

Instructions:
1. Examine the source files in /home/ubuntu/repo/
2. Read the tests (look for *_test.go files and BUILD files) to understand expected behavior.
3. Fix the bug/implement the feature accordingly.
4. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
- DO NOT ADD ANY TIMEOUTS TO THE BAZEL BUILD/TEST COMMANDS USED FOR LOCAL VERIFICATION. LET IT TAKE ITS TIME TO COMPLETE.
""",
    hints=[],
    difficulty="2",
    task_type="coding",
    review_level="no-review",
    base="212fecc105a4b6a8eb6b50d89820395ed1fce9dd",
    test="fe562179fea178b4044a4a30fe60264e2a6fa869",
    golden="fe562179fea178b4044a4a30fe60264e2a6fa869",
)
def gvisor_symlink_root_panic(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="212fecc105a4b6a8eb6b50d89820395ed1fce9dd",
            test="fe562179fea178b4044a4a30fe60264e2a6fa869",
            golden="fe562179fea178b4044a4a30fe60264e2a6fa869",
            jest_test_files=["pkg/sentry/fsimpl/gofer/dentry_impl.go", "pkg/sentry/fsimpl/gofer/lisafs_dentry.go", "pkg/sentry/vfs/resolving_path.go", "test/syscalls/linux/symlink.cc"],
        )
    ])