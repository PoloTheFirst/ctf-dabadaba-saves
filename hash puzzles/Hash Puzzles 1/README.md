# Hash Puzzles 1

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 1 |
| **Category** | hash puzzles |
| **Point Value** | 300 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Solved |

## Description

I've got a hash. You've got a computer.

Find the string that produces the exact SHA-256 digest below.

**Target SHA-256:**

`5e90e15538b1c1985c83f6122e0452e9d4227474c2c7114a96c60c3131ad4e9c`

### Rules

Your submitted string must follow this format:

`idktheCTF-2026:<nonce>`

Where:

- `<nonce>` is a decimal integer between `0` and `20000000`, inclusive.
- No leading zeroes are allowed, except for `0` itself.
- The hash is calculated over the complete ASCII string.
- The SHA-256 digest must match the target exactly.

**Example candidate:**

`idktheCTF-2026:12345`

That example is not the solution.

Submit the complete string, not the hash or the program used to discover it.
