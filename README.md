# BRAINDANCER MANAGER — v0.1 Demo Skeleton

A from-scratch Ren'Py project built around your brief. No HeeCawRoo template.
Cyberpunk dating-sim + light management. 1920×1080.

## HOW TO USE THIS

1. Open the Ren'Py launcher → "Create New Project" OR point it at a folder.
2. Replace the new project's `game/` folder with the `game/` folder in this zip
   (or copy the `.rpy` files + the `gui/hud/` folder in).
3. **Drop your art in** (filenames already wired up — exact matches to your screenshots):
   - Backgrounds → `game/images/bg/`
   - Rebecca sprites → `game/images/sprites/reb/`
4. Press "Launch Project". 

If an image is missing, Ren'Py shows a pink placeholder with the name — that
tells you exactly which file to drop in. Nothing will hard-crash on missing art.

## DECISIONS I MADE (so the demo runs)

- **Color scheme:** Yellow HUD frames + cyan/red accents (the "mix"). This matches
  your VR FRAMES reference for the boxes and the Cyberpunk HUD for the quest log.
  To change: edit the palette at the top of `gui.rpy` (`gui.hud_yellow`, etc.).
- **City map:** STATIC (your locked decision). `map_screen.webp` is shown as-is
  with clickable location pins on top. No time-of-day cycling.
- **The watermarked "VR FRAMES" stock image was NOT used** (watermark + stock
  license). Instead the exact notched-corner cyberpunk frame look is recreated as
  clean, recolorable Ren'Py art in `game/gui/hud/`. These power every boxed button,
  panel, and quest entry.

## BOXED TEXT-BUTTONS (what you asked for)

Text now lives *inside* a HUD frame, not as bare text. Three ways to use them:

1. **Story choices** — the normal `menu:` choices automatically render as boxed
   HUD buttons (see `screens.rpy` → `screen choice`).
2. **Navigation buttons** — `style "hudbtn_button"` on any `textbutton`.
3. **Helper screen** — `use hud_button("PIC SHOOT", action, sub="3 left")`.

Frame art + button states live in `game/gui/hud/`. Re-run `make_hud.py` (included
in the project root, outside `game/`) to regenerate or recolor them.

## NAVIGATION FLOW

Apartment (`bd_bedroom_*`) → **EXIT** → Front Door (`front_door_apartment_morning`)
→ **OPEN CITY MAP** (`map_screen`) → click a **location pin** → travel → interact.
No computer/desktop interface (dropped, per brief).

Routing lives in `navigation.rpy` (`label go_outside` is the hub). Each story day
has its own `go_outside_dayN` so the right scene gates to the right time block.

## CORE SYSTEMS (in `logic.rpy`)

- **Time:** Morning / Evening / Night. `call advance_time`. Night→sleep→next day
  restores energy. WAIT button skips a block when nothing is gated.
- **Player stats:** tech / social / creative / energy / eddies.
- **Client stats (Rebecca):** reb_fans / reb_fame / reb_heat / reb_trust + stage
  (Client → Regular → Partner → Star, via `update_reb_stage()`).
- **Quest log:** `add_quest(id,title,desc,urgent)`, `complete_quest(id)`,
  `clear_quest(id)`. Renders top-right in the HUD-panel style (the
  "I FOUGHT THE LAW / REPORTED CRIME" look).
- **Status HUD:** top-left day/time/eddies/energy boxes.
- **Pic quest:** `call pic_quest(id, sprite_name, title)` — quick choice menu
  (cute / bold / cool) that adjusts stats and unlocks a gallery entry.
- **Video shoot:** `call video_shoot(id, title)` — fill a quality bar with
  DIRECT (×3) / ADJUST (×3) / REVIEW (×2), then WRAP. Big fan/fame jump.

## THE 6-DAY ARC (in `script.rpy`)

- Day 1: Wake, Rebecca's message, go to her place, morning + night pic quests.
- Day 2: Morning + night pic quests.
- Day 3: Morning pic. Night: Rebecca proposes a real video.
- Day 4: Morning pic.
- Day 5: VIDEO SHOOT — first in-person meet outside her building, go up, film.
  → Unlocks Lucy.
- Day 6: Meet Lucy (morning), film Lucy's first video (night) → demo end.
- Sandbox: Rebecca stays repeatable after the arc.

