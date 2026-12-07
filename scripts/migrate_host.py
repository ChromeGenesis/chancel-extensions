#!/usr/bin/env python3
"""Prepare the Chancel-named hosting domain. Does NOT deploy anything.

Run after `firebase hosting:sites:create chancel-extensions` and
`firebase login --reauth`. See docs/HOST_MIGRATION.md.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD_HOST = "rhema-extensions.web.app"
NEW_HOST = "chancel-extensions.web.app"
NEW_SITE = "chancel-extensions"


def main() -> None:
    # 1. Add a hosting target for the new site, keeping the old one for rollback.
    firebaserc = ROOT / ".firebaserc"
    config = json.loads(firebaserc.read_text())
    config.setdefault("projects", {})
    config.setdefault("targets", {}).setdefault(config["projects"].get("default", "rhema-extensions"), {})[
        "hosting"
    ] = {NEW_SITE: [NEW_SITE]}
    firebaserc.write_text(json.dumps(config, indent=2) + "\n")

    hosting = ROOT / "firebase.json"
    data = json.loads(hosting.read_text())
    data["hosting"] = [
        {
            "target": NEW_SITE,
            "public": "public",
            "ignore": ["firebase.json", "**/.*", "**/node_modules/**"],
            "headers": data["hosting"].get("headers", []),
        }
    ]
    hosting.write_text(json.dumps(data, indent=2) + "\n")

    # 2. Regenerate registry/packages/public with the new base URL.
    os.environ["CHANCEL_EXTENSIONS_BASE_URL"] = f"https://{NEW_HOST}"
    import update_checksums

    update_checksums.main()

    # 3. Update documentation copies of the host.
    for path in [ROOT / "README.md", ROOT / "docs" / "HOST_MIGRATION.md"]:
        if path.exists():
            path.write_text(path.read_text().replace(OLD_HOST, NEW_HOST))

    print(f"Prepared {NEW_HOST}. Next: firebase deploy --only hosting:{NEW_SITE}")


if __name__ == "__main__":
    main()
