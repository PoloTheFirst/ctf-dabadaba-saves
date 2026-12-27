# Hash Puzzles 8

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 8 |
| **Category** | hash puzzles |
| **Point Value** | 600 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Unsolved |

## Description

# Hash Puzzles 9: Second Opinion

One message. One hash.

Surely there can't be another.

You've been given a deterministic message consisting of 262,144 blocks and its cryptographic commitment.

Your objective is to construct a different message of exactly the same length that produces the same commitment.

You cannot submit the original message.

### The hash function

The hash maintains a 40-bit internal state, represented as exactly five bytes.

The initial state is:

```python
state = SHA256(b"HP9|IV")[:5]
```

Each message block is an unsigned 32-bit integer encoded as four bytes in big-endian order.

The compression function is:

```python
F(state, word) = SHA256(state || BE32(word))[:5]
```

Here, `||` means byte concatenation. All truncation uses raw digest bytes, not hexadecimal characters.

Process each block in order, replacing the state with the result of `F`.

After all 262,144 blocks, calculate the commitment:

```python
SHA256(b"HP9|FINAL|" || state || BE32(262144))
```

The final commitment is the full 32-byte SHA-256 digest, represented in lowercase hexadecimal.

### The original message

The original message contains 262,144 blocks, indexed from `0` through `262143`.

Generate block `i` as:

```python
block[i] = int.from_bytes(
    SHA256(
        b"HP9|original|" + BE32(i)
    )[:4],
    "big"
)
```

The original commitment is:

```text
8b6844e8fbed3c74302032708b2ec42e8bc1ee225322157e044dbec9dbc085d2
```

### Your objective

Construct a second message that:

- Contains exactly 262,144 blocks.
- Differs from the original message in at least 60,000 block positions.
- Produces the exact same final commitment.
- Can be reconstructed from the compact certificate described below.

### Expandable message construction

Your certificate contains exactly 17 collision stages, indexed `0` through `16`.

At stage `i`, the current hash state is `S`.

You must provide two unsigned 32-bit integers `a[i]` and `b[i]` that define two possible branches.

**Short branch:**

One block containing `a[i]`.

Its resulting state is:

```text
F(S, a[i])
```

**Long branch:**

Exactly `2^i` copies of a fixed filler block, followed by one block containing `b[i]`.

The filler is:

```python
FILL(i) = (
    0xA5A5A5A5 ^
    ((0x9E3779B9 * (i + 1)) & 0xFFFFFFFF)
)
```

Both branches must produce the same resulting 40-bit state.

The next stage begins with that shared state.

Repeat for all 17 stages.

### Bridging into the original message

Let `H[j]` represent the original hash state after processing its first `j` blocks.

After all 17 collision stages, call the resulting state `S17`.

Choose:

- An integer `j` satisfying `65536 <= j <= 131089`.
- One 32-bit bridge block `bridge`.

The bridge must satisfy:

```text
F(S17, bridge) == H[j]
```

### Expanding the certificate

The total number of blocks before the bridge must equal `j - 1`.

Calculate:

```python
mask = j - 1 - 17
```

For each stage `i`:

- If bit `i` of `mask` is zero, use the short branch.
- Otherwise, use the long branch.

The selected 17 branches must produce exactly `j - 1` blocks.

Append the bridge as block `j - 1`.

Then append the original blocks with indices `j` through `262143`.

This constructs a full message containing exactly 262,144 blocks.

### Submission format

Submit one line:

`j|bridge|a0,b0;a1,b1;...;a16,b16`

Where:

- `j` is a decimal integer with no leading zeroes.
- Every block value is exactly eight lowercase hexadecimal characters.
- Pairs are separated by semicolons.
- Exactly 17 pairs are required.
- Do not include spaces or additional text.

### Your goal

Produce a certificate whose reconstructed message has the same final commitment as the original, despite differing in at least 60,000 block positions.

**Same length. Same hash. Different history.**
