FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.13.2025.10.05.12@sha256:bd53508accbaeb0977c5c358b772cbc088a3b324523e43f191f2ddb784ea544d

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
