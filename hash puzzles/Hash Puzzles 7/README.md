# Hash Puzzles 7

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 7 |
| **Category** | hash puzzles |
| **Point Value** | 500 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Unsolved |

## Description

One collision was easy. Three were manageable.

How about sixty-four?

You are given a custom iterative hash function using SHA-256 with a 40-bit internal state.

Your objective is to construct six sequential collision pairs that generate **64 distinct messages with the same final hash**.

### Hash construction

The internal state is always exactly five bytes.

Initialize it as:

`state = SHA256(b"idktheCTF|HashPuzzles7")[:5]`

For each input nonce `n`, calculate:

`state = SHA256(state || BE32(n))[:5]`

Where:

- `SHA256` produces a 32-byte digest.
- `[:5]` takes the first five raw bytes.
- `BE32(n)` is the nonce as exactly four bytes, unsigned, big-endian.
- `||` means byte concatenation.

### Objective

Construct six pairs of 32-bit unsigned integers:

`(a1, b1), (a2, b2), ..., (a6, b6)`

For each pair:

1. Both values must be different.
2. Hashing either value from the current state must produce the same next state.
3. Continue to the next pair using that resulting state.

Each pair doubles the number of possible messages.

After six successful pairs, all `2^6 = 64` possible nonce sequences must produce the same final five-byte hash.

### Submission format

Submit the six pairs separated by colons.

Within each pair, provide two 8-character lowercase hexadecimal integers separated by a comma.

Format:

`aaaaaaaa,bbbbbbbb:cccccccc,dddddddd:...`

Exactly six pairs are required.

All values must be valid unsigned 32-bit integers.

You are not being asked to find a full SHA-256 collision. You're being asked to exploit the structure of this truncated iterative hash.

**Build sixty-four messages. Make them indistinguishable to the hash.**
