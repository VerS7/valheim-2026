### 1. Instant Full-Inventory Bailout (0 FPS Drop)

- Before executing any physics queries, the mod checks whether the player's inventory can accept any items at all:
    - If overencumbered, auto-pickup skips immediately.
    - If all inventory slots are occupied (`GetEmptySlots() == 0`), the mod performs a fast scan of item stacks in memory. If no items have free stack space, auto-pickup skips instantly without calling `Physics.OverlapSphereNonAlloc`.
- **Result**: Standing over 100+ dropped items with a full inventory yields solid 60+ FPS with 0% CPU waste.

### 2. Fast O(1) Ground Item Filtering

- When partial stack capacity exists (e.g., only Wood has room for 2 items):
    - A fast lookup dictionary tracks eligible item names.
    - Non-matching ground items (stones, bones, resin, trophies) are skipped instantly via hash lookup, avoiding heavy `ZNetView`, `ItemDrop.Load()`, and distance calculations.

### 3. Partial Stack Auto-Pickup & Smooth Magnetism

- Stackable items fly smoothly toward the player every physics tick at 15 m/s.
- Once within pickup distance (`< 0.3m`):
    - If the entire stack fits: picked up normally.
    - If only part of the stack fits (e.g., taking 2 out of 5 wood):
        - Safely adds 2 wood to the player's inventory to fill the stack to `50/50`.
        - Updates the ground stack to `3` using `ItemDrop.SetStack(3)` (network-synchronized to ZDO).
        - Plays the standard pickup particle/sound effects and displays `+2 Wood`.
        - Respects carrying weight limits so auto-pickup never accidentally encumbers the player.

### 4. Manual Interaction Fix (`E` Key)

- Patches `Humanoid.Pickup` so pressing `E` on ground stacks when your inventory is full also supports partial stack pickups instead of showing `$msg_noroom`.
