# Image for semgrep debugging. It's called spotbugs for legacy reasons
FROM --platform=linux/amd64 public.ecr.aws/lambda/python:3.13.2025.04.18.12

RUN dnf install -y tar gzip git gcc which

# helm
RUN dnf install -y openssl
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
RUN chmod 700 get_helm.sh
RUN ./get_helm.sh

# pip installations
COPY requirements.txt  .
RUN pip3 install -r requirements.txt debugpy

# Custom semgrep rules
COPY rules/ /var/lib/rules/
# Custom semgrep rules
COPY rules_new/ /var/lib/rules_new/

# AI rules
COPY rules_codequality/ /var/lib/rules_codequality/

# Node v16x
# Latest thet supported by Amazon linux
RUN curl -fsSL https://rpm.nodesource.com/setup_16.x | bash -
RUN dnf install -y nodejs

# Opengrep 1.6.0
COPY opengrep/opengrep_manylinux_x86 /usr/local/bin/opengrep
RUN chmod +x /usr/local/bin/opengrep
RUN opengrep --version

# make and gcc-c++ for building gyp
RUN dnf install -y gcc-c++ make

# Prepare the SAST deps
COPY aikido-sast/package* /app/sast/
RUN npm --prefix /app/sast/ install

# Copy SAST code
COPY aikido-sast/ /app/sast/

# Copy function code and modules
COPY src/ ${LAMBDA_TASK_ROOT}/

# Set the CMD to use debug.py handler which wraps the original handler
CMD [ "debug.handler" ]
