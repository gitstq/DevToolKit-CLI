# -*- coding: utf-8 -*-
"""Encoding/Decoding utility tools - Base64, URL, HTML entities."""

import base64
import urllib.parse
import html
import re
import binascii


def base64_encode(data: str) -> str:
    """Encode string to Base64."""
    try:
        encoded = base64.b64encode(data.encode("utf-8")).decode("ascii")
        return encoded
    except Exception as e:
        raise ValueError(f"Base64 encode error: {e}")


def base64_decode(data: str) -> str:
    """Decode Base64 string."""
    try:
        # Clean whitespace
        data = data.strip().replace("\n", "").replace(" ", "")
        decoded = base64.b64decode(data).decode("utf-8")
        return decoded
    except binascii.Error:
        raise ValueError("Invalid Base64 input")
    except UnicodeDecodeError:
        # Try latin-1 fallback
        try:
            decoded = base64.b64decode(data).decode("latin-1")
            return decoded
        except Exception:
            raise ValueError("Cannot decode Base64 to text (possibly binary data)")


def base64_encode_file(data: str) -> str:
    """Encode string as Base64 file-safe format (URL-safe)."""
    try:
        encoded = base64.urlsafe_b64encode(data.encode("utf-8")).decode("ascii")
        return encoded
    except Exception as e:
        raise ValueError(f"Base64 URL-safe encode error: {e}")


def base64_decode_file(data: str) -> str:
    """Decode URL-safe Base64 string."""
    try:
        data = data.strip().replace("\n", "").replace(" ", "")
        decoded = base64.urlsafe_b64decode(data).decode("utf-8")
        return decoded
    except Exception:
        raise ValueError("Invalid URL-safe Base64 input")


def url_encode(data: str) -> str:
    """URL-encode a string."""
    return urllib.parse.quote(data, safe="")


def url_decode(data: str) -> str:
    """URL-decode a string."""
    try:
        return urllib.parse.unquote(data)
    except Exception as e:
        raise ValueError(f"URL decode error: {e}")


def url_encode_component(data: str) -> str:
    """URL-encode a string component (preserves /, :, etc.)."""
    return urllib.parse.quote(data, safe="/:&?=#")


def html_encode(data: str) -> str:
    """Encode HTML special characters."""
    return html.escape(data)


def html_decode(data: str) -> str:
    """Decode HTML entities."""
    return html.unescape(data)


def hex_encode(data: str) -> str:
    """Encode string to hexadecimal."""
    try:
        return data.encode("utf-8").hex()
    except Exception as e:
        raise ValueError(f"Hex encode error: {e}")


def hex_decode(data: str) -> str:
    """Decode hexadecimal to string."""
    try:
        data = data.strip().replace(" ", "").replace("\n", "")
        return bytes.fromhex(data).decode("utf-8")
    except ValueError:
        raise ValueError("Invalid hexadecimal input (must be even length, 0-9a-f)")
    except UnicodeDecodeError:
        raise ValueError("Cannot decode hex to UTF-8 text")


def unicode_encode(data: str) -> str:
    """Encode string to Unicode escape sequences."""
    result = []
    for char in data:
        code = ord(char)
        if code > 127:
            result.append(f"\\u{code:04x}")
        else:
            result.append(char)
    return "".join(result)


def unicode_decode(data: str) -> str:
    """Decode Unicode escape sequences to string."""
    try:
        return data.encode("utf-8").decode("unicode_escape")
    except Exception:
        # Manual decode
        def replace_unicode(match):
            return chr(int(match.group(1), 16))
        return re.sub(r"\\u([0-9a-fA-F]{4})", replace_unicode, data)


def rot13(data: str) -> str:
    """Apply ROT13 cipher."""
    import codecs
    return codecs.encode(data, "rot_13")


def binary_encode(data: str) -> str:
    """Encode string to binary representation."""
    return " ".join(format(ord(c), "08b") for c in data)


def binary_decode(data: str) -> str:
    """Decode binary string to text."""
    try:
        data = data.strip().replace(" ", "")
        # Pad to multiple of 8
        padding = (8 - len(data) % 8) % 8
        data = data + "0" * padding
        chars = [data[i:i+8] for i in range(0, len(data), 8)]
        return "".join(chr(int(b, 2)) for b in chars if int(b, 2) > 0)
    except Exception:
        raise ValueError("Invalid binary input")
