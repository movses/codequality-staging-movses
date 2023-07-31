FROM golang:1.18 AS build
ENV CGO_ENABLED=0 GOOS=linux
WORKDIR /go/src/app
COPY . .

# build the analyzer binary and automatically set the AnalyzerVersion
# variable to the most recent version from the CHANGELOG.md file
RUN CHANGELOG_VERSION=$(grep -m 1 '^## v.*$' "CHANGELOG.md" | sed 's/## v//') && \
        PATH_TO_MODULE=`go list -m` && \
        go build -ldflags="-X '$PATH_TO_MODULE/metadata.AnalyzerVersion=$CHANGELOG_VERSION'" -o analyzer

FROM alpine:3.14

ARG ANT_VERSION
ARG FINDSECBUGS_VERSION
ARG GLIBC_VERSION=2.34-r0
ARG ZLIB_VERSION=1:1.2.11-4-x86_64
ARG ZLIB_SHA1SUM=be23c6422981570d2656623d4d5b0ab57703a1ed
ARG GCC_LIBS_VERSION=10.2.0-6-x86_64
ARG GCC_LIBS_SHA1SUM=3f870b3cf6bc2ecc13477fb44c0453d26df945ca

ENV FINDSECBUGS_VERSION ${FINDSECBUGS_VERSION:-1.12.0}

ARG SCANNER_VERSION
ENV SCANNER_VERSION ${SCANNER_VERSION:-4.7.3}

ENV ASDF_VERSION "v0.8.1"
ENV ASDF_DATA_DIR="/opt/asdf"

ENV SPOTBUGS_MOVE_TOOL_VERSION_FILES=yes
ENV HOME=/root
WORKDIR $HOME

RUN apk add --update --no-cache bash

COPY config /root
COPY spotbugs /spotbugs

RUN bash /root/install.sh

# Install analyzer
COPY --from=build --chown=root:root /go/src/app/analyzer /analyzer-binary

ENTRYPOINT []
ADD start.sh /analyzer
RUN chmod +x /analyzer

RUN \
    touch /root/.bash_profile; \
    chmod -R g+rwx /root

RUN mkdir -p /etc/ssl/certs/ && \
    touch /etc/ssl/certs/ca-certificates.crt && \
    chmod g+w /etc/ssl/certs/ca-certificates.crt

CMD ["/analyzer", "run"]
