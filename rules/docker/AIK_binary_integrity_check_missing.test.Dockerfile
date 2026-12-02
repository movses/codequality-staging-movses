FROM amazonlinux:2023.8.20250818.0@sha256:560127c6c7ca1994d63c94751d2b1dd5f44428fe91f8631dc56995b925c58f57

ENV AKTO_CONFIG_DIR="/tmp"

# Update system packages 
RUN dnf upgrade -y

# security patches
RUN dnf -y --refresh install libxml2-2.10.4-1.amzn2023.0.12

RUN dnf install -y tar gzip \
    # ruleid: AIK_binary_integrity_check_missing
    && curl -LO https://corretto.aws/downloads/latest/amazon-corretto-8-x64-linux-jdk.tar.gz \
    && mkdir -p /opt/amazon-corretto-8 \
    && tar -xzf amazon-corretto-8-x64-linux-jdk.tar.gz -C /opt/amazon-corretto-8 --strip-components=1 \
    && rm amazon-corretto-8-x64-linux-jdk.tar.gz

# ruleid: AIK_binary_integrity_check_missing
RUN dnf install -y tar gzip && curl -LO https://corretto.aws/downloads/latest/amazon-corretto-8-x64-linux-jdk.tar.gz \
    && mkdir -p /opt/amazon-corretto-8 \
    && tar -xzf amazon-corretto-8-x64-linux-jdk.tar.gz -C /opt/amazon-corretto-8 --strip-components=1 \
    && rm amazon-corretto-8-x64-linux-jdk.tar.gz

ENV JAVA_HOME=/opt/amazon-corretto-8
ENV PATH="$JAVA_HOME/bin:$PATH"

# ruleid: AIK_binary_integrity_check_missing
RUN curl -fsSL https://rpm.nodesource.com/setup_20.x | bash -
RUN dnf install -y nodejs

# ok: AIK_binary_integrity_check_missing
RUN curl https://github.com/bazelbuild/bazelisk/releases/download/v1.26.0/bazelisk-linux-amd64 -o /usr/local/bin/bazel \
    echo "6539c12842ad76966f3d493e8f80d67caa84ec4a000e220d5459833c967c12bc  /usr/local/bin/bazel" \
    sha256sum -c - || exit 1 && \
    chmod +x /usr/local/bin/bazel

# ok: AIK_binary_integrity_check_missing
RUN curl https://github.com/bazelbuild/bazelisk/releases/download/v1.26.0/bazelisk-linux-amd64 -o /usr/local/bin/bazel \
    echo "6539c12842ad76966f3d493e8f80d67caa84ec4a000e220d5459833c967c12bc  /usr/local/bin/bazel" \
    sha512sum -c - || exit 1 && \
    chmod +x /usr/local/bin/bazel

# ok: AIK_binary_integrity_check_missing
RUN curl --proto '=https' --tlsv1.2 -sSfL -o /tmp/example.sh https://example.com/install.sh && \
    printf '%s  %s\n' "${EXAMPLE_SHA512}" /tmp/example.sh > /tmp/example.sh.sha512 && \
    sha512sum -c /tmp/example.sh.sha512 && \
    bash /tmp/example.sh --tag "${EXAMPLE}" --to /usr/local/bin && \
    test "$(example --version)" = "example ${EXAMPLE}" && \
    rm /tmp/example-install.sh /tmp/example-install.sh.sha512

# ok: AIK_binary_integrity_check_missing
RUN curl --proto '=https' --tlsv1.2 -sSfL \
        -o /tmp/example.sh \
        https://example.com/install.sh && \
    curl --proto '=https' --tlsv1.2 -sSfL \
        -o /tmp/example.sh.asc \
        https://example.com/install.sh.asc && \
    export GNUPGHOME="$(mktemp -d)" && \
    gpg --keyserver hkps://keys.openpgp.org \
        --recv-keys "${EXAMPLE_GPG_KEY}" && \
    gpg --verify /tmp/example.sh.asc /tmp/example.sh && \
    bash /tmp/example.sh --tag "${EXAMPLE}" --to /usr/local/bin && \
    test "$(example --version)" = "example ${EXAMPLE}" && \
    rm -rf "$GNUPGHOME" /tmp/example.sh /tmp/example.sh.asc

# ok: AIK_binary_integrity_check_missing
RUN apt-get update && \
    apt-get install -y curl unzip gnupg && \
    curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip" && \
    curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip.sig" -o "awscliv2.sig"
RUN gpg --import awscliv2.pub && gpg --verify awscliv2.sig awscliv2.zip

# ok: AIK_binary_integrity_check_missing
RUN curl -fsSL "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip" && \
    curl -fsSL "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip.sig" -o "awscliv2.sig" && \
    gpg --batch --verify awscliv2.sig awscliv2.zip && \
    unzip -q awscliv2.zip && ./aws/install

COPY . ./

RUN npm ci

ENTRYPOINT [ "node", "script.js" ]
