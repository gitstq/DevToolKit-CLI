# -*- coding: utf-8 -*-
"""Number base conversion utility tools."""

import re


def dec_to_bin(num_str: str) -> str:
    """Convert decimal to binary."""
    try:
        num = int(num_str.strip())
        return f"  Decimal: {num}\n  Binary:  {bin(num)}\n  Octal:   {oct(num)}\n  Hex:     {hex(num)}"
    except ValueError:
        raise ValueError("Invalid decimal number")


def bin_to_dec(bin_str: str) -> str:
    """Convert binary to decimal."""
    try:
        bin_str = bin_str.strip().replace(" ", "")
        num = int(bin_str, 2)
        return f"  Binary:  {bin_str}\n  Decimal: {num}\n  Octal:   {oct(num)}\n  Hex:     {hex(num)}"
    except ValueError:
        raise ValueError("Invalid binary number")


def dec_to_hex(num_str: str) -> str:
    """Convert decimal to hexadecimal."""
    try:
        num = int(num_str.strip())
        return f"  Decimal: {num}\n  Hex:     {hex(num).upper()}\n  Binary:  {bin(num)}\n  Octal:   {oct(num)}"
    except ValueError:
        raise ValueError("Invalid decimal number")


def hex_to_dec(hex_str: str) -> str:
    """Convert hexadecimal to decimal."""
    try:
        hex_str = hex_str.strip().replace(" ", "").lstrip("0x").lstrip("0X")
        num = int(hex_str, 16)
        return f"  Hex:     0x{hex_str.upper()}\n  Decimal: {num}\n  Binary:  {bin(num)}\n  Octal:   {oct(num)}"
    except ValueError:
        raise ValueError("Invalid hexadecimal number")


def dec_to_oct(num_str: str) -> str:
    """Convert decimal to octal."""
    try:
        num = int(num_str.strip())
        return f"  Decimal: {num}\n  Octal:   {oct(num)}\n  Binary:  {bin(num)}\n  Hex:     {hex(num)}"
    except ValueError:
        raise ValueError("Invalid decimal number")


def oct_to_dec(oct_str: str) -> str:
    """Convert octal to decimal."""
    try:
        oct_str = oct_str.strip().replace(" ", "").lstrip("0o").lstrip("0O")
        num = int(oct_str, 8)
        return f"  Octal:   0o{oct_str}\n  Decimal: {num}\n  Binary:  {bin(num)}\n  Hex:     {hex(num)}"
    except ValueError:
        raise ValueError("Invalid octal number")


def any_to_all(num_str: str) -> str:
    """Auto-detect base and convert to all formats."""
    num_str = num_str.strip()
    base = None

    if num_str.startswith("0x") or num_str.startswith("0X"):
        base = 16
        num_str = num_str[2:]
    elif num_str.startswith("0b") or num_str.startswith("0B"):
        base = 2
        num_str = num_str[2:]
    elif num_str.startswith("0o") or num_str.startswith("0O"):
        base = 8
        num_str = num_str[2:]
    elif all(c in "01" for c in num_str) and len(num_str) > 1:
        base = 2
    else:
        base = 10

    try:
        num = int(num_str, base)
    except ValueError:
        raise ValueError(f"Cannot parse number: {num_str}")

    base_names = {2: "Binary", 8: "Octal", 10: "Decimal", 16: "Hexadecimal"}

    return (
        f"  🔢 Number Conversion\n"
        f"  {'─' * 40}\n"
        f"  Input ({base_names.get(base, 'Unknown')}): {num_str}\n"
        f"  {'─' * 40}\n"
        f"  Binary:    {bin(num)}\n"
        f"  Octal:     {oct(num)}\n"
        f"  Decimal:   {num}\n"
        f"  Hex:       {hex(num).upper()}"
    )


def ascii_table(char_range: str = "") -> str:
    """Display ASCII table for specified range."""
    lines = ["  📋 ASCII Table", f"  {'─' * 45}"]
    lines.append(f"  {'Dec':>4s}  {'Hex':>4s}  {'Oct':>6s}  {'Char':>5s}  Description")
    lines.append(f"  {'─' * 45}")

    start, end = 32, 127
    if char_range:
        parts = char_range.split("-")
        if len(parts) == 2:
            try:
                start = max(0, int(parts[0]))
                end = min(127, int(parts[1]))
            except ValueError:
                pass

    for i in range(start, min(end + 1, 128)):
        char = chr(i)
        desc = _ascii_description(i)
        lines.append(f"  {i:4d}  0x{i:02x}  0o{i:03o}  {repr(char):>5s}  {desc}")

    return "\n".join(lines)


def _ascii_description(code: int) -> str:
    """Get ASCII character description."""
    descriptions = {
        32: "Space", 33: "Exclamation", 34: "Quote", 35: "Hash",
        36: "Dollar", 37: "Percent", 38: "Ampersand", 39: "Apostrophe",
        40: "LParen", 41: "RParen", 42: "Asterisk", 43: "Plus",
        44: "Comma", 45: "Hyphen", 46: "Period", 47: "Slash",
        48: "Zero", 57: "Nine", 58: "Colon", 59: "Semicolon",
        60: "Less", 61: "Equal", 62: "Greater", 63: "Question",
        64: "At sign", 65: "A", 90: "Z", 91: "LBracket",
        92: "Backslash", 93: "RBracket", 94: "Caret", 95: "Underscore",
        96: "Backtick", 97: "a", 122: "z", 123: "LBrace",
        124: "Pipe", 125: "RBrace", 126: "Tilde", 127: "DEL",
    }
    return descriptions.get(code, "")
