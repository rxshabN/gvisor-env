import logging
from hud_controller.spec import EnvironmentState, Grade, problem
from hud_controller.graders import AgentPatchGrader

logger = logging.getLogger(__name__)

# AUTOMATICALLY GENERATED FROM hud_tasks.json

@problem(
    id="gvisor-4363011",
    description="""

Task: gvisor-4363011
Bug: Support privileged executables inside the sandbox

Files to Modify:
  - Makefile\n  - images/basic/sudo/Dockerfile\n  - pkg/sentry/control/proc.go\n  - pkg/sentry/kernel/auth/capability_set.go\n  - pkg/sentry/kernel/auth/capability_set_test.go\n  - pkg/sentry/kernel/auth/context.go\n  - pkg/sentry/kernel/fs_context.go\n  - pkg/sentry/kernel/g3doc/run_states.dot\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/ptrace.go\n  - pkg/sentry/kernel/seccomp.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/kernel/task_clone.go\n  - pkg/sentry/kernel/task_exec.go\n  - pkg/sentry/kernel/task_exit.go\n  - pkg/sentry/kernel/task_identity.go\n  - pkg/sentry/kernel/task_image.go\n  - pkg/sentry/kernel/task_start.go\n  - pkg/sentry/kernel/task_syscall.go\n  - pkg/sentry/kernel/thread_group.go\n  - pkg/sentry/loader/loader.go\n  - pkg/sentry/syscalls/linux/BUILD\n  - pkg/sentry/syscalls/linux/sys_mount.go\n  - pkg/sentry/syscalls/linux/sys_prctl.go\n  - pkg/sentry/syscalls/linux/sys_seccomp.go\n  - pkg/sentry/syscalls/linux/sys_thread.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/mount.go\n  - pkg/test/dockerutil/container.go\n  - runsc/boot/loader.go\n  - runsc/boot/mount_hints.go\n  - runsc/boot/vfs.go\n  - runsc/cmd/exec.go\n  - runsc/config/config.go\n  - runsc/config/flags.go\n  - runsc/container/container_test.go\n  - runsc/specutils/specutils.go\n  - test/e2e/exec_test.go\n  - test/e2e/integration_test.go\n  - test/rtnetlink/linux/rtnetlink_test.sh\n  - test/runner/main.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/exec.cc\n  - test/syscalls/linux/exec_check_creds.cc\n  - test/syscalls/linux/ptrace.cc\n  - test/syscalls/linux/seccomp.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="040777766f38d6b2f3a943f8d8844397cbe1cac7",
    test="436301196a800b64fe5777d38e0fbb0a9293cfff", 
    golden="436301196a800b64fe5777d38e0fbb0a9293cfff",
)
def gvisor_4363011(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="040777766f38d6b2f3a943f8d8844397cbe1cac7",
            test="436301196a800b64fe5777d38e0fbb0a9293cfff", 
            golden="436301196a800b64fe5777d38e0fbb0a9293cfff",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["Makefile", "images/basic/sudo/Dockerfile", "pkg/sentry/control/proc.go", "pkg/sentry/kernel/auth/capability_set.go", "pkg/sentry/kernel/auth/capability_set_test.go", "pkg/sentry/kernel/auth/context.go", "pkg/sentry/kernel/fs_context.go", "pkg/sentry/kernel/g3doc/run_states.dot", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/ptrace.go", "pkg/sentry/kernel/seccomp.go", "pkg/sentry/kernel/task.go", "pkg/sentry/kernel/task_clone.go", "pkg/sentry/kernel/task_exec.go", "pkg/sentry/kernel/task_exit.go", "pkg/sentry/kernel/task_identity.go", "pkg/sentry/kernel/task_image.go", "pkg/sentry/kernel/task_start.go", "pkg/sentry/kernel/task_syscall.go", "pkg/sentry/kernel/thread_group.go", "pkg/sentry/loader/loader.go", "pkg/sentry/syscalls/linux/BUILD", "pkg/sentry/syscalls/linux/sys_mount.go", "pkg/sentry/syscalls/linux/sys_prctl.go", "pkg/sentry/syscalls/linux/sys_seccomp.go", "pkg/sentry/syscalls/linux/sys_thread.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/mount.go", "pkg/test/dockerutil/container.go", "runsc/boot/loader.go", "runsc/boot/mount_hints.go", "runsc/boot/vfs.go", "runsc/cmd/exec.go", "runsc/config/config.go", "runsc/config/flags.go", "runsc/container/container_test.go", "runsc/specutils/specutils.go", "test/e2e/exec_test.go", "test/e2e/integration_test.go", "test/rtnetlink/linux/rtnetlink_test.sh", "test/runner/main.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/exec.cc", "test/syscalls/linux/exec_check_creds.cc", "test/syscalls/linux/ptrace.cc", "test/syscalls/linux/seccomp.cc"], 
        )
    ])

@problem(
    id="gvisor-80f8acf",
    description="""

Task: gvisor-80f8acf
Bug: Use github.com/moby/sys/capability in gVisor.

Files to Modify:
  - WORKSPACE\n  - go.mod\n  - go.sum\n  - pkg/lisafs/testsuite/BUILD\n  - pkg/lisafs/testsuite/testsuite.go\n  - runsc/boot/BUILD\n  - runsc/boot/loader.go\n  - runsc/boot/loader_test.go\n  - runsc/cmd/BUILD\n  - runsc/cmd/boot.go\n  - runsc/cmd/capability.go\n  - runsc/cmd/capability_test.go\n  - runsc/sandbox/BUILD\n  - runsc/sandbox/sandbox.go\n  - runsc/specutils/BUILD\n  - runsc/specutils/namespace.go\n  - test/root/BUILD\n  - test/root/main_test.go\n  - test/root/portforward_test.go\n  - test/runner/BUILD\n  - test/runner/main.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="22ef76efa9bfe8bbfd4332c40462b147a6f87e1c",
    test="80f8acf25c28606d2c214cc2f5a886aa7b134f3f", 
    golden="80f8acf25c28606d2c214cc2f5a886aa7b134f3f",
)
def gvisor_80f8acf(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="22ef76efa9bfe8bbfd4332c40462b147a6f87e1c",
            test="80f8acf25c28606d2c214cc2f5a886aa7b134f3f", 
            golden="80f8acf25c28606d2c214cc2f5a886aa7b134f3f",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["WORKSPACE", "go.mod", "go.sum", "pkg/lisafs/testsuite/BUILD", "pkg/lisafs/testsuite/testsuite.go", "runsc/boot/BUILD", "runsc/boot/loader.go", "runsc/boot/loader_test.go", "runsc/cmd/BUILD", "runsc/cmd/boot.go", "runsc/cmd/capability.go", "runsc/cmd/capability_test.go", "runsc/sandbox/BUILD", "runsc/sandbox/sandbox.go", "runsc/specutils/BUILD", "runsc/specutils/namespace.go", "test/root/BUILD", "test/root/main_test.go", "test/root/portforward_test.go", "test/runner/BUILD", "test/runner/main.go"], 
        )
    ])

@problem(
    id="gvisor-f010ae0",
    description="""

Task: gvisor-f010ae0
Bug: Fix a few typos

Files to Modify:
  - .codespellrc\n  - Makefile\n  - WORKSPACE\n  - pkg/sentry/kernel/auth/capability_set_test.go\n  - pkg/sentry/kernel/kernel_restore.go\n  - pkg/sentry/platform/platform.go\n  - pkg/sentry/seccheck/sinks/remote/test/server.go\n  - pkg/sentry/socket/netlink/route/protocol.go\n  - pkg/sentry/socket/netstack/stack.go\n  - pkg/sentry/socket/plugin/stack/notifier.go\n  - pkg/tcpip/stack/bridge.go\n  - pkg/tcpip/stack/registration.go\n  - runsc/BUILD\n  - runsc/boot/portforward/portforward_hostinet.go\n  - runsc/boot/portforward/portforward_hostinet_test.go\n  - runsc/boot/procfs/dump.go\n  - runsc/boot/vfs.go\n  - runsc/cgroup/systemd_test.go\n  - runsc/cmd/boot.go\n  - runsc/cmd/debug.go\n  - runsc/cmd/do.go\n  - runsc/cmd/gofer.go\n  - runsc/cmd/install.go\n  - runsc/cmd/mitigate.go\n  - runsc/cmd/portforward.go\n  - runsc/cmd/statefile.go\n  - runsc/config/config.go\n  - runsc/container/console_test.go\n  - runsc/container/container_test.go\n  - runsc/container/gofer_to_host_rpc.go\n  - runsc/container/multi_container_test.go\n  - runsc/container/shared_volume_test.go\n  - runsc/container/trace_test.go\n  - runsc/mitigate/mitigate.go\n  - runsc/sandbox/sandbox.go\n  - runsc/sandbox/xdp.go\n  - runsc/specutils/specutils.go\n  - test/README.md\n  - test/benchmarks/base/size_test.go\n  - test/benchmarks/database/redis_test.go\n  - test/benchmarks/harness/harness.go\n  - test/benchmarks/network/httpd_test.go\n  - test/benchmarks/network/nginx_test.go\n  - test/benchmarks/network/node_test.go\n  - test/benchmarks/tcp/tcp_proxy.go\n  - test/benchmarks/tools/sysbench.go\n  - test/e2e/exec_test.go\n  - test/iptables/filter_input.go\n  - test/iptables/filter_output.go\n  - test/kubernetes/benchmarks/startup.go\n  - test/kubernetes/test_range_config.proto\n  - test/kubernetes/tests/hello.go\n  - test/runtimes/runner/lib/lib.go\n  - test/syscalls/README.md\n  - test/syscalls/linux/cgroup.cc\n  - test/syscalls/linux/exec_binary.cc\n  - test/syscalls/linux/flock.cc\n  - test/syscalls/linux/fork.cc\n  - test/syscalls/linux/inotify.cc\n  - test/syscalls/linux/memfd.cc\n  - test/syscalls/linux/mknod.cc\n  - test/syscalls/linux/mq.cc\n  - test/syscalls/linux/packet_socket_dgram.cc\n  - test/syscalls/linux/packet_socket_raw.cc\n  - test/syscalls/linux/partial_bad_buffer.cc\n  - test/syscalls/linux/pivot_root.cc\n  - test/syscalls/linux/poll.cc\n  - test/syscalls/linux/prctl_setuid.cc\n  - test/syscalls/linux/proc.cc\n  - test/syscalls/linux/proc_net.cc\n  - test/syscalls/linux/proc_net_tcp.cc\n  - test/syscalls/linux/proc_net_unix.cc\n  - test/syscalls/linux/raw_socket_hdrincl.cc\n  - test/syscalls/linux/raw_socket_icmp.cc\n  - test/syscalls/linux/semaphore.cc\n  - test/syscalls/linux/sendfile_socket.cc\n  - test/syscalls/linux/sigprocmask.cc\n  - test/syscalls/linux/socket_capability.cc\n  - test/syscalls/linux/socket_generic_test_cases.cc\n  - test/syscalls/linux/socket_inet_loopback.cc\n  - test/syscalls/linux/socket_ip_unbound.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound.cc\n  - test/syscalls/linux/socket_netlink_route.cc\n  - test/syscalls/linux/socket_netlink_util.h\n  - test/syscalls/linux/socket_unix_stream.cc\n  - test/syscalls/linux/tcp_socket.cc\n  - test/syscalls/linux/tuntap.cc\n  - test/syscalls/linux/utimes.cc\n  - test/trace/trace_test.go\n  - test/trace/workload/workload.cc\n  - test/util/socket_util.h\n  - tools/bazeldefs/defs.bzl\n  - tools/checkconst/checkconst.go\n  - tools/checklocks/README.md\n  - tools/checklocks/analysis.go\n  - tools/checklocks/state.go\n  - tools/checklocks/test/incompat.go\n  - tools/github/main.go\n  - tools/go_branch.sh\n  - tools/go_generics/defs.bzl\n  - tools/go_generics/go_merge/main.go\n  - tools/go_marshal/README.md\n  - tools/go_marshal/analysis/analysis_unsafe.go\n  - tools/go_marshal/defs.bzl\n  - tools/go_marshal/gomarshal/generator.go\n  - tools/go_marshal/gomarshal/generator_interfaces.go\n  - tools/go_marshal/gomarshal/generator_interfaces_primitive_newtype.go\n  - tools/go_marshal/gomarshal/generator_interfaces_struct.go\n  - tools/go_marshal/gomarshal/util.go\n  - tools/go_marshal/test/marshal_test.go\n  - tools/gvisor2pcap/main.go\n  - tools/images.mk\n  - tools/nogo/check/check.go\n  - tools/nogo/cli/cli.go\n  - tools/nogo/config/config.go\n  - tools/stucktasks/stucktasks.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="8bdf76c5ca71893f136299388993e8f3c7ae0657",
    test="f010ae01ac61b6ab0f68692e244b7be268809e80", 
    golden="f010ae01ac61b6ab0f68692e244b7be268809e80",
)
def gvisor_f010ae0(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="8bdf76c5ca71893f136299388993e8f3c7ae0657",
            test="f010ae01ac61b6ab0f68692e244b7be268809e80", 
            golden="f010ae01ac61b6ab0f68692e244b7be268809e80",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=[".codespellrc", "Makefile", "WORKSPACE", "pkg/sentry/kernel/auth/capability_set_test.go", "pkg/sentry/kernel/kernel_restore.go", "pkg/sentry/platform/platform.go", "pkg/sentry/seccheck/sinks/remote/test/server.go", "pkg/sentry/socket/netlink/route/protocol.go", "pkg/sentry/socket/netstack/stack.go", "pkg/sentry/socket/plugin/stack/notifier.go", "pkg/tcpip/stack/bridge.go", "pkg/tcpip/stack/registration.go", "runsc/BUILD", "runsc/boot/portforward/portforward_hostinet.go", "runsc/boot/portforward/portforward_hostinet_test.go", "runsc/boot/procfs/dump.go", "runsc/boot/vfs.go", "runsc/cgroup/systemd_test.go", "runsc/cmd/boot.go", "runsc/cmd/debug.go", "runsc/cmd/do.go", "runsc/cmd/gofer.go", "runsc/cmd/install.go", "runsc/cmd/mitigate.go", "runsc/cmd/portforward.go", "runsc/cmd/statefile.go", "runsc/config/config.go", "runsc/container/console_test.go", "runsc/container/container_test.go", "runsc/container/gofer_to_host_rpc.go", "runsc/container/multi_container_test.go", "runsc/container/shared_volume_test.go", "runsc/container/trace_test.go", "runsc/mitigate/mitigate.go", "runsc/sandbox/sandbox.go", "runsc/sandbox/xdp.go", "runsc/specutils/specutils.go", "test/README.md", "test/benchmarks/base/size_test.go", "test/benchmarks/database/redis_test.go", "test/benchmarks/harness/harness.go", "test/benchmarks/network/httpd_test.go", "test/benchmarks/network/nginx_test.go", "test/benchmarks/network/node_test.go", "test/benchmarks/tcp/tcp_proxy.go", "test/benchmarks/tools/sysbench.go", "test/e2e/exec_test.go", "test/iptables/filter_input.go", "test/iptables/filter_output.go", "test/kubernetes/benchmarks/startup.go", "test/kubernetes/test_range_config.proto", "test/kubernetes/tests/hello.go", "test/runtimes/runner/lib/lib.go", "test/syscalls/README.md", "test/syscalls/linux/cgroup.cc", "test/syscalls/linux/exec_binary.cc", "test/syscalls/linux/flock.cc", "test/syscalls/linux/fork.cc", "test/syscalls/linux/inotify.cc", "test/syscalls/linux/memfd.cc", "test/syscalls/linux/mknod.cc", "test/syscalls/linux/mq.cc", "test/syscalls/linux/packet_socket_dgram.cc", "test/syscalls/linux/packet_socket_raw.cc", "test/syscalls/linux/partial_bad_buffer.cc", "test/syscalls/linux/pivot_root.cc", "test/syscalls/linux/poll.cc", "test/syscalls/linux/prctl_setuid.cc", "test/syscalls/linux/proc.cc", "test/syscalls/linux/proc_net.cc", "test/syscalls/linux/proc_net_tcp.cc", "test/syscalls/linux/proc_net_unix.cc", "test/syscalls/linux/raw_socket_hdrincl.cc", "test/syscalls/linux/raw_socket_icmp.cc", "test/syscalls/linux/semaphore.cc", "test/syscalls/linux/sendfile_socket.cc", "test/syscalls/linux/sigprocmask.cc", "test/syscalls/linux/socket_capability.cc", "test/syscalls/linux/socket_generic_test_cases.cc", "test/syscalls/linux/socket_inet_loopback.cc", "test/syscalls/linux/socket_ip_unbound.cc", "test/syscalls/linux/socket_ipv4_udp_unbound.cc", "test/syscalls/linux/socket_netlink_route.cc", "test/syscalls/linux/socket_netlink_util.h", "test/syscalls/linux/socket_unix_stream.cc", "test/syscalls/linux/tcp_socket.cc", "test/syscalls/linux/tuntap.cc", "test/syscalls/linux/utimes.cc", "test/trace/trace_test.go", "test/trace/workload/workload.cc", "test/util/socket_util.h", "tools/bazeldefs/defs.bzl", "tools/checkconst/checkconst.go", "tools/checklocks/README.md", "tools/checklocks/analysis.go", "tools/checklocks/state.go", "tools/checklocks/test/incompat.go", "tools/github/main.go", "tools/go_branch.sh", "tools/go_generics/defs.bzl", "tools/go_generics/go_merge/main.go", "tools/go_marshal/README.md", "tools/go_marshal/analysis/analysis_unsafe.go", "tools/go_marshal/defs.bzl", "tools/go_marshal/gomarshal/generator.go", "tools/go_marshal/gomarshal/generator_interfaces.go", "tools/go_marshal/gomarshal/generator_interfaces_primitive_newtype.go", "tools/go_marshal/gomarshal/generator_interfaces_struct.go", "tools/go_marshal/gomarshal/util.go", "tools/go_marshal/test/marshal_test.go", "tools/gvisor2pcap/main.go", "tools/images.mk", "tools/nogo/check/check.go", "tools/nogo/cli/cli.go", "tools/nogo/config/config.go", "tools/stucktasks/stucktasks.go"], 
        )
    ])

@problem(
    id="gvisor-113b24b",
    description="""

Task: gvisor-113b24b
Bug: netstack: move TCP state to tcp package and cleanup probe

Files to Modify:
  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/transport/tcp/BUILD\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/cubic.go\n  - pkg/tcpip/transport/tcp/cubic_test.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/rack.go\n  - pkg/tcpip/transport/tcp/rcv.go\n  - pkg/tcpip/transport/tcp/snd.go\n  - pkg/tcpip/transport/tcp/state.go\n  - pkg/tcpip/transport/tcp/test/e2e/BUILD\n  - pkg/tcpip/transport/tcp/test/e2e/tcp_rack_test.go\n  - pkg/tcpip/transport/tcp/test/e2e/tcp_sack_test.go\n  - pkg/tcpip/transport/tcp/test/e2e/tcp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - test/benchmarks/tcp/tcp_proxy.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="c6c3c2d98c058a5af5e561e889e9409d652e090b",
    test="113b24b4324c999a39a1aab6ccb4ac2258651bad", 
    golden="113b24b4324c999a39a1aab6ccb4ac2258651bad",
)
def gvisor_113b24b(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="c6c3c2d98c058a5af5e561e889e9409d652e090b",
            test="113b24b4324c999a39a1aab6ccb4ac2258651bad", 
            golden="113b24b4324c999a39a1aab6ccb4ac2258651bad",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/stack.go", "pkg/tcpip/transport/tcp/BUILD", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/cubic.go", "pkg/tcpip/transport/tcp/cubic_test.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/rack.go", "pkg/tcpip/transport/tcp/rcv.go", "pkg/tcpip/transport/tcp/snd.go", "pkg/tcpip/transport/tcp/state.go", "pkg/tcpip/transport/tcp/test/e2e/BUILD", "pkg/tcpip/transport/tcp/test/e2e/tcp_rack_test.go", "pkg/tcpip/transport/tcp/test/e2e/tcp_sack_test.go", "pkg/tcpip/transport/tcp/test/e2e/tcp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "test/benchmarks/tcp/tcp_proxy.go"], 
        )
    ])

@problem(
    id="gvisor-e13cf36",
    description="""

Task: gvisor-e13cf36
Bug: Update all GPU tests to use the ioctl sniffer.

Files to Modify:
  - Makefile\n  - images/basic/cuda-vector-add/Dockerfile\n  - images/gpu/pytorch/Dockerfile.x86_64\n  - images/gpu/stable-diffusion-xl/Dockerfile.x86_64\n  - test/gpu/cuda_test.go\n  - test/gpu/ffmpeg_test.go\n  - test/gpu/nccl_test.go\n  - test/gpu/ollama/ollama.go\n  - test/gpu/pytorch_test.go\n  - test/gpu/smoke_test.go\n  - test/gpu/sr_test.go\n  - test/gpu/stablediffusion/stablediffusion.go\n  - test/gpu/vllm/vllm_test.go\n  - test/kubernetes/benchmarks/stablediffusion_test.go\n  - tools/ioctl_sniffer/run_sniffer.go\n  - tools/ioctl_sniffer/sniffer/sniffer.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="d18a726e963cf2cdb300012ff2e5ce082b0df66a",
    test="e13cf36ad71b72c7237f53024bf021acf4ab6b20", 
    golden="e13cf36ad71b72c7237f53024bf021acf4ab6b20",
)
def gvisor_e13cf36(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d18a726e963cf2cdb300012ff2e5ce082b0df66a",
            test="e13cf36ad71b72c7237f53024bf021acf4ab6b20", 
            golden="e13cf36ad71b72c7237f53024bf021acf4ab6b20",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["Makefile", "images/basic/cuda-vector-add/Dockerfile", "images/gpu/pytorch/Dockerfile.x86_64", "images/gpu/stable-diffusion-xl/Dockerfile.x86_64", "test/gpu/cuda_test.go", "test/gpu/ffmpeg_test.go", "test/gpu/nccl_test.go", "test/gpu/ollama/ollama.go", "test/gpu/pytorch_test.go", "test/gpu/smoke_test.go", "test/gpu/sr_test.go", "test/gpu/stablediffusion/stablediffusion.go", "test/gpu/vllm/vllm_test.go", "test/kubernetes/benchmarks/stablediffusion_test.go", "tools/ioctl_sniffer/run_sniffer.go", "tools/ioctl_sniffer/sniffer/sniffer.go"], 
        )
    ])

@problem(
    id="gvisor-0cf77c0",
    description="""

Task: gvisor-0cf77c0
Bug: all: remove use io/ioutil deprecated package & fix some deprecated thing

Files to Modify:
  - pkg/coretag/coretag.go\n  - pkg/cpuid/cpuid_parse_test.go\n  - pkg/cpuid/native_amd64.go\n  - pkg/cpuid/native_arm64.go\n  - pkg/fdchannel/fdchannel_test.go\n  - pkg/gohacks/gohacks_test.go\n  - pkg/lisafs/testsuite/testsuite.go\n  - pkg/p9/transport.go\n  - pkg/p9/transport_test.go\n  - pkg/safecopy/safecopy_test.go\n  - pkg/seccomp/seccomp_test.go\n  - pkg/secio/secio_test.go\n  - pkg/sentry/hostcpu/hostcpu.go\n  - pkg/sentry/platform/mmap_min_addr.go\n  - pkg/sentry/seccheck/sinks/remote/test/server.go\n  - pkg/sentry/socket/hostinet/stack.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/shim/runsc/state.go\n  - pkg/shim/runsccmd/runsc.go\n  - pkg/shim/utils/utils.go\n  - pkg/shim/utils/volumes_test.go\n  - pkg/state/pretty/pretty.go\n  - pkg/tcpip/link/sharedmem/queuepair.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/stack/transport_demuxer_test.go\n  - pkg/tcpip/transport/tcp/test/e2e/tcp_test.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - pkg/test/dockerutil/container.go\n  - pkg/test/dockerutil/dockerutil.go\n  - pkg/test/dockerutil/profile_test.go\n  - pkg/test/testutil/testutil.go\n  - pkg/unet/unet_test.go\n  - runsc/cgroup/cgroup.go\n  - runsc/cgroup/cgroup_test.go\n  - runsc/cgroup/cgroup_v2.go\n  - runsc/cgroup/cgroup_v2_test.go\n  - runsc/cli/main.go\n  - runsc/cmd/boot.go\n  - runsc/cmd/delete_test.go\n  - runsc/cmd/do.go\n  - runsc/cmd/exec.go\n  - runsc/cmd/gofer_test.go\n  - runsc/cmd/install.go\n  - runsc/cmd/mitigate.go\n  - runsc/cmd/portforward.go\n  - runsc/container/container.go\n  - runsc/container/container_test.go\n  - runsc/container/metric_server_test.go\n  - runsc/container/multi_container_test.go\n  - runsc/container/shared_volume_test.go\n  - runsc/container/state_file.go\n  - runsc/container/trace_test.go\n  - runsc/metricserver/metricserver.go\n  - runsc/mitigate/mitigate_test.go\n  - runsc/specutils/specutils.go\n  - test/cmd/test_app/fds.go\n  - test/cmd/test_app/main.go\n  - test/e2e/integration_runtime_test.go\n  - test/e2e/integration_test.go\n  - test/fsstress/fsstress_test.go\n  - test/image/image_test.go\n  - test/root/cgroup_test.go\n  - test/root/chroot_test.go\n  - test/root/crictl_test.go\n  - test/root/runsc_test.go\n  - test/runner/main.go\n  - test/runtimes/proctor/lib/lib_test.go\n  - test/uds/uds.go\n  - tools/checkconst/checkconst.go\n  - tools/checkescape/checkescape.go\n  - tools/github/main.go\n  - tools/github/reviver/reviver.go\n  - tools/go_generics/main.go\n  - tools/parsers/parser_main.go\n  - webhook/pkg/injector/certs.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="41c56d467bd3d7680f69f1e5a4bd897f7b52df00",
    test="0cf77c02f8ac88a9f1fa327d51bac321abaf1efb", 
    golden="0cf77c02f8ac88a9f1fa327d51bac321abaf1efb",
)
def gvisor_0cf77c0(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="41c56d467bd3d7680f69f1e5a4bd897f7b52df00",
            test="0cf77c02f8ac88a9f1fa327d51bac321abaf1efb", 
            golden="0cf77c02f8ac88a9f1fa327d51bac321abaf1efb",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/coretag/coretag.go", "pkg/cpuid/cpuid_parse_test.go", "pkg/cpuid/native_amd64.go", "pkg/cpuid/native_arm64.go", "pkg/fdchannel/fdchannel_test.go", "pkg/gohacks/gohacks_test.go", "pkg/lisafs/testsuite/testsuite.go", "pkg/p9/transport.go", "pkg/p9/transport_test.go", "pkg/safecopy/safecopy_test.go", "pkg/seccomp/seccomp_test.go", "pkg/secio/secio_test.go", "pkg/sentry/hostcpu/hostcpu.go", "pkg/sentry/platform/mmap_min_addr.go", "pkg/sentry/seccheck/sinks/remote/test/server.go", "pkg/sentry/socket/hostinet/stack.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/shim/runsc/state.go", "pkg/shim/runsccmd/runsc.go", "pkg/shim/utils/utils.go", "pkg/shim/utils/volumes_test.go", "pkg/state/pretty/pretty.go", "pkg/tcpip/link/sharedmem/queuepair.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/stack/transport_demuxer_test.go", "pkg/tcpip/transport/tcp/test/e2e/tcp_test.go", "pkg/tcpip/transport/udp/udp_test.go", "pkg/test/dockerutil/container.go", "pkg/test/dockerutil/dockerutil.go", "pkg/test/dockerutil/profile_test.go", "pkg/test/testutil/testutil.go", "pkg/unet/unet_test.go", "runsc/cgroup/cgroup.go", "runsc/cgroup/cgroup_test.go", "runsc/cgroup/cgroup_v2.go", "runsc/cgroup/cgroup_v2_test.go", "runsc/cli/main.go", "runsc/cmd/boot.go", "runsc/cmd/delete_test.go", "runsc/cmd/do.go", "runsc/cmd/exec.go", "runsc/cmd/gofer_test.go", "runsc/cmd/install.go", "runsc/cmd/mitigate.go", "runsc/cmd/portforward.go", "runsc/container/container.go", "runsc/container/container_test.go", "runsc/container/metric_server_test.go", "runsc/container/multi_container_test.go", "runsc/container/shared_volume_test.go", "runsc/container/state_file.go", "runsc/container/trace_test.go", "runsc/metricserver/metricserver.go", "runsc/mitigate/mitigate_test.go", "runsc/specutils/specutils.go", "test/cmd/test_app/fds.go", "test/cmd/test_app/main.go", "test/e2e/integration_runtime_test.go", "test/e2e/integration_test.go", "test/fsstress/fsstress_test.go", "test/image/image_test.go", "test/root/cgroup_test.go", "test/root/chroot_test.go", "test/root/crictl_test.go", "test/root/runsc_test.go", "test/runner/main.go", "test/runtimes/proctor/lib/lib_test.go", "test/uds/uds.go", "tools/checkconst/checkconst.go", "tools/checkescape/checkescape.go", "tools/github/main.go", "tools/github/reviver/reviver.go", "tools/go_generics/main.go", "tools/parsers/parser_main.go", "webhook/pkg/injector/certs.go"], 
        )
    ])

@problem(
    id="gvisor-a557331",
    description="""

Task: gvisor-a557331
Bug: Add explicit huge page and memory recycling support to pgalloc.MemoryFile.

Files to Modify:
  - g3doc/user_guide/production.md\n  - nogo.yaml\n  - pkg/sentry/contexttest/contexttest.go\n  - pkg/sentry/fsimpl/gofer/regular_file.go\n  - pkg/sentry/fsimpl/testutil/BUILD\n  - pkg/sentry/fsimpl/testutil/kernel.go\n  - pkg/sentry/fsimpl/tmpfs/regular_file.go\n  - pkg/sentry/fsutil/file_range_set.go\n  - pkg/sentry/hostmm/hostmm.go\n  - pkg/sentry/kernel/syscalls.go\n  - pkg/sentry/memmap/memmap.go\n  - pkg/sentry/mm/io.go\n  - pkg/sentry/mm/mm.go\n  - pkg/sentry/mm/pma.go\n  - pkg/sentry/mm/save_restore.go\n  - pkg/sentry/mm/syscalls.go\n  - pkg/sentry/mm/vma.go\n  - pkg/sentry/pgalloc/BUILD\n  - pkg/sentry/pgalloc/pgalloc.go\n  - pkg/sentry/pgalloc/pgalloc_test.go\n  - pkg/sentry/pgalloc/pgalloc_unsafe.go\n  - pkg/sentry/pgalloc/save_restore.go\n  - pkg/sentry/syscalls/linux/sys_mmap.go\n  - pkg/sentry/usage/memory.go\n  - runsc/boot/loader.go\n  - runsc/boot/restore.go\n  - runsc/cmd/BUILD\n  - runsc/cmd/boot.go\n  - runsc/config/config.go\n  - runsc/config/flags.go\n  - test/syscalls/linux/madvise.cc\n  - test/util/test_util.h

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="b9fac7973739c8aa1bda076dd7ee91e74a2625e2",
    test="a5573312e02ca07f491f8f6824894a218c638dd9", 
    golden="a5573312e02ca07f491f8f6824894a218c638dd9",
)
def gvisor_a557331(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="b9fac7973739c8aa1bda076dd7ee91e74a2625e2",
            test="a5573312e02ca07f491f8f6824894a218c638dd9", 
            golden="a5573312e02ca07f491f8f6824894a218c638dd9",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["g3doc/user_guide/production.md", "nogo.yaml", "pkg/sentry/contexttest/contexttest.go", "pkg/sentry/fsimpl/gofer/regular_file.go", "pkg/sentry/fsimpl/testutil/BUILD", "pkg/sentry/fsimpl/testutil/kernel.go", "pkg/sentry/fsimpl/tmpfs/regular_file.go", "pkg/sentry/fsutil/file_range_set.go", "pkg/sentry/hostmm/hostmm.go", "pkg/sentry/kernel/syscalls.go", "pkg/sentry/memmap/memmap.go", "pkg/sentry/mm/io.go", "pkg/sentry/mm/mm.go", "pkg/sentry/mm/pma.go", "pkg/sentry/mm/save_restore.go", "pkg/sentry/mm/syscalls.go", "pkg/sentry/mm/vma.go", "pkg/sentry/pgalloc/BUILD", "pkg/sentry/pgalloc/pgalloc.go", "pkg/sentry/pgalloc/pgalloc_test.go", "pkg/sentry/pgalloc/pgalloc_unsafe.go", "pkg/sentry/pgalloc/save_restore.go", "pkg/sentry/syscalls/linux/sys_mmap.go", "pkg/sentry/usage/memory.go", "runsc/boot/loader.go", "runsc/boot/restore.go", "runsc/cmd/BUILD", "runsc/cmd/boot.go", "runsc/config/config.go", "runsc/config/flags.go", "test/syscalls/linux/madvise.cc", "test/util/test_util.h"], 
        )
    ])

@problem(
    id="gvisor-83f7508",
    description="""

Task: gvisor-83f7508
Bug: nestack: use cryptographically secure RNG when appropriate

Files to Modify:
  - pkg/rand/BUILD\n  - pkg/rand/rand.go\n  - pkg/rand/rand_linux.go\n  - pkg/rand/rng.go\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/ipv4/igmp.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/mld.go\n  - pkg/tcpip/network/ipv6/mld_test.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/ports/BUILD\n  - pkg/tcpip/ports/ports.go\n  - pkg/tcpip/ports/ports_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/neighbor_cache.go\n  - pkg/tcpip/stack/neighbor_cache_test.go\n  - pkg/tcpip/stack/neighbor_entry_test.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/udp/endpoint.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="fd9845ccea9bccebd6dbd1716e3216653c64e493",
    test="83f75082e5b03fafca9201d9d9939028f712b0b2", 
    golden="83f75082e5b03fafca9201d9d9939028f712b0b2",
)
def gvisor_83f7508(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="fd9845ccea9bccebd6dbd1716e3216653c64e493",
            test="83f75082e5b03fafca9201d9d9939028f712b0b2", 
            golden="83f75082e5b03fafca9201d9d9939028f712b0b2",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/rand/BUILD", "pkg/rand/rand.go", "pkg/rand/rand_linux.go", "pkg/rand/rng.go", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/ipv4/igmp.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/mld.go", "pkg/tcpip/network/ipv6/mld_test.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/ports/BUILD", "pkg/tcpip/ports/ports.go", "pkg/tcpip/ports/ports_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/neighbor_cache.go", "pkg/tcpip/stack/neighbor_cache_test.go", "pkg/tcpip/stack/neighbor_entry_test.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/udp/endpoint.go"], 
        )
    ])

@problem(
    id="gvisor-5f4abad",
    description="""

Task: gvisor-5f4abad
Bug: Fix a few typos

Files to Modify:
  - pkg/abi/linux/capability.go\n  - pkg/abi/linux/fuse.go\n  - pkg/abi/linux/mqueue.go\n  - pkg/abi/linux/msgqueue.go\n  - pkg/abi/linux/netfilter_ipv6.go\n  - pkg/abi/linux/sem.go\n  - pkg/abi/linux/socket.go\n  - pkg/buffer/buffer.go\n  - pkg/buffer/chunk.go\n  - pkg/compressio/compressio_test.go\n  - pkg/compressio/nocompressio.go\n  - pkg/cpuid/cpuid_amd64.go\n  - pkg/errors/linuxerr/linuxerr.go\n  - pkg/fd/fd.go\n  - pkg/lisafs/client.go\n  - pkg/lisafs/fd.go\n  - pkg/lisafs/message.go\n  - pkg/lisafs/node.go\n  - pkg/lisafs/node_test.go\n  - pkg/lisafs/testsuite/testsuite.go\n  - pkg/p9/client.go\n  - pkg/p9/p9test/client_test.go\n  - pkg/p9/path_tree.go\n  - pkg/p9/server.go\n  - pkg/prometheus/prometheus.go\n  - pkg/ring0/defs_arm64.go\n  - pkg/ring0/entry_arm64.s\n  - pkg/ring0/pagetables/walker_amd64.go\n  - pkg/ring0/pagetables/walker_arm64.go\n  - pkg/ring0/x86.go\n  - pkg/sentry/arch/arch.go\n  - pkg/sentry/fdimport/fdimport.go\n  - pkg/sentry/fsimpl/cgroupfs/bitmap.go\n  - pkg/sentry/fsimpl/cgroupfs/memory.go\n  - pkg/sentry/fsimpl/cgroupfs/pids.go\n  - pkg/sentry/fsimpl/fuse/inode.go\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/iouringfs/buffer.go\n  - pkg/sentry/fsimpl/iouringfs/iouringfs.go\n  - pkg/sentry/fsimpl/kernfs/fd_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/inode_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/kernfs.go\n  - pkg/sentry/fsimpl/mqfs/mqfs.go\n  - pkg/sentry/fsimpl/mqfs/registry.go\n  - pkg/sentry/fsimpl/overlay/overlay.go\n  - pkg/sentry/fsimpl/proc/task_net.go\n  - pkg/sentry/fsimpl/testutil/kernel.go\n  - pkg/sentry/fsimpl/tmpfs/filesystem.go\n  - pkg/sentry/fsimpl/tmpfs/regular_file.go\n  - pkg/sentry/fsimpl/tmpfs/regular_file_test.go\n  - pkg/sentry/fsimpl/tmpfs/tmpfs.go\n  - pkg/sentry/kernel/cgroup.go\n  - pkg/sentry/kernel/fasync/fasync.go\n  - pkg/sentry/kernel/ipc/ns.go\n  - pkg/sentry/kernel/ipc_namespace.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/mq/mq.go\n  - pkg/sentry/kernel/msgqueue/msgqueue.go\n  - pkg/sentry/kernel/pipe/pipe.go\n  - pkg/sentry/kernel/sessions.go\n  - pkg/sentry/kernel/shm/shm.go\n  - pkg/sentry/kernel/syscalls.go\n  - pkg/sentry/kernel/task_block.go\n  - pkg/sentry/kernel/task_cgroup.go\n  - pkg/sentry/kernel/task_start.go\n  - pkg/sentry/loader/interpreter.go\n  - pkg/sentry/loader/loader.go\n  - pkg/sentry/mm/procfs.go\n  - pkg/sentry/pgalloc/pgalloc.go\n  - pkg/sentry/platform/kvm/bluepill.go\n  - pkg/sentry/platform/kvm/bluepill_amd64_unsafe.go\n  - pkg/sentry/platform/kvm/bluepill_arm64_unsafe.go\n  - pkg/sentry/platform/kvm/bluepill_unsafe.go\n  - pkg/sentry/platform/kvm/machine.go\n  - pkg/sentry/platform/ptrace/subprocess.go\n  - pkg/sentry/platform/ptrace/subprocess_amd64.go\n  - pkg/sentry/platform/ptrace/subprocess_linux.go\n  - pkg/sentry/platform/systrap/context_queue.go\n  - pkg/sentry/platform/systrap/subprocess.go\n  - pkg/sentry/platform/systrap/subprocess_amd64.go\n  - pkg/sentry/platform/systrap/subprocess_linux.go\n  - pkg/sentry/platform/systrap/sysmsg/sighandler_amd64.c\n  - pkg/sentry/seccheck/points/common.proto\n  - pkg/sentry/seccheck/sinks/remote/test/server.go\n  - pkg/sentry/seccheck/sinks/remote/wire/wire.go\n  - pkg/sentry/socket/netlink/message.go\n  - pkg/sentry/socket/unix/transport/connectionless.go\n  - pkg/sentry/socket/unix/transport/host.go\n  - pkg/sentry/syscalls/linux/sys_shm.go\n  - pkg/sentry/syscalls/linux/sys_syslog.go\n  - pkg/sentry/syscalls/syscalls.go\n  - pkg/sentry/time/sampler_arm64.go\n  - pkg/sentry/usage/memory.go\n  - pkg/sentry/vfs/inotify.go\n  - pkg/sentry/vfs/mount.go\n  - pkg/sentry/watchdog/watchdog.go\n  - pkg/state/decode.go\n  - pkg/state/encode.go\n  - pkg/state/statefile/statefile_test.go\n  - pkg/state/types.go\n  - pkg/sync/locking/generic_mutex.go\n  - pkg/sync/locking/generic_rwmutex.go\n  - pkg/sync/runtime_spinning_other.s\n  - pkg/sync/rwmutex_test.go\n  - pkg/tcpip/errors.go\n  - pkg/tcpip/header/eth.go\n  - pkg/tcpip/header/icmpv6.go\n  - pkg/tcpip/header/igmpv3.go\n  - pkg/tcpip/header/ipv6_extension_headers.go\n  - pkg/tcpip/header/ipv6_extension_headers_test.go\n  - pkg/tcpip/header/mldv2.go\n  - pkg/tcpip/header/ndp_options.go\n  - pkg/tcpip/header/tcp.go\n  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/link/loopback/loopback.go\n  - pkg/tcpip/link/qdisc/fifo/fifo.go\n  - pkg/tcpip/link/sharedmem/sharedmem.go\n  - pkg/tcpip/link/sharedmem/sharedmem_server_test.go\n  - pkg/tcpip/link/sharedmem/sharedmem_unsafe.go\n  - pkg/tcpip/link/tun/device.go\n  - pkg/tcpip/network/internal/ip/errors.go\n  - pkg/tcpip/network/internal/ip/generic_multicast_protocol_test.go\n  - pkg/tcpip/network/internal/ip/stats.go\n  - pkg/tcpip/network/ipv4/igmp.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/mld.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/ports/flags.go\n  - pkg/tcpip/sample/tun_tcp_echo/main.go\n  - pkg/tcpip/stack/iptables_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/nud_test.go\n  - pkg/tcpip/stack/packet_buffer.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/transport/internal/network/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/cubic.go\n  - pkg/tcpip/transport/tcp/rcv.go\n  - pkg/tcpip/transport/tcp/snd.go\n  - pkg/tcpip/transport/tcp/test/e2e/tcp_rack_test.go\n  - pkg/tcpip/transport/tcp/test/e2e/tcp_test.go\n  - pkg/test/testutil/testutil.go\n  - pkg/test/testutil/testutil_runfiles.go\n  - pkg/urpc/urpc.go\n  - pkg/xdp/fillqueue.go\n  - pkg/xdp/umem.go\n  - pkg/xdp/xdp.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="d4973670c3c9822163e2a24942fce34e7c8c8acf",
    test="5f4abad3063ca325fc3c43522102007ae4eaccd9", 
    golden="5f4abad3063ca325fc3c43522102007ae4eaccd9",
)
def gvisor_5f4abad(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d4973670c3c9822163e2a24942fce34e7c8c8acf",
            test="5f4abad3063ca325fc3c43522102007ae4eaccd9", 
            golden="5f4abad3063ca325fc3c43522102007ae4eaccd9",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/capability.go", "pkg/abi/linux/fuse.go", "pkg/abi/linux/mqueue.go", "pkg/abi/linux/msgqueue.go", "pkg/abi/linux/netfilter_ipv6.go", "pkg/abi/linux/sem.go", "pkg/abi/linux/socket.go", "pkg/buffer/buffer.go", "pkg/buffer/chunk.go", "pkg/compressio/compressio_test.go", "pkg/compressio/nocompressio.go", "pkg/cpuid/cpuid_amd64.go", "pkg/errors/linuxerr/linuxerr.go", "pkg/fd/fd.go", "pkg/lisafs/client.go", "pkg/lisafs/fd.go", "pkg/lisafs/message.go", "pkg/lisafs/node.go", "pkg/lisafs/node_test.go", "pkg/lisafs/testsuite/testsuite.go", "pkg/p9/client.go", "pkg/p9/p9test/client_test.go", "pkg/p9/path_tree.go", "pkg/p9/server.go", "pkg/prometheus/prometheus.go", "pkg/ring0/defs_arm64.go", "pkg/ring0/entry_arm64.s", "pkg/ring0/pagetables/walker_amd64.go", "pkg/ring0/pagetables/walker_arm64.go", "pkg/ring0/x86.go", "pkg/sentry/arch/arch.go", "pkg/sentry/fdimport/fdimport.go", "pkg/sentry/fsimpl/cgroupfs/bitmap.go", "pkg/sentry/fsimpl/cgroupfs/memory.go", "pkg/sentry/fsimpl/cgroupfs/pids.go", "pkg/sentry/fsimpl/fuse/inode.go", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/iouringfs/buffer.go", "pkg/sentry/fsimpl/iouringfs/iouringfs.go", "pkg/sentry/fsimpl/kernfs/fd_impl_util.go", "pkg/sentry/fsimpl/kernfs/inode_impl_util.go", "pkg/sentry/fsimpl/kernfs/kernfs.go", "pkg/sentry/fsimpl/mqfs/mqfs.go", "pkg/sentry/fsimpl/mqfs/registry.go", "pkg/sentry/fsimpl/overlay/overlay.go", "pkg/sentry/fsimpl/proc/task_net.go", "pkg/sentry/fsimpl/testutil/kernel.go", "pkg/sentry/fsimpl/tmpfs/filesystem.go", "pkg/sentry/fsimpl/tmpfs/regular_file.go", "pkg/sentry/fsimpl/tmpfs/regular_file_test.go", "pkg/sentry/fsimpl/tmpfs/tmpfs.go", "pkg/sentry/kernel/cgroup.go", "pkg/sentry/kernel/fasync/fasync.go", "pkg/sentry/kernel/ipc/ns.go", "pkg/sentry/kernel/ipc_namespace.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/mq/mq.go", "pkg/sentry/kernel/msgqueue/msgqueue.go", "pkg/sentry/kernel/pipe/pipe.go", "pkg/sentry/kernel/sessions.go", "pkg/sentry/kernel/shm/shm.go", "pkg/sentry/kernel/syscalls.go", "pkg/sentry/kernel/task_block.go", "pkg/sentry/kernel/task_cgroup.go", "pkg/sentry/kernel/task_start.go", "pkg/sentry/loader/interpreter.go", "pkg/sentry/loader/loader.go", "pkg/sentry/mm/procfs.go", "pkg/sentry/pgalloc/pgalloc.go", "pkg/sentry/platform/kvm/bluepill.go", "pkg/sentry/platform/kvm/bluepill_amd64_unsafe.go", "pkg/sentry/platform/kvm/bluepill_arm64_unsafe.go", "pkg/sentry/platform/kvm/bluepill_unsafe.go", "pkg/sentry/platform/kvm/machine.go", "pkg/sentry/platform/ptrace/subprocess.go", "pkg/sentry/platform/ptrace/subprocess_amd64.go", "pkg/sentry/platform/ptrace/subprocess_linux.go", "pkg/sentry/platform/systrap/context_queue.go", "pkg/sentry/platform/systrap/subprocess.go", "pkg/sentry/platform/systrap/subprocess_amd64.go", "pkg/sentry/platform/systrap/subprocess_linux.go", "pkg/sentry/platform/systrap/sysmsg/sighandler_amd64.c", "pkg/sentry/seccheck/points/common.proto", "pkg/sentry/seccheck/sinks/remote/test/server.go", "pkg/sentry/seccheck/sinks/remote/wire/wire.go", "pkg/sentry/socket/netlink/message.go", "pkg/sentry/socket/unix/transport/connectionless.go", "pkg/sentry/socket/unix/transport/host.go", "pkg/sentry/syscalls/linux/sys_shm.go", "pkg/sentry/syscalls/linux/sys_syslog.go", "pkg/sentry/syscalls/syscalls.go", "pkg/sentry/time/sampler_arm64.go", "pkg/sentry/usage/memory.go", "pkg/sentry/vfs/inotify.go", "pkg/sentry/vfs/mount.go", "pkg/sentry/watchdog/watchdog.go", "pkg/state/decode.go", "pkg/state/encode.go", "pkg/state/statefile/statefile_test.go", "pkg/state/types.go", "pkg/sync/locking/generic_mutex.go", "pkg/sync/locking/generic_rwmutex.go", "pkg/sync/runtime_spinning_other.s", "pkg/sync/rwmutex_test.go", "pkg/tcpip/errors.go", "pkg/tcpip/header/eth.go", "pkg/tcpip/header/icmpv6.go", "pkg/tcpip/header/igmpv3.go", "pkg/tcpip/header/ipv6_extension_headers.go", "pkg/tcpip/header/ipv6_extension_headers_test.go", "pkg/tcpip/header/mldv2.go", "pkg/tcpip/header/ndp_options.go", "pkg/tcpip/header/tcp.go", "pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/link/loopback/loopback.go", "pkg/tcpip/link/qdisc/fifo/fifo.go", "pkg/tcpip/link/sharedmem/sharedmem.go", "pkg/tcpip/link/sharedmem/sharedmem_server_test.go", "pkg/tcpip/link/sharedmem/sharedmem_unsafe.go", "pkg/tcpip/link/tun/device.go", "pkg/tcpip/network/internal/ip/errors.go", "pkg/tcpip/network/internal/ip/generic_multicast_protocol_test.go", "pkg/tcpip/network/internal/ip/stats.go", "pkg/tcpip/network/ipv4/igmp.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/mld.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/ports/flags.go", "pkg/tcpip/sample/tun_tcp_echo/main.go", "pkg/tcpip/stack/iptables_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/nud_test.go", "pkg/tcpip/stack/packet_buffer.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/transport/internal/network/endpoint.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/cubic.go", "pkg/tcpip/transport/tcp/rcv.go", "pkg/tcpip/transport/tcp/snd.go", "pkg/tcpip/transport/tcp/test/e2e/tcp_rack_test.go", "pkg/tcpip/transport/tcp/test/e2e/tcp_test.go", "pkg/test/testutil/testutil.go", "pkg/test/testutil/testutil_runfiles.go", "pkg/urpc/urpc.go", "pkg/xdp/fillqueue.go", "pkg/xdp/umem.go", "pkg/xdp/xdp.go"], 
        )
    ])

@problem(
    id="gvisor-f62a4a7",
    description="""

Task: gvisor-f62a4a7
Bug: Update go branch to Go 1.21.

Files to Modify:
  - .github/workflows/go.yml\n  - go.mod\n  - pkg/coverage/coverage.go\n  - pkg/crypto/crypto_stdlib.go\n  - pkg/flipcall/ctrl_futex.go\n  - pkg/memutil/mmap.go\n  - pkg/sentry/arch/arch_x86_impl.go\n  - pkg/sentry/hostfd/hostfd_linux.go\n  - pkg/sentry/kernel/kernel_opts.go\n  - pkg/sentry/kernel/threads_impl.go\n  - pkg/sentry/socket/hostinet/sockopt_impl.go\n  - pkg/sentry/state/state_metadata.go\n  - pkg/shim/runtimeoptions/runtimeoptions_cri.go\n  - pkg/shim/runtimeoptions/v14/runtimeoptions_cri.go\n  - pkg/test/testutil/testutil_runfiles.go\n  - runsc/boot/filter/config_profile.go\n  - runsc/boot/pprof/pprof.go\n  - runsc/cmd/mitigate_extras.go\n  - runsc/config/config_bundles.go\n  - runsc/flag/flag.go\n  - runsc/main.go\n  - runsc/metricserver/metricserver_lifecycle.go\n  - runsc/version/version.go\n  - test/packetimpact/testbench/dut_client.go\n  - tools/parsers/version.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="37edf7285f2ab09381eba0203d7e14dfd85a4626",
    test="f62a4a77d5e7913bfbcbebdc7eb7f7774503b6e3", 
    golden="f62a4a77d5e7913bfbcbebdc7eb7f7774503b6e3",
)
def gvisor_f62a4a7(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="37edf7285f2ab09381eba0203d7e14dfd85a4626",
            test="f62a4a77d5e7913bfbcbebdc7eb7f7774503b6e3", 
            golden="f62a4a77d5e7913bfbcbebdc7eb7f7774503b6e3",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=[".github/workflows/go.yml", "go.mod", "pkg/coverage/coverage.go", "pkg/crypto/crypto_stdlib.go", "pkg/flipcall/ctrl_futex.go", "pkg/memutil/mmap.go", "pkg/sentry/arch/arch_x86_impl.go", "pkg/sentry/hostfd/hostfd_linux.go", "pkg/sentry/kernel/kernel_opts.go", "pkg/sentry/kernel/threads_impl.go", "pkg/sentry/socket/hostinet/sockopt_impl.go", "pkg/sentry/state/state_metadata.go", "pkg/shim/runtimeoptions/runtimeoptions_cri.go", "pkg/shim/runtimeoptions/v14/runtimeoptions_cri.go", "pkg/test/testutil/testutil_runfiles.go", "runsc/boot/filter/config_profile.go", "runsc/boot/pprof/pprof.go", "runsc/cmd/mitigate_extras.go", "runsc/config/config_bundles.go", "runsc/flag/flag.go", "runsc/main.go", "runsc/metricserver/metricserver_lifecycle.go", "runsc/version/version.go", "test/packetimpact/testbench/dut_client.go", "tools/parsers/version.go"], 
        )
    ])

@problem(
    id="gvisor-1338761",
    description="""

Task: gvisor-1338761
Bug: Fix reference leaks

Files to Modify:
  - pkg/refs/refs_map.go\n  - pkg/sentry/socket/netstack/BUILD\n  - pkg/sentry/socket/netstack/stack.go\n  - pkg/tcpip/link/sharedmem/sharedmem.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/stack/addressable_endpoint_state.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/iptables_test.go\n  - pkg/tcpip/tests/integration/istio_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/tests/integration/loopback_test.go\n  - pkg/tcpip/tests/integration/multicast_forward_test.go\n  - pkg/tcpip/tests/integration/route_test.go\n  - pkg/tcpip/transport/icmp/icmp_test.go\n  - pkg/tcpip/transport/internal/network/endpoint.go\n  - pkg/tcpip/transport/internal/network/endpoint_test.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/test/e2e/tcp_test.go\n  - pkg/tcpip/transport/testing/context/context.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="024b627d173259b32ea35873236f46e462371194",
    test="1338761211656f1a1b3cb358fcf778ae02a0a4ec", 
    golden="1338761211656f1a1b3cb358fcf778ae02a0a4ec",
)
def gvisor_1338761(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="024b627d173259b32ea35873236f46e462371194",
            test="1338761211656f1a1b3cb358fcf778ae02a0a4ec", 
            golden="1338761211656f1a1b3cb358fcf778ae02a0a4ec",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/refs/refs_map.go", "pkg/sentry/socket/netstack/BUILD", "pkg/sentry/socket/netstack/stack.go", "pkg/tcpip/link/sharedmem/sharedmem.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/stack/addressable_endpoint_state.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/iptables_test.go", "pkg/tcpip/tests/integration/istio_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/tests/integration/loopback_test.go", "pkg/tcpip/tests/integration/multicast_forward_test.go", "pkg/tcpip/tests/integration/route_test.go", "pkg/tcpip/transport/icmp/icmp_test.go", "pkg/tcpip/transport/internal/network/endpoint.go", "pkg/tcpip/transport/internal/network/endpoint_test.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/test/e2e/tcp_test.go", "pkg/tcpip/transport/testing/context/context.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-445fa6f",
    description="""

Task: gvisor-445fa6f
Bug: Lockdep: Print more info in the 'unbalanced unlock' case.

Files to Modify:
  - pkg/log/log.go\n  - pkg/sentry/fsimpl/overlay/BUILD\n  - pkg/sentry/fsimpl/overlay/filesystem.go\n  - pkg/sentry/kernel/BUILD\n  - pkg/sentry/kernel/auth/BUILD\n  - pkg/sentry/kernel/auth/id_map.go\n  - pkg/sentry/kernel/futex/BUILD\n  - pkg/sentry/kernel/futex/futex.go\n  - pkg/sentry/kernel/pipe/BUILD\n  - pkg/sentry/kernel/pipe/pipe_unsafe.go\n  - pkg/sentry/kernel/pipe/vfs.go\n  - pkg/sentry/kernel/sessions.go\n  - pkg/sentry/kernel/task_cgroup.go\n  - pkg/sentry/kernel/thread_group.go\n  - pkg/sentry/mm/BUILD\n  - pkg/sentry/mm/lifecycle.go\n  - pkg/sentry/socket/unix/transport/BUILD\n  - pkg/sentry/socket/unix/transport/connectioned.go\n  - pkg/sync/locking/BUILD\n  - pkg/sync/locking/generic_mutex.go\n  - pkg/sync/locking/generic_rwmutex.go\n  - pkg/sync/locking/lockdep.go\n  - pkg/sync/locking/lockdep_norace.go\n  - pkg/sync/locking/lockdep_test.go\n  - pkg/sync/locking/locking.bzl\n  - tools/go_generics/defs.bzl\n  - tools/go_generics/main.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="ae731e0394f571af8eba6eaacf89a7930755d329",
    test="445fa6f40c896ca80013695f90ccea9bac37d2a7", 
    golden="445fa6f40c896ca80013695f90ccea9bac37d2a7",
)
def gvisor_445fa6f(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="ae731e0394f571af8eba6eaacf89a7930755d329",
            test="445fa6f40c896ca80013695f90ccea9bac37d2a7", 
            golden="445fa6f40c896ca80013695f90ccea9bac37d2a7",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/log/log.go", "pkg/sentry/fsimpl/overlay/BUILD", "pkg/sentry/fsimpl/overlay/filesystem.go", "pkg/sentry/kernel/BUILD", "pkg/sentry/kernel/auth/BUILD", "pkg/sentry/kernel/auth/id_map.go", "pkg/sentry/kernel/futex/BUILD", "pkg/sentry/kernel/futex/futex.go", "pkg/sentry/kernel/pipe/BUILD", "pkg/sentry/kernel/pipe/pipe_unsafe.go", "pkg/sentry/kernel/pipe/vfs.go", "pkg/sentry/kernel/sessions.go", "pkg/sentry/kernel/task_cgroup.go", "pkg/sentry/kernel/thread_group.go", "pkg/sentry/mm/BUILD", "pkg/sentry/mm/lifecycle.go", "pkg/sentry/socket/unix/transport/BUILD", "pkg/sentry/socket/unix/transport/connectioned.go", "pkg/sync/locking/BUILD", "pkg/sync/locking/generic_mutex.go", "pkg/sync/locking/generic_rwmutex.go", "pkg/sync/locking/lockdep.go", "pkg/sync/locking/lockdep_norace.go", "pkg/sync/locking/lockdep_test.go", "pkg/sync/locking/locking.bzl", "tools/go_generics/defs.bzl", "tools/go_generics/main.go"], 
        )
    ])

@problem(
    id="gvisor-f2b6fbb",
    description="""

Task: gvisor-f2b6fbb
Bug: Add Points to some syscalls

Files to Modify:
  - examples/seccheck/pod_init.json\n  - examples/seccheck/server.cc\n  - pkg/sentry/kernel/syscalls.go\n  - pkg/sentry/kernel/task_exec.go\n  - pkg/sentry/seccheck/BUILD\n  - pkg/sentry/seccheck/config.go\n  - pkg/sentry/seccheck/metadata.go\n  - pkg/sentry/seccheck/metadata_amd64.go\n  - pkg/sentry/seccheck/metadata_arm64.go\n  - pkg/sentry/seccheck/metadata_test.go\n  - pkg/sentry/seccheck/points/syscall.proto\n  - pkg/sentry/seccheck/syscall.go\n  - pkg/sentry/syscalls/linux/BUILD\n  - pkg/sentry/syscalls/linux/linux64.go\n  - pkg/sentry/syscalls/linux/linux64_amd64_test.go\n  - pkg/sentry/syscalls/linux/linux64_arm64_test.go\n  - pkg/sentry/syscalls/linux/linux64_test.go\n  - pkg/sentry/syscalls/linux/points.go\n  - pkg/sentry/syscalls/linux/vfs2/vfs2.go\n  - pkg/sentry/syscalls/syscalls.go\n  - runsc/boot/loader.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="87180c225b6756edde0b7fb742288233c6c722c4",
    test="f2b6fbb47e6c2b5b6435741d7e3e122c9a2f8346", 
    golden="f2b6fbb47e6c2b5b6435741d7e3e122c9a2f8346",
)
def gvisor_f2b6fbb(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="87180c225b6756edde0b7fb742288233c6c722c4",
            test="f2b6fbb47e6c2b5b6435741d7e3e122c9a2f8346", 
            golden="f2b6fbb47e6c2b5b6435741d7e3e122c9a2f8346",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["examples/seccheck/pod_init.json", "examples/seccheck/server.cc", "pkg/sentry/kernel/syscalls.go", "pkg/sentry/kernel/task_exec.go", "pkg/sentry/seccheck/BUILD", "pkg/sentry/seccheck/config.go", "pkg/sentry/seccheck/metadata.go", "pkg/sentry/seccheck/metadata_amd64.go", "pkg/sentry/seccheck/metadata_arm64.go", "pkg/sentry/seccheck/metadata_test.go", "pkg/sentry/seccheck/points/syscall.proto", "pkg/sentry/seccheck/syscall.go", "pkg/sentry/syscalls/linux/BUILD", "pkg/sentry/syscalls/linux/linux64.go", "pkg/sentry/syscalls/linux/linux64_amd64_test.go", "pkg/sentry/syscalls/linux/linux64_arm64_test.go", "pkg/sentry/syscalls/linux/linux64_test.go", "pkg/sentry/syscalls/linux/points.go", "pkg/sentry/syscalls/linux/vfs2/vfs2.go", "pkg/sentry/syscalls/syscalls.go", "runsc/boot/loader.go"], 
        )
    ])

@problem(
    id="gvisor-28cf71c",
    description="""

Task: gvisor-28cf71c
Bug: Refactor the tcp segment implementation to use refsvfs.

Files to Modify:
  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/internal/noop/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/BUILD\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/dispatcher.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/forwarder.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/rack.go\n  - pkg/tcpip/transport/tcp/rcv.go\n  - pkg/tcpip/transport/tcp/sack_recovery.go\n  - pkg/tcpip/transport/tcp/segment.go\n  - pkg/tcpip/transport/tcp/segment_queue.go\n  - pkg/tcpip/transport/tcp/segment_test.go\n  - pkg/tcpip/transport/tcp/snd.go\n  - pkg/tcpip/transport/tcp/test/e2e/forwarder_test.go\n  - pkg/tcpip/transport/tcp/test/e2e/tcp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - runsc/boot/loader.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="04a94d647d29eaa0cd30bfb09603d072053ca8ae",
    test="28cf71cc61c58f07554cab2b3724d2cb3c560b21", 
    golden="28cf71cc61c58f07554cab2b3724d2cb3c560b21",
)
def gvisor_28cf71c(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="04a94d647d29eaa0cd30bfb09603d072053ca8ae",
            test="28cf71cc61c58f07554cab2b3724d2cb3c560b21", 
            golden="28cf71cc61c58f07554cab2b3724d2cb3c560b21",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/internal/noop/endpoint.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/BUILD", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/dispatcher.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/forwarder.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/rack.go", "pkg/tcpip/transport/tcp/rcv.go", "pkg/tcpip/transport/tcp/sack_recovery.go", "pkg/tcpip/transport/tcp/segment.go", "pkg/tcpip/transport/tcp/segment_queue.go", "pkg/tcpip/transport/tcp/segment_test.go", "pkg/tcpip/transport/tcp/snd.go", "pkg/tcpip/transport/tcp/test/e2e/forwarder_test.go", "pkg/tcpip/transport/tcp/test/e2e/tcp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/endpoint.go", "runsc/boot/loader.go"], 
        )
    ])

@problem(
    id="gvisor-bf86207",
    description="""

Task: gvisor-bf86207
Bug: Add systemd-cgroup support to runsc.

Files to Modify:
  - .buildkite/hooks/pre-command\n  - Makefile\n  - WORKSPACE\n  - go.mod\n  - go.sum\n  - pkg/test/dockerutil/BUILD\n  - pkg/test/dockerutil/dockerutil.go\n  - runsc/cgroup/BUILD\n  - runsc/cgroup/cgroup.go\n  - runsc/cgroup/cgroup_v2.go\n  - runsc/cgroup/systemd.go\n  - runsc/cgroup/systemd_test.go\n  - runsc/cli/main.go\n  - runsc/config/config.go\n  - runsc/config/flags.go\n  - runsc/container/container.go\n  - runsc/sandbox/sandbox.go\n  - test/README.md\n  - test/root/cgroup_test.go\n  - test/root/main_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="49896299a13934364c35563cfde04d53b6d97fa5",
    test="bf86207401cab99d859b25acd4911038608f0d33", 
    golden="bf86207401cab99d859b25acd4911038608f0d33",
)
def gvisor_bf86207(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="49896299a13934364c35563cfde04d53b6d97fa5",
            test="bf86207401cab99d859b25acd4911038608f0d33", 
            golden="bf86207401cab99d859b25acd4911038608f0d33",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=[".buildkite/hooks/pre-command", "Makefile", "WORKSPACE", "go.mod", "go.sum", "pkg/test/dockerutil/BUILD", "pkg/test/dockerutil/dockerutil.go", "runsc/cgroup/BUILD", "runsc/cgroup/cgroup.go", "runsc/cgroup/cgroup_v2.go", "runsc/cgroup/systemd.go", "runsc/cgroup/systemd_test.go", "runsc/cli/main.go", "runsc/config/config.go", "runsc/config/flags.go", "runsc/container/container.go", "runsc/sandbox/sandbox.go", "test/README.md", "test/root/cgroup_test.go", "test/root/main_test.go"], 
        )
    ])

@problem(
    id="gvisor-5c95e1d",
    description="""

Task: gvisor-5c95e1d
Bug: Implement close_range.

Files to Modify:
  - pkg/abi/linux/file.go\n  - pkg/bitmap/bitmap.go\n  - pkg/bitmap/bitmap_test.go\n  - pkg/sentry/kernel/fd_table.go\n  - pkg/sentry/kernel/fd_table_test.go\n  - pkg/sentry/kernel/task_clone.go\n  - pkg/sentry/kernel/task_exec.go\n  - pkg/sentry/strace/BUILD\n  - pkg/sentry/strace/close_range.go\n  - pkg/sentry/strace/linux64_amd64.go\n  - pkg/sentry/strace/linux64_arm64.go\n  - pkg/sentry/strace/strace.go\n  - pkg/sentry/strace/syscalls.go\n  - pkg/sentry/syscalls/linux/linux64.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - pkg/sentry/syscalls/linux/vfs2/fd.go\n  - pkg/sentry/syscalls/linux/vfs2/vfs2.go\n  - test/syscalls/BUILD\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/close_range.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="f375784d83852b1e3ff20cc9de0648b3c0cf8525",
    test="5c95e1d39c19a9783a919783cbf65534d30437d6", 
    golden="5c95e1d39c19a9783a919783cbf65534d30437d6",
)
def gvisor_5c95e1d(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="f375784d83852b1e3ff20cc9de0648b3c0cf8525",
            test="5c95e1d39c19a9783a919783cbf65534d30437d6", 
            golden="5c95e1d39c19a9783a919783cbf65534d30437d6",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/file.go", "pkg/bitmap/bitmap.go", "pkg/bitmap/bitmap_test.go", "pkg/sentry/kernel/fd_table.go", "pkg/sentry/kernel/fd_table_test.go", "pkg/sentry/kernel/task_clone.go", "pkg/sentry/kernel/task_exec.go", "pkg/sentry/strace/BUILD", "pkg/sentry/strace/close_range.go", "pkg/sentry/strace/linux64_amd64.go", "pkg/sentry/strace/linux64_arm64.go", "pkg/sentry/strace/strace.go", "pkg/sentry/strace/syscalls.go", "pkg/sentry/syscalls/linux/linux64.go", "pkg/sentry/syscalls/linux/sys_file.go", "pkg/sentry/syscalls/linux/vfs2/fd.go", "pkg/sentry/syscalls/linux/vfs2/vfs2.go", "test/syscalls/BUILD", "test/syscalls/linux/BUILD", "test/syscalls/linux/close_range.cc"], 
        )
    ])

@problem(
    id="gvisor-dfcf798",
    description="""

Task: gvisor-dfcf798
Bug: Fix epoll_ctl(2) regular files and dirs

Files to Modify:
  - images/basic/integrationtest/host_fd.c\n  - pkg/sentry/devices/tundev/tundev.go\n  - pkg/sentry/fsimpl/devpts/master.go\n  - pkg/sentry/fsimpl/devpts/replica.go\n  - pkg/sentry/fsimpl/eventfd/eventfd.go\n  - pkg/sentry/fsimpl/fuse/dev.go\n  - pkg/sentry/fsimpl/gofer/special_file.go\n  - pkg/sentry/fsimpl/host/host.go\n  - pkg/sentry/fsimpl/host/save_restore.go\n  - pkg/sentry/fsimpl/mqfs/queue.go\n  - pkg/sentry/fsimpl/overlay/regular_file.go\n  - pkg/sentry/fsimpl/signalfd/signalfd.go\n  - pkg/sentry/fsimpl/timerfd/timerfd.go\n  - pkg/sentry/kernel/pipe/vfs.go\n  - pkg/sentry/socket/hostinet/socket_vfs2.go\n  - pkg/sentry/socket/netlink/socket_vfs2.go\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/sentry/socket/unix/unix_vfs2.go\n  - pkg/sentry/vfs/epoll.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/file_description_impl_util.go\n  - pkg/sentry/vfs/inotify.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/epoll.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="a9b5dcd31b12c0e36c58dd9e77fb0c4fd376f5f5",
    test="dfcf798425f29685f0918f9742c360c0f7694e25", 
    golden="dfcf798425f29685f0918f9742c360c0f7694e25",
)
def gvisor_dfcf798(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="a9b5dcd31b12c0e36c58dd9e77fb0c4fd376f5f5",
            test="dfcf798425f29685f0918f9742c360c0f7694e25", 
            golden="dfcf798425f29685f0918f9742c360c0f7694e25",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["images/basic/integrationtest/host_fd.c", "pkg/sentry/devices/tundev/tundev.go", "pkg/sentry/fsimpl/devpts/master.go", "pkg/sentry/fsimpl/devpts/replica.go", "pkg/sentry/fsimpl/eventfd/eventfd.go", "pkg/sentry/fsimpl/fuse/dev.go", "pkg/sentry/fsimpl/gofer/special_file.go", "pkg/sentry/fsimpl/host/host.go", "pkg/sentry/fsimpl/host/save_restore.go", "pkg/sentry/fsimpl/mqfs/queue.go", "pkg/sentry/fsimpl/overlay/regular_file.go", "pkg/sentry/fsimpl/signalfd/signalfd.go", "pkg/sentry/fsimpl/timerfd/timerfd.go", "pkg/sentry/kernel/pipe/vfs.go", "pkg/sentry/socket/hostinet/socket_vfs2.go", "pkg/sentry/socket/netlink/socket_vfs2.go", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/sentry/socket/unix/unix_vfs2.go", "pkg/sentry/vfs/epoll.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/file_description_impl_util.go", "pkg/sentry/vfs/inotify.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/epoll.cc"], 
        )
    ])

@problem(
    id="gvisor-7ecf36c",
    description="""

Task: gvisor-7ecf36c
Bug: Validate flags during install.

Files to Modify:
  - Makefile\n  - pkg/test/testutil/BUILD\n  - pkg/test/testutil/testutil.go\n  - runsc/boot/BUILD\n  - runsc/boot/loader_test.go\n  - runsc/cli/main.go\n  - runsc/cmd/install.go\n  - runsc/config/BUILD\n  - runsc/config/config_test.go\n  - runsc/config/flags.go\n  - runsc/container/BUILD\n  - runsc/container/container_test.go\n  - runsc/specutils/BUILD\n  - runsc/specutils/specutils.go\n  - test/iptables/README.md\n  - test/root/BUILD\n  - test/root/main_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="697d3d52eb9494cee096eeb5d831c9767e02d15e",
    test="7ecf36cc84a68b5b0fc7e3d357064a4c65d89348", 
    golden="7ecf36cc84a68b5b0fc7e3d357064a4c65d89348",
)
def gvisor_7ecf36c(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="697d3d52eb9494cee096eeb5d831c9767e02d15e",
            test="7ecf36cc84a68b5b0fc7e3d357064a4c65d89348", 
            golden="7ecf36cc84a68b5b0fc7e3d357064a4c65d89348",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["Makefile", "pkg/test/testutil/BUILD", "pkg/test/testutil/testutil.go", "runsc/boot/BUILD", "runsc/boot/loader_test.go", "runsc/cli/main.go", "runsc/cmd/install.go", "runsc/config/BUILD", "runsc/config/config_test.go", "runsc/config/flags.go", "runsc/container/BUILD", "runsc/container/container_test.go", "runsc/specutils/BUILD", "runsc/specutils/specutils.go", "test/iptables/README.md", "test/root/BUILD", "test/root/main_test.go"], 
        )
    ])

@problem(
    id="gvisor-a87bb4a",
    description="""

Task: gvisor-a87bb4a
Bug: Ensure that nogo is enabled.

Files to Modify:
  - .buildkite/pipeline.yaml\n  - Makefile\n  - WORKSPACE\n  - go.mod\n  - go.sum\n  - images/default/Dockerfile\n  - nogo.yaml\n  - pkg/coverage/coverage.go\n  - pkg/sentry/fsimpl/fuse/connection_test.go\n  - pkg/sentry/fsimpl/fuse/fusefs.go\n  - tools/bazeldefs/BUILD\n  - tools/bazeldefs/go.bzl\n  - tools/checkescape/BUILD\n  - tools/checkescape/checkescape.go\n  - tools/checklocks/facts.go\n  - tools/defs.bzl\n  - tools/go_types_memoize.patch\n  - tools/nogo/check/BUILD\n  - tools/nogo/check/build.go\n  - tools/nogo/check/check.go\n  - tools/nogo/check/findings.go\n  - tools/nogo/cli/BUILD\n  - tools/nogo/cli/cli.go\n  - tools/nogo/config/config.go\n  - tools/nogo/defs.bzl\n  - tools/nogo/facts/facts.go\n  - tools/nogo/flags/flags.go\n  - tools/nogo/sanity/BUILD\n  - tools/nogo/sanity/sanity.go\n  - tools/nogo/sanity/sanity.yaml\n  - tools/nogo/sanity/sanity_test.sh\n  - tools/rules_go_sdk.patch\n  - tools/worker/BUILD\n  - tools/worker/worker.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="dce4528a1a95e172c69eefb76cffe0736c2730d9",
    test="a87bb4aae21347ace31bb349e1a540ad6a7af741", 
    golden="a87bb4aae21347ace31bb349e1a540ad6a7af741",
)
def gvisor_a87bb4a(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="dce4528a1a95e172c69eefb76cffe0736c2730d9",
            test="a87bb4aae21347ace31bb349e1a540ad6a7af741", 
            golden="a87bb4aae21347ace31bb349e1a540ad6a7af741",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=[".buildkite/pipeline.yaml", "Makefile", "WORKSPACE", "go.mod", "go.sum", "images/default/Dockerfile", "nogo.yaml", "pkg/coverage/coverage.go", "pkg/sentry/fsimpl/fuse/connection_test.go", "pkg/sentry/fsimpl/fuse/fusefs.go", "tools/bazeldefs/BUILD", "tools/bazeldefs/go.bzl", "tools/checkescape/BUILD", "tools/checkescape/checkescape.go", "tools/checklocks/facts.go", "tools/defs.bzl", "tools/go_types_memoize.patch", "tools/nogo/check/BUILD", "tools/nogo/check/build.go", "tools/nogo/check/check.go", "tools/nogo/check/findings.go", "tools/nogo/cli/BUILD", "tools/nogo/cli/cli.go", "tools/nogo/config/config.go", "tools/nogo/defs.bzl", "tools/nogo/facts/facts.go", "tools/nogo/flags/flags.go", "tools/nogo/sanity/BUILD", "tools/nogo/sanity/sanity.go", "tools/nogo/sanity/sanity.yaml", "tools/nogo/sanity/sanity_test.sh", "tools/rules_go_sdk.patch", "tools/worker/BUILD", "tools/worker/worker.go"], 
        )
    ])

@problem(
    id="gvisor-4fcd3c7",
    description="""

Task: gvisor-4fcd3c7
Bug: (Re)introduce packetsocket link endpoint

Files to Modify:
  - pkg/tcpip/link/ethernet/ethernet_test.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/link/nested/nested.go\n  - pkg/tcpip/link/nested/nested_test.go\n  - pkg/tcpip/link/packetsocket/BUILD\n  - pkg/tcpip/link/packetsocket/packetsocket.go\n  - pkg/tcpip/link/packetsocket/packetsocket_test.go\n  - pkg/tcpip/link/sharedmem/sharedmem_test.go\n  - pkg/tcpip/link/tun/BUILD\n  - pkg/tcpip/link/tun/device.go\n  - pkg/tcpip/link/waitable/waitable.go\n  - pkg/tcpip/link/waitable/waitable_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/registration.go\n  - runsc/boot/BUILD\n  - runsc/boot/loader.go\n  - runsc/boot/network.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="575a6f5003c1b6473fe6a175b3095e25e1a31710",
    test="4fcd3c77eadd392471fbfaba6c625335a3fc69a0", 
    golden="4fcd3c77eadd392471fbfaba6c625335a3fc69a0",
)
def gvisor_4fcd3c7(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="575a6f5003c1b6473fe6a175b3095e25e1a31710",
            test="4fcd3c77eadd392471fbfaba6c625335a3fc69a0", 
            golden="4fcd3c77eadd392471fbfaba6c625335a3fc69a0",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/link/ethernet/ethernet_test.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/link/nested/nested.go", "pkg/tcpip/link/nested/nested_test.go", "pkg/tcpip/link/packetsocket/BUILD", "pkg/tcpip/link/packetsocket/packetsocket.go", "pkg/tcpip/link/packetsocket/packetsocket_test.go", "pkg/tcpip/link/sharedmem/sharedmem_test.go", "pkg/tcpip/link/tun/BUILD", "pkg/tcpip/link/tun/device.go", "pkg/tcpip/link/waitable/waitable.go", "pkg/tcpip/link/waitable/waitable_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/registration.go", "runsc/boot/BUILD", "runsc/boot/loader.go", "runsc/boot/network.go"], 
        )
    ])

@problem(
    id="gvisor-0e492a2",
    description="""

Task: gvisor-0e492a2
Bug: Refactor nogo and provide facts render.

Files to Modify:
  - BUILD\n  - Makefile\n  - WORKSPACE\n  - pkg/ring0/BUILD\n  - pkg/ring0/defs_arm64.go\n  - pkg/ring0/entry_amd64.s\n  - pkg/ring0/entry_arm64.s\n  - pkg/ring0/entry_template.go\n  - pkg/ring0/gen_offsets/BUILD\n  - pkg/ring0/offsets_amd64.go\n  - pkg/ring0/offsets_arm64.go\n  - pkg/sentry/platform/kvm/BUILD\n  - pkg/sentry/platform/kvm/bluepill_amd64.s\n  - runsc/flag/flag.go\n  - tools/bazel_gazelle_generate.patch\n  - tools/bazeldefs/defs.bzl\n  - tools/bazeldefs/go.bzl\n  - tools/checkescape/BUILD\n  - tools/checkescape/checkescape.go\n  - tools/checkinfo/BUILD\n  - tools/checkinfo/checkinfo.go\n  - tools/defs.bzl\n  - tools/go_branch.sh\n  - tools/nogo/BUILD\n  - tools/nogo/analyzers.go\n  - tools/nogo/check/BUILD\n  - tools/nogo/check/analyzers.go\n  - tools/nogo/check/build.go\n  - tools/nogo/check/check.go\n  - tools/nogo/check/findings.go\n  - tools/nogo/check/main.go\n  - tools/nogo/cli/BUILD\n  - tools/nogo/cli/cli.go\n  - tools/nogo/config/BUILD\n  - tools/nogo/config/config.go\n  - tools/nogo/config/config_test.go\n  - tools/nogo/config/schema.json\n  - tools/nogo/defs.bzl\n  - tools/nogo/facts/BUILD\n  - tools/nogo/facts/facts.go\n  - tools/nogo/filter/BUILD\n  - tools/nogo/filter/main.go\n  - tools/nogo/flags/BUILD\n  - tools/nogo/flags/flags.go\n  - tools/nogo/main.go\n  - tools/nogo/nogo.go\n  - tools/nogo/objdump/objdump.go\n  - tools/rules_go_visibility.patch\n  - tools/worker/BUILD\n  - tools/worker/worker.go\n  - vdso/BUILD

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="3d578afc8da96bf87e40b27423d063db45e5e4cc",
    test="0e492a2b5e6dde1cda03f962420ffcbba6b0d56d", 
    golden="0e492a2b5e6dde1cda03f962420ffcbba6b0d56d",
)
def gvisor_0e492a2(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="3d578afc8da96bf87e40b27423d063db45e5e4cc",
            test="0e492a2b5e6dde1cda03f962420ffcbba6b0d56d", 
            golden="0e492a2b5e6dde1cda03f962420ffcbba6b0d56d",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["BUILD", "Makefile", "WORKSPACE", "pkg/ring0/BUILD", "pkg/ring0/defs_arm64.go", "pkg/ring0/entry_amd64.s", "pkg/ring0/entry_arm64.s", "pkg/ring0/entry_template.go", "pkg/ring0/gen_offsets/BUILD", "pkg/ring0/offsets_amd64.go", "pkg/ring0/offsets_arm64.go", "pkg/sentry/platform/kvm/BUILD", "pkg/sentry/platform/kvm/bluepill_amd64.s", "runsc/flag/flag.go", "tools/bazel_gazelle_generate.patch", "tools/bazeldefs/defs.bzl", "tools/bazeldefs/go.bzl", "tools/checkescape/BUILD", "tools/checkescape/checkescape.go", "tools/checkinfo/BUILD", "tools/checkinfo/checkinfo.go", "tools/defs.bzl", "tools/go_branch.sh", "tools/nogo/BUILD", "tools/nogo/analyzers.go", "tools/nogo/check/BUILD", "tools/nogo/check/analyzers.go", "tools/nogo/check/build.go", "tools/nogo/check/check.go", "tools/nogo/check/findings.go", "tools/nogo/check/main.go", "tools/nogo/cli/BUILD", "tools/nogo/cli/cli.go", "tools/nogo/config/BUILD", "tools/nogo/config/config.go", "tools/nogo/config/config_test.go", "tools/nogo/config/schema.json", "tools/nogo/defs.bzl", "tools/nogo/facts/BUILD", "tools/nogo/facts/facts.go", "tools/nogo/filter/BUILD", "tools/nogo/filter/main.go", "tools/nogo/flags/BUILD", "tools/nogo/flags/flags.go", "tools/nogo/main.go", "tools/nogo/nogo.go", "tools/nogo/objdump/objdump.go", "tools/rules_go_visibility.patch", "tools/worker/BUILD", "tools/worker/worker.go", "vdso/BUILD"], 
        )
    ])

@problem(
    id="gvisor-196baa6",
    description="""

Task: gvisor-196baa6
Bug: Don't pass route info and net proto to write fns

Files to Modify:
  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/ethernet/ethernet.go\n  - pkg/tcpip/link/ethernet/ethernet_test.go\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/link/loopback/loopback.go\n  - pkg/tcpip/link/muxed/injectable.go\n  - pkg/tcpip/link/muxed/injectable_test.go\n  - pkg/tcpip/link/nested/nested.go\n  - pkg/tcpip/link/pipe/pipe.go\n  - pkg/tcpip/link/qdisc/fifo/fifo.go\n  - pkg/tcpip/link/qdisc/fifo/qdisc_test.go\n  - pkg/tcpip/link/sharedmem/sharedmem.go\n  - pkg/tcpip/link/sharedmem/sharedmem_server.go\n  - pkg/tcpip/link/sharedmem/sharedmem_test.go\n  - pkg/tcpip/link/sniffer/sniffer.go\n  - pkg/tcpip/link/waitable/waitable.go\n  - pkg/tcpip/link/waitable/waitable_test.go\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/internal/testutil/testutil.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/igmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/mld.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/pending_packets.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="c6de0ac8026c77cfd7f68ced7b59480dbf956e7d",
    test="196baa62ca9492d93f17b176859f6eaf539155be", 
    golden="196baa62ca9492d93f17b176859f6eaf539155be",
)
def gvisor_196baa6(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="c6de0ac8026c77cfd7f68ced7b59480dbf956e7d",
            test="196baa62ca9492d93f17b176859f6eaf539155be", 
            golden="196baa62ca9492d93f17b176859f6eaf539155be",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/ethernet/ethernet.go", "pkg/tcpip/link/ethernet/ethernet_test.go", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/link/loopback/loopback.go", "pkg/tcpip/link/muxed/injectable.go", "pkg/tcpip/link/muxed/injectable_test.go", "pkg/tcpip/link/nested/nested.go", "pkg/tcpip/link/pipe/pipe.go", "pkg/tcpip/link/qdisc/fifo/fifo.go", "pkg/tcpip/link/qdisc/fifo/qdisc_test.go", "pkg/tcpip/link/sharedmem/sharedmem.go", "pkg/tcpip/link/sharedmem/sharedmem_server.go", "pkg/tcpip/link/sharedmem/sharedmem_test.go", "pkg/tcpip/link/sniffer/sniffer.go", "pkg/tcpip/link/waitable/waitable.go", "pkg/tcpip/link/waitable/waitable_test.go", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/internal/testutil/testutil.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/igmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/mld.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/pending_packets.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go"], 
        )
    ])

@problem(
    id="gvisor-9768009",
    description="""

Task: gvisor-9768009
Bug: Don't eat error from epoll_ctl EPOLL_CTL_ADD

Files to Modify:
  - images/basic/integrationtest/host_fd.c\n  - pkg/sentry/devices/tundev/tundev.go\n  - pkg/sentry/fs/dev/net_tun.go\n  - pkg/sentry/fs/fdpipe/pipe.go\n  - pkg/sentry/fs/file.go\n  - pkg/sentry/fs/file_overlay.go\n  - pkg/sentry/fs/file_state.go\n  - pkg/sentry/fs/host/file.go\n  - pkg/sentry/fs/host/socket.go\n  - pkg/sentry/fs/inotify.go\n  - pkg/sentry/fs/timerfd/timerfd.go\n  - pkg/sentry/fs/tty/master.go\n  - pkg/sentry/fs/tty/replica.go\n  - pkg/sentry/fsimpl/devpts/master.go\n  - pkg/sentry/fsimpl/devpts/replica.go\n  - pkg/sentry/fsimpl/eventfd/eventfd.go\n  - pkg/sentry/fsimpl/eventfd/eventfd_test.go\n  - pkg/sentry/fsimpl/fuse/dev.go\n  - pkg/sentry/fsimpl/gofer/special_file.go\n  - pkg/sentry/fsimpl/host/host.go\n  - pkg/sentry/fsimpl/mqfs/queue.go\n  - pkg/sentry/fsimpl/overlay/regular_file.go\n  - pkg/sentry/fsimpl/signalfd/signalfd.go\n  - pkg/sentry/fsimpl/timerfd/timerfd.go\n  - pkg/sentry/kernel/epoll/epoll.go\n  - pkg/sentry/kernel/eventfd/eventfd.go\n  - pkg/sentry/kernel/fasync/fasync.go\n  - pkg/sentry/kernel/mq/mq.go\n  - pkg/sentry/kernel/pipe/pipe.go\n  - pkg/sentry/kernel/pipe/vfs.go\n  - pkg/sentry/kernel/signalfd/signalfd.go\n  - pkg/sentry/kernel/time/time.go\n  - pkg/sentry/socket/hostinet/socket.go\n  - pkg/sentry/socket/hostinet/socket_vfs2.go\n  - pkg/sentry/socket/netlink/socket.go\n  - pkg/sentry/socket/netlink/socket_vfs2.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/sentry/socket/unix/transport/host.go\n  - pkg/sentry/socket/unix/transport/unix.go\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/socket/unix/unix_vfs2.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - pkg/sentry/syscalls/linux/vfs2/epoll.go\n  - pkg/sentry/syscalls/linux/vfs2/fd.go\n  - pkg/sentry/syscalls/linux/vfs2/poll.go\n  - pkg/sentry/syscalls/linux/vfs2/read_write.go\n  - pkg/sentry/syscalls/linux/vfs2/splice.go\n  - pkg/sentry/vfs/epoll.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/file_description_impl_util.go\n  - pkg/sentry/vfs/inotify.go\n  - pkg/sentry/vfs/save_restore.go\n  - pkg/waiter/waiter.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="d62190f8b521fa1b4cc7fc26b24b3f821f198bf7",
    test="9768009a797ae71013befe05f8a989d7568eb4a1", 
    golden="9768009a797ae71013befe05f8a989d7568eb4a1",
)
def gvisor_9768009(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d62190f8b521fa1b4cc7fc26b24b3f821f198bf7",
            test="9768009a797ae71013befe05f8a989d7568eb4a1", 
            golden="9768009a797ae71013befe05f8a989d7568eb4a1",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["images/basic/integrationtest/host_fd.c", "pkg/sentry/devices/tundev/tundev.go", "pkg/sentry/fs/dev/net_tun.go", "pkg/sentry/fs/fdpipe/pipe.go", "pkg/sentry/fs/file.go", "pkg/sentry/fs/file_overlay.go", "pkg/sentry/fs/file_state.go", "pkg/sentry/fs/host/file.go", "pkg/sentry/fs/host/socket.go", "pkg/sentry/fs/inotify.go", "pkg/sentry/fs/timerfd/timerfd.go", "pkg/sentry/fs/tty/master.go", "pkg/sentry/fs/tty/replica.go", "pkg/sentry/fsimpl/devpts/master.go", "pkg/sentry/fsimpl/devpts/replica.go", "pkg/sentry/fsimpl/eventfd/eventfd.go", "pkg/sentry/fsimpl/eventfd/eventfd_test.go", "pkg/sentry/fsimpl/fuse/dev.go", "pkg/sentry/fsimpl/gofer/special_file.go", "pkg/sentry/fsimpl/host/host.go", "pkg/sentry/fsimpl/mqfs/queue.go", "pkg/sentry/fsimpl/overlay/regular_file.go", "pkg/sentry/fsimpl/signalfd/signalfd.go", "pkg/sentry/fsimpl/timerfd/timerfd.go", "pkg/sentry/kernel/epoll/epoll.go", "pkg/sentry/kernel/eventfd/eventfd.go", "pkg/sentry/kernel/fasync/fasync.go", "pkg/sentry/kernel/mq/mq.go", "pkg/sentry/kernel/pipe/pipe.go", "pkg/sentry/kernel/pipe/vfs.go", "pkg/sentry/kernel/signalfd/signalfd.go", "pkg/sentry/kernel/time/time.go", "pkg/sentry/socket/hostinet/socket.go", "pkg/sentry/socket/hostinet/socket_vfs2.go", "pkg/sentry/socket/netlink/socket.go", "pkg/sentry/socket/netlink/socket_vfs2.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/sentry/socket/unix/transport/host.go", "pkg/sentry/socket/unix/transport/unix.go", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/socket/unix/unix_vfs2.go", "pkg/sentry/syscalls/linux/sys_file.go", "pkg/sentry/syscalls/linux/vfs2/epoll.go", "pkg/sentry/syscalls/linux/vfs2/fd.go", "pkg/sentry/syscalls/linux/vfs2/poll.go", "pkg/sentry/syscalls/linux/vfs2/read_write.go", "pkg/sentry/syscalls/linux/vfs2/splice.go", "pkg/sentry/vfs/epoll.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/file_description_impl_util.go", "pkg/sentry/vfs/inotify.go", "pkg/sentry/vfs/save_restore.go", "pkg/waiter/waiter.go"], 
        )
    ])

@problem(
    id="gvisor-0fd9b69",
    description="""

Task: gvisor-0fd9b69
Bug: Add Checked methods to go_marshal.

Files to Modify:
  - pkg/abi/linux/file.go\n  - pkg/lisafs/README.md\n  - pkg/lisafs/client.go\n  - pkg/lisafs/client_file.go\n  - pkg/lisafs/connection.go\n  - pkg/lisafs/connection_test.go\n  - pkg/lisafs/fd.go\n  - pkg/lisafs/handlers.go\n  - pkg/lisafs/message.go\n  - pkg/lisafs/sample_message.go\n  - pkg/lisafs/sock_test.go\n  - pkg/marshal/marshal.go\n  - pkg/marshal/primitive/primitive.go\n  - tools/go_marshal/gomarshal/generator.go\n  - tools/go_marshal/gomarshal/generator_interfaces_array_newtype.go\n  - tools/go_marshal/gomarshal/generator_interfaces_primitive_newtype.go\n  - tools/go_marshal/gomarshal/generator_interfaces_struct.go\n  - tools/go_marshal/gomarshal/generator_tests.go\n  - tools/go_marshal/test/test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="889190828c60e621be3c6ce4f9d6692b63911203",
    test="0fd9b69d5ccd85c1958030c796470f56ec22fffa", 
    golden="0fd9b69d5ccd85c1958030c796470f56ec22fffa",
)
def gvisor_0fd9b69(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="889190828c60e621be3c6ce4f9d6692b63911203",
            test="0fd9b69d5ccd85c1958030c796470f56ec22fffa", 
            golden="0fd9b69d5ccd85c1958030c796470f56ec22fffa",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/file.go", "pkg/lisafs/README.md", "pkg/lisafs/client.go", "pkg/lisafs/client_file.go", "pkg/lisafs/connection.go", "pkg/lisafs/connection_test.go", "pkg/lisafs/fd.go", "pkg/lisafs/handlers.go", "pkg/lisafs/message.go", "pkg/lisafs/sample_message.go", "pkg/lisafs/sock_test.go", "pkg/marshal/marshal.go", "pkg/marshal/primitive/primitive.go", "tools/go_marshal/gomarshal/generator.go", "tools/go_marshal/gomarshal/generator_interfaces_array_newtype.go", "tools/go_marshal/gomarshal/generator_interfaces_primitive_newtype.go", "tools/go_marshal/gomarshal/generator_interfaces_struct.go", "tools/go_marshal/gomarshal/generator_tests.go", "tools/go_marshal/test/test.go"], 
        )
    ])

@problem(
    id="gvisor-91f58d2",
    description="""

Task: gvisor-91f58d2
Bug: Update Waitable API.

Files to Modify:
  - pkg/sentry/devices/tundev/tundev.go\n  - pkg/sentry/fs/dev/net_tun.go\n  - pkg/sentry/fs/fdpipe/pipe.go\n  - pkg/sentry/fs/file.go\n  - pkg/sentry/fs/file_overlay.go\n  - pkg/sentry/fs/host/file.go\n  - pkg/sentry/fs/host/wait_test.go\n  - pkg/sentry/fs/lock/lock.go\n  - pkg/sentry/fs/timerfd/timerfd.go\n  - pkg/sentry/fs/tty/master.go\n  - pkg/sentry/fs/tty/replica.go\n  - pkg/sentry/fsimpl/devpts/devpts_test.go\n  - pkg/sentry/fsimpl/devpts/master.go\n  - pkg/sentry/fsimpl/devpts/replica.go\n  - pkg/sentry/fsimpl/eventfd/eventfd.go\n  - pkg/sentry/fsimpl/eventfd/eventfd_test.go\n  - pkg/sentry/fsimpl/fuse/dev.go\n  - pkg/sentry/fsimpl/fuse/dev_test.go\n  - pkg/sentry/fsimpl/gofer/special_file.go\n  - pkg/sentry/fsimpl/host/host.go\n  - pkg/sentry/fsimpl/mqfs/queue.go\n  - pkg/sentry/fsimpl/overlay/regular_file.go\n  - pkg/sentry/fsimpl/signalfd/signalfd.go\n  - pkg/sentry/fsimpl/timerfd/timerfd.go\n  - pkg/sentry/kernel/epoll/epoll.go\n  - pkg/sentry/kernel/eventfd/eventfd.go\n  - pkg/sentry/kernel/eventfd/eventfd_test.go\n  - pkg/sentry/kernel/fasync/fasync.go\n  - pkg/sentry/kernel/mq/mq.go\n  - pkg/sentry/kernel/msgqueue/msgqueue.go\n  - pkg/sentry/kernel/pipe/pipe_test.go\n  - pkg/sentry/kernel/pipe/vfs.go\n  - pkg/sentry/kernel/signalfd/signalfd.go\n  - pkg/sentry/kernel/task_exit.go\n  - pkg/sentry/kernel/task_signals.go\n  - pkg/sentry/kernel/time/time.go\n  - pkg/sentry/socket/hostinet/socket.go\n  - pkg/sentry/socket/hostinet/socket_vfs2.go\n  - pkg/sentry/socket/netlink/socket.go\n  - pkg/sentry/socket/netlink/socket_vfs2.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/sentry/socket/unix/transport/unix.go\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/socket/unix/unix_vfs2.go\n  - pkg/sentry/syscalls/epoll.go\n  - pkg/sentry/syscalls/linux/sys_poll.go\n  - pkg/sentry/syscalls/linux/sys_read.go\n  - pkg/sentry/syscalls/linux/sys_splice.go\n  - pkg/sentry/syscalls/linux/sys_write.go\n  - pkg/sentry/syscalls/linux/vfs2/epoll.go\n  - pkg/sentry/syscalls/linux/vfs2/poll.go\n  - pkg/sentry/syscalls/linux/vfs2/read_write.go\n  - pkg/sentry/syscalls/linux/vfs2/splice.go\n  - pkg/sentry/vfs/epoll.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/file_description_impl_util.go\n  - pkg/sentry/vfs/inotify.go\n  - pkg/sentry/vfs/save_restore.go\n  - pkg/syncevent/broadcaster_test.go\n  - pkg/tcpip/adapters/gonet/gonet.go\n  - pkg/tcpip/adapters/gonet/gonet_test.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/sample/tun_tcp_connect/main.go\n  - pkg/tcpip/sample/tun_tcp_echo/main.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/transport_demuxer_test.go\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/iptables_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/tests/integration/loopback_test.go\n  - pkg/tcpip/tests/integration/multicast_broadcast_test.go\n  - pkg/tcpip/tests/integration/route_test.go\n  - pkg/tcpip/transport/tcp/dual_stack_test.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/tcp_timestamp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - pkg/waiter/waiter.go\n  - pkg/waiter/waiter_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="66fb6859d1d0ce6aa7b9ea034a0f1ebab2a91775",
    test="91f58d2cc8d31d5e81e3bc2bf4b2e5edf7377408", 
    golden="91f58d2cc8d31d5e81e3bc2bf4b2e5edf7377408",
)
def gvisor_91f58d2(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="66fb6859d1d0ce6aa7b9ea034a0f1ebab2a91775",
            test="91f58d2cc8d31d5e81e3bc2bf4b2e5edf7377408", 
            golden="91f58d2cc8d31d5e81e3bc2bf4b2e5edf7377408",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/devices/tundev/tundev.go", "pkg/sentry/fs/dev/net_tun.go", "pkg/sentry/fs/fdpipe/pipe.go", "pkg/sentry/fs/file.go", "pkg/sentry/fs/file_overlay.go", "pkg/sentry/fs/host/file.go", "pkg/sentry/fs/host/wait_test.go", "pkg/sentry/fs/lock/lock.go", "pkg/sentry/fs/timerfd/timerfd.go", "pkg/sentry/fs/tty/master.go", "pkg/sentry/fs/tty/replica.go", "pkg/sentry/fsimpl/devpts/devpts_test.go", "pkg/sentry/fsimpl/devpts/master.go", "pkg/sentry/fsimpl/devpts/replica.go", "pkg/sentry/fsimpl/eventfd/eventfd.go", "pkg/sentry/fsimpl/eventfd/eventfd_test.go", "pkg/sentry/fsimpl/fuse/dev.go", "pkg/sentry/fsimpl/fuse/dev_test.go", "pkg/sentry/fsimpl/gofer/special_file.go", "pkg/sentry/fsimpl/host/host.go", "pkg/sentry/fsimpl/mqfs/queue.go", "pkg/sentry/fsimpl/overlay/regular_file.go", "pkg/sentry/fsimpl/signalfd/signalfd.go", "pkg/sentry/fsimpl/timerfd/timerfd.go", "pkg/sentry/kernel/epoll/epoll.go", "pkg/sentry/kernel/eventfd/eventfd.go", "pkg/sentry/kernel/eventfd/eventfd_test.go", "pkg/sentry/kernel/fasync/fasync.go", "pkg/sentry/kernel/mq/mq.go", "pkg/sentry/kernel/msgqueue/msgqueue.go", "pkg/sentry/kernel/pipe/pipe_test.go", "pkg/sentry/kernel/pipe/vfs.go", "pkg/sentry/kernel/signalfd/signalfd.go", "pkg/sentry/kernel/task_exit.go", "pkg/sentry/kernel/task_signals.go", "pkg/sentry/kernel/time/time.go", "pkg/sentry/socket/hostinet/socket.go", "pkg/sentry/socket/hostinet/socket_vfs2.go", "pkg/sentry/socket/netlink/socket.go", "pkg/sentry/socket/netlink/socket_vfs2.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/sentry/socket/unix/transport/unix.go", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/socket/unix/unix_vfs2.go", "pkg/sentry/syscalls/epoll.go", "pkg/sentry/syscalls/linux/sys_poll.go", "pkg/sentry/syscalls/linux/sys_read.go", "pkg/sentry/syscalls/linux/sys_splice.go", "pkg/sentry/syscalls/linux/sys_write.go", "pkg/sentry/syscalls/linux/vfs2/epoll.go", "pkg/sentry/syscalls/linux/vfs2/poll.go", "pkg/sentry/syscalls/linux/vfs2/read_write.go", "pkg/sentry/syscalls/linux/vfs2/splice.go", "pkg/sentry/vfs/epoll.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/file_description_impl_util.go", "pkg/sentry/vfs/inotify.go", "pkg/sentry/vfs/save_restore.go", "pkg/syncevent/broadcaster_test.go", "pkg/tcpip/adapters/gonet/gonet.go", "pkg/tcpip/adapters/gonet/gonet_test.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/sample/tun_tcp_connect/main.go", "pkg/tcpip/sample/tun_tcp_echo/main.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/transport_demuxer_test.go", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/iptables_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/tests/integration/loopback_test.go", "pkg/tcpip/tests/integration/multicast_broadcast_test.go", "pkg/tcpip/tests/integration/route_test.go", "pkg/tcpip/transport/tcp/dual_stack_test.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/tcp_timestamp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/udp_test.go", "pkg/waiter/waiter.go", "pkg/waiter/waiter_test.go"], 
        )
    ])

@problem(
    id="gvisor-ce4f428",
    description="""

Task: gvisor-ce4f428
Bug: Make {Un}Marshal{Bytes/Unsafe} return remaining buffer.

Files to Modify:
  - pkg/abi/linux/fuse.go\n  - pkg/abi/linux/msgqueue.go\n  - pkg/abi/linux/netfilter.go\n  - pkg/abi/linux/netfilter_ipv6.go\n  - pkg/abi/linux/socket.go\n  - pkg/lisafs/client.go\n  - pkg/lisafs/message.go\n  - pkg/lisafs/sample_message.go\n  - pkg/marshal/marshal.go\n  - pkg/marshal/marshal_impl_util.go\n  - pkg/marshal/primitive/primitive.go\n  - pkg/sentry/fsimpl/fuse/BUILD\n  - pkg/sentry/fsimpl/fuse/connection_test.go\n  - pkg/sentry/fsimpl/fuse/dev_test.go\n  - pkg/sentry/fsimpl/fuse/fusefs.go\n  - pkg/sentry/fsimpl/fuse/request_response.go\n  - pkg/sentry/fsimpl/fuse/utils_test.go\n  - pkg/sentry/loader/elf.go\n  - pkg/sentry/socket/control/control.go\n  - pkg/sentry/socket/control/control_vfs2.go\n  - pkg/sentry/socket/hostinet/socket.go\n  - pkg/sentry/socket/hostinet/stack.go\n  - pkg/sentry/socket/netfilter/extensions.go\n  - pkg/sentry/socket/netfilter/ipv4.go\n  - pkg/sentry/socket/netfilter/ipv6.go\n  - pkg/sentry/socket/netfilter/netfilter.go\n  - pkg/sentry/socket/netfilter/owner_matcher.go\n  - pkg/sentry/socket/netfilter/targets.go\n  - pkg/sentry/socket/netfilter/tcp_matcher.go\n  - pkg/sentry/socket/netfilter/udp_matcher.go\n  - pkg/sentry/socket/netlink/message_test.go\n  - pkg/sentry/socket/netlink/socket.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/socket.go\n  - pkg/sentry/strace/socket.go\n  - tools/go_marshal/gomarshal/generator_interfaces.go\n  - tools/go_marshal/gomarshal/generator_interfaces_array_newtype.go\n  - tools/go_marshal/gomarshal/generator_interfaces_dynamic.go\n  - tools/go_marshal/gomarshal/generator_interfaces_primitive_newtype.go\n  - tools/go_marshal/gomarshal/generator_interfaces_struct.go\n  - tools/go_marshal/test/dynamic.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="822a647018adbd994114cb0dc8932f2853b805aa",
    test="ce4f4283badb6b07baf9f8e6d99e7a5fd15c92db", 
    golden="ce4f4283badb6b07baf9f8e6d99e7a5fd15c92db",
)
def gvisor_ce4f428(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="822a647018adbd994114cb0dc8932f2853b805aa",
            test="ce4f4283badb6b07baf9f8e6d99e7a5fd15c92db", 
            golden="ce4f4283badb6b07baf9f8e6d99e7a5fd15c92db",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/fuse.go", "pkg/abi/linux/msgqueue.go", "pkg/abi/linux/netfilter.go", "pkg/abi/linux/netfilter_ipv6.go", "pkg/abi/linux/socket.go", "pkg/lisafs/client.go", "pkg/lisafs/message.go", "pkg/lisafs/sample_message.go", "pkg/marshal/marshal.go", "pkg/marshal/marshal_impl_util.go", "pkg/marshal/primitive/primitive.go", "pkg/sentry/fsimpl/fuse/BUILD", "pkg/sentry/fsimpl/fuse/connection_test.go", "pkg/sentry/fsimpl/fuse/dev_test.go", "pkg/sentry/fsimpl/fuse/fusefs.go", "pkg/sentry/fsimpl/fuse/request_response.go", "pkg/sentry/fsimpl/fuse/utils_test.go", "pkg/sentry/loader/elf.go", "pkg/sentry/socket/control/control.go", "pkg/sentry/socket/control/control_vfs2.go", "pkg/sentry/socket/hostinet/socket.go", "pkg/sentry/socket/hostinet/stack.go", "pkg/sentry/socket/netfilter/extensions.go", "pkg/sentry/socket/netfilter/ipv4.go", "pkg/sentry/socket/netfilter/ipv6.go", "pkg/sentry/socket/netfilter/netfilter.go", "pkg/sentry/socket/netfilter/owner_matcher.go", "pkg/sentry/socket/netfilter/targets.go", "pkg/sentry/socket/netfilter/tcp_matcher.go", "pkg/sentry/socket/netfilter/udp_matcher.go", "pkg/sentry/socket/netlink/message_test.go", "pkg/sentry/socket/netlink/socket.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/socket.go", "pkg/sentry/strace/socket.go", "tools/go_marshal/gomarshal/generator_interfaces.go", "tools/go_marshal/gomarshal/generator_interfaces_array_newtype.go", "tools/go_marshal/gomarshal/generator_interfaces_dynamic.go", "tools/go_marshal/gomarshal/generator_interfaces_primitive_newtype.go", "tools/go_marshal/gomarshal/generator_interfaces_struct.go", "tools/go_marshal/test/dynamic.go"], 
        )
    ])

@problem(
    id="gvisor-8682ce6",
    description="""

Task: gvisor-8682ce6
Bug: Remove state:'nosave'/'zerovalue' annotations from all waiter.Queues.

Files to Modify:
  - pkg/sentry/fs/fdpipe/pipe.go\n  - pkg/sentry/fs/host/inode.go\n  - pkg/sentry/fs/inotify.go\n  - pkg/sentry/fs/lock/lock.go\n  - pkg/sentry/fs/timerfd/timerfd.go\n  - pkg/sentry/fs/tty/line_discipline.go\n  - pkg/sentry/kernel/BUILD\n  - pkg/sentry/kernel/epoll/epoll.go\n  - pkg/sentry/kernel/epoll/epoll_state.go\n  - pkg/sentry/kernel/eventfd/eventfd.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/pipe/pipe.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/kernel/threads.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/epoll.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="ab1ef0baba1d15c4d4e7717d23cf8b32fd6b5feb",
    test="8682ce689e928ec32ec810a7eb038fb582c66093", 
    golden="8682ce689e928ec32ec810a7eb038fb582c66093",
)
def gvisor_8682ce6(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="ab1ef0baba1d15c4d4e7717d23cf8b32fd6b5feb",
            test="8682ce689e928ec32ec810a7eb038fb582c66093", 
            golden="8682ce689e928ec32ec810a7eb038fb582c66093",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fs/fdpipe/pipe.go", "pkg/sentry/fs/host/inode.go", "pkg/sentry/fs/inotify.go", "pkg/sentry/fs/lock/lock.go", "pkg/sentry/fs/timerfd/timerfd.go", "pkg/sentry/fs/tty/line_discipline.go", "pkg/sentry/kernel/BUILD", "pkg/sentry/kernel/epoll/epoll.go", "pkg/sentry/kernel/epoll/epoll_state.go", "pkg/sentry/kernel/eventfd/eventfd.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/pipe/pipe.go", "pkg/sentry/kernel/task.go", "pkg/sentry/kernel/threads.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/epoll.cc"], 
        )
    ])

@problem(
    id="gvisor-6fccc18",
    description="""

Task: gvisor-6fccc18
Bug: [lisa] Implement lisafs protocol methods in VFS2 gofer client and fsgofer.

Files to Modify:
  - pkg/abi/linux/file.go\n  - pkg/lisafs/BUILD\n  - pkg/lisafs/client.go\n  - pkg/lisafs/client_file.go\n  - pkg/lisafs/connection.go\n  - pkg/lisafs/fd.go\n  - pkg/lisafs/handlers.go\n  - pkg/lisafs/message.go\n  - pkg/lisafs/testsuite/BUILD\n  - pkg/lisafs/testsuite/testsuite.go\n  - pkg/sentry/fsimpl/gofer/BUILD\n  - pkg/sentry/fsimpl/gofer/directory.go\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/gofer_test.go\n  - pkg/sentry/fsimpl/gofer/handle.go\n  - pkg/sentry/fsimpl/gofer/p9file.go\n  - pkg/sentry/fsimpl/gofer/regular_file.go\n  - pkg/sentry/fsimpl/gofer/revalidate.go\n  - pkg/sentry/fsimpl/gofer/save_restore.go\n  - pkg/sentry/fsimpl/gofer/socket.go\n  - pkg/sentry/fsimpl/gofer/special_file.go\n  - pkg/sentry/fsimpl/gofer/symlink.go\n  - pkg/sentry/fsimpl/gofer/time.go\n  - pkg/sentry/vfs/resolving_path.go\n  - runsc/fsgofer/BUILD\n  - runsc/fsgofer/fsgofer_test.go\n  - runsc/fsgofer/fsgofer_unsafe.go\n  - runsc/fsgofer/lisafs.go\n  - runsc/fsgofer/lisafs_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="e819029f3ad059bfc1635b7f2a196c332fa7532f",
    test="6fccc185609e37b0e3346f8df91bdcb37bc990db", 
    golden="6fccc185609e37b0e3346f8df91bdcb37bc990db",
)
def gvisor_6fccc18(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="e819029f3ad059bfc1635b7f2a196c332fa7532f",
            test="6fccc185609e37b0e3346f8df91bdcb37bc990db", 
            golden="6fccc185609e37b0e3346f8df91bdcb37bc990db",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/file.go", "pkg/lisafs/BUILD", "pkg/lisafs/client.go", "pkg/lisafs/client_file.go", "pkg/lisafs/connection.go", "pkg/lisafs/fd.go", "pkg/lisafs/handlers.go", "pkg/lisafs/message.go", "pkg/lisafs/testsuite/BUILD", "pkg/lisafs/testsuite/testsuite.go", "pkg/sentry/fsimpl/gofer/BUILD", "pkg/sentry/fsimpl/gofer/directory.go", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/gofer_test.go", "pkg/sentry/fsimpl/gofer/handle.go", "pkg/sentry/fsimpl/gofer/p9file.go", "pkg/sentry/fsimpl/gofer/regular_file.go", "pkg/sentry/fsimpl/gofer/revalidate.go", "pkg/sentry/fsimpl/gofer/save_restore.go", "pkg/sentry/fsimpl/gofer/socket.go", "pkg/sentry/fsimpl/gofer/special_file.go", "pkg/sentry/fsimpl/gofer/symlink.go", "pkg/sentry/fsimpl/gofer/time.go", "pkg/sentry/vfs/resolving_path.go", "runsc/fsgofer/BUILD", "runsc/fsgofer/fsgofer_test.go", "runsc/fsgofer/fsgofer_unsafe.go", "runsc/fsgofer/lisafs.go", "runsc/fsgofer/lisafs_test.go"], 
        )
    ])

@problem(
    id="gvisor-d139087",
    description="""

Task: gvisor-d139087
Bug: [lisa] lisafs package POC.

Files to Modify:
  - pkg/lisafs/BUILD\n  - pkg/lisafs/README.md\n  - pkg/lisafs/channel.go\n  - pkg/lisafs/client.go\n  - pkg/lisafs/communicator.go\n  - pkg/lisafs/connection.go\n  - pkg/lisafs/connection_test.go\n  - pkg/lisafs/fd.go\n  - pkg/lisafs/handlers.go\n  - pkg/lisafs/lisafs.go\n  - pkg/lisafs/message.go\n  - pkg/lisafs/sample_message.go\n  - pkg/lisafs/server.go\n  - pkg/lisafs/sock.go\n  - pkg/lisafs/sock_test.go\n  - pkg/p9/client.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="89a0011c100d778cd8a0cc5e1b14996461c66629",
    test="d139087b3f7be1fdc1af151e8548c4bbdc199875", 
    golden="d139087b3f7be1fdc1af151e8548c4bbdc199875",
)
def gvisor_d139087(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="89a0011c100d778cd8a0cc5e1b14996461c66629",
            test="d139087b3f7be1fdc1af151e8548c4bbdc199875", 
            golden="d139087b3f7be1fdc1af151e8548c4bbdc199875",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/lisafs/BUILD", "pkg/lisafs/README.md", "pkg/lisafs/channel.go", "pkg/lisafs/client.go", "pkg/lisafs/communicator.go", "pkg/lisafs/connection.go", "pkg/lisafs/connection_test.go", "pkg/lisafs/fd.go", "pkg/lisafs/handlers.go", "pkg/lisafs/lisafs.go", "pkg/lisafs/message.go", "pkg/lisafs/sample_message.go", "pkg/lisafs/server.go", "pkg/lisafs/sock.go", "pkg/lisafs/sock_test.go", "pkg/p9/client.go"], 
        )
    ])

@problem(
    id="gvisor-dfb3273",
    description="""

Task: gvisor-dfb3273
Bug: Support sending with packet sockets

Files to Modify:
  - pkg/sentry/socket/socket.go\n  - pkg/tcpip/link/loopback/loopback.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint_state.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/endpoint_state.go\n  - runsc/boot/loader.go\n  - runsc/config/config.go\n  - runsc/config/flags.go\n  - test/runner/main.go\n  - test/syscalls/linux/packet_socket.cc\n  - test/syscalls/linux/packet_socket_raw.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="2d3919532a7531083a5e4db956401ff0e1356a77",
    test="dfb3273f887a80c25a6d133fd5a082153ba58570", 
    golden="dfb3273f887a80c25a6d133fd5a082153ba58570",
)
def gvisor_dfb3273(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="2d3919532a7531083a5e4db956401ff0e1356a77",
            test="dfb3273f887a80c25a6d133fd5a082153ba58570", 
            golden="dfb3273f887a80c25a6d133fd5a082153ba58570",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/socket/socket.go", "pkg/tcpip/link/loopback/loopback.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/packet/endpoint_state.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/endpoint_state.go", "runsc/boot/loader.go", "runsc/config/config.go", "runsc/config/flags.go", "test/runner/main.go", "test/syscalls/linux/packet_socket.cc", "test/syscalls/linux/packet_socket_raw.cc"], 
        )
    ])

@problem(
    id="gvisor-979d6e7",
    description="""

Task: gvisor-979d6e7
Bug: Support RTM_DELLINK

Files to Modify:
  - pkg/sentry/inet/inet.go\n  - pkg/sentry/inet/test_stack.go\n  - pkg/sentry/socket/hostinet/stack.go\n  - pkg/sentry/socket/netlink/route/protocol.go\n  - pkg/sentry/socket/netstack/stack.go\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/link/fdbased/mmap.go\n  - pkg/tcpip/link/fdbased/mmap_unsafe.go\n  - pkg/tcpip/link/fdbased/packet_dispatchers.go\n  - pkg/tcpip/link/qdisc/fifo/endpoint.go\n  - pkg/tcpip/link/rawfile/rawfile_unsafe.go\n  - pkg/tcpip/network/ipv4/BUILD\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - test/e2e/integration_test.go\n  - test/syscalls/linux/socket_netlink_route.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="c9aac64e0f6712f51166a4bfb1e66190e80e23ae",
    test="979d6e7d77b17e94defc29515180cc75d3560383", 
    golden="979d6e7d77b17e94defc29515180cc75d3560383",
)
def gvisor_979d6e7(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="c9aac64e0f6712f51166a4bfb1e66190e80e23ae",
            test="979d6e7d77b17e94defc29515180cc75d3560383", 
            golden="979d6e7d77b17e94defc29515180cc75d3560383",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/inet/inet.go", "pkg/sentry/inet/test_stack.go", "pkg/sentry/socket/hostinet/stack.go", "pkg/sentry/socket/netlink/route/protocol.go", "pkg/sentry/socket/netstack/stack.go", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/link/fdbased/mmap.go", "pkg/tcpip/link/fdbased/mmap_unsafe.go", "pkg/tcpip/link/fdbased/packet_dispatchers.go", "pkg/tcpip/link/qdisc/fifo/endpoint.go", "pkg/tcpip/link/rawfile/rawfile_unsafe.go", "pkg/tcpip/network/ipv4/BUILD", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "test/e2e/integration_test.go", "test/syscalls/linux/socket_netlink_route.cc"], 
        )
    ])

@problem(
    id="gvisor-7132b9a",
    description="""

Task: gvisor-7132b9a
Bug: Fix GoLand analyzer errors under runsc/...

Files to Modify:
  - runsc/boot/events.go\n  - runsc/boot/fs.go\n  - runsc/cgroup/cgroup.go\n  - runsc/cgroup/cgroup_test.go\n  - runsc/cli/main.go\n  - runsc/cmd/capability_test.go\n  - runsc/cmd/do.go\n  - runsc/cmd/error.go\n  - runsc/cmd/events.go\n  - runsc/cmd/gofer.go\n  - runsc/cmd/help.go\n  - runsc/cmd/install.go\n  - runsc/cmd/list.go\n  - runsc/cmd/mitigate_test.go\n  - runsc/cmd/pause.go\n  - runsc/cmd/resume.go\n  - runsc/cmd/start.go\n  - runsc/cmd/state.go\n  - runsc/cmd/syscalls.go\n  - runsc/cmd/verity_prepare.go\n  - runsc/config/config_test.go\n  - runsc/container/console_test.go\n  - runsc/container/container.go\n  - runsc/container/container_test.go\n  - runsc/container/hook.go\n  - runsc/container/multi_container_test.go\n  - runsc/container/shared_volume_test.go\n  - runsc/container/state_file.go\n  - runsc/fsgofer/fsgofer.go\n  - runsc/fsgofer/fsgofer_test.go\n  - runsc/mitigate/mitigate.go\n  - runsc/mitigate/mitigate_test.go\n  - runsc/sandbox/network.go\n  - runsc/sandbox/sandbox.go\n  - runsc/specutils/fs.go\n  - runsc/specutils/namespace.go\n  - runsc/specutils/specutils_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="e3fdd1593217894328d5a917bbc356d0a7d145f0",
    test="7132b9a07b55b1c2944f19bb938878d147785a72", 
    golden="7132b9a07b55b1c2944f19bb938878d147785a72",
)
def gvisor_7132b9a(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="e3fdd1593217894328d5a917bbc356d0a7d145f0",
            test="7132b9a07b55b1c2944f19bb938878d147785a72", 
            golden="7132b9a07b55b1c2944f19bb938878d147785a72",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["runsc/boot/events.go", "runsc/boot/fs.go", "runsc/cgroup/cgroup.go", "runsc/cgroup/cgroup_test.go", "runsc/cli/main.go", "runsc/cmd/capability_test.go", "runsc/cmd/do.go", "runsc/cmd/error.go", "runsc/cmd/events.go", "runsc/cmd/gofer.go", "runsc/cmd/help.go", "runsc/cmd/install.go", "runsc/cmd/list.go", "runsc/cmd/mitigate_test.go", "runsc/cmd/pause.go", "runsc/cmd/resume.go", "runsc/cmd/start.go", "runsc/cmd/state.go", "runsc/cmd/syscalls.go", "runsc/cmd/verity_prepare.go", "runsc/config/config_test.go", "runsc/container/console_test.go", "runsc/container/container.go", "runsc/container/container_test.go", "runsc/container/hook.go", "runsc/container/multi_container_test.go", "runsc/container/shared_volume_test.go", "runsc/container/state_file.go", "runsc/fsgofer/fsgofer.go", "runsc/fsgofer/fsgofer_test.go", "runsc/mitigate/mitigate.go", "runsc/mitigate/mitigate_test.go", "runsc/sandbox/network.go", "runsc/sandbox/sandbox.go", "runsc/specutils/fs.go", "runsc/specutils/namespace.go", "runsc/specutils/specutils_test.go"], 
        )
    ])

@problem(
    id="gvisor-16b751b",
    description="""

Task: gvisor-16b751b
Bug: Mix checklocks and atomic analyzers.

Files to Modify:
  - nogo.yaml\n  - pkg/sentry/fs/dirent.go\n  - pkg/sentry/fs/fs.go\n  - pkg/sentry/fs/gofer/inode_state.go\n  - pkg/sentry/fs/gofer/path.go\n  - pkg/sentry/fs/gofer/session.go\n  - pkg/sentry/fs/gofer/socket.go\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/revalidate.go\n  - pkg/sentry/fsimpl/gofer/symlink.go\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/overlay/filesystem.go\n  - pkg/sentry/fsimpl/verity/filesystem.go\n  - pkg/sentry/kernel/futex/futex.go\n  - pkg/sentry/kernel/pipe/pipe_unsafe.go\n  - pkg/sentry/kernel/pipe/pipe_util.go\n  - pkg/sentry/kernel/ptrace.go\n  - pkg/sentry/kernel/sessions.go\n  - pkg/sentry/mm/syscalls.go\n  - pkg/sentry/pgalloc/pgalloc.go\n  - pkg/sentry/time/calibrated_clock_test.go\n  - pkg/sentry/vfs/dentry.go\n  - pkg/sync/mutex_test.go\n  - pkg/sync/mutex_unsafe.go\n  - pkg/sync/rwmutex_test.go\n  - pkg/sync/rwmutex_unsafe.go\n  - pkg/tcpip/network/internal/ip/generic_multicast_protocol_test.go\n  - pkg/tcpip/stack/addressable_endpoint_state.go\n  - pkg/tcpip/stack/conntrack.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/dispatcher.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/forwarder.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - runsc/cmd/boot.go\n  - runsc/cmd/gofer.go\n  - tools/bazeldefs/BUILD\n  - tools/checkescape/BUILD\n  - tools/checkescape/checkescape.go\n  - tools/checklocks/BUILD\n  - tools/checklocks/README.md\n  - tools/checklocks/analysis.go\n  - tools/checklocks/annotations.go\n  - tools/checklocks/checklocks.go\n  - tools/checklocks/facts.go\n  - tools/checklocks/state.go\n  - tools/checklocks/test/BUILD\n  - tools/checklocks/test/alignment.go\n  - tools/checklocks/test/atomics.go\n  - tools/checklocks/test/basics.go\n  - tools/checklocks/test/branches.go\n  - tools/checklocks/test/closures.go\n  - tools/checklocks/test/defer.go\n  - tools/checklocks/test/incompat.go\n  - tools/checklocks/test/methods.go\n  - tools/checklocks/test/parameters.go\n  - tools/checklocks/test/return.go\n  - tools/checklocks/test/test.go\n  - tools/nogo/BUILD\n  - tools/nogo/check/main.go\n  - tools/nogo/defs.bzl\n  - tools/nogo/nogo.go\n  - tools/nogo/objdump/BUILD\n  - tools/nogo/objdump/objdump.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="570ca571805d6939c4c24b6a88660eefaf558ae7",
    test="16b751b6c610ec2c5a913cb8a818e9239ee7da71", 
    golden="16b751b6c610ec2c5a913cb8a818e9239ee7da71",
)
def gvisor_16b751b(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="570ca571805d6939c4c24b6a88660eefaf558ae7",
            test="16b751b6c610ec2c5a913cb8a818e9239ee7da71", 
            golden="16b751b6c610ec2c5a913cb8a818e9239ee7da71",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["nogo.yaml", "pkg/sentry/fs/dirent.go", "pkg/sentry/fs/fs.go", "pkg/sentry/fs/gofer/inode_state.go", "pkg/sentry/fs/gofer/path.go", "pkg/sentry/fs/gofer/session.go", "pkg/sentry/fs/gofer/socket.go", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/revalidate.go", "pkg/sentry/fsimpl/gofer/symlink.go", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/overlay/filesystem.go", "pkg/sentry/fsimpl/verity/filesystem.go", "pkg/sentry/kernel/futex/futex.go", "pkg/sentry/kernel/pipe/pipe_unsafe.go", "pkg/sentry/kernel/pipe/pipe_util.go", "pkg/sentry/kernel/ptrace.go", "pkg/sentry/kernel/sessions.go", "pkg/sentry/mm/syscalls.go", "pkg/sentry/pgalloc/pgalloc.go", "pkg/sentry/time/calibrated_clock_test.go", "pkg/sentry/vfs/dentry.go", "pkg/sync/mutex_test.go", "pkg/sync/mutex_unsafe.go", "pkg/sync/rwmutex_test.go", "pkg/sync/rwmutex_unsafe.go", "pkg/tcpip/network/internal/ip/generic_multicast_protocol_test.go", "pkg/tcpip/stack/addressable_endpoint_state.go", "pkg/tcpip/stack/conntrack.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/dispatcher.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/forwarder.go", "pkg/tcpip/transport/udp/endpoint.go", "runsc/cmd/boot.go", "runsc/cmd/gofer.go", "tools/bazeldefs/BUILD", "tools/checkescape/BUILD", "tools/checkescape/checkescape.go", "tools/checklocks/BUILD", "tools/checklocks/README.md", "tools/checklocks/analysis.go", "tools/checklocks/annotations.go", "tools/checklocks/checklocks.go", "tools/checklocks/facts.go", "tools/checklocks/state.go", "tools/checklocks/test/BUILD", "tools/checklocks/test/alignment.go", "tools/checklocks/test/atomics.go", "tools/checklocks/test/basics.go", "tools/checklocks/test/branches.go", "tools/checklocks/test/closures.go", "tools/checklocks/test/defer.go", "tools/checklocks/test/incompat.go", "tools/checklocks/test/methods.go", "tools/checklocks/test/parameters.go", "tools/checklocks/test/return.go", "tools/checklocks/test/test.go", "tools/nogo/BUILD", "tools/nogo/check/main.go", "tools/nogo/defs.bzl", "tools/nogo/nogo.go", "tools/nogo/objdump/BUILD", "tools/nogo/objdump/objdump.go"], 
        )
    ])

@problem(
    id="gvisor-9ede1a6",
    description="""

Task: gvisor-9ede1a6
Bug: [op] Move SignalInfo to abi/linux package.

Files to Modify:
  - pkg/abi/linux/signal.go\n  - pkg/sentry/arch/BUILD\n  - pkg/sentry/arch/arch.go\n  - pkg/sentry/arch/signal.go\n  - pkg/sentry/arch/signal_amd64.go\n  - pkg/sentry/arch/signal_arm64.go\n  - pkg/sentry/arch/signal_info.go\n  - pkg/sentry/arch/stack.go\n  - pkg/sentry/kernel/fasync/BUILD\n  - pkg/sentry/kernel/fasync/fasync.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/pending_signals.go\n  - pkg/sentry/kernel/pending_signals_state.go\n  - pkg/sentry/kernel/posixtimer.go\n  - pkg/sentry/kernel/ptrace.go\n  - pkg/sentry/kernel/seccomp.go\n  - pkg/sentry/kernel/sessions.go\n  - pkg/sentry/kernel/signal.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/kernel/task_exit.go\n  - pkg/sentry/kernel/task_signals.go\n  - pkg/sentry/kernel/thread_group.go\n  - pkg/sentry/platform/kvm/BUILD\n  - pkg/sentry/platform/kvm/context.go\n  - pkg/sentry/platform/kvm/kvm_amd64_test.go\n  - pkg/sentry/platform/kvm/kvm_test.go\n  - pkg/sentry/platform/kvm/machine_amd64.go\n  - pkg/sentry/platform/kvm/machine_arm64.go\n  - pkg/sentry/platform/kvm/machine_arm64_unsafe.go\n  - pkg/sentry/platform/platform.go\n  - pkg/sentry/platform/ptrace/ptrace.go\n  - pkg/sentry/platform/ptrace/ptrace_unsafe.go\n  - pkg/sentry/platform/ptrace/subprocess.go\n  - pkg/sentry/platform/ptrace/subprocess_amd64.go\n  - pkg/sentry/platform/ptrace/subprocess_arm64.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - pkg/sentry/syscalls/linux/sys_signal.go\n  - pkg/sentry/syscalls/linux/sys_thread.go\n  - pkg/sentry/syscalls/linux/vfs2/setstat.go\n  - runsc/boot/loader.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="d3ebc2db68974daa5d3528568c0144743ac88593",
    test="9ede1a6058131b50340427c8d0fd3a9ccef5e300", 
    golden="9ede1a6058131b50340427c8d0fd3a9ccef5e300",
)
def gvisor_9ede1a6(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d3ebc2db68974daa5d3528568c0144743ac88593",
            test="9ede1a6058131b50340427c8d0fd3a9ccef5e300", 
            golden="9ede1a6058131b50340427c8d0fd3a9ccef5e300",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/signal.go", "pkg/sentry/arch/BUILD", "pkg/sentry/arch/arch.go", "pkg/sentry/arch/signal.go", "pkg/sentry/arch/signal_amd64.go", "pkg/sentry/arch/signal_arm64.go", "pkg/sentry/arch/signal_info.go", "pkg/sentry/arch/stack.go", "pkg/sentry/kernel/fasync/BUILD", "pkg/sentry/kernel/fasync/fasync.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/pending_signals.go", "pkg/sentry/kernel/pending_signals_state.go", "pkg/sentry/kernel/posixtimer.go", "pkg/sentry/kernel/ptrace.go", "pkg/sentry/kernel/seccomp.go", "pkg/sentry/kernel/sessions.go", "pkg/sentry/kernel/signal.go", "pkg/sentry/kernel/task.go", "pkg/sentry/kernel/task_exit.go", "pkg/sentry/kernel/task_signals.go", "pkg/sentry/kernel/thread_group.go", "pkg/sentry/platform/kvm/BUILD", "pkg/sentry/platform/kvm/context.go", "pkg/sentry/platform/kvm/kvm_amd64_test.go", "pkg/sentry/platform/kvm/kvm_test.go", "pkg/sentry/platform/kvm/machine_amd64.go", "pkg/sentry/platform/kvm/machine_arm64.go", "pkg/sentry/platform/kvm/machine_arm64_unsafe.go", "pkg/sentry/platform/platform.go", "pkg/sentry/platform/ptrace/ptrace.go", "pkg/sentry/platform/ptrace/ptrace_unsafe.go", "pkg/sentry/platform/ptrace/subprocess.go", "pkg/sentry/platform/ptrace/subprocess_amd64.go", "pkg/sentry/platform/ptrace/subprocess_arm64.go", "pkg/sentry/syscalls/linux/sys_file.go", "pkg/sentry/syscalls/linux/sys_signal.go", "pkg/sentry/syscalls/linux/sys_thread.go", "pkg/sentry/syscalls/linux/vfs2/setstat.go", "runsc/boot/loader.go"], 
        )
    ])

@problem(
    id="gvisor-3fff4c4",
    description="""

Task: gvisor-3fff4c4
Bug: Move SO_RCVBUF to socketops.

Files to Modify:
  - pkg/sentry/fs/host/socket.go\n  - pkg/sentry/fsimpl/host/socket.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/unix/transport/connectioned.go\n  - pkg/sentry/socket/unix/transport/connectioned_state.go\n  - pkg/sentry/socket/unix/transport/connectionless.go\n  - pkg/sentry/socket/unix/transport/connectionless_state.go\n  - pkg/sentry/socket/unix/transport/unix.go\n  - pkg/tcpip/socketops.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_options.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/tcp.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/icmp/endpoint_state.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint_state.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint_state.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/endpoint_state.go\n  - pkg/tcpip/transport/tcp/rcv.go\n  - pkg/tcpip/transport/tcp/segment_queue.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/endpoint_state.go\n  - test/syscalls/linux/packet_socket_raw.cc\n  - test/syscalls/linux/raw_socket.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound.cc\n  - test/syscalls/linux/udp_socket.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="2c8379d95738bb2bc10d2cc7cead6889379e244c",
    test="3fff4c4a0fbb1b132348d4b82f61cc38a4cc6cb2", 
    golden="3fff4c4a0fbb1b132348d4b82f61cc38a4cc6cb2",
)
def gvisor_3fff4c4(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="2c8379d95738bb2bc10d2cc7cead6889379e244c",
            test="3fff4c4a0fbb1b132348d4b82f61cc38a4cc6cb2", 
            golden="3fff4c4a0fbb1b132348d4b82f61cc38a4cc6cb2",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fs/host/socket.go", "pkg/sentry/fsimpl/host/socket.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/unix/transport/connectioned.go", "pkg/sentry/socket/unix/transport/connectioned_state.go", "pkg/sentry/socket/unix/transport/connectionless.go", "pkg/sentry/socket/unix/transport/connectionless_state.go", "pkg/sentry/socket/unix/transport/unix.go", "pkg/tcpip/socketops.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_options.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/tcp.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/icmp/endpoint_state.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/packet/endpoint_state.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/raw/endpoint_state.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/endpoint_state.go", "pkg/tcpip/transport/tcp/rcv.go", "pkg/tcpip/transport/tcp/segment_queue.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/endpoint_state.go", "test/syscalls/linux/packet_socket_raw.cc", "test/syscalls/linux/raw_socket.cc", "test/syscalls/linux/socket_ipv4_udp_unbound.cc", "test/syscalls/linux/udp_socket.cc"], 
        )
    ])

@problem(
    id="gvisor-7bfc76d",
    description="""

Task: gvisor-7bfc76d
Bug: De-duplicate TCP state in TCPEndpointState vs tcp.endpoint

Files to Modify:
  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_global_state.go\n  - pkg/tcpip/stack/tcp.go\n  - pkg/tcpip/transport/tcp/BUILD\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/cubic.go\n  - pkg/tcpip/transport/tcp/cubic_state.go\n  - pkg/tcpip/transport/tcp/dispatcher.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/endpoint_state.go\n  - pkg/tcpip/transport/tcp/rack.go\n  - pkg/tcpip/transport/tcp/rack_state.go\n  - pkg/tcpip/transport/tcp/rcv.go\n  - pkg/tcpip/transport/tcp/reno.go\n  - pkg/tcpip/transport/tcp/reno_recovery.go\n  - pkg/tcpip/transport/tcp/sack_recovery.go\n  - pkg/tcpip/transport/tcp/snd.go\n  - pkg/tcpip/transport/tcp/snd_state.go\n  - pkg/tcpip/transport/tcp/tcp_rack_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="276ff149a4555b69c4c99fdcd4e1a22ccc8b9463",
    test="7bfc76d946b6c3f02fc32831ddc282ac2816d5ed", 
    golden="7bfc76d946b6c3f02fc32831ddc282ac2816d5ed",
)
def gvisor_7bfc76d(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="276ff149a4555b69c4c99fdcd4e1a22ccc8b9463",
            test="7bfc76d946b6c3f02fc32831ddc282ac2816d5ed", 
            golden="7bfc76d946b6c3f02fc32831ddc282ac2816d5ed",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_global_state.go", "pkg/tcpip/stack/tcp.go", "pkg/tcpip/transport/tcp/BUILD", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/cubic.go", "pkg/tcpip/transport/tcp/cubic_state.go", "pkg/tcpip/transport/tcp/dispatcher.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/endpoint_state.go", "pkg/tcpip/transport/tcp/rack.go", "pkg/tcpip/transport/tcp/rack_state.go", "pkg/tcpip/transport/tcp/rcv.go", "pkg/tcpip/transport/tcp/reno.go", "pkg/tcpip/transport/tcp/reno_recovery.go", "pkg/tcpip/transport/tcp/sack_recovery.go", "pkg/tcpip/transport/tcp/snd.go", "pkg/tcpip/transport/tcp/snd_state.go", "pkg/tcpip/transport/tcp/tcp_rack_test.go"], 
        )
    ])

@problem(
    id="gvisor-276ff14",
    description="""

Task: gvisor-276ff14
Bug: Add MultiGetAttr message to 9P

Files to Modify:
  - nogo.yaml\n  - pkg/p9/client_file.go\n  - pkg/p9/file.go\n  - pkg/p9/handlers.go\n  - pkg/p9/messages.go\n  - pkg/p9/p9.go\n  - pkg/p9/version.go\n  - pkg/sentry/fsimpl/gofer/BUILD\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/p9file.go\n  - pkg/sentry/fsimpl/gofer/revalidate.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/opath.go\n  - pkg/sentry/vfs/resolving_path.go\n  - pkg/sentry/vfs/vfs.go\n  - runsc/fsgofer/fsgofer.go\n  - runsc/fsgofer/fsgofer_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="8ad6657a22b0eaaef7d1b4a31553e826a87e9190",
    test="276ff149a4555b69c4c99fdcd4e1a22ccc8b9463", 
    golden="276ff149a4555b69c4c99fdcd4e1a22ccc8b9463",
)
def gvisor_276ff14(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="8ad6657a22b0eaaef7d1b4a31553e826a87e9190",
            test="276ff149a4555b69c4c99fdcd4e1a22ccc8b9463", 
            golden="276ff149a4555b69c4c99fdcd4e1a22ccc8b9463",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["nogo.yaml", "pkg/p9/client_file.go", "pkg/p9/file.go", "pkg/p9/handlers.go", "pkg/p9/messages.go", "pkg/p9/p9.go", "pkg/p9/version.go", "pkg/sentry/fsimpl/gofer/BUILD", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/p9file.go", "pkg/sentry/fsimpl/gofer/revalidate.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/opath.go", "pkg/sentry/vfs/resolving_path.go", "pkg/sentry/vfs/vfs.go", "runsc/fsgofer/fsgofer.go", "runsc/fsgofer/fsgofer_test.go"], 
        )
    ])

@problem(
    id="gvisor-d1edabd",
    description="""

Task: gvisor-d1edabd
Bug: iptables: support postrouting hook and SNAT target

Files to Modify:
  - pkg/abi/linux/netfilter.go\n  - pkg/sentry/socket/netfilter/netfilter.go\n  - pkg/sentry/socket/netfilter/targets.go\n  - pkg/tcpip/network/internal/ip/stats.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/conntrack.go\n  - pkg/tcpip/stack/hook_string.go\n  - pkg/tcpip/stack/iptables.go\n  - pkg/tcpip/stack/iptables_targets.go\n  - pkg/tcpip/stack/packet_buffer.go\n  - pkg/tcpip/tcpip.go\n  - test/iptables/iptables_test.go\n  - test/iptables/iptables_util.go\n  - test/iptables/nat.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="ea7faa50579d3d76c6cbb1f7ffba4e16eebf1885",
    test="d1edabdca016b9d80295855a3ce6d2816486d65c", 
    golden="d1edabdca016b9d80295855a3ce6d2816486d65c",
)
def gvisor_d1edabd(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="ea7faa50579d3d76c6cbb1f7ffba4e16eebf1885",
            test="d1edabdca016b9d80295855a3ce6d2816486d65c", 
            golden="d1edabdca016b9d80295855a3ce6d2816486d65c",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/netfilter.go", "pkg/sentry/socket/netfilter/netfilter.go", "pkg/sentry/socket/netfilter/targets.go", "pkg/tcpip/network/internal/ip/stats.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/conntrack.go", "pkg/tcpip/stack/hook_string.go", "pkg/tcpip/stack/iptables.go", "pkg/tcpip/stack/iptables_targets.go", "pkg/tcpip/stack/packet_buffer.go", "pkg/tcpip/tcpip.go", "test/iptables/iptables_test.go", "test/iptables/iptables_util.go", "test/iptables/nat.go"], 
        )
    ])

@problem(
    id="gvisor-56c69fb",
    description="""

Task: gvisor-56c69fb
Bug: Fix listen backlog handling to be in parity with Linux

Files to Modify:
  - pkg/sentry/syscalls/linux/sys_socket.go\n  - pkg/sentry/syscalls/linux/vfs2/socket.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/dual_stack_test.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/tcp_sack_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/tcp_timestamp_test.go\n  - test/packetimpact/runner/defs.bzl\n  - test/packetimpact/tests/BUILD\n  - test/packetimpact/tests/tcp_listen_backlog_test.go\n  - test/packetimpact/tests/tcp_syncookie_test.go\n  - test/syscalls/linux/socket_inet_loopback.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="7a7fcf2dbaa7bdcdb9b523358de91c71d5cb05d8",
    test="56c69fb0e7f96e5bd5da9e0d29a78e05dd3e2bba", 
    golden="56c69fb0e7f96e5bd5da9e0d29a78e05dd3e2bba",
)
def gvisor_56c69fb(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="7a7fcf2dbaa7bdcdb9b523358de91c71d5cb05d8",
            test="56c69fb0e7f96e5bd5da9e0d29a78e05dd3e2bba", 
            golden="56c69fb0e7f96e5bd5da9e0d29a78e05dd3e2bba",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/syscalls/linux/sys_socket.go", "pkg/sentry/syscalls/linux/vfs2/socket.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/dual_stack_test.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/tcp_sack_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/tcp_timestamp_test.go", "test/packetimpact/runner/defs.bzl", "test/packetimpact/tests/BUILD", "test/packetimpact/tests/tcp_listen_backlog_test.go", "test/packetimpact/tests/tcp_syncookie_test.go", "test/syscalls/linux/socket_inet_loopback.cc"], 
        )
    ])

@problem(
    id="gvisor-e7ca2a5",
    description="""

Task: gvisor-e7ca2a5
Bug: Add POLLRDNORM/POLLWRNORM support.

Files to Modify:
  - pkg/sentry/fs/host/socket.go\n  - pkg/sentry/fs/host/wait_test.go\n  - pkg/sentry/fs/inotify.go\n  - pkg/sentry/fs/timerfd/timerfd.go\n  - pkg/sentry/fs/tty/line_discipline.go\n  - pkg/sentry/fs/tty/queue.go\n  - pkg/sentry/fsimpl/devpts/line_discipline.go\n  - pkg/sentry/fsimpl/devpts/queue.go\n  - pkg/sentry/fsimpl/eventfd/eventfd.go\n  - pkg/sentry/fsimpl/eventfd/eventfd_test.go\n  - pkg/sentry/fsimpl/fuse/connection.go\n  - pkg/sentry/fsimpl/fuse/dev.go\n  - pkg/sentry/fsimpl/fuse/dev_test.go\n  - pkg/sentry/fsimpl/fuse/fusefs.go\n  - pkg/sentry/fsimpl/host/socket.go\n  - pkg/sentry/fsimpl/signalfd/signalfd.go\n  - pkg/sentry/fsimpl/timerfd/timerfd.go\n  - pkg/sentry/kernel/epoll/epoll.go\n  - pkg/sentry/kernel/epoll/epoll_state.go\n  - pkg/sentry/kernel/epoll/epoll_test.go\n  - pkg/sentry/kernel/eventfd/eventfd.go\n  - pkg/sentry/kernel/eventfd/eventfd_test.go\n  - pkg/sentry/kernel/fasync/fasync.go\n  - pkg/sentry/kernel/pipe/pipe.go\n  - pkg/sentry/kernel/pipe/pipe_test.go\n  - pkg/sentry/kernel/pipe/pipe_util.go\n  - pkg/sentry/kernel/pipe/vfs.go\n  - pkg/sentry/kernel/signalfd/signalfd.go\n  - pkg/sentry/socket/hostinet/socket.go\n  - pkg/sentry/socket/netlink/socket.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/unix/transport/connectioned.go\n  - pkg/sentry/socket/unix/transport/connectionless.go\n  - pkg/sentry/socket/unix/transport/queue.go\n  - pkg/sentry/socket/unix/transport/unix.go\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/socket/unix/unix_vfs2.go\n  - pkg/sentry/syscalls/epoll.go\n  - pkg/sentry/syscalls/linux/sys_read.go\n  - pkg/sentry/syscalls/linux/vfs2/epoll.go\n  - pkg/sentry/syscalls/linux/vfs2/read_write.go\n  - pkg/sentry/vfs/epoll.go\n  - pkg/sentry/vfs/file_description_impl_util.go\n  - pkg/sentry/vfs/inotify.go\n  - pkg/tcpip/adapters/gonet/gonet.go\n  - pkg/tcpip/adapters/gonet/gonet_test.go\n  - pkg/tcpip/link/tun/device.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/sample/tun_tcp_connect/main.go\n  - pkg/tcpip/sample/tun_tcp_echo/main.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/transport_demuxer_test.go\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/tests/integration/loopback_test.go\n  - pkg/tcpip/tests/integration/multicast_broadcast_test.go\n  - pkg/tcpip/tests/integration/route_test.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/dual_stack_test.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/tcp_timestamp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - pkg/waiter/waiter.go\n  - test/syscalls/linux/poll.cc\n  - test/syscalls/linux/tcp_socket.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="72ff6a1cac6ab35132b4f79b1149590e103e5291",
    test="e7ca2a51a89a8ff2c9f5adfdfa5b51be1b3faeb3", 
    golden="e7ca2a51a89a8ff2c9f5adfdfa5b51be1b3faeb3",
)
def gvisor_e7ca2a5(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="72ff6a1cac6ab35132b4f79b1149590e103e5291",
            test="e7ca2a51a89a8ff2c9f5adfdfa5b51be1b3faeb3", 
            golden="e7ca2a51a89a8ff2c9f5adfdfa5b51be1b3faeb3",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fs/host/socket.go", "pkg/sentry/fs/host/wait_test.go", "pkg/sentry/fs/inotify.go", "pkg/sentry/fs/timerfd/timerfd.go", "pkg/sentry/fs/tty/line_discipline.go", "pkg/sentry/fs/tty/queue.go", "pkg/sentry/fsimpl/devpts/line_discipline.go", "pkg/sentry/fsimpl/devpts/queue.go", "pkg/sentry/fsimpl/eventfd/eventfd.go", "pkg/sentry/fsimpl/eventfd/eventfd_test.go", "pkg/sentry/fsimpl/fuse/connection.go", "pkg/sentry/fsimpl/fuse/dev.go", "pkg/sentry/fsimpl/fuse/dev_test.go", "pkg/sentry/fsimpl/fuse/fusefs.go", "pkg/sentry/fsimpl/host/socket.go", "pkg/sentry/fsimpl/signalfd/signalfd.go", "pkg/sentry/fsimpl/timerfd/timerfd.go", "pkg/sentry/kernel/epoll/epoll.go", "pkg/sentry/kernel/epoll/epoll_state.go", "pkg/sentry/kernel/epoll/epoll_test.go", "pkg/sentry/kernel/eventfd/eventfd.go", "pkg/sentry/kernel/eventfd/eventfd_test.go", "pkg/sentry/kernel/fasync/fasync.go", "pkg/sentry/kernel/pipe/pipe.go", "pkg/sentry/kernel/pipe/pipe_test.go", "pkg/sentry/kernel/pipe/pipe_util.go", "pkg/sentry/kernel/pipe/vfs.go", "pkg/sentry/kernel/signalfd/signalfd.go", "pkg/sentry/socket/hostinet/socket.go", "pkg/sentry/socket/netlink/socket.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/unix/transport/connectioned.go", "pkg/sentry/socket/unix/transport/connectionless.go", "pkg/sentry/socket/unix/transport/queue.go", "pkg/sentry/socket/unix/transport/unix.go", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/socket/unix/unix_vfs2.go", "pkg/sentry/syscalls/epoll.go", "pkg/sentry/syscalls/linux/sys_read.go", "pkg/sentry/syscalls/linux/vfs2/epoll.go", "pkg/sentry/syscalls/linux/vfs2/read_write.go", "pkg/sentry/vfs/epoll.go", "pkg/sentry/vfs/file_description_impl_util.go", "pkg/sentry/vfs/inotify.go", "pkg/tcpip/adapters/gonet/gonet.go", "pkg/tcpip/adapters/gonet/gonet_test.go", "pkg/tcpip/link/tun/device.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/sample/tun_tcp_connect/main.go", "pkg/tcpip/sample/tun_tcp_echo/main.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/transport_demuxer_test.go", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/tests/integration/loopback_test.go", "pkg/tcpip/tests/integration/multicast_broadcast_test.go", "pkg/tcpip/tests/integration/route_test.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/dual_stack_test.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/tcp_timestamp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/udp_test.go", "pkg/waiter/waiter.go", "test/syscalls/linux/poll.cc", "test/syscalls/linux/tcp_socket.cc"], 
        )
    ])

@problem(
    id="gvisor-ec0aa65",
    description="""

Task: gvisor-ec0aa65
Bug: Unexpose immutable fields in stack.Route

Files to Modify:
  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tests/integration/iptables_test.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/icmp/endpoint_state.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/udp/endpoint.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="8ee4a3f6d0e75e51e088a431376d2976b0dac866",
    test="ec0aa657edfd98a1e8dfbbf017ee6cf8c7f1a40e", 
    golden="ec0aa657edfd98a1e8dfbbf017ee6cf8c7f1a40e",
)
def gvisor_ec0aa65(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="8ee4a3f6d0e75e51e088a431376d2976b0dac866",
            test="ec0aa657edfd98a1e8dfbbf017ee6cf8c7f1a40e", 
            golden="ec0aa657edfd98a1e8dfbbf017ee6cf8c7f1a40e",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tests/integration/iptables_test.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/icmp/endpoint_state.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/udp/endpoint.go"], 
        )
    ])

@problem(
    id="gvisor-39251f3",
    description="""

Task: gvisor-39251f3
Bug: Support performing DAD for any address

Files to Modify:
  - pkg/tcpip/network/arp/BUILD\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/internal/ip/BUILD\n  - pkg/tcpip/network/internal/ip/duplicate_address_detection.go\n  - pkg/tcpip/network/internal/ip/duplicate_address_detection_test.go\n  - pkg/tcpip/network/ipv6/BUILD\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/mld_test.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="cfa4633c3d206aa2f9abdaac60d053162244ee6d",
    test="39251f31cb92d6c2b053416d04e195e290b106f2", 
    golden="39251f31cb92d6c2b053416d04e195e290b106f2",
)
def gvisor_39251f3(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="cfa4633c3d206aa2f9abdaac60d053162244ee6d",
            test="39251f31cb92d6c2b053416d04e195e290b106f2", 
            golden="39251f31cb92d6c2b053416d04e195e290b106f2",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/arp/BUILD", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/internal/ip/BUILD", "pkg/tcpip/network/internal/ip/duplicate_address_detection.go", "pkg/tcpip/network/internal/ip/duplicate_address_detection_test.go", "pkg/tcpip/network/ipv6/BUILD", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/mld_test.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go"], 
        )
    ])

@problem(
    id="gvisor-3853a94",
    description="""

Task: gvisor-3853a94
Bug: Remove linkAddrCache

Files to Modify:
  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/linkaddrcache.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/neighbor_cache.go\n  - pkg/tcpip/stack/neighbor_cache_test.go\n  - pkg/tcpip/stack/neighbor_entry_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nud_test.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="554c405e87285622e2d4019baf2c6a19b47f6007",
    test="3853a94f10b736e0c7b65766683ebe90b400d15b", 
    golden="3853a94f10b736e0c7b65766683ebe90b400d15b",
)
def gvisor_3853a94(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="554c405e87285622e2d4019baf2c6a19b47f6007",
            test="3853a94f10b736e0c7b65766683ebe90b400d15b", 
            golden="3853a94f10b736e0c7b65766683ebe90b400d15b",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/linkaddrcache.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/neighbor_cache.go", "pkg/tcpip/stack/neighbor_cache_test.go", "pkg/tcpip/stack/neighbor_entry_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nud_test.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go"], 
        )
    ])

@problem(
    id="gvisor-4ee8cf8",
    description="""

Task: gvisor-4ee8cf8
Bug: Use different neighbor tables per network endpoint

Files to Modify:
  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/linkaddrcache.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/neighbor_cache.go\n  - pkg/tcpip/stack/neighbor_cache_test.go\n  - pkg/tcpip/stack/neighbor_entry.go\n  - pkg/tcpip/stack/neighbor_entry_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nud_test.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="daeb06d2cbf5509bd53dc67138504e51d0fcfae8",
    test="4ee8cf8734d24c7ba78700c21dff561207d4ed1a", 
    golden="4ee8cf8734d24c7ba78700c21dff561207d4ed1a",
)
def gvisor_4ee8cf8(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="daeb06d2cbf5509bd53dc67138504e51d0fcfae8",
            test="4ee8cf8734d24c7ba78700c21dff561207d4ed1a", 
            golden="4ee8cf8734d24c7ba78700c21dff561207d4ed1a",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/linkaddrcache.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/neighbor_cache.go", "pkg/tcpip/stack/neighbor_cache_test.go", "pkg/tcpip/stack/neighbor_entry.go", "pkg/tcpip/stack/neighbor_entry_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nud_test.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go"], 
        )
    ])

@problem(
    id="gvisor-2d90bc5",
    description="""

Task: gvisor-2d90bc5
Bug: Implement LinkAddressResolver on NetworkEndpoints

Files to Modify:
  - pkg/tcpip/network/arp/BUILD\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/arp/stats_test.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/linkaddrcache.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/neighbor_cache_test.go\n  - pkg/tcpip/stack/neighbor_entry.go\n  - pkg/tcpip/stack/neighbor_entry_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/nud_test.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="825c185dc56251bd330124ef773c6653e3887579",
    test="2d90bc54809766927e6028fac5b9f67cd2a13c3e", 
    golden="2d90bc54809766927e6028fac5b9f67cd2a13c3e",
)
def gvisor_2d90bc5(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="825c185dc56251bd330124ef773c6653e3887579",
            test="2d90bc54809766927e6028fac5b9f67cd2a13c3e", 
            golden="2d90bc54809766927e6028fac5b9f67cd2a13c3e",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/arp/BUILD", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/arp/stats_test.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/linkaddrcache.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/neighbor_cache_test.go", "pkg/tcpip/stack/neighbor_entry.go", "pkg/tcpip/stack/neighbor_entry_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/nud_test.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go"], 
        )
    ])

@problem(
    id="gvisor-f52f010",
    description="""

Task: gvisor-f52f010
Bug: Implement F_GETLK fcntl.

Files to Modify:
  - pkg/abi/linux/fcntl.go\n  - pkg/sentry/fs/lock/BUILD\n  - pkg/sentry/fs/lock/lock.go\n  - pkg/sentry/fs/lock/lock_set_functions.go\n  - pkg/sentry/fs/lock/lock_test.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/tmpfs/regular_file_test.go\n  - pkg/sentry/fsimpl/verity/verity.go\n  - pkg/sentry/kernel/BUILD\n  - pkg/sentry/kernel/threads.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - pkg/sentry/syscalls/linux/vfs2/fd.go\n  - pkg/sentry/syscalls/linux/vfs2/lock.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/file_description_impl_util.go\n  - pkg/sentry/vfs/lock.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/fcntl.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="6c0e1d9cfe6adbfbb32e7020d6426608ac63ad37",
    test="f52f0101bb651924b404e7843b1e383b6845a107", 
    golden="f52f0101bb651924b404e7843b1e383b6845a107",
)
def gvisor_f52f010(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="6c0e1d9cfe6adbfbb32e7020d6426608ac63ad37",
            test="f52f0101bb651924b404e7843b1e383b6845a107", 
            golden="f52f0101bb651924b404e7843b1e383b6845a107",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/fcntl.go", "pkg/sentry/fs/lock/BUILD", "pkg/sentry/fs/lock/lock.go", "pkg/sentry/fs/lock/lock_set_functions.go", "pkg/sentry/fs/lock/lock_test.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/tmpfs/regular_file_test.go", "pkg/sentry/fsimpl/verity/verity.go", "pkg/sentry/kernel/BUILD", "pkg/sentry/kernel/threads.go", "pkg/sentry/syscalls/linux/sys_file.go", "pkg/sentry/syscalls/linux/vfs2/fd.go", "pkg/sentry/syscalls/linux/vfs2/lock.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/file_description_impl_util.go", "pkg/sentry/vfs/lock.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/fcntl.cc"], 
        )
    ])

@problem(
    id="gvisor-6c0e1d9",
    description="""

Task: gvisor-6c0e1d9
Bug: Define tcpip.Payloader in terms of io.Reader

Files to Modify:
  - pkg/sentry/kernel/task_block.go\n  - pkg/sentry/socket/netstack/BUILD\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/tcpip/adapters/gonet/gonet.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/sample/tun_tcp_connect/BUILD\n  - pkg/tcpip/sample/tun_tcp_connect/main.go\n  - pkg/tcpip/sample/tun_tcp_echo/main.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/tests/integration/loopback_test.go\n  - pkg/tcpip/tests/integration/multicast_broadcast_test.go\n  - pkg/tcpip/tests/integration/route_test.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/BUILD\n  - pkg/tcpip/transport/tcp/dual_stack_test.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/tcp_noracedetector_test.go\n  - pkg/tcpip/transport/tcp/tcp_rack_test.go\n  - pkg/tcpip/transport/tcp/tcp_sack_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/tcp_timestamp_test.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - pkg/usermem/usermem.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="527ef5fc0307102fa7cc0b32bcc2eb8cca3e21a8",
    test="6c0e1d9cfe6adbfbb32e7020d6426608ac63ad37", 
    golden="6c0e1d9cfe6adbfbb32e7020d6426608ac63ad37",
)
def gvisor_6c0e1d9(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="527ef5fc0307102fa7cc0b32bcc2eb8cca3e21a8",
            test="6c0e1d9cfe6adbfbb32e7020d6426608ac63ad37", 
            golden="6c0e1d9cfe6adbfbb32e7020d6426608ac63ad37",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/kernel/task_block.go", "pkg/sentry/socket/netstack/BUILD", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/tcpip/adapters/gonet/gonet.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/sample/tun_tcp_connect/BUILD", "pkg/tcpip/sample/tun_tcp_connect/main.go", "pkg/tcpip/sample/tun_tcp_echo/main.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/tests/integration/loopback_test.go", "pkg/tcpip/tests/integration/multicast_broadcast_test.go", "pkg/tcpip/tests/integration/route_test.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/BUILD", "pkg/tcpip/transport/tcp/dual_stack_test.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/tcp_noracedetector_test.go", "pkg/tcpip/transport/tcp/tcp_rack_test.go", "pkg/tcpip/transport/tcp/tcp_sack_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/tcp_timestamp_test.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/udp_test.go", "pkg/usermem/usermem.go"], 
        )
    ])

@problem(
    id="gvisor-cfbf209",
    description="""

Task: gvisor-cfbf209
Bug: iptables: support matching the input interface name

Files to Modify:
  - pkg/sentry/socket/netfilter/ipv4.go\n  - pkg/sentry/socket/netfilter/ipv6.go\n  - pkg/sentry/socket/netfilter/netfilter.go\n  - pkg/sentry/socket/netfilter/owner_matcher.go\n  - pkg/sentry/socket/netfilter/tcp_matcher.go\n  - pkg/sentry/socket/netfilter/udp_matcher.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/stack/iptables.go\n  - pkg/tcpip/stack/iptables_types.go\n  - pkg/tcpip/tests/integration/BUILD\n  - pkg/tcpip/tests/integration/iptables_test.go\n  - test/iptables/filter_input.go\n  - test/iptables/iptables_test.go\n  - test/iptables/iptables_util.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="d02c03a268f98b471bcaf3afd99e61ddb161bfb4",
    test="cfbf209173e34561c5d80072997159486966edc1", 
    golden="cfbf209173e34561c5d80072997159486966edc1",
)
def gvisor_cfbf209(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d02c03a268f98b471bcaf3afd99e61ddb161bfb4",
            test="cfbf209173e34561c5d80072997159486966edc1", 
            golden="cfbf209173e34561c5d80072997159486966edc1",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/socket/netfilter/ipv4.go", "pkg/sentry/socket/netfilter/ipv6.go", "pkg/sentry/socket/netfilter/netfilter.go", "pkg/sentry/socket/netfilter/owner_matcher.go", "pkg/sentry/socket/netfilter/tcp_matcher.go", "pkg/sentry/socket/netfilter/udp_matcher.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/stack/iptables.go", "pkg/tcpip/stack/iptables_types.go", "pkg/tcpip/tests/integration/BUILD", "pkg/tcpip/tests/integration/iptables_test.go", "test/iptables/filter_input.go", "test/iptables/iptables_test.go", "test/iptables/iptables_util.go"], 
        )
    ])

@problem(
    id="gvisor-be17b94",
    description="""

Task: gvisor-be17b94
Bug: Per NIC NetworkEndpoint statistics

Files to Modify:
  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/ip/BUILD\n  - pkg/tcpip/network/ip/stats.go\n  - pkg/tcpip/network/ipv4/BUILD\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/igmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv4/stats.go\n  - pkg/tcpip/network/ipv4/stats_test.go\n  - pkg/tcpip/network/ipv6/BUILD\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/network/ipv6/mld.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/network/ipv6/stats.go\n  - pkg/tcpip/network/testutil/BUILD\n  - pkg/tcpip/network/testutil/testutil.go\n  - pkg/tcpip/network/testutil/testutil_unsafe.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/pending_packets.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tcpip.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="833ba3590b422d453012e5b2ec2e780211d9caf9",
    test="be17b94446b2f96c2a3d531fe20271537c77c8aa", 
    golden="be17b94446b2f96c2a3d531fe20271537c77c8aa",
)
def gvisor_be17b94(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="833ba3590b422d453012e5b2ec2e780211d9caf9",
            test="be17b94446b2f96c2a3d531fe20271537c77c8aa", 
            golden="be17b94446b2f96c2a3d531fe20271537c77c8aa",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/ip/BUILD", "pkg/tcpip/network/ip/stats.go", "pkg/tcpip/network/ipv4/BUILD", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/igmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv4/stats.go", "pkg/tcpip/network/ipv4/stats_test.go", "pkg/tcpip/network/ipv6/BUILD", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/network/ipv6/mld.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/network/ipv6/stats.go", "pkg/tcpip/network/testutil/BUILD", "pkg/tcpip/network/testutil/testutil.go", "pkg/tcpip/network/testutil/testutil_unsafe.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/pending_packets.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tcpip.go"], 
        )
    ])

@problem(
    id="gvisor-fd5b52c",
    description="""

Task: gvisor-fd5b52c
Bug: Only pass stack.Route's fields to LinkEndpoints

Files to Modify:
  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/ethernet/ethernet.go\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/link/loopback/loopback.go\n  - pkg/tcpip/link/muxed/injectable.go\n  - pkg/tcpip/link/muxed/injectable_test.go\n  - pkg/tcpip/link/nested/nested.go\n  - pkg/tcpip/link/packetsocket/endpoint.go\n  - pkg/tcpip/link/pipe/pipe.go\n  - pkg/tcpip/link/qdisc/fifo/endpoint.go\n  - pkg/tcpip/link/qdisc/fifo/packet_buffer_queue.go\n  - pkg/tcpip/link/sharedmem/sharedmem.go\n  - pkg/tcpip/link/sharedmem/sharedmem_test.go\n  - pkg/tcpip/link/sniffer/sniffer.go\n  - pkg/tcpip/link/waitable/waitable.go\n  - pkg/tcpip/link/waitable/waitable_test.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/testutil/testutil.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/packet_buffer.go\n  - pkg/tcpip/stack/pending_packets.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="12d9790833cc2f6a9b197066a5ecbeb434f74164",
    test="fd5b52c87ff8fbabf2b293fc95ec9f9f04e5621c", 
    golden="fd5b52c87ff8fbabf2b293fc95ec9f9f04e5621c",
)
def gvisor_fd5b52c(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="12d9790833cc2f6a9b197066a5ecbeb434f74164",
            test="fd5b52c87ff8fbabf2b293fc95ec9f9f04e5621c", 
            golden="fd5b52c87ff8fbabf2b293fc95ec9f9f04e5621c",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/ethernet/ethernet.go", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/link/loopback/loopback.go", "pkg/tcpip/link/muxed/injectable.go", "pkg/tcpip/link/muxed/injectable_test.go", "pkg/tcpip/link/nested/nested.go", "pkg/tcpip/link/packetsocket/endpoint.go", "pkg/tcpip/link/pipe/pipe.go", "pkg/tcpip/link/qdisc/fifo/endpoint.go", "pkg/tcpip/link/qdisc/fifo/packet_buffer_queue.go", "pkg/tcpip/link/sharedmem/sharedmem.go", "pkg/tcpip/link/sharedmem/sharedmem_test.go", "pkg/tcpip/link/sniffer/sniffer.go", "pkg/tcpip/link/waitable/waitable.go", "pkg/tcpip/link/waitable/waitable_test.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/testutil/testutil.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/packet_buffer.go", "pkg/tcpip/stack/pending_packets.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go"], 
        )
    ])

@problem(
    id="gvisor-25b5ec7",
    description="""

Task: gvisor-25b5ec7
Bug: Do not resolve remote link address at transport layer

Files to Modify:
  - pkg/sentry/socket/netstack/BUILD\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/syserr/netstack.go\n  - pkg/tcpip/adapters/gonet/gonet.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/sample/tun_tcp_connect/main.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/packet_buffer.go\n  - pkg/tcpip/stack/pending_packets.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/tests/integration/BUILD\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/tests/integration/loopback_test.go\n  - pkg/tcpip/tests/integration/multicast_broadcast_test.go\n  - pkg/tcpip/tests/integration/route_test.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/segment.go\n  - pkg/tcpip/transport/tcp/tcp_noracedetector_test.go\n  - pkg/tcpip/transport/tcp/tcp_rack_test.go\n  - pkg/tcpip/transport/tcp/tcp_sack_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/tcp_timestamp_test.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/forwarder.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="1efe0ebc5973ec8a06b881c087dae2183898504b",
    test="25b5ec7135a6de80674ac1ad4d2289c29e156f42", 
    golden="25b5ec7135a6de80674ac1ad4d2289c29e156f42",
)
def gvisor_25b5ec7(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="1efe0ebc5973ec8a06b881c087dae2183898504b",
            test="25b5ec7135a6de80674ac1ad4d2289c29e156f42", 
            golden="25b5ec7135a6de80674ac1ad4d2289c29e156f42",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/socket/netstack/BUILD", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/syserr/netstack.go", "pkg/tcpip/adapters/gonet/gonet.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/sample/tun_tcp_connect/main.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/packet_buffer.go", "pkg/tcpip/stack/pending_packets.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/tests/integration/BUILD", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/tests/integration/loopback_test.go", "pkg/tcpip/tests/integration/multicast_broadcast_test.go", "pkg/tcpip/tests/integration/route_test.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/segment.go", "pkg/tcpip/transport/tcp/tcp_noracedetector_test.go", "pkg/tcpip/transport/tcp/tcp_rack_test.go", "pkg/tcpip/transport/tcp/tcp_sack_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/tcp_timestamp_test.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/forwarder.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-4e03e87",
    description="""

Task: gvisor-4e03e87
Bug: Fix simple mistakes identified by goreportcard.

Files to Modify:
  - pkg/abi/linux/fadvise.go\n  - pkg/abi/linux/ipc.go\n  - pkg/abi/linux/netfilter_ipv6.go\n  - pkg/abi/linux/sched.go\n  - pkg/abi/linux/seccomp.go\n  - pkg/abi/linux/sem.go\n  - pkg/cpuid/cpuid_arm64.go\n  - pkg/p9/client.go\n  - pkg/seccomp/seccomp.go\n  - pkg/seccomp/seccomp_test.go\n  - pkg/segment/set.go\n  - pkg/sentry/fs/fsutil/inode.go\n  - pkg/sentry/fs/inode.go\n  - pkg/sentry/fsimpl/testutil/kernel.go\n  - pkg/sentry/kernel/auth/id.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/platform/ring0/kernel_amd64.go\n  - pkg/sentry/socket/netfilter/netfilter.go\n  - pkg/sentry/socket/netfilter/owner_matcher.go\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/syscalls/linux/sys_sync.go\n  - pkg/sentry/vfs/inotify.go\n  - pkg/shim/v1/shim/api.go\n  - pkg/shim/v2/api.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/mld_test.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/network/multicast_group_test.go\n  - pkg/tcpip/stack/conntrack.go\n  - pkg/tcpip/stack/iptables.go\n  - pkg/tcpip/stack/iptables_types.go\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/tests/integration/loopback_test.go\n  - pkg/tcpip/tests/integration/multicast_broadcast_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - runsc/boot/loader.go\n  - runsc/cgroup/cgroup.go\n  - runsc/cmd/syscalls.go\n  - runsc/container/container.go\n  - runsc/flag/flag.go\n  - runsc/fsgofer/fsgofer.go\n  - runsc/sandbox/sandbox.go\n  - shim/v1/cli/cli.go\n  - test/benchmarks/base/sysbench_test.go\n  - test/benchmarks/fs/fio_test.go\n  - test/cmd/test_app/fds.go\n  - test/iptables/filter_input.go\n  - test/iptables/nat.go\n  - test/packetimpact/netdevs/netdevs_test.go\n  - test/packetimpact/tests/udp_icmp_error_propagation_test.go\n  - test/root/crictl_test.go\n  - test/runner/gtest/gtest.go\n  - test/syscalls/linux/inotify.cc\n  - tools/checkescape/checkescape.go\n  - tools/github/nogo/nogo.go\n  - tools/go_generics/tests/all_stmts/input.go\n  - tools/go_generics/tests/all_stmts/output.go\n  - tools/go_generics/tests/all_types/lib/lib.go\n  - tools/go_marshal/analysis/analysis_unsafe.go\n  - tools/go_marshal/gomarshal/generator.go\n  - tools/go_marshal/gomarshal/generator_interfaces_struct.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="a20da708291e2e5bdece5176dce61c1b4b10b7d9",
    test="4e03e87547853523d4ff941935a6ef1712518c61", 
    golden="4e03e87547853523d4ff941935a6ef1712518c61",
)
def gvisor_4e03e87(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="a20da708291e2e5bdece5176dce61c1b4b10b7d9",
            test="4e03e87547853523d4ff941935a6ef1712518c61", 
            golden="4e03e87547853523d4ff941935a6ef1712518c61",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/fadvise.go", "pkg/abi/linux/ipc.go", "pkg/abi/linux/netfilter_ipv6.go", "pkg/abi/linux/sched.go", "pkg/abi/linux/seccomp.go", "pkg/abi/linux/sem.go", "pkg/cpuid/cpuid_arm64.go", "pkg/p9/client.go", "pkg/seccomp/seccomp.go", "pkg/seccomp/seccomp_test.go", "pkg/segment/set.go", "pkg/sentry/fs/fsutil/inode.go", "pkg/sentry/fs/inode.go", "pkg/sentry/fsimpl/testutil/kernel.go", "pkg/sentry/kernel/auth/id.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/platform/ring0/kernel_amd64.go", "pkg/sentry/socket/netfilter/netfilter.go", "pkg/sentry/socket/netfilter/owner_matcher.go", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/syscalls/linux/sys_sync.go", "pkg/sentry/vfs/inotify.go", "pkg/shim/v1/shim/api.go", "pkg/shim/v2/api.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/mld_test.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/network/multicast_group_test.go", "pkg/tcpip/stack/conntrack.go", "pkg/tcpip/stack/iptables.go", "pkg/tcpip/stack/iptables_types.go", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/tests/integration/loopback_test.go", "pkg/tcpip/tests/integration/multicast_broadcast_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "runsc/boot/loader.go", "runsc/cgroup/cgroup.go", "runsc/cmd/syscalls.go", "runsc/container/container.go", "runsc/flag/flag.go", "runsc/fsgofer/fsgofer.go", "runsc/sandbox/sandbox.go", "shim/v1/cli/cli.go", "test/benchmarks/base/sysbench_test.go", "test/benchmarks/fs/fio_test.go", "test/cmd/test_app/fds.go", "test/iptables/filter_input.go", "test/iptables/nat.go", "test/packetimpact/netdevs/netdevs_test.go", "test/packetimpact/tests/udp_icmp_error_propagation_test.go", "test/root/crictl_test.go", "test/runner/gtest/gtest.go", "test/syscalls/linux/inotify.cc", "tools/checkescape/checkescape.go", "tools/github/nogo/nogo.go", "tools/go_generics/tests/all_stmts/input.go", "tools/go_generics/tests/all_stmts/output.go", "tools/go_generics/tests/all_types/lib/lib.go", "tools/go_marshal/analysis/analysis_unsafe.go", "tools/go_marshal/gomarshal/generator.go", "tools/go_marshal/gomarshal/generator_interfaces_struct.go"], 
        )
    ])

@problem(
    id="gvisor-b06e5bc",
    description="""

Task: gvisor-b06e5bc
Bug: Add benchmarks targets to BuildKite.

Files to Modify:
  - .buildkite/hooks/post-command\n  - .buildkite/hooks/pre-command\n  - .buildkite/pipeline.yaml\n  - .buildkite/summarize.sh\n  - Makefile\n  - pkg/control/server/server.go\n  - pkg/sentry/control/pprof.go\n  - pkg/test/dockerutil/container.go\n  - pkg/test/dockerutil/profile.go\n  - pkg/urpc/urpc.go\n  - runsc/boot/controller.go\n  - runsc/cmd/debug.go\n  - runsc/sandbox/sandbox.go\n  - test/benchmarks/fs/fio_test.go\n  - test/benchmarks/tools/sysbench.go\n  - test/packetimpact/runner/dut.go\n  - test/root/cgroup_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="93b38bddba90f54bfdc166322f6e83e5f012e4cb",
    test="b06e5bc5b0913d3740b435d8753a2569220e0a33", 
    golden="b06e5bc5b0913d3740b435d8753a2569220e0a33",
)
def gvisor_b06e5bc(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="93b38bddba90f54bfdc166322f6e83e5f012e4cb",
            test="b06e5bc5b0913d3740b435d8753a2569220e0a33", 
            golden="b06e5bc5b0913d3740b435d8753a2569220e0a33",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=[".buildkite/hooks/post-command", ".buildkite/hooks/pre-command", ".buildkite/pipeline.yaml", ".buildkite/summarize.sh", "Makefile", "pkg/control/server/server.go", "pkg/sentry/control/pprof.go", "pkg/test/dockerutil/container.go", "pkg/test/dockerutil/profile.go", "pkg/urpc/urpc.go", "runsc/boot/controller.go", "runsc/cmd/debug.go", "runsc/sandbox/sandbox.go", "test/benchmarks/fs/fio_test.go", "test/benchmarks/tools/sysbench.go", "test/packetimpact/runner/dut.go", "test/root/cgroup_test.go"], 
        )
    ])

@problem(
    id="gvisor-fee2cd6",
    description="""

Task: gvisor-fee2cd6
Bug: Invoke address resolution upon subsequent traffic to Failed neighbor

Files to Modify:
  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/link/muxed/injectable_test.go\n  - pkg/tcpip/link/qdisc/fifo/endpoint.go\n  - pkg/tcpip/link/qdisc/fifo/packet_buffer_queue.go\n  - pkg/tcpip/link/sharedmem/sharedmem_test.go\n  - pkg/tcpip/link/tun/device.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/linkaddrcache.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/neighbor_cache.go\n  - pkg/tcpip/stack/neighbor_cache_test.go\n  - pkg/tcpip/stack/neighbor_entry.go\n  - pkg/tcpip/stack/neighbor_entry_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nud.go\n  - pkg/tcpip/stack/nud_test.go\n  - pkg/tcpip/stack/pending_packets.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/udp/endpoint.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="620de250a48ac6a0f1c46b6ea22eb94e4c907a8e",
    test="fee2cd640fc3929586bbf44d5e5e597dd389bcf6", 
    golden="fee2cd640fc3929586bbf44d5e5e597dd389bcf6",
)
def gvisor_fee2cd6(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="620de250a48ac6a0f1c46b6ea22eb94e4c907a8e",
            test="fee2cd640fc3929586bbf44d5e5e597dd389bcf6", 
            golden="fee2cd640fc3929586bbf44d5e5e597dd389bcf6",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/link/muxed/injectable_test.go", "pkg/tcpip/link/qdisc/fifo/endpoint.go", "pkg/tcpip/link/qdisc/fifo/packet_buffer_queue.go", "pkg/tcpip/link/sharedmem/sharedmem_test.go", "pkg/tcpip/link/tun/device.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/linkaddrcache.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/neighbor_cache.go", "pkg/tcpip/stack/neighbor_cache_test.go", "pkg/tcpip/stack/neighbor_entry.go", "pkg/tcpip/stack/neighbor_entry_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nud.go", "pkg/tcpip/stack/nud_test.go", "pkg/tcpip/stack/pending_packets.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/udp/endpoint.go"], 
        )
    ])

@problem(
    id="gvisor-8ea19b5",
    description="""

Task: gvisor-8ea19b5
Bug: Add sandbox ID to state file name

Files to Modify:
  - runsc/cmd/checkpoint.go\n  - runsc/cmd/debug.go\n  - runsc/cmd/delete.go\n  - runsc/cmd/events.go\n  - runsc/cmd/exec.go\n  - runsc/cmd/kill.go\n  - runsc/cmd/list.go\n  - runsc/cmd/pause.go\n  - runsc/cmd/ps.go\n  - runsc/cmd/resume.go\n  - runsc/cmd/start.go\n  - runsc/cmd/state.go\n  - runsc/cmd/wait.go\n  - runsc/container/container.go\n  - runsc/container/container_test.go\n  - runsc/container/multi_container_test.go\n  - runsc/container/state_file.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="e7493a9e23325c00ad9a0db341d5887afe3ae5eb",
    test="8ea19b5818d0c1e9b798bd0bd288c7f51a46261d", 
    golden="8ea19b5818d0c1e9b798bd0bd288c7f51a46261d",
)
def gvisor_8ea19b5(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="e7493a9e23325c00ad9a0db341d5887afe3ae5eb",
            test="8ea19b5818d0c1e9b798bd0bd288c7f51a46261d", 
            golden="8ea19b5818d0c1e9b798bd0bd288c7f51a46261d",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["runsc/cmd/checkpoint.go", "runsc/cmd/debug.go", "runsc/cmd/delete.go", "runsc/cmd/events.go", "runsc/cmd/exec.go", "runsc/cmd/kill.go", "runsc/cmd/list.go", "runsc/cmd/pause.go", "runsc/cmd/ps.go", "runsc/cmd/resume.go", "runsc/cmd/start.go", "runsc/cmd/state.go", "runsc/cmd/wait.go", "runsc/container/container.go", "runsc/container/container_test.go", "runsc/container/multi_container_test.go", "runsc/container/state_file.go"], 
        )
    ])

@problem(
    id="gvisor-4aef908",
    description="""

Task: gvisor-4aef908
Bug: Introduce IPv6 extension header serialization facilities

Files to Modify:
  - pkg/tcpip/checker/checker.go\n  - pkg/tcpip/header/ipv6.go\n  - pkg/tcpip/header/ipv6_extension_headers.go\n  - pkg/tcpip/header/ipv6_extension_headers_test.go\n  - pkg/tcpip/header/ipv6_fragment.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/network/ipv6/mld.go\n  - pkg/tcpip/network/ipv6/mld_test.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/network/multicast_group_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/transport_demuxer_test.go\n  - pkg/tcpip/tests/integration/multicast_broadcast_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - test/packetimpact/testbench/layers.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="4b697aae55eacac75f5e9c76aacd40981720c3fd",
    test="4aef908c92c8530222fe547c154e2ee45a130b1b", 
    golden="4aef908c92c8530222fe547c154e2ee45a130b1b",
)
def gvisor_4aef908(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="4b697aae55eacac75f5e9c76aacd40981720c3fd",
            test="4aef908c92c8530222fe547c154e2ee45a130b1b", 
            golden="4aef908c92c8530222fe547c154e2ee45a130b1b",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/checker/checker.go", "pkg/tcpip/header/ipv6.go", "pkg/tcpip/header/ipv6_extension_headers.go", "pkg/tcpip/header/ipv6_extension_headers_test.go", "pkg/tcpip/header/ipv6_fragment.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/network/ipv6/mld.go", "pkg/tcpip/network/ipv6/mld_test.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/network/multicast_group_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/transport_demuxer_test.go", "pkg/tcpip/tests/integration/multicast_broadcast_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/udp_test.go", "test/packetimpact/testbench/layers.go"], 
        )
    ])

@problem(
    id="gvisor-92ca72e",
    description="""

Task: gvisor-92ca72e
Bug: Add support for IP_RECVORIGDSTADDR IP option.

Files to Modify:
  - pkg/sentry/socket/control/control.go\n  - pkg/sentry/socket/hostinet/socket.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/syscalls/linux/sys_socket.go\n  - pkg/sentry/syscalls/linux/vfs2/socket.go\n  - pkg/tcpip/checker/checker.go\n  - pkg/tcpip/socketops.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/socket_ip_udp_generic.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound.cc\n  - test/syscalls/linux/socket_ipv6_udp_unbound.cc\n  - test/syscalls/linux/socket_ipv6_udp_unbound.h\n  - test/syscalls/linux/socket_ipv6_udp_unbound_loopback.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="b4af9d4572707718514e66b7e537bc51216b60f6",
    test="92ca72ecb73d91e9def31e7f9835adf7a50b3d65", 
    golden="92ca72ecb73d91e9def31e7f9835adf7a50b3d65",
)
def gvisor_92ca72e(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="b4af9d4572707718514e66b7e537bc51216b60f6",
            test="92ca72ecb73d91e9def31e7f9835adf7a50b3d65", 
            golden="92ca72ecb73d91e9def31e7f9835adf7a50b3d65",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/socket/control/control.go", "pkg/sentry/socket/hostinet/socket.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/syscalls/linux/sys_socket.go", "pkg/sentry/syscalls/linux/vfs2/socket.go", "pkg/tcpip/checker/checker.go", "pkg/tcpip/socketops.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/udp_test.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/socket_ip_udp_generic.cc", "test/syscalls/linux/socket_ipv4_udp_unbound.cc", "test/syscalls/linux/socket_ipv6_udp_unbound.cc", "test/syscalls/linux/socket_ipv6_udp_unbound.h", "test/syscalls/linux/socket_ipv6_udp_unbound_loopback.cc"], 
        )
    ])

@problem(
    id="gvisor-bc81fcc",
    description="""

Task: gvisor-bc81fcc
Bug: Support listener-side MLDv1

Files to Modify:
  - pkg/tcpip/checker/checker.go\n  - pkg/tcpip/header/icmpv6.go\n  - pkg/tcpip/header/mld.go\n  - pkg/tcpip/network/BUILD\n  - pkg/tcpip/network/ipv4/igmp.go\n  - pkg/tcpip/network/ipv4/igmp_test.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/BUILD\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/mld.go\n  - pkg/tcpip/network/ipv6/mld_test.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/network/multicast_group_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/tcpip.go\n  - test/packetimpact/testbench/layers.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="2485a4e2cb4aaee8f1a5e760541fb02e9090de44",
    test="bc81fccedae4c66e61a6b62eac44dd11fae413ac", 
    golden="bc81fccedae4c66e61a6b62eac44dd11fae413ac",
)
def gvisor_bc81fcc(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="2485a4e2cb4aaee8f1a5e760541fb02e9090de44",
            test="bc81fccedae4c66e61a6b62eac44dd11fae413ac", 
            golden="bc81fccedae4c66e61a6b62eac44dd11fae413ac",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/checker/checker.go", "pkg/tcpip/header/icmpv6.go", "pkg/tcpip/header/mld.go", "pkg/tcpip/network/BUILD", "pkg/tcpip/network/ipv4/igmp.go", "pkg/tcpip/network/ipv4/igmp_test.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/BUILD", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/mld.go", "pkg/tcpip/network/ipv6/mld_test.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/network/multicast_group_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/tcpip.go", "test/packetimpact/testbench/layers.go"], 
        )
    ])

@problem(
    id="gvisor-2485a4e",
    description="""

Task: gvisor-2485a4e
Bug: Make stack.Route safe to access concurrently

Files to Modify:
  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/qdisc/fifo/endpoint.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint_state.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/udp/endpoint.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="4d59a5a62223b56927b37a00cd5a6dea577fe4c6",
    test="2485a4e2cb4aaee8f1a5e760541fb02e9090de44", 
    golden="2485a4e2cb4aaee8f1a5e760541fb02e9090de44",
)
def gvisor_2485a4e(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="4d59a5a62223b56927b37a00cd5a6dea577fe4c6",
            test="2485a4e2cb4aaee8f1a5e760541fb02e9090de44", 
            golden="2485a4e2cb4aaee8f1a5e760541fb02e9090de44",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/qdisc/fifo/endpoint.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/raw/endpoint_state.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/udp/endpoint.go"], 
        )
    ])

@problem(
    id="gvisor-1a97241",
    description="""

Task: gvisor-1a97241
Bug: Move packet handling to NetworkEndpoint

Files to Modify:
  - pkg/tcpip/network/BUILD\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="ae7ab0a330aaa1676d1fe066e3f5ac5fe805ec1c",
    test="1a972411b36b8ad2543d3ea614c92e60ccbdffab", 
    golden="1a972411b36b8ad2543d3ea614c92e60ccbdffab",
)
def gvisor_1a97241(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="ae7ab0a330aaa1676d1fe066e3f5ac5fe805ec1c",
            test="1a972411b36b8ad2543d3ea614c92e60ccbdffab", 
            golden="1a972411b36b8ad2543d3ea614c92e60ccbdffab",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/BUILD", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-8c07014",
    description="""

Task: gvisor-8c07014
Bug: Use stack.Route exclusively for writing packets

Files to Modify:
  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/conntrack.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/iptables_targets.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/packet_buffer.go\n  - pkg/tcpip/stack/pending_packets.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_demuxer.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tests/integration/BUILD\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/tests/integration/loopback_test.go\n  - pkg/tcpip/tests/integration/multicast_broadcast_test.go\n  - pkg/tcpip/tests/integration/route_test.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/icmp/protocol.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/dispatcher.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/endpoint_state.go\n  - pkg/tcpip/transport/tcp/forwarder.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/segment.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/forwarder.go\n  - pkg/tcpip/transport/udp/protocol.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="7caefd68df06062d2c0a3547132f1d25af49af22",
    test="8c0701462a84ff77e602f1626aec49479c308127", 
    golden="8c0701462a84ff77e602f1626aec49479c308127",
)
def gvisor_8c07014(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="7caefd68df06062d2c0a3547132f1d25af49af22",
            test="8c0701462a84ff77e602f1626aec49479c308127", 
            golden="8c0701462a84ff77e602f1626aec49479c308127",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/conntrack.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/iptables_targets.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/packet_buffer.go", "pkg/tcpip/stack/pending_packets.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_demuxer.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tests/integration/BUILD", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/tests/integration/loopback_test.go", "pkg/tcpip/tests/integration/multicast_broadcast_test.go", "pkg/tcpip/tests/integration/route_test.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/icmp/protocol.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/dispatcher.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/endpoint_state.go", "pkg/tcpip/transport/tcp/forwarder.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/segment.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/forwarder.go", "pkg/tcpip/transport/udp/protocol.go"], 
        )
    ])

@problem(
    id="gvisor-c47f8af",
    description="""

Task: gvisor-c47f8af
Bug: Fix failure setting OOM score adjustment

Files to Modify:
  - runsc/boot/controller.go\n  - runsc/boot/loader.go\n  - runsc/cmd/checkpoint.go\n  - runsc/cmd/debug.go\n  - runsc/cmd/delete.go\n  - runsc/cmd/events.go\n  - runsc/cmd/exec.go\n  - runsc/cmd/kill.go\n  - runsc/cmd/list.go\n  - runsc/cmd/pause.go\n  - runsc/cmd/ps.go\n  - runsc/cmd/resume.go\n  - runsc/cmd/start.go\n  - runsc/cmd/state.go\n  - runsc/cmd/wait.go\n  - runsc/container/container.go\n  - runsc/container/container_test.go\n  - runsc/container/multi_container_test.go\n  - runsc/sandbox/sandbox.go\n  - runsc/specutils/specutils.go\n  - test/root/oom_score_adj_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="caf1e52e18222d9eace348fa53e6857c78e15479",
    test="c47f8afe2334c1395a2acd9ebf5191aa4554907c", 
    golden="c47f8afe2334c1395a2acd9ebf5191aa4554907c",
)
def gvisor_c47f8af(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="caf1e52e18222d9eace348fa53e6857c78e15479",
            test="c47f8afe2334c1395a2acd9ebf5191aa4554907c", 
            golden="c47f8afe2334c1395a2acd9ebf5191aa4554907c",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["runsc/boot/controller.go", "runsc/boot/loader.go", "runsc/cmd/checkpoint.go", "runsc/cmd/debug.go", "runsc/cmd/delete.go", "runsc/cmd/events.go", "runsc/cmd/exec.go", "runsc/cmd/kill.go", "runsc/cmd/list.go", "runsc/cmd/pause.go", "runsc/cmd/ps.go", "runsc/cmd/resume.go", "runsc/cmd/start.go", "runsc/cmd/state.go", "runsc/cmd/wait.go", "runsc/container/container.go", "runsc/container/container_test.go", "runsc/container/multi_container_test.go", "runsc/sandbox/sandbox.go", "runsc/specutils/specutils.go", "test/root/oom_score_adj_test.go"], 
        )
    ])

@problem(
    id="gvisor-1cfa8d5",
    description="""

Task: gvisor-1cfa8d5
Bug: Fix more nogo tests

Files to Modify:
  - nogo.yaml\n  - pkg/bpf/decoder.go\n  - pkg/sentry/fs/proc/sys_net.go\n  - pkg/sentry/fs/tmpfs/inode_file.go\n  - pkg/sentry/fsimpl/fuse/dev_test.go\n  - pkg/sentry/kernel/pipe/pipe_test.go\n  - pkg/sentry/kernel/sessions.go\n  - pkg/sentry/kernel/vdso.go\n  - pkg/sentry/vfs/mount_test.go\n  - pkg/unet/unet_test.go\n  - runsc/cmd/checkpoint.go\n  - runsc/config/flags.go\n  - runsc/specutils/specutils.go\n  - tools/go_generics/imports.go\n  - tools/go_marshal/test/escape/escape.go\n  - tools/go_marshal/test/test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="580bbb749747e8c8bbf4dfe60c15676c85065a6a",
    test="1cfa8d58f6ffd7202fe445c2986f0366022d46f9", 
    golden="1cfa8d58f6ffd7202fe445c2986f0366022d46f9",
)
def gvisor_1cfa8d5(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="580bbb749747e8c8bbf4dfe60c15676c85065a6a",
            test="1cfa8d58f6ffd7202fe445c2986f0366022d46f9", 
            golden="1cfa8d58f6ffd7202fe445c2986f0366022d46f9",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["nogo.yaml", "pkg/bpf/decoder.go", "pkg/sentry/fs/proc/sys_net.go", "pkg/sentry/fs/tmpfs/inode_file.go", "pkg/sentry/fsimpl/fuse/dev_test.go", "pkg/sentry/kernel/pipe/pipe_test.go", "pkg/sentry/kernel/sessions.go", "pkg/sentry/kernel/vdso.go", "pkg/sentry/vfs/mount_test.go", "pkg/unet/unet_test.go", "runsc/cmd/checkpoint.go", "runsc/config/flags.go", "runsc/specutils/specutils.go", "tools/go_generics/imports.go", "tools/go_marshal/test/escape/escape.go", "tools/go_marshal/test/test.go"], 
        )
    ])

@problem(
    id="gvisor-9f87400",
    description="""

Task: gvisor-9f87400
Bug: Support VFS2 save/restore.

Files to Modify:
  - pkg/context/context.go\n  - pkg/sentry/control/state.go\n  - pkg/sentry/devices/tundev/tundev.go\n  - pkg/sentry/fs/fsutil/host_file_mapper.go\n  - pkg/sentry/fsimpl/devpts/line_discipline.go\n  - pkg/sentry/fsimpl/devtmpfs/BUILD\n  - pkg/sentry/fsimpl/devtmpfs/save_restore.go\n  - pkg/sentry/fsimpl/eventfd/eventfd.go\n  - pkg/sentry/fsimpl/gofer/BUILD\n  - pkg/sentry/fsimpl/gofer/directory.go\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/gofer_test.go\n  - pkg/sentry/fsimpl/gofer/host_named_pipe.go\n  - pkg/sentry/fsimpl/gofer/regular_file.go\n  - pkg/sentry/fsimpl/gofer/save_restore.go\n  - pkg/sentry/fsimpl/gofer/socket.go\n  - pkg/sentry/fsimpl/gofer/special_file.go\n  - pkg/sentry/fsimpl/host/BUILD\n  - pkg/sentry/fsimpl/host/control.go\n  - pkg/sentry/fsimpl/host/host.go\n  - pkg/sentry/fsimpl/host/mmap.go\n  - pkg/sentry/fsimpl/host/save_restore.go\n  - pkg/sentry/fsimpl/host/util.go\n  - pkg/sentry/fsimpl/overlay/overlay.go\n  - pkg/sentry/fsimpl/tmpfs/BUILD\n  - pkg/sentry/fsimpl/tmpfs/regular_file.go\n  - pkg/sentry/fsimpl/tmpfs/save_restore.go\n  - pkg/sentry/fsimpl/tmpfs/tmpfs.go\n  - pkg/sentry/kernel/fd_table.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/pipe/vfs.go\n  - pkg/sentry/socket/control/control_vfs2.go\n  - pkg/sentry/socket/hostinet/socket_vfs2.go\n  - pkg/sentry/socket/netlink/socket_vfs2.go\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/sentry/state/BUILD\n  - pkg/sentry/state/state.go\n  - pkg/sentry/vfs/BUILD\n  - pkg/sentry/vfs/epoll.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/genericfstree/genericfstree.go\n  - pkg/sentry/vfs/lock.go\n  - pkg/sentry/vfs/mount_unsafe.go\n  - pkg/sentry/vfs/save_restore.go\n  - pkg/sentry/vfs/vfs.go\n  - pkg/waiter/waiter.go\n  - runsc/boot/controller.go\n  - runsc/boot/vfs.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/mknod.cc\n  - test/syscalls/linux/mount.cc\n  - test/syscalls/linux/proc_pid_smaps.cc\n  - test/syscalls/linux/stat.cc\n  - test/util/BUILD\n  - test/util/posix_error.cc\n  - test/util/posix_error.h\n  - test/util/save_util.cc\n  - test/util/save_util.h\n  - test/util/save_util_linux.cc\n  - test/util/save_util_other.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="634e14a09408e50ef70442c0114a8b1dd12c8d03",
    test="9f87400f087df0492cf181c97f431b6d5ce3a987", 
    golden="9f87400f087df0492cf181c97f431b6d5ce3a987",
)
def gvisor_9f87400(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="634e14a09408e50ef70442c0114a8b1dd12c8d03",
            test="9f87400f087df0492cf181c97f431b6d5ce3a987", 
            golden="9f87400f087df0492cf181c97f431b6d5ce3a987",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/context/context.go", "pkg/sentry/control/state.go", "pkg/sentry/devices/tundev/tundev.go", "pkg/sentry/fs/fsutil/host_file_mapper.go", "pkg/sentry/fsimpl/devpts/line_discipline.go", "pkg/sentry/fsimpl/devtmpfs/BUILD", "pkg/sentry/fsimpl/devtmpfs/save_restore.go", "pkg/sentry/fsimpl/eventfd/eventfd.go", "pkg/sentry/fsimpl/gofer/BUILD", "pkg/sentry/fsimpl/gofer/directory.go", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/gofer_test.go", "pkg/sentry/fsimpl/gofer/host_named_pipe.go", "pkg/sentry/fsimpl/gofer/regular_file.go", "pkg/sentry/fsimpl/gofer/save_restore.go", "pkg/sentry/fsimpl/gofer/socket.go", "pkg/sentry/fsimpl/gofer/special_file.go", "pkg/sentry/fsimpl/host/BUILD", "pkg/sentry/fsimpl/host/control.go", "pkg/sentry/fsimpl/host/host.go", "pkg/sentry/fsimpl/host/mmap.go", "pkg/sentry/fsimpl/host/save_restore.go", "pkg/sentry/fsimpl/host/util.go", "pkg/sentry/fsimpl/overlay/overlay.go", "pkg/sentry/fsimpl/tmpfs/BUILD", "pkg/sentry/fsimpl/tmpfs/regular_file.go", "pkg/sentry/fsimpl/tmpfs/save_restore.go", "pkg/sentry/fsimpl/tmpfs/tmpfs.go", "pkg/sentry/kernel/fd_table.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/pipe/vfs.go", "pkg/sentry/socket/control/control_vfs2.go", "pkg/sentry/socket/hostinet/socket_vfs2.go", "pkg/sentry/socket/netlink/socket_vfs2.go", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/sentry/state/BUILD", "pkg/sentry/state/state.go", "pkg/sentry/vfs/BUILD", "pkg/sentry/vfs/epoll.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/genericfstree/genericfstree.go", "pkg/sentry/vfs/lock.go", "pkg/sentry/vfs/mount_unsafe.go", "pkg/sentry/vfs/save_restore.go", "pkg/sentry/vfs/vfs.go", "pkg/waiter/waiter.go", "runsc/boot/controller.go", "runsc/boot/vfs.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/mknod.cc", "test/syscalls/linux/mount.cc", "test/syscalls/linux/proc_pid_smaps.cc", "test/syscalls/linux/stat.cc", "test/util/BUILD", "test/util/posix_error.cc", "test/util/posix_error.h", "test/util/save_util.cc", "test/util/save_util.h", "test/util/save_util_linux.cc", "test/util/save_util_other.cc"], 
        )
    ])

@problem(
    id="gvisor-6ee3520",
    description="""

Task: gvisor-6ee3520
Bug: [vfs] kernfs: Implement remaining InodeAttr fields.

Files to Modify:
  - pkg/sentry/fsimpl/devpts/devpts.go\n  - pkg/sentry/fsimpl/devpts/master.go\n  - pkg/sentry/fsimpl/fuse/fusefs.go\n  - pkg/sentry/fsimpl/fuse/read_write.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/time.go\n  - pkg/sentry/fsimpl/kernfs/BUILD\n  - pkg/sentry/fsimpl/kernfs/dynamic_bytes_file.go\n  - pkg/sentry/fsimpl/kernfs/fd_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/kernfs/inode_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/kernfs.go\n  - pkg/sentry/fsimpl/kernfs/kernfs_test.go\n  - pkg/sentry/fsimpl/kernfs/symlink.go\n  - pkg/sentry/fsimpl/kernfs/synthetic_directory.go\n  - pkg/sentry/fsimpl/proc/filesystem.go\n  - pkg/sentry/fsimpl/proc/subtasks.go\n  - pkg/sentry/fsimpl/proc/task.go\n  - pkg/sentry/fsimpl/proc/task_fds.go\n  - pkg/sentry/fsimpl/proc/task_files.go\n  - pkg/sentry/fsimpl/proc/task_net.go\n  - pkg/sentry/fsimpl/proc/tasks.go\n  - pkg/sentry/fsimpl/proc/tasks_files.go\n  - pkg/sentry/fsimpl/proc/tasks_sys.go\n  - pkg/sentry/fsimpl/sockfs/sockfs.go\n  - pkg/sentry/fsimpl/sys/kcov.go\n  - pkg/sentry/fsimpl/sys/sys.go\n  - pkg/sentry/socket/hostinet/socket_vfs2.go\n  - pkg/sentry/socket/netlink/provider_vfs2.go\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/sentry/socket/unix/unix_vfs2.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="f73fad834f099cf866b2fe971485773727b83cb1",
    test="6ee3520b611ea2b487d4f2e12e0a0a50c62836da", 
    golden="6ee3520b611ea2b487d4f2e12e0a0a50c62836da",
)
def gvisor_6ee3520(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="f73fad834f099cf866b2fe971485773727b83cb1",
            test="6ee3520b611ea2b487d4f2e12e0a0a50c62836da", 
            golden="6ee3520b611ea2b487d4f2e12e0a0a50c62836da",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fsimpl/devpts/devpts.go", "pkg/sentry/fsimpl/devpts/master.go", "pkg/sentry/fsimpl/fuse/fusefs.go", "pkg/sentry/fsimpl/fuse/read_write.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/time.go", "pkg/sentry/fsimpl/kernfs/BUILD", "pkg/sentry/fsimpl/kernfs/dynamic_bytes_file.go", "pkg/sentry/fsimpl/kernfs/fd_impl_util.go", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/kernfs/inode_impl_util.go", "pkg/sentry/fsimpl/kernfs/kernfs.go", "pkg/sentry/fsimpl/kernfs/kernfs_test.go", "pkg/sentry/fsimpl/kernfs/symlink.go", "pkg/sentry/fsimpl/kernfs/synthetic_directory.go", "pkg/sentry/fsimpl/proc/filesystem.go", "pkg/sentry/fsimpl/proc/subtasks.go", "pkg/sentry/fsimpl/proc/task.go", "pkg/sentry/fsimpl/proc/task_fds.go", "pkg/sentry/fsimpl/proc/task_files.go", "pkg/sentry/fsimpl/proc/task_net.go", "pkg/sentry/fsimpl/proc/tasks.go", "pkg/sentry/fsimpl/proc/tasks_files.go", "pkg/sentry/fsimpl/proc/tasks_sys.go", "pkg/sentry/fsimpl/sockfs/sockfs.go", "pkg/sentry/fsimpl/sys/kcov.go", "pkg/sentry/fsimpl/sys/sys.go", "pkg/sentry/socket/hostinet/socket_vfs2.go", "pkg/sentry/socket/netlink/provider_vfs2.go", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/sentry/socket/unix/unix_vfs2.go"], 
        )
    ])

@problem(
    id="gvisor-9ca66ec",
    description="""

Task: gvisor-9ca66ec
Bug: Rewrite reference leak checker without finalizers.

Files to Modify:
  - pkg/refsvfs2/BUILD\n  - pkg/refsvfs2/refs.go\n  - pkg/refsvfs2/refs_map.go\n  - pkg/refsvfs2/refs_template.go\n  - pkg/sentry/fsimpl/devpts/BUILD\n  - pkg/sentry/fsimpl/fuse/BUILD\n  - pkg/sentry/fsimpl/host/BUILD\n  - pkg/sentry/fsimpl/kernfs/BUILD\n  - pkg/sentry/fsimpl/proc/BUILD\n  - pkg/sentry/fsimpl/sys/BUILD\n  - pkg/sentry/fsimpl/tmpfs/BUILD\n  - pkg/sentry/kernel/BUILD\n  - pkg/sentry/kernel/abstract_socket_namespace.go\n  - pkg/sentry/kernel/fd_table.go\n  - pkg/sentry/kernel/fd_table_unsafe.go\n  - pkg/sentry/kernel/fs_context.go\n  - pkg/sentry/kernel/ipc_namespace.go\n  - pkg/sentry/kernel/shm/BUILD\n  - pkg/sentry/mm/BUILD\n  - pkg/sentry/socket/unix/BUILD\n  - pkg/sentry/socket/unix/transport/BUILD\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/socket/unix/unix_vfs2.go\n  - pkg/sentry/vfs/BUILD\n  - pkg/tcpip/link/tun/BUILD\n  - pkg/tcpip/link/tun/device.go\n  - runsc/boot/BUILD\n  - runsc/boot/loader.go\n  - test/runner/runner.go\n  - test/syscalls/linux/socket_unix_cmsg.cc\n  - tools/nogo/config.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="293877cf647ac3e900f0ae15061317a512bba7a0",
    test="9ca66ec59882ea673a6fae9ae2e36989d88dc9d1", 
    golden="9ca66ec59882ea673a6fae9ae2e36989d88dc9d1",
)
def gvisor_9ca66ec(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="293877cf647ac3e900f0ae15061317a512bba7a0",
            test="9ca66ec59882ea673a6fae9ae2e36989d88dc9d1", 
            golden="9ca66ec59882ea673a6fae9ae2e36989d88dc9d1",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/refsvfs2/BUILD", "pkg/refsvfs2/refs.go", "pkg/refsvfs2/refs_map.go", "pkg/refsvfs2/refs_template.go", "pkg/sentry/fsimpl/devpts/BUILD", "pkg/sentry/fsimpl/fuse/BUILD", "pkg/sentry/fsimpl/host/BUILD", "pkg/sentry/fsimpl/kernfs/BUILD", "pkg/sentry/fsimpl/proc/BUILD", "pkg/sentry/fsimpl/sys/BUILD", "pkg/sentry/fsimpl/tmpfs/BUILD", "pkg/sentry/kernel/BUILD", "pkg/sentry/kernel/abstract_socket_namespace.go", "pkg/sentry/kernel/fd_table.go", "pkg/sentry/kernel/fd_table_unsafe.go", "pkg/sentry/kernel/fs_context.go", "pkg/sentry/kernel/ipc_namespace.go", "pkg/sentry/kernel/shm/BUILD", "pkg/sentry/mm/BUILD", "pkg/sentry/socket/unix/BUILD", "pkg/sentry/socket/unix/transport/BUILD", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/socket/unix/unix_vfs2.go", "pkg/sentry/vfs/BUILD", "pkg/tcpip/link/tun/BUILD", "pkg/tcpip/link/tun/device.go", "runsc/boot/BUILD", "runsc/boot/loader.go", "test/runner/runner.go", "test/syscalls/linux/socket_unix_cmsg.cc", "tools/nogo/config.go"], 
        )
    ])

@problem(
    id="gvisor-c1a6ba0",
    description="""

Task: gvisor-c1a6ba0
Bug: Pass NetworkInterface to LinkAddressRequest

Files to Modify:
  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/linkaddrcache.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/neighbor_cache_test.go\n  - pkg/tcpip/stack/neighbor_entry.go\n  - pkg/tcpip/stack/neighbor_entry_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - test/iptables/filter_output.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="c188daf889ea71b30e6862f3a87fcd9924319b70",
    test="c1a6ba06ab402c08e3300abd9403026c690dc168", 
    golden="c1a6ba06ab402c08e3300abd9403026c690dc168",
)
def gvisor_c1a6ba0(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="c188daf889ea71b30e6862f3a87fcd9924319b70",
            test="c1a6ba06ab402c08e3300abd9403026c690dc168", 
            golden="c1a6ba06ab402c08e3300abd9403026c690dc168",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/linkaddrcache.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/neighbor_cache_test.go", "pkg/tcpip/stack/neighbor_entry.go", "pkg/tcpip/stack/neighbor_entry_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/transport/udp/udp_test.go", "test/iptables/filter_output.go"], 
        )
    ])

@problem(
    id="gvisor-54e989e",
    description="""

Task: gvisor-54e989e
Bug: Remove legacy bazel configurations.

Files to Modify:
  - .bazelrc\n  - .gitignore\n  - BUILD\n  - CONTRIBUTING.md\n  - Makefile\n  - WORKSPACE\n  - go.mod\n  - go.sum\n  - pkg/eventchannel/BUILD\n  - pkg/eventchannel/event.go\n  - pkg/eventchannel/event.proto\n  - pkg/eventchannel/event_any.go\n  - pkg/eventchannel/event_test.go\n  - pkg/eventchannel/rate.go\n  - pkg/metric/BUILD\n  - pkg/metric/metric_test.go\n  - pkg/shim/v2/runtimeoptions/BUILD\n  - pkg/shim/v2/runtimeoptions/runtimeoptions.go\n  - pkg/shim/v2/runtimeoptions/runtimeoptions_cri.go\n  - pkg/shim/v2/runtimeoptions/runtimeoptions_test.go\n  - runsc/BUILD\n  - runsc/boot/BUILD\n  - runsc/boot/compat.go\n  - runsc/cli/BUILD\n  - runsc/cli/main.go\n  - runsc/main.go\n  - shim/v1/BUILD\n  - shim/v1/cli/BUILD\n  - shim/v1/cli/api.go\n  - shim/v1/cli/cli.go\n  - shim/v1/cli/config.go\n  - shim/v1/main.go\n  - shim/v2/BUILD\n  - shim/v2/cli/BUILD\n  - shim/v2/cli/cli.go\n  - shim/v2/main.go\n  - tools/bazel.mk\n  - tools/bazeldefs/BUILD\n  - tools/checkescape/checkescape.go\n  - tools/defs.bzl\n  - tools/github/main.go\n  - tools/github/nogo/nogo.go\n  - tools/go_generics/defs.bzl\n  - tools/nogo/config.go\n  - tools/nogo/defs.bzl\n  - tools/nogo/gentest.sh\n  - tools/nogo/io_bazel_rules_go-visibility.patch\n  - tools/nogo/nogo.go\n  - tools/rules_go.patch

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="4b4d12d5bb9c4902380fa999b5f49d3ed7029938",
    test="54e989ec3a2d9c6928047ea09a3d6053cbf2441f", 
    golden="54e989ec3a2d9c6928047ea09a3d6053cbf2441f",
)
def gvisor_54e989e(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="4b4d12d5bb9c4902380fa999b5f49d3ed7029938",
            test="54e989ec3a2d9c6928047ea09a3d6053cbf2441f", 
            golden="54e989ec3a2d9c6928047ea09a3d6053cbf2441f",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=[".bazelrc", ".gitignore", "BUILD", "CONTRIBUTING.md", "Makefile", "WORKSPACE", "go.mod", "go.sum", "pkg/eventchannel/BUILD", "pkg/eventchannel/event.go", "pkg/eventchannel/event.proto", "pkg/eventchannel/event_any.go", "pkg/eventchannel/event_test.go", "pkg/eventchannel/rate.go", "pkg/metric/BUILD", "pkg/metric/metric_test.go", "pkg/shim/v2/runtimeoptions/BUILD", "pkg/shim/v2/runtimeoptions/runtimeoptions.go", "pkg/shim/v2/runtimeoptions/runtimeoptions_cri.go", "pkg/shim/v2/runtimeoptions/runtimeoptions_test.go", "runsc/BUILD", "runsc/boot/BUILD", "runsc/boot/compat.go", "runsc/cli/BUILD", "runsc/cli/main.go", "runsc/main.go", "shim/v1/BUILD", "shim/v1/cli/BUILD", "shim/v1/cli/api.go", "shim/v1/cli/cli.go", "shim/v1/cli/config.go", "shim/v1/main.go", "shim/v2/BUILD", "shim/v2/cli/BUILD", "shim/v2/cli/cli.go", "shim/v2/main.go", "tools/bazel.mk", "tools/bazeldefs/BUILD", "tools/checkescape/checkescape.go", "tools/defs.bzl", "tools/github/main.go", "tools/github/nogo/nogo.go", "tools/go_generics/defs.bzl", "tools/nogo/config.go", "tools/nogo/defs.bzl", "tools/nogo/gentest.sh", "tools/nogo/io_bazel_rules_go-visibility.patch", "tools/nogo/nogo.go", "tools/rules_go.patch"], 
        )
    ])

@problem(
    id="gvisor-432963d",
    description="""

Task: gvisor-432963d
Bug: [vfs2] Don't take reference in Task.MountNamespaceVFS2 and MountNamespace.Root.

Files to Modify:
  - pkg/sentry/control/proc.go\n  - pkg/sentry/fs/user/path.go\n  - pkg/sentry/fs/user/user.go\n  - pkg/sentry/fsimpl/devtmpfs/devtmpfs.go\n  - pkg/sentry/fsimpl/devtmpfs/devtmpfs_test.go\n  - pkg/sentry/fsimpl/ext/benchmark/benchmark_test.go\n  - pkg/sentry/fsimpl/ext/ext_test.go\n  - pkg/sentry/fsimpl/gofer/BUILD\n  - pkg/sentry/fsimpl/proc/tasks_test.go\n  - pkg/sentry/fsimpl/testutil/testutil.go\n  - pkg/sentry/fsimpl/tmpfs/benchmark_test.go\n  - pkg/sentry/fsimpl/tmpfs/pipe_test.go\n  - pkg/sentry/fsimpl/tmpfs/tmpfs_test.go\n  - pkg/sentry/fsimpl/verity/verity_test.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/syscalls/linux/vfs2/execve.go\n  - pkg/sentry/vfs/mount.go\n  - runsc/boot/loader.go\n  - runsc/boot/loader_test.go\n  - runsc/boot/vfs.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="d9b32efb306444440daa89a79e4d85516ff8f340",
    test="432963dd2d9f4797f26a8b2555464a50f8319537", 
    golden="432963dd2d9f4797f26a8b2555464a50f8319537",
)
def gvisor_432963d(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d9b32efb306444440daa89a79e4d85516ff8f340",
            test="432963dd2d9f4797f26a8b2555464a50f8319537", 
            golden="432963dd2d9f4797f26a8b2555464a50f8319537",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/control/proc.go", "pkg/sentry/fs/user/path.go", "pkg/sentry/fs/user/user.go", "pkg/sentry/fsimpl/devtmpfs/devtmpfs.go", "pkg/sentry/fsimpl/devtmpfs/devtmpfs_test.go", "pkg/sentry/fsimpl/ext/benchmark/benchmark_test.go", "pkg/sentry/fsimpl/ext/ext_test.go", "pkg/sentry/fsimpl/gofer/BUILD", "pkg/sentry/fsimpl/proc/tasks_test.go", "pkg/sentry/fsimpl/testutil/testutil.go", "pkg/sentry/fsimpl/tmpfs/benchmark_test.go", "pkg/sentry/fsimpl/tmpfs/pipe_test.go", "pkg/sentry/fsimpl/tmpfs/tmpfs_test.go", "pkg/sentry/fsimpl/verity/verity_test.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/task.go", "pkg/sentry/syscalls/linux/vfs2/execve.go", "pkg/sentry/vfs/mount.go", "runsc/boot/loader.go", "runsc/boot/loader_test.go", "runsc/boot/vfs.go"], 
        )
    ])

@problem(
    id="gvisor-e7bbe70",
    description="""

Task: gvisor-e7bbe70
Bug: [vfs] kernfs: Fix inode memory leak issue.

Files to Modify:
  - pkg/sentry/fsimpl/devpts/devpts.go\n  - pkg/sentry/fsimpl/devpts/master.go\n  - pkg/sentry/fsimpl/devpts/replica.go\n  - pkg/sentry/fsimpl/fuse/fusefs.go\n  - pkg/sentry/fsimpl/host/host.go\n  - pkg/sentry/fsimpl/kernfs/BUILD\n  - pkg/sentry/fsimpl/kernfs/fd_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/kernfs/inode_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/kernfs.go\n  - pkg/sentry/fsimpl/kernfs/kernfs_test.go\n  - pkg/sentry/fsimpl/kernfs/symlink.go\n  - pkg/sentry/fsimpl/kernfs/synthetic_directory.go\n  - pkg/sentry/fsimpl/pipefs/pipefs.go\n  - pkg/sentry/fsimpl/proc/filesystem.go\n  - pkg/sentry/fsimpl/proc/subtasks.go\n  - pkg/sentry/fsimpl/proc/task.go\n  - pkg/sentry/fsimpl/proc/task_fds.go\n  - pkg/sentry/fsimpl/proc/task_files.go\n  - pkg/sentry/fsimpl/proc/task_net.go\n  - pkg/sentry/fsimpl/proc/tasks.go\n  - pkg/sentry/fsimpl/proc/tasks_files.go\n  - pkg/sentry/fsimpl/proc/tasks_sys.go\n  - pkg/sentry/fsimpl/sockfs/sockfs.go\n  - pkg/sentry/fsimpl/sys/kcov.go\n  - pkg/sentry/fsimpl/sys/sys.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="93bc0777be45994c4fcd7611a743f99fe73b36fa",
    test="e7bbe70f79aa9308c2eb54b057ee5779b22f478e", 
    golden="e7bbe70f79aa9308c2eb54b057ee5779b22f478e",
)
def gvisor_e7bbe70(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="93bc0777be45994c4fcd7611a743f99fe73b36fa",
            test="e7bbe70f79aa9308c2eb54b057ee5779b22f478e", 
            golden="e7bbe70f79aa9308c2eb54b057ee5779b22f478e",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fsimpl/devpts/devpts.go", "pkg/sentry/fsimpl/devpts/master.go", "pkg/sentry/fsimpl/devpts/replica.go", "pkg/sentry/fsimpl/fuse/fusefs.go", "pkg/sentry/fsimpl/host/host.go", "pkg/sentry/fsimpl/kernfs/BUILD", "pkg/sentry/fsimpl/kernfs/fd_impl_util.go", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/kernfs/inode_impl_util.go", "pkg/sentry/fsimpl/kernfs/kernfs.go", "pkg/sentry/fsimpl/kernfs/kernfs_test.go", "pkg/sentry/fsimpl/kernfs/symlink.go", "pkg/sentry/fsimpl/kernfs/synthetic_directory.go", "pkg/sentry/fsimpl/pipefs/pipefs.go", "pkg/sentry/fsimpl/proc/filesystem.go", "pkg/sentry/fsimpl/proc/subtasks.go", "pkg/sentry/fsimpl/proc/task.go", "pkg/sentry/fsimpl/proc/task_fds.go", "pkg/sentry/fsimpl/proc/task_files.go", "pkg/sentry/fsimpl/proc/task_net.go", "pkg/sentry/fsimpl/proc/tasks.go", "pkg/sentry/fsimpl/proc/tasks_files.go", "pkg/sentry/fsimpl/proc/tasks_sys.go", "pkg/sentry/fsimpl/sockfs/sockfs.go", "pkg/sentry/fsimpl/sys/kcov.go", "pkg/sentry/fsimpl/sys/sys.go"], 
        )
    ])

@problem(
    id="gvisor-6768e6c",
    description="""

Task: gvisor-6768e6c
Bug: Do not resolve routes immediately

Files to Modify:
  - pkg/sentry/devices/tundev/BUILD\n  - pkg/sentry/devices/tundev/tundev.go\n  - pkg/sentry/fs/dev/BUILD\n  - pkg/sentry/fs/dev/net_tun.go\n  - pkg/tcpip/header/eth.go\n  - pkg/tcpip/header/eth_test.go\n  - pkg/tcpip/link/pipe/BUILD\n  - pkg/tcpip/link/pipe/pipe.go\n  - pkg/tcpip/link/tun/device.go\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/BUILD\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/forwarding_test.go\n  - pkg/tcpip/stack/neighbor_entry.go\n  - pkg/tcpip/stack/neighbor_entry_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/pending_packets.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tests/integration/BUILD\n  - pkg/tcpip/tests/integration/forward_test.go\n  - pkg/tcpip/tests/integration/link_resolution_test.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="40269d0c24d1ea9b040a8326c9fa01b03477410a",
    test="6768e6c59ec252854a1633e184b69dc5723ac3f3", 
    golden="6768e6c59ec252854a1633e184b69dc5723ac3f3",
)
def gvisor_6768e6c(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="40269d0c24d1ea9b040a8326c9fa01b03477410a",
            test="6768e6c59ec252854a1633e184b69dc5723ac3f3", 
            golden="6768e6c59ec252854a1633e184b69dc5723ac3f3",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/devices/tundev/BUILD", "pkg/sentry/devices/tundev/tundev.go", "pkg/sentry/fs/dev/BUILD", "pkg/sentry/fs/dev/net_tun.go", "pkg/tcpip/header/eth.go", "pkg/tcpip/header/eth_test.go", "pkg/tcpip/link/pipe/BUILD", "pkg/tcpip/link/pipe/pipe.go", "pkg/tcpip/link/tun/device.go", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/BUILD", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/forwarding_test.go", "pkg/tcpip/stack/neighbor_entry.go", "pkg/tcpip/stack/neighbor_entry_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/pending_packets.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tests/integration/BUILD", "pkg/tcpip/tests/integration/forward_test.go", "pkg/tcpip/tests/integration/link_resolution_test.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-48915bd",
    description="""

Task: gvisor-48915bd
Bug: Move IP state from NIC to NetworkEndpoint/Protocol

Files to Modify:
  - pkg/tcpip/network/BUILD\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/BUILD\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/BUILD\n  - pkg/tcpip/network/ipv6/dhcpv6configurationfromndpra_string.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/network/ipv6/ndp.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/addressable_endpoint_state.go\n  - pkg/tcpip/stack/addressable_endpoint_state_test.go\n  - pkg/tcpip/stack/forwarder_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/neighbor_entry.go\n  - pkg/tcpip/stack/neighbor_entry_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_demuxer.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="028e045da93b7c1c26417e80e4b4e388b86a713d",
    test="48915bdedb346432327986570f28181d48b68567", 
    golden="48915bdedb346432327986570f28181d48b68567",
)
def gvisor_48915bd(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="028e045da93b7c1c26417e80e4b4e388b86a713d",
            test="48915bdedb346432327986570f28181d48b68567", 
            golden="48915bdedb346432327986570f28181d48b68567",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/BUILD", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/BUILD", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/BUILD", "pkg/tcpip/network/ipv6/dhcpv6configurationfromndpra_string.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/network/ipv6/ndp.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/addressable_endpoint_state.go", "pkg/tcpip/stack/addressable_endpoint_state_test.go", "pkg/tcpip/stack/forwarder_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/neighbor_entry.go", "pkg/tcpip/stack/neighbor_entry_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_demuxer.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-dcd532e",
    description="""

Task: gvisor-dcd532e
Bug: Add support for OCI seccomp filters in the sandbox.

Files to Modify:
  - pkg/abi/linux/seccomp.go\n  - pkg/bpf/decoder.go\n  - pkg/bpf/decoder_test.go\n  - pkg/bpf/program_builder.go\n  - pkg/bpf/program_builder_test.go\n  - pkg/seccomp/seccomp.go\n  - pkg/seccomp/seccomp_rules.go\n  - pkg/seccomp/seccomp_test.go\n  - pkg/seccomp/seccomp_test_victim.go\n  - pkg/sentry/kernel/syscalls.go\n  - pkg/sentry/platform/ptrace/subprocess_amd64.go\n  - pkg/sentry/platform/ptrace/subprocess_linux.go\n  - runsc/boot/BUILD\n  - runsc/boot/filter/config.go\n  - runsc/boot/filter/config_amd64.go\n  - runsc/boot/filter/config_profile.go\n  - runsc/boot/loader.go\n  - runsc/config/config.go\n  - runsc/config/flags.go\n  - runsc/fsgofer/filter/config.go\n  - runsc/fsgofer/filter/config_amd64.go\n  - runsc/specutils/seccomp/BUILD\n  - runsc/specutils/seccomp/audit_amd64.go\n  - runsc/specutils/seccomp/audit_arm64.go\n  - runsc/specutils/seccomp/seccomp.go\n  - runsc/specutils/seccomp/seccomp_test.go\n  - runsc/specutils/specutils.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="c053c4bb03819a9b9bb4d485000789cb653cd9c7",
    test="dcd532e2e416aa81ca9ac42dc153731855f91418", 
    golden="dcd532e2e416aa81ca9ac42dc153731855f91418",
)
def gvisor_dcd532e(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="c053c4bb03819a9b9bb4d485000789cb653cd9c7",
            test="dcd532e2e416aa81ca9ac42dc153731855f91418", 
            golden="dcd532e2e416aa81ca9ac42dc153731855f91418",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/seccomp.go", "pkg/bpf/decoder.go", "pkg/bpf/decoder_test.go", "pkg/bpf/program_builder.go", "pkg/bpf/program_builder_test.go", "pkg/seccomp/seccomp.go", "pkg/seccomp/seccomp_rules.go", "pkg/seccomp/seccomp_test.go", "pkg/seccomp/seccomp_test_victim.go", "pkg/sentry/kernel/syscalls.go", "pkg/sentry/platform/ptrace/subprocess_amd64.go", "pkg/sentry/platform/ptrace/subprocess_linux.go", "runsc/boot/BUILD", "runsc/boot/filter/config.go", "runsc/boot/filter/config_amd64.go", "runsc/boot/filter/config_profile.go", "runsc/boot/loader.go", "runsc/config/config.go", "runsc/config/flags.go", "runsc/fsgofer/filter/config.go", "runsc/fsgofer/filter/config_amd64.go", "runsc/specutils/seccomp/BUILD", "runsc/specutils/seccomp/audit_amd64.go", "runsc/specutils/seccomp/audit_arm64.go", "runsc/specutils/seccomp/seccomp.go", "runsc/specutils/seccomp/seccomp_test.go", "runsc/specutils/specutils.go"], 
        )
    ])

@problem(
    id="gvisor-b693522",
    description="""

Task: gvisor-b693522
Bug: Fix Accept to not return error for sockets in accept queue.

Files to Modify:
  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/sentry/socket/unix/transport/connectioned.go\n  - pkg/sentry/socket/unix/transport/connectionless.go\n  - pkg/sentry/socket/unix/transport/unix.go\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/socket/unix/unix_vfs2.go\n  - pkg/tcpip/adapters/gonet/gonet.go\n  - pkg/tcpip/sample/tun_tcp_echo/main.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/dual_stack_test.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - test/syscalls/linux/socket_inet_loopback.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="1fec861939e393f637979e9ee5ef1a253d06c89d",
    test="b69352245ab729cc01088c8258a3167f069bd684", 
    golden="b69352245ab729cc01088c8258a3167f069bd684",
)
def gvisor_b693522(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="1fec861939e393f637979e9ee5ef1a253d06c89d",
            test="b69352245ab729cc01088c8258a3167f069bd684", 
            golden="b69352245ab729cc01088c8258a3167f069bd684",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/sentry/socket/unix/transport/connectioned.go", "pkg/sentry/socket/unix/transport/connectionless.go", "pkg/sentry/socket/unix/transport/unix.go", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/socket/unix/unix_vfs2.go", "pkg/tcpip/adapters/gonet/gonet.go", "pkg/tcpip/sample/tun_tcp_echo/main.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/dual_stack_test.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/endpoint.go", "test/syscalls/linux/socket_inet_loopback.cc"], 
        )
    ])

@problem(
    id="gvisor-b4820e5",
    description="""

Task: gvisor-b4820e5
Bug: Implement StatFS for various VFS2 filesystems.

Files to Modify:
  - pkg/abi/linux/fs.go\n  - pkg/sentry/fsimpl/devpts/devpts.go\n  - pkg/sentry/fsimpl/devpts/master.go\n  - pkg/sentry/fsimpl/devpts/slave.go\n  - pkg/sentry/fsimpl/fuse/fusefs.go\n  - pkg/sentry/fsimpl/host/host.go\n  - pkg/sentry/fsimpl/kernfs/dynamic_bytes_file.go\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/kernfs/inode_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/kernfs.go\n  - pkg/sentry/fsimpl/kernfs/kernfs_test.go\n  - pkg/sentry/fsimpl/kernfs/symlink.go\n  - pkg/sentry/fsimpl/pipefs/pipefs.go\n  - pkg/sentry/fsimpl/proc/filesystem.go\n  - pkg/sentry/fsimpl/proc/subtasks.go\n  - pkg/sentry/fsimpl/proc/task.go\n  - pkg/sentry/fsimpl/proc/task_fds.go\n  - pkg/sentry/fsimpl/proc/task_files.go\n  - pkg/sentry/fsimpl/proc/tasks.go\n  - pkg/sentry/fsimpl/proc/tasks_files.go\n  - pkg/sentry/fsimpl/sockfs/sockfs.go\n  - pkg/sentry/fsimpl/sys/kcov.go\n  - pkg/sentry/fsimpl/sys/sys.go\n  - pkg/sentry/vfs/filesystem_impl_util.go\n  - test/syscalls/BUILD\n  - test/syscalls/linux/pipe.cc\n  - test/syscalls/linux/proc.cc\n  - test/syscalls/linux/socket.cc\n  - test/syscalls/linux/statfs.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="bdd5996a73b14d6f6600ab7aa00cdaed459cab16",
    test="b4820e598681c61fbf0e8a7f4d3436d2599ce53c", 
    golden="b4820e598681c61fbf0e8a7f4d3436d2599ce53c",
)
def gvisor_b4820e5(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="bdd5996a73b14d6f6600ab7aa00cdaed459cab16",
            test="b4820e598681c61fbf0e8a7f4d3436d2599ce53c", 
            golden="b4820e598681c61fbf0e8a7f4d3436d2599ce53c",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/fs.go", "pkg/sentry/fsimpl/devpts/devpts.go", "pkg/sentry/fsimpl/devpts/master.go", "pkg/sentry/fsimpl/devpts/slave.go", "pkg/sentry/fsimpl/fuse/fusefs.go", "pkg/sentry/fsimpl/host/host.go", "pkg/sentry/fsimpl/kernfs/dynamic_bytes_file.go", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/kernfs/inode_impl_util.go", "pkg/sentry/fsimpl/kernfs/kernfs.go", "pkg/sentry/fsimpl/kernfs/kernfs_test.go", "pkg/sentry/fsimpl/kernfs/symlink.go", "pkg/sentry/fsimpl/pipefs/pipefs.go", "pkg/sentry/fsimpl/proc/filesystem.go", "pkg/sentry/fsimpl/proc/subtasks.go", "pkg/sentry/fsimpl/proc/task.go", "pkg/sentry/fsimpl/proc/task_fds.go", "pkg/sentry/fsimpl/proc/task_files.go", "pkg/sentry/fsimpl/proc/tasks.go", "pkg/sentry/fsimpl/proc/tasks_files.go", "pkg/sentry/fsimpl/sockfs/sockfs.go", "pkg/sentry/fsimpl/sys/kcov.go", "pkg/sentry/fsimpl/sys/sys.go", "pkg/sentry/vfs/filesystem_impl_util.go", "test/syscalls/BUILD", "test/syscalls/linux/pipe.cc", "test/syscalls/linux/proc.cc", "test/syscalls/linux/socket.cc", "test/syscalls/linux/statfs.cc"], 
        )
    ])

@problem(
    id="gvisor-cb573c8",
    description="""

Task: gvisor-cb573c8
Bug: Expose basic coverage information to userspace through kcov interface.

Files to Modify:
  - pkg/abi/linux/ioctl.go\n  - pkg/coverage/BUILD\n  - pkg/coverage/coverage.go\n  - pkg/sentry/fsimpl/sys/BUILD\n  - pkg/sentry/fsimpl/sys/kcov.go\n  - pkg/sentry/fsimpl/sys/sys.go\n  - pkg/sentry/kernel/BUILD\n  - pkg/sentry/kernel/kcov.go\n  - pkg/sentry/kernel/kcov_unsafe.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/kernel/task_exit.go\n  - runsc/config/config.go\n  - test/syscalls/BUILD\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/kcov.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="70a7a3ac704a47ec50525d06438ba4983da3af8b",
    test="cb573c8e0bf042ea111dc83c72f25d135623032f", 
    golden="cb573c8e0bf042ea111dc83c72f25d135623032f",
)
def gvisor_cb573c8(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="70a7a3ac704a47ec50525d06438ba4983da3af8b",
            test="cb573c8e0bf042ea111dc83c72f25d135623032f", 
            golden="cb573c8e0bf042ea111dc83c72f25d135623032f",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/ioctl.go", "pkg/coverage/BUILD", "pkg/coverage/coverage.go", "pkg/sentry/fsimpl/sys/BUILD", "pkg/sentry/fsimpl/sys/kcov.go", "pkg/sentry/fsimpl/sys/sys.go", "pkg/sentry/kernel/BUILD", "pkg/sentry/kernel/kcov.go", "pkg/sentry/kernel/kcov_unsafe.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/task.go", "pkg/sentry/kernel/task_exit.go", "runsc/config/config.go", "test/syscalls/BUILD", "test/syscalls/linux/BUILD", "test/syscalls/linux/kcov.cc"], 
        )
    ])

@problem(
    id="gvisor-a174aa7",
    description="""

Task: gvisor-a174aa7
Bug: Add option to replace linkAddrCache with neighborCache

Files to Modify:
  - pkg/tcpip/network/arp/BUILD\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/forwarder_test.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/nud_test.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="b26f7503b545e106ea0934d2153aed54ee4374d3",
    test="a174aa7597f40cb1078d22f1fc7311301129c07f", 
    golden="a174aa7597f40cb1078d22f1fc7311301129c07f",
)
def gvisor_a174aa7(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="b26f7503b545e106ea0934d2153aed54ee4374d3",
            test="a174aa7597f40cb1078d22f1fc7311301129c07f", 
            golden="a174aa7597f40cb1078d22f1fc7311301129c07f",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/network/arp/BUILD", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/forwarder_test.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/nud_test.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-47515f4",
    description="""

Task: gvisor-47515f4
Bug: Migrate to PacketHeader API for PacketBuffer.

Files to Modify:
  - pkg/sentry/socket/netfilter/tcp_matcher.go\n  - pkg/sentry/socket/netfilter/udp_matcher.go\n  - pkg/tcpip/buffer/view.go\n  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/fdbased/BUILD\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/link/fdbased/mmap.go\n  - pkg/tcpip/link/fdbased/packet_dispatchers.go\n  - pkg/tcpip/link/loopback/loopback.go\n  - pkg/tcpip/link/muxed/injectable_test.go\n  - pkg/tcpip/link/nested/nested_test.go\n  - pkg/tcpip/link/sharedmem/sharedmem.go\n  - pkg/tcpip/link/sharedmem/sharedmem_test.go\n  - pkg/tcpip/link/sharedmem/tx.go\n  - pkg/tcpip/link/sniffer/sniffer.go\n  - pkg/tcpip/link/tun/device.go\n  - pkg/tcpip/link/waitable/waitable_test.go\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/network/ipv6/ipv6_test.go\n  - pkg/tcpip/network/ipv6/ndp_test.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/conntrack.go\n  - pkg/tcpip/stack/forwarder_test.go\n  - pkg/tcpip/stack/headertype_string.go\n  - pkg/tcpip/stack/iptables.go\n  - pkg/tcpip/stack/iptables_targets.go\n  - pkg/tcpip/stack/ndp.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/packet_buffer.go\n  - pkg/tcpip/stack/packet_buffer_test.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_demuxer_test.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tests/integration/multicast_broadcast_test.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/segment.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/protocol.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="b928d074b461c6f2578c989e48adadc951ed3154",
    test="47515f475167ffa23267ca0b9d1b39e7907587d6", 
    golden="47515f475167ffa23267ca0b9d1b39e7907587d6",
)
def gvisor_47515f4(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="b928d074b461c6f2578c989e48adadc951ed3154",
            test="47515f475167ffa23267ca0b9d1b39e7907587d6", 
            golden="47515f475167ffa23267ca0b9d1b39e7907587d6",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/socket/netfilter/tcp_matcher.go", "pkg/sentry/socket/netfilter/udp_matcher.go", "pkg/tcpip/buffer/view.go", "pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/fdbased/BUILD", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/link/fdbased/mmap.go", "pkg/tcpip/link/fdbased/packet_dispatchers.go", "pkg/tcpip/link/loopback/loopback.go", "pkg/tcpip/link/muxed/injectable_test.go", "pkg/tcpip/link/nested/nested_test.go", "pkg/tcpip/link/sharedmem/sharedmem.go", "pkg/tcpip/link/sharedmem/sharedmem_test.go", "pkg/tcpip/link/sharedmem/tx.go", "pkg/tcpip/link/sniffer/sniffer.go", "pkg/tcpip/link/tun/device.go", "pkg/tcpip/link/waitable/waitable_test.go", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/network/ipv6/ipv6_test.go", "pkg/tcpip/network/ipv6/ndp_test.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/conntrack.go", "pkg/tcpip/stack/forwarder_test.go", "pkg/tcpip/stack/headertype_string.go", "pkg/tcpip/stack/iptables.go", "pkg/tcpip/stack/iptables_targets.go", "pkg/tcpip/stack/ndp.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/packet_buffer.go", "pkg/tcpip/stack/packet_buffer_test.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_demuxer_test.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tests/integration/multicast_broadcast_test.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/segment.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/protocol.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-fef90c6",
    description="""

Task: gvisor-fef90c6
Bug: Fix minor bugs in a couple of interface IOCTLs.

Files to Modify:
  - pkg/abi/linux/ioctl.go\n  - pkg/abi/linux/netlink_route.go\n  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/sentry/socket/netstack/stack.go\n  - pkg/tcpip/header/arp.go\n  - pkg/tcpip/link/channel/BUILD\n  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/link/loopback/loopback.go\n  - pkg/tcpip/link/muxed/BUILD\n  - pkg/tcpip/link/muxed/injectable.go\n  - pkg/tcpip/link/nested/BUILD\n  - pkg/tcpip/link/nested/nested.go\n  - pkg/tcpip/link/qdisc/fifo/BUILD\n  - pkg/tcpip/link/qdisc/fifo/endpoint.go\n  - pkg/tcpip/link/sharedmem/sharedmem.go\n  - pkg/tcpip/link/tun/device.go\n  - pkg/tcpip/link/waitable/BUILD\n  - pkg/tcpip/link/waitable/waitable.go\n  - pkg/tcpip/link/waitable/waitable_test.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/stack/forwarder_test.go\n  - pkg/tcpip/stack/nic_test.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/stack.go\n  - test/syscalls/linux/socket_netdevice.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="1d11c403787b360140dd08be3a25c5689a89c7a0",
    test="fef90c61c6186c113cfdb0bbcf53f4ca70f9741a", 
    golden="fef90c61c6186c113cfdb0bbcf53f4ca70f9741a",
)
def gvisor_fef90c6(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="1d11c403787b360140dd08be3a25c5689a89c7a0",
            test="fef90c61c6186c113cfdb0bbcf53f4ca70f9741a", 
            golden="fef90c61c6186c113cfdb0bbcf53f4ca70f9741a",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/ioctl.go", "pkg/abi/linux/netlink_route.go", "pkg/sentry/socket/netstack/netstack.go", "pkg/sentry/socket/netstack/stack.go", "pkg/tcpip/header/arp.go", "pkg/tcpip/link/channel/BUILD", "pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/link/loopback/loopback.go", "pkg/tcpip/link/muxed/BUILD", "pkg/tcpip/link/muxed/injectable.go", "pkg/tcpip/link/nested/BUILD", "pkg/tcpip/link/nested/nested.go", "pkg/tcpip/link/qdisc/fifo/BUILD", "pkg/tcpip/link/qdisc/fifo/endpoint.go", "pkg/tcpip/link/sharedmem/sharedmem.go", "pkg/tcpip/link/tun/device.go", "pkg/tcpip/link/waitable/BUILD", "pkg/tcpip/link/waitable/waitable.go", "pkg/tcpip/link/waitable/waitable_test.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/stack/forwarder_test.go", "pkg/tcpip/stack/nic_test.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/stack.go", "test/syscalls/linux/socket_netdevice.cc"], 
        )
    ])

@problem(
    id="gvisor-2afff44",
    description="""

Task: gvisor-2afff44
Bug: Update shim to build using bazel.

Files to Modify:
  - BUILD\n  - Makefile\n  - WORKSPACE\n  - g3doc/user_guide/BUILD\n  - g3doc/user_guide/runtimeclass.md\n  - go.mod\n  - go.sum\n  - pkg/shim/runsc/BUILD\n  - pkg/shim/runsc/runsc.go\n  - pkg/shim/v1/proc/BUILD\n  - pkg/shim/v1/proc/deleted_state.go\n  - pkg/shim/v1/proc/exec.go\n  - pkg/shim/v1/proc/exec_state.go\n  - pkg/shim/v1/proc/init.go\n  - pkg/shim/v1/proc/init_state.go\n  - pkg/shim/v1/proc/io.go\n  - pkg/shim/v1/proc/process.go\n  - pkg/shim/v1/proc/types.go\n  - pkg/shim/v1/proc/utils.go\n  - pkg/shim/v1/shim/BUILD\n  - pkg/shim/v1/shim/platform.go\n  - pkg/shim/v1/shim/service.go\n  - pkg/shim/v1/utils/BUILD\n  - pkg/shim/v1/utils/volumes.go\n  - pkg/shim/v2/BUILD\n  - pkg/shim/v2/epoll.go\n  - pkg/shim/v2/options/BUILD\n  - pkg/shim/v2/service.go\n  - pkg/shim/v2/service_linux.go\n  - pkg/test/criutil/criutil.go\n  - runsc/BUILD\n  - runsc/debian/postinst.sh\n  - shim/BUILD\n  - shim/README.md\n  - shim/configure-containerd-shim-runsc-v1.md\n  - shim/configure-gvisor-containerd-shim.md\n  - shim/runsc.toml\n  - shim/runtime-handler-quickstart.md\n  - shim/untrusted-workload-quickstart.md\n  - shim/v1/BUILD\n  - shim/v1/README.md\n  - shim/v1/config.go\n  - shim/v1/main.go\n  - shim/v2/BUILD\n  - shim/v2/README.md\n  - shim/v2/main.go\n  - shim/v2/runtime-handler-shim-v2-quickstart.md\n  - test/root/BUILD\n  - test/root/crictl_test.go\n  - test/shim/containerd-install.sh\n  - test/shim/crictl-install.sh\n  - test/shim/run-container.sh\n  - test/shim/runsc-install.sh\n  - test/shim/runtime-handler-shim-v2/install.sh\n  - test/shim/runtime-handler-shim-v2/test.sh\n  - test/shim/runtime-handler-shim-v2/validate.sh\n  - test/shim/runtime-handler/install.sh\n  - test/shim/runtime-handler/test.sh\n  - test/shim/runtime-handler/usage.sh\n  - test/shim/runtimeclass-install.sh\n  - test/shim/shim-install.sh\n  - test/shim/untrusted-workload/install.sh\n  - test/shim/untrusted-workload/test.sh\n  - test/shim/untrusted-workload/usage.sh\n  - test/shim/validate.sh\n  - tools/bazel.mk\n  - tools/installers/BUILD\n  - tools/installers/containerd.sh\n  - tools/installers/head.sh\n  - tools/vm/ubuntu1604/30_containerd.sh\n  - tools/vm/ubuntu1604/30_docker.sh\n  - website/BUILD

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="2f24ab339736315659f26699ab50aa2982d7e890",
    test="2afff44403e046078301de39f0252bb57fc018c7", 
    golden="2afff44403e046078301de39f0252bb57fc018c7",
)
def gvisor_2afff44(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="2f24ab339736315659f26699ab50aa2982d7e890",
            test="2afff44403e046078301de39f0252bb57fc018c7", 
            golden="2afff44403e046078301de39f0252bb57fc018c7",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["BUILD", "Makefile", "WORKSPACE", "g3doc/user_guide/BUILD", "g3doc/user_guide/runtimeclass.md", "go.mod", "go.sum", "pkg/shim/runsc/BUILD", "pkg/shim/runsc/runsc.go", "pkg/shim/v1/proc/BUILD", "pkg/shim/v1/proc/deleted_state.go", "pkg/shim/v1/proc/exec.go", "pkg/shim/v1/proc/exec_state.go", "pkg/shim/v1/proc/init.go", "pkg/shim/v1/proc/init_state.go", "pkg/shim/v1/proc/io.go", "pkg/shim/v1/proc/process.go", "pkg/shim/v1/proc/types.go", "pkg/shim/v1/proc/utils.go", "pkg/shim/v1/shim/BUILD", "pkg/shim/v1/shim/platform.go", "pkg/shim/v1/shim/service.go", "pkg/shim/v1/utils/BUILD", "pkg/shim/v1/utils/volumes.go", "pkg/shim/v2/BUILD", "pkg/shim/v2/epoll.go", "pkg/shim/v2/options/BUILD", "pkg/shim/v2/service.go", "pkg/shim/v2/service_linux.go", "pkg/test/criutil/criutil.go", "runsc/BUILD", "runsc/debian/postinst.sh", "shim/BUILD", "shim/README.md", "shim/configure-containerd-shim-runsc-v1.md", "shim/configure-gvisor-containerd-shim.md", "shim/runsc.toml", "shim/runtime-handler-quickstart.md", "shim/untrusted-workload-quickstart.md", "shim/v1/BUILD", "shim/v1/README.md", "shim/v1/config.go", "shim/v1/main.go", "shim/v2/BUILD", "shim/v2/README.md", "shim/v2/main.go", "shim/v2/runtime-handler-shim-v2-quickstart.md", "test/root/BUILD", "test/root/crictl_test.go", "test/shim/containerd-install.sh", "test/shim/crictl-install.sh", "test/shim/run-container.sh", "test/shim/runsc-install.sh", "test/shim/runtime-handler-shim-v2/install.sh", "test/shim/runtime-handler-shim-v2/test.sh", "test/shim/runtime-handler-shim-v2/validate.sh", "test/shim/runtime-handler/install.sh", "test/shim/runtime-handler/test.sh", "test/shim/runtime-handler/usage.sh", "test/shim/runtimeclass-install.sh", "test/shim/shim-install.sh", "test/shim/untrusted-workload/install.sh", "test/shim/untrusted-workload/test.sh", "test/shim/untrusted-workload/usage.sh", "test/shim/validate.sh", "tools/bazel.mk", "tools/installers/BUILD", "tools/installers/containerd.sh", "tools/installers/head.sh", "tools/vm/ubuntu1604/30_containerd.sh", "tools/vm/ubuntu1604/30_docker.sh", "website/BUILD"], 
        )
    ])

@problem(
    id="gvisor-b070e21",
    description="""

Task: gvisor-b070e21
Bug: Add support for Stack level options.

Files to Modify:
  - benchmarks/tcp/tcp_proxy.go\n  - pkg/sentry/socket/netstack/stack.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_options.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/endpoint_state.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/tcp_sack_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/protocol.go\n  - runsc/boot/loader.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="364ac92baf83f2352f78b718090472639bd92a76",
    test="b070e218c6fe61c6ef98e0a3af5ad58d7e627632", 
    golden="b070e218c6fe61c6ef98e0a3af5ad58d7e627632",
)
def gvisor_b070e21(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="364ac92baf83f2352f78b718090472639bd92a76",
            test="b070e218c6fe61c6ef98e0a3af5ad58d7e627632", 
            golden="b070e218c6fe61c6ef98e0a3af5ad58d7e627632",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["benchmarks/tcp/tcp_proxy.go", "pkg/sentry/socket/netstack/stack.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_options.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/endpoint_state.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/tcp_sack_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/protocol.go", "runsc/boot/loader.go"], 
        )
    ])

@problem(
    id="gvisor-364ac92",
    description="""

Task: gvisor-364ac92
Bug: Support for saving pointers to fields in the state package.

Files to Modify:
  - pkg/compressio/compressio.go\n  - pkg/gohacks/BUILD\n  - pkg/ilist/list.go\n  - pkg/sentry/kernel/BUILD\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/pgalloc/BUILD\n  - pkg/sentry/pgalloc/save_restore.go\n  - pkg/state/BUILD\n  - pkg/state/README.md\n  - pkg/state/decode.go\n  - pkg/state/decode_unsafe.go\n  - pkg/state/encode.go\n  - pkg/state/encode_unsafe.go\n  - pkg/state/map.go\n  - pkg/state/object.proto\n  - pkg/state/pretty/BUILD\n  - pkg/state/pretty/pretty.go\n  - pkg/state/printer.go\n  - pkg/state/state.go\n  - pkg/state/state_norace.go\n  - pkg/state/state_race.go\n  - pkg/state/state_test.go\n  - pkg/state/statefile/BUILD\n  - pkg/state/statefile/statefile.go\n  - pkg/state/stats.go\n  - pkg/state/tests/BUILD\n  - pkg/state/tests/array.go\n  - pkg/state/tests/array_test.go\n  - pkg/state/tests/bench.go\n  - pkg/state/tests/bench_test.go\n  - pkg/state/tests/bool_test.go\n  - pkg/state/tests/float_test.go\n  - pkg/state/tests/integer.go\n  - pkg/state/tests/integer_test.go\n  - pkg/state/tests/load.go\n  - pkg/state/tests/load_test.go\n  - pkg/state/tests/map.go\n  - pkg/state/tests/map_test.go\n  - pkg/state/tests/register.go\n  - pkg/state/tests/register_test.go\n  - pkg/state/tests/string_test.go\n  - pkg/state/tests/struct.go\n  - pkg/state/tests/struct_test.go\n  - pkg/state/tests/tests.go\n  - pkg/state/types.go\n  - pkg/state/wire/BUILD\n  - pkg/state/wire/wire.go\n  - runsc/cmd/BUILD\n  - runsc/cmd/statefile.go\n  - tools/checkescape/checkescape.go\n  - tools/go_stateify/main.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="399c52888db609296fd1341ed0daa994ad2d02b0",
    test="364ac92baf83f2352f78b718090472639bd92a76", 
    golden="364ac92baf83f2352f78b718090472639bd92a76",
)
def gvisor_364ac92(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="399c52888db609296fd1341ed0daa994ad2d02b0",
            test="364ac92baf83f2352f78b718090472639bd92a76", 
            golden="364ac92baf83f2352f78b718090472639bd92a76",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/compressio/compressio.go", "pkg/gohacks/BUILD", "pkg/ilist/list.go", "pkg/sentry/kernel/BUILD", "pkg/sentry/kernel/kernel.go", "pkg/sentry/pgalloc/BUILD", "pkg/sentry/pgalloc/save_restore.go", "pkg/state/BUILD", "pkg/state/README.md", "pkg/state/decode.go", "pkg/state/decode_unsafe.go", "pkg/state/encode.go", "pkg/state/encode_unsafe.go", "pkg/state/map.go", "pkg/state/object.proto", "pkg/state/pretty/BUILD", "pkg/state/pretty/pretty.go", "pkg/state/printer.go", "pkg/state/state.go", "pkg/state/state_norace.go", "pkg/state/state_race.go", "pkg/state/state_test.go", "pkg/state/statefile/BUILD", "pkg/state/statefile/statefile.go", "pkg/state/stats.go", "pkg/state/tests/BUILD", "pkg/state/tests/array.go", "pkg/state/tests/array_test.go", "pkg/state/tests/bench.go", "pkg/state/tests/bench_test.go", "pkg/state/tests/bool_test.go", "pkg/state/tests/float_test.go", "pkg/state/tests/integer.go", "pkg/state/tests/integer_test.go", "pkg/state/tests/load.go", "pkg/state/tests/load_test.go", "pkg/state/tests/map.go", "pkg/state/tests/map_test.go", "pkg/state/tests/register.go", "pkg/state/tests/register_test.go", "pkg/state/tests/string_test.go", "pkg/state/tests/struct.go", "pkg/state/tests/struct_test.go", "pkg/state/tests/tests.go", "pkg/state/types.go", "pkg/state/wire/BUILD", "pkg/state/wire/wire.go", "runsc/cmd/BUILD", "runsc/cmd/statefile.go", "tools/checkescape/checkescape.go", "tools/go_stateify/main.go"], 
        )
    ])

@problem(
    id="gvisor-0c628c3",
    description="""

Task: gvisor-0c628c3
Bug: Support inotify in vfs2 gofer fs.

Files to Modify:
  - pkg/sentry/fsimpl/ext/dentry.go\n  - pkg/sentry/fsimpl/gofer/directory.go\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/kernfs/kernfs.go\n  - pkg/sentry/fsimpl/overlay/overlay.go\n  - pkg/sentry/fsimpl/tmpfs/directory.go\n  - pkg/sentry/fsimpl/tmpfs/filesystem.go\n  - pkg/sentry/fsimpl/tmpfs/tmpfs.go\n  - pkg/sentry/syscalls/linux/vfs2/inotify.go\n  - pkg/sentry/vfs/anonfs.go\n  - pkg/sentry/vfs/dentry.go\n  - pkg/sentry/vfs/inotify.go\n  - pkg/sentry/vfs/vfs.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/inotify.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="793edf4cb4597751b7f2b7b913a5ab7fa3d50373",
    test="0c628c3152a727fff287a98897d83ee45ad990e5", 
    golden="0c628c3152a727fff287a98897d83ee45ad990e5",
)
def gvisor_0c628c3(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="793edf4cb4597751b7f2b7b913a5ab7fa3d50373",
            test="0c628c3152a727fff287a98897d83ee45ad990e5", 
            golden="0c628c3152a727fff287a98897d83ee45ad990e5",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fsimpl/ext/dentry.go", "pkg/sentry/fsimpl/gofer/directory.go", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/kernfs/kernfs.go", "pkg/sentry/fsimpl/overlay/overlay.go", "pkg/sentry/fsimpl/tmpfs/directory.go", "pkg/sentry/fsimpl/tmpfs/filesystem.go", "pkg/sentry/fsimpl/tmpfs/tmpfs.go", "pkg/sentry/syscalls/linux/vfs2/inotify.go", "pkg/sentry/vfs/anonfs.go", "pkg/sentry/vfs/dentry.go", "pkg/sentry/vfs/inotify.go", "pkg/sentry/vfs/vfs.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/inotify.cc"], 
        )
    ])

@problem(
    id="gvisor-07ff909",
    description="""

Task: gvisor-07ff909
Bug: Support setsockopt SO_SNDBUF/SO_RCVBUF for raw/udp sockets.

Files to Modify:
  - benchmarks/tcp/tcp_proxy.go\n  - pkg/sentry/socket/netstack/stack.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/endpoint_state.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/tcp_sack_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/protocol.go\n  - runsc/boot/loader.go\n  - test/syscalls/linux/raw_socket_ipv4.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound.cc\n  - test/syscalls/linux/udp_socket_test_cases.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="09b2fca40c61f9ec8d6745f422f6f45b399e8f94",
    test="07ff909e76d8233827e705476ec116fc2cecec2f", 
    golden="07ff909e76d8233827e705476ec116fc2cecec2f",
)
def gvisor_07ff909(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="09b2fca40c61f9ec8d6745f422f6f45b399e8f94",
            test="07ff909e76d8233827e705476ec116fc2cecec2f", 
            golden="07ff909e76d8233827e705476ec116fc2cecec2f",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["benchmarks/tcp/tcp_proxy.go", "pkg/sentry/socket/netstack/stack.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/endpoint_state.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/tcp_sack_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/protocol.go", "runsc/boot/loader.go", "test/syscalls/linux/raw_socket_ipv4.cc", "test/syscalls/linux/socket_ipv4_udp_unbound.cc", "test/syscalls/linux/udp_socket_test_cases.cc"], 
        )
    ])

@problem(
    id="gvisor-96519e2",
    description="""

Task: gvisor-96519e2
Bug: Implement POSIX locks

Files to Modify:
  - pkg/sentry/fsimpl/devpts/BUILD\n  - pkg/sentry/fsimpl/devpts/devpts.go\n  - pkg/sentry/fsimpl/devpts/master.go\n  - pkg/sentry/fsimpl/devpts/slave.go\n  - pkg/sentry/fsimpl/ext/BUILD\n  - pkg/sentry/fsimpl/ext/directory.go\n  - pkg/sentry/fsimpl/ext/inode.go\n  - pkg/sentry/fsimpl/ext/regular_file.go\n  - pkg/sentry/fsimpl/ext/symlink.go\n  - pkg/sentry/fsimpl/gofer/BUILD\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/special_file.go\n  - pkg/sentry/fsimpl/host/BUILD\n  - pkg/sentry/fsimpl/host/host.go\n  - pkg/sentry/fsimpl/host/tty.go\n  - pkg/sentry/fsimpl/kernfs/BUILD\n  - pkg/sentry/fsimpl/kernfs/dynamic_bytes_file.go\n  - pkg/sentry/fsimpl/kernfs/fd_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/inode_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/kernfs_test.go\n  - pkg/sentry/fsimpl/overlay/BUILD\n  - pkg/sentry/fsimpl/overlay/overlay.go\n  - pkg/sentry/fsimpl/pipefs/BUILD\n  - pkg/sentry/fsimpl/pipefs/pipefs.go\n  - pkg/sentry/fsimpl/proc/BUILD\n  - pkg/sentry/fsimpl/proc/subtasks.go\n  - pkg/sentry/fsimpl/proc/task.go\n  - pkg/sentry/fsimpl/proc/task_fds.go\n  - pkg/sentry/fsimpl/proc/task_files.go\n  - pkg/sentry/fsimpl/proc/tasks.go\n  - pkg/sentry/fsimpl/sys/BUILD\n  - pkg/sentry/fsimpl/sys/sys.go\n  - pkg/sentry/fsimpl/tmpfs/BUILD\n  - pkg/sentry/fsimpl/tmpfs/regular_file_test.go\n  - pkg/sentry/fsimpl/tmpfs/tmpfs.go\n  - pkg/sentry/kernel/fd_table.go\n  - pkg/sentry/kernel/pipe/BUILD\n  - pkg/sentry/kernel/pipe/vfs.go\n  - pkg/sentry/socket/hostinet/BUILD\n  - pkg/sentry/socket/hostinet/socket_vfs2.go\n  - pkg/sentry/socket/netlink/BUILD\n  - pkg/sentry/socket/netlink/socket_vfs2.go\n  - pkg/sentry/socket/netstack/BUILD\n  - pkg/sentry/socket/netstack/netstack_vfs2.go\n  - pkg/sentry/socket/unix/BUILD\n  - pkg/sentry/socket/unix/unix_vfs2.go\n  - pkg/sentry/syscalls/linux/vfs2/fd.go\n  - pkg/sentry/vfs/BUILD\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/file_description_impl_util.go\n  - pkg/sentry/vfs/lock.go\n  - pkg/sentry/vfs/lock/BUILD\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/fcntl.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="6d64028c941e5ba96132b255a70b18311e0a5475",
    test="96519e2c9d3fa1f15537c4dfc081a19d8d1ce1a2", 
    golden="96519e2c9d3fa1f15537c4dfc081a19d8d1ce1a2",
)
def gvisor_96519e2(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="6d64028c941e5ba96132b255a70b18311e0a5475",
            test="96519e2c9d3fa1f15537c4dfc081a19d8d1ce1a2", 
            golden="96519e2c9d3fa1f15537c4dfc081a19d8d1ce1a2",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fsimpl/devpts/BUILD", "pkg/sentry/fsimpl/devpts/devpts.go", "pkg/sentry/fsimpl/devpts/master.go", "pkg/sentry/fsimpl/devpts/slave.go", "pkg/sentry/fsimpl/ext/BUILD", "pkg/sentry/fsimpl/ext/directory.go", "pkg/sentry/fsimpl/ext/inode.go", "pkg/sentry/fsimpl/ext/regular_file.go", "pkg/sentry/fsimpl/ext/symlink.go", "pkg/sentry/fsimpl/gofer/BUILD", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/special_file.go", "pkg/sentry/fsimpl/host/BUILD", "pkg/sentry/fsimpl/host/host.go", "pkg/sentry/fsimpl/host/tty.go", "pkg/sentry/fsimpl/kernfs/BUILD", "pkg/sentry/fsimpl/kernfs/dynamic_bytes_file.go", "pkg/sentry/fsimpl/kernfs/fd_impl_util.go", "pkg/sentry/fsimpl/kernfs/inode_impl_util.go", "pkg/sentry/fsimpl/kernfs/kernfs_test.go", "pkg/sentry/fsimpl/overlay/BUILD", "pkg/sentry/fsimpl/overlay/overlay.go", "pkg/sentry/fsimpl/pipefs/BUILD", "pkg/sentry/fsimpl/pipefs/pipefs.go", "pkg/sentry/fsimpl/proc/BUILD", "pkg/sentry/fsimpl/proc/subtasks.go", "pkg/sentry/fsimpl/proc/task.go", "pkg/sentry/fsimpl/proc/task_fds.go", "pkg/sentry/fsimpl/proc/task_files.go", "pkg/sentry/fsimpl/proc/tasks.go", "pkg/sentry/fsimpl/sys/BUILD", "pkg/sentry/fsimpl/sys/sys.go", "pkg/sentry/fsimpl/tmpfs/BUILD", "pkg/sentry/fsimpl/tmpfs/regular_file_test.go", "pkg/sentry/fsimpl/tmpfs/tmpfs.go", "pkg/sentry/kernel/fd_table.go", "pkg/sentry/kernel/pipe/BUILD", "pkg/sentry/kernel/pipe/vfs.go", "pkg/sentry/socket/hostinet/BUILD", "pkg/sentry/socket/hostinet/socket_vfs2.go", "pkg/sentry/socket/netlink/BUILD", "pkg/sentry/socket/netlink/socket_vfs2.go", "pkg/sentry/socket/netstack/BUILD", "pkg/sentry/socket/netstack/netstack_vfs2.go", "pkg/sentry/socket/unix/BUILD", "pkg/sentry/socket/unix/unix_vfs2.go", "pkg/sentry/syscalls/linux/vfs2/fd.go", "pkg/sentry/vfs/BUILD", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/file_description_impl_util.go", "pkg/sentry/vfs/lock.go", "pkg/sentry/vfs/lock/BUILD", "test/syscalls/linux/BUILD", "test/syscalls/linux/fcntl.cc"], 
        )
    ])

@problem(
    id="gvisor-a085e56",
    description="""

Task: gvisor-a085e56
Bug: Add support for SO_REUSEADDR to UDP sockets/endpoints.

Files to Modify:
  - pkg/tcpip/ports/ports.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/transport_demuxer.go\n  - pkg/tcpip/stack/transport_demuxer_test.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/transport/icmp/BUILD\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/forwarder.go\n  - test/syscalls/linux/socket_bind_to_device_sequence.cc\n  - test/syscalls/linux/socket_inet_loopback.cc\n  - test/syscalls/linux/socket_ip_udp_generic.cc\n  - test/syscalls/linux/socket_ip_unbound.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="a87c74bc548b1eebc9a118fcc192d906b9fb2e39",
    test="a085e562d0592bccc99e9e0380706a8025f70d53", 
    golden="a085e562d0592bccc99e9e0380706a8025f70d53",
)
def gvisor_a085e56(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="a87c74bc548b1eebc9a118fcc192d906b9fb2e39",
            test="a085e562d0592bccc99e9e0380706a8025f70d53", 
            golden="a085e562d0592bccc99e9e0380706a8025f70d53",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/ports/ports.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/transport_demuxer.go", "pkg/tcpip/stack/transport_demuxer_test.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/transport/icmp/BUILD", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/forwarder.go", "test/syscalls/linux/socket_bind_to_device_sequence.cc", "test/syscalls/linux/socket_inet_loopback.cc", "test/syscalls/linux/socket_ip_udp_generic.cc", "test/syscalls/linux/socket_ip_unbound.cc", "test/syscalls/linux/socket_ipv4_udp_unbound.cc"], 
        )
    ])

@problem(
    id="gvisor-f766366",
    description="""

Task: gvisor-f766366
Bug: Handle TCP segment split cases as per MSS.

Files to Modify:
  - pkg/tcpip/transport/tcp/snd.go\n  - test/packetimpact/testbench/connections.go\n  - test/packetimpact/testbench/layers.go\n  - test/packetimpact/tests/BUILD\n  - test/packetimpact/tests/fin_wait2_timeout_test.go\n  - test/packetimpact/tests/icmpv6_param_problem_test.go\n  - test/packetimpact/tests/ipv4_id_uniqueness_test.go\n  - test/packetimpact/tests/tcp_close_wait_ack_test.go\n  - test/packetimpact/tests/tcp_cork_mss_test.go\n  - test/packetimpact/tests/tcp_noaccept_close_rst_test.go\n  - test/packetimpact/tests/tcp_outside_the_window_test.go\n  - test/packetimpact/tests/tcp_paws_mechanism_test.go\n  - test/packetimpact/tests/tcp_queue_receive_in_syn_sent_test.go\n  - test/packetimpact/tests/tcp_retransmits_test.go\n  - test/packetimpact/tests/tcp_send_window_sizes_piggyback_test.go\n  - test/packetimpact/tests/tcp_splitseg_mss_test.go\n  - test/packetimpact/tests/tcp_synrcvd_reset_test.go\n  - test/packetimpact/tests/tcp_user_timeout_test.go\n  - test/packetimpact/tests/tcp_window_shrink_test.go\n  - test/packetimpact/tests/tcp_zero_window_probe_retransmit_test.go\n  - test/packetimpact/tests/tcp_zero_window_probe_test.go\n  - test/packetimpact/tests/tcp_zero_window_probe_usertimeout_test.go\n  - test/packetimpact/tests/udp_icmp_error_propagation_test.go\n  - test/packetimpact/tests/udp_recv_multicast_test.go\n  - test/packetimpact/tests/udp_send_recv_dgram_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="d61e88e342d74d306a654b85d5ed791078f96f0a",
    test="f7663660917a5b2e250513d7c8cc98ff379ca46f", 
    golden="f7663660917a5b2e250513d7c8cc98ff379ca46f",
)
def gvisor_f766366(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="d61e88e342d74d306a654b85d5ed791078f96f0a",
            test="f7663660917a5b2e250513d7c8cc98ff379ca46f", 
            golden="f7663660917a5b2e250513d7c8cc98ff379ca46f",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/transport/tcp/snd.go", "test/packetimpact/testbench/connections.go", "test/packetimpact/testbench/layers.go", "test/packetimpact/tests/BUILD", "test/packetimpact/tests/fin_wait2_timeout_test.go", "test/packetimpact/tests/icmpv6_param_problem_test.go", "test/packetimpact/tests/ipv4_id_uniqueness_test.go", "test/packetimpact/tests/tcp_close_wait_ack_test.go", "test/packetimpact/tests/tcp_cork_mss_test.go", "test/packetimpact/tests/tcp_noaccept_close_rst_test.go", "test/packetimpact/tests/tcp_outside_the_window_test.go", "test/packetimpact/tests/tcp_paws_mechanism_test.go", "test/packetimpact/tests/tcp_queue_receive_in_syn_sent_test.go", "test/packetimpact/tests/tcp_retransmits_test.go", "test/packetimpact/tests/tcp_send_window_sizes_piggyback_test.go", "test/packetimpact/tests/tcp_splitseg_mss_test.go", "test/packetimpact/tests/tcp_synrcvd_reset_test.go", "test/packetimpact/tests/tcp_user_timeout_test.go", "test/packetimpact/tests/tcp_window_shrink_test.go", "test/packetimpact/tests/tcp_zero_window_probe_retransmit_test.go", "test/packetimpact/tests/tcp_zero_window_probe_test.go", "test/packetimpact/tests/tcp_zero_window_probe_usertimeout_test.go", "test/packetimpact/tests/udp_icmp_error_propagation_test.go", "test/packetimpact/tests/udp_recv_multicast_test.go", "test/packetimpact/tests/udp_send_recv_dgram_test.go"], 
        )
    ])

@problem(
    id="gvisor-279f1eb",
    description="""

Task: gvisor-279f1eb
Bug: Fix runsc syscall documentation generation.

Files to Modify:
  - pkg/sentry/kernel/syscalls.go\n  - pkg/sentry/syscalls/linux/BUILD\n  - pkg/sentry/syscalls/linux/linux64.go\n  - pkg/sentry/syscalls/linux/linux64_amd64.go\n  - pkg/sentry/syscalls/linux/linux64_arm64.go\n  - pkg/sentry/syscalls/linux/vfs2/BUILD\n  - pkg/sentry/syscalls/linux/vfs2/linux64.go\n  - pkg/sentry/syscalls/linux/vfs2/linux64_override_amd64.go\n  - pkg/sentry/syscalls/linux/vfs2/linux64_override_arm64.go\n  - pkg/sentry/syscalls/linux/vfs2/vfs2.go\n  - runsc/boot/BUILD\n  - runsc/boot/loader.go\n  - runsc/boot/loader_amd64.go\n  - runsc/boot/loader_arm64.go\n  - runsc/boot/loader_test.go\n  - runsc/cmd/syscalls.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="b08222cf3a80a57e77ac4af7a410f188ba01e0f4",
    test="279f1eb7abb28966ef633fa61418bffad4a716b0", 
    golden="279f1eb7abb28966ef633fa61418bffad4a716b0",
)
def gvisor_279f1eb(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="b08222cf3a80a57e77ac4af7a410f188ba01e0f4",
            test="279f1eb7abb28966ef633fa61418bffad4a716b0", 
            golden="279f1eb7abb28966ef633fa61418bffad4a716b0",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/kernel/syscalls.go", "pkg/sentry/syscalls/linux/BUILD", "pkg/sentry/syscalls/linux/linux64.go", "pkg/sentry/syscalls/linux/linux64_amd64.go", "pkg/sentry/syscalls/linux/linux64_arm64.go", "pkg/sentry/syscalls/linux/vfs2/BUILD", "pkg/sentry/syscalls/linux/vfs2/linux64.go", "pkg/sentry/syscalls/linux/vfs2/linux64_override_amd64.go", "pkg/sentry/syscalls/linux/vfs2/linux64_override_arm64.go", "pkg/sentry/syscalls/linux/vfs2/vfs2.go", "runsc/boot/BUILD", "runsc/boot/loader.go", "runsc/boot/loader_amd64.go", "runsc/boot/loader_arm64.go", "runsc/boot/loader_test.go", "runsc/cmd/syscalls.go"], 
        )
    ])

@problem(
    id="gvisor-9b5e305",
    description="""

Task: gvisor-9b5e305
Bug: Remove filesystem structure from vfs.Dentry.

Files to Modify:
  - pkg/sentry/fsimpl/ext/BUILD\n  - pkg/sentry/fsimpl/ext/dentry.go\n  - pkg/sentry/fsimpl/ext/directory.go\n  - pkg/sentry/fsimpl/ext/filesystem.go\n  - pkg/sentry/fsimpl/ext/inode.go\n  - pkg/sentry/fsimpl/gofer/BUILD\n  - pkg/sentry/fsimpl/gofer/directory.go\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/gofer_test.go\n  - pkg/sentry/fsimpl/kernfs/BUILD\n  - pkg/sentry/fsimpl/kernfs/fd_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/kernfs/inode_impl_util.go\n  - pkg/sentry/fsimpl/kernfs/kernfs.go\n  - pkg/sentry/fsimpl/proc/tasks_test.go\n  - pkg/sentry/fsimpl/tmpfs/BUILD\n  - pkg/sentry/fsimpl/tmpfs/benchmark_test.go\n  - pkg/sentry/fsimpl/tmpfs/directory.go\n  - pkg/sentry/fsimpl/tmpfs/filesystem.go\n  - pkg/sentry/fsimpl/tmpfs/stat_test.go\n  - pkg/sentry/fsimpl/tmpfs/tmpfs.go\n  - pkg/sentry/vfs/dentry.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/filesystem.go\n  - pkg/sentry/vfs/filesystem_impl_util.go\n  - pkg/sentry/vfs/genericfstree/BUILD\n  - pkg/sentry/vfs/genericfstree/genericfstree.go\n  - pkg/sentry/vfs/mount.go\n  - pkg/sentry/vfs/pathname.go\n  - pkg/sentry/vfs/resolving_path.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="639c8dd80870133f61465588e717b725417a0c41",
    test="9b5e305e05ef3ad51778981062d6152cea1cd4fb", 
    golden="9b5e305e05ef3ad51778981062d6152cea1cd4fb",
)
def gvisor_9b5e305(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="639c8dd80870133f61465588e717b725417a0c41",
            test="9b5e305e05ef3ad51778981062d6152cea1cd4fb", 
            golden="9b5e305e05ef3ad51778981062d6152cea1cd4fb",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fsimpl/ext/BUILD", "pkg/sentry/fsimpl/ext/dentry.go", "pkg/sentry/fsimpl/ext/directory.go", "pkg/sentry/fsimpl/ext/filesystem.go", "pkg/sentry/fsimpl/ext/inode.go", "pkg/sentry/fsimpl/gofer/BUILD", "pkg/sentry/fsimpl/gofer/directory.go", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/gofer_test.go", "pkg/sentry/fsimpl/kernfs/BUILD", "pkg/sentry/fsimpl/kernfs/fd_impl_util.go", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/kernfs/inode_impl_util.go", "pkg/sentry/fsimpl/kernfs/kernfs.go", "pkg/sentry/fsimpl/proc/tasks_test.go", "pkg/sentry/fsimpl/tmpfs/BUILD", "pkg/sentry/fsimpl/tmpfs/benchmark_test.go", "pkg/sentry/fsimpl/tmpfs/directory.go", "pkg/sentry/fsimpl/tmpfs/filesystem.go", "pkg/sentry/fsimpl/tmpfs/stat_test.go", "pkg/sentry/fsimpl/tmpfs/tmpfs.go", "pkg/sentry/vfs/dentry.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/filesystem.go", "pkg/sentry/vfs/filesystem_impl_util.go", "pkg/sentry/vfs/genericfstree/BUILD", "pkg/sentry/vfs/genericfstree/genericfstree.go", "pkg/sentry/vfs/mount.go", "pkg/sentry/vfs/pathname.go", "pkg/sentry/vfs/resolving_path.go"], 
        )
    ])

@problem(
    id="gvisor-09ddb5a",
    description="""

Task: gvisor-09ddb5a
Bug: Port extended attributes to VFS2.

Files to Modify:
  - pkg/sentry/fsimpl/ext/filesystem.go\n  - pkg/sentry/fsimpl/gofer/filesystem.go\n  - pkg/sentry/fsimpl/gofer/gofer.go\n  - pkg/sentry/fsimpl/gofer/p9file.go\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/tmpfs/BUILD\n  - pkg/sentry/fsimpl/tmpfs/filesystem.go\n  - pkg/sentry/fsimpl/tmpfs/tmpfs.go\n  - pkg/sentry/syscalls/linux/vfs2/xattr.go\n  - pkg/sentry/vfs/anonfs.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/file_description_impl_util.go\n  - pkg/sentry/vfs/filesystem.go\n  - pkg/sentry/vfs/memxattr/BUILD\n  - pkg/sentry/vfs/memxattr/xattr.go\n  - pkg/sentry/vfs/options.go\n  - pkg/sentry/vfs/vfs.go\n  - test/syscalls/linux/xattr.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="96f914295920404e7c5c97553771e09b31f6900a",
    test="09ddb5a4262c39744643b612109dd12dcce176a8", 
    golden="09ddb5a4262c39744643b612109dd12dcce176a8",
)
def gvisor_09ddb5a(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="96f914295920404e7c5c97553771e09b31f6900a",
            test="09ddb5a4262c39744643b612109dd12dcce176a8", 
            golden="09ddb5a4262c39744643b612109dd12dcce176a8",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fsimpl/ext/filesystem.go", "pkg/sentry/fsimpl/gofer/filesystem.go", "pkg/sentry/fsimpl/gofer/gofer.go", "pkg/sentry/fsimpl/gofer/p9file.go", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/tmpfs/BUILD", "pkg/sentry/fsimpl/tmpfs/filesystem.go", "pkg/sentry/fsimpl/tmpfs/tmpfs.go", "pkg/sentry/syscalls/linux/vfs2/xattr.go", "pkg/sentry/vfs/anonfs.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/file_description_impl_util.go", "pkg/sentry/vfs/filesystem.go", "pkg/sentry/vfs/memxattr/BUILD", "pkg/sentry/vfs/memxattr/xattr.go", "pkg/sentry/vfs/options.go", "pkg/sentry/vfs/vfs.go", "test/syscalls/linux/xattr.cc"], 
        )
    ])

@problem(
    id="gvisor-928a7c6",
    description="""

Task: gvisor-928a7c6
Bug: Fix all printf formatting errors.

Files to Modify:
  - pkg/eventchannel/event_test.go\n  - pkg/segment/test/segment_test.go\n  - pkg/sentry/fs/fdpipe/pipe_test.go\n  - pkg/sentry/fsimpl/tmpfs/stat_test.go\n  - pkg/tcpip/header/eth_test.go\n  - pkg/tcpip/header/ndp_test.go\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/stack/ndp_test.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/tcpip_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - runsc/container/test_app/test_app.go\n  - test/root/cgroup_test.go\n  - test/runtimes/blacklist_test.go\n  - test/runtimes/runner.go\n  - tools/nogo.json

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="94b793262d3c54b4c32fed83d2bd121069680d15",
    test="928a7c60b8f02811e9c0fcbed0077efd55471cc4", 
    golden="928a7c60b8f02811e9c0fcbed0077efd55471cc4",
)
def gvisor_928a7c6(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="94b793262d3c54b4c32fed83d2bd121069680d15",
            test="928a7c60b8f02811e9c0fcbed0077efd55471cc4", 
            golden="928a7c60b8f02811e9c0fcbed0077efd55471cc4",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/eventchannel/event_test.go", "pkg/segment/test/segment_test.go", "pkg/sentry/fs/fdpipe/pipe_test.go", "pkg/sentry/fsimpl/tmpfs/stat_test.go", "pkg/tcpip/header/eth_test.go", "pkg/tcpip/header/ndp_test.go", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/stack/ndp_test.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/tcpip_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/udp/udp_test.go", "runsc/container/test_app/test_app.go", "test/root/cgroup_test.go", "test/runtimes/blacklist_test.go", "test/runtimes/runner.go", "tools/nogo.json"], 
        )
    ])

@problem(
    id="gvisor-94b7932",
    description="""

Task: gvisor-94b7932
Bug: Fix all copy locks violations.

Files to Modify:
  - pkg/log/glog.go\n  - pkg/log/json.go\n  - pkg/log/json_k8s.go\n  - pkg/log/log.go\n  - pkg/log/log_test.go\n  - pkg/sentry/contexttest/contexttest.go\n  - pkg/sentry/fs/host/socket_test.go\n  - pkg/sentry/fs/proc/sys_net.go\n  - pkg/sentry/kernel/syscalls.go\n  - pkg/sentry/kernel/syscalls_state.go\n  - pkg/sentry/kernel/task_context.go\n  - pkg/sentry/kernel/time/time.go\n  - pkg/state/state.go\n  - runsc/boot/compat.go\n  - runsc/main.go\n  - tools/go_stateify/main.go\n  - tools/nogo.json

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="71c7e24e5cb8641f4cb98b5fc848ae2033b29eac",
    test="94b793262d3c54b4c32fed83d2bd121069680d15", 
    golden="94b793262d3c54b4c32fed83d2bd121069680d15",
)
def gvisor_94b7932(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="71c7e24e5cb8641f4cb98b5fc848ae2033b29eac",
            test="94b793262d3c54b4c32fed83d2bd121069680d15", 
            golden="94b793262d3c54b4c32fed83d2bd121069680d15",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/log/glog.go", "pkg/log/json.go", "pkg/log/json_k8s.go", "pkg/log/log.go", "pkg/log/log_test.go", "pkg/sentry/contexttest/contexttest.go", "pkg/sentry/fs/host/socket_test.go", "pkg/sentry/fs/proc/sys_net.go", "pkg/sentry/kernel/syscalls.go", "pkg/sentry/kernel/syscalls_state.go", "pkg/sentry/kernel/task_context.go", "pkg/sentry/kernel/time/time.go", "pkg/state/state.go", "runsc/boot/compat.go", "runsc/main.go", "tools/go_stateify/main.go", "tools/nogo.json"], 
        )
    ])

@problem(
    id="gvisor-c37b196",
    description="""

Task: gvisor-c37b196
Bug: Add support for tearing down protocol dispatchers and TIME_WAIT endpoints.

Files to Modify:
  - pkg/tcpip/adapters/gonet/gonet_test.go\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_demuxer.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/icmp/protocol.go\n  - pkg/tcpip/transport/packet/endpoint.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/dispatcher.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/protocol.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="b8f56c79be40d9c75f4e2f279c9d821d1c1c3569",
    test="c37b196455e8b3816298e3eea98e4ee2dab8d368", 
    golden="c37b196455e8b3816298e3eea98e4ee2dab8d368",
)
def gvisor_c37b196(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="b8f56c79be40d9c75f4e2f279c9d821d1c1c3569",
            test="c37b196455e8b3816298e3eea98e4ee2dab8d368", 
            golden="c37b196455e8b3816298e3eea98e4ee2dab8d368",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/adapters/gonet/gonet_test.go", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_demuxer.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/icmp/protocol.go", "pkg/tcpip/transport/packet/endpoint.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/dispatcher.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/protocol.go"], 
        )
    ])

@problem(
    id="gvisor-4a73bae",
    description="""

Task: gvisor-4a73bae
Bug: Initial network namespace support.

Files to Modify:
  - pkg/sentry/fs/proc/net.go\n  - pkg/sentry/fs/proc/sys_net.go\n  - pkg/sentry/fsimpl/proc/tasks_net.go\n  - pkg/sentry/fsimpl/proc/tasks_sys.go\n  - pkg/sentry/fsimpl/testutil/kernel.go\n  - pkg/sentry/inet/BUILD\n  - pkg/sentry/inet/namespace.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/kernel/task_clone.go\n  - pkg/sentry/kernel/task_net.go\n  - pkg/sentry/kernel/task_start.go\n  - pkg/tcpip/time_unsafe.go\n  - runsc/boot/BUILD\n  - runsc/boot/controller.go\n  - runsc/boot/loader.go\n  - runsc/boot/network.go\n  - runsc/boot/pprof/BUILD\n  - runsc/boot/pprof/pprof.go\n  - runsc/sandbox/network.go\n  - test/syscalls/BUILD\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/network_namespace.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="67b615b86f2aa1d4ded3dcf2eb8aca4e7fec57a0",
    test="4a73bae269ae9f52a962ae3b08a17ccaacf7ba80", 
    golden="4a73bae269ae9f52a962ae3b08a17ccaacf7ba80",
)
def gvisor_4a73bae(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="67b615b86f2aa1d4ded3dcf2eb8aca4e7fec57a0",
            test="4a73bae269ae9f52a962ae3b08a17ccaacf7ba80", 
            golden="4a73bae269ae9f52a962ae3b08a17ccaacf7ba80",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fs/proc/net.go", "pkg/sentry/fs/proc/sys_net.go", "pkg/sentry/fsimpl/proc/tasks_net.go", "pkg/sentry/fsimpl/proc/tasks_sys.go", "pkg/sentry/fsimpl/testutil/kernel.go", "pkg/sentry/inet/BUILD", "pkg/sentry/inet/namespace.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/task.go", "pkg/sentry/kernel/task_clone.go", "pkg/sentry/kernel/task_net.go", "pkg/sentry/kernel/task_start.go", "pkg/tcpip/time_unsafe.go", "runsc/boot/BUILD", "runsc/boot/controller.go", "runsc/boot/loader.go", "runsc/boot/network.go", "runsc/boot/pprof/BUILD", "runsc/boot/pprof/pprof.go", "runsc/sandbox/network.go", "test/syscalls/BUILD", "test/syscalls/linux/BUILD", "test/syscalls/linux/network_namespace.cc"], 
        )
    ])

@problem(
    id="gvisor-f45df75",
    description="""

Task: gvisor-f45df75
Bug: Clean up vfs.FilesystemImpl methods that operate on parent directories.

Files to Modify:
  - pkg/fspath/BUILD\n  - pkg/fspath/fspath.go\n  - pkg/fspath/fspath_test.go\n  - pkg/sentry/fsimpl/ext/BUILD\n  - pkg/sentry/fsimpl/ext/benchmark/BUILD\n  - pkg/sentry/fsimpl/ext/benchmark/benchmark_test.go\n  - pkg/sentry/fsimpl/ext/ext_test.go\n  - pkg/sentry/fsimpl/ext/filesystem.go\n  - pkg/sentry/fsimpl/kernfs/BUILD\n  - pkg/sentry/fsimpl/kernfs/filesystem.go\n  - pkg/sentry/fsimpl/kernfs/kernfs_test.go\n  - pkg/sentry/fsimpl/memfs/BUILD\n  - pkg/sentry/fsimpl/memfs/benchmark_test.go\n  - pkg/sentry/fsimpl/memfs/filesystem.go\n  - pkg/sentry/fsimpl/memfs/memfs.go\n  - pkg/sentry/fsimpl/memfs/pipe_test.go\n  - pkg/sentry/vfs/dentry.go\n  - pkg/sentry/vfs/file_description.go\n  - pkg/sentry/vfs/filesystem.go\n  - pkg/sentry/vfs/options.go\n  - pkg/sentry/vfs/resolving_path.go\n  - pkg/sentry/vfs/testutil.go\n  - pkg/sentry/vfs/vfs.go\n  - pkg/syserror/syserror.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="e548ce18051398fb3fe379326080411f59fda379",
    test="f45df7505b0e7baf48a37f7c625f05051d144738", 
    golden="f45df7505b0e7baf48a37f7c625f05051d144738",
)
def gvisor_f45df75(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="e548ce18051398fb3fe379326080411f59fda379",
            test="f45df7505b0e7baf48a37f7c625f05051d144738", 
            golden="f45df7505b0e7baf48a37f7c625f05051d144738",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/fspath/BUILD", "pkg/fspath/fspath.go", "pkg/fspath/fspath_test.go", "pkg/sentry/fsimpl/ext/BUILD", "pkg/sentry/fsimpl/ext/benchmark/BUILD", "pkg/sentry/fsimpl/ext/benchmark/benchmark_test.go", "pkg/sentry/fsimpl/ext/ext_test.go", "pkg/sentry/fsimpl/ext/filesystem.go", "pkg/sentry/fsimpl/kernfs/BUILD", "pkg/sentry/fsimpl/kernfs/filesystem.go", "pkg/sentry/fsimpl/kernfs/kernfs_test.go", "pkg/sentry/fsimpl/memfs/BUILD", "pkg/sentry/fsimpl/memfs/benchmark_test.go", "pkg/sentry/fsimpl/memfs/filesystem.go", "pkg/sentry/fsimpl/memfs/memfs.go", "pkg/sentry/fsimpl/memfs/pipe_test.go", "pkg/sentry/vfs/dentry.go", "pkg/sentry/vfs/file_description.go", "pkg/sentry/vfs/filesystem.go", "pkg/sentry/vfs/options.go", "pkg/sentry/vfs/resolving_path.go", "pkg/sentry/vfs/testutil.go", "pkg/sentry/vfs/vfs.go", "pkg/syserror/syserror.go"], 
        )
    ])

@problem(
    id="gvisor-66ebb65",
    description="""

Task: gvisor-66ebb65
Bug: Add support for TIME_WAIT timeout.

Files to Modify:
  - pkg/sentry/socket/netstack/netstack.go\n  - pkg/tcpip/adapters/gonet/gonet_test.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/transport_demuxer.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/tcp/BUILD\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/endpoint_state.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/rcv.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - test/syscalls/BUILD\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/socket_inet_loopback.cc\n  - test/syscalls/linux/socket_ip_tcp_generic.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="2326224a9652201938df2881be055ab352672587",
    test="66ebb6575f929a389d3c929977ed5e31d706fcfe", 
    golden="66ebb6575f929a389d3c929977ed5e31d706fcfe",
)
def gvisor_66ebb65(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="2326224a9652201938df2881be055ab352672587",
            test="66ebb6575f929a389d3c929977ed5e31d706fcfe", 
            golden="66ebb6575f929a389d3c929977ed5e31d706fcfe",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/socket/netstack/netstack.go", "pkg/tcpip/adapters/gonet/gonet_test.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/transport_demuxer.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/tcp/BUILD", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/endpoint_state.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/rcv.go", "pkg/tcpip/transport/tcp/tcp_test.go", "test/syscalls/BUILD", "test/syscalls/linux/BUILD", "test/syscalls/linux/socket_inet_loopback.cc", "test/syscalls/linux/socket_ip_tcp_generic.cc"], 
        )
    ])

@problem(
    id="gvisor-3789c34",
    description="""

Task: gvisor-3789c34
Bug: Make UDP traceroute work.

Files to Modify:
  - pkg/tcpip/checker/checker.go\n  - pkg/tcpip/header/icmpv4.go\n  - pkg/tcpip/header/icmpv6.go\n  - pkg/tcpip/header/ipv4.go\n  - pkg/tcpip/header/ipv6.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/icmp_rate_limit.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/icmp/protocol.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/udp/protocol.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="eb94066ef26fc95d6b645124642b4f1248ad5e11",
    test="3789c34b22e7a7466149bfbeedf05bf49188130c", 
    golden="3789c34b22e7a7466149bfbeedf05bf49188130c",
)
def gvisor_3789c34(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="eb94066ef26fc95d6b645124642b4f1248ad5e11",
            test="3789c34b22e7a7466149bfbeedf05bf49188130c", 
            golden="3789c34b22e7a7466149bfbeedf05bf49188130c",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/tcpip/checker/checker.go", "pkg/tcpip/header/icmpv4.go", "pkg/tcpip/header/icmpv6.go", "pkg/tcpip/header/ipv4.go", "pkg/tcpip/header/ipv6.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/icmp_rate_limit.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/icmp/protocol.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/udp/protocol.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-1c9781a",
    description="""

Task: gvisor-1c9781a
Bug: ext: vfs.FileDescriptionImpl and vfs.FilesystemImpl implementations.

Files to Modify:
  - pkg/sentry/fs/attr.go\n  - pkg/sentry/fs/ext/BUILD\n  - pkg/sentry/fs/ext/README.md\n  - pkg/sentry/fs/ext/block_map_file.go\n  - pkg/sentry/fs/ext/dentry.go\n  - pkg/sentry/fs/ext/directory.go\n  - pkg/sentry/fs/ext/disklayout/dirent.go\n  - pkg/sentry/fs/ext/disklayout/dirent_test.go\n  - pkg/sentry/fs/ext/disklayout/superblock.go\n  - pkg/sentry/fs/ext/ext.go\n  - pkg/sentry/fs/ext/ext_test.go\n  - pkg/sentry/fs/ext/extent_file.go\n  - pkg/sentry/fs/ext/file_description.go\n  - pkg/sentry/fs/ext/filesystem.go\n  - pkg/sentry/fs/ext/inline_file.go\n  - pkg/sentry/fs/ext/inode.go\n  - pkg/sentry/fs/ext/named_pipe.go\n  - pkg/sentry/fs/ext/regular_file.go\n  - pkg/sentry/fs/ext/symlink.go\n  - pkg/sentry/safemem/io.go\n  - pkg/sentry/syscalls/linux/sys_getdents.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="79cc4397fd99fbdd5c74ac5bb7804a463d7981d8",
    test="1c9781a4edce5fa9688f868149a2506f2ec5fa86", 
    golden="1c9781a4edce5fa9688f868149a2506f2ec5fa86",
)
def gvisor_1c9781a(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="79cc4397fd99fbdd5c74ac5bb7804a463d7981d8",
            test="1c9781a4edce5fa9688f868149a2506f2ec5fa86", 
            golden="1c9781a4edce5fa9688f868149a2506f2ec5fa86",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fs/attr.go", "pkg/sentry/fs/ext/BUILD", "pkg/sentry/fs/ext/README.md", "pkg/sentry/fs/ext/block_map_file.go", "pkg/sentry/fs/ext/dentry.go", "pkg/sentry/fs/ext/directory.go", "pkg/sentry/fs/ext/disklayout/dirent.go", "pkg/sentry/fs/ext/disklayout/dirent_test.go", "pkg/sentry/fs/ext/disklayout/superblock.go", "pkg/sentry/fs/ext/ext.go", "pkg/sentry/fs/ext/ext_test.go", "pkg/sentry/fs/ext/extent_file.go", "pkg/sentry/fs/ext/file_description.go", "pkg/sentry/fs/ext/filesystem.go", "pkg/sentry/fs/ext/inline_file.go", "pkg/sentry/fs/ext/inode.go", "pkg/sentry/fs/ext/named_pipe.go", "pkg/sentry/fs/ext/regular_file.go", "pkg/sentry/fs/ext/symlink.go", "pkg/sentry/safemem/io.go", "pkg/sentry/syscalls/linux/sys_getdents.go"], 
        )
    ])

@problem(
    id="gvisor-753da96",
    description="""

Task: gvisor-753da96
Bug: Remove map from fd_map, change to fd_table.

Files to Modify:
  - pkg/refs/refcounter.go\n  - pkg/sentry/control/BUILD\n  - pkg/sentry/control/proc.go\n  - pkg/sentry/fs/README.md\n  - pkg/sentry/fs/g3doc/inotify.md\n  - pkg/sentry/fs/proc/BUILD\n  - pkg/sentry/fs/proc/fds.go\n  - pkg/sentry/fs/proc/task.go\n  - pkg/sentry/kernel/BUILD\n  - pkg/sentry/kernel/epoll/BUILD\n  - pkg/sentry/kernel/epoll/epoll.go\n  - pkg/sentry/kernel/fd_map.go\n  - pkg/sentry/kernel/fd_map_test.go\n  - pkg/sentry/kernel/fd_table.go\n  - pkg/sentry/kernel/fd_table_test.go\n  - pkg/sentry/kernel/fd_table_unsafe.go\n  - pkg/sentry/kernel/kdefs/BUILD\n  - pkg/sentry/kernel/kdefs/kdefs.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/kernel/task_clone.go\n  - pkg/sentry/kernel/task_exec.go\n  - pkg/sentry/kernel/task_exit.go\n  - pkg/sentry/kernel/task_log.go\n  - pkg/sentry/kernel/task_start.go\n  - pkg/sentry/loader/loader.go\n  - pkg/sentry/socket/BUILD\n  - pkg/sentry/socket/control/BUILD\n  - pkg/sentry/socket/control/control.go\n  - pkg/sentry/socket/epsocket/BUILD\n  - pkg/sentry/socket/epsocket/epsocket.go\n  - pkg/sentry/socket/hostinet/BUILD\n  - pkg/sentry/socket/hostinet/socket.go\n  - pkg/sentry/socket/netlink/BUILD\n  - pkg/sentry/socket/netlink/socket.go\n  - pkg/sentry/socket/rpcinet/BUILD\n  - pkg/sentry/socket/rpcinet/socket.go\n  - pkg/sentry/socket/socket.go\n  - pkg/sentry/socket/unix/BUILD\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/strace/BUILD\n  - pkg/sentry/strace/poll.go\n  - pkg/sentry/strace/strace.go\n  - pkg/sentry/syscalls/BUILD\n  - pkg/sentry/syscalls/epoll.go\n  - pkg/sentry/syscalls/linux/BUILD\n  - pkg/sentry/syscalls/linux/sys_aio.go\n  - pkg/sentry/syscalls/linux/sys_epoll.go\n  - pkg/sentry/syscalls/linux/sys_eventfd.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - pkg/sentry/syscalls/linux/sys_getdents.go\n  - pkg/sentry/syscalls/linux/sys_inotify.go\n  - pkg/sentry/syscalls/linux/sys_lseek.go\n  - pkg/sentry/syscalls/linux/sys_mmap.go\n  - pkg/sentry/syscalls/linux/sys_pipe.go\n  - pkg/sentry/syscalls/linux/sys_poll.go\n  - pkg/sentry/syscalls/linux/sys_prctl.go\n  - pkg/sentry/syscalls/linux/sys_read.go\n  - pkg/sentry/syscalls/linux/sys_socket.go\n  - pkg/sentry/syscalls/linux/sys_splice.go\n  - pkg/sentry/syscalls/linux/sys_stat.go\n  - pkg/sentry/syscalls/linux/sys_sync.go\n  - pkg/sentry/syscalls/linux/sys_timerfd.go\n  - pkg/sentry/syscalls/linux/sys_write.go\n  - runsc/boot/BUILD\n  - runsc/boot/fds.go\n  - runsc/boot/fs.go\n  - runsc/boot/loader.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="3f14caeb999f5b93699c46925cbeeee61ec74a86",
    test="753da9604efc74dced3055bb2f5c6bef2d98fe6c", 
    golden="753da9604efc74dced3055bb2f5c6bef2d98fe6c",
)
def gvisor_753da96(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="3f14caeb999f5b93699c46925cbeeee61ec74a86",
            test="753da9604efc74dced3055bb2f5c6bef2d98fe6c", 
            golden="753da9604efc74dced3055bb2f5c6bef2d98fe6c",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/refs/refcounter.go", "pkg/sentry/control/BUILD", "pkg/sentry/control/proc.go", "pkg/sentry/fs/README.md", "pkg/sentry/fs/g3doc/inotify.md", "pkg/sentry/fs/proc/BUILD", "pkg/sentry/fs/proc/fds.go", "pkg/sentry/fs/proc/task.go", "pkg/sentry/kernel/BUILD", "pkg/sentry/kernel/epoll/BUILD", "pkg/sentry/kernel/epoll/epoll.go", "pkg/sentry/kernel/fd_map.go", "pkg/sentry/kernel/fd_map_test.go", "pkg/sentry/kernel/fd_table.go", "pkg/sentry/kernel/fd_table_test.go", "pkg/sentry/kernel/fd_table_unsafe.go", "pkg/sentry/kernel/kdefs/BUILD", "pkg/sentry/kernel/kdefs/kdefs.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/task.go", "pkg/sentry/kernel/task_clone.go", "pkg/sentry/kernel/task_exec.go", "pkg/sentry/kernel/task_exit.go", "pkg/sentry/kernel/task_log.go", "pkg/sentry/kernel/task_start.go", "pkg/sentry/loader/loader.go", "pkg/sentry/socket/BUILD", "pkg/sentry/socket/control/BUILD", "pkg/sentry/socket/control/control.go", "pkg/sentry/socket/epsocket/BUILD", "pkg/sentry/socket/epsocket/epsocket.go", "pkg/sentry/socket/hostinet/BUILD", "pkg/sentry/socket/hostinet/socket.go", "pkg/sentry/socket/netlink/BUILD", "pkg/sentry/socket/netlink/socket.go", "pkg/sentry/socket/rpcinet/BUILD", "pkg/sentry/socket/rpcinet/socket.go", "pkg/sentry/socket/socket.go", "pkg/sentry/socket/unix/BUILD", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/strace/BUILD", "pkg/sentry/strace/poll.go", "pkg/sentry/strace/strace.go", "pkg/sentry/syscalls/BUILD", "pkg/sentry/syscalls/epoll.go", "pkg/sentry/syscalls/linux/BUILD", "pkg/sentry/syscalls/linux/sys_aio.go", "pkg/sentry/syscalls/linux/sys_epoll.go", "pkg/sentry/syscalls/linux/sys_eventfd.go", "pkg/sentry/syscalls/linux/sys_file.go", "pkg/sentry/syscalls/linux/sys_getdents.go", "pkg/sentry/syscalls/linux/sys_inotify.go", "pkg/sentry/syscalls/linux/sys_lseek.go", "pkg/sentry/syscalls/linux/sys_mmap.go", "pkg/sentry/syscalls/linux/sys_pipe.go", "pkg/sentry/syscalls/linux/sys_poll.go", "pkg/sentry/syscalls/linux/sys_prctl.go", "pkg/sentry/syscalls/linux/sys_read.go", "pkg/sentry/syscalls/linux/sys_socket.go", "pkg/sentry/syscalls/linux/sys_splice.go", "pkg/sentry/syscalls/linux/sys_stat.go", "pkg/sentry/syscalls/linux/sys_sync.go", "pkg/sentry/syscalls/linux/sys_timerfd.go", "pkg/sentry/syscalls/linux/sys_write.go", "runsc/boot/BUILD", "runsc/boot/fds.go", "runsc/boot/fs.go", "runsc/boot/loader.go"], 
        )
    ])

@problem(
    id="gvisor-b290759",
    description="""

Task: gvisor-b290759
Bug: Complete pipe support on overlayfs

Files to Modify:
  - pkg/sentry/fs/ashmem/area.go\n  - pkg/sentry/fs/binder/binder.go\n  - pkg/sentry/fs/file_operations.go\n  - pkg/sentry/fs/file_overlay.go\n  - pkg/sentry/fs/fsutil/file.go\n  - pkg/sentry/fs/host/tty.go\n  - pkg/sentry/fs/inotify.go\n  - pkg/sentry/fs/tty/master.go\n  - pkg/sentry/fs/tty/slave.go\n  - pkg/sentry/kernel/pipe/pipe.go\n  - pkg/sentry/kernel/pipe/reader_writer.go\n  - pkg/sentry/socket/epsocket/epsocket.go\n  - pkg/sentry/socket/hostinet/socket_unsafe.go\n  - pkg/sentry/socket/netlink/socket.go\n  - pkg/sentry/socket/rpcinet/socket.go\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - test/syscalls/BUILD\n  - test/syscalls/linux/pipe.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="5b41ba5d0eca266790dba5f5dd095010e3944726",
    test="b2907595e5e974d2b011ea011033aa06d796e090", 
    golden="b2907595e5e974d2b011ea011033aa06d796e090",
)
def gvisor_b290759(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="5b41ba5d0eca266790dba5f5dd095010e3944726",
            test="b2907595e5e974d2b011ea011033aa06d796e090", 
            golden="b2907595e5e974d2b011ea011033aa06d796e090",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fs/ashmem/area.go", "pkg/sentry/fs/binder/binder.go", "pkg/sentry/fs/file_operations.go", "pkg/sentry/fs/file_overlay.go", "pkg/sentry/fs/fsutil/file.go", "pkg/sentry/fs/host/tty.go", "pkg/sentry/fs/inotify.go", "pkg/sentry/fs/tty/master.go", "pkg/sentry/fs/tty/slave.go", "pkg/sentry/kernel/pipe/pipe.go", "pkg/sentry/kernel/pipe/reader_writer.go", "pkg/sentry/socket/epsocket/epsocket.go", "pkg/sentry/socket/hostinet/socket_unsafe.go", "pkg/sentry/socket/netlink/socket.go", "pkg/sentry/socket/rpcinet/socket.go", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/syscalls/linux/sys_file.go", "test/syscalls/BUILD", "test/syscalls/linux/pipe.cc"], 
        )
    ])

@problem(
    id="gvisor-5b41ba5",
    description="""

Task: gvisor-5b41ba5
Bug: Fix various spelling issues in the documentation

Files to Modify:
  - pkg/abi/linux/BUILD\n  - pkg/abi/linux/fcntl.go\n  - pkg/abi/linux/linux.go\n  - pkg/amutex/amutex.go\n  - pkg/amutex/amutex_test.go\n  - pkg/cpuid/cpuid.go\n  - pkg/eventchannel/event.go\n  - pkg/fd/fd.go\n  - pkg/log/log.go\n  - pkg/p9/p9.go\n  - pkg/p9/p9test/client_test.go\n  - pkg/seccomp/seccomp.go\n  - pkg/segment/set.go\n  - pkg/sentry/fs/README.md\n  - pkg/sentry/fs/ashmem/device.go\n  - pkg/sentry/fs/binder/binder.go\n  - pkg/sentry/fs/dev/fs.go\n  - pkg/sentry/fs/dirent_cache.go\n  - pkg/sentry/fs/gofer/session.go\n  - pkg/sentry/fs/lock/lock.go\n  - pkg/sentry/fs/proc/fs.go\n  - pkg/sentry/fs/proc/rpcinet_proc.go\n  - pkg/sentry/fs/sys/fs.go\n  - pkg/sentry/fs/tmpfs/fs.go\n  - pkg/sentry/kernel/fs_context.go\n  - pkg/sentry/kernel/ipc_namespace.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/semaphore/semaphore.go\n  - pkg/sentry/kernel/task_futex.go\n  - pkg/sentry/kernel/task_stop.go\n  - pkg/sentry/kernel/thread_group.go\n  - pkg/sentry/kernel/timekeeper.go\n  - pkg/sentry/memmap/mapping_set.go\n  - pkg/sentry/mm/mm.go\n  - pkg/sentry/mm/vma.go\n  - pkg/sentry/platform/kvm/bluepill_amd64_unsafe.go\n  - pkg/sentry/platform/kvm/machine.go\n  - pkg/sentry/platform/kvm/machine_amd64_unsafe.go\n  - pkg/sentry/platform/platform.go\n  - pkg/sentry/platform/ptrace/subprocess.go\n  - pkg/sentry/platform/ring0/entry_amd64.s\n  - pkg/sentry/socket/unix/transport/connectionless.go\n  - pkg/sentry/socket/unix/transport/queue.go\n  - pkg/sentry/strace/capability.go\n  - pkg/state/encode.go\n  - pkg/tcpip/buffer/view.go\n  - pkg/tcpip/link/rawfile/errors.go\n  - pkg/tcpip/link/rawfile/rawfile_unsafe.go\n  - pkg/tcpip/network/fragmentation/fragmentation.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/raw/endpoint.go\n  - pkg/urpc/urpc.go\n  - runsc/boot/filter/extra_filters.go\n  - runsc/cmd/syscalls.go\n  - runsc/container/container.go\n  - runsc/container/container_test.go\n  - runsc/fsgofer/filter/extra_filters.go\n  - runsc/fsgofer/fsgofer.go\n  - runsc/specutils/fs.go\n  - runsc/specutils/namespace.go\n  - runsc/specutils/specutils.go\n  - runsc/test/testutil/docker.go\n  - test/syscalls/linux/flock.cc\n  - test/syscalls/linux/getdents.cc\n  - test/syscalls/linux/raw_socket_icmp.cc\n  - test/syscalls/linux/socket_unix_cmsg.cc\n  - test/syscalls/linux/socket_unix_unbound_stream.cc\n  - test/syscalls/linux/unix_domain_socket_test_util.h\n  - test/util/capability_util.h\n  - test/util/timer_util.h\n  - tools/go_generics/globals/globals_visitor.go\n  - vdso/check_vdso.py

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="085a907565921e84f59dfeb51da49af2d7c36c40",
    test="5b41ba5d0eca266790dba5f5dd095010e3944726", 
    golden="5b41ba5d0eca266790dba5f5dd095010e3944726",
)
def gvisor_5b41ba5(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="085a907565921e84f59dfeb51da49af2d7c36c40",
            test="5b41ba5d0eca266790dba5f5dd095010e3944726", 
            golden="5b41ba5d0eca266790dba5f5dd095010e3944726",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/BUILD", "pkg/abi/linux/fcntl.go", "pkg/abi/linux/linux.go", "pkg/amutex/amutex.go", "pkg/amutex/amutex_test.go", "pkg/cpuid/cpuid.go", "pkg/eventchannel/event.go", "pkg/fd/fd.go", "pkg/log/log.go", "pkg/p9/p9.go", "pkg/p9/p9test/client_test.go", "pkg/seccomp/seccomp.go", "pkg/segment/set.go", "pkg/sentry/fs/README.md", "pkg/sentry/fs/ashmem/device.go", "pkg/sentry/fs/binder/binder.go", "pkg/sentry/fs/dev/fs.go", "pkg/sentry/fs/dirent_cache.go", "pkg/sentry/fs/gofer/session.go", "pkg/sentry/fs/lock/lock.go", "pkg/sentry/fs/proc/fs.go", "pkg/sentry/fs/proc/rpcinet_proc.go", "pkg/sentry/fs/sys/fs.go", "pkg/sentry/fs/tmpfs/fs.go", "pkg/sentry/kernel/fs_context.go", "pkg/sentry/kernel/ipc_namespace.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/semaphore/semaphore.go", "pkg/sentry/kernel/task_futex.go", "pkg/sentry/kernel/task_stop.go", "pkg/sentry/kernel/thread_group.go", "pkg/sentry/kernel/timekeeper.go", "pkg/sentry/memmap/mapping_set.go", "pkg/sentry/mm/mm.go", "pkg/sentry/mm/vma.go", "pkg/sentry/platform/kvm/bluepill_amd64_unsafe.go", "pkg/sentry/platform/kvm/machine.go", "pkg/sentry/platform/kvm/machine_amd64_unsafe.go", "pkg/sentry/platform/platform.go", "pkg/sentry/platform/ptrace/subprocess.go", "pkg/sentry/platform/ring0/entry_amd64.s", "pkg/sentry/socket/unix/transport/connectionless.go", "pkg/sentry/socket/unix/transport/queue.go", "pkg/sentry/strace/capability.go", "pkg/state/encode.go", "pkg/tcpip/buffer/view.go", "pkg/tcpip/link/rawfile/errors.go", "pkg/tcpip/link/rawfile/rawfile_unsafe.go", "pkg/tcpip/network/fragmentation/fragmentation.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/raw/endpoint.go", "pkg/urpc/urpc.go", "runsc/boot/filter/extra_filters.go", "runsc/cmd/syscalls.go", "runsc/container/container.go", "runsc/container/container_test.go", "runsc/fsgofer/filter/extra_filters.go", "runsc/fsgofer/fsgofer.go", "runsc/specutils/fs.go", "runsc/specutils/namespace.go", "runsc/specutils/specutils.go", "runsc/test/testutil/docker.go", "test/syscalls/linux/flock.cc", "test/syscalls/linux/getdents.cc", "test/syscalls/linux/raw_socket_icmp.cc", "test/syscalls/linux/socket_unix_cmsg.cc", "test/syscalls/linux/socket_unix_unbound_stream.cc", "test/syscalls/linux/unix_domain_socket_test_util.h", "test/util/capability_util.h", "test/util/timer_util.h", "tools/go_generics/globals/globals_visitor.go", "vdso/check_vdso.py"], 
        )
    ])

@problem(
    id="gvisor-085a907",
    description="""

Task: gvisor-085a907
Bug: Cache directory entries in the overlay

Files to Modify:
  - pkg/sentry/fs/BUILD\n  - pkg/sentry/fs/dirent.go\n  - pkg/sentry/fs/file_overlay.go\n  - pkg/sentry/fs/fsutil/file.go\n  - pkg/sentry/fs/gofer/file.go\n  - pkg/sentry/fs/gofer/session.go\n  - pkg/sentry/fs/host/file.go\n  - pkg/sentry/fs/host/inode_test.go\n  - pkg/sentry/fs/inode_overlay.go\n  - pkg/sentry/fs/mock.go\n  - pkg/sentry/fs/mount.go\n  - pkg/sentry/fs/mount_overlay.go\n  - pkg/sentry/fs/overlay.go\n  - pkg/sentry/fs/ramfs/dir.go\n  - pkg/sentry/fs/tty/dir.go\n  - pkg/sentry/fs/tty/fs.go\n  - runsc/boot/fs.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="e2760839033618410cdea9aeab039e096cde54be",
    test="085a907565921e84f59dfeb51da49af2d7c36c40", 
    golden="085a907565921e84f59dfeb51da49af2d7c36c40",
)
def gvisor_085a907(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="e2760839033618410cdea9aeab039e096cde54be",
            test="085a907565921e84f59dfeb51da49af2d7c36c40", 
            golden="085a907565921e84f59dfeb51da49af2d7c36c40",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/sentry/fs/BUILD", "pkg/sentry/fs/dirent.go", "pkg/sentry/fs/file_overlay.go", "pkg/sentry/fs/fsutil/file.go", "pkg/sentry/fs/gofer/file.go", "pkg/sentry/fs/gofer/session.go", "pkg/sentry/fs/host/file.go", "pkg/sentry/fs/host/inode_test.go", "pkg/sentry/fs/inode_overlay.go", "pkg/sentry/fs/mock.go", "pkg/sentry/fs/mount.go", "pkg/sentry/fs/mount_overlay.go", "pkg/sentry/fs/overlay.go", "pkg/sentry/fs/ramfs/dir.go", "pkg/sentry/fs/tty/dir.go", "pkg/sentry/fs/tty/fs.go", "runsc/boot/fs.go"], 
        )
    ])

@problem(
    id="gvisor-1bee43b",
    description="""

Task: gvisor-1bee43b
Bug: Implement fallocate(2)

Files to Modify:
  - pkg/abi/linux/file.go\n  - pkg/p9/BUILD\n  - pkg/p9/client_file.go\n  - pkg/p9/file.go\n  - pkg/p9/handlers.go\n  - pkg/p9/local_server/local_server.go\n  - pkg/p9/messages.go\n  - pkg/p9/p9.go\n  - pkg/p9/version.go\n  - pkg/sentry/fs/ashmem/device.go\n  - pkg/sentry/fs/binder/binder.go\n  - pkg/sentry/fs/dev/full.go\n  - pkg/sentry/fs/dev/null.go\n  - pkg/sentry/fs/dev/random.go\n  - pkg/sentry/fs/fsutil/BUILD\n  - pkg/sentry/fs/fsutil/host_mappable.go\n  - pkg/sentry/fs/fsutil/inode.go\n  - pkg/sentry/fs/fsutil/inode_cached.go\n  - pkg/sentry/fs/fsutil/inode_cached_test.go\n  - pkg/sentry/fs/gofer/context_file.go\n  - pkg/sentry/fs/gofer/inode.go\n  - pkg/sentry/fs/host/inode.go\n  - pkg/sentry/fs/inode.go\n  - pkg/sentry/fs/inode_operations.go\n  - pkg/sentry/fs/inode_overlay.go\n  - pkg/sentry/fs/inode_overlay_test.go\n  - pkg/sentry/fs/mock.go\n  - pkg/sentry/fs/proc/inode.go\n  - pkg/sentry/fs/proc/seqfile/seqfile.go\n  - pkg/sentry/fs/proc/uid_gid_map.go\n  - pkg/sentry/fs/ramfs/dir.go\n  - pkg/sentry/fs/ramfs/socket.go\n  - pkg/sentry/fs/ramfs/symlink.go\n  - pkg/sentry/fs/sys/devices.go\n  - pkg/sentry/fs/tmpfs/inode_file.go\n  - pkg/sentry/fs/tmpfs/tmpfs.go\n  - pkg/sentry/fs/tty/dir.go\n  - pkg/sentry/kernel/pipe/node.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - runsc/boot/compat.go\n  - runsc/fsgofer/filter/config.go\n  - runsc/fsgofer/fsgofer.go\n  - test/syscalls/linux/BUILD\n  - test/syscalls/linux/fallocate.cc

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="0f4be95a336bd5dbf214bc40eb5d1bbb5fce36a4",
    test="1bee43be13549b01e18d87df194ac219845de5cf", 
    golden="1bee43be13549b01e18d87df194ac219845de5cf",
)
def gvisor_1bee43b(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="0f4be95a336bd5dbf214bc40eb5d1bbb5fce36a4",
            test="1bee43be13549b01e18d87df194ac219845de5cf", 
            golden="1bee43be13549b01e18d87df194ac219845de5cf",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/abi/linux/file.go", "pkg/p9/BUILD", "pkg/p9/client_file.go", "pkg/p9/file.go", "pkg/p9/handlers.go", "pkg/p9/local_server/local_server.go", "pkg/p9/messages.go", "pkg/p9/p9.go", "pkg/p9/version.go", "pkg/sentry/fs/ashmem/device.go", "pkg/sentry/fs/binder/binder.go", "pkg/sentry/fs/dev/full.go", "pkg/sentry/fs/dev/null.go", "pkg/sentry/fs/dev/random.go", "pkg/sentry/fs/fsutil/BUILD", "pkg/sentry/fs/fsutil/host_mappable.go", "pkg/sentry/fs/fsutil/inode.go", "pkg/sentry/fs/fsutil/inode_cached.go", "pkg/sentry/fs/fsutil/inode_cached_test.go", "pkg/sentry/fs/gofer/context_file.go", "pkg/sentry/fs/gofer/inode.go", "pkg/sentry/fs/host/inode.go", "pkg/sentry/fs/inode.go", "pkg/sentry/fs/inode_operations.go", "pkg/sentry/fs/inode_overlay.go", "pkg/sentry/fs/inode_overlay_test.go", "pkg/sentry/fs/mock.go", "pkg/sentry/fs/proc/inode.go", "pkg/sentry/fs/proc/seqfile/seqfile.go", "pkg/sentry/fs/proc/uid_gid_map.go", "pkg/sentry/fs/ramfs/dir.go", "pkg/sentry/fs/ramfs/socket.go", "pkg/sentry/fs/ramfs/symlink.go", "pkg/sentry/fs/sys/devices.go", "pkg/sentry/fs/tmpfs/inode_file.go", "pkg/sentry/fs/tmpfs/tmpfs.go", "pkg/sentry/fs/tty/dir.go", "pkg/sentry/kernel/pipe/node.go", "pkg/sentry/syscalls/linux/sys_file.go", "runsc/boot/compat.go", "runsc/fsgofer/filter/config.go", "runsc/fsgofer/fsgofer.go", "test/syscalls/linux/BUILD", "test/syscalls/linux/fallocate.cc"], 
        )
    ])

@problem(
    id="gvisor-4d52a55",
    description="""

Task: gvisor-4d52a55
Bug: Change copyright notice to 'The gVisor Authors'

Files to Modify:
  - AUTHORS\n  - kokoro/run_build.sh\n  - kokoro/run_tests.sh\n  - pkg/abi/abi.go\n  - pkg/abi/abi_linux.go\n  - pkg/abi/flag.go\n  - pkg/abi/linux/aio.go\n  - pkg/abi/linux/ashmem.go\n  - pkg/abi/linux/audit.go\n  - pkg/abi/linux/binder.go\n  - pkg/abi/linux/bpf.go\n  - pkg/abi/linux/capability.go\n  - pkg/abi/linux/dev.go\n  - pkg/abi/linux/elf.go\n  - pkg/abi/linux/errors.go\n  - pkg/abi/linux/eventfd.go\n  - pkg/abi/linux/exec.go\n  - pkg/abi/linux/fcntl.go\n  - pkg/abi/linux/file.go\n  - pkg/abi/linux/fs.go\n  - pkg/abi/linux/futex.go\n  - pkg/abi/linux/inotify.go\n  - pkg/abi/linux/ioctl.go\n  - pkg/abi/linux/ip.go\n  - pkg/abi/linux/ipc.go\n  - pkg/abi/linux/limits.go\n  - pkg/abi/linux/linux.go\n  - pkg/abi/linux/mm.go\n  - pkg/abi/linux/netdevice.go\n  - pkg/abi/linux/netlink.go\n  - pkg/abi/linux/netlink_route.go\n  - pkg/abi/linux/poll.go\n  - pkg/abi/linux/prctl.go\n  - pkg/abi/linux/ptrace.go\n  - pkg/abi/linux/rusage.go\n  - pkg/abi/linux/sched.go\n  - pkg/abi/linux/seccomp.go\n  - pkg/abi/linux/sem.go\n  - pkg/abi/linux/shm.go\n  - pkg/abi/linux/signal.go\n  - pkg/abi/linux/socket.go\n  - pkg/abi/linux/tcp.go\n  - pkg/abi/linux/time.go\n  - pkg/abi/linux/timer.go\n  - pkg/abi/linux/tty.go\n  - pkg/abi/linux/uio.go\n  - pkg/abi/linux/utsname.go\n  - pkg/amutex/amutex.go\n  - pkg/amutex/amutex_test.go\n  - pkg/atomicbitops/atomic_bitops.go\n  - pkg/atomicbitops/atomic_bitops_amd64.s\n  - pkg/atomicbitops/atomic_bitops_common.go\n  - pkg/atomicbitops/atomic_bitops_test.go\n  - pkg/binary/binary.go\n  - pkg/binary/binary_test.go\n  - pkg/bits/bits.go\n  - pkg/bits/bits_template.go\n  - pkg/bits/uint64_arch_amd64.go\n  - pkg/bits/uint64_arch_amd64_asm.s\n  - pkg/bits/uint64_arch_generic.go\n  - pkg/bits/uint64_test.go\n  - pkg/bpf/bpf.go\n  - pkg/bpf/decoder.go\n  - pkg/bpf/decoder_test.go\n  - pkg/bpf/input_bytes.go\n  - pkg/bpf/interpreter.go\n  - pkg/bpf/interpreter_test.go\n  - pkg/bpf/program_builder.go\n  - pkg/bpf/program_builder_test.go\n  - pkg/compressio/compressio.go\n  - pkg/compressio/compressio_test.go\n  - pkg/control/client/client.go\n  - pkg/control/server/server.go\n  - pkg/cpuid/cpu_amd64.s\n  - pkg/cpuid/cpuid.go\n  - pkg/cpuid/cpuid_parse_test.go\n  - pkg/cpuid/cpuid_test.go\n  - pkg/dhcp/client.go\n  - pkg/dhcp/dhcp.go\n  - pkg/dhcp/dhcp_string.go\n  - pkg/dhcp/dhcp_test.go\n  - pkg/dhcp/server.go\n  - pkg/eventchannel/event.go\n  - pkg/eventchannel/event.proto\n  - pkg/fd/fd.go\n  - pkg/fd/fd_test.go\n  - pkg/fdnotifier/fdnotifier.go\n  - pkg/fdnotifier/poll_unsafe.go\n  - pkg/gate/gate.go\n  - pkg/gate/gate_test.go\n  - pkg/ilist/list.go\n  - pkg/ilist/list_test.go\n  - pkg/linewriter/linewriter.go\n  - pkg/linewriter/linewriter_test.go\n  - pkg/log/glog.go\n  - pkg/log/glog_unsafe.go\n  - pkg/log/json.go\n  - pkg/log/json_k8s.go\n  - pkg/log/json_test.go\n  - pkg/log/log.go\n  - pkg/log/log_test.go\n  - pkg/metric/metric.go\n  - pkg/metric/metric.proto\n  - pkg/metric/metric_test.go\n  - pkg/p9/buffer.go\n  - pkg/p9/buffer_test.go\n  - pkg/p9/client.go\n  - pkg/p9/client_file.go\n  - pkg/p9/client_test.go\n  - pkg/p9/file.go\n  - pkg/p9/handlers.go\n  - pkg/p9/local_server/local_server.go\n  - pkg/p9/messages.go\n  - pkg/p9/messages_test.go\n  - pkg/p9/p9.go\n  - pkg/p9/p9_test.go\n  - pkg/p9/p9test/client_test.go\n  - pkg/p9/p9test/p9test.go\n  - pkg/p9/path_tree.go\n  - pkg/p9/pool.go\n  - pkg/p9/pool_test.go\n  - pkg/p9/server.go\n  - pkg/p9/transport.go\n  - pkg/p9/transport_test.go\n  - pkg/p9/version.go\n  - pkg/p9/version_test.go\n  - pkg/rand/rand.go\n  - pkg/rand/rand_linux.go\n  - pkg/refs/refcounter.go\n  - pkg/refs/refcounter_state.go\n  - pkg/refs/refcounter_test.go\n  - pkg/seccomp/seccomp.go\n  - pkg/seccomp/seccomp_rules.go\n  - pkg/seccomp/seccomp_test.go\n  - pkg/seccomp/seccomp_test_victim.go\n  - pkg/seccomp/seccomp_unsafe.go\n  - pkg/secio/full_reader.go\n  - pkg/secio/secio.go\n  - pkg/secio/secio_test.go\n  - pkg/segment/range.go\n  - pkg/segment/set.go\n  - pkg/segment/set_state.go\n  - pkg/segment/test/segment_test.go\n  - pkg/segment/test/set_functions.go\n  - pkg/sentry/arch/aligned.go\n  - pkg/sentry/arch/arch.go\n  - pkg/sentry/arch/arch_amd64.go\n  - pkg/sentry/arch/arch_amd64.s\n  - pkg/sentry/arch/arch_state_x86.go\n  - pkg/sentry/arch/arch_x86.go\n  - pkg/sentry/arch/auxv.go\n  - pkg/sentry/arch/registers.proto\n  - pkg/sentry/arch/signal_act.go\n  - pkg/sentry/arch/signal_amd64.go\n  - pkg/sentry/arch/signal_info.go\n  - pkg/sentry/arch/signal_stack.go\n  - pkg/sentry/arch/stack.go\n  - pkg/sentry/arch/syscalls_amd64.go\n  - pkg/sentry/context/context.go\n  - pkg/sentry/context/contexttest/contexttest.go\n  - pkg/sentry/control/control.go\n  - pkg/sentry/control/pprof.go\n  - pkg/sentry/control/proc.go\n  - pkg/sentry/control/proc_test.go\n  - pkg/sentry/control/state.go\n  - pkg/sentry/device/device.go\n  - pkg/sentry/device/device_test.go\n  - pkg/sentry/fs/anon/anon.go\n  - pkg/sentry/fs/anon/device.go\n  - pkg/sentry/fs/ashmem/area.go\n  - pkg/sentry/fs/ashmem/device.go\n  - pkg/sentry/fs/ashmem/pin_board.go\n  - pkg/sentry/fs/ashmem/pin_board_test.go\n  - pkg/sentry/fs/attr.go\n  - pkg/sentry/fs/binder/binder.go\n  - pkg/sentry/fs/context.go\n  - pkg/sentry/fs/copy_up.go\n  - pkg/sentry/fs/copy_up_test.go\n  - pkg/sentry/fs/dentry.go\n  - pkg/sentry/fs/dev/dev.go\n  - pkg/sentry/fs/dev/device.go\n  - pkg/sentry/fs/dev/fs.go\n  - pkg/sentry/fs/dev/full.go\n  - pkg/sentry/fs/dev/null.go\n  - pkg/sentry/fs/dev/random.go\n  - pkg/sentry/fs/dirent.go\n  - pkg/sentry/fs/dirent_cache.go\n  - pkg/sentry/fs/dirent_cache_limiter.go\n  - pkg/sentry/fs/dirent_cache_test.go\n  - pkg/sentry/fs/dirent_refs_test.go\n  - pkg/sentry/fs/dirent_state.go\n  - pkg/sentry/fs/fdpipe/pipe.go\n  - pkg/sentry/fs/fdpipe/pipe_opener.go\n  - pkg/sentry/fs/fdpipe/pipe_opener_test.go\n  - pkg/sentry/fs/fdpipe/pipe_state.go\n  - pkg/sentry/fs/fdpipe/pipe_test.go\n  - pkg/sentry/fs/file.go\n  - pkg/sentry/fs/file_operations.go\n  - pkg/sentry/fs/file_overlay.go\n  - pkg/sentry/fs/file_overlay_test.go\n  - pkg/sentry/fs/file_state.go\n  - pkg/sentry/fs/file_test.go\n  - pkg/sentry/fs/filesystems.go\n  - pkg/sentry/fs/filetest/filetest.go\n  - pkg/sentry/fs/flags.go\n  - pkg/sentry/fs/fs.go\n  - pkg/sentry/fs/fsutil/dirty_set.go\n  - pkg/sentry/fs/fsutil/dirty_set_test.go\n  - pkg/sentry/fs/fsutil/file.go\n  - pkg/sentry/fs/fsutil/file_range_set.go\n  - pkg/sentry/fs/fsutil/frame_ref_set.go\n  - pkg/sentry/fs/fsutil/fsutil.go\n  - pkg/sentry/fs/fsutil/host_file_mapper.go\n  - pkg/sentry/fs/fsutil/host_file_mapper_state.go\n  - pkg/sentry/fs/fsutil/host_file_mapper_unsafe.go\n  - pkg/sentry/fs/fsutil/host_mappable.go\n  - pkg/sentry/fs/fsutil/inode.go\n  - pkg/sentry/fs/fsutil/inode_cached.go\n  - pkg/sentry/fs/fsutil/inode_cached_test.go\n  - pkg/sentry/fs/gofer/attr.go\n  - pkg/sentry/fs/gofer/cache_policy.go\n  - pkg/sentry/fs/gofer/context_file.go\n  - pkg/sentry/fs/gofer/device.go\n  - pkg/sentry/fs/gofer/file.go\n  - pkg/sentry/fs/gofer/file_state.go\n  - pkg/sentry/fs/gofer/fs.go\n  - pkg/sentry/fs/gofer/gofer_test.go\n  - pkg/sentry/fs/gofer/handles.go\n  - pkg/sentry/fs/gofer/inode.go\n  - pkg/sentry/fs/gofer/inode_state.go\n  - pkg/sentry/fs/gofer/path.go\n  - pkg/sentry/fs/gofer/session.go\n  - pkg/sentry/fs/gofer/session_state.go\n  - pkg/sentry/fs/gofer/socket.go\n  - pkg/sentry/fs/gofer/util.go\n  - pkg/sentry/fs/host/control.go\n  - pkg/sentry/fs/host/descriptor.go\n  - pkg/sentry/fs/host/descriptor_state.go\n  - pkg/sentry/fs/host/descriptor_test.go\n  - pkg/sentry/fs/host/device.go\n  - pkg/sentry/fs/host/file.go\n  - pkg/sentry/fs/host/fs.go\n  - pkg/sentry/fs/host/fs_test.go\n  - pkg/sentry/fs/host/inode.go\n  - pkg/sentry/fs/host/inode_state.go\n  - pkg/sentry/fs/host/inode_test.go\n  - pkg/sentry/fs/host/ioctl_unsafe.go\n  - pkg/sentry/fs/host/socket.go\n  - pkg/sentry/fs/host/socket_iovec.go\n  - pkg/sentry/fs/host/socket_state.go\n  - pkg/sentry/fs/host/socket_test.go\n  - pkg/sentry/fs/host/socket_unsafe.go\n  - pkg/sentry/fs/host/tty.go\n  - pkg/sentry/fs/host/util.go\n  - pkg/sentry/fs/host/util_unsafe.go\n  - pkg/sentry/fs/host/wait_test.go\n  - pkg/sentry/fs/inode.go\n  - pkg/sentry/fs/inode_inotify.go\n  - pkg/sentry/fs/inode_operations.go\n  - pkg/sentry/fs/inode_overlay.go\n  - pkg/sentry/fs/inode_overlay_test.go\n  - pkg/sentry/fs/inotify.go\n  - pkg/sentry/fs/inotify_event.go\n  - pkg/sentry/fs/inotify_watch.go\n  - pkg/sentry/fs/lock/lock.go\n  - pkg/sentry/fs/lock/lock_range_test.go\n  - pkg/sentry/fs/lock/lock_set_functions.go\n  - pkg/sentry/fs/lock/lock_test.go\n  - pkg/sentry/fs/mock.go\n  - pkg/sentry/fs/mount.go\n  - pkg/sentry/fs/mount_overlay.go\n  - pkg/sentry/fs/mount_test.go\n  - pkg/sentry/fs/mounts.go\n  - pkg/sentry/fs/mounts_test.go\n  - pkg/sentry/fs/offset.go\n  - pkg/sentry/fs/overlay.go\n  - pkg/sentry/fs/path.go\n  - pkg/sentry/fs/path_test.go\n  - pkg/sentry/fs/proc/cpuinfo.go\n  - pkg/sentry/fs/proc/device/device.go\n  - pkg/sentry/fs/proc/exec_args.go\n  - pkg/sentry/fs/proc/fds.go\n  - pkg/sentry/fs/proc/filesystems.go\n  - pkg/sentry/fs/proc/fs.go\n  - pkg/sentry/fs/proc/inode.go\n  - pkg/sentry/fs/proc/loadavg.go\n  - pkg/sentry/fs/proc/meminfo.go\n  - pkg/sentry/fs/proc/mounts.go\n  - pkg/sentry/fs/proc/net.go\n  - pkg/sentry/fs/proc/net_test.go\n  - pkg/sentry/fs/proc/proc.go\n  - pkg/sentry/fs/proc/rpcinet_proc.go\n  - pkg/sentry/fs/proc/seqfile/seqfile.go\n  - pkg/sentry/fs/proc/seqfile/seqfile_test.go\n  - pkg/sentry/fs/proc/stat.go\n  - pkg/sentry/fs/proc/sys.go\n  - pkg/sentry/fs/proc/sys_net.go\n  - pkg/sentry/fs/proc/sys_net_state.go\n  - pkg/sentry/fs/proc/sys_net_test.go\n  - pkg/sentry/fs/proc/task.go\n  - pkg/sentry/fs/proc/uid_gid_map.go\n  - pkg/sentry/fs/proc/uptime.go\n  - pkg/sentry/fs/proc/version.go\n  - pkg/sentry/fs/ramfs/dir.go\n  - pkg/sentry/fs/ramfs/socket.go\n  - pkg/sentry/fs/ramfs/symlink.go\n  - pkg/sentry/fs/ramfs/tree.go\n  - pkg/sentry/fs/ramfs/tree_test.go\n  - pkg/sentry/fs/restore.go\n  - pkg/sentry/fs/save.go\n  - pkg/sentry/fs/seek.go\n  - pkg/sentry/fs/sync.go\n  - pkg/sentry/fs/sys/device.go\n  - pkg/sentry/fs/sys/devices.go\n  - pkg/sentry/fs/sys/fs.go\n  - pkg/sentry/fs/sys/sys.go\n  - pkg/sentry/fs/timerfd/timerfd.go\n  - pkg/sentry/fs/tmpfs/device.go\n  - pkg/sentry/fs/tmpfs/file_regular.go\n  - pkg/sentry/fs/tmpfs/file_test.go\n  - pkg/sentry/fs/tmpfs/fs.go\n  - pkg/sentry/fs/tmpfs/inode_file.go\n  - pkg/sentry/fs/tmpfs/tmpfs.go\n  - pkg/sentry/fs/tty/dir.go\n  - pkg/sentry/fs/tty/fs.go\n  - pkg/sentry/fs/tty/line_discipline.go\n  - pkg/sentry/fs/tty/master.go\n  - pkg/sentry/fs/tty/queue.go\n  - pkg/sentry/fs/tty/slave.go\n  - pkg/sentry/fs/tty/terminal.go\n  - pkg/sentry/fs/tty/tty_test.go\n  - pkg/sentry/hostcpu/getcpu_amd64.s\n  - pkg/sentry/hostcpu/hostcpu.go\n  - pkg/sentry/hostcpu/hostcpu_test.go\n  - pkg/sentry/inet/context.go\n  - pkg/sentry/inet/inet.go\n  - pkg/sentry/inet/test_stack.go\n  - pkg/sentry/kernel/abstract_socket_namespace.go\n  - pkg/sentry/kernel/auth/auth.go\n  - pkg/sentry/kernel/auth/capability_set.go\n  - pkg/sentry/kernel/auth/context.go\n  - pkg/sentry/kernel/auth/credentials.go\n  - pkg/sentry/kernel/auth/id.go\n  - pkg/sentry/kernel/auth/id_map.go\n  - pkg/sentry/kernel/auth/id_map_functions.go\n  - pkg/sentry/kernel/auth/user_namespace.go\n  - pkg/sentry/kernel/context.go\n  - pkg/sentry/kernel/contexttest/contexttest.go\n  - pkg/sentry/kernel/epoll/epoll.go\n  - pkg/sentry/kernel/epoll/epoll_state.go\n  - pkg/sentry/kernel/epoll/epoll_test.go\n  - pkg/sentry/kernel/eventfd/eventfd.go\n  - pkg/sentry/kernel/eventfd/eventfd_test.go\n  - pkg/sentry/kernel/fasync/fasync.go\n  - pkg/sentry/kernel/fd_map.go\n  - pkg/sentry/kernel/fd_map_test.go\n  - pkg/sentry/kernel/fs_context.go\n  - pkg/sentry/kernel/futex/futex.go\n  - pkg/sentry/kernel/futex/futex_test.go\n  - pkg/sentry/kernel/ipc_namespace.go\n  - pkg/sentry/kernel/kdefs/kdefs.go\n  - pkg/sentry/kernel/kernel.go\n  - pkg/sentry/kernel/kernel_state.go\n  - pkg/sentry/kernel/memevent/memory_events.go\n  - pkg/sentry/kernel/memevent/memory_events.proto\n  - pkg/sentry/kernel/pending_signals.go\n  - pkg/sentry/kernel/pending_signals_state.go\n  - pkg/sentry/kernel/pipe/buffers.go\n  - pkg/sentry/kernel/pipe/device.go\n  - pkg/sentry/kernel/pipe/node.go\n  - pkg/sentry/kernel/pipe/node_test.go\n  - pkg/sentry/kernel/pipe/pipe.go\n  - pkg/sentry/kernel/pipe/pipe_test.go\n  - pkg/sentry/kernel/pipe/reader.go\n  - pkg/sentry/kernel/pipe/reader_writer.go\n  - pkg/sentry/kernel/pipe/writer.go\n  - pkg/sentry/kernel/posixtimer.go\n  - pkg/sentry/kernel/ptrace.go\n  - pkg/sentry/kernel/ptrace_amd64.go\n  - pkg/sentry/kernel/ptrace_arm64.go\n  - pkg/sentry/kernel/rseq.go\n  - pkg/sentry/kernel/sched/cpuset.go\n  - pkg/sentry/kernel/sched/cpuset_test.go\n  - pkg/sentry/kernel/sched/sched.go\n  - pkg/sentry/kernel/seccomp.go\n  - pkg/sentry/kernel/semaphore/semaphore.go\n  - pkg/sentry/kernel/semaphore/semaphore_test.go\n  - pkg/sentry/kernel/sessions.go\n  - pkg/sentry/kernel/shm/device.go\n  - pkg/sentry/kernel/shm/shm.go\n  - pkg/sentry/kernel/signal.go\n  - pkg/sentry/kernel/signal_handlers.go\n  - pkg/sentry/kernel/syscalls.go\n  - pkg/sentry/kernel/syscalls_state.go\n  - pkg/sentry/kernel/syslog.go\n  - pkg/sentry/kernel/table_test.go\n  - pkg/sentry/kernel/task.go\n  - pkg/sentry/kernel/task_acct.go\n  - pkg/sentry/kernel/task_block.go\n  - pkg/sentry/kernel/task_clone.go\n  - pkg/sentry/kernel/task_context.go\n  - pkg/sentry/kernel/task_exec.go\n  - pkg/sentry/kernel/task_exit.go\n  - pkg/sentry/kernel/task_futex.go\n  - pkg/sentry/kernel/task_identity.go\n  - pkg/sentry/kernel/task_log.go\n  - pkg/sentry/kernel/task_net.go\n  - pkg/sentry/kernel/task_run.go\n  - pkg/sentry/kernel/task_sched.go\n  - pkg/sentry/kernel/task_signals.go\n  - pkg/sentry/kernel/task_start.go\n  - pkg/sentry/kernel/task_stop.go\n  - pkg/sentry/kernel/task_syscall.go\n  - pkg/sentry/kernel/task_test.go\n  - pkg/sentry/kernel/task_usermem.go\n  - pkg/sentry/kernel/thread_group.go\n  - pkg/sentry/kernel/threads.go\n  - pkg/sentry/kernel/time/context.go\n  - pkg/sentry/kernel/time/time.go\n  - pkg/sentry/kernel/timekeeper.go\n  - pkg/sentry/kernel/timekeeper_state.go\n  - pkg/sentry/kernel/timekeeper_test.go\n  - pkg/sentry/kernel/uncaught_signal.proto\n  - pkg/sentry/kernel/uts_namespace.go\n  - pkg/sentry/kernel/vdso.go\n  - pkg/sentry/kernel/version.go\n  - pkg/sentry/limits/context.go\n  - pkg/sentry/limits/limits.go\n  - pkg/sentry/limits/limits_test.go\n  - pkg/sentry/limits/linux.go\n  - pkg/sentry/loader/elf.go\n  - pkg/sentry/loader/interpreter.go\n  - pkg/sentry/loader/loader.go\n  - pkg/sentry/loader/vdso.go\n  - pkg/sentry/loader/vdso_state.go\n  - pkg/sentry/memmap/mapping_set.go\n  - pkg/sentry/memmap/mapping_set_test.go\n  - pkg/sentry/memmap/memmap.go\n  - pkg/sentry/memutil/memutil.go\n  - pkg/sentry/memutil/memutil_unsafe.go\n  - pkg/sentry/mm/address_space.go\n  - pkg/sentry/mm/aio_context.go\n  - pkg/sentry/mm/aio_context_state.go\n  - pkg/sentry/mm/debug.go\n  - pkg/sentry/mm/io.go\n  - pkg/sentry/mm/lifecycle.go\n  - pkg/sentry/mm/metadata.go\n  - pkg/sentry/mm/mm.go\n  - pkg/sentry/mm/mm_test.go\n  - pkg/sentry/mm/pma.go\n  - pkg/sentry/mm/procfs.go\n  - pkg/sentry/mm/save_restore.go\n  - pkg/sentry/mm/shm.go\n  - pkg/sentry/mm/special_mappable.go\n  - pkg/sentry/mm/syscalls.go\n  - pkg/sentry/mm/vma.go\n  - pkg/sentry/pgalloc/context.go\n  - pkg/sentry/pgalloc/pgalloc.go\n  - pkg/sentry/pgalloc/pgalloc_test.go\n  - pkg/sentry/pgalloc/pgalloc_unsafe.go\n  - pkg/sentry/pgalloc/save_restore.go\n  - pkg/sentry/platform/context.go\n  - pkg/sentry/platform/interrupt/interrupt.go\n  - pkg/sentry/platform/interrupt/interrupt_test.go\n  - pkg/sentry/platform/kvm/address_space.go\n  - pkg/sentry/platform/kvm/allocator.go\n  - pkg/sentry/platform/kvm/bluepill.go\n  - pkg/sentry/platform/kvm/bluepill_amd64.go\n  - pkg/sentry/platform/kvm/bluepill_amd64.s\n  - pkg/sentry/platform/kvm/bluepill_amd64_unsafe.go\n  - pkg/sentry/platform/kvm/bluepill_fault.go\n  - pkg/sentry/platform/kvm/bluepill_unsafe.go\n  - pkg/sentry/platform/kvm/context.go\n  - pkg/sentry/platform/kvm/kvm.go\n  - pkg/sentry/platform/kvm/kvm_amd64.go\n  - pkg/sentry/platform/kvm/kvm_amd64_unsafe.go\n  - pkg/sentry/platform/kvm/kvm_const.go\n  - pkg/sentry/platform/kvm/kvm_test.go\n  - pkg/sentry/platform/kvm/machine.go\n  - pkg/sentry/platform/kvm/machine_amd64.go\n  - pkg/sentry/platform/kvm/machine_amd64_unsafe.go\n  - pkg/sentry/platform/kvm/machine_unsafe.go\n  - pkg/sentry/platform/kvm/physical_map.go\n  - pkg/sentry/platform/kvm/testutil/testutil.go\n  - pkg/sentry/platform/kvm/testutil/testutil_amd64.go\n  - pkg/sentry/platform/kvm/testutil/testutil_amd64.s\n  - pkg/sentry/platform/kvm/virtual_map.go\n  - pkg/sentry/platform/kvm/virtual_map_test.go\n  - pkg/sentry/platform/mmap_min_addr.go\n  - pkg/sentry/platform/platform.go\n  - pkg/sentry/platform/procid/procid.go\n  - pkg/sentry/platform/procid/procid_amd64.s\n  - pkg/sentry/platform/procid/procid_arm64.s\n  - pkg/sentry/platform/procid/procid_net_test.go\n  - pkg/sentry/platform/procid/procid_test.go\n  - pkg/sentry/platform/ptrace/ptrace.go\n  - pkg/sentry/platform/ptrace/ptrace_unsafe.go\n  - pkg/sentry/platform/ptrace/stub_amd64.s\n  - pkg/sentry/platform/ptrace/stub_unsafe.go\n  - pkg/sentry/platform/ptrace/subprocess.go\n  - pkg/sentry/platform/ptrace/subprocess_amd64.go\n  - pkg/sentry/platform/ptrace/subprocess_linux.go\n  - pkg/sentry/platform/ptrace/subprocess_linux_amd64_unsafe.go\n  - pkg/sentry/platform/ptrace/subprocess_unsafe.go\n  - pkg/sentry/platform/ring0/defs.go\n  - pkg/sentry/platform/ring0/defs_amd64.go\n  - pkg/sentry/platform/ring0/entry_amd64.go\n  - pkg/sentry/platform/ring0/entry_amd64.s\n  - pkg/sentry/platform/ring0/gen_offsets/main.go\n  - pkg/sentry/platform/ring0/kernel.go\n  - pkg/sentry/platform/ring0/kernel_amd64.go\n  - pkg/sentry/platform/ring0/kernel_unsafe.go\n  - pkg/sentry/platform/ring0/lib_amd64.go\n  - pkg/sentry/platform/ring0/lib_amd64.s\n  - pkg/sentry/platform/ring0/offsets_amd64.go\n  - pkg/sentry/platform/ring0/pagetables/allocator.go\n  - pkg/sentry/platform/ring0/pagetables/allocator_unsafe.go\n  - pkg/sentry/platform/ring0/pagetables/pagetables.go\n  - pkg/sentry/platform/ring0/pagetables/pagetables_amd64.go\n  - pkg/sentry/platform/ring0/pagetables/pagetables_amd64_test.go\n  - pkg/sentry/platform/ring0/pagetables/pagetables_test.go\n  - pkg/sentry/platform/ring0/pagetables/pagetables_x86.go\n  - pkg/sentry/platform/ring0/pagetables/pcids_x86.go\n  - pkg/sentry/platform/ring0/pagetables/walker_amd64.go\n  - pkg/sentry/platform/ring0/ring0.go\n  - pkg/sentry/platform/ring0/x86.go\n  - pkg/sentry/platform/safecopy/atomic_amd64.s\n  - pkg/sentry/platform/safecopy/safecopy.go\n  - pkg/sentry/platform/safecopy/safecopy_test.go\n  - pkg/sentry/platform/safecopy/safecopy_unsafe.go\n  - pkg/sentry/platform/safecopy/sighandler_amd64.s\n  - pkg/sentry/platform/safecopy/sighandler_arm64.s\n  - pkg/sentry/safemem/block_unsafe.go\n  - pkg/sentry/safemem/io.go\n  - pkg/sentry/safemem/io_test.go\n  - pkg/sentry/safemem/safemem.go\n  - pkg/sentry/safemem/seq_test.go\n  - pkg/sentry/safemem/seq_unsafe.go\n  - pkg/sentry/sighandling/sighandling.go\n  - pkg/sentry/sighandling/sighandling_unsafe.go\n  - pkg/sentry/socket/control/control.go\n  - pkg/sentry/socket/epsocket/device.go\n  - pkg/sentry/socket/epsocket/epsocket.go\n  - pkg/sentry/socket/epsocket/provider.go\n  - pkg/sentry/socket/epsocket/save_restore.go\n  - pkg/sentry/socket/epsocket/stack.go\n  - pkg/sentry/socket/hostinet/device.go\n  - pkg/sentry/socket/hostinet/hostinet.go\n  - pkg/sentry/socket/hostinet/save_restore.go\n  - pkg/sentry/socket/hostinet/socket.go\n  - pkg/sentry/socket/hostinet/socket_unsafe.go\n  - pkg/sentry/socket/hostinet/stack.go\n  - pkg/sentry/socket/netlink/message.go\n  - pkg/sentry/socket/netlink/port/port.go\n  - pkg/sentry/socket/netlink/port/port_test.go\n  - pkg/sentry/socket/netlink/provider.go\n  - pkg/sentry/socket/netlink/route/protocol.go\n  - pkg/sentry/socket/netlink/socket.go\n  - pkg/sentry/socket/rpcinet/conn/conn.go\n  - pkg/sentry/socket/rpcinet/device.go\n  - pkg/sentry/socket/rpcinet/notifier/notifier.go\n  - pkg/sentry/socket/rpcinet/rpcinet.go\n  - pkg/sentry/socket/rpcinet/socket.go\n  - pkg/sentry/socket/rpcinet/stack.go\n  - pkg/sentry/socket/rpcinet/stack_unsafe.go\n  - pkg/sentry/socket/socket.go\n  - pkg/sentry/socket/unix/device.go\n  - pkg/sentry/socket/unix/io.go\n  - pkg/sentry/socket/unix/transport/connectioned.go\n  - pkg/sentry/socket/unix/transport/connectioned_state.go\n  - pkg/sentry/socket/unix/transport/connectionless.go\n  - pkg/sentry/socket/unix/transport/queue.go\n  - pkg/sentry/socket/unix/transport/unix.go\n  - pkg/sentry/socket/unix/unix.go\n  - pkg/sentry/state/state.go\n  - pkg/sentry/state/state_metadata.go\n  - pkg/sentry/state/state_unsafe.go\n  - pkg/sentry/strace/capability.go\n  - pkg/sentry/strace/clone.go\n  - pkg/sentry/strace/futex.go\n  - pkg/sentry/strace/linux64.go\n  - pkg/sentry/strace/open.go\n  - pkg/sentry/strace/poll.go\n  - pkg/sentry/strace/ptrace.go\n  - pkg/sentry/strace/signal.go\n  - pkg/sentry/strace/socket.go\n  - pkg/sentry/strace/strace.go\n  - pkg/sentry/strace/strace.proto\n  - pkg/sentry/strace/syscalls.go\n  - pkg/sentry/syscalls/epoll.go\n  - pkg/sentry/syscalls/linux/error.go\n  - pkg/sentry/syscalls/linux/flags.go\n  - pkg/sentry/syscalls/linux/linux64.go\n  - pkg/sentry/syscalls/linux/sigset.go\n  - pkg/sentry/syscalls/linux/sys_aio.go\n  - pkg/sentry/syscalls/linux/sys_capability.go\n  - pkg/sentry/syscalls/linux/sys_epoll.go\n  - pkg/sentry/syscalls/linux/sys_eventfd.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - pkg/sentry/syscalls/linux/sys_futex.go\n  - pkg/sentry/syscalls/linux/sys_getdents.go\n  - pkg/sentry/syscalls/linux/sys_identity.go\n  - pkg/sentry/syscalls/linux/sys_inotify.go\n  - pkg/sentry/syscalls/linux/sys_lseek.go\n  - pkg/sentry/syscalls/linux/sys_mmap.go\n  - pkg/sentry/syscalls/linux/sys_mount.go\n  - pkg/sentry/syscalls/linux/sys_pipe.go\n  - pkg/sentry/syscalls/linux/sys_poll.go\n  - pkg/sentry/syscalls/linux/sys_prctl.go\n  - pkg/sentry/syscalls/linux/sys_random.go\n  - pkg/sentry/syscalls/linux/sys_read.go\n  - pkg/sentry/syscalls/linux/sys_rlimit.go\n  - pkg/sentry/syscalls/linux/sys_rusage.go\n  - pkg/sentry/syscalls/linux/sys_sched.go\n  - pkg/sentry/syscalls/linux/sys_seccomp.go\n  - pkg/sentry/syscalls/linux/sys_sem.go\n  - pkg/sentry/syscalls/linux/sys_shm.go\n  - pkg/sentry/syscalls/linux/sys_signal.go\n  - pkg/sentry/syscalls/linux/sys_socket.go\n  - pkg/sentry/syscalls/linux/sys_stat.go\n  - pkg/sentry/syscalls/linux/sys_sync.go\n  - pkg/sentry/syscalls/linux/sys_sysinfo.go\n  - pkg/sentry/syscalls/linux/sys_syslog.go\n  - pkg/sentry/syscalls/linux/sys_thread.go\n  - pkg/sentry/syscalls/linux/sys_time.go\n  - pkg/sentry/syscalls/linux/sys_timer.go\n  - pkg/sentry/syscalls/linux/sys_timerfd.go\n  - pkg/sentry/syscalls/linux/sys_tls.go\n  - pkg/sentry/syscalls/linux/sys_utsname.go\n  - pkg/sentry/syscalls/linux/sys_write.go\n  - pkg/sentry/syscalls/linux/timespec.go\n  - pkg/sentry/syscalls/syscalls.go\n  - pkg/sentry/time/calibrated_clock.go\n  - pkg/sentry/time/calibrated_clock_test.go\n  - pkg/sentry/time/clock_id.go\n  - pkg/sentry/time/clocks.go\n  - pkg/sentry/time/muldiv_amd64.s\n  - pkg/sentry/time/muldiv_arm64.s\n  - pkg/sentry/time/parameters.go\n  - pkg/sentry/time/parameters_test.go\n  - pkg/sentry/time/sampler.go\n  - pkg/sentry/time/sampler_test.go\n  - pkg/sentry/time/sampler_unsafe.go\n  - pkg/sentry/time/tsc_amd64.s\n  - pkg/sentry/time/tsc_arm64.s\n  - pkg/sentry/unimpl/events.go\n  - pkg/sentry/unimpl/unimplemented_syscall.proto\n  - pkg/sentry/uniqueid/context.go\n  - pkg/sentry/usage/cpu.go\n  - pkg/sentry/usage/io.go\n  - pkg/sentry/usage/memory.go\n  - pkg/sentry/usage/memory_unsafe.go\n  - pkg/sentry/usage/usage.go\n  - pkg/sentry/usermem/access_type.go\n  - pkg/sentry/usermem/addr.go\n  - pkg/sentry/usermem/addr_range_seq_test.go\n  - pkg/sentry/usermem/addr_range_seq_unsafe.go\n  - pkg/sentry/usermem/bytes_io.go\n  - pkg/sentry/usermem/bytes_io_unsafe.go\n  - pkg/sentry/usermem/usermem.go\n  - pkg/sentry/usermem/usermem_arm64.go\n  - pkg/sentry/usermem/usermem_test.go\n  - pkg/sentry/usermem/usermem_unsafe.go\n  - pkg/sentry/usermem/usermem_x86.go\n  - pkg/sentry/watchdog/watchdog.go\n  - pkg/sleep/commit_amd64.s\n  - pkg/sleep/commit_asm.go\n  - pkg/sleep/commit_noasm.go\n  - pkg/sleep/empty.s\n  - pkg/sleep/sleep_test.go\n  - pkg/sleep/sleep_unsafe.go\n  - pkg/state/decode.go\n  - pkg/state/encode.go\n  - pkg/state/encode_unsafe.go\n  - pkg/state/map.go\n  - pkg/state/object.proto\n  - pkg/state/printer.go\n  - pkg/state/state.go\n  - pkg/state/state_test.go\n  - pkg/state/statefile/statefile.go\n  - pkg/state/statefile/statefile_test.go\n  - pkg/state/stats.go\n  - pkg/syserr/host_linux.go\n  - pkg/syserr/netstack.go\n  - pkg/syserr/syserr.go\n  - pkg/syserror/syserror.go\n  - pkg/syserror/syserror_test.go\n  - pkg/tcpip/adapters/gonet/gonet.go\n  - pkg/tcpip/adapters/gonet/gonet_test.go\n  - pkg/tcpip/buffer/prependable.go\n  - pkg/tcpip/buffer/view.go\n  - pkg/tcpip/buffer/view_test.go\n  - pkg/tcpip/checker/checker.go\n  - pkg/tcpip/hash/jenkins/jenkins.go\n  - pkg/tcpip/hash/jenkins/jenkins_test.go\n  - pkg/tcpip/header/arp.go\n  - pkg/tcpip/header/checksum.go\n  - pkg/tcpip/header/eth.go\n  - pkg/tcpip/header/gue.go\n  - pkg/tcpip/header/icmpv4.go\n  - pkg/tcpip/header/icmpv6.go\n  - pkg/tcpip/header/interfaces.go\n  - pkg/tcpip/header/ipv4.go\n  - pkg/tcpip/header/ipv6.go\n  - pkg/tcpip/header/ipv6_fragment.go\n  - pkg/tcpip/header/ipversion_test.go\n  - pkg/tcpip/header/tcp.go\n  - pkg/tcpip/header/tcp_test.go\n  - pkg/tcpip/header/udp.go\n  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/link/fdbased/endpoint_unsafe.go\n  - pkg/tcpip/link/fdbased/mmap.go\n  - pkg/tcpip/link/fdbased/mmap_amd64_unsafe.go\n  - pkg/tcpip/link/loopback/loopback.go\n  - pkg/tcpip/link/muxed/injectable.go\n  - pkg/tcpip/link/muxed/injectable_test.go\n  - pkg/tcpip/link/rawfile/blockingpoll_amd64.s\n  - pkg/tcpip/link/rawfile/blockingpoll_amd64_unsafe.go\n  - pkg/tcpip/link/rawfile/blockingpoll_unsafe.go\n  - pkg/tcpip/link/rawfile/errors.go\n  - pkg/tcpip/link/rawfile/rawfile_unsafe.go\n  - pkg/tcpip/link/sharedmem/pipe/pipe.go\n  - pkg/tcpip/link/sharedmem/pipe/pipe_test.go\n  - pkg/tcpip/link/sharedmem/pipe/pipe_unsafe.go\n  - pkg/tcpip/link/sharedmem/pipe/rx.go\n  - pkg/tcpip/link/sharedmem/pipe/tx.go\n  - pkg/tcpip/link/sharedmem/queue/queue_test.go\n  - pkg/tcpip/link/sharedmem/queue/rx.go\n  - pkg/tcpip/link/sharedmem/queue/tx.go\n  - pkg/tcpip/link/sharedmem/rx.go\n  - pkg/tcpip/link/sharedmem/sharedmem.go\n  - pkg/tcpip/link/sharedmem/sharedmem_test.go\n  - pkg/tcpip/link/sharedmem/sharedmem_unsafe.go\n  - pkg/tcpip/link/sharedmem/tx.go\n  - pkg/tcpip/link/sniffer/pcap.go\n  - pkg/tcpip/link/sniffer/sniffer.go\n  - pkg/tcpip/link/tun/tun_unsafe.go\n  - pkg/tcpip/link/waitable/waitable.go\n  - pkg/tcpip/link/waitable/waitable_test.go\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/fragmentation/frag_heap.go\n  - pkg/tcpip/network/fragmentation/frag_heap_test.go\n  - pkg/tcpip/network/fragmentation/fragmentation.go\n  - pkg/tcpip/network/fragmentation/fragmentation_test.go\n  - pkg/tcpip/network/fragmentation/reassembler.go\n  - pkg/tcpip/network/fragmentation/reassembler_test.go\n  - pkg/tcpip/network/hash/hash.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv4/ipv4_test.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/ports/ports.go\n  - pkg/tcpip/ports/ports_test.go\n  - pkg/tcpip/sample/tun_tcp_connect/main.go\n  - pkg/tcpip/sample/tun_tcp_echo/main.go\n  - pkg/tcpip/seqnum/seqnum.go\n  - pkg/tcpip/stack/linkaddrcache.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_global_state.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_demuxer.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/tcpip_test.go\n  - pkg/tcpip/time.s\n  - pkg/tcpip/time_unsafe.go\n  - pkg/tcpip/transport/icmp/endpoint.go\n  - pkg/tcpip/transport/icmp/endpoint_state.go\n  - pkg/tcpip/transport/icmp/protocol.go\n  - pkg/tcpip/transport/raw/raw.go\n  - pkg/tcpip/transport/raw/state.go\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/cubic.go\n  - pkg/tcpip/transport/tcp/dual_stack_test.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/endpoint_state.go\n  - pkg/tcpip/transport/tcp/forwarder.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/rcv.go\n  - pkg/tcpip/transport/tcp/reno.go\n  - pkg/tcpip/transport/tcp/sack.go\n  - pkg/tcpip/transport/tcp/sack_scoreboard.go\n  - pkg/tcpip/transport/tcp/sack_scoreboard_test.go\n  - pkg/tcpip/transport/tcp/segment.go\n  - pkg/tcpip/transport/tcp/segment_heap.go\n  - pkg/tcpip/transport/tcp/segment_queue.go\n  - pkg/tcpip/transport/tcp/segment_state.go\n  - pkg/tcpip/transport/tcp/snd.go\n  - pkg/tcpip/transport/tcp/snd_state.go\n  - pkg/tcpip/transport/tcp/tcp_sack_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/tcp_timestamp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/tcp/timer.go\n  - pkg/tcpip/transport/tcpconntrack/tcp_conntrack.go\n  - pkg/tcpip/transport/tcpconntrack/tcp_conntrack_test.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/endpoint_state.go\n  - pkg/tcpip/transport/udp/forwarder.go\n  - pkg/tcpip/transport/udp/protocol.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - pkg/tmutex/tmutex.go\n  - pkg/tmutex/tmutex_test.go\n  - pkg/unet/unet.go\n  - pkg/unet/unet_test.go\n  - pkg/unet/unet_unsafe.go\n  - pkg/urpc/urpc.go\n  - pkg/urpc/urpc_test.go\n  - pkg/waiter/waiter.go\n  - pkg/waiter/waiter_test.go\n  - runsc/boot/compat.go\n  - runsc/boot/compat_amd64.go\n  - runsc/boot/compat_test.go\n  - runsc/boot/config.go\n  - runsc/boot/controller.go\n  - runsc/boot/debug.go\n  - runsc/boot/events.go\n  - runsc/boot/fds.go\n  - runsc/boot/filter/config.go\n  - runsc/boot/filter/extra_filters.go\n  - runsc/boot/filter/extra_filters_msan.go\n  - runsc/boot/filter/extra_filters_race.go\n  - runsc/boot/filter/filter.go\n  - runsc/boot/fs.go\n  - runsc/boot/limits.go\n  - runsc/boot/loader.go\n  - runsc/boot/loader_test.go\n  - runsc/boot/network.go\n  - runsc/boot/strace.go\n  - runsc/cgroup/cgroup.go\n  - runsc/cgroup/cgroup_test.go\n  - runsc/cmd/boot.go\n  - runsc/cmd/capability.go\n  - runsc/cmd/capability_test.go\n  - runsc/cmd/checkpoint.go\n  - runsc/cmd/chroot.go\n  - runsc/cmd/cmd.go\n  - runsc/cmd/create.go\n  - runsc/cmd/debug.go\n  - runsc/cmd/delete.go\n  - runsc/cmd/delete_test.go\n  - runsc/cmd/do.go\n  - runsc/cmd/events.go\n  - runsc/cmd/exec.go\n  - runsc/cmd/exec_test.go\n  - runsc/cmd/gofer.go\n  - runsc/cmd/gofer_test.go\n  - runsc/cmd/kill.go\n  - runsc/cmd/list.go\n  - runsc/cmd/path.go\n  - runsc/cmd/pause.go\n  - runsc/cmd/ps.go\n  - runsc/cmd/restore.go\n  - runsc/cmd/resume.go\n  - runsc/cmd/run.go\n  - runsc/cmd/spec.go\n  - runsc/cmd/start.go\n  - runsc/cmd/state.go\n  - runsc/cmd/wait.go\n  - runsc/console/console.go\n  - runsc/container/console_test.go\n  - runsc/container/container.go\n  - runsc/container/container_test.go\n  - runsc/container/hook.go\n  - runsc/container/multi_container_test.go\n  - runsc/container/shared_volume_test.go\n  - runsc/container/status.go\n  - runsc/container/test_app.go\n  - runsc/fsgofer/filter/config.go\n  - runsc/fsgofer/filter/extra_filters.go\n  - runsc/fsgofer/filter/extra_filters_msan.go\n  - runsc/fsgofer/filter/extra_filters_race.go\n  - runsc/fsgofer/filter/filter.go\n  - runsc/fsgofer/fsgofer.go\n  - runsc/fsgofer/fsgofer_test.go\n  - runsc/fsgofer/fsgofer_unsafe.go\n  - runsc/main.go\n  - runsc/sandbox/network.go\n  - runsc/sandbox/network_unsafe.go\n  - runsc/sandbox/sandbox.go\n  - runsc/specutils/fs.go\n  - runsc/specutils/namespace.go\n  - runsc/specutils/specutils.go\n  - runsc/specutils/specutils_test.go\n  - runsc/test/image/image.go\n  - runsc/test/image/image_test.go\n  - runsc/test/image/mysql.sql\n  - runsc/test/image/ruby.rb\n  - runsc/test/image/ruby.sh\n  - runsc/test/install.sh\n  - runsc/test/integration/exec_test.go\n  - runsc/test/integration/integration.go\n  - runsc/test/integration/integration_test.go\n  - runsc/test/root/cgroup_test.go\n  - runsc/test/root/chroot_test.go\n  - runsc/test/root/crictl_test.go\n  - runsc/test/root/root.go\n  - runsc/test/root/testdata/busybox.go\n  - runsc/test/root/testdata/containerd_config.go\n  - runsc/test/root/testdata/httpd.go\n  - runsc/test/root/testdata/httpd_mount_paths.go\n  - runsc/test/root/testdata/sandbox.go\n  - runsc/test/testutil/crictl.go\n  - runsc/test/testutil/docker.go\n  - runsc/test/testutil/testutil.go\n  - runsc/test/testutil/testutil_race.go\n  - runsc/tools/dockercfg/dockercfg.go\n  - runsc/version.go\n  - test/syscalls/gtest/gtest.go\n  - test/syscalls/linux/32bit.cc\n  - test/syscalls/linux/accept_bind.cc\n  - test/syscalls/linux/accept_bind_stream.cc\n  - test/syscalls/linux/access.cc\n  - test/syscalls/linux/affinity.cc\n  - test/syscalls/linux/aio.cc\n  - test/syscalls/linux/alarm.cc\n  - test/syscalls/linux/arch_prctl.cc\n  - test/syscalls/linux/bad.cc\n  - test/syscalls/linux/base_poll_test.cc\n  - test/syscalls/linux/base_poll_test.h\n  - test/syscalls/linux/bind.cc\n  - test/syscalls/linux/brk.cc\n  - test/syscalls/linux/chdir.cc\n  - test/syscalls/linux/chmod.cc\n  - test/syscalls/linux/chown.cc\n  - test/syscalls/linux/chroot.cc\n  - test/syscalls/linux/clock_getres.cc\n  - test/syscalls/linux/clock_gettime.cc\n  - test/syscalls/linux/clock_nanosleep.cc\n  - test/syscalls/linux/concurrency.cc\n  - test/syscalls/linux/creat.cc\n  - test/syscalls/linux/dev.cc\n  - test/syscalls/linux/dup.cc\n  - test/syscalls/linux/epoll.cc\n  - test/syscalls/linux/eventfd.cc\n  - test/syscalls/linux/exceptions.cc\n  - test/syscalls/linux/exec.cc\n  - test/syscalls/linux/exec.h\n  - test/syscalls/linux/exec_assert_closed_workload.cc\n  - test/syscalls/linux/exec_basic_workload.cc\n  - test/syscalls/linux/exec_binary.cc\n  - test/syscalls/linux/exec_proc_exe_workload.cc\n  - test/syscalls/linux/exec_state_workload.cc\n  - test/syscalls/linux/exit.cc\n  - test/syscalls/linux/exit_script.sh\n  - test/syscalls/linux/fadvise64.cc\n  - test/syscalls/linux/fallocate.cc\n  - test/syscalls/linux/fault.cc\n  - test/syscalls/linux/fchdir.cc\n  - test/syscalls/linux/fcntl.cc\n  - test/syscalls/linux/file_base.h\n  - test/syscalls/linux/flock.cc\n  - test/syscalls/linux/fork.cc\n  - test/syscalls/linux/fpsig_fork.cc\n  - test/syscalls/linux/fpsig_nested.cc\n  - test/syscalls/linux/fsync.cc\n  - test/syscalls/linux/futex.cc\n  - test/syscalls/linux/getcpu.cc\n  - test/syscalls/linux/getdents.cc\n  - test/syscalls/linux/getrandom.cc\n  - test/syscalls/linux/getrusage.cc\n  - test/syscalls/linux/inotify.cc\n  - test/syscalls/linux/ioctl.cc\n  - test/syscalls/linux/ip_socket_test_util.cc\n  - test/syscalls/linux/ip_socket_test_util.h\n  - test/syscalls/linux/itimer.cc\n  - test/syscalls/linux/kill.cc\n  - test/syscalls/linux/link.cc\n  - test/syscalls/linux/lseek.cc\n  - test/syscalls/linux/madvise.cc\n  - test/syscalls/linux/memfd.cc\n  - test/syscalls/linux/memory_accounting.cc\n  - test/syscalls/linux/mempolicy.cc\n  - test/syscalls/linux/mincore.cc\n  - test/syscalls/linux/mkdir.cc\n  - test/syscalls/linux/mknod.cc\n  - test/syscalls/linux/mlock.cc\n  - test/syscalls/linux/mmap.cc\n  - test/syscalls/linux/mount.cc\n  - test/syscalls/linux/mremap.cc\n  - test/syscalls/linux/msync.cc\n  - test/syscalls/linux/munmap.cc\n  - test/syscalls/linux/open.cc\n  - test/syscalls/linux/open_create.cc\n  - test/syscalls/linux/partial_bad_buffer.cc\n  - test/syscalls/linux/pause.cc\n  - test/syscalls/linux/pipe.cc\n  - test/syscalls/linux/poll.cc\n  - test/syscalls/linux/ppoll.cc\n  - test/syscalls/linux/prctl.cc\n  - test/syscalls/linux/prctl_setuid.cc\n  - test/syscalls/linux/pread64.cc\n  - test/syscalls/linux/preadv.cc\n  - test/syscalls/linux/preadv2.cc\n  - test/syscalls/linux/priority.cc\n  - test/syscalls/linux/priority_execve.cc\n  - test/syscalls/linux/proc.cc\n  - test/syscalls/linux/proc_net.cc\n  - test/syscalls/linux/proc_net_unix.cc\n  - test/syscalls/linux/proc_pid_smaps.cc\n  - test/syscalls/linux/proc_pid_uid_gid_map.cc\n  - test/syscalls/linux/pselect.cc\n  - test/syscalls/linux/ptrace.cc\n  - test/syscalls/linux/pty.cc\n  - test/syscalls/linux/pwrite64.cc\n  - test/syscalls/linux/pwritev2.cc\n  - test/syscalls/linux/raw_socket_ipv4.cc\n  - test/syscalls/linux/read.cc\n  - test/syscalls/linux/readv.cc\n  - test/syscalls/linux/readv_common.cc\n  - test/syscalls/linux/readv_common.h\n  - test/syscalls/linux/readv_socket.cc\n  - test/syscalls/linux/rename.cc\n  - test/syscalls/linux/rlimits.cc\n  - test/syscalls/linux/rtsignal.cc\n  - test/syscalls/linux/sched.cc\n  - test/syscalls/linux/sched_yield.cc\n  - test/syscalls/linux/seccomp.cc\n  - test/syscalls/linux/select.cc\n  - test/syscalls/linux/semaphore.cc\n  - test/syscalls/linux/sendfile.cc\n  - test/syscalls/linux/sendfile_socket.cc\n  - test/syscalls/linux/shm.cc\n  - test/syscalls/linux/sigaction.cc\n  - test/syscalls/linux/sigaltstack.cc\n  - test/syscalls/linux/sigaltstack_check.cc\n  - test/syscalls/linux/sigiret.cc\n  - test/syscalls/linux/sigprocmask.cc\n  - test/syscalls/linux/sigstop.cc\n  - test/syscalls/linux/sigtimedwait.cc\n  - test/syscalls/linux/socket_abstract.cc\n  - test/syscalls/linux/socket_blocking.cc\n  - test/syscalls/linux/socket_blocking.h\n  - test/syscalls/linux/socket_filesystem.cc\n  - test/syscalls/linux/socket_generic.cc\n  - test/syscalls/linux/socket_generic.h\n  - test/syscalls/linux/socket_inet_loopback.cc\n  - test/syscalls/linux/socket_ip_loopback_blocking.cc\n  - test/syscalls/linux/socket_ip_tcp_generic.cc\n  - test/syscalls/linux/socket_ip_tcp_generic.h\n  - test/syscalls/linux/socket_ip_tcp_generic_loopback.cc\n  - test/syscalls/linux/socket_ip_tcp_loopback.cc\n  - test/syscalls/linux/socket_ip_tcp_loopback_blocking.cc\n  - test/syscalls/linux/socket_ip_tcp_loopback_nonblock.cc\n  - test/syscalls/linux/socket_ip_tcp_udp_generic.cc\n  - test/syscalls/linux/socket_ip_udp_generic.cc\n  - test/syscalls/linux/socket_ip_udp_generic.h\n  - test/syscalls/linux/socket_ip_udp_loopback.cc\n  - test/syscalls/linux/socket_ip_udp_loopback_blocking.cc\n  - test/syscalls/linux/socket_ip_udp_loopback_nonblock.cc\n  - test/syscalls/linux/socket_ipv4_tcp_unbound_external_networking.cc\n  - test/syscalls/linux/socket_ipv4_tcp_unbound_external_networking.h\n  - test/syscalls/linux/socket_ipv4_tcp_unbound_external_networking_test.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound.h\n  - test/syscalls/linux/socket_ipv4_udp_unbound_external_networking.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound_external_networking.h\n  - test/syscalls/linux/socket_ipv4_udp_unbound_external_networking_test.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound_loopback.cc\n  - test/syscalls/linux/socket_netdevice.cc\n  - test/syscalls/linux/socket_netlink_route.cc\n  - test/syscalls/linux/socket_netlink_util.cc\n  - test/syscalls/linux/socket_netlink_util.h\n  - test/syscalls/linux/socket_non_blocking.cc\n  - test/syscalls/linux/socket_non_blocking.h\n  - test/syscalls/linux/socket_non_stream.cc\n  - test/syscalls/linux/socket_non_stream.h\n  - test/syscalls/linux/socket_non_stream_blocking.cc\n  - test/syscalls/linux/socket_non_stream_blocking.h\n  - test/syscalls/linux/socket_stream.cc\n  - test/syscalls/linux/socket_stream.h\n  - test/syscalls/linux/socket_stream_blocking.cc\n  - test/syscalls/linux/socket_stream_blocking.h\n  - test/syscalls/linux/socket_stream_nonblock.cc\n  - test/syscalls/linux/socket_stream_nonblock.h\n  - test/syscalls/linux/socket_test_util.cc\n  - test/syscalls/linux/socket_test_util.h\n  - test/syscalls/linux/socket_unix.cc\n  - test/syscalls/linux/socket_unix.h\n  - test/syscalls/linux/socket_unix_abstract.cc\n  - test/syscalls/linux/socket_unix_abstract_nonblock.cc\n  - test/syscalls/linux/socket_unix_blocking_local.cc\n  - test/syscalls/linux/socket_unix_dgram.cc\n  - test/syscalls/linux/socket_unix_dgram.h\n  - test/syscalls/linux/socket_unix_dgram_local.cc\n  - test/syscalls/linux/socket_unix_dgram_non_blocking.cc\n  - test/syscalls/linux/socket_unix_domain.cc\n  - test/syscalls/linux/socket_unix_filesystem.cc\n  - test/syscalls/linux/socket_unix_filesystem_nonblock.cc\n  - test/syscalls/linux/socket_unix_non_stream.cc\n  - test/syscalls/linux/socket_unix_non_stream.h\n  - test/syscalls/linux/socket_unix_non_stream_blocking_local.cc\n  - test/syscalls/linux/socket_unix_pair.cc\n  - test/syscalls/linux/socket_unix_pair_nonblock.cc\n  - test/syscalls/linux/socket_unix_seqpacket.cc\n  - test/syscalls/linux/socket_unix_seqpacket.h\n  - test/syscalls/linux/socket_unix_seqpacket_local.cc\n  - test/syscalls/linux/socket_unix_stream.cc\n  - test/syscalls/linux/socket_unix_stream_blocking_local.cc\n  - test/syscalls/linux/socket_unix_stream_local.cc\n  - test/syscalls/linux/socket_unix_stream_nonblock_local.cc\n  - test/syscalls/linux/socket_unix_unbound_abstract.cc\n  - test/syscalls/linux/socket_unix_unbound_dgram.cc\n  - test/syscalls/linux/socket_unix_unbound_filesystem.cc\n  - test/syscalls/linux/socket_unix_unbound_seqpacket.cc\n  - test/syscalls/linux/socket_unix_unbound_stream.cc\n  - test/syscalls/linux/stat.cc\n  - test/syscalls/linux/stat_times.cc\n  - test/syscalls/linux/statfs.cc\n  - test/syscalls/linux/sticky.cc\n  - test/syscalls/linux/symlink.cc\n  - test/syscalls/linux/sync.cc\n  - test/syscalls/linux/sync_file_range.cc\n  - test/syscalls/linux/sysinfo.cc\n  - test/syscalls/linux/syslog.cc\n  - test/syscalls/linux/sysret.cc\n  - test/syscalls/linux/tcp_socket.cc\n  - test/syscalls/linux/temp_umask.h\n  - test/syscalls/linux/tgkill.cc\n  - test/syscalls/linux/time.cc\n  - test/syscalls/linux/timerfd.cc\n  - test/syscalls/linux/timers.cc\n  - test/syscalls/linux/tkill.cc\n  - test/syscalls/linux/truncate.cc\n  - test/syscalls/linux/udp_bind.cc\n  - test/syscalls/linux/udp_socket.cc\n  - test/syscalls/linux/uidgid.cc\n  - test/syscalls/linux/uname.cc\n  - test/syscalls/linux/unix_domain_socket_test_util.cc\n  - test/syscalls/linux/unix_domain_socket_test_util.h\n  - test/syscalls/linux/unlink.cc\n  - test/syscalls/linux/unshare.cc\n  - test/syscalls/linux/utimes.cc\n  - test/syscalls/linux/vdso.cc\n  - test/syscalls/linux/vdso_clock_gettime.cc\n  - test/syscalls/linux/vfork.cc\n  - test/syscalls/linux/vsyscall.cc\n  - test/syscalls/linux/wait.cc\n  - test/syscalls/linux/write.cc\n  - test/syscalls/syscall_test_runner.go\n  - test/syscalls/syscall_test_runner.sh\n  - test/util/capability_util.cc\n  - test/util/capability_util.h\n  - test/util/cleanup.h\n  - test/util/epoll_util.cc\n  - test/util/epoll_util.h\n  - test/util/eventfd_util.h\n  - test/util/file_descriptor.h\n  - test/util/fs_util.cc\n  - test/util/fs_util.h\n  - test/util/fs_util_test.cc\n  - test/util/logging.cc\n  - test/util/logging.h\n  - test/util/memory_util.h\n  - test/util/mount_util.h\n  - test/util/multiprocess_util.cc\n  - test/util/multiprocess_util.h\n  - test/util/posix_error.cc\n  - test/util/posix_error.h\n  - test/util/posix_error_test.cc\n  - test/util/proc_util.cc\n  - test/util/proc_util.h\n  - test/util/proc_util_test.cc\n  - test/util/rlimit_util.cc\n  - test/util/rlimit_util.h\n  - test/util/save_util.cc\n  - test/util/save_util.h\n  - test/util/signal_util.cc\n  - test/util/signal_util.h\n  - test/util/temp_path.cc\n  - test/util/temp_path.h\n  - test/util/test_main.cc\n  - test/util/test_util.cc\n  - test/util/test_util.h\n  - test/util/test_util_test.cc\n  - test/util/thread_util.h\n  - test/util/timer_util.cc\n  - test/util/timer_util.h\n  - third_party/gvsync/atomicptr_unsafe.go\n  - third_party/gvsync/atomicptrtest/atomicptr_test.go\n  - third_party/gvsync/downgradable_rwmutex_test.go\n  - third_party/gvsync/downgradable_rwmutex_unsafe.go\n  - third_party/gvsync/gvsync.go\n  - third_party/gvsync/memmove_unsafe.go\n  - third_party/gvsync/norace_unsafe.go\n  - third_party/gvsync/race_unsafe.go\n  - third_party/gvsync/seqatomic_unsafe.go\n  - third_party/gvsync/seqatomictest/seqatomic_test.go\n  - third_party/gvsync/seqcount.go\n  - third_party/gvsync/seqcount_test.go\n  - tools/go_generics/generics.go\n  - tools/go_generics/generics_tests/all_stmts/input.go\n  - tools/go_generics/generics_tests/all_stmts/output/output.go\n  - tools/go_generics/generics_tests/all_types/input.go\n  - tools/go_generics/generics_tests/all_types/lib/lib.go\n  - tools/go_generics/generics_tests/all_types/output/output.go\n  - tools/go_generics/generics_tests/consts/input.go\n  - tools/go_generics/generics_tests/consts/output/output.go\n  - tools/go_generics/generics_tests/imports/input.go\n  - tools/go_generics/generics_tests/imports/output/output.go\n  - tools/go_generics/generics_tests/remove_typedef/input.go\n  - tools/go_generics/generics_tests/remove_typedef/output/output.go\n  - tools/go_generics/generics_tests/simple/input.go\n  - tools/go_generics/generics_tests/simple/output/output.go\n  - tools/go_generics/globals/globals_visitor.go\n  - tools/go_generics/globals/scope.go\n  - tools/go_generics/go_generics_unittest.sh\n  - tools/go_generics/go_merge/main.go\n  - tools/go_generics/imports.go\n  - tools/go_generics/remove.go\n  - tools/go_generics/rules_tests/template.go\n  - tools/go_generics/rules_tests/template_test.go\n  - tools/go_stateify/main.go\n  - tools/tag_release.sh\n  - tools/workspace_status.sh\n  - vdso/barrier.h\n  - vdso/check_vdso.py\n  - vdso/compiler.h\n  - vdso/cycle_clock.h\n  - vdso/seqlock.h\n  - vdso/syscalls.h\n  - vdso/vdso.cc\n  - vdso/vdso_time.cc\n  - vdso/vdso_time.h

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="f4ce43e1f426148d99c28c1b0e5c43ddda17a8cb",
    test="4d52a5520101a88424fb63dd99412a1db33fbd06", 
    golden="4d52a5520101a88424fb63dd99412a1db33fbd06",
)
def gvisor_4d52a55(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="f4ce43e1f426148d99c28c1b0e5c43ddda17a8cb",
            test="4d52a5520101a88424fb63dd99412a1db33fbd06", 
            golden="4d52a5520101a88424fb63dd99412a1db33fbd06",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["AUTHORS", "kokoro/run_build.sh", "kokoro/run_tests.sh", "pkg/abi/abi.go", "pkg/abi/abi_linux.go", "pkg/abi/flag.go", "pkg/abi/linux/aio.go", "pkg/abi/linux/ashmem.go", "pkg/abi/linux/audit.go", "pkg/abi/linux/binder.go", "pkg/abi/linux/bpf.go", "pkg/abi/linux/capability.go", "pkg/abi/linux/dev.go", "pkg/abi/linux/elf.go", "pkg/abi/linux/errors.go", "pkg/abi/linux/eventfd.go", "pkg/abi/linux/exec.go", "pkg/abi/linux/fcntl.go", "pkg/abi/linux/file.go", "pkg/abi/linux/fs.go", "pkg/abi/linux/futex.go", "pkg/abi/linux/inotify.go", "pkg/abi/linux/ioctl.go", "pkg/abi/linux/ip.go", "pkg/abi/linux/ipc.go", "pkg/abi/linux/limits.go", "pkg/abi/linux/linux.go", "pkg/abi/linux/mm.go", "pkg/abi/linux/netdevice.go", "pkg/abi/linux/netlink.go", "pkg/abi/linux/netlink_route.go", "pkg/abi/linux/poll.go", "pkg/abi/linux/prctl.go", "pkg/abi/linux/ptrace.go", "pkg/abi/linux/rusage.go", "pkg/abi/linux/sched.go", "pkg/abi/linux/seccomp.go", "pkg/abi/linux/sem.go", "pkg/abi/linux/shm.go", "pkg/abi/linux/signal.go", "pkg/abi/linux/socket.go", "pkg/abi/linux/tcp.go", "pkg/abi/linux/time.go", "pkg/abi/linux/timer.go", "pkg/abi/linux/tty.go", "pkg/abi/linux/uio.go", "pkg/abi/linux/utsname.go", "pkg/amutex/amutex.go", "pkg/amutex/amutex_test.go", "pkg/atomicbitops/atomic_bitops.go", "pkg/atomicbitops/atomic_bitops_amd64.s", "pkg/atomicbitops/atomic_bitops_common.go", "pkg/atomicbitops/atomic_bitops_test.go", "pkg/binary/binary.go", "pkg/binary/binary_test.go", "pkg/bits/bits.go", "pkg/bits/bits_template.go", "pkg/bits/uint64_arch_amd64.go", "pkg/bits/uint64_arch_amd64_asm.s", "pkg/bits/uint64_arch_generic.go", "pkg/bits/uint64_test.go", "pkg/bpf/bpf.go", "pkg/bpf/decoder.go", "pkg/bpf/decoder_test.go", "pkg/bpf/input_bytes.go", "pkg/bpf/interpreter.go", "pkg/bpf/interpreter_test.go", "pkg/bpf/program_builder.go", "pkg/bpf/program_builder_test.go", "pkg/compressio/compressio.go", "pkg/compressio/compressio_test.go", "pkg/control/client/client.go", "pkg/control/server/server.go", "pkg/cpuid/cpu_amd64.s", "pkg/cpuid/cpuid.go", "pkg/cpuid/cpuid_parse_test.go", "pkg/cpuid/cpuid_test.go", "pkg/dhcp/client.go", "pkg/dhcp/dhcp.go", "pkg/dhcp/dhcp_string.go", "pkg/dhcp/dhcp_test.go", "pkg/dhcp/server.go", "pkg/eventchannel/event.go", "pkg/eventchannel/event.proto", "pkg/fd/fd.go", "pkg/fd/fd_test.go", "pkg/fdnotifier/fdnotifier.go", "pkg/fdnotifier/poll_unsafe.go", "pkg/gate/gate.go", "pkg/gate/gate_test.go", "pkg/ilist/list.go", "pkg/ilist/list_test.go", "pkg/linewriter/linewriter.go", "pkg/linewriter/linewriter_test.go", "pkg/log/glog.go", "pkg/log/glog_unsafe.go", "pkg/log/json.go", "pkg/log/json_k8s.go", "pkg/log/json_test.go", "pkg/log/log.go", "pkg/log/log_test.go", "pkg/metric/metric.go", "pkg/metric/metric.proto", "pkg/metric/metric_test.go", "pkg/p9/buffer.go", "pkg/p9/buffer_test.go", "pkg/p9/client.go", "pkg/p9/client_file.go", "pkg/p9/client_test.go", "pkg/p9/file.go", "pkg/p9/handlers.go", "pkg/p9/local_server/local_server.go", "pkg/p9/messages.go", "pkg/p9/messages_test.go", "pkg/p9/p9.go", "pkg/p9/p9_test.go", "pkg/p9/p9test/client_test.go", "pkg/p9/p9test/p9test.go", "pkg/p9/path_tree.go", "pkg/p9/pool.go", "pkg/p9/pool_test.go", "pkg/p9/server.go", "pkg/p9/transport.go", "pkg/p9/transport_test.go", "pkg/p9/version.go", "pkg/p9/version_test.go", "pkg/rand/rand.go", "pkg/rand/rand_linux.go", "pkg/refs/refcounter.go", "pkg/refs/refcounter_state.go", "pkg/refs/refcounter_test.go", "pkg/seccomp/seccomp.go", "pkg/seccomp/seccomp_rules.go", "pkg/seccomp/seccomp_test.go", "pkg/seccomp/seccomp_test_victim.go", "pkg/seccomp/seccomp_unsafe.go", "pkg/secio/full_reader.go", "pkg/secio/secio.go", "pkg/secio/secio_test.go", "pkg/segment/range.go", "pkg/segment/set.go", "pkg/segment/set_state.go", "pkg/segment/test/segment_test.go", "pkg/segment/test/set_functions.go", "pkg/sentry/arch/aligned.go", "pkg/sentry/arch/arch.go", "pkg/sentry/arch/arch_amd64.go", "pkg/sentry/arch/arch_amd64.s", "pkg/sentry/arch/arch_state_x86.go", "pkg/sentry/arch/arch_x86.go", "pkg/sentry/arch/auxv.go", "pkg/sentry/arch/registers.proto", "pkg/sentry/arch/signal_act.go", "pkg/sentry/arch/signal_amd64.go", "pkg/sentry/arch/signal_info.go", "pkg/sentry/arch/signal_stack.go", "pkg/sentry/arch/stack.go", "pkg/sentry/arch/syscalls_amd64.go", "pkg/sentry/context/context.go", "pkg/sentry/context/contexttest/contexttest.go", "pkg/sentry/control/control.go", "pkg/sentry/control/pprof.go", "pkg/sentry/control/proc.go", "pkg/sentry/control/proc_test.go", "pkg/sentry/control/state.go", "pkg/sentry/device/device.go", "pkg/sentry/device/device_test.go", "pkg/sentry/fs/anon/anon.go", "pkg/sentry/fs/anon/device.go", "pkg/sentry/fs/ashmem/area.go", "pkg/sentry/fs/ashmem/device.go", "pkg/sentry/fs/ashmem/pin_board.go", "pkg/sentry/fs/ashmem/pin_board_test.go", "pkg/sentry/fs/attr.go", "pkg/sentry/fs/binder/binder.go", "pkg/sentry/fs/context.go", "pkg/sentry/fs/copy_up.go", "pkg/sentry/fs/copy_up_test.go", "pkg/sentry/fs/dentry.go", "pkg/sentry/fs/dev/dev.go", "pkg/sentry/fs/dev/device.go", "pkg/sentry/fs/dev/fs.go", "pkg/sentry/fs/dev/full.go", "pkg/sentry/fs/dev/null.go", "pkg/sentry/fs/dev/random.go", "pkg/sentry/fs/dirent.go", "pkg/sentry/fs/dirent_cache.go", "pkg/sentry/fs/dirent_cache_limiter.go", "pkg/sentry/fs/dirent_cache_test.go", "pkg/sentry/fs/dirent_refs_test.go", "pkg/sentry/fs/dirent_state.go", "pkg/sentry/fs/fdpipe/pipe.go", "pkg/sentry/fs/fdpipe/pipe_opener.go", "pkg/sentry/fs/fdpipe/pipe_opener_test.go", "pkg/sentry/fs/fdpipe/pipe_state.go", "pkg/sentry/fs/fdpipe/pipe_test.go", "pkg/sentry/fs/file.go", "pkg/sentry/fs/file_operations.go", "pkg/sentry/fs/file_overlay.go", "pkg/sentry/fs/file_overlay_test.go", "pkg/sentry/fs/file_state.go", "pkg/sentry/fs/file_test.go", "pkg/sentry/fs/filesystems.go", "pkg/sentry/fs/filetest/filetest.go", "pkg/sentry/fs/flags.go", "pkg/sentry/fs/fs.go", "pkg/sentry/fs/fsutil/dirty_set.go", "pkg/sentry/fs/fsutil/dirty_set_test.go", "pkg/sentry/fs/fsutil/file.go", "pkg/sentry/fs/fsutil/file_range_set.go", "pkg/sentry/fs/fsutil/frame_ref_set.go", "pkg/sentry/fs/fsutil/fsutil.go", "pkg/sentry/fs/fsutil/host_file_mapper.go", "pkg/sentry/fs/fsutil/host_file_mapper_state.go", "pkg/sentry/fs/fsutil/host_file_mapper_unsafe.go", "pkg/sentry/fs/fsutil/host_mappable.go", "pkg/sentry/fs/fsutil/inode.go", "pkg/sentry/fs/fsutil/inode_cached.go", "pkg/sentry/fs/fsutil/inode_cached_test.go", "pkg/sentry/fs/gofer/attr.go", "pkg/sentry/fs/gofer/cache_policy.go", "pkg/sentry/fs/gofer/context_file.go", "pkg/sentry/fs/gofer/device.go", "pkg/sentry/fs/gofer/file.go", "pkg/sentry/fs/gofer/file_state.go", "pkg/sentry/fs/gofer/fs.go", "pkg/sentry/fs/gofer/gofer_test.go", "pkg/sentry/fs/gofer/handles.go", "pkg/sentry/fs/gofer/inode.go", "pkg/sentry/fs/gofer/inode_state.go", "pkg/sentry/fs/gofer/path.go", "pkg/sentry/fs/gofer/session.go", "pkg/sentry/fs/gofer/session_state.go", "pkg/sentry/fs/gofer/socket.go", "pkg/sentry/fs/gofer/util.go", "pkg/sentry/fs/host/control.go", "pkg/sentry/fs/host/descriptor.go", "pkg/sentry/fs/host/descriptor_state.go", "pkg/sentry/fs/host/descriptor_test.go", "pkg/sentry/fs/host/device.go", "pkg/sentry/fs/host/file.go", "pkg/sentry/fs/host/fs.go", "pkg/sentry/fs/host/fs_test.go", "pkg/sentry/fs/host/inode.go", "pkg/sentry/fs/host/inode_state.go", "pkg/sentry/fs/host/inode_test.go", "pkg/sentry/fs/host/ioctl_unsafe.go", "pkg/sentry/fs/host/socket.go", "pkg/sentry/fs/host/socket_iovec.go", "pkg/sentry/fs/host/socket_state.go", "pkg/sentry/fs/host/socket_test.go", "pkg/sentry/fs/host/socket_unsafe.go", "pkg/sentry/fs/host/tty.go", "pkg/sentry/fs/host/util.go", "pkg/sentry/fs/host/util_unsafe.go", "pkg/sentry/fs/host/wait_test.go", "pkg/sentry/fs/inode.go", "pkg/sentry/fs/inode_inotify.go", "pkg/sentry/fs/inode_operations.go", "pkg/sentry/fs/inode_overlay.go", "pkg/sentry/fs/inode_overlay_test.go", "pkg/sentry/fs/inotify.go", "pkg/sentry/fs/inotify_event.go", "pkg/sentry/fs/inotify_watch.go", "pkg/sentry/fs/lock/lock.go", "pkg/sentry/fs/lock/lock_range_test.go", "pkg/sentry/fs/lock/lock_set_functions.go", "pkg/sentry/fs/lock/lock_test.go", "pkg/sentry/fs/mock.go", "pkg/sentry/fs/mount.go", "pkg/sentry/fs/mount_overlay.go", "pkg/sentry/fs/mount_test.go", "pkg/sentry/fs/mounts.go", "pkg/sentry/fs/mounts_test.go", "pkg/sentry/fs/offset.go", "pkg/sentry/fs/overlay.go", "pkg/sentry/fs/path.go", "pkg/sentry/fs/path_test.go", "pkg/sentry/fs/proc/cpuinfo.go", "pkg/sentry/fs/proc/device/device.go", "pkg/sentry/fs/proc/exec_args.go", "pkg/sentry/fs/proc/fds.go", "pkg/sentry/fs/proc/filesystems.go", "pkg/sentry/fs/proc/fs.go", "pkg/sentry/fs/proc/inode.go", "pkg/sentry/fs/proc/loadavg.go", "pkg/sentry/fs/proc/meminfo.go", "pkg/sentry/fs/proc/mounts.go", "pkg/sentry/fs/proc/net.go", "pkg/sentry/fs/proc/net_test.go", "pkg/sentry/fs/proc/proc.go", "pkg/sentry/fs/proc/rpcinet_proc.go", "pkg/sentry/fs/proc/seqfile/seqfile.go", "pkg/sentry/fs/proc/seqfile/seqfile_test.go", "pkg/sentry/fs/proc/stat.go", "pkg/sentry/fs/proc/sys.go", "pkg/sentry/fs/proc/sys_net.go", "pkg/sentry/fs/proc/sys_net_state.go", "pkg/sentry/fs/proc/sys_net_test.go", "pkg/sentry/fs/proc/task.go", "pkg/sentry/fs/proc/uid_gid_map.go", "pkg/sentry/fs/proc/uptime.go", "pkg/sentry/fs/proc/version.go", "pkg/sentry/fs/ramfs/dir.go", "pkg/sentry/fs/ramfs/socket.go", "pkg/sentry/fs/ramfs/symlink.go", "pkg/sentry/fs/ramfs/tree.go", "pkg/sentry/fs/ramfs/tree_test.go", "pkg/sentry/fs/restore.go", "pkg/sentry/fs/save.go", "pkg/sentry/fs/seek.go", "pkg/sentry/fs/sync.go", "pkg/sentry/fs/sys/device.go", "pkg/sentry/fs/sys/devices.go", "pkg/sentry/fs/sys/fs.go", "pkg/sentry/fs/sys/sys.go", "pkg/sentry/fs/timerfd/timerfd.go", "pkg/sentry/fs/tmpfs/device.go", "pkg/sentry/fs/tmpfs/file_regular.go", "pkg/sentry/fs/tmpfs/file_test.go", "pkg/sentry/fs/tmpfs/fs.go", "pkg/sentry/fs/tmpfs/inode_file.go", "pkg/sentry/fs/tmpfs/tmpfs.go", "pkg/sentry/fs/tty/dir.go", "pkg/sentry/fs/tty/fs.go", "pkg/sentry/fs/tty/line_discipline.go", "pkg/sentry/fs/tty/master.go", "pkg/sentry/fs/tty/queue.go", "pkg/sentry/fs/tty/slave.go", "pkg/sentry/fs/tty/terminal.go", "pkg/sentry/fs/tty/tty_test.go", "pkg/sentry/hostcpu/getcpu_amd64.s", "pkg/sentry/hostcpu/hostcpu.go", "pkg/sentry/hostcpu/hostcpu_test.go", "pkg/sentry/inet/context.go", "pkg/sentry/inet/inet.go", "pkg/sentry/inet/test_stack.go", "pkg/sentry/kernel/abstract_socket_namespace.go", "pkg/sentry/kernel/auth/auth.go", "pkg/sentry/kernel/auth/capability_set.go", "pkg/sentry/kernel/auth/context.go", "pkg/sentry/kernel/auth/credentials.go", "pkg/sentry/kernel/auth/id.go", "pkg/sentry/kernel/auth/id_map.go", "pkg/sentry/kernel/auth/id_map_functions.go", "pkg/sentry/kernel/auth/user_namespace.go", "pkg/sentry/kernel/context.go", "pkg/sentry/kernel/contexttest/contexttest.go", "pkg/sentry/kernel/epoll/epoll.go", "pkg/sentry/kernel/epoll/epoll_state.go", "pkg/sentry/kernel/epoll/epoll_test.go", "pkg/sentry/kernel/eventfd/eventfd.go", "pkg/sentry/kernel/eventfd/eventfd_test.go", "pkg/sentry/kernel/fasync/fasync.go", "pkg/sentry/kernel/fd_map.go", "pkg/sentry/kernel/fd_map_test.go", "pkg/sentry/kernel/fs_context.go", "pkg/sentry/kernel/futex/futex.go", "pkg/sentry/kernel/futex/futex_test.go", "pkg/sentry/kernel/ipc_namespace.go", "pkg/sentry/kernel/kdefs/kdefs.go", "pkg/sentry/kernel/kernel.go", "pkg/sentry/kernel/kernel_state.go", "pkg/sentry/kernel/memevent/memory_events.go", "pkg/sentry/kernel/memevent/memory_events.proto", "pkg/sentry/kernel/pending_signals.go", "pkg/sentry/kernel/pending_signals_state.go", "pkg/sentry/kernel/pipe/buffers.go", "pkg/sentry/kernel/pipe/device.go", "pkg/sentry/kernel/pipe/node.go", "pkg/sentry/kernel/pipe/node_test.go", "pkg/sentry/kernel/pipe/pipe.go", "pkg/sentry/kernel/pipe/pipe_test.go", "pkg/sentry/kernel/pipe/reader.go", "pkg/sentry/kernel/pipe/reader_writer.go", "pkg/sentry/kernel/pipe/writer.go", "pkg/sentry/kernel/posixtimer.go", "pkg/sentry/kernel/ptrace.go", "pkg/sentry/kernel/ptrace_amd64.go", "pkg/sentry/kernel/ptrace_arm64.go", "pkg/sentry/kernel/rseq.go", "pkg/sentry/kernel/sched/cpuset.go", "pkg/sentry/kernel/sched/cpuset_test.go", "pkg/sentry/kernel/sched/sched.go", "pkg/sentry/kernel/seccomp.go", "pkg/sentry/kernel/semaphore/semaphore.go", "pkg/sentry/kernel/semaphore/semaphore_test.go", "pkg/sentry/kernel/sessions.go", "pkg/sentry/kernel/shm/device.go", "pkg/sentry/kernel/shm/shm.go", "pkg/sentry/kernel/signal.go", "pkg/sentry/kernel/signal_handlers.go", "pkg/sentry/kernel/syscalls.go", "pkg/sentry/kernel/syscalls_state.go", "pkg/sentry/kernel/syslog.go", "pkg/sentry/kernel/table_test.go", "pkg/sentry/kernel/task.go", "pkg/sentry/kernel/task_acct.go", "pkg/sentry/kernel/task_block.go", "pkg/sentry/kernel/task_clone.go", "pkg/sentry/kernel/task_context.go", "pkg/sentry/kernel/task_exec.go", "pkg/sentry/kernel/task_exit.go", "pkg/sentry/kernel/task_futex.go", "pkg/sentry/kernel/task_identity.go", "pkg/sentry/kernel/task_log.go", "pkg/sentry/kernel/task_net.go", "pkg/sentry/kernel/task_run.go", "pkg/sentry/kernel/task_sched.go", "pkg/sentry/kernel/task_signals.go", "pkg/sentry/kernel/task_start.go", "pkg/sentry/kernel/task_stop.go", "pkg/sentry/kernel/task_syscall.go", "pkg/sentry/kernel/task_test.go", "pkg/sentry/kernel/task_usermem.go", "pkg/sentry/kernel/thread_group.go", "pkg/sentry/kernel/threads.go", "pkg/sentry/kernel/time/context.go", "pkg/sentry/kernel/time/time.go", "pkg/sentry/kernel/timekeeper.go", "pkg/sentry/kernel/timekeeper_state.go", "pkg/sentry/kernel/timekeeper_test.go", "pkg/sentry/kernel/uncaught_signal.proto", "pkg/sentry/kernel/uts_namespace.go", "pkg/sentry/kernel/vdso.go", "pkg/sentry/kernel/version.go", "pkg/sentry/limits/context.go", "pkg/sentry/limits/limits.go", "pkg/sentry/limits/limits_test.go", "pkg/sentry/limits/linux.go", "pkg/sentry/loader/elf.go", "pkg/sentry/loader/interpreter.go", "pkg/sentry/loader/loader.go", "pkg/sentry/loader/vdso.go", "pkg/sentry/loader/vdso_state.go", "pkg/sentry/memmap/mapping_set.go", "pkg/sentry/memmap/mapping_set_test.go", "pkg/sentry/memmap/memmap.go", "pkg/sentry/memutil/memutil.go", "pkg/sentry/memutil/memutil_unsafe.go", "pkg/sentry/mm/address_space.go", "pkg/sentry/mm/aio_context.go", "pkg/sentry/mm/aio_context_state.go", "pkg/sentry/mm/debug.go", "pkg/sentry/mm/io.go", "pkg/sentry/mm/lifecycle.go", "pkg/sentry/mm/metadata.go", "pkg/sentry/mm/mm.go", "pkg/sentry/mm/mm_test.go", "pkg/sentry/mm/pma.go", "pkg/sentry/mm/procfs.go", "pkg/sentry/mm/save_restore.go", "pkg/sentry/mm/shm.go", "pkg/sentry/mm/special_mappable.go", "pkg/sentry/mm/syscalls.go", "pkg/sentry/mm/vma.go", "pkg/sentry/pgalloc/context.go", "pkg/sentry/pgalloc/pgalloc.go", "pkg/sentry/pgalloc/pgalloc_test.go", "pkg/sentry/pgalloc/pgalloc_unsafe.go", "pkg/sentry/pgalloc/save_restore.go", "pkg/sentry/platform/context.go", "pkg/sentry/platform/interrupt/interrupt.go", "pkg/sentry/platform/interrupt/interrupt_test.go", "pkg/sentry/platform/kvm/address_space.go", "pkg/sentry/platform/kvm/allocator.go", "pkg/sentry/platform/kvm/bluepill.go", "pkg/sentry/platform/kvm/bluepill_amd64.go", "pkg/sentry/platform/kvm/bluepill_amd64.s", "pkg/sentry/platform/kvm/bluepill_amd64_unsafe.go", "pkg/sentry/platform/kvm/bluepill_fault.go", "pkg/sentry/platform/kvm/bluepill_unsafe.go", "pkg/sentry/platform/kvm/context.go", "pkg/sentry/platform/kvm/kvm.go", "pkg/sentry/platform/kvm/kvm_amd64.go", "pkg/sentry/platform/kvm/kvm_amd64_unsafe.go", "pkg/sentry/platform/kvm/kvm_const.go", "pkg/sentry/platform/kvm/kvm_test.go", "pkg/sentry/platform/kvm/machine.go", "pkg/sentry/platform/kvm/machine_amd64.go", "pkg/sentry/platform/kvm/machine_amd64_unsafe.go", "pkg/sentry/platform/kvm/machine_unsafe.go", "pkg/sentry/platform/kvm/physical_map.go", "pkg/sentry/platform/kvm/testutil/testutil.go", "pkg/sentry/platform/kvm/testutil/testutil_amd64.go", "pkg/sentry/platform/kvm/testutil/testutil_amd64.s", "pkg/sentry/platform/kvm/virtual_map.go", "pkg/sentry/platform/kvm/virtual_map_test.go", "pkg/sentry/platform/mmap_min_addr.go", "pkg/sentry/platform/platform.go", "pkg/sentry/platform/procid/procid.go", "pkg/sentry/platform/procid/procid_amd64.s", "pkg/sentry/platform/procid/procid_arm64.s", "pkg/sentry/platform/procid/procid_net_test.go", "pkg/sentry/platform/procid/procid_test.go", "pkg/sentry/platform/ptrace/ptrace.go", "pkg/sentry/platform/ptrace/ptrace_unsafe.go", "pkg/sentry/platform/ptrace/stub_amd64.s", "pkg/sentry/platform/ptrace/stub_unsafe.go", "pkg/sentry/platform/ptrace/subprocess.go", "pkg/sentry/platform/ptrace/subprocess_amd64.go", "pkg/sentry/platform/ptrace/subprocess_linux.go", "pkg/sentry/platform/ptrace/subprocess_linux_amd64_unsafe.go", "pkg/sentry/platform/ptrace/subprocess_unsafe.go", "pkg/sentry/platform/ring0/defs.go", "pkg/sentry/platform/ring0/defs_amd64.go", "pkg/sentry/platform/ring0/entry_amd64.go", "pkg/sentry/platform/ring0/entry_amd64.s", "pkg/sentry/platform/ring0/gen_offsets/main.go", "pkg/sentry/platform/ring0/kernel.go", "pkg/sentry/platform/ring0/kernel_amd64.go", "pkg/sentry/platform/ring0/kernel_unsafe.go", "pkg/sentry/platform/ring0/lib_amd64.go", "pkg/sentry/platform/ring0/lib_amd64.s", "pkg/sentry/platform/ring0/offsets_amd64.go", "pkg/sentry/platform/ring0/pagetables/allocator.go", "pkg/sentry/platform/ring0/pagetables/allocator_unsafe.go", "pkg/sentry/platform/ring0/pagetables/pagetables.go", "pkg/sentry/platform/ring0/pagetables/pagetables_amd64.go", "pkg/sentry/platform/ring0/pagetables/pagetables_amd64_test.go", "pkg/sentry/platform/ring0/pagetables/pagetables_test.go", "pkg/sentry/platform/ring0/pagetables/pagetables_x86.go", "pkg/sentry/platform/ring0/pagetables/pcids_x86.go", "pkg/sentry/platform/ring0/pagetables/walker_amd64.go", "pkg/sentry/platform/ring0/ring0.go", "pkg/sentry/platform/ring0/x86.go", "pkg/sentry/platform/safecopy/atomic_amd64.s", "pkg/sentry/platform/safecopy/safecopy.go", "pkg/sentry/platform/safecopy/safecopy_test.go", "pkg/sentry/platform/safecopy/safecopy_unsafe.go", "pkg/sentry/platform/safecopy/sighandler_amd64.s", "pkg/sentry/platform/safecopy/sighandler_arm64.s", "pkg/sentry/safemem/block_unsafe.go", "pkg/sentry/safemem/io.go", "pkg/sentry/safemem/io_test.go", "pkg/sentry/safemem/safemem.go", "pkg/sentry/safemem/seq_test.go", "pkg/sentry/safemem/seq_unsafe.go", "pkg/sentry/sighandling/sighandling.go", "pkg/sentry/sighandling/sighandling_unsafe.go", "pkg/sentry/socket/control/control.go", "pkg/sentry/socket/epsocket/device.go", "pkg/sentry/socket/epsocket/epsocket.go", "pkg/sentry/socket/epsocket/provider.go", "pkg/sentry/socket/epsocket/save_restore.go", "pkg/sentry/socket/epsocket/stack.go", "pkg/sentry/socket/hostinet/device.go", "pkg/sentry/socket/hostinet/hostinet.go", "pkg/sentry/socket/hostinet/save_restore.go", "pkg/sentry/socket/hostinet/socket.go", "pkg/sentry/socket/hostinet/socket_unsafe.go", "pkg/sentry/socket/hostinet/stack.go", "pkg/sentry/socket/netlink/message.go", "pkg/sentry/socket/netlink/port/port.go", "pkg/sentry/socket/netlink/port/port_test.go", "pkg/sentry/socket/netlink/provider.go", "pkg/sentry/socket/netlink/route/protocol.go", "pkg/sentry/socket/netlink/socket.go", "pkg/sentry/socket/rpcinet/conn/conn.go", "pkg/sentry/socket/rpcinet/device.go", "pkg/sentry/socket/rpcinet/notifier/notifier.go", "pkg/sentry/socket/rpcinet/rpcinet.go", "pkg/sentry/socket/rpcinet/socket.go", "pkg/sentry/socket/rpcinet/stack.go", "pkg/sentry/socket/rpcinet/stack_unsafe.go", "pkg/sentry/socket/socket.go", "pkg/sentry/socket/unix/device.go", "pkg/sentry/socket/unix/io.go", "pkg/sentry/socket/unix/transport/connectioned.go", "pkg/sentry/socket/unix/transport/connectioned_state.go", "pkg/sentry/socket/unix/transport/connectionless.go", "pkg/sentry/socket/unix/transport/queue.go", "pkg/sentry/socket/unix/transport/unix.go", "pkg/sentry/socket/unix/unix.go", "pkg/sentry/state/state.go", "pkg/sentry/state/state_metadata.go", "pkg/sentry/state/state_unsafe.go", "pkg/sentry/strace/capability.go", "pkg/sentry/strace/clone.go", "pkg/sentry/strace/futex.go", "pkg/sentry/strace/linux64.go", "pkg/sentry/strace/open.go", "pkg/sentry/strace/poll.go", "pkg/sentry/strace/ptrace.go", "pkg/sentry/strace/signal.go", "pkg/sentry/strace/socket.go", "pkg/sentry/strace/strace.go", "pkg/sentry/strace/strace.proto", "pkg/sentry/strace/syscalls.go", "pkg/sentry/syscalls/epoll.go", "pkg/sentry/syscalls/linux/error.go", "pkg/sentry/syscalls/linux/flags.go", "pkg/sentry/syscalls/linux/linux64.go", "pkg/sentry/syscalls/linux/sigset.go", "pkg/sentry/syscalls/linux/sys_aio.go", "pkg/sentry/syscalls/linux/sys_capability.go", "pkg/sentry/syscalls/linux/sys_epoll.go", "pkg/sentry/syscalls/linux/sys_eventfd.go", "pkg/sentry/syscalls/linux/sys_file.go", "pkg/sentry/syscalls/linux/sys_futex.go", "pkg/sentry/syscalls/linux/sys_getdents.go", "pkg/sentry/syscalls/linux/sys_identity.go", "pkg/sentry/syscalls/linux/sys_inotify.go", "pkg/sentry/syscalls/linux/sys_lseek.go", "pkg/sentry/syscalls/linux/sys_mmap.go", "pkg/sentry/syscalls/linux/sys_mount.go", "pkg/sentry/syscalls/linux/sys_pipe.go", "pkg/sentry/syscalls/linux/sys_poll.go", "pkg/sentry/syscalls/linux/sys_prctl.go", "pkg/sentry/syscalls/linux/sys_random.go", "pkg/sentry/syscalls/linux/sys_read.go", "pkg/sentry/syscalls/linux/sys_rlimit.go", "pkg/sentry/syscalls/linux/sys_rusage.go", "pkg/sentry/syscalls/linux/sys_sched.go", "pkg/sentry/syscalls/linux/sys_seccomp.go", "pkg/sentry/syscalls/linux/sys_sem.go", "pkg/sentry/syscalls/linux/sys_shm.go", "pkg/sentry/syscalls/linux/sys_signal.go", "pkg/sentry/syscalls/linux/sys_socket.go", "pkg/sentry/syscalls/linux/sys_stat.go", "pkg/sentry/syscalls/linux/sys_sync.go", "pkg/sentry/syscalls/linux/sys_sysinfo.go", "pkg/sentry/syscalls/linux/sys_syslog.go", "pkg/sentry/syscalls/linux/sys_thread.go", "pkg/sentry/syscalls/linux/sys_time.go", "pkg/sentry/syscalls/linux/sys_timer.go", "pkg/sentry/syscalls/linux/sys_timerfd.go", "pkg/sentry/syscalls/linux/sys_tls.go", "pkg/sentry/syscalls/linux/sys_utsname.go", "pkg/sentry/syscalls/linux/sys_write.go", "pkg/sentry/syscalls/linux/timespec.go", "pkg/sentry/syscalls/syscalls.go", "pkg/sentry/time/calibrated_clock.go", "pkg/sentry/time/calibrated_clock_test.go", "pkg/sentry/time/clock_id.go", "pkg/sentry/time/clocks.go", "pkg/sentry/time/muldiv_amd64.s", "pkg/sentry/time/muldiv_arm64.s", "pkg/sentry/time/parameters.go", "pkg/sentry/time/parameters_test.go", "pkg/sentry/time/sampler.go", "pkg/sentry/time/sampler_test.go", "pkg/sentry/time/sampler_unsafe.go", "pkg/sentry/time/tsc_amd64.s", "pkg/sentry/time/tsc_arm64.s", "pkg/sentry/unimpl/events.go", "pkg/sentry/unimpl/unimplemented_syscall.proto", "pkg/sentry/uniqueid/context.go", "pkg/sentry/usage/cpu.go", "pkg/sentry/usage/io.go", "pkg/sentry/usage/memory.go", "pkg/sentry/usage/memory_unsafe.go", "pkg/sentry/usage/usage.go", "pkg/sentry/usermem/access_type.go", "pkg/sentry/usermem/addr.go", "pkg/sentry/usermem/addr_range_seq_test.go", "pkg/sentry/usermem/addr_range_seq_unsafe.go", "pkg/sentry/usermem/bytes_io.go", "pkg/sentry/usermem/bytes_io_unsafe.go", "pkg/sentry/usermem/usermem.go", "pkg/sentry/usermem/usermem_arm64.go", "pkg/sentry/usermem/usermem_test.go", "pkg/sentry/usermem/usermem_unsafe.go", "pkg/sentry/usermem/usermem_x86.go", "pkg/sentry/watchdog/watchdog.go", "pkg/sleep/commit_amd64.s", "pkg/sleep/commit_asm.go", "pkg/sleep/commit_noasm.go", "pkg/sleep/empty.s", "pkg/sleep/sleep_test.go", "pkg/sleep/sleep_unsafe.go", "pkg/state/decode.go", "pkg/state/encode.go", "pkg/state/encode_unsafe.go", "pkg/state/map.go", "pkg/state/object.proto", "pkg/state/printer.go", "pkg/state/state.go", "pkg/state/state_test.go", "pkg/state/statefile/statefile.go", "pkg/state/statefile/statefile_test.go", "pkg/state/stats.go", "pkg/syserr/host_linux.go", "pkg/syserr/netstack.go", "pkg/syserr/syserr.go", "pkg/syserror/syserror.go", "pkg/syserror/syserror_test.go", "pkg/tcpip/adapters/gonet/gonet.go", "pkg/tcpip/adapters/gonet/gonet_test.go", "pkg/tcpip/buffer/prependable.go", "pkg/tcpip/buffer/view.go", "pkg/tcpip/buffer/view_test.go", "pkg/tcpip/checker/checker.go", "pkg/tcpip/hash/jenkins/jenkins.go", "pkg/tcpip/hash/jenkins/jenkins_test.go", "pkg/tcpip/header/arp.go", "pkg/tcpip/header/checksum.go", "pkg/tcpip/header/eth.go", "pkg/tcpip/header/gue.go", "pkg/tcpip/header/icmpv4.go", "pkg/tcpip/header/icmpv6.go", "pkg/tcpip/header/interfaces.go", "pkg/tcpip/header/ipv4.go", "pkg/tcpip/header/ipv6.go", "pkg/tcpip/header/ipv6_fragment.go", "pkg/tcpip/header/ipversion_test.go", "pkg/tcpip/header/tcp.go", "pkg/tcpip/header/tcp_test.go", "pkg/tcpip/header/udp.go", "pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/link/fdbased/endpoint_unsafe.go", "pkg/tcpip/link/fdbased/mmap.go", "pkg/tcpip/link/fdbased/mmap_amd64_unsafe.go", "pkg/tcpip/link/loopback/loopback.go", "pkg/tcpip/link/muxed/injectable.go", "pkg/tcpip/link/muxed/injectable_test.go", "pkg/tcpip/link/rawfile/blockingpoll_amd64.s", "pkg/tcpip/link/rawfile/blockingpoll_amd64_unsafe.go", "pkg/tcpip/link/rawfile/blockingpoll_unsafe.go", "pkg/tcpip/link/rawfile/errors.go", "pkg/tcpip/link/rawfile/rawfile_unsafe.go", "pkg/tcpip/link/sharedmem/pipe/pipe.go", "pkg/tcpip/link/sharedmem/pipe/pipe_test.go", "pkg/tcpip/link/sharedmem/pipe/pipe_unsafe.go", "pkg/tcpip/link/sharedmem/pipe/rx.go", "pkg/tcpip/link/sharedmem/pipe/tx.go", "pkg/tcpip/link/sharedmem/queue/queue_test.go", "pkg/tcpip/link/sharedmem/queue/rx.go", "pkg/tcpip/link/sharedmem/queue/tx.go", "pkg/tcpip/link/sharedmem/rx.go", "pkg/tcpip/link/sharedmem/sharedmem.go", "pkg/tcpip/link/sharedmem/sharedmem_test.go", "pkg/tcpip/link/sharedmem/sharedmem_unsafe.go", "pkg/tcpip/link/sharedmem/tx.go", "pkg/tcpip/link/sniffer/pcap.go", "pkg/tcpip/link/sniffer/sniffer.go", "pkg/tcpip/link/tun/tun_unsafe.go", "pkg/tcpip/link/waitable/waitable.go", "pkg/tcpip/link/waitable/waitable_test.go", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/fragmentation/frag_heap.go", "pkg/tcpip/network/fragmentation/frag_heap_test.go", "pkg/tcpip/network/fragmentation/fragmentation.go", "pkg/tcpip/network/fragmentation/fragmentation_test.go", "pkg/tcpip/network/fragmentation/reassembler.go", "pkg/tcpip/network/fragmentation/reassembler_test.go", "pkg/tcpip/network/hash/hash.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv4/ipv4_test.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/ports/ports.go", "pkg/tcpip/ports/ports_test.go", "pkg/tcpip/sample/tun_tcp_connect/main.go", "pkg/tcpip/sample/tun_tcp_echo/main.go", "pkg/tcpip/seqnum/seqnum.go", "pkg/tcpip/stack/linkaddrcache.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_global_state.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_demuxer.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/tcpip_test.go", "pkg/tcpip/time.s", "pkg/tcpip/time_unsafe.go", "pkg/tcpip/transport/icmp/endpoint.go", "pkg/tcpip/transport/icmp/endpoint_state.go", "pkg/tcpip/transport/icmp/protocol.go", "pkg/tcpip/transport/raw/raw.go", "pkg/tcpip/transport/raw/state.go", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/cubic.go", "pkg/tcpip/transport/tcp/dual_stack_test.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/endpoint_state.go", "pkg/tcpip/transport/tcp/forwarder.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/rcv.go", "pkg/tcpip/transport/tcp/reno.go", "pkg/tcpip/transport/tcp/sack.go", "pkg/tcpip/transport/tcp/sack_scoreboard.go", "pkg/tcpip/transport/tcp/sack_scoreboard_test.go", "pkg/tcpip/transport/tcp/segment.go", "pkg/tcpip/transport/tcp/segment_heap.go", "pkg/tcpip/transport/tcp/segment_queue.go", "pkg/tcpip/transport/tcp/segment_state.go", "pkg/tcpip/transport/tcp/snd.go", "pkg/tcpip/transport/tcp/snd_state.go", "pkg/tcpip/transport/tcp/tcp_sack_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/tcp_timestamp_test.go", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/tcp/timer.go", "pkg/tcpip/transport/tcpconntrack/tcp_conntrack.go", "pkg/tcpip/transport/tcpconntrack/tcp_conntrack_test.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/endpoint_state.go", "pkg/tcpip/transport/udp/forwarder.go", "pkg/tcpip/transport/udp/protocol.go", "pkg/tcpip/transport/udp/udp_test.go", "pkg/tmutex/tmutex.go", "pkg/tmutex/tmutex_test.go", "pkg/unet/unet.go", "pkg/unet/unet_test.go", "pkg/unet/unet_unsafe.go", "pkg/urpc/urpc.go", "pkg/urpc/urpc_test.go", "pkg/waiter/waiter.go", "pkg/waiter/waiter_test.go", "runsc/boot/compat.go", "runsc/boot/compat_amd64.go", "runsc/boot/compat_test.go", "runsc/boot/config.go", "runsc/boot/controller.go", "runsc/boot/debug.go", "runsc/boot/events.go", "runsc/boot/fds.go", "runsc/boot/filter/config.go", "runsc/boot/filter/extra_filters.go", "runsc/boot/filter/extra_filters_msan.go", "runsc/boot/filter/extra_filters_race.go", "runsc/boot/filter/filter.go", "runsc/boot/fs.go", "runsc/boot/limits.go", "runsc/boot/loader.go", "runsc/boot/loader_test.go", "runsc/boot/network.go", "runsc/boot/strace.go", "runsc/cgroup/cgroup.go", "runsc/cgroup/cgroup_test.go", "runsc/cmd/boot.go", "runsc/cmd/capability.go", "runsc/cmd/capability_test.go", "runsc/cmd/checkpoint.go", "runsc/cmd/chroot.go", "runsc/cmd/cmd.go", "runsc/cmd/create.go", "runsc/cmd/debug.go", "runsc/cmd/delete.go", "runsc/cmd/delete_test.go", "runsc/cmd/do.go", "runsc/cmd/events.go", "runsc/cmd/exec.go", "runsc/cmd/exec_test.go", "runsc/cmd/gofer.go", "runsc/cmd/gofer_test.go", "runsc/cmd/kill.go", "runsc/cmd/list.go", "runsc/cmd/path.go", "runsc/cmd/pause.go", "runsc/cmd/ps.go", "runsc/cmd/restore.go", "runsc/cmd/resume.go", "runsc/cmd/run.go", "runsc/cmd/spec.go", "runsc/cmd/start.go", "runsc/cmd/state.go", "runsc/cmd/wait.go", "runsc/console/console.go", "runsc/container/console_test.go", "runsc/container/container.go", "runsc/container/container_test.go", "runsc/container/hook.go", "runsc/container/multi_container_test.go", "runsc/container/shared_volume_test.go", "runsc/container/status.go", "runsc/container/test_app.go", "runsc/fsgofer/filter/config.go", "runsc/fsgofer/filter/extra_filters.go", "runsc/fsgofer/filter/extra_filters_msan.go", "runsc/fsgofer/filter/extra_filters_race.go", "runsc/fsgofer/filter/filter.go", "runsc/fsgofer/fsgofer.go", "runsc/fsgofer/fsgofer_test.go", "runsc/fsgofer/fsgofer_unsafe.go", "runsc/main.go", "runsc/sandbox/network.go", "runsc/sandbox/network_unsafe.go", "runsc/sandbox/sandbox.go", "runsc/specutils/fs.go", "runsc/specutils/namespace.go", "runsc/specutils/specutils.go", "runsc/specutils/specutils_test.go", "runsc/test/image/image.go", "runsc/test/image/image_test.go", "runsc/test/image/mysql.sql", "runsc/test/image/ruby.rb", "runsc/test/image/ruby.sh", "runsc/test/install.sh", "runsc/test/integration/exec_test.go", "runsc/test/integration/integration.go", "runsc/test/integration/integration_test.go", "runsc/test/root/cgroup_test.go", "runsc/test/root/chroot_test.go", "runsc/test/root/crictl_test.go", "runsc/test/root/root.go", "runsc/test/root/testdata/busybox.go", "runsc/test/root/testdata/containerd_config.go", "runsc/test/root/testdata/httpd.go", "runsc/test/root/testdata/httpd_mount_paths.go", "runsc/test/root/testdata/sandbox.go", "runsc/test/testutil/crictl.go", "runsc/test/testutil/docker.go", "runsc/test/testutil/testutil.go", "runsc/test/testutil/testutil_race.go", "runsc/tools/dockercfg/dockercfg.go", "runsc/version.go", "test/syscalls/gtest/gtest.go", "test/syscalls/linux/32bit.cc", "test/syscalls/linux/accept_bind.cc", "test/syscalls/linux/accept_bind_stream.cc", "test/syscalls/linux/access.cc", "test/syscalls/linux/affinity.cc", "test/syscalls/linux/aio.cc", "test/syscalls/linux/alarm.cc", "test/syscalls/linux/arch_prctl.cc", "test/syscalls/linux/bad.cc", "test/syscalls/linux/base_poll_test.cc", "test/syscalls/linux/base_poll_test.h", "test/syscalls/linux/bind.cc", "test/syscalls/linux/brk.cc", "test/syscalls/linux/chdir.cc", "test/syscalls/linux/chmod.cc", "test/syscalls/linux/chown.cc", "test/syscalls/linux/chroot.cc", "test/syscalls/linux/clock_getres.cc", "test/syscalls/linux/clock_gettime.cc", "test/syscalls/linux/clock_nanosleep.cc", "test/syscalls/linux/concurrency.cc", "test/syscalls/linux/creat.cc", "test/syscalls/linux/dev.cc", "test/syscalls/linux/dup.cc", "test/syscalls/linux/epoll.cc", "test/syscalls/linux/eventfd.cc", "test/syscalls/linux/exceptions.cc", "test/syscalls/linux/exec.cc", "test/syscalls/linux/exec.h", "test/syscalls/linux/exec_assert_closed_workload.cc", "test/syscalls/linux/exec_basic_workload.cc", "test/syscalls/linux/exec_binary.cc", "test/syscalls/linux/exec_proc_exe_workload.cc", "test/syscalls/linux/exec_state_workload.cc", "test/syscalls/linux/exit.cc", "test/syscalls/linux/exit_script.sh", "test/syscalls/linux/fadvise64.cc", "test/syscalls/linux/fallocate.cc", "test/syscalls/linux/fault.cc", "test/syscalls/linux/fchdir.cc", "test/syscalls/linux/fcntl.cc", "test/syscalls/linux/file_base.h", "test/syscalls/linux/flock.cc", "test/syscalls/linux/fork.cc", "test/syscalls/linux/fpsig_fork.cc", "test/syscalls/linux/fpsig_nested.cc", "test/syscalls/linux/fsync.cc", "test/syscalls/linux/futex.cc", "test/syscalls/linux/getcpu.cc", "test/syscalls/linux/getdents.cc", "test/syscalls/linux/getrandom.cc", "test/syscalls/linux/getrusage.cc", "test/syscalls/linux/inotify.cc", "test/syscalls/linux/ioctl.cc", "test/syscalls/linux/ip_socket_test_util.cc", "test/syscalls/linux/ip_socket_test_util.h", "test/syscalls/linux/itimer.cc", "test/syscalls/linux/kill.cc", "test/syscalls/linux/link.cc", "test/syscalls/linux/lseek.cc", "test/syscalls/linux/madvise.cc", "test/syscalls/linux/memfd.cc", "test/syscalls/linux/memory_accounting.cc", "test/syscalls/linux/mempolicy.cc", "test/syscalls/linux/mincore.cc", "test/syscalls/linux/mkdir.cc", "test/syscalls/linux/mknod.cc", "test/syscalls/linux/mlock.cc", "test/syscalls/linux/mmap.cc", "test/syscalls/linux/mount.cc", "test/syscalls/linux/mremap.cc", "test/syscalls/linux/msync.cc", "test/syscalls/linux/munmap.cc", "test/syscalls/linux/open.cc", "test/syscalls/linux/open_create.cc", "test/syscalls/linux/partial_bad_buffer.cc", "test/syscalls/linux/pause.cc", "test/syscalls/linux/pipe.cc", "test/syscalls/linux/poll.cc", "test/syscalls/linux/ppoll.cc", "test/syscalls/linux/prctl.cc", "test/syscalls/linux/prctl_setuid.cc", "test/syscalls/linux/pread64.cc", "test/syscalls/linux/preadv.cc", "test/syscalls/linux/preadv2.cc", "test/syscalls/linux/priority.cc", "test/syscalls/linux/priority_execve.cc", "test/syscalls/linux/proc.cc", "test/syscalls/linux/proc_net.cc", "test/syscalls/linux/proc_net_unix.cc", "test/syscalls/linux/proc_pid_smaps.cc", "test/syscalls/linux/proc_pid_uid_gid_map.cc", "test/syscalls/linux/pselect.cc", "test/syscalls/linux/ptrace.cc", "test/syscalls/linux/pty.cc", "test/syscalls/linux/pwrite64.cc", "test/syscalls/linux/pwritev2.cc", "test/syscalls/linux/raw_socket_ipv4.cc", "test/syscalls/linux/read.cc", "test/syscalls/linux/readv.cc", "test/syscalls/linux/readv_common.cc", "test/syscalls/linux/readv_common.h", "test/syscalls/linux/readv_socket.cc", "test/syscalls/linux/rename.cc", "test/syscalls/linux/rlimits.cc", "test/syscalls/linux/rtsignal.cc", "test/syscalls/linux/sched.cc", "test/syscalls/linux/sched_yield.cc", "test/syscalls/linux/seccomp.cc", "test/syscalls/linux/select.cc", "test/syscalls/linux/semaphore.cc", "test/syscalls/linux/sendfile.cc", "test/syscalls/linux/sendfile_socket.cc", "test/syscalls/linux/shm.cc", "test/syscalls/linux/sigaction.cc", "test/syscalls/linux/sigaltstack.cc", "test/syscalls/linux/sigaltstack_check.cc", "test/syscalls/linux/sigiret.cc", "test/syscalls/linux/sigprocmask.cc", "test/syscalls/linux/sigstop.cc", "test/syscalls/linux/sigtimedwait.cc", "test/syscalls/linux/socket_abstract.cc", "test/syscalls/linux/socket_blocking.cc", "test/syscalls/linux/socket_blocking.h", "test/syscalls/linux/socket_filesystem.cc", "test/syscalls/linux/socket_generic.cc", "test/syscalls/linux/socket_generic.h", "test/syscalls/linux/socket_inet_loopback.cc", "test/syscalls/linux/socket_ip_loopback_blocking.cc", "test/syscalls/linux/socket_ip_tcp_generic.cc", "test/syscalls/linux/socket_ip_tcp_generic.h", "test/syscalls/linux/socket_ip_tcp_generic_loopback.cc", "test/syscalls/linux/socket_ip_tcp_loopback.cc", "test/syscalls/linux/socket_ip_tcp_loopback_blocking.cc", "test/syscalls/linux/socket_ip_tcp_loopback_nonblock.cc", "test/syscalls/linux/socket_ip_tcp_udp_generic.cc", "test/syscalls/linux/socket_ip_udp_generic.cc", "test/syscalls/linux/socket_ip_udp_generic.h", "test/syscalls/linux/socket_ip_udp_loopback.cc", "test/syscalls/linux/socket_ip_udp_loopback_blocking.cc", "test/syscalls/linux/socket_ip_udp_loopback_nonblock.cc", "test/syscalls/linux/socket_ipv4_tcp_unbound_external_networking.cc", "test/syscalls/linux/socket_ipv4_tcp_unbound_external_networking.h", "test/syscalls/linux/socket_ipv4_tcp_unbound_external_networking_test.cc", "test/syscalls/linux/socket_ipv4_udp_unbound.cc", "test/syscalls/linux/socket_ipv4_udp_unbound.h", "test/syscalls/linux/socket_ipv4_udp_unbound_external_networking.cc", "test/syscalls/linux/socket_ipv4_udp_unbound_external_networking.h", "test/syscalls/linux/socket_ipv4_udp_unbound_external_networking_test.cc", "test/syscalls/linux/socket_ipv4_udp_unbound_loopback.cc", "test/syscalls/linux/socket_netdevice.cc", "test/syscalls/linux/socket_netlink_route.cc", "test/syscalls/linux/socket_netlink_util.cc", "test/syscalls/linux/socket_netlink_util.h", "test/syscalls/linux/socket_non_blocking.cc", "test/syscalls/linux/socket_non_blocking.h", "test/syscalls/linux/socket_non_stream.cc", "test/syscalls/linux/socket_non_stream.h", "test/syscalls/linux/socket_non_stream_blocking.cc", "test/syscalls/linux/socket_non_stream_blocking.h", "test/syscalls/linux/socket_stream.cc", "test/syscalls/linux/socket_stream.h", "test/syscalls/linux/socket_stream_blocking.cc", "test/syscalls/linux/socket_stream_blocking.h", "test/syscalls/linux/socket_stream_nonblock.cc", "test/syscalls/linux/socket_stream_nonblock.h", "test/syscalls/linux/socket_test_util.cc", "test/syscalls/linux/socket_test_util.h", "test/syscalls/linux/socket_unix.cc", "test/syscalls/linux/socket_unix.h", "test/syscalls/linux/socket_unix_abstract.cc", "test/syscalls/linux/socket_unix_abstract_nonblock.cc", "test/syscalls/linux/socket_unix_blocking_local.cc", "test/syscalls/linux/socket_unix_dgram.cc", "test/syscalls/linux/socket_unix_dgram.h", "test/syscalls/linux/socket_unix_dgram_local.cc", "test/syscalls/linux/socket_unix_dgram_non_blocking.cc", "test/syscalls/linux/socket_unix_domain.cc", "test/syscalls/linux/socket_unix_filesystem.cc", "test/syscalls/linux/socket_unix_filesystem_nonblock.cc", "test/syscalls/linux/socket_unix_non_stream.cc", "test/syscalls/linux/socket_unix_non_stream.h", "test/syscalls/linux/socket_unix_non_stream_blocking_local.cc", "test/syscalls/linux/socket_unix_pair.cc", "test/syscalls/linux/socket_unix_pair_nonblock.cc", "test/syscalls/linux/socket_unix_seqpacket.cc", "test/syscalls/linux/socket_unix_seqpacket.h", "test/syscalls/linux/socket_unix_seqpacket_local.cc", "test/syscalls/linux/socket_unix_stream.cc", "test/syscalls/linux/socket_unix_stream_blocking_local.cc", "test/syscalls/linux/socket_unix_stream_local.cc", "test/syscalls/linux/socket_unix_stream_nonblock_local.cc", "test/syscalls/linux/socket_unix_unbound_abstract.cc", "test/syscalls/linux/socket_unix_unbound_dgram.cc", "test/syscalls/linux/socket_unix_unbound_filesystem.cc", "test/syscalls/linux/socket_unix_unbound_seqpacket.cc", "test/syscalls/linux/socket_unix_unbound_stream.cc", "test/syscalls/linux/stat.cc", "test/syscalls/linux/stat_times.cc", "test/syscalls/linux/statfs.cc", "test/syscalls/linux/sticky.cc", "test/syscalls/linux/symlink.cc", "test/syscalls/linux/sync.cc", "test/syscalls/linux/sync_file_range.cc", "test/syscalls/linux/sysinfo.cc", "test/syscalls/linux/syslog.cc", "test/syscalls/linux/sysret.cc", "test/syscalls/linux/tcp_socket.cc", "test/syscalls/linux/temp_umask.h", "test/syscalls/linux/tgkill.cc", "test/syscalls/linux/time.cc", "test/syscalls/linux/timerfd.cc", "test/syscalls/linux/timers.cc", "test/syscalls/linux/tkill.cc", "test/syscalls/linux/truncate.cc", "test/syscalls/linux/udp_bind.cc", "test/syscalls/linux/udp_socket.cc", "test/syscalls/linux/uidgid.cc", "test/syscalls/linux/uname.cc", "test/syscalls/linux/unix_domain_socket_test_util.cc", "test/syscalls/linux/unix_domain_socket_test_util.h", "test/syscalls/linux/unlink.cc", "test/syscalls/linux/unshare.cc", "test/syscalls/linux/utimes.cc", "test/syscalls/linux/vdso.cc", "test/syscalls/linux/vdso_clock_gettime.cc", "test/syscalls/linux/vfork.cc", "test/syscalls/linux/vsyscall.cc", "test/syscalls/linux/wait.cc", "test/syscalls/linux/write.cc", "test/syscalls/syscall_test_runner.go", "test/syscalls/syscall_test_runner.sh", "test/util/capability_util.cc", "test/util/capability_util.h", "test/util/cleanup.h", "test/util/epoll_util.cc", "test/util/epoll_util.h", "test/util/eventfd_util.h", "test/util/file_descriptor.h", "test/util/fs_util.cc", "test/util/fs_util.h", "test/util/fs_util_test.cc", "test/util/logging.cc", "test/util/logging.h", "test/util/memory_util.h", "test/util/mount_util.h", "test/util/multiprocess_util.cc", "test/util/multiprocess_util.h", "test/util/posix_error.cc", "test/util/posix_error.h", "test/util/posix_error_test.cc", "test/util/proc_util.cc", "test/util/proc_util.h", "test/util/proc_util_test.cc", "test/util/rlimit_util.cc", "test/util/rlimit_util.h", "test/util/save_util.cc", "test/util/save_util.h", "test/util/signal_util.cc", "test/util/signal_util.h", "test/util/temp_path.cc", "test/util/temp_path.h", "test/util/test_main.cc", "test/util/test_util.cc", "test/util/test_util.h", "test/util/test_util_test.cc", "test/util/thread_util.h", "test/util/timer_util.cc", "test/util/timer_util.h", "third_party/gvsync/atomicptr_unsafe.go", "third_party/gvsync/atomicptrtest/atomicptr_test.go", "third_party/gvsync/downgradable_rwmutex_test.go", "third_party/gvsync/downgradable_rwmutex_unsafe.go", "third_party/gvsync/gvsync.go", "third_party/gvsync/memmove_unsafe.go", "third_party/gvsync/norace_unsafe.go", "third_party/gvsync/race_unsafe.go", "third_party/gvsync/seqatomic_unsafe.go", "third_party/gvsync/seqatomictest/seqatomic_test.go", "third_party/gvsync/seqcount.go", "third_party/gvsync/seqcount_test.go", "tools/go_generics/generics.go", "tools/go_generics/generics_tests/all_stmts/input.go", "tools/go_generics/generics_tests/all_stmts/output/output.go", "tools/go_generics/generics_tests/all_types/input.go", "tools/go_generics/generics_tests/all_types/lib/lib.go", "tools/go_generics/generics_tests/all_types/output/output.go", "tools/go_generics/generics_tests/consts/input.go", "tools/go_generics/generics_tests/consts/output/output.go", "tools/go_generics/generics_tests/imports/input.go", "tools/go_generics/generics_tests/imports/output/output.go", "tools/go_generics/generics_tests/remove_typedef/input.go", "tools/go_generics/generics_tests/remove_typedef/output/output.go", "tools/go_generics/generics_tests/simple/input.go", "tools/go_generics/generics_tests/simple/output/output.go", "tools/go_generics/globals/globals_visitor.go", "tools/go_generics/globals/scope.go", "tools/go_generics/go_generics_unittest.sh", "tools/go_generics/go_merge/main.go", "tools/go_generics/imports.go", "tools/go_generics/remove.go", "tools/go_generics/rules_tests/template.go", "tools/go_generics/rules_tests/template_test.go", "tools/go_stateify/main.go", "tools/tag_release.sh", "tools/workspace_status.sh", "vdso/barrier.h", "vdso/check_vdso.py", "vdso/compiler.h", "vdso/cycle_clock.h", "vdso/seqlock.h", "vdso/syscalls.h", "vdso/vdso.cc", "vdso/vdso_time.cc", "vdso/vdso_time.h"], 
        )
    ])

@problem(
    id="gvisor-f4ce43e",
    description="""

Task: gvisor-f4ce43e
Bug: Allow and document bug ids in gVisor codebase.

Files to Modify:
  - CONTRIBUTING.md\n  - pkg/cpuid/cpuid_test.go\n  - pkg/dhcp/client.go\n  - pkg/log/glog.go\n  - pkg/metric/metric.go\n  - pkg/segment/set.go\n  - pkg/segment/test/set_functions.go\n  - pkg/sentry/arch/arch.go\n  - pkg/sentry/arch/arch_amd64.go\n  - pkg/sentry/arch/arch_x86.go\n  - pkg/sentry/arch/signal_amd64.go\n  - pkg/sentry/arch/stack.go\n  - pkg/sentry/context/context.go\n  - pkg/sentry/control/proc.go\n  - pkg/sentry/fs/README.md\n  - pkg/sentry/fs/ashmem/area.go\n  - pkg/sentry/fs/binder/binder.go\n  - pkg/sentry/fs/dentry.go\n  - pkg/sentry/fs/dirent.go\n  - pkg/sentry/fs/file.go\n  - pkg/sentry/fs/file_overlay.go\n  - pkg/sentry/fs/fsutil/file.go\n  - pkg/sentry/fs/fsutil/inode_cached.go\n  - pkg/sentry/fs/gofer/cache_policy.go\n  - pkg/sentry/fs/gofer/file.go\n  - pkg/sentry/fs/gofer/file_state.go\n  - pkg/sentry/fs/gofer/handles.go\n  - pkg/sentry/fs/gofer/inode.go\n  - pkg/sentry/fs/gofer/inode_state.go\n  - pkg/sentry/fs/gofer/session.go\n  - pkg/sentry/fs/gofer/session_state.go\n  - pkg/sentry/fs/host/fs.go\n  - pkg/sentry/fs/host/inode.go\n  - pkg/sentry/fs/inode.go\n  - pkg/sentry/fs/inode_operations.go\n  - pkg/sentry/fs/inode_overlay.go\n  - pkg/sentry/fs/mount.go\n  - pkg/sentry/fs/mount_test.go\n  - pkg/sentry/fs/proc/README.md\n  - pkg/sentry/fs/proc/fds.go\n  - pkg/sentry/fs/proc/loadavg.go\n  - pkg/sentry/fs/proc/meminfo.go\n  - pkg/sentry/fs/proc/mounts.go\n  - pkg/sentry/fs/proc/net.go\n  - pkg/sentry/fs/proc/stat.go\n  - pkg/sentry/fs/proc/sys_net.go\n  - pkg/sentry/fs/proc/task.go\n  - pkg/sentry/fs/proc/version.go\n  - pkg/sentry/fs/ramfs/dir.go\n  - pkg/sentry/fs/tmpfs/fs.go\n  - pkg/sentry/fs/tmpfs/inode_file.go\n  - pkg/sentry/fs/tmpfs/tmpfs.go\n  - pkg/sentry/fs/tty/dir.go\n  - pkg/sentry/fs/tty/fs.go\n  - pkg/sentry/fs/tty/master.go\n  - pkg/sentry/fs/tty/slave.go\n  - pkg/sentry/kernel/auth/credentials.go\n  - pkg/sentry/kernel/auth/user_namespace.go\n  - pkg/sentry/kernel/pending_signals.go\n  - pkg/sentry/kernel/ptrace.go\n  - pkg/sentry/kernel/rseq.go\n  - pkg/sentry/kernel/sched/cpuset.go\n  - pkg/sentry/kernel/semaphore/semaphore.go\n  - pkg/sentry/kernel/shm/shm.go\n  - pkg/sentry/kernel/syscalls.go\n  - pkg/sentry/kernel/task_context.go\n  - pkg/sentry/kernel/task_exec.go\n  - pkg/sentry/kernel/task_exit.go\n  - pkg/sentry/kernel/task_identity.go\n  - pkg/sentry/kernel/task_run.go\n  - pkg/sentry/kernel/task_signals.go\n  - pkg/sentry/kernel/task_stop.go\n  - pkg/sentry/loader/loader.go\n  - pkg/sentry/loader/vdso.go\n  - pkg/sentry/memmap/memmap.go\n  - pkg/sentry/mm/aio_context.go\n  - pkg/sentry/mm/procfs.go\n  - pkg/sentry/mm/special_mappable.go\n  - pkg/sentry/mm/syscalls.go\n  - pkg/sentry/mm/vma.go\n  - pkg/sentry/platform/kvm/kvm_amd64_unsafe.go\n  - pkg/sentry/platform/platform.go\n  - pkg/sentry/platform/ptrace/subprocess.go\n  - pkg/sentry/platform/ring0/x86.go\n  - pkg/sentry/sighandling/sighandling.go\n  - pkg/sentry/sighandling/sighandling_unsafe.go\n  - pkg/sentry/socket/epsocket/epsocket.go\n  - pkg/sentry/socket/epsocket/save_restore.go\n  - pkg/sentry/socket/epsocket/stack.go\n  - pkg/sentry/socket/hostinet/socket.go\n  - pkg/sentry/socket/netlink/route/protocol.go\n  - pkg/sentry/socket/netlink/socket.go\n  - pkg/sentry/socket/rpcinet/conn/conn.go\n  - pkg/sentry/socket/rpcinet/notifier/notifier.go\n  - pkg/sentry/socket/rpcinet/socket.go\n  - pkg/sentry/socket/rpcinet/syscall_rpc.proto\n  - pkg/sentry/strace/strace.go\n  - pkg/sentry/syscalls/linux/error.go\n  - pkg/sentry/syscalls/linux/linux64.go\n  - pkg/sentry/syscalls/linux/sys_aio.go\n  - pkg/sentry/syscalls/linux/sys_file.go\n  - pkg/sentry/syscalls/linux/sys_mmap.go\n  - pkg/sentry/syscalls/linux/sys_read.go\n  - pkg/sentry/syscalls/linux/sys_socket.go\n  - pkg/sentry/syscalls/linux/sys_thread.go\n  - pkg/sentry/syscalls/linux/sys_write.go\n  - pkg/sentry/time/calibrated_clock.go\n  - pkg/sentry/time/parameters.go\n  - pkg/sentry/usermem/usermem.go\n  - pkg/sentry/watchdog/watchdog.go\n  - pkg/syserr/syserr.go\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_global_state.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/raw/raw.go\n  - pkg/tcpip/transport/tcp/BUILD\n  - pkg/unet/unet.go\n  - pkg/unet/unet_test.go\n  - runsc/boot/controller.go\n  - runsc/boot/fs.go\n  - runsc/boot/loader.go\n  - runsc/cmd/checkpoint.go\n  - runsc/container/container.go\n  - runsc/container/container_test.go\n  - runsc/sandbox/sandbox.go\n  - runsc/specutils/specutils.go\n  - test/syscalls/BUILD\n  - test/syscalls/build_defs.bzl\n  - test/syscalls/linux/32bit.cc\n  - test/syscalls/linux/aio.cc\n  - test/syscalls/linux/chmod.cc\n  - test/syscalls/linux/epoll.cc\n  - test/syscalls/linux/exec_binary.cc\n  - test/syscalls/linux/file_base.h\n  - test/syscalls/linux/ioctl.cc\n  - test/syscalls/linux/ip_socket_test_util.cc\n  - test/syscalls/linux/lseek.cc\n  - test/syscalls/linux/mkdir.cc\n  - test/syscalls/linux/mmap.cc\n  - test/syscalls/linux/open.cc\n  - test/syscalls/linux/partial_bad_buffer.cc\n  - test/syscalls/linux/pipe.cc\n  - test/syscalls/linux/proc.cc\n  - test/syscalls/linux/proc_pid_smaps.cc\n  - test/syscalls/linux/ptrace.cc\n  - test/syscalls/linux/pwrite64.cc\n  - test/syscalls/linux/readv_socket.cc\n  - test/syscalls/linux/rtsignal.cc\n  - test/syscalls/linux/socket_inet_loopback.cc\n  - test/syscalls/linux/socket_ipv4_udp_unbound_external_networking.cc\n  - test/syscalls/linux/socket_netlink_route.cc\n  - test/syscalls/linux/socket_stream_blocking.cc\n  - test/syscalls/linux/socket_test_util.cc\n  - test/syscalls/linux/socket_unix.cc\n  - test/syscalls/linux/socket_unix_dgram.cc\n  - test/syscalls/linux/socket_unix_dgram_non_blocking.cc\n  - test/syscalls/linux/socket_unix_non_stream.cc\n  - test/syscalls/linux/socket_unix_unbound_seqpacket.cc\n  - test/syscalls/linux/socket_unix_unbound_stream.cc\n  - test/syscalls/linux/stat.cc\n  - test/syscalls/linux/stat_times.cc\n  - test/syscalls/linux/tcp_socket.cc\n  - test/syscalls/linux/tkill.cc\n  - test/syscalls/linux/udp_bind.cc\n  - test/syscalls/linux/uidgid.cc\n  - test/syscalls/linux/utimes.cc\n  - test/syscalls/linux/wait.cc\n  - test/syscalls/linux/write.cc\n  - third_party/gvsync/downgradable_rwmutex_unsafe.go\n  - vdso/cycle_clock.h\n  - vdso/vdso_amd64.lds\n  - vdso/vdso_arm64.lds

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="38e627644756400413fffe7222cdd5200dc4eccf",
    test="f4ce43e1f426148d99c28c1b0e5c43ddda17a8cb", 
    golden="f4ce43e1f426148d99c28c1b0e5c43ddda17a8cb",
)
def gvisor_f4ce43e(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="38e627644756400413fffe7222cdd5200dc4eccf",
            test="f4ce43e1f426148d99c28c1b0e5c43ddda17a8cb", 
            golden="f4ce43e1f426148d99c28c1b0e5c43ddda17a8cb",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["CONTRIBUTING.md", "pkg/cpuid/cpuid_test.go", "pkg/dhcp/client.go", "pkg/log/glog.go", "pkg/metric/metric.go", "pkg/segment/set.go", "pkg/segment/test/set_functions.go", "pkg/sentry/arch/arch.go", "pkg/sentry/arch/arch_amd64.go", "pkg/sentry/arch/arch_x86.go", "pkg/sentry/arch/signal_amd64.go", "pkg/sentry/arch/stack.go", "pkg/sentry/context/context.go", "pkg/sentry/control/proc.go", "pkg/sentry/fs/README.md", "pkg/sentry/fs/ashmem/area.go", "pkg/sentry/fs/binder/binder.go", "pkg/sentry/fs/dentry.go", "pkg/sentry/fs/dirent.go", "pkg/sentry/fs/file.go", "pkg/sentry/fs/file_overlay.go", "pkg/sentry/fs/fsutil/file.go", "pkg/sentry/fs/fsutil/inode_cached.go", "pkg/sentry/fs/gofer/cache_policy.go", "pkg/sentry/fs/gofer/file.go", "pkg/sentry/fs/gofer/file_state.go", "pkg/sentry/fs/gofer/handles.go", "pkg/sentry/fs/gofer/inode.go", "pkg/sentry/fs/gofer/inode_state.go", "pkg/sentry/fs/gofer/session.go", "pkg/sentry/fs/gofer/session_state.go", "pkg/sentry/fs/host/fs.go", "pkg/sentry/fs/host/inode.go", "pkg/sentry/fs/inode.go", "pkg/sentry/fs/inode_operations.go", "pkg/sentry/fs/inode_overlay.go", "pkg/sentry/fs/mount.go", "pkg/sentry/fs/mount_test.go", "pkg/sentry/fs/proc/README.md", "pkg/sentry/fs/proc/fds.go", "pkg/sentry/fs/proc/loadavg.go", "pkg/sentry/fs/proc/meminfo.go", "pkg/sentry/fs/proc/mounts.go", "pkg/sentry/fs/proc/net.go", "pkg/sentry/fs/proc/stat.go", "pkg/sentry/fs/proc/sys_net.go", "pkg/sentry/fs/proc/task.go", "pkg/sentry/fs/proc/version.go", "pkg/sentry/fs/ramfs/dir.go", "pkg/sentry/fs/tmpfs/fs.go", "pkg/sentry/fs/tmpfs/inode_file.go", "pkg/sentry/fs/tmpfs/tmpfs.go", "pkg/sentry/fs/tty/dir.go", "pkg/sentry/fs/tty/fs.go", "pkg/sentry/fs/tty/master.go", "pkg/sentry/fs/tty/slave.go", "pkg/sentry/kernel/auth/credentials.go", "pkg/sentry/kernel/auth/user_namespace.go", "pkg/sentry/kernel/pending_signals.go", "pkg/sentry/kernel/ptrace.go", "pkg/sentry/kernel/rseq.go", "pkg/sentry/kernel/sched/cpuset.go", "pkg/sentry/kernel/semaphore/semaphore.go", "pkg/sentry/kernel/shm/shm.go", "pkg/sentry/kernel/syscalls.go", "pkg/sentry/kernel/task_context.go", "pkg/sentry/kernel/task_exec.go", "pkg/sentry/kernel/task_exit.go", "pkg/sentry/kernel/task_identity.go", "pkg/sentry/kernel/task_run.go", "pkg/sentry/kernel/task_signals.go", "pkg/sentry/kernel/task_stop.go", "pkg/sentry/loader/loader.go", "pkg/sentry/loader/vdso.go", "pkg/sentry/memmap/memmap.go", "pkg/sentry/mm/aio_context.go", "pkg/sentry/mm/procfs.go", "pkg/sentry/mm/special_mappable.go", "pkg/sentry/mm/syscalls.go", "pkg/sentry/mm/vma.go", "pkg/sentry/platform/kvm/kvm_amd64_unsafe.go", "pkg/sentry/platform/platform.go", "pkg/sentry/platform/ptrace/subprocess.go", "pkg/sentry/platform/ring0/x86.go", "pkg/sentry/sighandling/sighandling.go", "pkg/sentry/sighandling/sighandling_unsafe.go", "pkg/sentry/socket/epsocket/epsocket.go", "pkg/sentry/socket/epsocket/save_restore.go", "pkg/sentry/socket/epsocket/stack.go", "pkg/sentry/socket/hostinet/socket.go", "pkg/sentry/socket/netlink/route/protocol.go", "pkg/sentry/socket/netlink/socket.go", "pkg/sentry/socket/rpcinet/conn/conn.go", "pkg/sentry/socket/rpcinet/notifier/notifier.go", "pkg/sentry/socket/rpcinet/socket.go", "pkg/sentry/socket/rpcinet/syscall_rpc.proto", "pkg/sentry/strace/strace.go", "pkg/sentry/syscalls/linux/error.go", "pkg/sentry/syscalls/linux/linux64.go", "pkg/sentry/syscalls/linux/sys_aio.go", "pkg/sentry/syscalls/linux/sys_file.go", "pkg/sentry/syscalls/linux/sys_mmap.go", "pkg/sentry/syscalls/linux/sys_read.go", "pkg/sentry/syscalls/linux/sys_socket.go", "pkg/sentry/syscalls/linux/sys_thread.go", "pkg/sentry/syscalls/linux/sys_write.go", "pkg/sentry/time/calibrated_clock.go", "pkg/sentry/time/parameters.go", "pkg/sentry/usermem/usermem.go", "pkg/sentry/watchdog/watchdog.go", "pkg/syserr/syserr.go", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_global_state.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/raw/raw.go", "pkg/tcpip/transport/tcp/BUILD", "pkg/unet/unet.go", "pkg/unet/unet_test.go", "runsc/boot/controller.go", "runsc/boot/fs.go", "runsc/boot/loader.go", "runsc/cmd/checkpoint.go", "runsc/container/container.go", "runsc/container/container_test.go", "runsc/sandbox/sandbox.go", "runsc/specutils/specutils.go", "test/syscalls/BUILD", "test/syscalls/build_defs.bzl", "test/syscalls/linux/32bit.cc", "test/syscalls/linux/aio.cc", "test/syscalls/linux/chmod.cc", "test/syscalls/linux/epoll.cc", "test/syscalls/linux/exec_binary.cc", "test/syscalls/linux/file_base.h", "test/syscalls/linux/ioctl.cc", "test/syscalls/linux/ip_socket_test_util.cc", "test/syscalls/linux/lseek.cc", "test/syscalls/linux/mkdir.cc", "test/syscalls/linux/mmap.cc", "test/syscalls/linux/open.cc", "test/syscalls/linux/partial_bad_buffer.cc", "test/syscalls/linux/pipe.cc", "test/syscalls/linux/proc.cc", "test/syscalls/linux/proc_pid_smaps.cc", "test/syscalls/linux/ptrace.cc", "test/syscalls/linux/pwrite64.cc", "test/syscalls/linux/readv_socket.cc", "test/syscalls/linux/rtsignal.cc", "test/syscalls/linux/socket_inet_loopback.cc", "test/syscalls/linux/socket_ipv4_udp_unbound_external_networking.cc", "test/syscalls/linux/socket_netlink_route.cc", "test/syscalls/linux/socket_stream_blocking.cc", "test/syscalls/linux/socket_test_util.cc", "test/syscalls/linux/socket_unix.cc", "test/syscalls/linux/socket_unix_dgram.cc", "test/syscalls/linux/socket_unix_dgram_non_blocking.cc", "test/syscalls/linux/socket_unix_non_stream.cc", "test/syscalls/linux/socket_unix_unbound_seqpacket.cc", "test/syscalls/linux/socket_unix_unbound_stream.cc", "test/syscalls/linux/stat.cc", "test/syscalls/linux/stat_times.cc", "test/syscalls/linux/tcp_socket.cc", "test/syscalls/linux/tkill.cc", "test/syscalls/linux/udp_bind.cc", "test/syscalls/linux/uidgid.cc", "test/syscalls/linux/utimes.cc", "test/syscalls/linux/wait.cc", "test/syscalls/linux/write.cc", "third_party/gvsync/downgradable_rwmutex_unsafe.go", "vdso/cycle_clock.h", "vdso/vdso_amd64.lds", "vdso/vdso_arm64.lds"], 
        )
    ])

@problem(
    id="gvisor-c17ea8c",
    description="""

Task: gvisor-c17ea8c
Bug: Block for link address resolution

Files to Modify:
  - pkg/dhcp/client.go\n  - pkg/dhcp/server.go\n  - pkg/sentry/socket/epsocket/epsocket.go\n  - pkg/tcpip/adapters/gonet/gonet.go\n  - pkg/tcpip/network/ipv6/icmp_test.go\n  - pkg/tcpip/sample/tun_tcp_connect/main.go\n  - pkg/tcpip/stack/linkaddrcache.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/transport/ping/endpoint.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/tcp_timestamp_test.go\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/udp_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="cf226d48ce8c49409049e03ed405366db9fc2a04",
    test="c17ea8c6e20f58510b063f064d45608792a014e4", 
    golden="c17ea8c6e20f58510b063f064d45608792a014e4",
)
def gvisor_c17ea8c(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="cf226d48ce8c49409049e03ed405366db9fc2a04",
            test="c17ea8c6e20f58510b063f064d45608792a014e4", 
            golden="c17ea8c6e20f58510b063f064d45608792a014e4",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/dhcp/client.go", "pkg/dhcp/server.go", "pkg/sentry/socket/epsocket/epsocket.go", "pkg/tcpip/adapters/gonet/gonet.go", "pkg/tcpip/network/ipv6/icmp_test.go", "pkg/tcpip/sample/tun_tcp_connect/main.go", "pkg/tcpip/stack/linkaddrcache.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/transport/ping/endpoint.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/tcp_timestamp_test.go", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/udp_test.go"], 
        )
    ])

@problem(
    id="gvisor-bf0fa09",
    description="""

Task: gvisor-bf0fa09
Bug: Switch netstack licenses to Apache 2.0.

Files to Modify:
  - pkg/dhcp/BUILD\n  - pkg/dhcp/client.go\n  - pkg/dhcp/dhcp.go\n  - pkg/dhcp/dhcp_test.go\n  - pkg/dhcp/server.go\n  - pkg/gate/BUILD\n  - pkg/gate/gate.go\n  - pkg/gate/gate_test.go\n  - pkg/ilist/BUILD\n  - pkg/ilist/list.go\n  - pkg/ilist/list_test.go\n  - pkg/sleep/BUILD\n  - pkg/sleep/commit_amd64.s\n  - pkg/sleep/commit_arm64.s\n  - pkg/sleep/commit_asm.go\n  - pkg/sleep/commit_noasm.go\n  - pkg/sleep/sleep_test.go\n  - pkg/sleep/sleep_unsafe.go\n  - pkg/tcpip/BUILD\n  - pkg/tcpip/adapters/gonet/BUILD\n  - pkg/tcpip/adapters/gonet/gonet.go\n  - pkg/tcpip/adapters/gonet/gonet_test.go\n  - pkg/tcpip/buffer/BUILD\n  - pkg/tcpip/buffer/prependable.go\n  - pkg/tcpip/buffer/view.go\n  - pkg/tcpip/buffer/view_test.go\n  - pkg/tcpip/checker/BUILD\n  - pkg/tcpip/checker/checker.go\n  - pkg/tcpip/header/BUILD\n  - pkg/tcpip/header/arp.go\n  - pkg/tcpip/header/checksum.go\n  - pkg/tcpip/header/eth.go\n  - pkg/tcpip/header/gue.go\n  - pkg/tcpip/header/icmpv4.go\n  - pkg/tcpip/header/icmpv6.go\n  - pkg/tcpip/header/interfaces.go\n  - pkg/tcpip/header/ipv4.go\n  - pkg/tcpip/header/ipv6.go\n  - pkg/tcpip/header/ipv6_fragment.go\n  - pkg/tcpip/header/ipversion_test.go\n  - pkg/tcpip/header/tcp.go\n  - pkg/tcpip/header/tcp_test.go\n  - pkg/tcpip/header/udp.go\n  - pkg/tcpip/link/channel/BUILD\n  - pkg/tcpip/link/channel/channel.go\n  - pkg/tcpip/link/fdbased/BUILD\n  - pkg/tcpip/link/fdbased/endpoint.go\n  - pkg/tcpip/link/fdbased/endpoint_test.go\n  - pkg/tcpip/link/loopback/BUILD\n  - pkg/tcpip/link/loopback/loopback.go\n  - pkg/tcpip/link/rawfile/BUILD\n  - pkg/tcpip/link/rawfile/blockingpoll_amd64.s\n  - pkg/tcpip/link/rawfile/blockingpoll_unsafe.go\n  - pkg/tcpip/link/rawfile/blockingpoll_unsafe_amd64.go\n  - pkg/tcpip/link/rawfile/errors.go\n  - pkg/tcpip/link/rawfile/rawfile_unsafe.go\n  - pkg/tcpip/link/sharedmem/BUILD\n  - pkg/tcpip/link/sharedmem/pipe/BUILD\n  - pkg/tcpip/link/sharedmem/pipe/pipe.go\n  - pkg/tcpip/link/sharedmem/pipe/pipe_test.go\n  - pkg/tcpip/link/sharedmem/pipe/pipe_unsafe.go\n  - pkg/tcpip/link/sharedmem/pipe/rx.go\n  - pkg/tcpip/link/sharedmem/pipe/tx.go\n  - pkg/tcpip/link/sharedmem/queue/BUILD\n  - pkg/tcpip/link/sharedmem/queue/queue_test.go\n  - pkg/tcpip/link/sharedmem/queue/rx.go\n  - pkg/tcpip/link/sharedmem/queue/tx.go\n  - pkg/tcpip/link/sharedmem/rx.go\n  - pkg/tcpip/link/sharedmem/sharedmem.go\n  - pkg/tcpip/link/sharedmem/sharedmem_test.go\n  - pkg/tcpip/link/sharedmem/sharedmem_unsafe.go\n  - pkg/tcpip/link/sharedmem/tx.go\n  - pkg/tcpip/link/sniffer/BUILD\n  - pkg/tcpip/link/sniffer/pcap.go\n  - pkg/tcpip/link/sniffer/sniffer.go\n  - pkg/tcpip/link/tun/BUILD\n  - pkg/tcpip/link/tun/tun_unsafe.go\n  - pkg/tcpip/link/waitable/BUILD\n  - pkg/tcpip/link/waitable/waitable.go\n  - pkg/tcpip/link/waitable/waitable_test.go\n  - pkg/tcpip/network/BUILD\n  - pkg/tcpip/network/arp/BUILD\n  - pkg/tcpip/network/arp/arp.go\n  - pkg/tcpip/network/arp/arp_test.go\n  - pkg/tcpip/network/fragmentation/BUILD\n  - pkg/tcpip/network/fragmentation/frag_heap.go\n  - pkg/tcpip/network/fragmentation/frag_heap_test.go\n  - pkg/tcpip/network/fragmentation/fragmentation.go\n  - pkg/tcpip/network/fragmentation/fragmentation_test.go\n  - pkg/tcpip/network/fragmentation/reassembler.go\n  - pkg/tcpip/network/fragmentation/reassembler_test.go\n  - pkg/tcpip/network/hash/BUILD\n  - pkg/tcpip/network/hash/hash.go\n  - pkg/tcpip/network/ip_test.go\n  - pkg/tcpip/network/ipv4/BUILD\n  - pkg/tcpip/network/ipv4/icmp.go\n  - pkg/tcpip/network/ipv4/ipv4.go\n  - pkg/tcpip/network/ipv6/BUILD\n  - pkg/tcpip/network/ipv6/icmp.go\n  - pkg/tcpip/network/ipv6/ipv6.go\n  - pkg/tcpip/ports/BUILD\n  - pkg/tcpip/ports/ports.go\n  - pkg/tcpip/ports/ports_test.go\n  - pkg/tcpip/sample/tun_tcp_connect/BUILD\n  - pkg/tcpip/sample/tun_tcp_connect/main.go\n  - pkg/tcpip/sample/tun_tcp_echo/BUILD\n  - pkg/tcpip/sample/tun_tcp_echo/main.go\n  - pkg/tcpip/seqnum/BUILD\n  - pkg/tcpip/seqnum/seqnum.go\n  - pkg/tcpip/stack/BUILD\n  - pkg/tcpip/stack/linkaddrcache.go\n  - pkg/tcpip/stack/linkaddrcache_test.go\n  - pkg/tcpip/stack/nic.go\n  - pkg/tcpip/stack/registration.go\n  - pkg/tcpip/stack/route.go\n  - pkg/tcpip/stack/stack.go\n  - pkg/tcpip/stack/stack_global_state.go\n  - pkg/tcpip/stack/stack_test.go\n  - pkg/tcpip/stack/transport_demuxer.go\n  - pkg/tcpip/stack/transport_test.go\n  - pkg/tcpip/tcpip.go\n  - pkg/tcpip/tcpip_test.go\n  - pkg/tcpip/transport/ping/BUILD\n  - pkg/tcpip/transport/ping/endpoint.go\n  - pkg/tcpip/transport/ping/endpoint_state.go\n  - pkg/tcpip/transport/ping/protocol.go\n  - pkg/tcpip/transport/queue/BUILD\n  - pkg/tcpip/transport/queue/queue.go\n  - pkg/tcpip/transport/tcp/BUILD\n  - pkg/tcpip/transport/tcp/accept.go\n  - pkg/tcpip/transport/tcp/connect.go\n  - pkg/tcpip/transport/tcp/dual_stack_test.go\n  - pkg/tcpip/transport/tcp/endpoint.go\n  - pkg/tcpip/transport/tcp/endpoint_state.go\n  - pkg/tcpip/transport/tcp/forwarder.go\n  - pkg/tcpip/transport/tcp/protocol.go\n  - pkg/tcpip/transport/tcp/rcv.go\n  - pkg/tcpip/transport/tcp/sack.go\n  - pkg/tcpip/transport/tcp/segment.go\n  - pkg/tcpip/transport/tcp/segment_heap.go\n  - pkg/tcpip/transport/tcp/segment_queue.go\n  - pkg/tcpip/transport/tcp/snd.go\n  - pkg/tcpip/transport/tcp/tcp_sack_test.go\n  - pkg/tcpip/transport/tcp/tcp_test.go\n  - pkg/tcpip/transport/tcp/tcp_timestamp_test.go\n  - pkg/tcpip/transport/tcp/testing/context/BUILD\n  - pkg/tcpip/transport/tcp/testing/context/context.go\n  - pkg/tcpip/transport/tcp/timer.go\n  - pkg/tcpip/transport/tcpconntrack/BUILD\n  - pkg/tcpip/transport/tcpconntrack/tcp_conntrack.go\n  - pkg/tcpip/transport/tcpconntrack/tcp_conntrack_test.go\n  - pkg/tcpip/transport/udp/BUILD\n  - pkg/tcpip/transport/udp/endpoint.go\n  - pkg/tcpip/transport/udp/endpoint_state.go\n  - pkg/tcpip/transport/udp/protocol.go\n  - pkg/tcpip/transport/udp/udp_test.go\n  - pkg/tcpip/transport/unix/BUILD\n  - pkg/tcpip/transport/unix/connectioned.go\n  - pkg/tcpip/transport/unix/connectioned_state.go\n  - pkg/tcpip/transport/unix/connectionless.go\n  - pkg/tcpip/transport/unix/unix.go\n  - pkg/tmutex/BUILD\n  - pkg/tmutex/tmutex.go\n  - pkg/tmutex/tmutex_test.go\n  - pkg/waiter/BUILD\n  - pkg/waiter/waiter.go\n  - pkg/waiter/waiter_test.go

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
    difficulty="hard",
    task_type="coding",
    review_level="no-review",
    base="0dedac637ff9f6f7a0556d42d90787584a4051da",
    test="bf0fa0953763035df6af6fdf7eab3b8c163d90e0", 
    golden="bf0fa0953763035df6af6fdf7eab3b8c163d90e0",
)
def gvisor_bf0fa09(state: EnvironmentState) -> Grade:
    return Grade.from_subscores([
        AgentPatchGrader.grade(
            state=state,
            weight=1.0,
            base="0dedac637ff9f6f7a0556d42d90787584a4051da",
            test="bf0fa0953763035df6af6fdf7eab3b8c163d90e0", 
            golden="bf0fa0953763035df6af6fdf7eab3b8c163d90e0",
            # Passing the list of files helps the grader know what to reset/check
            jest_test_files=["pkg/dhcp/BUILD", "pkg/dhcp/client.go", "pkg/dhcp/dhcp.go", "pkg/dhcp/dhcp_test.go", "pkg/dhcp/server.go", "pkg/gate/BUILD", "pkg/gate/gate.go", "pkg/gate/gate_test.go", "pkg/ilist/BUILD", "pkg/ilist/list.go", "pkg/ilist/list_test.go", "pkg/sleep/BUILD", "pkg/sleep/commit_amd64.s", "pkg/sleep/commit_arm64.s", "pkg/sleep/commit_asm.go", "pkg/sleep/commit_noasm.go", "pkg/sleep/sleep_test.go", "pkg/sleep/sleep_unsafe.go", "pkg/tcpip/BUILD", "pkg/tcpip/adapters/gonet/BUILD", "pkg/tcpip/adapters/gonet/gonet.go", "pkg/tcpip/adapters/gonet/gonet_test.go", "pkg/tcpip/buffer/BUILD", "pkg/tcpip/buffer/prependable.go", "pkg/tcpip/buffer/view.go", "pkg/tcpip/buffer/view_test.go", "pkg/tcpip/checker/BUILD", "pkg/tcpip/checker/checker.go", "pkg/tcpip/header/BUILD", "pkg/tcpip/header/arp.go", "pkg/tcpip/header/checksum.go", "pkg/tcpip/header/eth.go", "pkg/tcpip/header/gue.go", "pkg/tcpip/header/icmpv4.go", "pkg/tcpip/header/icmpv6.go", "pkg/tcpip/header/interfaces.go", "pkg/tcpip/header/ipv4.go", "pkg/tcpip/header/ipv6.go", "pkg/tcpip/header/ipv6_fragment.go", "pkg/tcpip/header/ipversion_test.go", "pkg/tcpip/header/tcp.go", "pkg/tcpip/header/tcp_test.go", "pkg/tcpip/header/udp.go", "pkg/tcpip/link/channel/BUILD", "pkg/tcpip/link/channel/channel.go", "pkg/tcpip/link/fdbased/BUILD", "pkg/tcpip/link/fdbased/endpoint.go", "pkg/tcpip/link/fdbased/endpoint_test.go", "pkg/tcpip/link/loopback/BUILD", "pkg/tcpip/link/loopback/loopback.go", "pkg/tcpip/link/rawfile/BUILD", "pkg/tcpip/link/rawfile/blockingpoll_amd64.s", "pkg/tcpip/link/rawfile/blockingpoll_unsafe.go", "pkg/tcpip/link/rawfile/blockingpoll_unsafe_amd64.go", "pkg/tcpip/link/rawfile/errors.go", "pkg/tcpip/link/rawfile/rawfile_unsafe.go", "pkg/tcpip/link/sharedmem/BUILD", "pkg/tcpip/link/sharedmem/pipe/BUILD", "pkg/tcpip/link/sharedmem/pipe/pipe.go", "pkg/tcpip/link/sharedmem/pipe/pipe_test.go", "pkg/tcpip/link/sharedmem/pipe/pipe_unsafe.go", "pkg/tcpip/link/sharedmem/pipe/rx.go", "pkg/tcpip/link/sharedmem/pipe/tx.go", "pkg/tcpip/link/sharedmem/queue/BUILD", "pkg/tcpip/link/sharedmem/queue/queue_test.go", "pkg/tcpip/link/sharedmem/queue/rx.go", "pkg/tcpip/link/sharedmem/queue/tx.go", "pkg/tcpip/link/sharedmem/rx.go", "pkg/tcpip/link/sharedmem/sharedmem.go", "pkg/tcpip/link/sharedmem/sharedmem_test.go", "pkg/tcpip/link/sharedmem/sharedmem_unsafe.go", "pkg/tcpip/link/sharedmem/tx.go", "pkg/tcpip/link/sniffer/BUILD", "pkg/tcpip/link/sniffer/pcap.go", "pkg/tcpip/link/sniffer/sniffer.go", "pkg/tcpip/link/tun/BUILD", "pkg/tcpip/link/tun/tun_unsafe.go", "pkg/tcpip/link/waitable/BUILD", "pkg/tcpip/link/waitable/waitable.go", "pkg/tcpip/link/waitable/waitable_test.go", "pkg/tcpip/network/BUILD", "pkg/tcpip/network/arp/BUILD", "pkg/tcpip/network/arp/arp.go", "pkg/tcpip/network/arp/arp_test.go", "pkg/tcpip/network/fragmentation/BUILD", "pkg/tcpip/network/fragmentation/frag_heap.go", "pkg/tcpip/network/fragmentation/frag_heap_test.go", "pkg/tcpip/network/fragmentation/fragmentation.go", "pkg/tcpip/network/fragmentation/fragmentation_test.go", "pkg/tcpip/network/fragmentation/reassembler.go", "pkg/tcpip/network/fragmentation/reassembler_test.go", "pkg/tcpip/network/hash/BUILD", "pkg/tcpip/network/hash/hash.go", "pkg/tcpip/network/ip_test.go", "pkg/tcpip/network/ipv4/BUILD", "pkg/tcpip/network/ipv4/icmp.go", "pkg/tcpip/network/ipv4/ipv4.go", "pkg/tcpip/network/ipv6/BUILD", "pkg/tcpip/network/ipv6/icmp.go", "pkg/tcpip/network/ipv6/ipv6.go", "pkg/tcpip/ports/BUILD", "pkg/tcpip/ports/ports.go", "pkg/tcpip/ports/ports_test.go", "pkg/tcpip/sample/tun_tcp_connect/BUILD", "pkg/tcpip/sample/tun_tcp_connect/main.go", "pkg/tcpip/sample/tun_tcp_echo/BUILD", "pkg/tcpip/sample/tun_tcp_echo/main.go", "pkg/tcpip/seqnum/BUILD", "pkg/tcpip/seqnum/seqnum.go", "pkg/tcpip/stack/BUILD", "pkg/tcpip/stack/linkaddrcache.go", "pkg/tcpip/stack/linkaddrcache_test.go", "pkg/tcpip/stack/nic.go", "pkg/tcpip/stack/registration.go", "pkg/tcpip/stack/route.go", "pkg/tcpip/stack/stack.go", "pkg/tcpip/stack/stack_global_state.go", "pkg/tcpip/stack/stack_test.go", "pkg/tcpip/stack/transport_demuxer.go", "pkg/tcpip/stack/transport_test.go", "pkg/tcpip/tcpip.go", "pkg/tcpip/tcpip_test.go", "pkg/tcpip/transport/ping/BUILD", "pkg/tcpip/transport/ping/endpoint.go", "pkg/tcpip/transport/ping/endpoint_state.go", "pkg/tcpip/transport/ping/protocol.go", "pkg/tcpip/transport/queue/BUILD", "pkg/tcpip/transport/queue/queue.go", "pkg/tcpip/transport/tcp/BUILD", "pkg/tcpip/transport/tcp/accept.go", "pkg/tcpip/transport/tcp/connect.go", "pkg/tcpip/transport/tcp/dual_stack_test.go", "pkg/tcpip/transport/tcp/endpoint.go", "pkg/tcpip/transport/tcp/endpoint_state.go", "pkg/tcpip/transport/tcp/forwarder.go", "pkg/tcpip/transport/tcp/protocol.go", "pkg/tcpip/transport/tcp/rcv.go", "pkg/tcpip/transport/tcp/sack.go", "pkg/tcpip/transport/tcp/segment.go", "pkg/tcpip/transport/tcp/segment_heap.go", "pkg/tcpip/transport/tcp/segment_queue.go", "pkg/tcpip/transport/tcp/snd.go", "pkg/tcpip/transport/tcp/tcp_sack_test.go", "pkg/tcpip/transport/tcp/tcp_test.go", "pkg/tcpip/transport/tcp/tcp_timestamp_test.go", "pkg/tcpip/transport/tcp/testing/context/BUILD", "pkg/tcpip/transport/tcp/testing/context/context.go", "pkg/tcpip/transport/tcp/timer.go", "pkg/tcpip/transport/tcpconntrack/BUILD", "pkg/tcpip/transport/tcpconntrack/tcp_conntrack.go", "pkg/tcpip/transport/tcpconntrack/tcp_conntrack_test.go", "pkg/tcpip/transport/udp/BUILD", "pkg/tcpip/transport/udp/endpoint.go", "pkg/tcpip/transport/udp/endpoint_state.go", "pkg/tcpip/transport/udp/protocol.go", "pkg/tcpip/transport/udp/udp_test.go", "pkg/tcpip/transport/unix/BUILD", "pkg/tcpip/transport/unix/connectioned.go", "pkg/tcpip/transport/unix/connectioned_state.go", "pkg/tcpip/transport/unix/connectionless.go", "pkg/tcpip/transport/unix/unix.go", "pkg/tmutex/BUILD", "pkg/tmutex/tmutex.go", "pkg/tmutex/tmutex_test.go", "pkg/waiter/BUILD", "pkg/waiter/waiter.go", "pkg/waiter/waiter_test.go"], 
        )
    ])
