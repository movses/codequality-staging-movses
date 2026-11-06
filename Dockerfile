FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.14.2026.11.05.19@sha256:cf4c3a72d1cd34b7ae289fef868bac0777afeef9895c5d0a3d83d7dcb4da9a29

# Update system packages
RUN echo -n latest > /etc/dnf/vars/releasever && dnf upgrade -y && dnf install -y tar gzip git gcc which

# helm
RUN dnf install -y openssl
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 && \
    echo "08edc9569a7115a22fdc4ec164a653d072440ad14a8dbe51ca9b321c903c59a9  get_helm.sh" | sha256sum -c -
RUN chmod 700 get_helm.sh
RUN ./get_helm.sh


# kustomize (only used under featureflag by checkov)
RUN curl -L -o kustomize.tar.gz \
      https://github.com/kubernetes-sigs/kustomize/releases/download/kustomize%2Fv5.8.1/kustomize_v5.8.1_linux_amd64.tar.gz \
    && echo "029a7f0f4e1932c52a0476cf02a0fd855c0bb85694b82c338fc648dcb53a819d  kustomize.tar.gz" | sha256sum -c - \
    && tar -xzf kustomize.tar.gz \
    && mv kustomize /usr/local/bin/kustomize \
    && chmod +x /usr/local/bin/kustomize \
    && rm kustomize.tar.gz

# pip installations
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# ensure correct version of setuptools is installed for checkov to work
RUN python3 -m pip install "setuptools==81.0.0"

# verify if checkov is working
RUN checkov --version

# Node v22x
# Latest thet supported by Amazon linux
RUN curl -fsSL -o setup_22.x https://rpm.nodesource.com/setup_22.x && \
    echo "5192f79bed2ba67a3d8f7c680b029b827efa1ef7332a84d08e9e31a94e599734  setup_22.x" | sha256sum -c - && \
    bash setup_22.x
RUN dnf install -y nodejs-22.23.4-1nodesource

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
