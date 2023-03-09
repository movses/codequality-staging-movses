FROM public.ecr.aws/lambda/python:3.9

# golang
RUN yum install -y tar gzip git gcc which
RUN yum install -y go

# Ruby
RUN yum install -y amazon-linux-extras
RUN PYTHON=python2 amazon-linux-extras install ruby2.6

# semgrep 1.10.0 and bandit 1.7.4
COPY requirements.txt  .
RUN pip3 install -r requirements.txt

# gosec 2.15.0
RUN curl -sfL https://raw.githubusercontent.com/securego/gosec/master/install.sh | sh -s -- -b $(go env GOPATH)/bin v2.15.0
RUN echo $(go env GOPATH)

# brakeman 5.4.1
RUN ruby -v
RUN gem install brakeman -v 5.4.1

# PHP 8.1
RUN PYTHON=python2 amazon-linux-extras install php8.1
RUN yum install -y php-dom php-simplexml php-mbstring

# Composer
COPY --from=composer/composer:2-bin /composer /usr/bin/composer

# PSALM 5.7.7
RUN curl -fL https://github.com/vimeo/psalm/releases/download/5.7.7/psalm.phar --output /var/lib/psalm.phar

# Bearer v1.0.0
RUN curl -sfL https://raw.githubusercontent.com/Bearer/bearer/main/contrib/install.sh | sh -s -- -b $(go env GOPATH)/bin v1.0.0

# Copy function code
COPY src/*.py /app/

WORKDIR /app

ENTRYPOINT ["python", "handler.py"]
