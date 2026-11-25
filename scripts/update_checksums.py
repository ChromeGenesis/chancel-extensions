#!/usr/bin/env python3
"""Refresh content checksums in packages and package checksums in the registry."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://raw.githubusercontent.com/ChromeGenesis/rhema-extensions/main"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    entries = []
    for package in sorted((ROOT / "extensions").glob("*.json")):
        data = json.loads(package.read_text())
        source = data["source"]
        content = ROOT / source["url"].removeprefix(BASE + "/")
        source["checksum"] = sha(content)
        package.write_text(json.dumps(data, indent=2) + "\n")
        entries.append(
            {
                "url": f"{BASE}/extensions/{package.name}",
                "sha256": sha(package),
                "manifest": data["manifest"],
            }
        )
    (ROOT / "registry.json").write_text(
        json.dumps({"entries": entries}, indent=2) + "\n"
    )
    print(f"updated {len(entries)} packages")


if __name__ == "__main__":
    main()
