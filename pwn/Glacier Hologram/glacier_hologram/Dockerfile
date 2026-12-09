# Debian Trixie (2026-11-04)
# GCC 14.2.0 (Debian 14.2.0-19)
# Clang 19.1.7 (Debian 1:19.1.7-3+b1)
# GLIBC 2.41 (Debian GLIBC 2.41-12+deb13u4)

##################
# Builder system #
##################
FROM docker.io/library/debian:stable-20261104@sha256:3f0347f4b50e7a54a91d1beaf6ce6fa5aec392347da6a9184b5bfe4e1b814538 AS builder

# Install apt dependencies if needed
RUN DEBIAN_FRONTEND=noninteractive apt-get update && apt-get install -y make curl ca-certificates xz-utils libvulkan-dev && apt-get clean

# ARG ZIG_VERSION=0.17.1
# RUN curl -fsSL https://ziglang.org/download/${ZIG_VERSION}/zig-x86_64-linux-${ZIG_VERSION}.tar.xz \
#     | tar -xJ -C /opt && ln -s /opt/zig-x86_64-linux-${ZIG_VERSION}/zig /usr/local/bin/zig
#
# NOTE: If you want to use a precompiled binary, uncomment
# comment the build binary section and uncomment the use
# precompiled binary section

### Build Binary
# COPY Makefile build.zig build.zig.zon main.zig shader.zig shared.zig /tmp/build/
# RUN make -C /tmp/build/ challenge
# ARG CACHEBUST=1
# SHELL ["/bin/sh", "-c"]
# CMD cp /tmp/build/challenge /dist/challenge

### Use precompiled binary
COPY ./challenge /tmp/build/challenge
COPY ./challenge /dist/challenge

###############
# Base system #
###############
FROM docker.io/library/debian:stable-20261104@sha256:3f0347f4b50e7a54a91d1beaf6ce6fa5aec392347da6a9184b5bfe4e1b814538 AS base

# use stable-backports for mesa > 25.0.7
RUN echo "deb http://deb.debian.org/debian stable-backports main" > /etc/apt/sources.list.d/stable-backports.list \
    && apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y -t stable-backports coreutils libvulkan1 gdbserver mesa-vulkan-drivers && apt-get clean

# Install apt dependencies if needed
RUN DEBIAN_FRONTEND=noninteractive apt-get update && apt-get install -y coreutils libvulkan1 libjxl0.11 mesa-vulkan-drivers gdbserver && apt-get clean

#################
# Runner system #
#################
FROM docker.io/library/alpine:3.24.4@sha256:f59abe656b692d901e184be3445e084786602108599d2a51d229c0f5a48c71bf

RUN apk update && apk add nsjail fakeroot socat && apk cache clean

# Copy base filesystem
COPY --from=base / /jail

# Copy challenge required files
RUN mkdir -p /jail/app
COPY --from=builder /tmp/build/challenge /jail/app/challenge
RUN chmod +x /jail/app/challenge
COPY flag.txt /jail/flag.txt
COPY entrypoint.sh /jail/app/entrypoint.sh

# Zig backtraces without /proc/self/exe
RUN mkdir -p /jail/proc/self && ln -s /app/challenge /jail/proc/self/exe

# add "-m none:/DESTPATH:tmpfs:size=N" before --cwd on nsjail args to have a tmpfs-backed writable DESTPATH of N bytes
# remember that /DESTPATH cannot contain any files coming from /jail (as its a mount). If you want 
# pre-created/copied files in /DESTPATH you should manually copy them in entrypoint.sh
# Note: /DESTPATH should not contain /jail as a prefix

SHELL ["/bin/sh", "-c"]
CMD nsjail \
    --mode l \
    --disable_proc \
    --time_limit ${TIMEOUT} \
    --bindhost 0.0.0.0 \
    --port 1337 \
    --bindmount_ro /jail:/ \
    --rlimit_as 8192 \
    --rlimit_fsize 64 \
    -m none:/dev:tmpfs:mode=555,size=1,uid=65534,gid=65534 \
    -R /dev/urandom \
    -R /dev/random \
    -B /dev/null \
    -R /dev/zero \
    --cwd /app/ \
    -u 1337:1337:1 \
    -g 1337:1337:1 \
    -u 65534:65534:1 \
    -g 65534:65534:1 \
    -- /app/entrypoint.sh
