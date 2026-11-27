# ZenPlayer

Player-related configuration, customization, and behaviors are all in one place.

Full gamepad support.

Sleep:
- You can sleep in a bed without claiming it or owning it.
- Track how long it's been since a player has slept in a bed.
- Show the number of players trying to sleep.
- Sleep only at night, no mid-afternoon lazy vikings skipping half the day.
- Show a confirmation dialog for spawn point selection to prevent accidental re-assignment.

Knowledge:
- You do not discover item knowledge by just walking near a workstation, instead you have to interact with it.  This is mainly for multiplayer so that player progression isn't spoiled by simply visiting your friend's house.

Movement
- Jump while encumbered.
- Restrict Grappling Hook to terrain only.

Equipment:
- Use items while swimming
- Automatically re-equip items after swimming.
- Hide helmet visual, stats still apply.
- Swap your weapons while in motion and prevent the movement slowdown when doing so.
- Auto-pickup only what's already in your inventory. Press the autopickup toggle button to cycle between three modes: All, Inventory, None.
- Customize starting equipment for new characters.
- Put hand items on your belt on startup.

Riding:
- Adjust riding stamina drain and regen.
- Adjust riding speed when encumbered
- Prevent riding mounts when encumbered
- Overcharge your mount and take damage to run longer distances.
- Disable camera bobble when riding mounts
- Pair with `ZenCombat` for fighting mounts that can attack and jump!

Stamina:
- Stand still to regain stamina if encumbered or swimming.
- UNLESS you are encumbered in the water, then you do not regain stamina. Drop stuff or drown.
- Configure stamina usage for various actions, jump, run, dodge, block, etc.

