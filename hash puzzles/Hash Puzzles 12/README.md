# Hash Puzzles 12

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 12 |
| **Category** | hash puzzles |
| **Point Value** | 1000 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Unsolved |

## Description

# Hash Puzzles 12: Carry Chain

Thirty-two inputs. One target.

You've spent the entire series making hashes collide, converge, and cancel.

Now the operation has changed.

There is no XOR this time.

You're working in the additive group of integers modulo \(2^{120}\).

Find 32 distinct nonces, one from each independent hash domain, whose hash values add up to the exact target.

### Hash function

There are 32 independent lanes, numbered `0` through `31`.

For lane `i` and nonce `n`, define:

```python
H(i, n) = SHA256(
    b"HP12|lane|" +
    bytes([i]) +
    BE32(n)
)[:15]
```

Where:

- `bytes([i])` is the single raw byte containing the lane number.
- `BE32(n)` is the nonce encoded as exactly four unsigned big-endian bytes.
- `SHA256` is the standard SHA-256 hash function.
- `[:15]` means the first 15 raw digest bytes.

Interpret the 15-byte digest prefix as an unsigned **120-bit big-endian integer**.

### Objective

Find exactly 32 integers:

`n0, n1, ..., n31`

Such that:

\[
\left(\sum_{i=0}^{31} H(i,n_i)\right)\bmod 2^{120}=T
\]

The target `T`, expressed as exactly 30 lowercase hexadecimal characters, is:

`0e7b7e0b4cf7a8308a1dd067f00c7f`

### Restrictions

Each nonce must satisfy:

`0 <= n < 2097152`

All 32 nonces must be pairwise distinct.

Every nonce must be assigned to its corresponding lane. You cannot reorder lanes or reuse values.

The hash results are treated as integers.

The operation is ordinary integer addition modulo `2^120`, **not bitwise XOR**.

Every bit of the 120-bit result must match the target.

### Submission format

Submit exactly 32 comma-separated nonces.

Each nonce must be written as exactly six lowercase hexadecimal characters.

The first value belongs to lane 0, the second to lane 1, continuing through lane 31.

For example:

`000001,000002,000003,...`

This is only an incomplete format example, not a solution.

Your submission must contain:

- Exactly 32 hexadecimal values.
- Exactly six lowercase hexadecimal characters per value.
- Exactly 31 commas.
- No duplicate nonces.
- No spaces, newlines, `0x` prefixes, or additional text.

### Objective

Find any valid 32-element solution.

Your program must account for carries between bit positions while solving the modular sum equation.

The full SHA-256 digest is not being attacked. This challenge uses a deliberately truncated 120-bit output.

**Thirty-two hashes. One hundred and twenty bits. Make the numbers add up.**
