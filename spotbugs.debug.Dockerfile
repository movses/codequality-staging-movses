# Image for semgrep debugging. It's called spotbugs for legacy reasons
FROM --platform=arm64 public.ecr.aws/lambda/python:3.11.2025.05.04.05@sha256:4223a6a75c41f1e32393b4d0a2ff0cbf5073a8a15e9463eca07e536c9523ce3f

# semgrep, sentry_sdk, pusher, debugpy
COPY requirements.spotbugs.txt  .
RUN pip3 install -r requirements.spotbugs.txt debugpy

# Custom semgrep rules
COPY rules_new/ /var/lib/rules_new/

# AI rules
COPY rules_codequality/ /var/lib/rules_codequality/

# Copy function code and modules
COPY src/ ${LAMBDA_TASK_ROOT}/

# Set the CMD to use debug.py handler which wraps the original handler
CMD [ "debug.handler" ]