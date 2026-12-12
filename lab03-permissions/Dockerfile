FROM ubuntu:24.04

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
    sudo \
    acl \
    passwd \
    procps \
    && rm -rf /var/lib/apt/lists/*


RUN groupadd backend \
    && useradd -m -s /bin/bash -G backend developer \
    && useradd -m -s /bin/bash -G backend appuser \
    && useradd -m -s /bin/bash auditor


WORKDIR /srv


CMD ["sleep" , "infinity"]