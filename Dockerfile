FROM public.ecr.aws/lambda/python:3.12.2025.03.28.05@sha256:0045a967875bbf94ff61bf13c59a3251235c1e844060b95db60ed911d1520eff

RUN yum install -y tar gzip git gcc which

# helm
RUN yum install -y openssl-1.0.2k-24.amzn2.0.14
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
RUN chmod 700 get_helm.sh
RUN ./get_helm.sh


# semgrep 1.10.0
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# Custom semgrep rules
COPY rules/ /var/lib/rules/

# Node v16x
# Latest thet supported by Amazon linux
RUN yum install https://rpm.nodesource.com/pub_16.x/nodistro/repo/nodesource-release-nodistro-1.noarch.rpm -y
RUN yum install nodejs -y --setopt=nodesource-nodejs.module_hotfixes=1

# make and gcc-c++ for building gyp
RUN yum install -y gcc-c++ make

# Prepare the SAST deps
COPY aikido-sast/package* /app/sast/
RUN npm --prefix /app/sast/ install

# Copy SAST code
COPY aikido-sast/ /app/sast/

# Copy function code
COPY src/*.py ${LAMBDA_TASK_ROOT}/

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD [ "handler.handler" ]
