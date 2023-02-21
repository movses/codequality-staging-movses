FROM public.ecr.aws/lambda/python:3.9

# golang
RUN yum install -y tar gzip git gcc which
RUN yum install -y go

# Ruby
RUN yum install -y amazon-linux-extras
RUN PYTHON=python2 amazon-linux-extras list
RUN PYTHON=python2 amazon-linux-extras install ruby2.6

# semgrep and bandit
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# gosec
RUN curl -sfL https://raw.githubusercontent.com/securego/gosec/master/install.sh | sh -s -- -b $(go env GOPATH)/bin v2.15.0
RUN echo $(go env GOPATH)

# brakeman
RUN ruby -v
RUN gem install brakeman

# Copy function code
COPY src/*.py ${LAMBDA_TASK_ROOT}/

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD [ "handler.handler" ]
