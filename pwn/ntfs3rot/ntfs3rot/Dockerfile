# Ubuntu 24.04
# GCC 13.3.0
# Clang 18.1.3
# GLIBC 2.39

##################
# Builder system #
##################

# Building the linux kernel, buildroot and its modules is too complex for doing
# it here. Please build them separatedly and provide them in the challenge/
# folder

#################
# Runner system #
#################
FROM docker.io/library/debian:stable-20261104@sha256:3f0347f4b50e7a54a91d1beaf6ce6fa5aec392347da6a9184b5bfe4e1b814538 AS base

# Install apt dependencies if needed
RUN DEBIAN_FRONTEND=noninteractive apt-get update && \
    apt-get install -y --no-install-recommends \
        bash \
        openssh-client \
        procps \
        qemu-system-x86 \
        socat \
        ntfs-3g \
        util-linux && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN groupadd --gid 1000 runner && \
    useradd \
      --uid 1000 \
      --gid 1000 \
      --home-dir /tmp \
      --no-create-home \
      --shell /usr/sbin/nologin \
      runner

ENV HOME=/tmp

# Copy kernel images & modules
COPY buildroot/rootfs.qcow2 /app/
COPY linux/bzImage /app/

# Copy flag
COPY flag.txt /app/flag.txt

# Copy helper scripts
COPY helper/entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh
COPY helper/bootstrap.sh /app/bootstrap.sh
RUN chmod +x /app/bootstrap.sh

USER 1000:1000

SHELL ["/bin/sh", "-c"]
CMD /app/bootstrap.sh 
