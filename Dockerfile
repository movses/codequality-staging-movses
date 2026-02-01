FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.14.2026.01.09.10@sha256:8fc63f656b0907dd77dd8158e807302ebffc081b82544f46cd97bd56a3af85a0

# Update system packages
RUN dnf update -y

RUN dnf install -y tar gzip git gcc which

# helm
RUN dnf install -y openssl
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
RUN chmod 700 get_helm.sh
RUN ./get_helm.sh

# pip installations
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# make and gcc-c++ for building gyp
RUN dnf install -y gcc-c++ make

# Copy function code
COPY src/ ${LAMBDA_TASK_ROOT}/

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD [ "handler.handler" ]
