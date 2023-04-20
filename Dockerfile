FROM public.ecr.aws/lambda/python:3.9

# golang
RUN yum install -y tar gzip git gcc which
RUN yum install -y go

# Ruby
RUN yum install -y amazon-linux-extras
RUN PYTHON=python2 amazon-linux-extras install ruby2.6

# semgrep 1.10.0 and bandit 1.7.4
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# gosec 2.15.0
RUN curl -sfL https://raw.githubusercontent.com/securego/gosec/master/install.sh | sh -s -- -b $(go env GOPATH)/bin v2.15.0
RUN echo $(go env GOPATH)

# brakeman 5.4.1
RUN ruby -v
RUN gem install brakeman -v 5.4.1

# Custom semgrep rules
COPY rules/ /var/lib/rules/

# Bearer v1.0.0
# RUN curl -sfL https://raw.githubusercontent.com/Bearer/bearer/main/contrib/install.sh | sh -s -- -b $(go env GOPATH)/bin v1.2.0

# Copy function code
COPY src/*.py ${LAMBDA_TASK_ROOT}/

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD [ "handler.handler" ]