### Lucy note
Lucy has **no sprite yet**, so she's presented via her backgrounds + voiced lines
(no on-screen sprite). When you make her sprites, drop them in
`game/images/sprites/lucy/`, add `image lucy_*` defs near the Rebecca ones in
`script.rpy`, and add `show lucy_*` lines in `label travel_to_lucy`.

## FILE MAP

- `gui.rpy` — palette, sizing, fonts, base GUI config.
- `hud_theme.rpy` — boxed button styles, quest-log panel, status HUD, frame assets.
- `logic.rpy` — state, stats, quests, time system, pic-quest + video-shoot mechanics.
- `navigation.rpy` — apartment hub, front door, static city map + pins, travel router.
- `screens.rpy` — say/choice/menu/save/load/prefs/history etc., all themed.
- `script.rpy` — characters, image defs, the 6-day story.
- `options.rpy` — project config.
- `gui/hud/*.png` — generated cyberpunk frame art.

## TWEAKING THE MAP PINS

Pin coordinates are placeholders over your `map_screen.webp`. In
`navigation.rpy` → `screen city_map_screen`, adjust the `(x, y)` numbers in the
`use map_pin(...)` calls to sit them over the right spots on your map image.

## DEFERRED (per brief, for v0.2+)
Drone cameraman, ad-spend/Meta promotion, live-chat mod minigame, equipment shop,
multiple concurrent clients, full Lucy client loop.

## ATMOSPHERIC POST-FX (added in this build)

PNG overlays in `game/images/fx/` driven by `game/atmosphere.rpy`:
- `vignette.png` / `vignette_cool.png` — dark framed edges (normal alpha).
- `godrays.png` / `godrays_cool.png` — diagonal light shafts (additive blend, animated drift).
- `lensflare.png` — bright core + ghosts (additive, pulsing).
- `dust.png` — floating ambient specks (screen blend, slow float).
- `sprite_shadow.png` — soft contact shadow to ground a sprite.

### Using it
After any `scene bg ...` line, add ONE of:
    $ show_atmosphere("warm")     # gold rays + dust + vignette (daytime)
    $ show_atmosphere("cool")     # blue rays + cool vignette (Lucy / cold rooms)
    $ show_atmosphere("night")    # cool vignette + dust, no rays (interiors at night)
    $ show_atmosphere("flare")    # lens flare + vignette (dramatic beats / shoots)
    $ show_atmosphere("vignette") # just the dark frame
    $ hide_atmosphere()           # clear it

A `scene` statement clears overlays, so re-call `show_atmosphere(...)` after each new scene (already done at the major beats in script.rpy).

### Sprite shadow
    show fx_shadow at sprite_shadow_under zorder 1
Place it BEFORE the sprite show. Tune `sprite_shadow_under` (zoom/yoffset) in
transforms.rpy to seat the feet in the ellipse.

### Player toggle
Preferences → Graphics → "Atmospheric FX" turns all of this off (perf/taste).
Stored in `persistent.fx_enabled`.

### Regenerating / recoloring FX
Run `make_fx.py` (project root) — edit tints/strength at the top of each function.

## TUNING (transforms.rpy)
- Sprite size: `sprite_center` zoom (now 0.39 — lower = smaller).
- Sprite vertical seat: `sprite_center` yoffset.
- Shadow under feet: `sprite_shadow_under` zoom / yoffset.

## STORY UPDATE — Day 1 cold open + tutorial (this build)

Day 1 was rewritten:
- **Gun cold open** — Rebecca breaks into your apartment and holds you at gunpoint
  (uses `reb_gun_idle`, `reb_gundown_*` sprites). 3-way response menu.
- **Exposition** — why she hired you (washed-up BD manager, desk-bound, anonymous),
  what she wants (rich, passive eddies, fanbase of simps), the pretend-girlfriend premise.
- **Advice menu** — you pick a strategy (consistency / rude-lovable / mystery); each
  gives different stat boosts.
- **Tutorial** — Rebecca walks the player through the HUD: quest log, status bar,
  navigation (exit → map → pin), pics vs videos, and the Fans/Fame/Heat/Trust stats
  + relationship stages.

