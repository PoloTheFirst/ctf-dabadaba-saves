.PHONY: challenge clean

ZIG ?= zig
OPTIMIZE ?= safe

challenge:
	${ZIG} build -Doptimize=${OPTIMIZE} -Dcpu=baseline
	cp zig-out/bin/challenge challenge

clean:
	${RM} -rf challenge zig-out .zig-cache
