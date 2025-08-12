# Image for semgrep. It's called spotbugs for legacy reasons
FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.13.2025.08.11.19@sha256:2235e95b506131779ebc3a4c7adf423dd983f01afae4b978cfc527f36e0f304f

# Update system packages
RUN yum update -y

# semgrep, sentry_sdk, pusher
COPY requirements.spotbugs.txt  .
RUN pip3 install -r requirements.spotbugs.txt
RUN semgrep --version

# Custom semgrep rules
COPY rules_new/ /var/lib/rules_new/
COPY rules/ /var/lib/rules/

# Opengrep 1.8.3
COPY opengrep/opengrep_manylinux_x86 /usr/local/bin/opengrep
RUN chmod +x /usr/local/bin/opengrep
RUN opengrep --version

# AI rules
COPY rules_codequality/ /var/lib/rules_codequality/

# Copy function code and modules
COPY src/ ${LAMBDA_TASK_ROOT}/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
