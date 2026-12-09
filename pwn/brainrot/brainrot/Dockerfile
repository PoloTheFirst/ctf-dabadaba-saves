FROM docker.io/library/ubuntu:24.04 AS base

RUN DEBIAN_FRONTEND=noninteractive apt-get update && \
    apt-get install -y --no-install-recommends bash coreutils qemu-system-x86 python3 && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

FROM docker.io/library/alpine:3.21

RUN apk add --no-cache nsjail

COPY --from=base / /jail
RUN mkdir -p /jail/app
COPY handout/brainrot.vmdk.gz /tmp/chal.vmdk.gz
RUN gunzip -c /tmp/chal.vmdk.gz > /jail/app/chal.vmdk && rm /tmp/chal.vmdk.gz
COPY handout/exe2minixfs  /jail/app/exe2minixfs
COPY helper/entrypoint.sh /jail/app/entrypoint.sh
RUN chmod +x /jail/app/entrypoint.sh /jail/app/exe2minixfs

ENV TIMEOUT=180
EXPOSE 1337

SHELL ["/bin/sh", "-c"]
CMD nsjail \
    --mode l --bindhost 0.0.0.0 --port 1337 \
    --time_limit ${TIMEOUT} \
    --max_cpus 1 \
    --rlimit_as max --rlimit_cpu max --rlimit_fsize max --rlimit_nofile 512 \
    --bindmount_ro /jail:/ \
    -m none:/tmp:tmpfs:size=314572800 \
    -m none:/dev:tmpfs:mode=755,size=4194304 \
    -R /dev/null -R /dev/zero -R /dev/urandom -R /dev/random \
    -u 65534:65534:1 -g 65534:65534:1 \
    --env PATH=/usr/sbin:/usr/bin:/sbin:/bin --env HOME=/tmp --env TMPDIR=/tmp \
    --cwd /app \
    -- /app/entrypoint.sh
