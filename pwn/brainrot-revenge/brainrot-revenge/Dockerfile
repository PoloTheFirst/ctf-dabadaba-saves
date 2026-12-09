FROM localhost/brainrot
COPY flag.txt /tmp/f
RUN dd if=/dev/zero of=/jail/app/chal.vmdk bs=512 seek=109872 count=8 conv=notrunc 2>/dev/null && \
    tr -d '\n' < /tmp/f | dd of=/jail/app/chal.vmdk bs=1 seek=56254464 conv=notrunc 2>/dev/null && \
    rm -f /tmp/f /jail/app/pow
ENV TIMEOUT=180
