FROM public.ecr.aws/lambda/python:3.11.2025.05.04.05@sha256:4223a6a75c41f1e32393b4d0a2ff0cbf5073a8a15e9463eca07e536c9523ce3f

RUN dnf install -y tar gzip git gcc which

# helm
RUN dnf install -y openssl
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
RUN chmod 700 get_helm.sh
RUN ./get_helm.sh

# pip installations
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# Custom semgrep rules
COPY rules/ /var/lib/rules/

# Node v16x
# Latest thet supported by Amazon linux
RUN curl -fsSL https://rpm.nodesource.com/setup_16.x | bash -
RUN dnf install -y nodejs

# Opengrep
RUN curl -fsSL -o /usr/local/bin/opengrep https://github.com/opengrep/opengrep/releases/download/v1.2.2/opengrep_manylinux_x86 && \
    chmod +x /usr/local/bin/opengrep

# make and gcc-c++ for building gyp
RUN dnf install -y gcc-c++ make

# Prepare the SAST deps
COPY aikido-sast/package* /app/sast/
RUN npm --prefix /app/sast/ install

# Copy SAST code
COPY aikido-sast/ /app/sast/

# Copy function code
COPY src/*.py ${LAMBDA_TASK_ROOT}/

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD [ "handler.handler" ]
