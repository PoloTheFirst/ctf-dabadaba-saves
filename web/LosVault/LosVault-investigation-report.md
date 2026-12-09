# LosVault investigation report

Date: 2026-11-21

## Current status

The supplied RSA key-generation code has a practical factorization weakness. Recovery and public-key discovery scripts have been prepared, but the vulnerable public key has not yet been obtained. No challenge private key or flag has been recovered.

The captured vault page provides a concrete next lead: **Capture session** and **Review evidence** features that were not inspected in the supplied HAR.

## Challenge context

- Application: <https://losvault.web.glacierctf.com>
- Description: a document vault with transparency reports and file reviews.
- Challenge files inspected:
  - `/home/polo01/Documents/3-glacierctf/web/LosVault/README.md`
  - `/home/polo01/Documents/3-glacierctf/web/LosVault/suspicious_note.md`
  - `/home/polo01/Documents/3-glacierctf/web/LosVault/login.har`

The challenge files and the working scripts are in different directory trees. Scripts created during this session are under `/home/polo01/Documents/ChatGPT/3-glacierctf/`.

## RSA weakness

The supplied code generates a 512-bit prime and chooses the other prime by searching upward from:

```python
candidate = p + (1 << 240)
```

Consequently, the primes satisfy approximately:

```text
q - p ≈ 2^240
n = p × q
e = 65537
```

The modulus is explicitly constrained to 1024 bits. The unusually small separation between its prime factors makes Fermat factorization effective:

```text
a = (p + q) / 2
b = (p - q) / 2
n = a² - b²
```

Starting at `ceil(sqrt(n))`, an attacker searches for an integer square `a² - n = b²`, then recovers the factors as `a + b` and `a - b`. For this generation pattern, the first candidate is overwhelmingly likely to succeed.

After factoring, the private exponent is reconstructed with:

```python
lam = lcm(p - 1, q - 1)
d = pow(e, -1, lam)
```

The code reveals the weakness, but it does not reveal the actual randomly generated modulus. We still need the public key used by the challenge.

## Firefox certificate finding

The hexadecimal value supplied during the session was confirmed by its screenshot to be an RSA modulus with:

- Key size: **2048 bits** (256 bytes).
- Public exponent: **65537**.

This key cannot have been produced by the supplied generator, which produces a 1024-bit modulus. It likely belongs to the website's external HTTPS connection. That attribution is an inference; the size mismatch is confirmed.

## Tools created

### Private-key recovery

Script: [recover_rsa.py](recover_rsa.py)

Features:

- Accepts PEM, DER, and OpenSSH RSA public keys.
- Uses bounded Fermat factorization.
- Reconstructs and validates the RSA private key through `cryptography`.
- Writes an unencrypted PKCS#8 PEM with owner-only permissions.
- Refuses to overwrite an existing output file.

Example, after obtaining the correct public key:

```bash
cd /home/polo01/Documents/ChatGPT/3-glacierctf
uv run recover_rsa.py public.pem -o recovered_private.pem
```

Validation completed using a generated key following the supplied prime-spacing pattern:

- Factorization succeeded in one step.
- Supported public-key formats were tested.
- Signatures from the recovered key verified against the original public key.
- OpenSSL validated the recovered private key.
- Output permissions, overwrite protection, and search limits were checked.

These checks validate the script; they do not constitute recovery of the challenge's actual key.

### Public-key discovery

Script: [find_public_key.py](find_public_key.py)

Features:

- Checks a target URL, common key endpoints, and selected linked resources.
- Restricts website requests and redirects to the same origin.
- Scans exported HAR responses locally, including response headers.
- Extracts RSA keys from PEM, DER, certificates, JWK/JWKS, numeric JSON fields, and JWT headers that embed key material.
- Saves deduplicated public keys and a manifest listing their sizes and sources.

Website mode:

```bash
cd /home/polo01/Documents/ChatGPT/3-glacierctf
uv run find_public_key.py https://losvault.web.glacierctf.com/
```

HAR mode:

```bash
uv run find_public_key.py \
  /home/polo01/Documents/3-glacierctf/web/LosVault/login.har
```

The user reported that neither mode located the target key. Extraction and discovery behavior were validated with local fixtures and simulated website responses. Website mode does not log in or execute JavaScript; HAR mode can only inspect data included in the export. A signed token without embedded key material does not normally disclose its public key.

## HAR findings

The supplied HAR contains eight requests:

- Two successful requests to `/vault`.
- Two stylesheet requests.
- Three favicon requests returning 404.
- One POST to `/login`, returning a 302 redirect.

The login response has no captured body and no `Set-Cookie` header. Requests already include an authenticated session cookie.

The cookie's structure appears consistent with a Flask-style signed session containing a `user_id`, rather than an RSA JWT. This is a format inference, not confirmation from server source. Three dot-separated segments alone do not prove a value is a JWT.

No credentials or complete session tokens are reproduced in this report.

### Application routes revealed by the vault page

The captured HTML shows:

- `/transparency` — transparency information.
- `/upload` — file upload form.
- `/api/admin/capture-tls/1823` — POST action labelled **Capture session**.
- `/api/admin/capture-tls/1718` — another file's **Capture session** action.
- `/vault/evidence/1823` — **Review evidence** page.
- `/vault/evidence/1718` — another file's **Review evidence** page.

The capture buttons have the tooltip **Capture a privileged audit session**. The file identifiers above come from this HAR and may differ for another account or later uploads.

The HAR does **not** contain responses from the transparency, capture, or evidence routes. Their contents and behavior have not yet been verified.

## Working hypothesis

The application's capture feature suggests that downloadable evidence may contain an internal TLS session and its server certificate. The vulnerable 1024-bit RSA key may belong to that internal connection, rather than to the public website's external HTTPS connection.

This would explain the unsuccessful login-response searches and the unrelated 2048-bit browser certificate. It remains a hypothesis until the evidence is inspected.

Recovering an RSA private key does not automatically decrypt every TLS capture. The next step depends on the captured protocol, negotiated cipher suite, and whether the handshake uses RSA key exchange or forward-secret key agreement.

## Recommended next steps

1. Open **Transparency** in the authenticated application and inspect its contents.
2. Click **Capture session** for one of the user's uploaded files.
3. Open that file's **Review evidence** page.
4. Download any offered packet capture, certificate, or audit artifact.
5. Inspect the evidence for a TLS certificate containing a 1024-bit RSA public key.
6. If found, extract that public key to PEM and run `recover_rsa.py`.
7. Determine how the recovered private key applies to the captured protocol and the remaining challenge objective.

The immediate next task is to obtain and inspect the review evidence, rather than repeat generic public-key endpoint searches.
