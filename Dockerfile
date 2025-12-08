FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.13.2025.11.05.13@sha256:11f562115ca14c92740459230f0a6c0dbf8d27152400f852856d73e0a924a0a0

# Update system packages
RUN dnf update -y

RUN dnf install -y tar gzip git gcc which

# helm
RUN dnf install -y openssl
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
RUN chmod 700 get_helm.sh
RUN ./get_helm.sh

# kustomize (only used under featureflag by checkov)
RUN curl -L -o kustomize.tar.gz \
      https://github.com/kubernetes-sigs/kustomize/releases/download/kustomize%2Fv5.8.0/kustomize_v5.8.0_linux_amd64.tar.gz \
    && echo "4dfa8307358dd9284aa4d2b1d5596766a65b93433e8fa3f9f74498941f01c5ef  kustomize.tar.gz" | sha256sum -c - \
    && tar -xzf kustomize.tar.gz \
    && mv kustomize /usr/local/bin/kustomize \
    && chmod +x /usr/local/bin/kustomize \
    && rm kustomize.tar.gz

# pip installations
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# Node v22x
# Latest thet supported by Amazon linux
RUN curl -fsSL https://rpm.nodesource.com/setup_22.x | bash -
RUN dnf install -y nodejs

# make and gcc-c++ for building gyp
RUN dnf install -y gcc-c++ make

# Prepare the SAST deps
COPY aikido-sast/package* /app/sast/
RUN npm --prefix /app/sast/ install

# Copy SAST code
COPY aikido-sast/ /app/sast/

# Copy function code
COPY src/ ${LAMBDA_TASK_ROOT}/

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD [ "handler.handler" ]
