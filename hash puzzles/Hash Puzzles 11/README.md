# Hash Puzzles 11

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 11 |
| **Category** | hash puzzles |
| **Point Value** | 900 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Unsolved |

## Description

# Hash Puzzles 11: Sixteen Lanes

Eight wasn't enough.

Sixteen independent hash domains. Ninety-six bits. One exact target.

Your objective is to construct a 16-element solution satisfying a 96-bit XOR equation.

Every element must originate from a different input domain. You may select only one integer from each domain.

### Hash function

There are 16 lanes, numbered `0` through `15`.

For lane `i` and nonce `n`, define:

```python
H(i, n) = SHA256(
    b"HP11|lane|" +
    bytes([i]) +
    BE32(n)
)[:12]
```

Where:

- `bytes([i])` represents one raw byte containing the lane index.
- `BE32(n)` encodes the integer as exactly four unsigned big-endian bytes.
- `SHA256` produces a 32-byte digest.
- `[:12]` selects the first 12 raw bytes, producing a 96-bit value.

Interpret each 12-byte result as an unsigned big-endian integer.

### Objective

Find 16 integers:

`n0, n1, ..., n15`

Such that:

```text
H(0,n0) XOR H(1,n1) XOR
H(2,n2) XOR H(3,n3) XOR
H(4,n4) XOR H(5,n5) XOR
H(6,n6) XOR H(7,n7) XOR
H(8,n8) XOR H(9,n9) XOR
H(10,n10) XOR H(11,n11) XOR
H(12,n12) XOR H(13,n13) XOR
H(14,n14) XOR H(15,n15)
```

equals the following exact 96-bit hexadecimal value:

`817e51a589d2db3b84a483da`

### Restrictions

Every nonce must satisfy:

`0 <= n < 1048576`

All 16 nonces must be distinct.

The operation is bitwise XOR, not integer addition.

All 96 bits must match the target exactly.

### Submission format

Submit exactly 16 comma-separated hexadecimal values.

Each nonce must be represented using exactly five lowercase hexadecimal characters.

The nonces must appear in lane order, from lane 0 through lane 15.

Example format:

`00001,00002,00003,...`

The example is incomplete and is not a solution.

Do not include spaces, `0x` prefixes, newlines, or additional text.

### Objective

Find any valid 16-element solution.

There is no requirement to discover a particular predetermined set of nonces.

**Sixteen inputs. One fingerprint. No shortcuts.**
