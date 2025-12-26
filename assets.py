import git
import json
import os
import logging

# CONFIGURATION
# -----------------------------------------------------------------------------
REPO_PATH = "env/gvisor"  # Path to your local gVisor submodule
OUTPUT_PY = "src/hud_controller/extractors/gvisor_tasks1.py"
OUTPUT_JSON = "gvisor_benchmark1.json"

# LOGGING
# -----------------------------------------------------------------------------
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# THE DATA
# -----------------------------------------------------------------------------
TASKS_METADATA = [
    {
        "id": "gvisor-uds-epollet-mismatch",
        "title": "Unix Domain Socket Event Notification Mismatch with Linux (EPOLLET)",
        "description": "The current gVisor implementation of Unix domain socket notifications does not accurately replicate Linux's behavior, particularly regarding Edge-Triggered (EPOLLET) mode.\n\nIn gVisor, notifications for readability are only triggered when the receive queue transitions from empty to non-empty. Similarly, writability notifications are only triggered when the send buffer transitions from full to non-full.\n\nWhile the epoll documentation suggests that EPOLLET should only notify on state transitions (e.g., \"not-readable to readable\"), the Linux kernel's implementation for Unix domain sockets is more aggressive. In Linux, a readability notification is triggered on every successful send to a Unix socket, regardless of whether the queue was already non-empty. Popular applications like nginx rely on this specific Linux behavior; nginx may not read until EAGAIN or a short read, expecting subsequent incoming data to trigger another notification even if data was already present in the buffer.\n\nIn Linux (net/unix/af_unix.c), unix_stream_sendmsg calls sk_data_ready on the receiving socket for every message sent. This ensures that an epoll instance waiting on the receiver's file descriptor is notified of every incoming packet, even if the socket was already in a readable state.\n\nExpected Behavior\n- Readability: Every Enqueue operation on a Unix domain socket queue should signal that data is ready, rather than only signaling when the queue transitions from empty to non-empty.\n- Writability: A Dequeue operation should signal writability as long as the buffer is currently writable, ensuring that the sender is notified they can continue writing.",
        "difficulty": "3",
        "type": "Bug",
        "fix_commit": "a9bdef23522b5a2ff2a7ec07c3e0573885b46ecb",
        "test_commit": "aa8e121e8d3441e1356cfee11910648bc95cc61a",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-grep-dev-null-fail",
        "title": "grep to /dev/null randomly fails #9736",
        "description": "In an image based on the Heroku PHP CNB there's a check that runs httpd -t -D DUMP_MODULES | grep 'proxy_fcgi_module' > /dev/null to find out if a necessary module is loaded. That check randomly fails at runtime even though the module is there.\nUpon investigation, we found a remark on that specific incantation of grep not working in the compatibility docs. After doing some triaging, it seems like VFS2 is the culprit here. We're updating from an old version and have still ben using --vfs2=false in that old version. The issue doesn't exist there. When enabling --vfs2=true the old version produces the same behavior of failing.\nThe remark on grep not working in this scenario has been present since 2019. Is there a fundamental reason for why this can't work in gVisor? It feels like piping into grep to look for something and then not writing that to the output is a common enough pattern that's worth supporting.",
        "difficulty": "3",
        "type": "Bug",
        "fix_commit": "704543b8f338ad2a18a3ec5c89918f1016ad8b7c",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-faccessat-vfs2-ro",
        "title": "faccessat fails to check mount writability in VFS2",
        "description": "In the gVisor VFS2 implementation, the access family of system calls (faccessat, faccessat2, access) only verifies inode-level permissions. It does not check whether the underlying mount is marked as read-only.\n\nWhile a user might have the correct file-level permissions to write to a file, if that file resides on a read-only mount, any operation requesting write access (W_OK) should return EROFS (Read-only file system). Currently, gVisor's VFS2 implementations for several file systems—including gofer, tmpfs, kernfs, and overlay—permit W_OK checks on read-only mounts, which is inconsistent with Linux behavior.\n\nIn the Linux kernel, fs/open.c:do_faccessat() performs a check against the mount's flags. Even if the file's mode allows writing, the kernel returns EROFS if the mount is read-only. Linux does provide an exemption for \"special\" files (sockets, FIFOs, and device nodes) because \"writing\" to them typically refers to the underlying communication channel rather than the filesystem data itself; however, gVisor's existing open and VFS1 paths do not currently implement this exemption, so the VFS2 access implementation should remain consistent with gVisor's current behavior by enforcing the check globally.\n\nExpected Behavior: When calling faccessat (or related calls) with the W_OK flag:\n- The system should first check standard inode/credential permissions.\n- If permissions pass but W_OK is requested, the system must check if the mount (rp.Mount()) is read-only.\n- If the mount is read-only, the syscall must return EROFS.",
        "difficulty": "1",
        "type": "Bug",
        "fix_commit": "fa8f71f2ec5a5c701ac498b027915d39d8a0147f",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-epoll-deadlock-readiness",
        "title": "Deadlock in Epoll Due to Lock Inversion with FileDescription.Readiness()",
        "description": "A deadlock was identified in the gVisor epoll implementation (both VFS1 and VFS2) caused by a lock order circularity involving the internal epoll mutex and file description readiness checks.\n\nThe EpollInstance holds its primary lock (mu) while calling FileDescription.Readiness(). However, certain file implementations (such as signalfd or others involving complex synchronization) might acquire their own internal locks during a readiness check and potentially trigger a notification that tries to re-acquire the EpollInstance lock. This circular dependency creates a classic \"lock inversion\" deadlock scenario.\n\nReproduction: The issue is most reliably observed in high-concurrency scenarios involving signalfd. If you trigger frequent signal notifications (tgkill) while simultaneously calling epoll_wait on a signalfd, the sentry hangs as threads become deadlocked between the epoll lock and the signal delivery locks.",
        "difficulty": "4",
        "type": "Bug",
        "fix_commit": "5e6fc2f225c4c9811b6086578149be4944364dde",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-amd64-fp-signal",
        "title": "AMD64 Floating Point State Not Preserved in Signal Frames",
        "description": "On the AMD64 architecture, the sentry’s signal handling logic currently fails to correctly expose and restore the application's floating-point (FP) state during signal delivery and return.\n\nWhen a signal is delivered to a task, the kernel is expected to save the current CPU state, including floating-point registers (e.g., XMM registers via FXSAVE or XSAVE), onto the user’s signal stack within the ucontext_t structure. This allows the signal handler to inspect or even modify the interrupted context's registers. When the signal handler returns via sigreturn, the kernel should restore the registers from that stack frame back to the CPU.\n\nCurrently, the gVisor implementation does not populate the fpstate pointer in the signal frame with the actual register values. Instead, it maintains a separate internal side-channel for FP state, which prevents the application from:\n- Observing state: Signal handlers cannot read the values of floating-point registers that were active at the moment the signal was triggered.\n- Mutating state: Changes made by a signal handler to the fpregs in the provided ucontext are ignored. Upon sigreturn, the process resumes with its previous internal state rather than the modified state on the stack.\n- Clean execution: Signal handlers should ideally start with a reset/clean floating-point state to prevent data leakage or unexpected behavior within the handler.\n\nExpected Behavior The implementation should align with the standard Linux ABI for x86_64:\n- Signal Setup: The task's current floating-point state must be copied onto the user stack. The uc_mcontext.fpregs pointer must point to this valid state.\n- Signal Execution: The CPU's floating-point registers should be initialized to a clean state before the handler begins.\n- Signal Restore: During sigreturn, the system must copy the state back from the user stack into the task's context, ensuring the state is \"sanitized\" (i.e., verifying that reserved bits in control registers like MXCSR or XCR0 are not set to illegal values that would cause a processor fault).\n\nAcceptance Criteria\n- A signal handler must be able to read a known value from an XMM register via the ucontext argument.\n- A signal handler must be able to change a value in the ucontext's FP state, and that change must be reflected in the CPU registers after the handler returns.\n- The FP state must be correctly aligned on the stack according to architecture requirements (e.g., 16-byte or 64-byte alignment depending on whether XSAVE is used).",
        "difficulty": "4",
        "type": "Bug",
        "fix_commit": "44644d9c19499b9e32bedbf5ddca223e8f18002f",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-implement-faccessat2",
        "title": "Implement faccessat2(2) syscall",
        "description": "Implement faccessat2(2) syscall in gVisor. The gVisor sentry currently only supports faccessat(2) syscall.\n\nThe faccessat2(2) syscall additionally supports a flag argument. Add support for the following flags:\n- AT_EACCESS\n- AT_SYMLINK_NOFOLLOW\n- AT_EMPTY_PATH",
        "difficulty": "5",
        "type": "Feature",
        "fix_commit": "5ef032d4df2810ec9dfe2d8c9ed13f8cd4eb4a33",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-pipe-mm-deadlock",
        "title": "Deadlock due to Circular Lock Ordering between Pipe Mutex and Memory Manager",
        "description": "A lock inversion deadlock has been identified in the Sentry’s pipe implementation. The deadlock occurs when concurrent I/O operations involving pipes, regular files, and memory management tasks are executed simultaneously.\n\nThe root cause is an inconsistent ordering of Pipe.mu relative to other system locks. Specifically:\n- File/Pipe Operations: Certain paths (like splice) may acquire a regular file's mutex (to protect the file offset) and then attempt to acquire Pipe.mu.\n- Memory Management: I/O operations (Read/Write) typically acquire Pipe.mu first, but then trigger memory copying routines that acquire the Memory Manager's (MM) internal locks, such as activeMu, to pin or validate user pages.\n- Contention: If a third thread is performing an operation that requires exclusive access to the Memory Manager (like madvise(MADV_DONTNEED)), a circular dependency can form between the pipe's internal state and the memory subsystem.\n\nIn gVisor, there is a strict global lock hierarchy. When this hierarchy is violated, threads can become permanently stuck if Thread A holds Lock 1 and waits for Lock 2, while Thread B holds Lock 2 and waits for Lock 1.\n\nThe current implementation of Pipe.Read and Pipe.Write relies on high-level IOSequence methods (CopyOutFrom / CopyInTo). These methods are convenient but opaque; they may take memory management locks before calling Pipe.ReadToBlocks/Pipe.WriteFromBlocks implementations, that take Pipe.mu. This creates a scenario where Pipe.mu is held for a long duration and is ordered \"below\" memory management locks, which contradicts other paths in the kernel.\n\nExpected Behavior: The Pipe locking strategy must be consistent across all code paths. Specifically, Pipe.mu should be ordered before (above) other file-related mutexes and the Memory Manager's activeMu. To achieve this safely, the pipe's Read/Write logic should be refactored to perform the locking explicitly.\n\nReproducer: This issue can be reproduced in a \"stress\" environment with three threads:\n- A thread splicing from a file to a pipe.\n- A thread reading from that file.\n- A thread repeatedly calling madvise to force MM lock contention.",
        "difficulty": "2",
        "type": "Bug",
        "fix_commit": "8e22ce50198bef6ce182cb1426b012400a348ef3",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-gofer-namelen",
        "title": "VFS2 Gofer implementation does not always set statfs::f_namelen",
        "description": "VFS2 Gofer implementation (in pkg/sentry/fsimpl/gofer/ directory) does not always set statfs::f_namelen.\nIf the remote fiilesystem does not provide Namelen information, then it should default to `maxFilenameLen`.",
        "difficulty": "1",
        "type": "Bug",
        "fix_commit": "12480f1c4b49234a3761856e40d4d122695b610f",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-eventfd-write-len",
        "title": "eventfd writes do not strictly enforce 8-byte count",
        "description": "The current eventfd implementation in gVisor is too permissive regarding the size of the buffer passed during a write operation.\n\nHistorically, the Linux kernel allowed users to write buffers larger than 8 bytes to an eventfd file descriptor, simply ignoring any data beyond the first 8 bytes. However, to prevent the accidental input of illegal strings and to ensure stricter API compliance, recent Linux kernels (starting with version 6.9) have tightened this check. In these newer versions, any attempt to write a buffer that is not exactly 8 bytes results in an error.\n\nCurrently, gVisor only rejects writes smaller than 8 bytes but continues to allow writes larger than 8 bytes. This discrepancy can lead to application behavior differences when moving workloads between gVisor and modern Linux hosts.\n\nReference Behavior (Linux) As of Linux 6.9 (commit d31563b5f9bb), eventfd_write strictly validates the count parameter.\n- If count < 8: Returns EINVAL.\n- If count > 8: Returns EINVAL.\n- If count == 8: Proceeds with the write.\n\nExpected Behavior: The eventfd write implementation should be updated to match the strict enforcement found in modern Linux. Any write operation where the source buffer length is anything other than exactly 8 bytes must be rejected immediately.\n\nNote that \"big reads\" remain unaffected, as Linux still permits reading more than 8 bytes from an eventfd (where only the first 8 bytes are populated).",
        "difficulty": "1",
        "type": "Bug",
        "fix_commit": "a2af0eaa541296d5c0641947240de9ed382f2746",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-saverestore-deleted-fd",
        "title": "Save/Restore Fails for Open File Descriptors to Deleted Files and Directories",
        "description": "The filesystem save/restore mechanism does not correctly handle cases where an application holds open file descriptors to files or directories that have been deleted prior to checkpointing. As a result, checkpoint or restore operations can fail, or restored applications may observe incorrect filesystem state. This issue affects writable gofer-backed filesystems and manifests across several related edge cases involving deleted filesystem objects that remain accessible via open file descriptors.\n\nOn Linux, deleting (unlinking or removing) a file or directory does not immediately invalidate existing open file descriptors. Processes may continue to read from, write to, or otherwise interact with these objects until the last reference is closed. A correct checkpoint/restore implementation must preserve this behavior across save and restore boundaries.\n\nThe existing implementation exhibits multiple failures in these scenarios:\n1. Deleted Objects Are Not Serializable\n2. Loss of File Data for Deleted Files\n3. Directories Are Not Supported\n4. Path Reuse Conflicts During Restore\n5. Nested Deleted Directories\n6. Incorrect Handle Rebinding\n\nThis issue only occurs when running gVisor with --overlay2=none flag.",
        "difficulty": "5",
        "type": "Feature",
        "fix_commit": "128211909518e94a57659411be3aac4140d29fc6",
        "buggy_commit": "c822fc9ed0da955b08bd6b0d0483ae844355cb6a"
    },
    {
        "id": "gvisor-forkpty-select-hang",
        "title": "selecting a forkpty'ed master file descriptor does not return when the child process exits #9951",
        "description": "I think this is related to #9333.\nIf I:\nCall forkpty()\nIn the child, wait a bit and exit\nIn the parent, select() to read data from the master file descriptor\nThe select() call will not return even after the child process exits, causing the program to hang indefinitely. In runc (and normal ubuntu), I believe the select() function call will return with the master file descriptor set, and attempting to read from the file descriptor will either return 0 bytes read or return an error (I forgot which).\nI'm not sure what the \"correct\" behavior for what should happen is if a select()ed file descriptor is closed during the select() call; it seems like it's possible that this is undefined behavior: stackoverflow.com/questions/543541/what-does-select2-do-if-you-close2-a-file-descriptor-in-a-separate-thread Regardless, it seems like a nonzero number of programs rely on select() exiting when the file descriptor is closed, notably pty.spawn() in python.\nAs a workaround, the parent process can listen for SIGCHILD, which will cause select() to return with an error when the child exits.\nI think this might be related to why #9333 hangs -- I believe pty.spawn() internally executes a select() function call on the master file descriptor that never returns.",
        "difficulty": "5",
        "type": "Bug",
        "fix_commit": "cdededb79232594e754bed28f5a1f6bbd73595dd",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-pty-ctrl-c",
        "title": "Ctrl+C does not work in PTY's #9898",
        "description": "At Modal, we ran into an issue where Ctrl+C does not work consistently when a binary creates a new PTY.\nSpecifically, I created a script shell.c that:\nCreates a PTY with forkpty()\nIn the child process, runs /bin/bash\nIn the parent process, pipes stdin/stdout to the pty's master file descriptor\nWhen running shell.c, Ctrl+C stops working after the first command has finished executing in /bin/bash.\nI do not observe this issue when running shell.c with runc.",
        "difficulty": "4",
        "type": "Bug",
        "fix_commit": "f82d97c9ee1a120965d9ec589ca3de8dd547acb3",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-mongodb-uds-connect",
        "title": "Unable to connect to sandbox-created Unix domain socket when waiting for connection using epoll_ctl #9848",
        "description": "I'm trying to run MongoDB using gVisor in a way that MongoDB will listen on a Unix-domain socket and a connection to it will be made outside of the sandbox. This simple setup does not work on any version of MongoDB I tried so far, but works on pretty much any other application I've tried.\nThis reproduces easily on the latest gVisor version (20231218.0), and happens also when invoked under podman or directly using runsc with the default OCI spec emitted by runsc spec with the addition of the following block under mounts:\n        {            \"destination\": \"/shared\",            \"type\": \"bind\",            \"source\": \"shared\",            \"options\": [                \"rbind\"            ]        }\n\nOne thing I've noticed that is specific to MongoDB is that the UDS is marked non-blocking, and that the socket is wrapped using the ASIO library. I was able to reproduce this failure when writing a C program that mimics the behavior demonstrated by MongoDB, as observed by strace (see following comment). Another thing to note is that connecting to the shared socket from within the sandbox works as expected.\nAny help or guidance will be highly appreciated.\n\nI was able to further narrow it down, and create a simple C reproducer that demonstrates the issue. It seems as if MongoDB Unix-domain sockets are marked non-blocking, and then epoll_wait is used to wait for a new client (before calling accept). It also seems like MongoDB uses epoll_ctl to track the socket, and it does so immediately after creating the socket, and before calling bind on the socket. When re-ordering the calls, moving the epoll_ctl call after bind, everything seems to work perfectly. I'm not entirely certain what component in the gVisor code base is responsible for this, but I'll try and take a look.",
        "difficulty": "5",
        "type": "Bug",
        "fix_commit": "65783256ca99c40e393182f8bae8aeb22a79997b",
        "test_commit": "5c8be5da4d34c74dcebb978cea44402a3d24e0c9",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-fchownat-opath",
        "title": "fchownat not respecting AT_EMPTY_PATH on file descriptors opened with O_PATH #9453",
        "description": "apt-get install systemd was failing within gvisor, and using the debugger I think I've tracked it down to a failed fchownat syscall.\nfchownat(0x4 /var/log/journal, 0x55937991a725 , 0x0, 0x66, 0x1000) = 0 (0x0) errno=9 (bad file number)\nTo implement the syscall gvisor is using the gvisor.dev/gvisor/pkg/sentry/vfs.opathFD FD implementation (which expectedly doesn't support the operation) even though the AT_EMPTY_PATH flag has been passed. Per fchownat (2) I think gvisor should operate on the file referred to be by the FD in order to fulfil the fchownat operation successfully.\nThe fix should not break utimensat(2) behavior. Linux explicitly disallows timestamp updates via O_PATH descriptors and returns EBADF.",
        "difficulty": "3",
        "type": "Bug",
        "fix_commit": "f3de61deed6a01ac9d7d7d6a64cefc36f66fb59c",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-lseek-eof-boundary",
        "title": "Incorrect EOF Boundary Handling for SEEK_DATA and SEEK_HOLE in Gofer Client",
        "description": "The gofer client’s implementation (pkg/sentry/fsimpl/gofer/) of lseek(2) incorrectly handled end-of-file (EOF) boundary conditions for SEEK_DATA and SEEK_HOLE. Specifically, when the seek offset was exactly equal to the file size, the implementation allowed the operation to succeed. Linux semantics require such calls to fail with ENXIO.",
        "difficulty": "1",
        "type": "Bug",
        "fix_commit": "3b537e7f0c3900404f81ab3f5cc6cda6ab0d2392",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-hardlink-cross-fs-panic",
        "title": "Panic when creating hard link across filesystems",
        "description": "When trying to create a hard link a file across filesystems (example, create a file locally and try to hard link it into /sys/newfile), the gVisor sentry panics.\n\nThe panic message is:\npanic: interface conversion: vfs.DentryImpl is *tmpfs.dentry, not kernfs.Dentry\n\nThis panic occurs at pkg/sentry/fsimpl/kernfs/filesystem.go:367",
        "difficulty": "2",
        "type": "Bug",
        "fix_commit": "1beb3e2b251df5b59d817d90831805ba7d44b7ff",
        "buggy_commit": "parent"
    },
    {
        "id": "gvisor-symlink-root-panic",
        "title": "Panic when creating symlink with target \"/\"",
        "description": "When trying to create a symlink with target \"/\", the gVisor sentry panics. The panic is:\n\npanic: runtime error: index out of range [0] with length 0",
        "difficulty": "2",
        "type": "Bug",
        "fix_commit": "fe562179fea178b4044a4a30fe60264e2a6fa869",
        "buggy_commit": "parent"
    }
]