### Varied meeting locations (no Lucy locations)
Rebecca now meets you in different spots, not just her apartment:
- Day 1: `outside_1` (street) → `no_tell_motel_bedroom` (motel)
- Day 2: `outside_2` (street) → `building_hallway_1` (hallway)
- Day 3: `reb_apartment_building_day` (doorstep) → `reb_bedroom_1` (video pitch)
- Day 4: `building_hallway_stairs` (stairwell)
- Day 5: building exterior → `reb_apartment_hall` → living room (in-person video)

### pic_quest change
`pic_quest` no longer forces the living-room background — it now runs OVER whatever
scene + sprite the caller set up. So to add a new shoot at a new location:
    scene bg <location> with dissolve
    $ show_atmosphere("warm")   # or night/cool/flare
    show fx_shadow at sprite_shadow_under zorder 1
    show rebecca <pose> at sprite_center with dissolve
    reb "..."
    call pic_quest("unique_id", "reb_<pose>_1", "SHOOT TITLE")

## INTERACTIVE NIGHT CITY MAP (this build)

Replaces the old static map. Assets in `game/images/map/`, logic in `game/map.rpy`.

### What it does
- **Big 3D-illusion holo-map** (`nightcity_base.png`, 2560×1440) — dark teal
  isometric city, gold road grid + arterials, lit windows, glowing intersections.
  Slowly pans/parallaxes for a living feel.
- **Drifting fog** (`nightcity_fog.png`) — bluish haze layer moving faster than the
  city for depth.
- **Story flags** — red numbered Cyberpunk-style pins with drop-lines. On hover:
  flag brightens, a red glow ring pulses under it, and a label plate appears.
  Clicking travels there.
