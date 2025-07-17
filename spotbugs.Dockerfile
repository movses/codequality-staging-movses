# Image for semgrep. It's called spotbugs for legacy reasons
FROM public.ecr.aws/lambda/python:3.11.2025.05.04.05@sha256:4223a6a75c41f1e32393b4d0a2ff0cbf5073a8a15e9463eca07e536c9523ce3f

# semgrep, sentry_sdk, pusher
COPY requirements.spotbugs.txt  .
RUN pip3 install -r requirements.spotbugs.txt

# Custom semgrep rules
COPY rules_new/ /var/lib/rules_new/

# AI rules
COPY rules_codequality/ /var/lib/rules_codequality/


# Copy function code
COPY src/*.py ${LAMBDA_TASK_ROOT}/

# Copy codequality module
COPY codequality/ ${LAMBDA_TASK_ROOT}/codequality/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