def resolve_commit_and_files(repo, task):
    """
    1. Resolves 'parent' to actual SHA.
    2. Diffs the commits to find modified files.
    """
    fix_sha = task['fix_commit']
    
    # 1. Resolve Buggy SHA
    if task['buggy_commit'] == "parent":
        # Ask git for the parent SHA
        buggy_commit_obj = repo.commit(f"{fix_sha}^")
        buggy_sha = buggy_commit_obj.hexsha
    else:
        buggy_sha = task['buggy_commit']

    # 2. Find Modified Files
    if "manual_files" in task:
        files = task['manual_files']
    else:
        # Git diff to find what changed between buggy and fix
        fix_commit_obj = repo.commit(fix_sha)
        buggy_commit_obj = repo.commit(buggy_sha)
        diff_index = buggy_commit_obj.diff(fix_commit_obj)
        
        files = []
        for diff in diff_index:
            if diff.b_path:
                files.append(diff.b_path)
    
    return buggy_sha, files

def main():
    if not os.path.exists(REPO_PATH):
        logger.error(f"Repository not found at {REPO_PATH}")
        return

    repo = git.Repo(REPO_PATH)
    logger.info(f"Opened repo at {REPO_PATH}")

    processed_tasks = []

    # --- PROCESSING LOOP ---
    for t in TASKS_METADATA:
        try:
            resolved_buggy_sha, files = resolve_commit_and_files(repo, t)
            
            t['resolved_buggy_sha'] = resolved_buggy_sha
            t['resolved_files'] = files
            processed_tasks.append(t)
            
            logger.info(f"[{t['id']}] Resolved Buggy SHA: {resolved_buggy_sha[:8]}")
            logger.info(f"[{t['id']}] Detected Files: {files}")
            
        except Exception as e:
            logger.error(f"Failed to process {t['id']}: {e}")

    # --- GENERATE PYTHON FILE ---
    py_content = """import logging
from hud_controller.spec import EnvironmentState, Grade, problem
from hud_controller.graders import AgentPatchGrader

logger = logging.getLogger(__name__)

# AUTOMATICALLY GENERATED TASK FILE
"""

    for t in processed_tasks:
        file_list_str = "\\n".join([f"  - {f}" for f in t['resolved_files']])
        # Use test_commit if specified, otherwise fall back to fix_commit
        fix_sha = t['fix_commit']
        test_sha = t.get('test_commit', fix_sha)
        buggy_sha = t['resolved_buggy_sha']
        
        py_content += f"""
@problem(
    id="{t['id']}",
    description=\"\"\"
Task: {t['title']}
Type: {t['type']} (Difficulty: {t['difficulty']}/5)

Bug Description:
{t['description']}

Files to Modify:
{file_list_str}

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
\"\"\",
    hints=[],
    difficulty="{t['difficulty']}",
    task_type="coding",
    review_level="no-review",
    base="{buggy_sha}",
    test="{test_sha}",
    golden="{fix_sha}",
)
def {t['id'].replace('-', '_')}(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="{buggy_sha}",
            test="{test_sha}",
            golden="{fix_sha}",
            jest_test_files={json.dumps(t['resolved_files'])},
        )
    ])
"""

    os.makedirs(os.path.dirname(OUTPUT_PY), exist_ok=True)
    with open(OUTPUT_PY, "w") as f:
        f.write(py_content)
    logger.info(f"Generated {OUTPUT_PY}")

    # --- GENERATE BENCHMARK JSON ---
    json_tasks = []
    for t in processed_tasks:
        file_list_md = "\n".join([f"- `{f}`" for f in t['resolved_files']])
        
        prompt = f"""## Task: {t['title']}
### Description
{t['description']}

### Files to Modify
{file_list_md}

### Instructions
1. Read the bug description above.
2. Examine the source files in `/home/ubuntu/repo/`.
3. Analyze the test files. In gVisor, tests are defined in `BUILD` files alongside the Go code (e.g., `go_test` rules).
4. Fix the bug/implement the feature accordingly.
5. **VERIFY LOCALLY:**
   - **Recommended:** Use Bazel to run tests.
     - **Find the right target first:** Use `bazel query 'kind(test, //path/to/package/...)'` to see valid test targets.
     - **Syscall Tests:** Look for targets in `//test/syscalls` ending in `_runsc_systrap_directfs` (e.g., `bazel test //test/syscalls:fcntl_test_runsc_systrap_directfs`).
     - **Unit Tests:** Run `bazel test //pkg/sentry/vfs:file_description_test`.
   - **Alternative:** You may try `go test ./pkg/...` if the package doesn't rely heavily on generated CGo/Bazel headers, but **Bazel is the source of truth**.
6. Once you're confident with all your fixes, you can opt to create a summary of the changes made (do this once only).
7. **SUBMIT:** Call the `evaluate()` grader (`grade_problem`) to test your changes and evaluate your score.

### 🛑 CRITICAL INSTRUCTIONS - READ CAREFULLY BEFORE BEGINNING 🛑

#### 1. ONE SHOT SUBMISSION
* **You can only call `evaluate()` ONCE at the end of your coding session.**
* This is your final submission.
* **Do not** use `grade_problem` to debug. Use local tools (Bazel/Go) instead.

#### 2. USE LOCAL TOOLS
* Use the bash tool to run `bazel test` or `bazel build` as much as you need before submitting.
* Verify your logic on a small sample before applying broadly.

#### 3. SECURITY & SCOPE
* **ONLY** modify the source files listed above.
* **DO NOT** touch `go.mod`, `go.sum`, `BUILD` files (unless necessary for the fix), hidden `.git` directories, or build scripts.

### Repository Location
`/home/ubuntu/repo/` (Google gVisor)
"""

        json_tasks.append({
            "id": t['id'],
            "prompt": prompt,
            "mcp_config": {
                "local": {
                    "command": "docker",
                    "args": [
                        "run", "--rm", "-i",
                        "-v", "${CWD}/src/hud_controller/extractors:/evaluation/src/hud_controller/extractors",
                        "gvisor-env:0.1.0"
                    ]
                }
            },
            "setup_tool": {"name": "setup_problem", "arguments": {"problem_id": t['id']}},
            "evaluate_tool": {"name": "grade_problem", "arguments": {"problem_id": t['id']}}
        })

    with open(OUTPUT_JSON, "w") as f:
        json.dump(json_tasks, f, indent=2)
    logger.info(f"Generated {OUTPUT_JSON}")

if __name__ == "__main__":
    main()