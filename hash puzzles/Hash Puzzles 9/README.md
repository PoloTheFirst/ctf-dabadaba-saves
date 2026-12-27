# Hash Puzzles 9

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 9 |
| **Category** | hash puzzles |
| **Point Value** | 700 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Unsolved |

## Description

### Hash construction

The internal state is exactly 40 bits, represented as five raw bytes.

The compression function is:

```python
F(state, nonce) = SHA256(state || BE32(nonce))[:5]
```

Where:

- `state` is a five-byte chaining state.
- `nonce` is an unsigned 32-bit integer.
- `BE32(nonce)` encodes the nonce as exactly four big-endian bytes.
- `||` means byte concatenation.
- `[:5]` takes the first five raw digest bytes.

This is a deliberately truncated construction, not full SHA-256.

### Initial states

There are 16 different starting states, numbered 0 through 15.

Generate each state using:

```python
H[i] = SHA256(
    b"HP9|prefix|" + bytes([i])
)[:5]
```

### The diamond

You must construct a binary collision tree with four levels.

At every merge, you are given two existing states, `L` and `R`.

Find two unsigned 32-bit integers `a` and `b` such that:

```text
F(L, a) == F(R, b)
```

The matching state becomes a node in the next level.

#### Level 0

Merge the 16 initial states into eight new states:

- Pair 0: states 0 and 1.
- Pair 1: states 2 and 3.
- Continue through states 14 and 15.

#### Level 1

Merge the eight resulting states into four.

#### Level 2

Merge the four resulting states into two.

#### Level 3

Merge the final two states into one.

In total, you must construct exactly **15 valid collision pairs**.

### Submission format

Submit all 15 collision pairs in level order, followed by the final state:

`a0,b0;a1,b1;...;a14,b14|root`

Rules:

- Each nonce must be exactly eight lowercase hexadecimal characters.
- Pairs must be separated by semicolons.
- The root must be exactly ten lowercase hexadecimal characters.
- Pairs must be listed in their processing order: eight from Level 0, four from Level 1, two from Level 2, and one from Level 3.
- The root must equal the final five-byte state produced by your diamond.
- No spaces, prefixes, or additional text are allowed.

### Objective

Construct a valid diamond in which every one of the 16 different starting states reaches the same final 40-bit state after four compression steps.

Sixteen different histories. One identical ending.

**Make them converge.**
