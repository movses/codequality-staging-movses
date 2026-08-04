FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.14.2026.07.27.13@sha256:d9fdb7a2ab12758852282d500ff6de488ddbf452d49cc0d7141165f4e9bc8cb6

# Update system packages
RUN echo -n latest > /etc/dnf/vars/releasever && dnf update -y

RUN dnf install -y tar gzip git gcc which

# helm
RUN dnf install -y openssl
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 && \
    echo "08edc9569a7115a22fdc4ec164a653d072440ad14a8dbe51ca9b321c903c59a9  get_helm.sh" | sha256sum -c -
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
    echo "b0ed2b9b66002e7ee802e8777cf3a92b25f1ecc0129812dc6f59a43a536810cc  setup_22.x" | sha256sum -c - && \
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
