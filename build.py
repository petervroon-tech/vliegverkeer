#!/usr/bin/env python3
"""
Build & validatiescript voor Vliegverkeer Documentatie Portal.
Synchroniseert version.json met de actuele Git-commit en bouwtijd,
en valideert index.html, version.json en de Markdown-bestanden.
"""

import json
import os
import re
import subprocess
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))


def get_git_commit() -> str:
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        return res.stdout.strip() or "online"
    except Exception:
        return "online"


def update_version_json() -> dict:
    version_path = os.path.join(ROOT, "version.json")
    with open(version_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    data["commit"] = get_git_commit()
    data["buildTime"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    with open(version_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")

    if not data.get("features"):
        raise ValueError("version.json moet minstens 1 feature bevatten.")

    print(f"✓ version.json gesynchroniseerd: v{data['version']} ({data['commit']})")
    return data


def validate_files() -> None:
    required = ["index.html", "README.md", "SPECIFICATIES.md", "ARCHITECTUUR.md", "version.json", ".nojekyll", "favicon.svg"]
    for name in required:
        path = os.path.join(ROOT, name)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Verplicht bestand ontbreekt: {name}")

    with open(os.path.join(ROOT, "index.html"), "r", encoding="utf-8") as f:
        html = f.read()

    for token in [
        "<!DOCTYPE html>",
        "id=\"helpModal\"",
        "version.json",
        "table-wrap",
        "rel=\"icon\"",
        "name=\"theme-color\"",
    ]:
        if token not in html:
            raise ValueError(f"Verwacht element ontbreekt in index.html: {token}")

    # Toegankelijkheid: elke tab verwijst naar een bestaand paneel en omgekeerd
    ids = set(re.findall(r'\bid="([^"]+)"', html))
    for attr in ("aria-controls", "aria-labelledby"):
        for target in re.findall(attr + r'="([^"]+)"', html):
            if target not in ids:
                raise ValueError(f"{attr} verwijst naar onbekend id: {target}")

    with open(os.path.join(ROOT, "README.md"), "r", encoding="utf-8") as f:
        readme = f.read()

    headings = re.findall(r"^##\s+(.+)$", readme, flags=re.MULTILINE)
    if len(headings) < 7:
        raise ValueError(f"README.md mist hoofdsecties (gevonden: {len(headings)})")

    print(f"✓ Validatie geslaagd ({len(required)} bestanden gecontroleerd)")


if __name__ == "__main__":
    update_version_json()
    validate_files()
