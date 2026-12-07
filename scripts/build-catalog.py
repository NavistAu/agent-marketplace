#!/usr/bin/env python3
"""Generate harness-specific marketplace manifests from catalog.json.

Outputs:
  - .claude-plugin/marketplace.json   (Claude Code)
  - .agents/plugins/marketplace.json  (OpenAI Codex / Agent Plugins)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def dump_json(obj: dict) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def build_claude(cat: dict) -> dict:
    plugins = []
    for p in cat["plugins"]:
        plugins.append({
            "name": p["name"],
            "source": {
                "source": "git-subdir",
                "url": p["repo"] + ".git",
                "path": p["path"],
                "ref": p["ref"],
                "sha": p["sha"],
            },
            "version": p["version"],
            "description": p["description"],
            "homepage": p["repo"],
            "repository": p["repo"],
            "license": p["license"],
            "keywords": p["keywords"],
        })
    return {
        "name": cat["name"],
        "owner": cat["owner"],
        "metadata": {
            "description": cat["description"],
            "version": cat["version"],
        },
        "plugins": plugins,
    }


def build_agents(cat: dict) -> dict:
    plugins = []
    for p in cat["plugins"]:
        plugins.append({
            "name": p["name"],
            "source": {
                "source": "git-subdir",
                "url": p["repo"] + ".git",
                "path": p["path"],
                "ref": p["ref"],
                "sha": p["sha"],
            },
            "policy": {
                "installation": "AVAILABLE",
                "authentication": "ON_INSTALL",
            },
            "category": p.get("category", "Development"),
            "description": p["description"],
        })
    return {
        "name": cat["name"],
        "interface": {
            "displayName": cat.get("displayName", cat["name"]),
        },
        "plugins": plugins,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Exit 1 if generated files are out of sync")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    cat = json.loads((root / "catalog.json").read_text(encoding="utf-8"))

    targets = [
        (root / ".claude-plugin" / "marketplace.json", build_claude(cat)),
        (root / ".agents" / "plugins" / "marketplace.json", build_agents(cat)),
    ]

    dirty = []
    for path, payload in targets:
        desired = dump_json(payload)
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if current != desired:
            dirty.append(path)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(desired, encoding="utf-8")
                print(f"wrote {path.relative_to(root)}")

    if args.check:
        if dirty:
            for p in dirty:
                print(f"OUT OF SYNC: {p.relative_to(root)}", file=sys.stderr)
            return 1
        print("All marketplace catalogs in sync.")
    elif not dirty:
        print("All marketplace catalogs already up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
