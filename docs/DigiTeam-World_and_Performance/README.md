![DigiTeam](https://i.imgur.com/I02WE9u.png)

**Join our Discord: [discord.gg/haSwxPa9GU](https://discord.gg/haSwxPa9GU)** to report bugs, request features or other mods, or give feedback.

---

# World and Performance
Smoother sailing, vein mining, less fog and smoke, fewer lights from glowing plants, autosaves at quiet moments and an optional lag report.

**13 mods in one:** Sailing Tweaks, Vein Mining, Fog Reducer, Smoke Reducer, Pickable Lights, Hide Wisp, Sound Levels, Plant Growth Fix, Farm Performance, Smart Save, Spawner Restore, Quiet Cleanup, Lag Meter.

**Every mod in detail, with all its settings: see the [Wiki](https://thunderstore.io/c/valheim/p/DigiTeam/World_and_Performance/wiki/) tab.**

## How it works
- Open the settings (F1). At the top, **0 - Sub-mods** has a switch for every mod in this pack: turn on only what you
  want. Switching one off removes it right away, no restart.
- Below that, every mod has its own settings, under its name.
- **F1 needs a config manager mod**, e.g. [ConfigurationManager by shudnal](https://thunderstore.io/c/valheim/p/shudnal/ConfigurationManager/)
  (included in [Digi Modpack](https://thunderstore.io/c/valheim/p/DigiTeam/Digi_Modpack/)). Without one the mods
  still run with their default settings, and you can change the settings in r2modman: *Config editor* →
  `digi.valheim.world.cfg`.
- Upgrading from the separate DigiTeam mods: your settings are copied over automatically the first time. Remove the
  separate ones (a mod that is still installed separately is skipped here).

## Mods
### Sailing Tweaks
Tailwind while steering, faster ships, no wave damage and more.
- Always tailwind while you steer, and an optional minimum wind strength.
- Faster sailing (about 2x vanilla top speed by default, adjustable from vanilla to about 4x) and rowing, and no wave-slam damage.
- Push ships by hand, hide your sail, and reveal more map at sea. Every part can be switched off.

### Vein Mining
Hold Left Alt while mining: when one piece breaks, the whole ore deposit breaks, with full XP.
- Everything the deposit drops lands at your feet.
- Pickaxe XP for the whole deposit; durability only for the hits you made (both adjustable).
- Works with mods that change rock drops (Star Level System, Epic Loot). Key, controller button or always on.

### Fog Reducer
A fog and a brightness slider per biome, plus ones for the Mistlands mist, the Ashlands heat blur and cave haze.
- 100% = vanilla, 0% = no fog, for every biome from Meadows to Deep North (modded biomes too).
- A brightness slider per biome too (50-300%), e.g. to actually see around you in the dark Ashlands.
- Fog fades smoothly when you cross into another biome.
- Ashlands: a slider for the weather's own mist clouds, and no more smeared, wobbly heat haze in the air or blurred screen when you heat up (sliders).
- Caves and dungeons: sliders for the Morgen caves' thick mist and the dust haze in dungeons (half by default).

### Smoke Reducer
Less smoke from fires, less steam from ovens, fewer Ashlands fire puffs and a smaller dust cloud when you build, for better FPS and a clear view.
- Fires, ovens and kilns make fewer smoke puffs (half by default), and fewer stay around at once.
- Less steam from food in ovens and cooking stations. Fires burn exactly as before.
- Fewer flame puffs and fainter smoke from the Ashlands' spreading fire (burning ground and buildings): two sliders, half by default.
- A quarter of the dust cloud when you place or repair a building piece (slider), so you see what you build.
- No swarm of little bees around beehives (switch); they make honey as before.

### Pickable Lights
Glowing thistle, mushrooms, Jotun Puffs and Magecap stop adding real lights, for better FPS.
- The plants still look glowing; they just no longer light up their surroundings, which saves a lot of GPU work where many of them grow.
- Choose which pickables; changes apply right away.

### Hide Wisp
*Off by default.*

Off by default: your Wisplight no longer shows its wisp (no floating ball, no glow), but it still clears the mist around you.
- Off by default: switch it on at the top of the F1 settings.
- Your Wisplight's wisp is no longer drawn: no floating ball, no glow, no light on your surroundings. It still clears the mist around you, exactly as before.
- Only for you: other players still see their own and your wisp.

### Sound Levels
Volume sliders for the shield generator's nonstop hum (20%) and the portals' hum (30%).
- The shield generator hums nonstop while it runs; a slider sets its volume (20% by default), the low-fuel warning included.
- Portals hum while you stand near a connected one: their own slider, 30% by default. Changes are heard right away.

### Plant Growth Fix
Crops and saplings that look fully grown but never turn pickable (a vanilla bug) finish growing, without reloading the area.
- Fixes a vanilla bug: in a big base a crop or sapling can stop updating, so it looks ready but cannot be picked until you leave and come back. Stuck plants now finish growing by themselves.
- Costs nothing measurable: a plant that is not stuck is left alone.

### Farm Performance
Big crop fields lag less: no crop shadows, fewer Green Thumb sparkles, and a whole field harvested or grown up at once no longer freezes the game.
- Crops stop casting shadows (trees and saplings keep theirs): a big field is drawn once instead of again for every shadow layer.
- Epic Loot's Green Thumb gives every boosted plant its own sparkle effect; now only 1 plant in 10 sparkles (or all, or none). The faster growth stays.
- Harvesting a whole field at once (Planting Tools' Shift+E) no longer freezes the game: what you pick goes straight into your inventory instead of flying out as physics objects, and only a few pick effects play per frame.
- A big field that finishes growing at once no longer stutters: only a few grow effects per frame, and no log line per plant.

### Smart Save
The autosave waits for a quiet moment instead of freezing the game mid-fight.
- Saves while you are in a menu, sitting, in bed or standing still. Never mid-fight, while running or sailing.
- Never more than a few minutes late. Adjustable interval and an optional `Autosaving...` message.
- The host needs it (the host's game saves the world).

### Spawner Restore
A destroyed spawner leaves a see-through ghost where it stood: look at it and pay coins to bring the spawner back.
- A destroyed spawner (Greydwarf nest, body or bone pile, Ashlands totem, ones from mods) leaves a see-through ghost where it stood. Look at it and press E to pay coins: the game's own spawner comes back at that exact spot.
- The price goes by biome (25 coins in the Meadows up to 500 in the Ashlands and Deep North), each a setting.
- Spawners of places and dungeons destroyed before you installed it get a ghost too: the game's own seeded roll tells where each one stood. Vanilla-friendly: no new objects, other players need nothing.

### Quiet Cleanup
*Off by default.*

Off by default, as measured it made freezes longer: holds Unity's memory cleanup back until a quiet moment, such as with a menu open or while you stand still.
- Off by default: in measurements it made freezes longer, not shorter.
- Unity's memory cleanup waits for a menu, the map, a bed, a seat, a teleport or a few seconds of standing still, and never starts while a creature chases you.
- If no quiet moment comes it runs anyway after a set amount of new memory. Not active on PCs with under 12 GB of RAM.

### Lag Meter
Finds out why the frame rate drops: times every engine system, script and mod, and reports each second below 40 fps (off by default).
- Finds out why the frame rate drops: every engine system, Valheim update and mod timed per frame, plus Unity's own processor and graphics card times, draw calls and shadow casters.
- A [LowFPS] report whenever you drop below 40 fps (what held the frame back and what was unusual), a data file for analysis and a mark key (F9). Off by default; switch it off when done.

## Notes
- Mods that need another mod only start when that mod is installed; the rest work without it.

## Credits
- Package icon: pictograms by Lorc from [game-icons.net](https://game-icons.net), under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
