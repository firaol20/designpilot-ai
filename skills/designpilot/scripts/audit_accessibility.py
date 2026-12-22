#!/usr/bin/env python3
"""DesignPilot accessibility heuristic scanner.

Scans HTML/JSX/TSX/Vue/Svelte files for common accessibility problems.
This is a heuristic linter — it catches frequent mistakes, not all issues.
Always combine with manual inspection and real testing.

Usage:
    python audit_accessibility.py [path] [--json] [--ext jsx tsx html vue svelte]

Standard library only. No dependencies required.
"""

import argparse
import json
import re
import sys
from pathlib import Path

SKIP_DIRS = {"node_modules", ".git", ".next", "dist", "build", "out",
             "coverage", ".venv", "venv", "__pycache__"}

DEFAULT_EXTS = {".html", ".jsx", ".tsx", ".vue", ".svelte"}

# Each rule: (id, severity, description, compiled regex)
RULES = [
    ("img-no-alt", "error",
     "<img> without alt attribute",
     re.compile(r"<img\b(?![^>]*\balt=)[^>]*>", re.I | re.S)),
    ("onlick-nonbutton", "warning",
     "onClick on non-interactive element (div/span) without role/tabIndex",
     re.compile(r"<(div|span)\b[^>]*onClick[^>]*>", re.I | re.S)),
    ("outline-none", "warning",
     "outline: none / outline-none without visible focus replacement",
     re.compile(r"(outline\s*:\s*none|outline-none)", re.I)),
    ("positive-tabindex", "warning",
     "Positive tabindex disrupts natural focus order",
     re.compile(r"tabIndex=[\"']?[1-9]", re.I)),
    ("label-no-for", "warning",
     "<label> without for/htmlFor association (may still wrap input)",
     re.compile(r"<label\b(?![^>]*(for=|htmlFor=))[^>]*>", re.I | re.S)),
    ("input-no-label", "warning",
     "<input> possibly missing accessible name (no aria-label/labelledby)",
     re.compile(r"<input\b(?![^>]*(aria-label|aria-labelledby|id=))[^>]*>", re.I | re.S)),
    ("autofocus", "warning",
     "autoFocus can disorient screen reader users",
     re.compile(r"autoFocus|autofocus", re.I)),
    ("empty-heading", "warning",
     "Heading element with no text content",
     re.compile(r"<h[1-6][^>]*>\s*</h[1-6]>", re.I | re.S)),
    ("missing-lang", "error",
     "<html> without lang attribute",
     re.compile(r"<html\b(?![^>]*\blang=)[^>]*>", re.I | re.S)),
    ("marquee-blink", "error",
     "Deprecated marquee/blink elements",
     re.compile(r"<(marquee|blink)\b", re.I)),
    ("click-without-key", "warning",
     "onClick without keyboard handler (onKeyDown/onKeyUp)",
     re.compile(r"onClick(?![^>]*(onKeyDown|onKeyUp|onKeyPress))", re.I | re.S)),
]


def line_number(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def scan_file(path: Path) -> list:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    findings = []
    for rule_id, severity, desc, pattern in RULES:
        for m in pattern.finditer(text):
            findings.append({
                "file": str(path),
                "line": line_number(text, m.start()),
                "rule": rule_id,
                "severity": severity,
                "message": desc,
                "match": m.group(0)[:80],
            })
    return findings


def iter_files(root: Path, exts: set):
    for dirpath, dirnames, filenames in __import__("os").walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in exts:
                yield p


def main() -> int:
    parser = argparse.ArgumentParser(description="Heuristic accessibility audit.")
    parser.add_argument("path", nargs="?", default=".", help="File or directory to scan")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--ext", nargs="+", default=None,
                        help="File extensions to scan")
    args = parser.parse_args()
    # Ensure output survives non-UTF-8 consoles (e.g. Windows cp1252 with emoji in source)
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

    target = Path(args.path)
    exts = {f".{e.lstrip('.')}" for e in args.ext} if args.ext else DEFAULT_EXTS

    files = [target] if target.is_file() else list(iter_files(target, exts))
    if not files:
        print("No matching files found.", file=sys.stderr)
        return 1

    all_findings = []
    for f in files:
        if f.is_file():
            all_findings.extend(scan_file(f))

    errors = [f for f in all_findings if f["severity"] == "error"]
    warnings = [f for f in all_findings if f["severity"] == "warning"]

    report = {
        "scanned_files": len(files),
        "errors": len(errors),
        "warnings": len(warnings),
        "findings": all_findings,
        "note": "Heuristic scan only — verify manually and with real assistive technology.",
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"# Accessibility audit: {target}")
        print(f"Files scanned: {len(files)}")
        print(f"Errors: {len(errors)}   Warnings: {len(warnings)}\n")
        for f in sorted(all_findings, key=lambda x: (x["file"], x["line"])):
            print(f"[{f['severity'].upper():7}] {f['file']}:{f['line']}  {f['rule']}")
            print(f"         {f['message']}")
            print(f"         > {f['match']}")
        if not all_findings:
            print("No issues found by heuristic rules. Manual review still required.")
        print("\nNote: heuristic scan only — verify manually and with assistive tech.")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
