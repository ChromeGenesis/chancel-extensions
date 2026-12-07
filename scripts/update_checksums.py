#!/usr/bin/env python3
"""Regenerate registry + deploy files from content/*.json and extensions/*.json.

Run this after editing any content file, then `firebase deploy --only hosting`.

Set CHANCEL_EXTENSIONS_BASE_URL to your own Hosting URL before running if you
deploy under a different Firebase project.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = os.environ.get(
    "CHANCEL_EXTENSIONS_BASE_URL", "https://chancel-extensions.web.app"
).rstrip("/")
PUBLIC = ROOT / "public"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")


def main() -> None:
    entries = []
    for package in sorted((ROOT / "extensions").glob("*.json")):
        data = json.loads(package.read_text())
        source = data["source"]
        content_name = Path(source["url"]).name
        content = ROOT / "content" / content_name
        if not content.exists():
            raise SystemExit(f"missing content file: {content}")
        source["url"] = f"{BASE}/content/{content_name}"
        source["checksum"] = sha(content)
        write_json(package, data)
        entries.append(
            {
                "url": f"{BASE}/extensions/{package.name}",
                "sha256": sha(package),
                "manifest": data["manifest"],
            }
        )

    registry = {"entries": entries}
    write_json(ROOT / "registry.json", registry)

    # Keep the Firebase deploy folder in sync in one step.
    (PUBLIC / "extensions").mkdir(parents=True, exist_ok=True)
    (PUBLIC / "content").mkdir(parents=True, exist_ok=True)
    for name in ("registry.json",):
        shutil.copy2(ROOT / name, PUBLIC / name)
    for path in (ROOT / "extensions").glob("*.json"):
        shutil.copy2(path, PUBLIC / "extensions" / path.name)
    for path in (ROOT / "content").glob("*.json"):
        shutil.copy2(path, PUBLIC / "content" / path.name)

    print(f"updated {len(entries)} packages for {BASE}")
    print("run: firebase deploy --only hosting")


if __name__ == "__main__":
    main()
