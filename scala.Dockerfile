FROM registry.gitlab.com/gitlab-org/security-products/analyzers/spotbugs:latest

# Install python/pip
ENV PYTHONUNBUFFERED=1
RUN apk add --update --no-cache python3 && ln -sf python3 /usr/bin/python 
RUN python3 -m ensurepip
RUN pip3 install --no-cache --upgrade pip setuptools

#
# AWS Lambda python
# 

# Define custom function directory
ARG FUNCTION_DIR="/function"

# Include global arg in this stage of the build
ARG FUNCTION_DIR

# Install the function's dependencies
# this required to build manylinux2014 wheels
# https://github.com/awslabs/aws-lambda-cpp/issues/124
RUN apk add \
  g++ \
  make \
  cmake \
  automake \
  unzip \
  libtool \
  curl-dev \
  python3-dev \
  curl-dev zlib-dev elfutils-dev 

# awslambdaric, sentry_sdk and pusher
COPY requirements.scala.txt  .
RUN pip3 install -r requirements.scala.txt

# Copy function code
COPY src/*.py ${FUNCTION_DIR}/

# https://stackoverflow.com/questions/71127088/facing-issue-keyerror-aws-lambda-runtime-api
# Building the runtime interface emulator into an image

RUN curl -Lo /usr/local/bin/aws-lambda-rie \
https://github.com/aws/aws-lambda-runtime-interface-emulator/releases/latest/download/aws-lambda-rie \
&& chmod +x /usr/local/bin/aws-lambda-rie 

# Set runtime interface client as default command for the container runtime
ENTRYPOINT [ "/usr/local/bin/aws-lambda-rie", "/usr/bin/python", "-m", "awslambdaric" ]
# Pass the name of the function handler as an argument to the runtime
CMD [ "handler.handler" ]
