# Generate markdown table modlist of locally installed mods

import io
import json
import os
import shutil
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

EXCLUDE = ["Valheim.DisplayBepInExInfo.dll"]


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
DOCS_FOLDER = os.path.join(os.path.dirname(__file__), "docs")

plugin_entries = os.listdir(PLUGINS_FOLDER)


try:
    shutil.rmtree(DOCS_FOLDER)
except FileNotFoundError:
    ...

os.mkdir(DOCS_FOLDER)

mods_info = []

for entry in plugin_entries:
    if entry in EXCLUDE:
        continue

    mod = []

    with open(
        os.path.join(PLUGINS_FOLDER, entry, "manifest.json"), "r", encoding="utf-8-sig"
    ) as file:
        manifest = json.load(file)

        os.mkdir(os.path.join(DOCS_FOLDER, entry))

        name = manifest.get("name", entry).replace("|", " ").replace("\n", " ")
        desc = manifest.get("description", "").replace("|", " ").replace("\n", " ")
        vers = manifest.get("version_number", "").replace("|", " ").replace("\n", " ")
        webs = manifest.get("website_url", "").replace("|", " ").replace("\n", " ")

        if len(webs) > 0:
            name = f"[{name}]({webs})"

        mod.extend([name, desc, vers])

    readme_from = os.path.join(PLUGINS_FOLDER, entry, "README.md")
    readme_to = os.path.join(DOCS_FOLDER, entry, "README.md")

    shutil.copyfile(readme_from, readme_to)

    icon_from = os.path.join(PLUGINS_FOLDER, entry, "icon.png")
    icon_to = os.path.join(DOCS_FOLDER, entry, "icon.png")

    shutil.copyfile(icon_from, icon_to)

    icon = f"![{name}]({os.path.join('./docs', entry, 'icon.png')})".replace("\\", "/")

    mod = [icon] + mod

    mods_info.append(mod)


headers = ["Icon", "Mod", "Description", "Version"]
n = len(headers)

col_widths = [len(headers[i]) for i in range(n)]
for row in mods_info:
    for i in range(n):
        col_widths[i] = max(col_widths[i], len(str(row[i])))


def fmt_row(cells):
    return (
        "| "
        + " | ".join(str(c).ljust(col_widths[i]) for i, c in enumerate(cells))
        + " |"
    )


lines = [
    fmt_row(headers),
    "|" + "|".join("-" * (col_widths[i] + 2) for i in range(n)) + "|",
]
for row in mods_info:
    lines.append(fmt_row(row))

print("\n".join(lines))
