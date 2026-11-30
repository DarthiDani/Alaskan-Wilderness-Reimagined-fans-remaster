import gzip
import io
import json
import struct
import subprocess
import tempfile
import tomllib
from pathlib import Path

ROOT = Path("kubejs/data")
DATA = ROOT / "awr"
TEMPLATE = DATA / "structures/stara_sztolnia.nbt"

with Path("config/c2me.toml").open("rb") as config:
    assert tomllib.load(config)["vanillaWorldGenOptimizations"]["optimizeAquifer"] is False


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_nbt(data):
    def unpack(code):
        return struct.unpack(">" + code, data.read(struct.calcsize(">" + code)))[0]

    def string():
        return data.read(unpack("H")).decode("utf-8")

    def value(kind):
        if kind == 1:
            return unpack("b")
        if kind == 3:
            return unpack("i")
        if kind == 6:
            return unpack("d")
        if kind == 8:
            return string()
        if kind == 9:
            element = unpack("B")
            count = unpack("i")
            return [value(element) for _ in range(count)]
        if kind == 10:
            entries = {}
            while (element := unpack("B")) != 0:
                name = string()
                assert name not in entries
                entries[name] = value(element)
            return entries
        raise ValueError(f"Nieobsługiwany typ NBT {kind}")

    assert unpack("B") == 10
    assert string() == ""
    result = value(10)
    assert not data.read(1)
    return result


with tempfile.TemporaryDirectory() as temp:
    generated = Path(temp) / "stara_sztolnia.nbt"
    subprocess.run(["node", ".github/scripts/generate-old-adit.cjs", str(generated)], check=True)
    expected = gzip.decompress(TEMPLATE.read_bytes())
    assert expected == gzip.decompress(generated.read_bytes())

template = read_nbt(io.BytesIO(expected))
assert template["DataVersion"] == 3465
assert template["size"] == [13, 13, 16]
assert len(template["entities"]) == 1
marker = template["entities"][0]
assert marker["nbt"]["id"] == "minecraft:marker"
assert marker["nbt"]["Tags"] == ["awr_bad_air"]
assert marker["pos"] == [9.5, 1.0, 9.5]
palette = [entry["Name"] for entry in template["palette"]]
blocks = {tuple(entry["pos"]): entry for entry in template["blocks"]}
assert len(blocks) == len(template["blocks"])
assert all(all(0 <= n < limit for n, limit in zip(pos, template["size"])) for pos in blocks)


def block(x, y, z):
    return palette[blocks[x, y, z]["state"]]


assert block(9, 4, 9) == "minecraft:andesite"
assert all(block(9, y, 9) == "minecraft:air" for y in range(5, 12))
assert block(9, 12, 9) == "minecraft:iron_bars"
assert all(block(3, y, 3) == "minecraft:ladder" for y in range(1, 12))
assert block(3, 12, 3) == "minecraft:air"
assert block(6, 1, 9) == block(5, 1, 9) == "minecraft:air"
assert all(block(6, 1, z) == "minecraft:stone" for z in (7, 8, 10, 11))
assert blocks[10, 1, 10]["nbt"]["LootTable"] == "minecraft:chests/abandoned_mineshaft"

structure = read_json(DATA / "worldgen/structure/stara_sztolnia.json")
pool = read_json(DATA / "worldgen/template_pool/stara_sztolnia.json")
placement = read_json(DATA / "worldgen/structure_set/stara_sztolnia.json")
assert structure["start_pool"] == pool["name"] == "awr:stara_sztolnia"
assert structure["start_height"] == {"absolute": -12}
assert structure["project_start_to_heightmap"] == "WORLD_SURFACE_WG"
assert pool["elements"][0]["element"]["location"] == "awr:stara_sztolnia"
assert placement["structures"][0]["structure"] == "awr:stara_sztolnia"
assert placement["placement"]["spacing"] > placement["placement"]["separation"] >= 24
assert structure["biomes"] == "#awr:has_structure/stara_sztolnia"
assert "minecraft:taiga" in read_json(DATA / "tags/worldgen/biome/has_structure/stara_sztolnia.json")["values"]

tag = read_json(ROOT / "minecraft/tags/functions/load.json")
assert "awr:mine_air/load" in tag["values"]
assert {"id": "cancel_terralith:cancel_setup", "required": False} in tag["values"]
functions = DATA / "functions/mine_air"
startup = (functions / "load.mcfunction").read_text()
setup = (functions / "setup.mcfunction").read_text()
sample = (functions / "sample.mcfunction").read_text()
loop = (functions / "sample_all.mcfunction").read_text(encoding="utf-8")
assert startup.splitlines()[0] == "execute unless data storage awr:mine_air initialized run function awr:mine_air/setup"
for script in (startup, loop):
    assert "schedule function awr:mine_air/sample_all 1s replace" in script
for objective in ("awr_air_here", "awr_air_time"):
    assert f"scoreboard objectives add {objective} dummy" in setup
assert "data modify storage awr:mine_air initialized set value 1b" in setup
assert "type=minecraft:marker,tag=awr_bad_air,distance=..10,sort=nearest,limit=1" in sample
assert "if block ~ ~3 ~ minecraft:andesite positioned ~-2.5 ~ ~-2.5 if entity @s[dx=4,dy=2,dz=4]" in sample
assert "@a[gamemode=!creative,gamemode=!spectator]" in loop
assert loop.index("reset @a[scores={awr_air_here=0}] awr_air_time") < loop.index("run damage")
assert "awr_air_time=8}] actionbar" in loop
assert "awr_air_time=20..}] minecraft:weakness 3 0" in loop
assert "awr_air_time=20..}] minecraft:mining_fatigue 3 0" in loop
assert "awr_air_time=40..}] run damage @s 1" in loop
assert "awr_air_time=40..}] awr_air_time 35" in loop
