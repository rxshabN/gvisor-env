FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    git \
    sudo \
    curl \
    wget \
    build-essential \
    ca-certificates \
    python3 \
    python3-pip \
    python3-venv \
    apt-transport-https \
    gnupg \
    clang \
    llvm \
    libbpf-dev \
    libseccomp-dev \
    pkg-config \
    gcc-aarch64-linux-gnu \
    g++-aarch64-linux-gnu \
    libc6-dev-arm64-cross \
    libc6-dev-i386 \
    linux-headers-generic \
    && rm -rf /var/lib/apt/lists/*

# 2. Install Go & Bazel
RUN curl -L https://go.dev/dl/go1.22.5.linux-amd64.tar.gz -o go.tar.gz && \
    tar -C /usr/local -xzf go.tar.gz && rm go.tar.gz
ENV PATH=$PATH:/usr/local/go/bin:/usr/local/bin

RUN curl -fsSL https://github.com/bazelbuild/bazelisk/releases/download/v1.19.0/bazelisk-linux-amd64 -o /usr/local/bin/bazel && \
    chmod +x /usr/local/bin/bazel

# 3. User Setup
RUN id -u ubuntu &>/dev/null || useradd -m -s /bin/bash ubuntu
ENV GOPATH=/home/ubuntu/go
ENV GOCACHE=/home/ubuntu/.cache/go-build
ENV PATH=$PATH:$GOPATH/bin
ENV HOME=/home/ubuntu
RUN mkdir -p $GOPATH $GOCACHE /home/ubuntu/.cache/bazel /home/ubuntu/.cache/bazel-disk && \
    chown -R ubuntu:ubuntu /home/ubuntu

# 4. Clone & Checkout SPECIFIC COMMIT (Baking the Buggy State)
WORKDIR /home/ubuntu/repo
RUN git clone https://github.com/google/gvisor.git . && \
    git checkout d693cf4637f2127cb69c8fcb516f935a97433807 && \
    chown -R ubuntu:ubuntu /home/ubuntu/repo

# 5. Configure Bazel (Legacy Mode for this commit)
# We set this globally so it persists even if local configs change
RUN echo "common --noenable_bzlmod" > /home/ubuntu/.bazelrc && \
    echo "common --enable_workspace" >> /home/ubuntu/.bazelrc && \
    echo "build --disk_cache=/home/ubuntu/.cache/bazel-disk" >> /home/ubuntu/.bazelrc && \
    echo "test --disk_cache=/home/ubuntu/.cache/bazel-disk" >> /home/ubuntu/.bazelrc && \
    chown ubuntu:ubuntu /home/ubuntu/.bazelrc

# Pin Bazel version for this commit
RUN echo "7.2.0" > .bazelversion && chown ubuntu:ubuntu .bazelversion

# 6. Pre-Build the Codebase (As 'ubuntu' user)
# We build the Sentry kernel and syscall tests to warm the cache and build tree
USER ubuntu
RUN bazel fetch --keep_going //runsc:runsc //pkg/sentry/... //test/syscalls/... 2>&1 || true
RUN bazel build --keep_going //runsc:runsc //pkg/sentry/... //test/syscalls/... 2>&1 || true

# 7. Finalize Image (Root tasks)
USER root
COPY . /evaluation
WORKDIR /evaluation
RUN pip install --break-system-packages --no-cache-dir -e .

RUN git config --system user.email "agent@evaluation.local" && \
    git config --system user.name "Evaluation Agent" && \
    git config --system --add safe.directory '*'

RUN mkdir -p /evaluation/secure_git && \
    mv /home/ubuntu/repo/.git /evaluation/secure_git/repo.git && \
    chown -R root:root /evaluation/secure_git && \
    chmod -R 700 /evaluation/secure_git

ENV SECURE_GIT_DIR=/evaluation/secure_git/repo.git
ENV REPO_PATH=/home/ubuntu/repo
ENV MCP_TESTING_MODE=1
ENV HUD_CLIENT_TIMEOUT=3600

WORKDIR /home/ubuntu
CMD ["hud_eval"]