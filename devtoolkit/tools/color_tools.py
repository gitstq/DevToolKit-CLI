# -*- coding: utf-8 -*-
"""Color conversion utility tools - HEX, RGB, HSL."""

import re
import math


def hex_to_rgb(hex_color: str) -> str:
    """Convert HEX color to RGB."""
    hex_color = hex_color.strip().lstrip("#")
    if len(hex_color) == 3:
        hex_color = "".join(c * 2 for c in hex_color)
    if len(hex_color) != 6:
        raise ValueError("Invalid HEX color (use #RGB or #RRGGBB)")
    try:
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
        return f"RGB({r}, {g}, {b})"
    except ValueError:
        raise ValueError("Invalid HEX color")


def rgb_to_hex(rgb_str: str) -> str:
    """Convert RGB to HEX color."""
    match = re.match(r'(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})', rgb_str.strip())
    if not match:
        raise ValueError("Invalid RGB format (use: R, G, B)")
    r, g, b = int(match.group(1)), int(match.group(2)), int(match.group(3))
    if any(c > 255 for c in (r, g, b)):
        raise ValueError("RGB values must be 0-255")
    return f"#{r:02x}{g:02x}{b:02x}"


def rgb_to_hsl(rgb_str: str) -> str:
    """Convert RGB to HSL."""
    match = re.match(r'(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})', rgb_str.strip())
    if not match:
        raise ValueError("Invalid RGB format")
    r, g, b = int(match.group(1)) / 255, int(match.group(2)) / 255, int(match.group(3)) / 255
    mx, mn = max(r, g, b), min(r, g, b)
    l = (mx + mn) / 2
    if mx == mn:
        h = s = 0
    else:
        d = mx - mn
        s = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
        if mx == r:
            h = (g - b) / d + (6 if g < b else 0)
        elif mx == g:
            h = (b - r) / d + 2
        else:
            h = (r - g) / d + 4
        h *= 60
    return f"HSL({h:.1f}°, {s:.1%}, {l:.1%})"


def hsl_to_rgb(hsl_str: str) -> str:
    """Convert HSL to RGB."""
    match = re.match(r'(\d+\.?\d*)\s*,\s*(\d+\.?\d*)%?\s*,\s*(\d+\.?\d*)%?', hsl_str.strip())
    if not match:
        raise ValueError("Invalid HSL format (use: H, S%, L%)")
    h, s, l = float(match.group(1)), float(match.group(2)) / 100, float(match.group(3)) / 100
    c = (1 - abs(2 * l - 1)) * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = l - c / 2
    if h < 60:
        r1, g1, b1 = c, x, 0
    elif h < 120:
        r1, g1, b1 = x, c, 0
    elif h < 180:
        r1, g1, b1 = 0, c, x
    elif h < 240:
        r1, g1, b1 = 0, x, c
    elif h < 300:
        r1, g1, b1 = x, 0, c
    else:
        r1, g1, b1 = c, 0, x
    r, g, b = round((r1 + m) * 255), round((g1 + m) * 255), round((b1 + m) * 255)
    return f"RGB({r}, {g}, {b})"


def hex_to_hsl(hex_color: str) -> str:
    """Convert HEX to HSL."""
    hex_color = hex_color.strip().lstrip("#")
    if len(hex_color) == 3:
        hex_color = "".join(c * 2 for c in hex_color)
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    return rgb_to_hsl(f"{r}, {g}, {b}")


def hsl_to_hex(hsl_str: str) -> str:
    """Convert HSL to HEX."""
    rgb_str = hsl_to_rgb(hsl_str)
    match = re.match(r'RGB\((\d+),\s*(\d+),\s*(\d+)\)', rgb_str)
    if match:
        r, g, b = int(match.group(1)), int(match.group(2)), int(match.group(3))
        return f"#{r:02x}{g:02x}{b:02x}"
    raise ValueError("Conversion error")


