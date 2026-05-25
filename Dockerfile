FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.14.2026.05.20.17@sha256:bc49d8c94c9c3406549a5919901afc3126a23b4b03ecdcc379ba50b06ae4366e

# Update system packages
RUN echo -n latest > /etc/dnf/vars/releasever && dnf update -y

RUN dnf install -y tar gzip git gcc which

# helm
RUN dnf install -y openssl
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 && \
    echo "38b65f882d9cae3891755bdb03becc6a01ae6f9cb24826c191f219ddfee70a5d  get_helm.sh" | sha256sum -c -
RUN chmod 700 get_helm.sh
RUN ./get_helm.sh


# kustomize (only used under featureflag by checkov)
RUN curl -L -o kustomize.tar.gz \
      https://github.com/kubernetes-sigs/kustomize/releases/download/kustomize%2Fv5.7.1/kustomize_v5.7.1_linux_amd64.tar.gz \
    && echo "ea375e7372f9aa029129d4b2d16c66b7750b7f1213c4f66f910d981c895818d8  kustomize.tar.gz" | sha256sum -c - \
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
    echo "2357fc47ef544c2e1de2f045d9ed99111dcc9d85d86a6935480d4a569980d178  setup_22.x" | sha256sum -c - && \
    bash setup_22.x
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
