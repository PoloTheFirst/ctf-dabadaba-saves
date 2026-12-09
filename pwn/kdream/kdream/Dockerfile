# Fedora 45
# QEMU 11.1.3

##################
# Builder system #
##################

# Building the linux kernel, buildroot and its modules is too complex for doing
# it here. Please build them separatedly and provide them in the challenge/
# folder

#################
# Runner system #
#################
FROM docker.io/library/fedora@sha256:53d138f25f6738257c78553d51369b662efc0e0eb1cd1556a2fe0ad5a115be88 AS base

# Install only the packages used by the runtime service.
RUN dnf -y --setopt=install_weak_deps=False \
        --disablerepo=fedora-cisco-openh264 install \
        bash coreutils grep openssh-clients procps-ng qemu-system-x86-core socat util-linux \
    && dnf clean all \
    && rm -rf /var/cache/dnf

# Copy kernel images & modules
COPY buildroot/rootfs.qcow2 /app/
COPY linux/bzImage /app/
COPY module/module.ko /app/

# Copy flag
COPY flag.txt /app/flag.txt

# Copy helper scripts
COPY helper/entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh
COPY helper/cleaner.sh /app/cleaner.sh
RUN chmod +x /app/cleaner.sh
COPY helper/bootstrap.sh /app/bootstrap.sh
RUN chmod +x /app/bootstrap.sh

USER 1000

SHELL ["/bin/sh", "-c"]
CMD /app/bootstrap.sh 