def color_info(color_str: str) -> str:
    """Get comprehensive color information."""
    color_str = color_str.strip()
    # Detect format
    if color_str.startswith("#") or (len(color_str) in (3, 6) and all(c in "0123456789abcdefABCDEF" for c in color_str)):
        hex_val = color_str if color_str.startswith("#") else f"#{color_str}"
        rgb = hex_to_rgb(hex_val)
        hsl = hex_to_hsl(hex_val)
        return (
            f"  🎨 Color Information\n"
            f"  {'─' * 40}\n"
            f"  HEX: {hex_val.upper()}\n"
            f"  RGB: {rgb}\n"
            f"  HSL: {hsl}\n"
            f"  {'─' * 40}\n"
            f"  Preview: {color_preview(hex_val)}"
        )
    elif re.match(r'\d{1,3}\s*,\s*\d{1,3}\s*,\s*\d{1,3}', color_str):
        hex_val = rgb_to_hex(color_str)
        hsl = rgb_to_hsl(color_str)
        return (
            f"  🎨 Color Information\n"
            f"  {'─' * 40}\n"
            f"  HEX: {hex_val.upper()}\n"
            f"  RGB: RGB({color_str})\n"
            f"  HSL: {hsl}\n"
            f"  {'─' * 40}\n"
            f"  Preview: {color_preview(hex_val)}"
        )
    else:
        raise ValueError("Unsupported color format. Use HEX (#RRGGBB) or RGB (R, G, B)")


def color_preview(hex_color: str) -> str:
    """Generate a terminal color preview."""
    hex_color = hex_color.lstrip("#")
    if len(hex_color) == 3:
        hex_color = "".join(c * 2 for c in hex_color)
    r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
    # Determine if text should be light or dark
    luminance = (0.299 * r + 0.587 * g + 0.114 * b) / 255
    text_color = "30" if luminance > 0.5 else "97"
    block = "███"
    return f"\033[48;2;{r};{g};{b}m\033[{text_color}m {block} \033[0m"


def generate_palette(base_hex: str) -> str:
    """Generate a color palette from a base color."""
    base_hex = base_hex.strip().lstrip("#")
    if len(base_hex) == 3:
        base_hex = "".join(c * 2 for c in base_hex)
    r, g, b = int(base_hex[0:2], 16), int(base_hex[2:4], 16), int(base_hex[4:6], 16)

    palette = []
    # Lighter shades
    for i in range(5, 0, -1):
        factor = 1 + i * 0.15
        nr = min(255, int(r * factor))
        ng = min(255, int(g * factor))
        nb = min(255, int(b * factor))
        palette.append(f"  Light-{i}: #{nr:02x}{ng:02x}{nb:02x}")

    palette.append(f"  Base:    #{base_hex}")

    # Darker shades
    for i in range(1, 6):
        factor = 1 - i * 0.15
        nr = max(0, int(r * factor))
        ng = max(0, int(g * factor))
        nb = max(0, int(b * factor))
        palette.append(f"  Dark-{i}:  #{nr:02x}{ng:02x}{nb:02x}")

    return "\n".join(palette)


def contrast_ratio(hex1: str, hex2: str) -> str:
    """Calculate WCAG contrast ratio between two colors."""
    def relative_luminance(hex_c):
        hex_c = hex_c.lstrip("#")
        if len(hex_c) == 3:
            hex_c = "".join(c * 2 for c in hex_c)
        r, g, b = int(hex_c[0:2], 16) / 255, int(hex_c[2:4], 16) / 255, int(hex_c[4:6], 16) / 255
        def linearize(c):
            return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
        return 0.2126 * linearize(r) + 0.7152 * linearize(g) + 0.0722 * linearize(b)

    l1 = relative_luminance(hex1)
    l2 = relative_luminance(hex2)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    ratio = (lighter + 0.05) / (darker + 0.05)

    # WCAG grades
    if ratio >= 7:
        grade = "AAA (Enhanced)"
    elif ratio >= 4.5:
        grade = "AA (Normal)"
    elif ratio >= 3:
        grade = "AA (Large Text)"
    else:
        grade = "❌ Fail"

    return (
        f"  Contrast Ratio: {ratio:.2f}:1\n"
        f"  WCAG Grade: {grade}\n"
        f"  Normal Text (4.5:1): {'✅ Pass' if ratio >= 4.5 else '❌ Fail'}\n"
        f"  Large Text (3:1): {'✅ Pass' if ratio >= 3 else '❌ Fail'}"
    )
