# Hash Puzzles 10

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 10 |
| **Category** | hash puzzles |
| **Point Value** | 800 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Unsolved |

## Description

# Hash Puzzles 10: Eightfold

Eight different inputs.

Eight different hashes.

One impossible-looking equation.

You've reached the final hash puzzle. Your objective is to find eight integers that satisfy a 72-bit XOR constraint.

Brute force is not going to be your friend.

### Hash function

There are eight independent input domains called lanes, numbered 0 through 7.

For each lane `i` and nonce `n`, define:

```python
H(i, n) = SHA256(
    b"HP10|lane|" +
    bytes([i]) +
    BE32(n)
)[:9]
```

Where:

- `i` is an integer between 0 and 7.
- `n` is an unsigned integer between 0 and 262143.
- `bytes([i])` is one raw byte containing the lane index, not its ASCII decimal representation.
- `BE32(n)` is the nonce encoded as four unsigned big-endian bytes.
- `[:9]` takes the first nine raw digest bytes, giving a 72-bit value.

Interpret each resulting nine-byte value as an unsigned big-endian integer.

### Objective

Find eight integers:

`n0, n1, n2, n3, n4, n5, n6, n7`

Such that:

```text
H(0,n0) XOR
H(1,n1) XOR
H(2,n2) XOR
H(3,n3) XOR
H(4,n4) XOR
H(5,n5) XOR
H(6,n6) XOR
H(7,n7) = 0
```

Every nonce must satisfy:

`0 <= n < 262144`

All eight nonce values must be distinct.

The operation is bitwise XOR, not addition.

All 72 bits of the result must equal zero.

### Submission format

Submit exactly eight comma-separated nonce values.

Every nonce must be encoded using exactly five lowercase hexadecimal characters.

Example format:

`00001,00002,00003,00004,00005,00006,00007,00008`

This is only a formatting example and is not a valid solution.

The nonces must appear in lane order, from lane 0 through lane 7.

### Restrictions

- Exactly one nonce per lane.
- No duplicate nonce values.
- All nonce values must be within the specified range.
- No extra spaces, text, or prefixes.
- The XOR of all eight 72-bit hash values must be exactly zero.

### Your objective

Find a valid eight-element solution.

You are not required to find a full SHA-256 collision. This challenge uses a deliberately truncated hash and an eight-way XOR constraint.

Eight inputs. Seventy-two bits.

**Make them disappear.**
