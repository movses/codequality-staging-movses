# Image for semgrep. It's called spotbugs for legacy reasons
FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.13.2025.09.02.21@sha256:a1ec7e3e9364a398339edc44716fea2af640e0b61972914b2bcd43f604054516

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
ADD https://github.com/opengrep/opengrep/releases/download/v1.9.0/opengrep_manylinux_x86 /usr/local/bin/opengrep
RUN chmod +x /usr/local/bin/opengrep
RUN opengrep --version

# AI rules
COPY rules_codequality/ /var/lib/rules_codequality/

# Copy function code and modules
COPY src/ ${LAMBDA_TASK_ROOT}/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
