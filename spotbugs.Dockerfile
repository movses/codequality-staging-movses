# Image for opengrep. It's called spotbugs for legacy reasons
FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.14.2026.08.05.13@sha256:58ee47910f8f0d2e0e85b831481cee058294bdaa8a0b510f593b405b7cdd5669

# Update system packages
RUN echo -n latest > /etc/dnf/vars/releasever && dnf update -y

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
ADD --chmod=755 --checksum=sha256:3365ef49d04893e01338d85d9bbd49b2bd5261ad4c9c0df0a6a0f8d44232ae13 \
  https://github.com/opengrep/opengrep/releases/download/v1.29.0/opengrep_manylinux_x86 \
  /usr/local/bin/opengrep
RUN opengrep --version

# Copy function code and modules
COPY src/ ${LAMBDA_TASK_ROOT}/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
