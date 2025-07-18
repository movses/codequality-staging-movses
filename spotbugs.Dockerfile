# Image for semgrep. It's called spotbugs for legacy reasons
FROM public.ecr.aws/lambda/python:3.13.2025.04.18.12

# semgrep, sentry_sdk, pusher
COPY requirements.spotbugs.txt  .
RUN pip3 install -r requirements.spotbugs.txt
RUN semgrep --version

# Custom semgrep rules
COPY rules_new/ /var/lib/rules_new/
COPY rules/ /var/lib/rules/

# Opengrep
RUN curl -fsSL https://raw.githubusercontent.com/opengrep/opengrep/main/install.sh | bash -s -- -v v1.6.0
RUN ln -s /root/.opengrep/cli/latest/opengrep /usr/local/bin/opengrep
RUN opengrep --version

# Copy function code
COPY src/*.py ${LAMBDA_TASK_ROOT}/

# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
