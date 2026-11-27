# ChestCrafting

Craft and build using items stored in nearby chests.

## Features
- Crafting stations use chests near the station (configurable `Radius`).
- Building with the hammer uses chests near the player (configurable `BuildRadius`).
- Your inventory is used first; the rest is taken from chests.
- Chests you cannot open (protected by someone else's ward) are ignored.

## Configuration
After the first run, edit `BepInEx/config/rhyzt.valheim.chestcrafting.cfg`.

## Known limitations
- Not tested in multiplayer. Taking items from chests owned by other
  players may not sync correctly. Use in single-player or as host at your own risk.
- May conflict with other "craft from containers" mods. Do not use them together.