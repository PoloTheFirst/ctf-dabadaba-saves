# Fault Domain

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Fault Domain |
| **Category** | programming |
| **Point Value** | 1000 |
| **Challenge Type** | code |
| **Solved Status** | Unsolved |

## Description

# Fault Domain

Your operating system is gone.

The processes are still running. The memory is still mapped. The files are still open.

Unfortunately, you're now responsible for the kernel.

Implement a deterministic virtual operating system supporting processes, virtual memory, copy-on-write, file descriptors, pipes, a bytecode interpreter, CPU scheduling, and historical snapshots.

Your implementation must reproduce every observable result exactly.

## 1. Input and output

The first line contains two integers:

`F Q`

- `F` is the maximum number of physical memory frames.
- `Q` is the number of top-level commands.

The next `Q` commands describe kernel operations.

Each command normally occupies one line. The `PROGRAM` command consumes additional lines containing bytecode instructions, but counts as only one top-level command.

Every top-level command produces exactly one output line.

Bytecode `PRINT` instructions additionally produce output lines during `RUN`, before that command's final status line.

Do not print prompts, debugging messages, or additional text.

All hexadecimal output must be lowercase.

## 2. Virtual memory

The virtual address space uses 16-byte pages.

Valid virtual page numbers are from `0` through `65535`.

The virtual address corresponding to page `p` and offset `o` is:

`address = 16 * p + o`

Where `0 <= o < 16`.

Every process has its own page table.

Each mapped page refers to a physical frame containing exactly 16 bytes.

Newly allocated frames are initialized to zero.

The system supports two permissions:

- `R`: Read-only.
- `RW`: Read and write.

All mapped pages are readable.

### Physical memory limit

At most `F` distinct physical frames may exist at any moment.

A frame remains allocated as long as it is referenced by at least one current process or retained snapshot.

When no references remain, the frame is immediately released.

`FORK` initially shares physical frames with the parent.

`SNAP` initially shares physical frames with the current state.

Whenever a process writes to a frame referenced by multiple page-table entries or snapshots, the kernel must first allocate a private copy.

This is copy-on-write.

Copy-on-write happens on every successful write to a shared frame, even if the new byte equals its old value.

If a required allocation would exceed `F`, the operation fails atomically with:

`ERR OOM`

### Memory commands

`MAP pid page mode`

Allocate and map a new zero-filled frame.

Output `OK`, `ERR EXISTS` if already mapped, or `ERR OOM` if no frame is available.

`UNMAP pid page`

Remove the page mapping.

Output `OK` or `ERR UNMAPPED`.

`PROTECT pid page mode`

Change the mapped page's permissions.

Output `OK` or `ERR UNMAPPED`.

`POKE pid address byte`

Store an unsigned byte between 0 and 255.

Output `OK`, `ERR UNMAPPED`, `ERR PROTECT`, or `ERR OOM`.

Check errors in that order. An unsuccessful write must not modify memory or any reference counts.

`PEEK pid address`

Print the byte's unsigned decimal value, or `ERR UNMAPPED`.

`HASH pid address length`

Calculate a 32-bit FNV-1a hash over the specified consecutive memory bytes.

Initialize:

`h = 2166136261`

For each byte `b`, in increasing address order:

`h = ((h XOR b) * 16777619) modulo 2^32`

Print the resulting value as exactly eight lowercase hexadecimal characters.

If any byte in the requested range is unmapped, output `ERR UNMAPPED` and do not calculate a partial hash.

For a zero-length range, the hash is the unmodified initial value.

`FRAMES`

Print the number of distinct allocated physical frames, counting all frames referenced by current processes and retained snapshots.

## 3. Processes

A process has:

- An integer PID.
- A page table.
- A file descriptor table.
- Four signed 64-bit registers, numbered 0 through 3.
- A bytecode program.
- A program counter.
- A status: `READY` or `BLOCKED`.

New processes begin with all registers equal to zero, program counter zero, no mapped pages, no file descriptors, and an empty program.

### Process commands

`NEW pid`

Create a process and append it to the ready queue.

Output `OK`.

`FORK parent child`

Create a new process by copying the parent's logical state.

The child inherits its registers, program, program counter, page mappings, and file descriptor table.

Physical memory frames are shared using copy-on-write.

File descriptors continue referencing the same open file descriptions and pipe objects.

The child begins READY and is appended to the back of the ready queue.

Output `OK`.

The parent must be READY when this command occurs.

`EXIT pid`

Terminate a process, release its page mappings, and close all its descriptors.

Remove it from the scheduler.

Output `OK`.

`STAT pid`

Print:

`STAT pages fds pc r0 r1 r2 r3 status`

Where `pages` is the number of mapped virtual pages, `fds` is the number of open descriptors, and `pc` is the current zero-based program counter.

## 4. Virtual filesystem

The system maintains a global mapping of filenames to byte arrays.

Files are initially absent.

Filenames contain 1–16 lowercase ASCII letters.

Files are not backed by the host filesystem.

### File descriptors

Each process maintains its own descriptor table.

Allocate the smallest unused integer descriptor greater than or equal to 3.

