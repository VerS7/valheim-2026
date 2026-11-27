# Generate diff between original Ironfjord Vanilla and custom plugins list

import io
import json
import os
import sys
from itertools import zip_longest

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

EXCLUDE = ["Valheim.DisplayBepInExInfo.dll", "Harchytek-Ironfjord_Vanilla"]


APPDATA = os.getenv("APPDATA")

PROFILE_FOLDER = os.path.join(
    APPDATA,
    "r2modmanPlus-local",
    "Valheim",
    "profiles",
    "Default",
)  # <- Default. Could be changed

BEPINEX_FOLDER = os.path.join(PROFILE_FOLDER, "BepInEx")
PLUGINS_FOLDER = os.path.join(BEPINEX_FOLDER, "plugins")

plugin_entries = [
    p.split("-")[1] for p in os.listdir(PLUGINS_FOLDER) if p not in EXCLUDE
]

ironfjord_plugins = []

with open(
    os.path.join(PLUGINS_FOLDER, "Harchytek-Ironfjord_Vanilla", "manifest.json"),
    "r",
    encoding="utf-8-sig",
) as file:
    entries = json.load(file)

    for plugin in entries["dependencies"]:
        auth, name, vers = plugin.split("-")
        ironfjord_plugins.append(name)

both = sorted([p for p in ironfjord_plugins if p in plugin_entries])
removed = sorted([p for p in ironfjord_plugins if p not in plugin_entries])
added = sorted([p for p in plugin_entries if p not in ironfjord_plugins])

headers = ("Original", "Added", "Removed")

rows = list(zip_longest(both, added, removed, fillvalue=""))
line = lambda r: "| " + " | ".join(str(x) for x in r) + " |"
sep = "| " + " | ".join("---" for _ in headers) + " |"


print("\n".join([line(headers), sep, *(line(r) for r in rows)]))
