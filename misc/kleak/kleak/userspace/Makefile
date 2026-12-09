CC = gcc
STRIP = strip
DESTDIR ?= ../buildroot/rootfs_overlay

CFLAGS := -O2 -Wall -Wextra -Werror -fstack-protector-strong
CPPFLAGS := -D_GNU_SOURCE -D_FORTIFY_SOURCE=2
LDFLAGS := -static -Wl,-z,relro,-z,now,-z,noexecstack

.PHONY: all clean install

all: challenge

challenge: main.c
	$(CC) $(CPPFLAGS) $(CFLAGS) $(LDFLAGS) -o $@ $<
	$(STRIP) $@

install: challenge
	install -D -m 0755 challenge $(DESTDIR)/usr/bin/challenge

clean:
	$(RM) challenge compile_commands.json
