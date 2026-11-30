import json, os, re, subprocess, zipfile
from pathlib import Path, PurePosixPath

instance = json.loads(Path("minecraftinstance.json").read_text(encoding="utf-8-sig"))
loader = instance.get("baseModLoader") or {}
mc = instance.get("gameVersion") or loader.get("minecraftVersion")
if not isinstance(mc, str) or not re.fullmatch(r"1\.\d+(?:\.\d+)?", mc):
    raise SystemExit("Cannot determine Minecraft version from minecraftinstance.json")
forge = str(loader.get("forgeVersion") or loader.get("name") or "")
if forge.lower().startswith("forge-"):
    forge = forge[6:]
if forge.startswith(mc + "-"):
    forge = forge[len(mc)+1:]
if not re.fullmatch(r"\d+(?:\.\d+){1,3}(?:[-.][A-Za-z0-9]+)*", forge):
    raise SystemExit("Cannot determine Forge version from minecraftinstance.json")

tracked = subprocess.check_output(["git", "ls-files", "-z"]).decode("utf-8").split("\0")
tracked = [PurePosixPath(p) for p in tracked if p]
roots = {"mods", "config", "defaultconfigs", "kubejs", "scripts", "resourcepacks", "shaderpacks", "fancymenu_data", "data"}
skip_parts = {".connector", ".git", ".github", "__pycache__", "logs", "cache", ".cache", "crash-reports"}
candidates = []
for p in tracked:
    if len(p.parts) < 2 or p.parts[0] not in roots:
        continue
    if any(x.lower() in skip_parts for x in p.parts):
        continue
    if p.name.lower().endswith((".disabled", ".log", ".tmp", ".bak")):
        continue
    if p.name.lower() in {"options.txt", "servers.dat", "servers.dat_old", "usercache.json"}:
        continue
    if any(Path(*p.parts[:i]).is_symlink() for i in range(1, len(p.parts)+1)):
        continue
    if Path(p).is_file():
        candidates.append(p)

# CurseForge records project/file IDs for installed add-ons. Only use
# records whose actual files are present in this checkout.
by_name = {}
for p in candidates:
    if len(p.parts) == 2 and p.parts[0] in {"mods", "resourcepacks", "shaderpacks"}:
        by_name.setdefault(p.name.casefold(), []).append(p)
addons = instance.get("installedAddons")
if not isinstance(addons, list):
    raise SystemExit("No installedAddons list in minecraftinstance.json; export the profile in CurseForge first")
refs = {}
referenced = set()
for addon in addons:
    f = addon.get("installedFile") or {}
    project = addon.get("addonID") or addon.get("addonId") or addon.get("projectID") or addon.get("id")
    file_id = f.get("id") or f.get("fileID") or f.get("fileId")
    if not isinstance(project, int) or not isinstance(file_id, int) or project <= 0 or file_id <= 0:
        continue
    names = [f.get("fileNameOnDisk"), f.get("FileNameOnDisk"), f.get("fileName"), addon.get("fileNameOnDisk"), addon.get("fileName")]
    matches = set()
    for name in names:
        if isinstance(name, str):
            matches.update(by_name.get(name.casefold(), []))
    if matches:
        refs[(project, file_id)] = {"projectID": project, "fileID": file_id, "required": True}
        referenced.update(matches)

# Manifest-only additions are downloaded by CurseForge from their project pages.
for entry in json.loads(Path(".github/curseforge-additions.json").read_text(encoding="utf-8")):
    if (type(entry["projectID"]) is not int or entry["projectID"] <= 0
            or type(entry["fileID"]) is not int or entry["fileID"] <= 0
            or entry["required"] is not True):
        raise SystemExit("Nieprawidłowy wpis dodatkowego pliku CurseForge.")
    refs[(entry["projectID"], entry["fileID"])] = entry

if not refs and any(p.parts[0] == "mods" and p.suffix.lower() == ".jar" for p in candidates):
    raise SystemExit("No mods matched CurseForge metadata. Refresh the profile metadata before publishing.")

sha = os.environ["GITHUB_SHA"][:12]
build = os.environ["GITHUB_RUN_NUMBER"]
manifest = {
    "minecraft": {"version": mc, "modLoaders": [{"id": "forge-" + forge, "primary": True}]},
    "manifestType": "minecraftModpack",
    "manifestVersion": 1,
    "name": "Alaskan Wilderness Reimagined - fans remaster",
    "version": f"build-{build}-{sha}",
    "author": "DarthiDani",
    "files": [refs[k] for k in sorted(refs)],
    "overrides": "overrides"
}
output = Path("dist/Alaskan-Wilderness-Reimagined.zip")
output.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=5) as z:
    z.writestr("manifest.json", json.dumps(manifest, indent=2) + "\n")
    z.writestr("overrides/", "")
    for p in sorted(candidates):
        if p not in referenced:
            if p.parts[0] == "mods" and p.suffix.lower() == ".jar":
                print("::warning::Bundling tracked mod without matching CurseForge ID: " + p.name + " (verify redistribution permission)")
            z.write(p, "overrides/" + p.as_posix())
with zipfile.ZipFile(output) as z:
    if z.testzip() is not None:
        raise SystemExit("ZIP integrity check failed")
print(f"Built {output}: Minecraft {mc}, Forge {forge}, {len(refs)} CurseForge references")
