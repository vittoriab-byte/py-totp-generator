# Custom TOTP Generator (RFC 6238)

A minimal, zero-dependency Python implementation of the **TOTP (Time-based One-Time Password)** algorithm used in two-factor authentication apps like Google Authenticator and Authy.

Built as a hands-on security engineering project to understand how 2FA codes work under the hood without relying on third-party libraries.

## How It Works
- Decodes a Base32 secret key into raw bytes (`base64`)
- Calculates the current 30-second time step counter (`time`)
- Packs the counter into 8 big-endian bytes (`struct`)
- Computes an `HMAC-SHA1` digest (`hmac`, `hashlib`)
- Applies dynamic truncation to extract a 6-digit one-time code

## Requirements
- Python 3.x (standard library only — no external packages required)

## Usage
```bash
python totp_custom.py