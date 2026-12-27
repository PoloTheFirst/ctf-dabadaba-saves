# Hash Puzzles 2

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 2 |
| **Category** | hash puzzles |
| **Point Value** | 300 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Solved |

## Description

Two different messages. One matching fingerprint.

SHA-256 is supposed to make collisions practically impossible. Fortunately, we're only interested in part of the hash.

Your task is to construct **two different ASCII strings whose SHA-256 digests have identical first 9 hexadecimal characters** (36 bits).

Both strings must follow these formats:

**First string:**

`left_<nonce>`

**Second string:**

`right_<nonce>`

Where `<nonce>` is a decimal integer between `0` and `9999999`, inclusive, without leading zeroes.

### Submission format

`left_<nonce1>|right_<nonce2>`

### Requirements

- The two strings must have matching first 9 hexadecimal characters in their SHA-256 digests.
- Both complete strings must follow their required formats.
- No leading zeroes in either nonce.
- Hash only the individual strings, not the separator or combined submission.

### Example submission

`left_12345|right_67890`

This is only an example of the format, not a valid collision.

**Find a collision. Submit the pair.**
