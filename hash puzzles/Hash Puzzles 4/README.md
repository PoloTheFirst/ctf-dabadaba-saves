# Hash Puzzles 4

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 4 |
| **Category** | hash puzzles |
| **Point Value** | 400 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Solved |

## Description

Nine leaves. One root. The order matters.

You're given nine pieces of data and the SHA-256 Merkle root produced from a secret ordering of those pieces.

Reconstruct the original ordering.

### Leaves

Each leaf has an index:

```text
0: ember
1: cobalt
2: delta
3: quartz
4: orbit
5: willow
6: raven
7: atlas
8: pixel
```

### Hashing rules

1. Convert each leaf's text to ASCII bytes.
2. Hash each leaf as `SHA256(0x00 || leaf_bytes)`.
3. Hash each internal node as `SHA256(0x01 || left_hash || right_hash)`.
4. If a tree level has an odd number of nodes, duplicate the final node at that level.
5. Continue until exactly one hash remains.

`||` denotes byte concatenation. Internal hashes are raw 32-byte digests, not hexadecimal strings.

### Target Merkle root

`5c89132ff29b84f2fe5dee6ee6a5c37398b8795e77ed89d0319833640c5c8526`

### Submission

Submit the nine leaf indices in their correct order, separated by commas.

Example format:

`0,1,2,3,4,5,6,7,8`

Each index must occur exactly once.

The example is not necessarily the solution.
