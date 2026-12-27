# Hash Puzzles 5

| Field | Value |
| :--- | :--- |
| **Challenge Name** | Hash Puzzles 5 |
| **Category** | hash puzzles |
| **Point Value** | 500 |
| **Challenge Type** | standard |
| **Author** | Zemi |
| **Solved Status** | Solved |

## Description

They built an authentication system using SHA-256.

Unfortunately, someone forgot that a hash function isn't automatically a secure message authentication code.

The server authenticates messages using:

`SHA256(secret || message)`

The secret is an unknown ASCII byte string between 8 and 32 bytes long.

You intercepted this authenticated message:

`user=guest&role=reader`

Its valid SHA-256 authentication digest is:

`bc941c85a8ae3a2985a192b054e1d8cb9eaefa3cd2d63a2a230d184196389fd7`

Your task is to forge a new authenticated message.

### Requirements

- Your forged message must begin with the exact original message bytes.
- It must end with the ASCII bytes `&role=admin`.
- You cannot remove or modify the original message.
- The authentication digest must be valid for the entire forged message.
- You do not know the secret.

### Submission format

`hex_encoded_message|sha256_digest`

The message must be encoded as lowercase hexadecimal so that arbitrary binary padding bytes can be submitted.

The digest must also be lowercase hexadecimal.

The hexadecimal encoding represents the actual message bytes. It is not itself the message being authenticated.

**Can you extend a message without knowing its secret?**
