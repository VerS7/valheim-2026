# Dump Valheim BepInEx plugins

import os
import pathlib
import sys
import zipfile

EXCLUDE = [
    "Valheim.DisplayBepInExInfo.dll",
]


APPDATA = os.getenv("APPDATA")

PROFILE_FOLDER = os.path.join(
    APPDATA, "r2modmanPlus-local/Valheim/profiles/Default"
)  # <- Default. Could be changed

BEPINEX_FOLDER = os.path.join(PROFILE_FOLDER, "BepInEx")
PLUGINS_FOLDER = os.path.join(BEPINEX_FOLDER, "plugins")

PLUGINS_ARCHIVE = os.path.abspath("plugins.zip")


def add_dir(
    zf: zipfile.ZipFile, src: str | pathlib.Path, arc_root: str | None = None
) -> None:

    src = pathlib.Path(src)
    arc_root = pathlib.Path(arc_root) if arc_root else pathlib.Path(src.name)

    for file in src.rglob("*"):
        if file.is_file():
            zf.write(file, arc_root / file.relative_to(src))


for cond in [APPDATA, BEPINEX_FOLDER, PLUGINS_FOLDER]:
    if not os.path.exists(cond):
        print(f"{cond} not found!")
        sys.exit(1)

plugin_entries = os.listdir(PLUGINS_FOLDER)

print("ZIPPING: Begin...")

with zipfile.ZipFile(PLUGINS_ARCHIVE, "w", zipfile.ZIP_DEFLATED) as archive:
    count = 0

    for entry in plugin_entries:
        if entry in EXCLUDE:
            continue

        count += 1

        print(f"ZIPPING: [{count}/{len(plugin_entries) - len(EXCLUDE)}] {entry}")

        abs_entry = os.path.join(PLUGINS_FOLDER, entry)

        if not os.path.isdir(abs_entry):
            archive.write(abs_entry, entry)
        else:
            add_dir(archive, abs_entry, entry)


print("ZIPPING: Done!")
