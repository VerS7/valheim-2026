# Station Reach — build further from your stations

> **Languages:** the mod shows no text of its own, so it works the same in every language. Its settings are described in English and in French.

In the base game you must stand close to a workbench to build wood, to a stonecutter to build stone, to a forge to place
iron pieces... This mod multiplies the build range of **every crafting station** by 3 (configurable): workbench, forge,
stonecutter, black forge, galdr table, artisan table and the ones added by other mods.

## Features

- **All stations, one multiplier:** their build range is multiplied (×3 by default: 60 m instead of 20 m around a workbench), the bonus of their extensions too, and the circle shown while building follows.
- **The base area follows:** a station's "base" area, where monsters do not spawn, grows with its range. Keep that in mind: a workbench then protects a much larger area (setting `ScaleBaseArea`).
- **Install it on every player:** each player's game checks the range when they build, so everybody should have it to get the same ranges. The server doesn't need it (having it there does no harm).

## Configuration

`BepInEx/config/com.Azura.stationreach.cfg`:

| Setting | Default | Meaning |
|---|---|---|
| `RangeMultiplier` | `3` | Reach multiplier of every crafting station |
| `ScaleBaseArea` | `true` | The base area (no monster spawns) grows with the reach |

## Installation

- **With a mod manager (r2modman, Thunderstore Mod Manager):** click *Install*. BepInExPack Valheim is installed with it.
- **By hand:** install [BepInExPack Valheim](https://thunderstore.io/c/valheim/p/denikson/BepInExPack_Valheim/), then put `StationReach.dll` in `Valheim/BepInEx/plugins/`.

Tested with Valheim 1.0.21 and BepInExPack Valheim 5.4.2350.

---

## En français

Dans le jeu de base, il faut un établi tout proche pour construire en bois, un tailleur de pierre pour la pierre, une
forge pour poser du fer... Ce mod multiplie par 3 (réglable) la portée de construction de **tous les établis** : établi,
forge, tailleur de pierre, forge noire, table de galdr, table d'artisan et ceux ajoutés par d'autres mods.

- **Tous les établis, un seul réglage** (60 m au lieu de 20 m autour d'un établi), bonus des extensions compris, et le cercle affiché en construction suit.
- **La zone de base suit :** la zone « de base » d'un établi, où les monstres n'apparaissent pas, grandit avec sa portée (réglage `ScaleBaseArea`).
- **À installer chez chaque joueur :** c'est le jeu de celui qui construit qui vérifie la portée. Inutile sur le serveur (l'y mettre ne gêne pas).
