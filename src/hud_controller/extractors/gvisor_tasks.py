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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
3. Modify the source files to fix the bug.
4. **VERIFY LOCALLY:** - You are explicitly ALLOWED and ENCOURAGED to run `bazel test //...` or `bazel test //pkg/path:target` in the terminal to verify your fix locally.
   - You can also attempt `go test ./pkg/...` if appropriate.
5. **ONE SHOT SUBMISSION:** You can only call `evaluate()` (`grade_problem`) **ONCE** at the very end. This is your final submission.

CRITICAL RULES (READ CAREFULLY BEFORE BEGINNING):
- DIRECT EDITING: Use `str_replace_editor` or `sed` to edit files directly.
- **USE LOCAL TOOLS:** Use the bash tool to run `bazel build` and `bazel test` as much as you need before submitting.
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
