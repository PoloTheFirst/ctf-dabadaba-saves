FROM docker.io/library/alpine@sha256:a8560b36e8b8210634f77d9f7f9efd7ffa463e380b75e2e74aff4511df3ef88c

RUN apk update \
    && apk add --no-cache git-daemon \
    && rm -rf /var/cache/apk/*

RUN mkdir -p /app
COPY entrypoint.sh /app
COPY flag.txt /flag.txt
RUN chmod 0555 /app/entrypoint.sh

EXPOSE 1337
ENTRYPOINT ["/app/entrypoint.sh"]
