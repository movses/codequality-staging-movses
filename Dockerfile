FROM public.ecr.aws/lambda/python:3.11

# golang 
RUN yum install -y tar gzip git gcc which
RUN yum install -y go

# helm
RUN yum install -y openssl
RUN curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
RUN chmod 700 get_helm.sh
RUN ./get_helm.sh

# Ruby
RUN yum install -y amazon-linux-extras
RUN PYTHON=python2 amazon-linux-extras install ruby2.6

# semgrep 1.10.0 and bandit 1.7.4
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# gosec 2.16.0
RUN curl -sfL https://raw.githubusercontent.com/securego/gosec/master/install.sh | sh -s -- -b /home/go/bin v2.16.0

# brakeman 5.4.1
RUN ruby -v
RUN gem install brakeman -v 5.4.1

# Custom semgrep rules
COPY rules/ /var/lib/rules/

# Bearer v1.9.0
RUN curl -sfL https://raw.githubusercontent.com/Bearer/bearer/main/contrib/install.sh | sh -s -- -b /home/go/bin v1.16.0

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
