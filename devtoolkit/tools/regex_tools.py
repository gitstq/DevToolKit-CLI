# -*- coding: utf-8 -*-
"""Regex testing utility tools."""

import re


def test_regex(pattern: str, text: str, flags: str = "") -> str:
    """Test a regex pattern against text and show matches."""
    flag_map = {
        "i": re.IGNORECASE,
        "m": re.MULTILINE,
        "s": re.DOTALL,
        "x": re.VERBOSE,
    }
    combined_flags = 0
    for f in flags.lower():
        if f in flag_map:
            combined_flags |= flag_map[f]

    try:
        compiled = re.compile(pattern, combined_flags)
    except re.error as e:
        raise ValueError(f"Invalid regex: {e}")

    matches = list(compiled.finditer(text))
    groups_info = ""

    if not matches:
        return (
            f"  🔍 Regex Test Results\n"
            f"  {'─' * 40}\n"
            f"  Pattern: /{pattern}/{''.join(flags)}\n"
            f"  Matches: 0\n"
            f"  ❌ No matches found"
        )

    result_lines = [
        f"  🔍 Regex Test Results",
        f"  {'─' * 40}",
        f"  Pattern: /{pattern}/{''.join(flags)}",
        f"  Matches: {len(matches)}",
        f"  {'─' * 40}",
    ]

    for i, match in enumerate(matches[:20]):
        result_lines.append(f"\n  Match #{i + 1}:")
        result_lines.append(f"    Position: {match.start()}:{match.end()}")
        result_lines.append(f"    Text: \"{match.group()}\"")
        if match.groups():
            for j, group in enumerate(match.groups()):
                result_lines.append(f"    Group {j + 1}: \"{group}\"")
        if match.groupdict():
            for name, value in match.groupdict().items():
                result_lines.append(f"    Named '{name}': \"{value}\"")

    # Highlighted text
    result_lines.append(f"\n  📝 Highlighted Text:")
    highlighted = ""
    last_end = 0
    for match in matches:
        highlighted += text[last_end:match.start()]
        highlighted += f"\033[91m\033[4m{text[match.start():match.end()]}\033[0m"
        last_end = match.end()
    highlighted += text[last_end:]
    result_lines.append(f"    {highlighted}")

    return "\n".join(result_lines)


def extract_with_regex(pattern: str, text: str) -> str:
    """Extract all matches using regex."""
    try:
        matches = re.findall(pattern, text)
        if not matches:
            return "No matches found"
        if isinstance(matches[0], tuple):
            return "\n".join(str(m) for m in matches)
        return "\n".join(matches)
    except re.error as e:
        raise ValueError(f"Invalid regex: {e}")


def replace_with_regex(pattern: str, replacement: str, text: str) -> str:
    """Replace regex matches in text."""
    try:
        return re.sub(pattern, replacement, text)
    except re.error as e:
        raise ValueError(f"Invalid regex: {e}")


def common_regex_patterns() -> str:
    """Return a list of commonly used regex patterns."""
    patterns = [
        ("Email", r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}'),
        ("URL", r'https?://[^\s<>"{}|\\^`\[\]]+'),
        ("IPv4", r'\b(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\b'),
        ("IPv6", r'(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}'),
        ("Phone (CN)", r'1[3-9]\d{9}'),
        ("Phone (US)", r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'),
        ("Date (ISO)", r'\d{4}-\d{2}-\d{2}'),
        ("Time (24h)", r'\b(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?\b'),
        ("Hex Color", r'#[0-9a-fA-F]{3,8}\b'),
        ("UUID", r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'),
        ("HTML Tag", r'</?[a-zA-Z][^>]*>'),
        ("Chinese", r'[\u4e00-\u9fff]+'),
        ("Number", r'-?\d+\.?\d*'),
        ("Whitespace", r'\s+'),
    ]
    lines = ["  📋 Common Regex Patterns", f"  {'─' * 50}"]
    for name, pattern in patterns:
        lines.append(f"  {name:15s}: {pattern}")
    return "\n".join(lines)