Opening a file creates a new open file description containing a shared file offset, initially zero.

Duplicating a descriptor or inheriting it through `FORK` shares the same open file description.

Therefore, changing the offset through one such descriptor changes the offset observed by every descriptor referencing that description.

Opening the same file independently creates a separate open file description, with an independent offset.

Opening an existing file does not truncate its contents.

### Filesystem commands

`OPEN pid filename`

Create the file if it does not already exist.

Open it for reading and writing.

Print `FD n`, where `n` is the allocated descriptor.

`DUP pid fd`

Create a new descriptor referencing the same open file description or pipe endpoint.

Print `FD n`.

If the source descriptor is invalid, output `ERR BADFD`.

`SEEK pid fd offset`

Set the shared file offset.

The offset is a non-negative integer.

Output `OK`, or `ERR BADFD` if the descriptor is invalid or refers to a pipe.

`GET pid fd length`

Read up to `length` bytes from a file or pipe.

For ordinary files, read from the current offset and advance by the number of bytes actually read.

Print:

`DATA hexadecimal_bytes`

If no file bytes are available, print:

`DATA -`

`PUT pid fd hexdata`

Write the bytes represented by `hexdata`.

For ordinary files, write at the current offset, overwriting existing bytes and extending the file if necessary.

If the write begins beyond the current file length, fill the intervening gap with zero bytes.

Advance the shared offset by the number of bytes written.

Print:

`WROTE count`

`CLOSE pid fd`

Close the specified descriptor.

Output `OK`, or `ERR BADFD`.

All filenames, lengths, and numeric arguments are valid unless an operation's documented error cases apply.

All `PUT` commands contain at least one byte and use even-length lowercase hexadecimal input.

## 5. Pipes

The kernel supports anonymous pipes.

Every pipe contains a FIFO byte buffer with a capacity of exactly eight bytes.

A pipe has a read endpoint and a write endpoint.

`PIPE pid`

Create a pipe, allocate the two lowest unused descriptors in ascending order, and print:

`PIPE read_fd write_fd`

Each descriptor points to one endpoint of the pipe.

Pipes are inherited and shared through `FORK` and `DUP`.

A pipe's reader and writer counts are determined by the number of currently open descriptors referencing its corresponding endpoint.

Historical snapshots do not count as active readers or writers until restored.

### Pipe reads

`GET` on the read endpoint returns up to the requested number of available bytes.

If bytes are available, consume them and print `DATA` followed by their hexadecimal encoding.

If the buffer is empty and at least one writer exists, print:

`WAIT`

If the buffer is empty and no writers remain, print:

`EOF`

### Pipe writes

`PUT` on the write endpoint writes as many bytes as possible, up to the remaining buffer capacity.

Partial writes are permitted.

Print `WROTE count` for a successful write.

If the buffer is full while readers exist, print:

`WAIT`

If no readers remain, print:

`EPIPE`

Using a read endpoint for writing, a write endpoint for reading, or an invalid descriptor returns:

`ERR BADFD`

A host-level `GET` or `PUT` returning `WAIT` never blocks the process. Only bytecode instructions can change a process to `BLOCKED`.

## 6. Bytecode programs

`PROGRAM pid L`

Install a program containing exactly `L` instructions.

The next `L` input lines contain the instructions.

A process may receive one explicit `PROGRAM` command before its first execution. This can replace a program inherited through `FORK` before the child has executed any instructions.

Installing a program resets the process's registers and program counter to zero, but preserves its memory mappings and file descriptors.

Output `OK`.

Register operands are integers from 0 to 3.

Instructions use zero-based program counters.

### Instruction set

`MOV r value`

Store the signed integer `value` in register `r`.

`ADD r value`

Add `value` to register `r`.

All arithmetic results are guaranteed to fit in signed 64-bit integers.

`LD r address`

Read one virtual-memory byte into register `r`.

If the address is unmapped, set register 0 to `-14` and leave other destination registers unchanged.

`ST address r`

Store the low eight bits of register `r` into the specified virtual-memory address.

If the operation fails because of an unmapped or protected page, set register 0 to `-14`.

If it fails because of insufficient physical memory, set register 0 to `-12`.

`IN r fd`

Read exactly one byte from a file or pipe.

If a byte is available, store its unsigned value in register `r`.

At EOF, store `-1`.

For an invalid descriptor or endpoint, store `-9`.

If the pipe read would return `WAIT`, do not advance the program counter or modify any register. Instead, block the process on that descriptor.

`OUT fd r`

Write the low eight bits of register `r` to the specified descriptor.

If the operation fails with `EPIPE` or `ERR BADFD`, set register 0 to `-32`.

If it would return `WAIT`, do not advance the program counter. Block the process on the descriptor.

`JNZ r target`

If register `r` is nonzero, set the program counter to the absolute instruction index `target`.

Otherwise, continue to the next instruction.

All jump targets are valid.

`PRINT r`

Print:

`OUT pid value`

Where `value` is the signed decimal value in register `r`.

`YIELD`

Consume one execution step without changing any other state.

`HALT`

