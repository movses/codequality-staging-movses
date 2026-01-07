# Image for semgrep. It's called spotbugs for legacy reasons
FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.14@sha256:834867e65287508faae9d0706181e3e5c72fe8d9b99319c6ab1096ce1494c4a4

# Update system packages
RUN dnf update -y

# semgrep, sentry_sdk, pusher
COPY requirements.spotbugs.txt  .
RUN pip3 install -r requirements.spotbugs.txt
RUN semgrep --version

# Custom semgrep rules
COPY rules_new/ /var/lib/rules_new/
COPY rules/ /var/lib/rules/
COPY rules_pulumi/ /var/lib/rules_pulumi/

# Opengrep
ADD --chmod=755 https://github.com/opengrep/opengrep/releases/download/v1.14.0/opengrep_manylinux_x86 /usr/local/bin/opengrep
RUN opengrep --version

# Copy function code and modules
COPY src/ ${LAMBDA_TASK_ROOT}/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
