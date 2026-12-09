# Ubuntu 22.04.5 LTS
# SageMath version 10.6 stable
# Python 3.12.5
FROM docker.io/sagemath/sagemath@sha256:19995db6194f4a4bab18ce9a88556fd15b9ed5e916b4504fefe618a7796ddbdb

# Run as root user
USER 0

# If you need to install packages, add these lines to freeze package versions and maintain reproducibility
ADD --chmod=0755 \
    --checksum=sha256:c125df9762b0c7233459087bb840c0e5dbfc4d9690ee227f1ed8994f4d51d2e0 \
    https://raw.githubusercontent.com/reproducible-containers/repro-sources-list.sh/v0.1.4/repro-sources-list.sh \
    /usr/local/bin/repro-sources-list.sh

RUN repro-sources-list.sh

# Install apt dependencies if needed
RUN DEBIAN_FRONTEND=noninteractive apt-get update \
    && apt-get install -y \
        python3 \
        socat \
        coreutils \
    && apt-get clean

WORKDIR /app
RUN chown -R 1000:1000 /app

# Copy challenge required files
COPY challenge.sage /app/.
COPY flag.txt /app/.

RUN sage -preparse challenge.sage

CMD "socat -T ${TIMEOUT} TCP-LISTEN:1337,nodelay,reuseaddr,fork EXEC:\"/usr/bin/timeout -k 5 ${TIMEOUT} python3 challenge.sage.py\""
