#!/usr/bin/env python3
"""DesignPilot project inspector.

Scans a project directory and reports the technology stack, structure,
routes/pages, components, and styling conventions. Used by the Discover
stage to ground design decisions in evidence.

Usage:
    python inspect_project.py [project_dir] [--json]

Standard library only. No dependencies required.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

# Directories never worth descending into
SKIP_DIRS = {
    "node_modules", ".git", ".next", "dist", "build", "out", ".nuxt",
    ".svelte-kit", "coverage", ".turbo", ".cache", "vendor", "__pycache__",
    ".venv", "venv", "Pods", ".gradle", "DerivedData",
}

# Config files that signal a stack, mapped to the technology they indicate
STACK_MARKERS = {
    "package.json": "Node.js / JS project",
    "pubspec.yaml": "Flutter / Dart",
    "requirements.txt": "Python",
    "pyproject.toml": "Python",
    "tailwind.config.js": "Tailwind CSS",
    "tailwind.config.ts": "Tailwind CSS",
    "postcss.config.js": "PostCSS",
    "tsconfig.json": "TypeScript",
    "next.config.js": "Next.js",
    "next.config.mjs": "Next.js",
    "next.config.ts": "Next.js",
    "vite.config.js": "Vite",
    "vite.config.ts": "Vite",
    "webpack.config.js": "Webpack",
    "app.json": "Expo / React Native",
    "Podfile": "iOS (native)",
    "build.gradle": "Android (native)",
    "build.gradle.kts": "Android (native)",
    "settings.gradle": "Android (native)",
    "pubspec.lock": "Flutter / Dart",
    "Package.swift": "iOS (Swift)",
    "Cargo.toml": "Rust",
    "go.mod": "Go",
    "composer.json": "PHP",
    "Gemfile": "Ruby",
    "*.xcodeproj": "iOS (native)",
}

JS_FRAMEWORKS = {
    "react": "React",
    "react-dom": "React",
    "next": "Next.js",
    "vue": "Vue",
    "nuxt": "Nuxt",
    "svelte": "Svelte",
    "@angular/core": "Angular",
    "expo": "Expo / React Native",
    "react-native": "React Native",
}

ROUTE_PATTERNS = [
    (re.compile(r"app/.+?/page\.(tsx?|jsx?)$"), "App Router page"),
    (re.compile(r"pages/.+?\.(tsx?|jsx?)$"), "Pages Router page"),
    (re.compile(r"src/pages/.+?\.(tsx?|jsx?)$"), "Pages Router page"),
    (re.compile(r"app/.+?/layout\.(tsx?|jsx?)$"), "App Router layout"),
    (re.compile(r"routes?/?.+\.(tsx?|jsx?|dart)$"), "Route file"),
    (re.compile(r".*Screen\.(tsx?|dart)$"), "Screen"),
    (re.compile(r".*Activity\.kt$"), "Android Activity"),
    (re.compile(r".*ViewController\.swift$"), "iOS ViewController"),
]

STYLE_PATTERNS = [
    re.compile(r".*\.module\.(css|scss|sass|less)$"),
    re.compile(r".*\.(css|scss|sass|less)$"),
    re.compile(r".*\.styled\.(tsx?|jsx?)$"),
]

COMPONENT_PATTERNS = [
    re.compile(r".*\.(tsx?|jsx?)$"),
    re.compile(r".*\.dart$"),
    re.compile(r".*\.swift$"),
    re.compile(r".*\.kt$"),
]

MAX_LISTED = 60


def should_skip(path: Path) -> bool:
    return any(part in SKIP_DIRS for part in path.parts)


def read_package_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except (OSError, json.JSONDecodeError):
        return {}


def detect_frameworks(root: Path) -> list:
    """Detect JS frameworks from package.json dependencies."""
    pkg_path = root / "package.json"
    if not pkg_path.exists():
        return []
    pkg = read_package_json(pkg_path)
    deps = {}
    for section in ("dependencies", "devDependencies", "peerDependencies"):
        deps.update(pkg.get(section, {}) or {})
    found = set()
    for dep in deps:
        if dep in JS_FRAMEWORKS:
            found.add(JS_FRAMEWORKS[dep])
        elif dep.startswith("@") and "/" in dep:
            scope = dep.split("/")[0]
            if scope in {"@angular", "@ionic", "@nestjs"}:
                found.add(scope.lstrip("@").title() + (" Native" if "native" in dep else ""))
    return sorted(found)


def detect_styling(root: Path, files: list) -> list:
    found = set()
    for f in files:
        name = f.name
        if name in {"tailwind.config.js", "tailwind.config.ts"}:
            found.add("Tailwind CSS")
        elif name.startswith("styled") or "styled-components" in name:
            found.add("CSS-in-JS")
        if STYLE_PATTERNS[0].match(str(f)):
            found.add("CSS Modules")
        elif any(p.match(str(f)) for p in STYLE_PATTERNS[1:]):
            found.add("Stylesheets")
    # styled-components / emotion in package.json
    pkg_path = root / "package.json"
    if pkg_path.exists():
        pkg = read_package_json(pkg_path)
        deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
        if "styled-components" in deps:
            found.add("styled-components")
        if "@emotion/react" in deps or "@emotion/styled" in deps:
            found.add("Emotion")
    return sorted(found)


def walk_project(root: Path):
    files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        base = Path(dirpath)
        if should_skip(base):
            continue
        for fn in filenames:
            files.append(base / fn)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect a project for DesignPilot discovery.")
    parser.add_argument("project_dir", nargs="?", default=".", help="Project root (default: cwd)")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of text")
    parser.add_argument("--max", type=int, default=MAX_LISTED, help="Max files per category")
    args = parser.parse_args()

    root = Path(args.project_dir).resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 1

    files = walk_project(root)
    rel = lambda p: str(p.relative_to(root)).replace("\\", "/")

    # Stack markers present
    markers = []
    for f in files:
        for marker in STACK_MARKERS:
            if "*" in marker:
                if f.suffix == "." + marker.split("*.")[-1]:
                    markers.append((rel(f), STACK_MARKERS[marker]))
            elif f.name == marker:
                markers.append((rel(f), STACK_MARKERS[marker]))
    markers = sorted(set(markers))

    frameworks = detect_frameworks(root)
    styling = detect_styling(root, files)

    routes, styles, components = [], [], []
    for f in files:
        r = rel(f)
        for pattern, label in ROUTE_PATTERNS:
            if pattern.match(r):
                routes.append((r, label))
                break
        if any(p.match(r) for p in STYLE_PATTERNS):
            styles.append(r)
        elif any(p.match(r) for p in COMPONENT_PATTERNS) and not should_skip(f):
            # Count component-like files, excluding config/test files
            if not re.search(r"(test|spec|config|stories)\.", f.name):
                components.append(r)

    token_files = [rel(f) for f in files
                   if re.search(r"(tokens?|theme|design-system|variables)", f.name, re.I)]
    doc_files = [rel(f) for f in files if f.suffix == ".md" and "node_modules" not in rel(f)]

    report = {
        "root": str(root),
        "total_files_scanned": len(files),
        "stack_markers": [{"file": f, "indicates": t} for f, t in markers],
        "frameworks": frameworks,
        "styling": styling,
        "routes": [{"file": r, "type": t} for r, t in sorted(set(routes))[: args.max]],
        "components": components[: args.max],
        "stylesheets": styles[: args.max],
        "design_token_candidates": token_files[: args.max],
        "documentation": doc_files[: args.max],
    }

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print(f"# Project Inspection: {root}")
    print(f"Files scanned: {len(files)}\n")

    print("## Stack markers")
    for f, t in markers:
        print(f"  {f}  ->  {t}")
    if not markers:
        print("  (none found)")

    print("\n## Frameworks")
    for fw in frameworks or ["(none detected)"]:
        print(f"  {fw}")

    print("\n## Styling")
    for s in styling or ["(none detected)"]:
        print(f"  {s}")

    print(f"\n## Routes / screens ({min(len(routes), args.max)} of {len(routes)})")
    seen = set()
    for r, t in sorted(set(routes)):
        if r in seen:
            continue
        seen.add(r)
        print(f"  [{t}] {r}")
        if len(seen) >= args.max:
            break

    print(f"\n## Components ({min(len(components), args.max)} of {len(components)})")
    for c in components[: args.max]:
        print(f"  {c}")

    print(f"\n## Stylesheets ({min(len(styles), args.max)} of {len(styles)})")
    for s in styles[: args.max]:
        print(f"  {s}")

    print("\n## Design token candidates")
    for t in token_files or ["(none found)"]:
        print(f"  {t}")

    print("\n## Documentation")
    for d in doc_files or ["(none found)"]:
        print(f"  {d}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
