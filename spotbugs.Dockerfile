# Image for opengrep. It's called spotbugs for legacy reasons
FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.14.2026.07.27.13@sha256:d9fdb7a2ab12758852282d500ff6de488ddbf452d49cc0d7141165f4e9bc8cb6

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
ADD --chmod=755 --checksum=sha256:40c21299eeddabf743b856daa843d24f9d4a027130671cd45b3b21776fd9ab26 \
  https://github.com/opengrep/opengrep/releases/download/v1.26.0/opengrep_manylinux_x86 \
  /usr/local/bin/opengrep
RUN opengrep --version

# Copy function code and modules
COPY src/ ${LAMBDA_TASK_ROOT}/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
