"""Static validation of the modpack repository; no Minecraft launch."""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

def check(condition, message):
    if not condition:
        errors.append(message)

def main():
    try:
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        profile = json.loads((ROOT / "minecraftinstance.json").read_text(encoding="utf-8-sig"))
        manifest = profile["manifest"]
        check(bool(re.fullmatch(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?", version)), "Invalid VERSION")
        check(manifest["version"].removeprefix("v") == version, "Manifest version mismatch")
        check(profile["gameVersion"] == manifest["minecraft"]["version"] == "1.20.1", "Minecraft version mismatch")
        check(profile["baseModLoader"]["forgeVersion"] == "47.4.10", "Forge version mismatch")
        check(any(x["id"] == "forge-47.4.10" and x.get("primary") for x in manifest["minecraft"]["modLoaders"]), "Manifest loader mismatch")
        for folder in ("config", "kubejs", "mods", "resourcepacks", "shaderpacks"):
            check((ROOT / folder).is_dir(), f"Missing directory: {folder}")
        inventory = (ROOT / "docs/MODS.md").read_text(encoding="utf-8")
        expected = set(re.findall(r"^\| `([^`]+)` \| (?:Aktywny plik|Wyłączony) \|$", inventory, re.M))
        mods = {p.name for p in (ROOT / "mods").iterdir() if p.is_file() and (p.name.endswith(".jar") or p.name.endswith(".disabled"))}
        check(bool(mods), "No mods found")
        check(expected == mods, f"Inventory mismatch: missing={sorted(expected-mods)}, undocumented={sorted(mods-expected)}")
        for path in (ROOT / "README.md", ROOT / "docs/MODS.md"):
            check(version in path.read_text(encoding="utf-8"), f"Version missing in {path.name}")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+\.md)\)", readme):
            check((ROOT / link).is_file(), f"Broken README link: {link}")
        print(f"Version {version}; {sum(x.endswith('.jar') for x in mods)} active JARs; {sum(x.endswith('.disabled') for x in mods)} disabled files")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(str(exc))
    for error in errors:
        print("FAIL:", error)
    print("FAIL" if errors else "PASS: static validation")
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