Skills:
- Suppress skill notifications. (does not prevent skill gain)
- Lock skills for all players to preconfigured values. (Recommend using [Configuration Manager](https://thunderstore.io/c/valheim/p/shudnal/ConfigurationManager/) as it makes the process easier)

Food:
- Food does not degrade quality over time, except stamina. (configurable)

Health:
- Heal more per comfort level
- Heal when resting
- Bonus heal if seated.

Death:
- Option: Keep X number of equipped items when you die
- Option: Keep all items when you die
- Option: Keep all items except no-teleport when you die
- Option: Always/Never lists for items to always/never drop on death.
- Keep all food in your belly when you die.
- Set skill reduction rate (default 0)
- Disable the corpse run buffs. (not needed if skill loss is 0)
- Track cause of death on map pins and tombstones. Longevity on tombstone too.
- Track tombstone locations with Wishbone.
- Option: Hide the bright player name on the tombstone to make it more subtle in the environment.

Console Commands:
- `zen_player <inventory|skills>` 
  - Show the current player's inventory or skills.
  - Useful in conjunction with the `relay` command from `Zen.ModLib` for admins to easily peek at player's characters.

![Screenshot Land](https://github.com/ZenDragonX/ZenMods_Valheim/blob/main/screenshots/ZenPlayer/tombstone_cause_of_death.jpg?raw=true)

## Client / Server Requirements

NOTE: Technically it is *not required* on the server. However, if it is installed on the server then it will force all clients to have it installed as well. This is to enable two modes of usage:
1. Dedicated server admins can put the mod on the server to enforce all clients to have the mod installed and sync admin configs.
2. Trusted friends can agree to run the same mods and connect through a vanilla dedicated server with no enforcement but with locked admin configs.

## Client Only

This mod operates entirely client side. That means you can connect to any vanilla server with this mod installed.  Other players do not need to have the mod installed.

NOTE:  If you host a game session with this mod installed then it will be considered to be installed on the server since your session is the server. Therefor, all clients will be required to have it.  If you don't want to require all players to have this mod then you will need to host your game in a dedicated server.  You can easily download and run the Valheim Dedicated Server from Steam or host one in the cloud.

## Improve Your Experience

### [CORE MODS](https://thunderstore.io/c/valheim/p/ZenDragon/ZenModpack_CORE/)

The full collection of all Zen MODS:

- Radically improved QoL
- Incredible performance
- Pre-configured
- 100% Gamepad support
- Spectacularly immersive

Enjoy!

## Sample Config File

```
## Settings file was created by plugin ZenPlayer v1.3.2
## Plugin GUID: ZenDragon.ZenPlayer

[Animation]

## [Admin] Prevent player's head animation from looking down when camera is looking down.
## It's just goofy to see a bunch of hunchback vikings always staring at the floor.
## (Vanilla: false)
# Setting type: Boolean
# Default value: true
Do Not Look Down = true

[Autopickup]

## Pressing the Toggle Autopickup button will cycle through 3 states:
## - Everything: Vanilla
## - Inventory: Only pickup items already in your inventory
## - Nothing: Off
# Setting type: Boolean
# Default value: true
Have In Inventory - Enable = true

## Autopickup mode set on game start when "Have In Inventory - Enable" is on.
# Setting type: PickupMode
# Default value: Everything
# Acceptable values: Everything, HaveInInventory, Nothing
Autopickup - Default Mode = Everything

[Death]

## [Admin] The cause of death will be added to the tombstone and the map pin. (Vanilla: false)
## NOTE: Enabling this will replace the day number with cause of death on the pin marker.
# Setting type: Boolean
# Default value: true
Track Cause of Death = true

## [Admin] The Wishbone can be used to locate Tombstones.
## The Wishbone locks onto the closest thing. If an ore is closer then it will lock onto that instead.
## This will track any player's Tombstone, not just yours.
## [You may want to add the Wishbone to the list of items that never drop on death]
## [Set to 0 to disable this feature]
## [logout required for changes to take effect]
# Setting type: Int32
# Default value: 100
# Acceptable value range: From 0 to 200
Track Tombstone With Wishbone Range = 100

## [Admin] This many equipped items will be selected at random and kept on death. (Vanilla: 0)
## Ammo is never protected, it will always be something more useful that you had equipped.
## This is a kindness from the Gods.
# Setting type: Int32
# Default value: 1
# Acceptable value range: From 0 to 10
Keep Equipment Min = 1

## [Admin] What items are dropped when you die? (Vanilla: All)
## However, also keep the number of equipped items defined in Keep Equipment Min
## All - Drop everything, vanilla behavior.
## NoTeleport - Drop no-teleport items, keep the rest.
## None - Drop nothing, your character will keep all items in their inventory.
## NOTE: The Always/Never lists take precedence over this setting.
# Setting type: DeathDropMode
# Default value: All
# Acceptable values: None, NoTeleport, All
Drop On Death = All

## [Admin] Comma separated list of item prefab names that will always drop on death.
## For example, you can list backpack prefabs here to force them to always drop on death.
## NOTE: This takes precedence over "Drop On Death"
# Setting type: StringList
# Default value: 
Drop On Death - Always = 

## [Admin] Comma separated list of item prefab names that will never drop on death.
## Wishbone is included by default because Track Tombstone With Wishbone Range is enabled by default.
## NOTE: This takes precedence over "Drop On Death - Always"
# Setting type: StringList
# Default value: Wishbone
Drop On Death - Never = Wishbone

## [Admin] Keep all the food in your belly when you die. (Vanilla: false)
# Setting type: Boolean
# Default value: false
Keep Eaten Food = false

## [Admin] Vanilla has a DeathFactor of 0.05.  
## This option calculates the skill loss as: Skill Reduction Rate x DeathFactor
## Set to 1: 1 x DeathFactor = 5% skill loss (Vanilla default)
## Set to 0.5: 0.5 x DeathFactor = 2.5% skill loss. (Half Vanilla default)
## Set to 0: 0 x DeathFctor = 0% skill loss (No skill loss)
## Set to 2: 2 x DeathFactor = 10% skill loss. (Double vanilla default)
## Set to 10: 10 x DeathFactor = 50% skill loss. (Half your current skills)
## Set to 20: 20 x DeathFactor = 100% skill loss. (All your current skills)
## NOTE: This is the same as the vanilla global key: skillreductionrate X
## If the global key is set, this config option will be ignored.
# Setting type: Single
# Default value: 0
# Acceptable value range: From 0 to 20
Skill Reduction Rate = 0

## [Admin] Keep all progress towards the next level when you die. Only applies if Skill Reduction Rate is 0.
## Normally the progress towards the next level will be wiped out when you die even if you have the skill reduction rate set to 0.
## NOTE: By default this mod has been configured for you to keep all your skills but lose your progress towards the next level.
## This seems fair to me, but you can change it if you want.
# Setting type: Boolean
# Default value: false
Skill Reduction - Keep Progress = false

## [Admin] Enable the No Skill Loss buff. No reason to show the buff if you don't lose skills. (Vanilla: true)
# Setting type: Boolean
# Default value: false
Enable Buff - No Skill Loss = false

## [Admin] Enable the Corpse Run buff. No need for this buff if you don't lose skills. (Vanilla: true)
# Setting type: Boolean
# Default value: false
Enable Buff - Corpse Run = false

## [Admin] Display the player's name in bright letters over the Tombstone (vanilla: true)
## [restart required for changes to take effect]
# Setting type: Boolean
# Default value: false
Tombstone - Display Name = false

[Difficulty]

## [Admin] Each player can optionally configure their own difficulty curve to be harder:
## Damage players receive from monsters can be increased from their config options.
## Damage players inflict can be reduced per their config options.
# Setting type: Boolean
# Default value: false
Allow Per Player Difficulty = false

## Make your game harder if desired.
## Adjust damage inflicted by your attacks on monsters.
## This is stacked with the GlobalKey: playerdamage
# Setting type: Single
# Default value: 1
# Acceptable value range: From 0.1 to 1
Your Attack Damage Multiplier = 1

## Make your game harder if desired.
## Adjust damage inflicted by monster attacks on you.
## This is stacked with the GlobalKey: monsterdamage
# Setting type: Single
# Default value: 1
# Acceptable value range: From 1 to 5
Monster Attack Damage Multiplier = 1

[Durability]

## [Admin] Rate of torch burning consumption (Vanilla: 0.0333)
## [Logout required for changes to take effect]
# Setting type: Single
# Default value: 0.0333
# Acceptable value range: From 0 to 2
Torch Burn Rate = 0.0333

## [Admin] When used as an attack (Vanilla: 1)
## [Logout required for changes to take effect]
# Setting type: Single
# Default value: 1
# Acceptable value range: From 0 to 2
Torch Attack = 1

## [Admin] Rate of use (Vanilla: 1)
## [Logout required for changes to take effect]
# Setting type: Single
# Default value: 1
# Acceptable value range: From 0 to 2
Hammer = 1

## [Admin] Rate of use (Vanilla: 1)
## [Logout required for changes to take effect]
# Setting type: Single
# Default value: 1
# Acceptable value range: From 0 to 2
Hoe = 1

## [Admin] Rate of use (Vanilla: 1)
## [Logout required for changes to take effect]
# Setting type: Single
# Default value: 1
# Acceptable value range: From 0 to 2
Cultivator = 1

[Equipment]

## [Admin] Restore equipped items after swimming
# Setting type: Boolean
# Default value: true
Re-equip Items After Swimming = true

## [Admin] Items that are allowed to be used in the water.
## [Comma separated list]
# Setting type: StringList
# Default value: Hammer
Use In Water = Hammer

## [Admin] Max unmodified inventory carry weight (Vanilla: 300)
## If set to 0 then this config is disabled.
## WARNING: Not recommended to raise this value. 
## Instead it is recommended to use in game items to adjust max carry weight.
## Inventory management, logistics, and hauling cargo is a core part of the gameplay loop.
## These restrictions lead to dynamic emergent gameplay situations.  Ex: Hauling a cart of ore and being attacked by a troll.
## If you raise this value you are nullifying the usefulness of the cart and the requirement to make paths to haul stuff. 
## This will shorten your gameplay loop and make the experience less immersive, which is not the goal of this mod.
## ZenDistributor: Unload cargo into nearby chests and adjust the cart to make the rope stronger and easier to use.
## ZenPath: Make it easier to navigate the cart over paths without using stamina.
# Setting type: Int32
# Default value: 0
# Acceptable value range: From 0 to 1000
Max Carry Weight = 0

## [Admin] Comma separated list of items new players will start with.
## Vanilla: Torch, ArmorRagsChest
# Setting type: StringList
# Default value: Torch
Default Equipment = Torch

## [Admin] Swap your weapons while in motion and prevent the movement slowdown when doing so (Vanilla : false)
# Setting type: Boolean
# Default value: true
Change Gear While Moving = true

## [Admin] Allow players to hide their helmet on the server. Visual only, stats still apply. (Vanilla : false)
# Setting type: Boolean
# Default value: true
Hide Helmet Allowed = true

## Hide your helmet. Visual only, stats still apply. (Vanilla : false)
# Setting type: Boolean
# Default value: false
Hide Your Helmet = false

## Set the key to toggle helmet visibility
# Setting type: KeyCode
# Default value: RightControl
# Acceptable values: None, Backspace, Tab, Clear, Return, Pause, Escape, Space, Exclaim, DoubleQuote, Hash, Dollar, Percent, Ampersand, Quote, LeftParen, RightParen, Asterisk, Plus, Comma, Minus, Period, Slash, Alpha0, Alpha1, Alpha2, Alpha3, Alpha4, Alpha5, Alpha6, Alpha7, Alpha8, Alpha9, Colon, Semicolon, Less, Equals, Greater, Question, At, LeftBracket, Backslash, RightBracket, Caret, Underscore, BackQuote, A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, LeftCurlyBracket, Pipe, RightCurlyBracket, Tilde, Delete, Keypad0, Keypad1, Keypad2, Keypad3, Keypad4, Keypad5, Keypad6, Keypad7, Keypad8, Keypad9, KeypadPeriod, KeypadDivide, KeypadMultiply, KeypadMinus, KeypadPlus, KeypadEnter, KeypadEquals, UpArrow, DownArrow, RightArrow, LeftArrow, Insert, Home, End, PageUp, PageDown, F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F12, F13, F14, F15, Numlock, CapsLock, ScrollLock, RightShift, LeftShift, RightControl, LeftControl, RightAlt, LeftAlt, RightCommand, RightMeta, RightApple, LeftCommand, LeftMeta, LeftApple, LeftWindows, RightWindows, AltGr, Help, Print, SysReq, Break, Menu, WheelUp, WheelDown, Mouse0, Mouse1, Mouse2, Mouse3, Mouse4, Mouse5, Mouse6, JoystickButton0, JoystickButton1, JoystickButton2, JoystickButton3, JoystickButton4, JoystickButton5, JoystickButton6, JoystickButton7, JoystickButton8, JoystickButton9, JoystickButton10, JoystickButton11, JoystickButton12, JoystickButton13, JoystickButton14, JoystickButton15, JoystickButton16, JoystickButton17, JoystickButton18, JoystickButton19, Joystick1Button0, Joystick1Button1, Joystick1Button2, Joystick1Button3, Joystick1Button4, Joystick1Button5, Joystick1Button6, Joystick1Button7, Joystick1Button8, Joystick1Button9, Joystick1Button10, Joystick1Button11, Joystick1Button12, Joystick1Button13, Joystick1Button14, Joystick1Button15, Joystick1Button16, Joystick1Button17, Joystick1Button18, Joystick1Button19, Joystick2Button0, Joystick2Button1, Joystick2Button2, Joystick2Button3, Joystick2Button4, Joystick2Button5, Joystick2Button6, Joystick2Button7, Joystick2Button8, Joystick2Button9, Joystick2Button10, Joystick2Button11, Joystick2Button12, Joystick2Button13, Joystick2Button14, Joystick2Button15, Joystick2Button16, Joystick2Button17, Joystick2Button18, Joystick2Button19, Joystick3Button0, Joystick3Button1, Joystick3Button2, Joystick3Button3, Joystick3Button4, Joystick3Button5, Joystick3Button6, Joystick3Button7, Joystick3Button8, Joystick3Button9, Joystick3Button10, Joystick3Button11, Joystick3Button12, Joystick3Button13, Joystick3Button14, Joystick3Button15, Joystick3Button16, Joystick3Button17, Joystick3Button18, Joystick3Button19, Joystick4Button0, Joystick4Button1, Joystick4Button2, Joystick4Button3, Joystick4Button4, Joystick4Button5, Joystick4Button6, Joystick4Button7, Joystick4Button8, Joystick4Button9, Joystick4Button10, Joystick4Button11, Joystick4Button12, Joystick4Button13, Joystick4Button14, Joystick4Button15, Joystick4Button16, Joystick4Button17, Joystick4Button18, Joystick4Button19, Joystick5Button0, Joystick5Button1, Joystick5Button2, Joystick5Button3, Joystick5Button4, Joystick5Button5, Joystick5Button6, Joystick5Button7, Joystick5Button8, Joystick5Button9, Joystick5Button10, Joystick5Button11, Joystick5Button12, Joystick5Button13, Joystick5Button14, Joystick5Button15, Joystick5Button16, Joystick5Button17, Joystick5Button18, Joystick5Button19, Joystick6Button0, Joystick6Button1, Joystick6Button2, Joystick6Button3, Joystick6Button4, Joystick6Button5, Joystick6Button6, Joystick6Button7, Joystick6Button8, Joystick6Button9, Joystick6Button10, Joystick6Button11, Joystick6Button12, Joystick6Button13, Joystick6Button14, Joystick6Button15, Joystick6Button16, Joystick6Button17, Joystick6Button18, Joystick6Button19, Joystick7Button0, Joystick7Button1, Joystick7Button2, Joystick7Button3, Joystick7Button4, Joystick7Button5, Joystick7Button6, Joystick7Button7, Joystick7Button8, Joystick7Button9, Joystick7Button10, Joystick7Button11, Joystick7Button12, Joystick7Button13, Joystick7Button14, Joystick7Button15, Joystick7Button16, Joystick7Button17, Joystick7Button18, Joystick7Button19, Joystick8Button0, Joystick8Button1, Joystick8Button2, Joystick8Button3, Joystick8Button4, Joystick8Button5, Joystick8Button6, Joystick8Button7, Joystick8Button8, Joystick8Button9, Joystick8Button10, Joystick8Button11, Joystick8Button12, Joystick8Button13, Joystick8Button14, Joystick8Button15, Joystick8Button16, Joystick8Button17, Joystick8Button18, Joystick8Button19, F16, F17, F18, F19, F20, F21, F22, F23, F24
Hide Your Helmet Toggle = RightControl

## Put hand items on your belt when you start to prevent the logout items from being auto-equipped when you login.
## (Vanilla : false)
# Setting type: Boolean
# Default value: true
Hide Hand Items On Start = true

[Food]

## [Admin] Food loses Health potency over time (Vanilla: True)
# Setting type: Boolean
# Default value: true
Food Degrade Enabled - HP = true

## [Admin] Food loses Stamina potency over time (Vanilla: True)
# Setting type: Boolean
# Default value: true
Food Degrade Enabled - Stamina = true

## [Admin] Food loses Eitr potency over time (Vanilla: True)
# Setting type: Boolean
# Default value: true
Food Degrade Enabled - Eitr = true

[Health]

## [Admin] Regenerate health per comfort level while resting every interval
# Setting type: Single
# Default value: 1
# Acceptable value range: From 0 to 10
Heal Amount Per Comfort = 1

## [Admin] Regenerate health every X seconds while resting
# Setting type: Single
# Default value: 2
# Acceptable value range: From 1 to 60
Heal Interval When Resting = 2

## [Admin] Bonus Percent extra to apply when seated and resting. [Example: 0.5 = +50%]
# Setting type: Single
# Default value: 0.5
# Acceptable value range: From 0 to 1
Heal Seated Bonus Percent = 0.5

[Knowledge]

## [Admin] How far away the player needs to be from a crafting station in order to 'discover' it.
## This is very useful in multiplayer, as it prevents players from accidentally discovering recipes 
## by simply walking around their friend's base.
## [Set to 0 to disable ranged discovery and force direct interaction instead]
## (Vanilla: 4)
# Setting type: Single
# Default value: 0
# Acceptable value range: From 0 to 4
Station Discovery Radius = 0

## [Admin] You must physically stand in a biome to discover it.  Not just sail past it.
## [This is especially important for Ashlands discovery since just entering the water is enough in Vanilla]
## [Pairs well with ZenPortal since it can be configured to only allow teleport to known biomes]
# Setting type: Boolean
# Default value: true
Biome Discovery Strict = true

[Movement]

## [Admin] You can jump while encumbered if any of these effects are active.
## [Set to ALWAYS to always be able to jump when encumbered]
# Setting type: StringList
# Default value: SlowFall
Encumbered Jump Buffs = SlowFall

## [Admin] The grappling hook is only able to attach to terrain, not monsters or build pieces.
## (Vanilla: false)
# Setting type: Boolean
# Default value: true
Restricted Grappling Hook = true

[Riding]

## No camera bobble when riding mounts. (Vanilla: false)
## Game Settings/Accessability/ImmersiveCamera will disable this for ships and mounts. 
## This option is for mounts only so you can have the option to keep it on for ships but off for mounts. 
# Setting type: Boolean
# Default value: true
Camera Stable = true

## [Admin] Are players are allowed to ride a mount while encumbered? (Vanilla: true)
# Setting type: Boolean
# Default value: true
Encumbered - Can Ride = true

## [Admin] Can mounts can sprint while encumbered? (Vanilla: true)
# Setting type: Boolean
# Default value: false
Encumbered - Can Sprint = false

## [Admin] Mounts will consume stamina when walking while encumbered. (Vanilla: false)
# Setting type: Boolean
# Default value: true
Encumbered - Use Stamina = true

## [Admin] Mounts take damage when they run out of stamina. (Vanilla: 0)
## This is a function of the stamina drain, not a raw value.
## Improved riding skill will reduce the damage.
## This is similar to running out of stamina while swimming. Careful they can die of exhaustion.
# Setting type: Single
# Default value: 5
# Acceptable value range: From 0 to 20
Exhaustion Damage = 5

## [Admin] Movement speed reduced when riding while encumbered. (Vanilla: false)
## If enabled then mounts will move slower while encumbered.
# Setting type: Boolean
# Default value: false
Encumbered - Speed Reduction = false

## [Admin] Stamina drain rate of mounts. (Vanilla: 1)
## Improved riding skill will reduce the drain.
## This is a multiplier of the vanilla value. 1x is vanilla, 10 is 10x vanilla, etc.
# Setting type: Single
# Default value: 1
# Acceptable value range: From 0 to 20
Stamina Drain = 1

## [Admin] Stamina drain rate of mounts when encumbered. (Vanilla: 1)
## Improved riding skill will reduce the drain.
## This is a multiplier of the vanilla value. 1x is vanilla, 10 is 10x vanilla, etc.
# Setting type: Single
# Default value: 2
# Acceptable value range: From 0 to 20
Stamina Drain - Encumbered = 2

## [Admin] Stamina regen rate of mounts as a percent of vanilla. (Vanilla: 1)
# Setting type: Single
# Default value: 1
# Acceptable value range: From 0 to 20
Stamina Regen = 1

## [Admin] Stamina regen rate of mounts when encumbered as a percent of vanilla. (Vanilla: 1)
# Setting type: Single
# Default value: 0
# Acceptable value range: From 0 to 20
Stamina Regen - Encumbered = 0

[Skills]

## [Admin] Show the notifications when skills are gained
# Setting type: Boolean
# Default value: false
Display Skill Notifications = false

## [Admin] For the selected categories: Disable normal skill progression and lock skills to the values defined in this config instead.
## No gain or loss of the skills in the given category unless you set their value to -1
## This is useful for players who want to have a fixed skill level for certain skills or groups of skills.
## Gear, magical items, environmental effects, and any status effects will still apply to the skills.
## This only works on vanilla skills, not custom skills from other mods.
## WARNING: Changes will be applied to your skills immediately!
## If installed on the server then changes will be applied to all logged in player's skills simultaneously.
## Make backups of all player files if you are not sure.
# Setting type: SkillCategory
# Default value: None
# Acceptable values: None, Athletics, Combat, Magic, Survival, All
# Multiple values can be set at the same time by separating them with , (e.g. Debug, Warning)
Lock Skill Categories = None

[Skills - Athletics]

## [Admin] The locked skill value for Jump.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Jump = -1

## [Admin] The locked skill value for Sneak.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Sneak = -1

## [Admin] The locked skill value for Run.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Run = -1

## [Admin] The locked skill value for Swim.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Swim = -1

## [Admin] The locked skill value for Ride.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Ride = -1

[Skills - Combat]

## [Admin] The locked skill value for Swords.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Swords = -1

## [Admin] The locked skill value for Knives.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Knives = -1

## [Admin] The locked skill value for Clubs.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Clubs = -1

## [Admin] The locked skill value for Polearms.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Polearms = -1

## [Admin] The locked skill value for Spears.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Spears = -1

## [Admin] The locked skill value for Blocking.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Blocking = -1

## [Admin] The locked skill value for Axes.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Axes = -1

## [Admin] The locked skill value for Bows.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Bows = -1

## [Admin] The locked skill value for Unarmed.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Unarmed = -1

## [Admin] The locked skill value for Crossbows.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Crossbows = -1

## [Admin] The locked skill value for Dodge.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Dodge = -1

[Skills - Farming]

## [Admin] Plant crops in any biome when farming skill is at or above this level.
## When set to 0 you can plant crops in any biome at any level.
## When set to -1 this config is disabled and vanilla rules apply.
## [logout required for changes to take effect]
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Ignore Biome Level = -1

[Skills - Magic]

## [Admin] The locked skill value for ElementalMagic.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
ElementalMagic = -1

## [Admin] The locked skill value for BloodMagic.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
BloodMagic = -1

[Skills - Survival]

## [Admin] The locked skill value for Pickaxes.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Pickaxes = -1

## [Admin] The locked skill value for WoodCutting.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
WoodCutting = -1

## [Admin] The locked skill value for Fishing.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Fishing = -1

## [Admin] The locked skill value for Cooking.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Cooking = -1

## [Admin] The locked skill value for Farming.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Farming = -1

## [Admin] The locked skill value for Crafting.
## If the category is locked then this value will overwrite the skill's level and block all progression or loss.
## However, gear and other buffs will still apply to the skill's overall level.
## Set to -1 to bypass the category lock and use vanilla progression instead for this individual skill.
## WARNING: once this is set it will overwrite any existing value for this skill!
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Crafting = -1

[Sleep]

## [Admin] Prompt the user to confirm setting the spawn point to prevent accidental re-assignment. (Vanilla: false)
# Setting type: Boolean
# Default value: true
Confirm Spawn Point = true

## [Admin] You can sleep in any bed, not just owned beds. (Vanilla: false)
# Setting type: Boolean
# Default value: true
Sleep In Any Bed = true

## [Admin] Can lazy vikings skip half the day and go to bed in the afternoon? (Vanilla: true)
# Setting type: Boolean
# Default value: false
Sleep In Afternoon = false

## [Admin] Hover over a bed to see the number of game days that the owner has been away.
## Useful in multiplayer servers to know if a building is abandoned.
# Setting type: Boolean
# Default value: true
Show Away Days = true

## [Admin] Show the number of players attempting to sleep.
## Note: this feature only works if the mod is also on the server in multiplayer.
# Setting type: Boolean
# Default value: true
Show Sleep Pending = true

## [Admin] Exclude admins in god mode when calculating who is trying to sleep.
## [Server DevCommands has is a similar option: "Ignore sleep checks with ghost mode."]
# Setting type: Boolean
# Default value: true
Show Sleep Pending - Exclude Gods = true

## [Admin] Position adjustments for the UI element when a container is closed.
## NOTE: You can enable debug log in single player to force the UI element to appear.
# Setting type: Vector2
# Default value: {"x":0.0,"y":0.0}
Show Sleep Pending - Container Closed = {"x":0.0,"y":0.0}

## [Admin] Position adjustments for the UI element when a container is open.
## NOTE: You can enable debug log in single player to force the UI element to appear.
# Setting type: Vector2
# Default value: {"x":0.0,"y":-350.0}
Show Sleep Pending - Container Open = {"x":0.0,"y":-350.0}

[Stamina]

## [Admin] Stamina drain when encumbered. [-1 do not use config] (Vanilla: 10)
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Drain Encumbered = -1

## [Admin] Stamina drain when sneaking. [-1 = do not use config] (Vanilla: 5)
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Drain Sneak = -1

## [Admin] Stamina drain when blocking. [-1 = do not use config] (Vanilla: 25)
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Drain Block = -1

## [Admin] Stamina usage when jumping. [-1 = do not use config] (Vanilla: 10)
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Usage Jump = -1

## [Admin] Stamina usage when dodging. [-1 = do not use config] (Vanilla: 10)
# Setting type: Int32
# Default value: -1
# Acceptable value range: From -1 to 100
Usage Dodge = -1

[Stamina - Regen]

## [Admin] Stamina will regen when you stop moving while encumbered. (Vanilla: false)
# Setting type: Boolean
# Default value: true
Encumbered = true

## [Admin] Will stamina regen when you stop moving while swimming? (Vanilla: false)
## If you are encumbered while swimming, you will not regen stamina. Drop stuff or drown.
# Setting type: Boolean
# Default value: true
Swimming = true

## [Admin] Will stamina regen when swimming with an item equipped? (Vanilla: false)
## If false, put away your item to regen, or drown.
## [NOTE: Only applies if configured to allow using an item while swimming]
# Setting type: Boolean
# Default value: false
Swimming While Using Item = false

## [Admin] Will stamina regen when swimming in the Ocean? (Vanilla: false)
## [NOTE: Swimming regen must be enabled for this to have any effect]
# Setting type: Boolean
# Default value: false
Swimming While In Ocean = false

```

# Like My Mods? Donations Welcome

`Bitcoin`

<img alt="Donation QR" src="https://github.com/ZenDragonX/ZenMods_Valheim/blob/main/BTC_QR.png?raw=true" width=180>
