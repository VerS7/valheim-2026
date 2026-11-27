<p align="center"><img src="https://marlthon.com/assets/images/banners/banner_odinship.jpg">
<a href="https://www.survivalservers.com/partners/marlthon/" target="_blank"><img src="https://marlthon.com/assets/images/banners/survivalserver_valheim_banner.png" alt="SurvivalServers"></a></p>

<a href="https://www.survivalservers.com/partners/marlthon/" target="_blank"><img src="https://marlthon.com/assets/images/banners/icon_survival_thunderstore.png" align="right" alt="SurvivalServers"></a>

<img src="https://img.shields.io/badge/OdinShip-8A2BE2"> ![Version Badge](https://img.shields.io/badge/Version-0.8.8-6aa84f.svg) <img src="https://img.shields.io/badge/Created by: Marlthon-1d629f">
## OdinShip Description
Add beautiful, functional, and immersive ships to your Valheim world.
OdinShip is a large maritime expansion mod that introduces new boats, shipbuilding progression, naval combat support, and a wide variety of harbor decorations.
The mod is designed to enhance exploration, logistics, warfare, and roleplay by expanding everything related to ships and the sea.

<details>
<summary><b>SHIPS</b> (<i>click to expand</i>)</summary>
</br>
OdinShip adds multiple new ships designed for different purposes:

#### Cargo & Utility
- Merchant’s Boat  
- Cargo Ship  
- Big Cargo Ship  

#### Small Boats
- Rowing Canoe  
- Double Rowing Canoe  
- Little Boat  

#### War Ships
- War Ship (designed for ship-based combat)

All ships are crafted at the **Workbench** and appear under the **OdinShip** build category.

</details>

<details>
<summary><b>SHIPBUILDING PROGRESSION</b> (<i>click to expand</i>)</summary>
</br>
To support advanced ship construction, OdinShip introduces a dedicated crafting flow.

#### New Workstation
- **Carpenters Table**  
  Used to prepare materials required for ship construction.

#### New Crafting Materials
- Resin Wood  
- Caulked Wood  
- Sail Canvas  
- Marine Rope  

These materials are used in boat crafting recipes and create a clear progression from small boats to large ships.

</details>

<details>
<summary><b>NAVAL COMBAT</b> (<i>click to expand</i>)</summary>
</br>

OdinShip supports naval warfare through custom ship ammunition:

- Ballista Bone Arrow  
- Ballista Bronze Arrow  
- Ballista Iron Arrow  
- Ballista Silver Arrow  

These bolts are crafted at the Carpenters Table and are intended for use on OdinShip war vessels.

</details>

<details>
<summary><b>FISHING & PROCESSING</b> (<i>click to expand</i>)</summary>
</br>
Use the sea not only for travel, but also for production:

- **Oil Press** – extracts oil from fish  
- **Fish Extract** – consumable item that increases the player’s carry weight (up to +250 weight)

This system allows players to turn fishing into a meaningful progression mechanic.

</details>

<details>
<summary><b>DECORATIONS & HARBOR PROPS</b> (<i>click to expand</i>)</summary>
</br>
Perfect for ports, docks, shipyards, and RP servers:

- Decorative ship construction  
- Fishing nets  
- Fish dryers  
- Decorative pulleys (multiple variants)  
- Totem poles  
- Cranes and maritime props  

These pieces allow you to fully customize and decorate your harbor.

</details>

<details>
<summary><b>NAVIGATION MUSIC</b> (<i>click to expand</i>)</summary>
</br>
OdinShipPlus adds custom music while navigating at sea.

#### How it works
- The mod plays music files located in the plugin folder.
- Music is played in **random order**.
- Music playback is **client-side only** and is **not synchronized with the server**.

#### Default music
- The default file is:  
  `osp_music.ogg`

#### Adding or changing music
You can replace the default music or add more tracks by placing `.ogg` files with the following names:

- `osp_music.ogg`  
- `osp_music1.ogg`  
- `osp_music2.ogg`  
- `osp_music3.ogg`  

All valid files will be played randomly during navigation.

#### Disabling custom music
- To keep the **vanilla Valheim navigation music**, simply delete `osp_music.ogg`
- Restart the game after removing the file.

#### Supported format
- Only **.ogg** audio files are supported.  
- Use any audio converter to convert your music to OGG format.
</details>

<details>
<summary><b>PREFABNAMES & RECIPES</b> (<i>click to expand</i>)</summary>
</br>

<small>

<b>Ships & Boats</b>

| Prefab Name | Name | Recipe |
|------------|------|--------|
| MercantShip | Merchants Boat | ClothShip x4, ResinWood x40, IronNails x100, ShipRope x2 |
| CargoShip | Cargo Ship | ClothShip x4, ResinWood x40, IronNails x100, ShipRope x2 |
| BigCargoShip | Big Cargo Ship | ClothShip x4, CaulkedWood x50, IronNails x150, ShipRope x4 |
| RowingCanoe | Rowing Canoe | Resin x8, Wood x20 |
| DoubleRowingCanoe | Double Rowing Canoe | Resin x10, Wood x25 |
| LittleBoat | Little Boat | LeatherScraps x8, Wood x40 |
| WarShip | War Ship | ClothShip x4, CaulkedWood x50, IronNails x120, ShipRope x2 |

<b>Pieces & Decorations</b>

| Prefab Name | Name | Recipe |
|------------|------|--------|
| ShipConstruction | Decorative Ship Construction | FineWood x20, IronNails x10, ElderBark x10 |
| PulleyCobia | Decorative Pulley Cobia | Wood x10, LeatherScraps x4 |
| PulleyElephantSeal | Decorative Pulley Elephant Seal | Wood x10, LeatherScraps x4 |
| PulleyMarlin | Decorative Pulley Blue Marlin | Wood x10, LeatherScraps x4 |
| Enguias | Eels | Wood x4, FishRaw x2 |
| Peixes | Fish Dryer | Wood x4, FishRaw x2 |
| RedePesca | Fishing Net | Wood x3, LeatherScraps x10 |
| Totem1 | Decorative Totem 1 | RoundLog x2, Wood x2 |
| OilPress | Oil Extractor | Wood x20, Iron x2, IronNails x10 |

<b>Carpenter – Build Piece</b>

| Prefab Name | Name | Recipe |
|------------|------|--------|
| CarpentersTable | Carpenters Table | Bronze x1, Wood x40, BronzeNails x20 |

<b>Carpenter – Materials</b>

| Prefab Name | Name | Recipe |
|------------|------|--------|
| ResinWood | Resin Wood | RoundLog x10, Resin x10 -> Craft x10 |
| CaulkedWood | Caulked Wood | FineWood x10, Resin x10, Coal x10 -> Craft x10 |
| ClothShip | Sail Canvas | DeerHide x5 |
| ShipRope | Marine Rope | LeatherScraps x5 |

<b>Ship Bolts (Ballista Ammo)</b>

| Prefab Name | Name | Recipe |
|------------|------|--------|
| BoltBone_OdinShip | Ballista Bone Arrow | RoundLog x5, BoneFragments x2 -> Craft x20 |
| BoltBronze_OdinShip | Ballista Bronze Arrow | RoundLog x5, Bronze x1 -> Craft x20 |
| BoltIron_OdinShip | Ballista Iron Arrow | RoundLog x5, Iron x1 -> Craft x20 |
| BoltSilver_OdinShip | Ballista Silver Arrow | RoundLog x5, Silver x1 -> Craft x20 |

</small>

</details>

<details>
<summary><b>MANUAL INSTALL</b> (<i>click to expand</i>)</summary>
</br>
• Mod is required on Server for Config Sync (this is still in development).</br>
• Download the latest copy of Bepinex per author's instructions.</br>
• Place the OdinShip.dll inside of the "Bepinex\plugins\" folder.</br>
</details>

---

### ❤️ Support the Development

By supporting me on **Patreon**, you help ensure continued support, regular updates, and the creation of new mods.  
Your support is completely optional, but **greatly appreciated**.

<p align="left">
  <a href="https://patreon.com/u76220721?utm_medium=unknown&utm_source=join_link&utm_campaign=creatorshare_creator&utm_content=copyLink">
    <img src="https://i.ibb.co/zTyg5d6d/Patreon-Button.png" />
  </a>
  &nbsp;&nbsp;
  <a href="https://www.paypal.com/donate/?hosted_button_id=NU6HKJ8ZD9NU8">
    <img src="https://i.ibb.co/84bSC13P/Paypal-Button.png" />
  </a>
  &nbsp;&nbsp;
  <a href="https://discord.gg/B9TFJBnvzk">
    <img src="https://i.ibb.co/pjwkZ35P/Discord-Button.png" />
  </a>
  &nbsp;&nbsp;
  <a href="https://marlthon.com/">
    <img src="https://i.ibb.co/6R6Crj4d/Marlthon-Button.png" />
  </a>
</p>

---

### OdinShip Photo Gallery

<details>
<summary><b>Overview Photo I</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/27cpKxWy/Odin-Ship-1.png"></p>
</details>

<details>
<summary><b>Cargo Ship</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/23KGVqw5/Odin-Ship-8.png"></p>
</details>

<details>
<summary><b>Double Rowing Canoe</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/rfMYN87w/Odin-Ship-7.png"></p>
</details>

<details>
<summary><b>Big Cargo Ship</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/DNbntJ3/Odin-Ship-4.png"></p>
</details>

<details>
<summary><b>Rowing Canoe</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/JWdn5y9s/Odin-Ship-6.png"></p>
</details>

<details>
<summary><b>Little Boat</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/d4rhPBrZ/Odin-Ship-2.png"></p>
</details>

<details>
<summary><b>Mercant Ship</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/ccM9txrT/Odin-Ship-3.png"></p>
</details>

<details>
<summary><b>WarShip</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/r2XJ9Yym/Odin-Ship-5.png"></p>
</details>

<details>
<summary><b>Overview Photo II</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><img src="https://i.ibb.co/Qj8KS1t2/Odin-Ship-9.png"></p>
</details>

<details>
<summary><b>Video</b> (<i>click to expand</i>)</summary>
<br/>
<p align="center"><a href="https://www.youtube.com/watch?v=j0rVIrGSoW4"><img src="https://i.ibb.co/F8BNLNV/Click-Youtube.jpg" /></a></p>
</details>

<p align="center"><a href="https://marlthon.com/custom.php"><img src="https://i.ibb.co/YTJ91SF/Banner-Custom-Mods.png" /></a></p>

