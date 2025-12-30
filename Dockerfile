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

RUN curl -L https://go.dev/dl/go1.22.5.linux-amd64.tar.gz -o go.tar.gz && \
    tar -C /usr/local -xzf go.tar.gz && \
    rm go.tar.gz

ENV PATH=$PATH:/usr/local/go/bin:/usr/local/bin

RUN curl -fsSL https://github.com/bazelbuild/bazelisk/releases/download/v1.19.0/bazelisk-linux-amd64 -o /usr/local/bin/bazel && \
    chmod +x /usr/local/bin/bazel

RUN id -u ubuntu &>/dev/null || useradd -m -s /bin/bash ubuntu

ENV GOPATH=/home/ubuntu/go
ENV GOCACHE=/home/ubuntu/.cache/go-build
ENV PATH=$PATH:$GOPATH/bin
ENV HOME=/home/ubuntu

RUN mkdir -p $GOPATH $GOCACHE /home/ubuntu/.cache/bazel && \
    chown -R ubuntu:ubuntu /home/ubuntu

WORKDIR /home/ubuntu
RUN git clone https://github.com/google/gvisor.git /home/ubuntu/repo && \
    chown -R ubuntu:ubuntu /home/ubuntu/repo

WORKDIR /home/ubuntu/repo

RUN mkdir -p /home/ubuntu/.cache/bazel-disk \
    && chown -R ubuntu:ubuntu /home/ubuntu/.cache/bazel-disk

RUN echo "build --disk_cache=/home/ubuntu/.cache/bazel-disk" >> /home/ubuntu/.bazelrc
RUN echo "test --disk_cache=/home/ubuntu/.cache/bazel-disk" >> /home/ubuntu/.bazelrc

USER ubuntu

RUN bazel version
RUN bazel fetch --keep_going //runsc:runsc //pkg/sentry/... //test/syscalls/... 2>&1 || true
RUN bazel build --keep_going //runsc:runsc //pkg/sentry/... //test/syscalls/... 2>&1 || true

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

RUN find /home/ubuntu/repo -name ".git" -type d -exec rm -rf {} + 2>/dev/null || true && \
    find /home/ubuntu/repo -name ".git" -type f -delete 2>/dev/null || true

RUN chown -R ubuntu:ubuntu /home/ubuntu/repo

ENV SECURE_GIT_DIR=/evaluation/secure_git/repo.git
ENV REPO_PATH=/home/ubuntu/repo
ENV MCP_TESTING_MODE=1
ENV HUD_CLIENT_TIMEOUT=3600

WORKDIR /home/ubuntu
CMD ["hud_eval"]