- **Ambient POIs** — gold diamond icons for flavor spots (Afterlife, Lizzie's Bar,
  Clouds, Night Market, Turbo's Diner, Jig-Jig St, 2nd Amendment, Street Stalls).
  Hover shows a lore blurb; they don't travel (NullAction).
- **District labels** — yellow tabs (WATSON / WESTBROOK / CITY CENTER).
- **Legend** — top-right, explains flag vs POI.

### Real Night City locations wired in
- #1 Megabuilding H10 — YOUR apartment (home)        [Watson/Little China]
- #2 Rebecca's Apartment                              [Watson/Kabuki]
- #7 Megabuilding H8 — Lucy's Apartment (gated)       [Westbrook/Japantown]
Markers 3–6 are generated and free for you to assign to more story spots.

### Tuning marker positions
In `map.rpy` → `STORY_LOCATIONS` and `POI_LOCATIONS`, edit each entry's
`"x"`/`"y"` (screen pixels, 1920×1080) to sit them over the right buildings.
To add a story pin: add a dict with a unique `num` (3–6 have art) and a `key`,
then handle that key in `navigation.rpy`'s `go_outside` router.

### Adding more POIs
Append to `POI_LOCATIONS` with a `kind` from: club, mall, street, food, bar, shop
(each has an icon). Add new icon kinds in `make_map.py` (POI_ICONS) and rerun it.

### Regenerating the map
Run `make_map.py` (project root). Edit palette/grid/locations at the top.

## NEURAL HUD — implant interface (this build)

The "phone" is a CYBERWARE OVERLAY in the MC's vision (BD POV), not a handset.
Open it via the **>> NEURAL LINK** button in the top-left status HUD.
Logic: `neural_hud.rpy`. Implant FX (scanlines, frame brackets, scan sweep) in
`game/images/hud_implant/`.

### Tabs
- **QUESTS** — two columns: ONGOING (with [ ] boxes) and COMPLETED (checked, struck).
- **DOSSIER** — pick a subject (Grey / Rebecca / Lucy), see their Cyberpunk
  attributes (Body / Reflexes / Intelligence / Technical / Cool / Empathy, 0–10
  segmented bars), bio, and a **CORRUPTION bar** (0–100, red).

### Character stats (lore-grounded, in `characters_data.rpy`)
- **Grey (MC):** high Technical (hacker) + Intelligence (ex-BD editor), mid everything
  else, swing Empathy. Morally grey.
- **Rebecca:** high Body/Reflexes/Cool (gunslinger solo), low Int, loyal Empathy.
- **Lucy:** top Intelligence/Technical (master netrunner), high Cool, low Body.

### Corruption system
- `mc_corruption` (0–100) → derives `mc_path`: clean / neutral / corrupt.
- `add_corruption(n)` raises/lowers it; choices feed it.

### Rebecca BD-chip mechanic (Day 3 night)
Grey suggests matching BD chips. Player chooses:
- **Leave it clean** → Rebecca stays her abrasive self. Slight corruption DOWN.
- **Hack it** → installs a compliance subroutine. Rebecca becomes docile/subservient,
  follows film direction without pushback. Corruption UP, her Empathy down.
After hacking, a **CHIP OVERRIDE: ON/OFF toggle** appears on her DOSSIER page —
flip it any time. `reb_is_docile()` gates her dialogue (Day 5 shoot branches on it).

Switching the chip on/off mid-game changes how Rebecca speaks in chip-aware scenes.
To gate any future dialogue on it:
    if reb_is_docile():
        reb "Whatever you want, Grey."
    else:
        reb "Do that again and I'll deck you."

## INVENTORY (Cyberpunk-style backpack) — this build

A third tab in the NEURAL HUD: **BACKPACK**. Grid of rarity-tiered item slots
with icons + a detail panel. Logic in `inventory.rpy`, art in `game/images/inventory/`.

### Rarity tiers (CP2077 colors)
common (grey) · uncommon (green) · rare (blue) · epic (purple) ·
legendary (orange) · iconic (red). Each has a slot frame PNG with a quality bar.

### Items included (icons generated)
BD Chip (Clean/Compromised), Eurodollars, MaxDoc Stim, Chip-Cam Rig, Encrypted
Shard, NiCola, Rebecca's Spare Heat (pistol), Bomber Jacket, Apartment Keycard.

### How it works
- `inventory` is a dict: `item_key -> count`. Starter loadout set in `default inventory`.
- `inv_add(key, n)` / `inv_remove(key, n)` / `inv_has(key)` / `inv_count(key)`.
- Item stats live in `ITEM_DB` (name, rarity, type, icon, desc, value).
- Consumables (stim, NiCola) show a USE button → `use_consumable()`.

### Wired into the story
- Buying at Doc Voss adds the BD chip to your backpack (clean or compromised
  version depending on your choice — the compromised one is ICONIC-tier and
  flagged [ILLEGAL]).
- Day 5: Rebecca gives you her spare pistol (Iconic) — a trust beat.

### Adding items
1. Draw an icon in `make_inventory.py` (a `g_*` function), add to its ITEMS list, rerun.
2. Add an `ITEM_DB` entry in `inventory.rpy` with the same key.
3. `inv_add("your_key")` anywhere in the story.

### Tech-shop vendor scene
Day 3 now routes to a ripperdoc vendor (`label chip_vendor`) where Doc Voss (NPC)
sells the BD chips for €600 (haggle option, or she floats you credit → `mc_debt`).
The clean-vs-hack decision happens there, chip-in-hand. A Day-5 safety net sends
you back to the vendor if you somehow skipped it.

### Economy note
Pic shoots now pay EDDIES (tips scale with fanbase), so you can actually afford
the chips. Starting eddies + ~4 pre-Day-3 shoots ≈ enough for the €600 pair.

## MAP v2 — rebuilt (this build)

The Night City map was rebuilt to fix the "generic identical boxes" look:
- **Varied building heights & footprints** + 2x2 **MEGATOWERS** with antennas/crown lights.
- **District color zones** (teal Watson / blue corpo / purple Westbrook / pink entertainment).
- **Streets** with dashed centre lines + wide neon arterials.
- **Edge bleed**: canvas is 3400x2200 and shown zoomed (1.08) so the diamond floor
  edges sit off-screen — you only see dense city, no grid border.
- Regenerate with `make_map2.py`.

### Building hover sprites
`game/images/map/buildings/` — one hero megabuilding per story location
(home / rebecca / lucy / afterlife / clinic / generic). On hover, the matching
building **rises and fades in** behind the marker (transform `building_rise`).
Add more by drawing in `make_buildings.py` and adding a `"bld"` key to that
location in `STORY_LOCATIONS` (map.rpy).

## MAP v3 — painted-map system (this build)

Replaced the procedural isometric map (which had no visible streets and
misaligned hover sprites) with a flat PAINTED map, based on the simple/robust
imagebutton MapUI pattern.

### How it works
- `images/map/nightcity_map.png` — a 1920x1080 painted Night City: vibrant
  varied buildings (pink/cyan/blue/purple/red/orange/green/yellow), VISIBLE
  yellow-dashed streets in a grid, neon roof trim, antennas, signage.
- For each location: `idle_<key>.png` (invisible full-screen click target) +
  `hover_<key>.png` (full-screen glow baked exactly over that building).
  Because both are full-screen and the glow is pre-positioned, the hover
  ALWAYS aligns — no offset math, no misalignment.
- `map.rpy` → `nc_button` screen wires each with an imagebutton (idle/hover)
  + a label plate that appears on hover.

### Locations
Story (travel): home (Megabuilding H10), rebecca (Kabuki), lucy (H8, gated).
POI (flavor): afterlife, clinic (Doc Voss), market.

### Regenerating / moving buildings
1. Edit `make_ncmap.py` (HERO dict places named buildings in grid blocks;
   avenues/streets arrays control the road layout). Run it — it writes the
   map AND `map_footprints.json`.
2. Run `make_hover.py` — it reads the footprints and regenerates perfectly
   aligned idle/hover overlays automatically.
3. Update label centers (`lx`/`ly`) in `map.rpy` NC_STORY/NC_POI if needed.

This pipeline means hover overlays can never drift out of alignment — they're
generated FROM the same footprints the buildings were drawn at.

## QUEST SYSTEM — sequential gating (this build)

Quests now unlock SEQUENTIALLY: each one stays hidden until the previous quest
is completed (not by day). Logic in `logic.rpy`.

- Each entry in `QUEST_CHAIN` has a `"requires"` field = the id of the quest
  that must be done first (the first quest has `requires: None`).
- `rebuild_quest_log()` shows completed quests + the next unlocked one, and
  STOPS at the first still-locked quest (so future quests stay hidden).
- `complete_quest(id)` marks done and reveals the next.

Chain order: d1_meet → d1_pics → d2_pics → d3_build → d3_chips → d4_tease →
d5_video → d6_lucy → d6_lucyvid. Every quest has a matching complete_quest()
call in the story (verified end-to-end, no stalls). Note d3_chips completes
when you buy/handle the BD chips at Doc Voss.

To add a quest: insert it in QUEST_CHAIN with a `requires` pointing at the
prior quest's id, and call complete_quest("your_id") at the right story beat.

## MAP v4 + DIALOGUE PORTRAITS (this build)

### Map — real detailed city, draggable
- Uses your uploaded `bd_NIGHTCITY_MAP.png` (6688x3764) as `images/map/nightcity_full.png`.
- Shown in a DRAGGABLE viewport at MAP_ZOOM (0.42) — pan around the detailed city.
  Edge-scroll + click-drag. (Ren'Py auto-tiles the big texture; fine.)
- 6 location pins at landmark coords (in source-image pixels, scaled by MAP_ZOOM):
  rebecca (uses her FACE ICON), home, lucy, afterlife, clinic, market.
- Rebecca's pin = her uploaded `reb_map_icon.png`, framed in a glowing pink circle.
  Other pins are neon diamonds. Tune positions in `NC_LOCS` (map.rpy) — the x/y
  are raw pixels on the 6688x3764 image, so they're easy to eyeball.

### Dialogue portraits — Rebecca's face in the textbox
- 12 emotes (`images/portraits/reb_p_*.png`) → `image rebface <mood>` in portraits.rpy.
- When Rebecca speaks, her portrait appears to the LEFT of the textbox.
- AUTO-MOOD: her portrait follows her on-screen sprite. The map
  REB_SPRITE_MOOD (portraits.rpy) maps sprite attributes (excited, shy,
  compliment, gun_idle...) → portrait moods, so every existing `show rebecca X`
  line drives the face with no per-line edits.
- Manual override anytime: `$ set_reb_mood("crying")` (or "angry","laughing",etc).
- Mechanism: `reb` Character has callback=_reb_cb (shows portrait + picks mood);
  config.character_callback=_noreb_cb hides it for everyone else.
- Moods available: angry, blushing, confused, crying, disgusted, excited, happy,
  laughing, sad, shy, surprised, winking.
