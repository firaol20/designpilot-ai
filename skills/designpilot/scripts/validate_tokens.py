#!/usr/bin/env python3
"""DesignPilot token validator.

Validates a design token file for structural consistency. Supports:
  - JSON token files (nested objects of token names to values)
  - CSS files with custom properties (--token-name: value)

Checks:
  - Naming convention (kebab-case, semantic prefixes)
  - Duplicate values that may indicate missing tokens
  - Basic hex color validity
  - Required categories presence (optional, --strict)

Usage:
    python validate_tokens.py <file> [--json] [--strict]

Standard library only.
"""

import argparse
import json
import re
import sys
from pathlib import Path

NAMING_RE = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
CSS_VAR_RE = re.compile(r"^--([a-zA-Z0-9-]+)\s*:\s*([^;]+);")

SEMANTIC_PREFIXES = ("color-", "space-", "font-", "text-", "bg-", "border-",
                     "radius-", "shadow-", "duration-", "ease-", "z-")

# WCAG relative luminance helpers for contrast checks on hex colors

def hex_to_rgb(hex_color: str):
    h = hex_color.lstrip("#")
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h[:3])
    if len(h) != 6:
        return None
    try:
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return None


def luminance(rgb):
    def channel(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(hex1: str, hex2: str):
    rgb1, rgb2 = hex_to_rgb(hex1), hex_to_rgb(hex2)
    if not rgb1 or not rgb2:
        return None
    l1, l2 = luminance(rgb1), luminance(rgb2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def parse_tokens(path: Path):
    """Return flat dict {token_name: value} and raw nested structure."""
    text = path.read_text(encoding="utf-8", errors="replace")
    flat = {}

    if path.suffix == ".css":
        for m in CSS_VAR_RE.finditer(text):
            flat[m.group(1)] = m.group(2).strip()
        return flat, None

    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise SystemExit(f"error: invalid JSON in {path}: {e}")

    def walk(obj, prefix=""):
        if isinstance(obj, dict):
            for k, v in obj.items():
                walk(v, f"{prefix}{k}-" if prefix else f"{k}-")
        elif isinstance(obj, (str, int, float)):
            name = prefix.rstrip("-")
            flat[name] = str(obj)
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                walk(v, f"{prefix}{i}-")

    walk(data)
    return flat, data


def validate(path: Path, strict: bool):
    flat, _ = parse_tokens(path)
    issues = []
    warnings = []

    if not flat:
        issues.append("No tokens found in file")
        return issues, warnings, flat

    # Naming checks
    bad_names = [n for n in flat if not NAMING_RE.match(n.lstrip("-"))]
    if bad_names:
        warnings.append(f"{len(bad_names)} tokens don't follow kebab-case: {bad_names[:5]}")

    camel = [n for n in flat if re.search(r"[a-z][A-Z]", n)]
    if camel:
        warnings.append(f"{len(camel)} tokens use camelCase instead of kebab-case: {camel[:5]}")

    # Duplicate values (informational — may indicate missing semantic layer)
    by_value = {}
    for name, value in flat.items():
        by_value.setdefault(value.strip().lower(), []).append(name)
    dupes = {v: names for v, names in by_value.items() if len(names) > 1 and len(v) > 3}
    if dupes:
        sample = list(dupes.items())[:5]
        warnings.append(f"{len(dupes)} values shared by multiple tokens (check for missing semantic aliases): {sample}")

    # Hex color validity
    hex_tokens = {n: v for n, v in flat.items() if v.strip().startswith("#")}
    bad_hex = {n: v for n, v in hex_tokens.items() if not HEX_RE.match(v.strip())}
    if bad_hex:
        issues.append(f"{len(bad_hex)} invalid hex colors: {dict(list(bad_hex.items())[:5])}")

    # Category coverage (advisory)
    categories = {}
    for name in flat:
        prefix = name.split("-")[0]
        categories[prefix] = categories.get(prefix, 0) + 1
    if strict:
        expected = {"color", "space", "font"}
        missing = expected - set(categories)
        if missing:
            warnings.append(f"Missing expected token categories: {sorted(missing)}")

    # Contrast spot-check: color-text-* vs color-bg-* or color-surface-*
    text_tokens = {n: v for n, v in hex_tokens.items()
                   if re.match(r"(color-)?(text|fg|foreground|on-)", n)}
    bg_tokens = {n: v for n, v in hex_tokens.items()
                 if re.match(r"(color-)?(bg|background|surface)", n)}
    for tn, tv in text_tokens.items():
        for bn, bv in bg_tokens.items():
            ratio = contrast_ratio(tv, bv)
            if ratio is not None and ratio < 4.5:
                warnings.append(f"Possible low contrast: {tn} ({tv}) on {bn} ({bv}) = {ratio:.2f}:1")

    return issues, warnings, flat


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a design token file.")
    parser.add_argument("file", help="Token file (.json or .css)")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="Require core categories")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.is_file():
        print(f"error: not a file: {path}", file=sys.stderr)
        return 1

    try:
        issues, warnings, flat = validate(path, args.strict)
    except SystemExit as e:
        print(e, file=sys.stderr)
        return 1

    result = {
        "file": str(path),
        "tokens": len(flat),
        "issues": issues,
        "warnings": warnings,
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"# Token validation: {path}")
        print(f"Tokens found: {len(flat)}")
        for i in issues:
            print(f"  ISSUE: {i}")
        for w in warnings:
            print(f"  WARN:  {w}")
        if not issues and not warnings:
            print("  OK — no issues found")

    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
