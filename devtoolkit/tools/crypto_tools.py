# -*- coding: utf-8 -*-
"""Hash and cryptography utility tools - MD5, SHA, HMAC."""

import hashlib
import hmac
import os
import struct
import time


def md5_hash(data: str) -> str:
    """Calculate MD5 hash."""
    return hashlib.md5(data.encode("utf-8")).hexdigest()


def sha1_hash(data: str) -> str:
    """Calculate SHA-1 hash."""
    return hashlib.sha1(data.encode("utf-8")).hexdigest()


def sha256_hash(data: str) -> str:
    """Calculate SHA-256 hash."""
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def sha512_hash(data: str) -> str:
    """Calculate SHA-512 hash."""
    return hashlib.sha512(data.encode("utf-8")).hexdigest()


def sha3_256_hash(data: str) -> str:
    """Calculate SHA3-256 hash."""
    return hashlib.sha3_256(data.encode("utf-8")).hexdigest()


def all_hashes(data: str) -> str:
    """Calculate all supported hashes at once."""
    results = []
    hashes = {
        "MD5": hashlib.md5,
        "SHA-1": hashlib.sha1,
        "SHA-256": hashlib.sha256,
        "SHA-384": hashlib.sha384,
        "SHA-512": hashlib.sha512,
        "SHA3-256": hashlib.sha3_256,
        "SHA3-512": hashlib.sha3_512,
    }
    for name, func in hashes.items():
        h = func(data.encode("utf-8")).hexdigest()
        results.append(f"  {name:12s}: {h}")
    return "\n".join(results)


def hmac_sha256(key: str, data: str) -> str:
    """Calculate HMAC-SHA256."""
    return hmac.new(
        key.encode("utf-8"), data.encode("utf-8"), hashlib.sha256
    ).hexdigest()


def hmac_sha512(key: str, data: str) -> str:
    """Calculate HMAC-SHA512."""
    return hmac.new(
        key.encode("utf-8"), data.encode("utf-8"), hashlib.sha512
    ).hexdigest()


def crc32_hash(data: str) -> str:
    """Calculate CRC32 checksum."""
    checksum = binascii.crc32(data.encode("utf-8")) & 0xffffffff
    return f"{checksum:08x}"


def generate_totp_secret() -> str:
    """Generate a random TOTP-compatible secret (Base32)."""
    import base64
    secret_bytes = os.urandom(20)
    return base64.b32encode(secret_bytes).decode("ascii").rstrip("=")


def generate_password(length: int = 16, use_upper: bool = True,
                      use_lower: bool = True, use_digits: bool = True,
                      use_special: bool = True, exclude_ambiguous: bool = False) -> str:
    """Generate a random password with specified criteria."""
    chars = ""
    if use_lower:
        lower = "abcdefghijklmnopqrstuvwxyz"
        if exclude_ambiguous:
            lower = lower.replace("l", "")
        chars += lower
    if use_upper:
        upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if exclude_ambiguous:
            upper = upper.replace("I", "").replace("O", "")
        chars += upper
    if use_digits:
        digits = "0123456789"
        if exclude_ambiguous:
            digits = digits.replace("0", "").replace("1", "")
        chars += digits
    if use_special:
        chars += "!@#$%^&*-_=+?"

    if not chars:
        raise ValueError("At least one character type must be selected")

    password = []
    # Ensure at least one of each selected type
    required = []
    if use_lower and chars:
        required.append("a")
    if use_upper and chars:
        required.append("A")
    if use_digits and chars:
        required.append("1")
    if use_special and chars:
        required.append("!")

    for _ in range(min(len(required), length)):
        password.append(os.urandom(1)[0] % len(chars))
    for _ in range(length - len(password)):
        password.append(os.urandom(1)[0] % len(chars))

    # Shuffle
    for i in range(len(password) - 1, 0, -1):
        j = os.urandom(1)[0] % (i + 1)
        password[i], password[j] = password[j], password[i]

    return "".join(chars[p] for p in password)


def generate_uuid(version: int = 4) -> str:
    """Generate a UUID (v1 or v4)."""
    import uuid
    if version == 1:
        return str(uuid.uuid1())
    return str(uuid.uuid4())


def generate_bulk_uuids(count: int = 10, version: int = 4) -> str:
    """Generate multiple UUIDs."""
    import uuid
    lines = []
    for _ in range(min(count, 100)):
        if version == 1:
            lines.append(str(uuid.uuid1()))
        else:
            lines.append(str(uuid.uuid4()))
    return "\n".join(lines)


def generate_random_string(length: int = 32, charset: str = "alphanumeric") -> str:
    """Generate a random string."""
    charsets = {
        "alphanumeric": "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        "alpha": "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
        "numeric": "0123456789",
        "hex": "0123456789abcdef",
        "binary": "01",
    }
    chars = charsets.get(charset, charsets["alphanumeric"])
    return "".join(chars[os.urandom(1)[0] % len(chars)] for _ in range(length))


def generate_nanoid(size: int = 21) -> str:
    """Generate a NanoID-like short unique identifier."""
    alphabet = "_-0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = []
    for _ in range(size):
        result.append(alphabet[os.urandom(1)[0] % len(alphabet)])
    return "".join(result)


import binascii
