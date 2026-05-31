# -*- coding: utf-8 -*-
"""JSON utility tools - format, minify, validate, query."""

import json
import re
import sys


def format_json(data: str, indent: int = 2) -> str:
    """Format/minify JSON string with pretty-printing."""
    try:
        obj = json.loads(data)
        return json.dumps(obj, indent=indent, ensure_ascii=False)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}")


def minify_json(data: str) -> str:
    """Minify JSON string by removing whitespace."""
    try:
        obj = json.loads(data)
        return json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}")


def validate_json(data: str) -> dict:
    """Validate JSON and return structure info."""
    try:
        obj = json.loads(data)
        info = {
            "valid": True,
            "type": type(obj).__name__,
        }
        if isinstance(obj, dict):
            info["keys_count"] = len(obj)
            info["keys"] = list(obj.keys())[:20]
        elif isinstance(obj, list):
            info["items_count"] = len(obj)
            if obj and isinstance(obj[0], dict):
                info["first_item_keys"] = list(obj[0].keys())[:20]
        return info
    except json.JSONDecodeError as e:
        return {"valid": False, "error": str(e), "line": e.lineno, "column": e.colno}


def jsonpath_query(data: str, path: str) -> str:
    """Simple JSON path query (dot notation)."""
    try:
        obj = json.loads(data)
        keys = path.strip(".").split(".")
        current = obj
        for key in keys:
            if isinstance(current, dict) and key in current:
                current = current[key]
            elif isinstance(current, list):
                try:
                    idx = int(key)
                    current = current[idx]
                except (ValueError, IndexError):
                    raise ValueError(f"Cannot access index '{key}' in list")
            else:
                raise ValueError(f"Path '{key}' not found")
        return json.dumps(current, indent=2, ensure_ascii=False)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}")


def json_to_csv(data: str) -> str:
    """Convert JSON array of objects to CSV format."""
    try:
        obj = json.loads(data)
        if not isinstance(obj, list) or not obj or not isinstance(obj[0], dict):
            raise ValueError("Input must be a non-empty JSON array of objects")
        headers = list(obj[0].keys())
        lines = [",".join(headers)]
        for item in obj:
            values = []
            for h in headers:
                val = item.get(h, "")
                val_str = str(val)
                if "," in val_str or '"' in val_str or "\n" in val_str:
                    val_str = '"' + val_str.replace('"', '""') + '"'
                values.append(val_str)
            lines.append(",".join(values))
        return "\n".join(lines)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}")


def json_diff(data1: str, data2: str) -> str:
    """Compare two JSON objects and show differences."""
    try:
        obj1 = json.loads(data1)
        obj2 = json.loads(data2)
        diffs = _compare(obj1, obj2, "")
        if not diffs:
            return "✅ JSON objects are identical"
        return "\n".join(diffs)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}")


def _compare(obj1, obj2, path: str) -> list:
    """Recursively compare two objects."""
    diffs = []
    if type(obj1) != type(obj2):
        diffs.append(f"  📌 {path or '/'}: type changed {type(obj1).__name__} → {type(obj2).__name__}")
        return diffs
    if isinstance(obj1, dict):
        all_keys = set(list(obj1.keys()) + list(obj2.keys()))
        for key in sorted(all_keys):
            p = f"{path}.{key}" if path else key
            if key not in obj1:
                diffs.append(f"  ➕ {p}: added = {json.dumps(obj2[key], ensure_ascii=False)[:80]}")
            elif key not in obj2:
                diffs.append(f"  ➖ {p}: removed = {json.dumps(obj1[key], ensure_ascii=False)[:80]}")
            else:
                diffs.extend(_compare(obj1[key], obj2[key], p))
    elif isinstance(obj1, list):
        if len(obj1) != len(obj2):
            diffs.append(f"  📌 {path or '/'}: list length {len(obj1)} → {len(obj2)}")
        for i, (v1, v2) in enumerate(zip(obj1, obj2)):
            diffs.extend(_compare(v1, v2, f"{path}[{i}]"))
    elif obj1 != obj2:
        diffs.append(f"  🔄 {path or '/'}: {json.dumps(obj1, ensure_ascii=False)[:50]} → {json.dumps(obj2, ensure_ascii=False)[:50]}")
    return diffs
