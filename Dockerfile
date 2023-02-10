FROM public.ecr.aws/lambda/python:3.9

RUN yum install -y tar gzip git
RUN yum install -y go

# COPY requirements.txt  .
# RUN pip3 install -r requirements.txt --target "${LAMBDA_TASK_ROOT}"

RUN curl -sfL https://raw.githubusercontent.com/securego/gosec/master/install.sh | sh -s -- -b $(go env GOPATH)/bin v2.15.0

# Copy function code
COPY src/handler.py ${LAMBDA_TASK_ROOT}

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD [ "app.handler" ]
