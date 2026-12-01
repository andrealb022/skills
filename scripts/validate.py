#!/usr/bin/env python3
"""Validate the marketplace catalog.

Checks: required fields, name format, unique plugin names, that every
`github` source points to a repository with a plugin manifest, and that
the README lists every plugin.
Usage: python3 scripts/validate.py [--offline]
"""
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def remote_manifest_exists(repo: str, ref: str) -> bool:
    url = f"https://raw.githubusercontent.com/{repo}/{ref}/.claude-plugin/plugin.json"
    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            json.load(resp)
        return True
    except (urllib.error.URLError, json.JSONDecodeError):
        return False


def main() -> int:
    offline = "--offline" in sys.argv
    errors = []
    data = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    for key in ("name", "owner", "plugins"):
        if key not in data:
            errors.append(f"marketplace: missing '{key}'")
    if not NAME_RE.match(data.get("name", "")):
        errors.append(f"marketplace: name '{data.get('name')}' must be kebab-case")
    if not data.get("owner", {}).get("name"):
        errors.append("marketplace: owner.name is required")

    seen = set()
    for i, plugin in enumerate(data.get("plugins", [])):
        name = plugin.get("name", "")
        where = f"plugins[{i}] ({name or '?'})"
        if not NAME_RE.match(name):
            errors.append(f"{where}: name must be kebab-case")
        if name in seen:
            errors.append(f"{where}: duplicate name")
        seen.add(name)
        if not plugin.get("description"):
            errors.append(f"{where}: description is missing")
        if f"{name}@{data.get('name')}" not in readme:
            errors.append(f"{where}: README has no install line for {name}@{data.get('name')}")

        source = plugin.get("source")
        if isinstance(source, dict) and source.get("source") == "github":
            repo = source.get("repo", "")
            sha = source.get("sha")
            if sha and not re.match(r"^[0-9a-f]{40}$", sha):
                errors.append(f"{where}: sha must be a full 40-character lowercase commit hash")
            if not re.match(r"^[\w.-]+/[\w.-]+$", repo):
                errors.append(f"{where}: github repo '{repo}' must be owner/repo")
            elif not offline and not remote_manifest_exists(repo, source.get("sha") or source.get("ref", "HEAD")):
                errors.append(f"{where}: {repo} has no readable .claude-plugin/plugin.json")
        elif not (isinstance(source, str) and source.startswith("./")):
            errors.append(f"{where}: unsupported source; use a github source or a ./ path")

    if errors:
        print("\n".join(f"✗ {e}" for e in errors))
        return 1
    print(f"✓ {len(seen)} plugin(s) OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
