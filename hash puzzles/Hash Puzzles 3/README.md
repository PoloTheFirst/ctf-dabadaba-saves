# Hash Puzzles 3

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 3 |
| **Category** | hash puzzles |
| **Point Value** | 400 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Solved |

## Description

Two was easy. How about three?

Find three distinct ASCII strings whose SHA-256 hashes share the exact same **first 7 hexadecimal characters** (28 bits).

Each string must have a specific prefix:

- `red_<nonce>`
- `blue_<nonce>`
- `green_<nonce>`

Each `<nonce>` must be a decimal integer between `0` and `9999999`, inclusive, without leading zeroes.

### Submission format

`red_<nonce1>|blue_<nonce2>|green_<nonce3>`

### Rules

- All three SHA-256 digests must have identical first 7 hexadecimal characters.
- Hash each individual string separately.
- Do not include the `|` separator when hashing.
- The complete SHA-256 digests do not need to match.
- No leading zeroes in any nonce.

**Example submission:**

`red_123|blue_456|green_789`

This is not a valid collision.

Three messages. One fingerprint. Good luck.
