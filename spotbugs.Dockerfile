# Image for opengrep. It's called spotbugs for legacy reasons
FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.14.2026.11.05.19@sha256:cf4c3a72d1cd34b7ae289fef868bac0777afeef9895c5d0a3d83d7dcb4da9a29

# Update system packages
RUN echo -n latest > /etc/dnf/vars/releasever && dnf upgrade -y && dnf update -y

# Git is needed for Azure DevOps line filtering
RUN dnf install -y git

# sentry_sdk, pusher
COPY requirements.spotbugs.txt  .
RUN pip3 install -r requirements.spotbugs.txt

# Custom opengrep rules
COPY rules_new/ /var/lib/rules_new/
COPY rules/ /var/lib/rules/
COPY rules_pulumi/ /var/lib/rules_pulumi/

# Opengrep
ADD --chmod=755 --checksum=sha256:46e8133cc490f9f50518061590ce2f6be5a08afaeda034471c0ceda4b3899808 \
  https://github.com/opengrep/opengrep/releases/download/v1.33.1/opengrep_manylinux_x86 \
  /usr/local/bin/opengrep
RUN opengrep --version

# Copy function code and modules
COPY src/ ${LAMBDA_TASK_ROOT}/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
