# Node 26.13.0 on Alpine 3.24

###############
# Base system #
###############
FROM docker.io/library/node:26.13.0-alpine3.24@sha256:8996bb5821d62a8fd9bb27c1cb07462f3fdce6e47d640c6a881ead0b064ce216

# Copy challenge required files
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev --ignore-scripts
COPY entrypoint.sh .
COPY flag.txt /flag.txt
COPY src/ .

CMD ["./entrypoint.sh"]