Terminate the current process, closing its descriptors and releasing its page mappings.

The terminating instruction consumes one execution step.

Every non-blocking instruction other than `JNZ` advances the program counter by one unless it terminates the process.

All programs have valid instruction syntax, and the provided execution traces never attempt to execute beyond the end of an installed program.

## 7. CPU scheduling

The scheduler maintains one FIFO ready queue.

`NEW` and `FORK` append new processes to its end.

The command:

`RUN steps`

Executes up to `steps` instruction attempts.

For each execution step:

1. Remove the process at the front of the ready queue.
2. Execute exactly one instruction.
3. If the process remains READY, append it to the back of the queue.
4. If it becomes BLOCKED, remove it from scheduling until its blocking condition changes.
5. If it terminates, remove it permanently from the live process table.

An instruction that blocks still consumes one execution step.

Stop early if no READY processes remain.

When pipe contents or endpoint counts change, re-evaluate blocked processes.

A blocked reader becomes READY if data becomes available or no writers remain.

A blocked writer becomes READY if space becomes available or no readers remain.

If a blocked process's descriptor has been closed, it also becomes READY so that the instruction can report the error.

Append newly awakened processes to the ready queue in ascending PID order.

If an instruction awakens other processes, enqueue those awakened processes before returning the currently executing process to the ready queue.

The awakened process retries its blocked instruction when scheduled.

After executing, `RUN` prints:

`RAN executed READY ready_count BLOCKED blocked_count`

Any `PRINT` output generated during execution appears before this status line.

No real operating-system threads, clocks, or concurrency are used. The entire simulation is deterministic.

## 8. Historical snapshots

The system can save and restore complete logical snapshots.

`SNAP name`

Create an immutable snapshot of the current kernel state.

Print `OK`.

Each snapshot includes:

- The current process table.
- All page mappings and their sharing relationships.
- Process registers and program counters.
- Programs and process states.
- File contents.
- Open file descriptions and their shared offsets.
- Pipes and their buffered data.
- The scheduler's ready queue and blocked processes.

A snapshot does not contain other snapshots.

Snapshot names are unique and contain 1–16 lowercase ASCII letters.

Physical frames are initially shared between snapshots and current processes. A subsequent write to such a frame must use copy-on-write.

File contents, pipe contents, and file offsets are logically independent between the saved state and future mutations. Shared-descriptor relationships within each saved state must be preserved.

`RESTORE name`

Replace the current live kernel state with an independent logical restoration of the named snapshot.

Output `OK`.

The snapshot itself remains unchanged and may be restored again.

All other snapshots remain available.

`DROP name`

Permanently delete the named snapshot and release physical frames that no longer have any references.

Output `OK`.

All snapshot references are valid, and snapshot names are never reused.

## 9. Constraints

- `1 <= F <= 200000`
- `1 <= Q <= 100000`
- PIDs are positive integers.
- New PIDs have not previously been used in the input trace.
- At most 20,000 live processes.
- At most 256 retained snapshots.
- At most 65,536 virtual pages per process.
- At most 1,000,000 total page-table entries across live processes and snapshots.
- At most 300,000 total executed bytecode instructions.
- `0 <= length <= 4096` for `HASH`.
- `1 <= length <= 64` for `GET`.
- At most 64 bytes per `PUT` command.
- File offsets and file sizes do not exceed 1,000,000 bytes.
- All filenames and snapshot names satisfy their documented formats.
- All process references identify live processes unless otherwise specified.
- All bytecode executions are valid under the rules above.
- The input is syntactically valid.

Your solution must handle large inputs without relying on full memory duplication for every process fork or snapshot.

## 10. Sample input

```text
8 13
NEW 1
MAP 1 0 RW
POKE 1 0 65
PEEK 1 0
FRAMES
FORK 1 2
FRAMES
POKE 2 0 66
FRAMES
PEEK 1 0
PEEK 2 0
EXIT 2
FRAMES
```

## Sample output

```text
OK
OK
OK
65
1
OK
1
OK
2
65
66
OK
1
```

## 11. Solution Integrity Verification

This challenge is subject to additional solution verification for prize-eligible submissions.

The following rules apply:

- AI-assisted development is permitted under the event's rules.
- Fully autonomous solutions are prohibited.
- Organizers may request a technical explanation of a submitted implementation.
- Participants may be asked to explain how two or more kernel subsystems interact.
- Participants may be asked to walk through an additional execution trace or demonstrate a small change to their submitted implementation.
- Verification is handled by event staff, not by an automatic AI-content detector.
- A particular code style, an AI-detector score, or one incorrect explanation does not independently establish a rule violation.

Any additional verification will follow the event's published rules and staff review procedures.

## 12. Your Objective

Implement all supported kernel operations and reproduce the exact output for every valid test case.

A correct implementation must preserve old memory states, maintain descriptor sharing relationships, execute bytecode deterministically, schedule blocked and ready processes correctly, and reclaim resources when references disappear.

This is a systems-programming challenge. Correct output is only one part of the difficulty; the implementation must also handle large workloads efficiently.

**You don't get to reboot.**
