#!/usr/bin/env python3
"""DesignPilot installer — copies the skill into your agent's skills directory.

Usage:
    python scripts/install.py [--agent NAME] [--project] [--list] [--force]

Agents: claude-code, codex, gemini, devin, cursor, all (default: all detected)
"""

import argparse
import shutil
import sys
from pathlib import Path

SKILL_SOURCE = Path(__file__).resolve().parent.parent / "skills" / "designpilot"

# name -> list of (scope, relative dir under home or project root)
# scope "home": ~/<dir>   scope "project": ./<dir>
TARGETS = {
    "claude-code": [
        ("home", ".claude/skills"),
        ("project", ".claude/skills"),
    ],
    "codex": [("home", ".codex/skills")],
    "gemini": [("home", ".gemini/skills")],
    "devin": [
        ("project", ".devin/skills"),
        ("home", ".config/devin/skills"),
    ],
    "cursor": [("project", ".cursor/skills")],
}


def resolve(base: Path, rel: str) -> Path:
    return base / rel


def install(agent: str, project: bool, force: bool) -> int:
    if not (SKILL_SOURCE / "SKILL.md").exists():
        print(f"error: skill source not found at {SKILL_SOURCE}", file=sys.stderr)
        return 1

    home = Path.home()
    cwd = Path.cwd()
    failures = 0

    for scope, rel in TARGETS[agent]:
        if scope == "project" and not project:
            continue
        base = cwd if scope == "project" else home
        dest = resolve(base, rel) / "designpilot"

        if dest.exists() and not force:
            # Only overwrite if it's a designpilot install; warn otherwise
            if (dest / "SKILL.md").exists():
                print(f"skip  {dest} (exists — use --force to overwrite)")
                continue
            print(f"skip  {dest} (exists but has no SKILL.md — not a designpilot install)")
            continue

        try:
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(SKILL_SOURCE, dest)
            print(f"ok    {dest}")
        except OSError as e:
            print(f"fail  {dest} ({e})", file=sys.stderr)
            failures += 1

    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Install the DesignPilot skill for your agent.")
    parser.add_argument("--agent", choices=list(TARGETS) + ["all"], default="all",
                        help="which agent target(s) to install (default: all)")
    parser.add_argument("--project", action="store_true",
                        help="also install into project-local skills dirs (./.claude/skills, ./.devin/skills, ./.cursor/skills)")
    parser.add_argument("--list", action="store_true", help="list install targets without installing")
    parser.add_argument("--force", action="store_true", help="overwrite existing installs")
    args = parser.parse_args()

    if args.list:
        for name, targets in TARGETS.items():
            for scope, rel in targets:
                base = Path.cwd() if scope == "project" else Path.home()
                print(f"{name:12} {scope:7} {resolve(base, rel) / 'designpilot'}")
        return 0

    agents = list(TARGETS) if args.agent == "all" else [args.agent]
    rc = 0
    for agent in agents:
        print(f"[{agent}]")
        rc |= install(agent, args.project, args.force)
    return rc


if __name__ == "__main__":
    sys.exit(main())
