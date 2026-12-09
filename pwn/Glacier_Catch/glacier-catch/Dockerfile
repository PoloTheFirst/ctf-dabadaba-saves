# Alpine 3.21.3 (base system)

###############
# Base system #
###############
FROM docker.io/library/alpine@sha256:a8560b36e8b8210634f77d9f7f9efd7ffa463e380b75e2e74aff4511df3ef88c

# Install apt dependencies if needed
RUN apk update && apk add --no-cache \
    musl=1.2.5-r9 socat=1.8.1.3-r0 python3=3.12.16-r0 py3-pip=24.3.1-r0 \
    coreutils=9.5-r2 sdl2=2.30.9-r0 xvfb=21.1.16-r0 \
    xdotool=3.20211022.1-r1 libstdc++=14.2.0-r4 libseccomp=2.5.5-r1 \
    && rm -rf /var/cache/apk/*

# Enable the virtual enviroment
RUN python3 -m venv /.venv
ENV PATH="/.venv/bin:$PATH"

# Install pip dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /app/requirements.txt

# Copy challenge required files
RUN mkdir -p /app
COPY entrypoint.sh /app
COPY flag.txt /flag.txt
COPY src/ /app
COPY chip8 /app/chip8
RUN chmod +x /app/app.py
USER 1000:1000

SHELL ["/bin/sh", "-c"]
CMD /app/entrypoint.sh
