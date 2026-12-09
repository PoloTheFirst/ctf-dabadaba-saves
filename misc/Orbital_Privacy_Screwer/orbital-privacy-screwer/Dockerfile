# Alpine 3.21.3 (base system)

###############
# Base system #
###############
FROM docker.io/library/alpine@sha256:a8560b36e8b8210634f77d9f7f9efd7ffa463e380b75e2e74aff4511df3ef88c

# server.py is stdlib only
RUN apk update && apk add --no-cache python3 && rm -rf /var/cache/apk/*

# Copy challenge required files
RUN mkdir -p /app
COPY entrypoint.sh /app
COPY src/ /app
# server.py reads the flag next to itself
COPY flag.txt /app/flag.txt
RUN chmod +x /app/entrypoint.sh /app/server.py

SHELL ["/bin/sh", "-c"]
CMD /app/entrypoint.sh
