# Braindancer Manager — Character Bible (v0.1 NPC pass)

12 new characters. **10 female / 2 male (83% female).** Mix of light Cyberpunk/
Edgerunners homages + original NPCs. Placeholder silhouette sprites are in
`game/images/sprites/npc/` — replace with real art at the same size/pose
(full-body, facing forward, transparent background, ~700×1500 canvas, feet near
the bottom so the `sprite_center` transform seats them correctly).

Show in script with: `show npc <key> at sprite_center`
Character speaks with the matching `define` (see `npcs.rpy`).

---

## KEPT CHARACTERS

### Jax Moreno  `key: jax`  ·  **Male** — light homage of Jackie Welles
Your old fixer/mentor. Broad tall Latino man, slicked-back hair, goatee, gold-trim
leather jacket, gold chain, chrome right arm. Warm, loud, loyal.

### Kiwi  `key: kiwi`  ·  **Female**
Netrunner. Lean, signature red-and-black visor/mask over the upper face, long
dark coat, neck-port cables. Flat, secretive. Keeps the BD streams untraceable.

### Finn Gerstatt  `key: finn`  ·  **Male**  (STORY-CRITICAL — chip vendor)
Ripperdoc. Wiry middle-aged man, surgical apron over scrubs, a magnifier-optic
over one eye, latex gloves. Dry, clinical, darkly funny. Sells/installs the BD
chips in Rebecca's arc.

### Kit  `key: kit`  ·  **Female**
Street-kid runner. Small scrappy teen, oversized hoodie, cargo shorts, AR visor
on forehead. Quick, slangy hustler.

### Gia  `key: gia`  ·  **Female**
Bartender at the merc club. Athletic dark-skinned, shaved sides + top-braid, tank
+ suspenders, tattoos + chrome. Warm, wry, well-informed.

### Thorn  `key: thorn`  ·  **Male**
Muscle / bouncer. Huge, heavily chromed, bald with barcode tattoo, armored vest,
cyber-legs. Terse, often just "...".

---

## NEW CHARACTERS (dealer + fans)

### Vurt  `key: vurt`  ·  **Male** — hobo drug/chip dealer
Skinny, hunched, grimy homeless dealer. Greasy stringy hair, patchy stubble,
sunken twitchy eyes, rotten teeth. Layers of filthy tattered coats, fingerless
gloves, mismatched shoes, a cheap flickering cyber-eye. Reeks; always glancing
over his shoulder. Sells chrome, chips, and worse out of his coat lining.
**Voice:** Twitchy, paranoid, fast-talking, wheedling.

### Bubba  `key: bubba`  ·  **Male** — Rebecca's #1 fan
Very large heavyset man. Round sweaty face, patchy beard, greasy hair, thick
glasses. Stained Rebecca fan-shirt over his belly, cargo shorts, a lanyard of BD
chips, merch. Star-struck obsessive grin, always clutching a phone streaming her.
Wholesome but unsettlingly intense superfan.
**Voice:** Breathless, gushing, over-familiar.

### Marcus  `key: marcus`  ·  **Male** — gym-bro fan
Tall, very muscular Black man, gym-bro build. Fresh fade, big confident grin,
gold chain. Tight neon tank showing huge arms, joggers, gym gloves, protein
shaker, subtle arm chrome. Hyped, flexing, loyal Rebecca fan.
**Voice:** Loud, friendly, hype-man energy.

---

## ADDED NAMED CAST

### Gloria Martinez  `key: gloria`  ·  **Female**
Hardworking mother / civilian. Tired but warm middle-aged Latina, dark hair tied
back, worn medtech jacket/coveralls. Wary, protective, decent.
**Voice:** Weary, kind, firm when her family's at stake.

### Dorio  `key: dorio`  ·  **Female**
Merc crew leader. Tall, powerfully built, short blonde undercut, hard handsome
face, heavy combat jacket, big cyber-arms. Commanding, loyal to her crew.
**Voice:** Blunt, authoritative, soldier's cadence.

### Meredith Stout  `key: mere`  ·  **Female**
Militech corpo exec. Red bob, severe makeup, sharp tailored suit, cold smirk.
Transactional and dangerous — deals in leverage, not favors.
**Voice:** Clipped, cutting, corporate menace.

### Judy Alvarez  `key: judy`  ·  **Female**
Braindance editor/tech. Teal-and-magenta undercut, tattoos, septum ring, crop
top + tech-vest. Talented, passionate, prickly. A natural ally for BD work.
**Voice:** Warm but sharp, technical, swears easily.

### Panam Palmer  `key: panam`  ·  **Female**
Nomad. Athletic, long dark hair, fur-collared desert jacket, scarf, fingerless
gloves. Fierce, independent, fiercely loyal once you earn it.
**Voice:** Hot-headed, direct, big-hearted.

### Evelyn Parker  `key: evelyn`  ·  **Female**
Doll / BD madam. Elegant, sleek dark bob with bangs, smoky makeup, sophisticated
dark dress with subtle chrome. Calculating, ambitious, alluring.
**Voice:** Smooth, poised, always angling for the bigger play.

---

## NEW WORLD LOCATIONS (mockup sketches)

Rough blueprint-style drafts in `game/images/bg_mockup/`. Replace with real art at
1920×1080. Use with `scene bg_mk <key>`.

| key | Location | Vibe / use |
|-----|----------|------------|
| market | Night Market | Kabuki bazaar, crowded street stalls, lanterns |
| mercbar | The Afterlife | Legendary merc bar, booths + neon, bottle wall |
| studio | BD Studio | Pro braindance shoot stage, lights + camera rig |
| ripperdoc | Ripperdoc Clinic | Surgery chair, overhead arm, chrome installs |
| rooftop | Rooftop Overlook | City skyline, railing, night date spot |
| atrium | Megabuilding Atrium | Vertical slum, stacked balconies, elevator shaft |
| alley | Back Alley | Grimy, neon, dumpsters, "forbidden" shoots |
| corpo | Corpo Office | Skyline window, boardroom table, studio HQ |
| club | Club Floor | Dancefloor grid, DJ booth, light beams |
| noodle | Noodle Bar | Turbo's-style diner, counter + stools, menu board |

---

## PREVIEW THEM IN-GAME
There's a showcase label in `npcs.rpy`. Open the console (Shift+O) and run:
`jump npc_showcase`
It walks every NPC across the mockup locations so you can see sizing in context.

## REGENERATING
- Characters/roster: edit `npc_roster.py`, then run `make_npc_sprites.py`.
- Mockup backgrounds: edit/run `make_mockup_bgs.py`.
