# -*- coding: utf-8 -*-
"""Text processing utility tools - stats, transform, clean."""

import re
import string


def word_count(data: str) -> str:
    """Count characters, words, lines, sentences."""
    chars = len(data)
    chars_no_space = len(data.replace(" ", "").replace("\n", "").replace("\r", "").replace("\t", ""))
    words = len(data.split()) if data.strip() else 0
    lines = data.count("\n") + 1 if data else 0
    sentences = len(re.split(r'[.!?。！？]+', data)) - 1
    paragraphs = len(re.split(r'\n\s*\n', data))

    # Reading time estimate (avg 200 words/min for English, 400 chars/min for CJK)
    cjk_chars = len(re.findall(r'[\u4e00-\u9fff\u3040-\u309f\u30a0-\u30ff]', data))
    eng_words = words
    read_time_min = max(cjk_chars / 400, eng_words / 200)
    read_time = f"{int(read_time_min)}m {int((read_time_min % 1) * 60)}s" if read_time_min >= 1 else f"{int(read_time_min * 60)}s"

    return (
        f"  📊 Text Statistics\n"
        f"  {'─' * 35}\n"
        f"  Characters (total):      {chars:,}\n"
        f"  Characters (no spaces):  {chars_no_space:,}\n"
        f"  Words:                  {words:,}\n"
        f"  Lines:                  {lines:,}\n"
        f"  Sentences:              {max(sentences, 0):,}\n"
        f"  Paragraphs:             {max(paragraphs, 1):,}\n"
        f"  CJK Characters:         {cjk_chars:,}\n"
        f"  {'─' * 35}\n"
        f"  📖 Estimated reading time: {read_time}"
    )


def to_uppercase(data: str) -> str:
    """Convert text to uppercase."""
    return data.upper()


def to_lowercase(data: str) -> str:
    """Convert text to lowercase."""
    return data.lower()


def to_titlecase(data: str) -> str:
    """Convert text to title case."""
    return data.title()


def to_camelcase(data: str) -> str:
    """Convert snake_case or kebab-case to camelCase."""
    words = re.split(r'[_\-\s]+', data)
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])


def to_pascalcase(data: str) -> str:
    """Convert snake_case or kebab-case to PascalCase."""
    words = re.split(r'[_\-\s]+', data)
    return "".join(w.capitalize() for w in words)


def to_snakecase(data: str) -> str:
    """Convert camelCase or PascalCase to snake_case."""
    s1 = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1_\2', data)
    s2 = re.sub(r'([a-z\d])([A-Z])', r'\1_\2', s1)
    return s2.lower().replace("-", "_").replace(" ", "_")


def to_kebabcase(data: str) -> str:
    """Convert camelCase or snake_case to kebab-case."""
    s1 = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1-\2', data)
    s2 = re.sub(r'([a-z\d])([A-Z])', r'\1-\2', s1)
    return s2.lower().replace("_", "-").replace(" ", "-")


def remove_duplicates_lines(data: str) -> str:
    """Remove duplicate lines, preserving order."""
    seen = set()
    lines = data.split("\n")
    result = []
    for line in lines:
        if line not in seen:
            seen.add(line)
            result.append(line)
    return "\n".join(result)


def sort_lines(data: str, reverse: bool = False) -> str:
    """Sort lines alphabetically."""
    lines = data.split("\n")
    lines.sort(reverse=reverse)
    return "\n".join(lines)


def reverse_text(data: str) -> str:
    """Reverse text character by character."""
    return data[::-1]


def reverse_lines(data: str) -> str:
    """Reverse line order."""
    lines = data.split("\n")
    return "\n".join(lines[::-1])


def trim_lines(data: str) -> str:
    """Trim whitespace from each line."""
    lines = data.split("\n")
    return "\n".join(line.strip() for line in lines)


def remove_empty_lines(data: str) -> str:
    """Remove empty lines."""
    lines = data.split("\n")
    return "\n".join(line for line in lines if line.strip())


def extract_emails(data: str) -> str:
    """Extract email addresses from text."""
    pattern = r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}'
    emails = re.findall(pattern, data)
    if not emails:
        return "No email addresses found"
    return "\n".join(sorted(set(emails)))


def extract_urls(data: str) -> str:
    """Extract URLs from text."""
    pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    urls = re.findall(pattern, data)
    if not urls:
        return "No URLs found"
    return "\n".join(sorted(set(urls)))


def extract_numbers(data: str) -> str:
    """Extract numbers from text."""
    numbers = re.findall(r'-?\d+\.?\d*', data)
    if not numbers:
        return "No numbers found"
    return "\n".join(numbers)


def slugify(data: str) -> str:
    """Convert text to URL-friendly slug."""
    slug = data.lower().strip()
    slug = re.sub(r'[^\w\s-]', '', slug)
    slug = re.sub(r'[\s_]+', '-', slug)
    slug = re.sub(r'-+', '-', slug)
    return slug.strip("-")


def text_diff(data1: str, data2: str) -> str:
    """Simple line-by-line diff between two texts."""
    lines1 = data1.split("\n")
    lines2 = data2.split("\n")
    diffs = []
    max_len = max(len(lines1), len(lines2))
    for i in range(max_len):
        l1 = lines1[i] if i < len(lines1) else None
        l2 = lines2[i] if i < len(lines2) else None
        if l1 != l2:
            if l1 is None:
                diffs.append(f"  ➕ Line {i+1}: + {l2}")
            elif l2 is None:
                diffs.append(f"  ➖ Line {i+1}: - {l1}")
            else:
                diffs.append(f"  🔄 Line {i+1}:")
                diffs.append(f"    - {l1}")
                diffs.append(f"    + {l2}")
    if not diffs:
        return "✅ Texts are identical"
    return f"Found {len(diffs)} differences:\n" + "\n".join(diffs)
