# Image for semgrep. It's called spotbugs for legacy reasons
FROM public.ecr.aws/lambda/python:3.11.2025.02.28.06

# semgrep, sentry_sdk, pusher
COPY requirements.spotbugs.txt  .
RUN pip3 install -r requirements.spotbugs.txt

# Custom semgrep rules
COPY rules_new/ /var/lib/rules_new/

# Copy function code
COPY src/*.py ${LAMBDA_TASK_ROOT}/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
