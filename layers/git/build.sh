export LAYER_NAME=git-lambda2
export GIT_VERSION=2.29.0

docker run --rm -v "$PWD":/tmp/layer lambci/yumda:2 bash -c "
  yum install -y git-${GIT_VERSION} && \
  cd /lambda/opt && \
  zip -yr /tmp/layer/layer.zip .
"