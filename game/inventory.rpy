## BRAINDANCER MANAGER — Inventory (Cyberpunk-style backpack grid)
## Rarity-tiered items, icons, tooltips. Lives as a tab in the NEURAL HUD.
## ---------------------------------------------------------------------------

init offset = -1

## ---- Rarity colors (CP2077 tiers) ------------------------------------------
define RARITY_COL = {
    "common":    "#969ca0",
    "uncommon":  "#5ac86e",
    "rare":      "#4696f0",
    "epic":      "#aa5ae6",
    "legendary": "#f5aa28",
    "iconic":    "#e63c46",
}


## ---- Slot frame image defs -------------------------------------------------
image inv_slot_empty = "images/inventory/slot_empty.png"
image inv_slot_common = "images/inventory/slot_common.png"
image inv_slot_uncommon = "images/inventory/slot_uncommon.png"
image inv_slot_rare = "images/inventory/slot_rare.png"
image inv_slot_epic = "images/inventory/slot_epic.png"
image inv_slot_legendary = "images/inventory/slot_legendary.png"
image inv_slot_iconic = "images/inventory/slot_iconic.png"


## ===========================================================================
## ITEM DATABASE — static definitions. Inventory holds keys + counts.
## ===========================================================================
init python:
    ITEM_DB = {
        "bd_chip_clean": {
            "name": "BD Chip (Clean)",
            "rarity": "rare",
            "type": "Cyberware",
            "icon": "images/inventory/item_bd_chip_clean.png",
            "desc": "A surgical-grade braindance recording chip. Untampered. "
                    "Records and broadcasts the wearer's point of view.",
            "value": 300,
        },
        "bd_chip_hacked": {
            "name": "BD Chip (Compromised)",
            "rarity": "iconic",
            "type": "Cyberware  // ILLEGAL",
            "icon": "images/inventory/item_bd_chip_hacked.png",
            "desc": "A BD chip with a hidden compliance subroutine. The wearer "
                    "becomes... agreeable. You can toggle it from the DOSSIER. "
                    "If anyone ever scanned this, you'd be finished.",
            "value": 0,
        },
        "eddies_stack": {
            "name": "Eurodollars",
            "rarity": "legendary",
            "type": "Currency",
            "icon": "images/inventory/item_eddies_stack.png",
            "desc": "Cold, hard eddies. Night City's only real language.",
            "value": 1,
        },
        "maxdoc_stim": {
            "name": "MaxDoc Stim",
            "rarity": "uncommon",
            "type": "Consumable",
            "icon": "images/inventory/item_maxdoc_stim.png",
            "desc": "An emergency stimulant injector. Restores energy in a pinch.",
            "value": 80,
        },
        "chip_cam": {
            "name": "Chip-Cam Rig",
            "rarity": "rare",
            "type": "Gear",
            "icon": "images/inventory/item_chip_cam.png",
            "desc": "Your braindance capture rig. The tool of the trade. "
                    "Records the shoots you direct.",
            "value": 450,
        },
        "data_shard": {
            "name": "Encrypted Shard",
            "rarity": "epic",
            "type": "Quest",
            "icon": "images/inventory/item_data_shard.png",
            "desc": "A locked data shard. Contents unknown. Someone wants this badly.",
            "value": 0,
        },
        "nico_drink": {
            "name": "NiCola",
            "rarity": "common",
            "type": "Consumable",
            "icon": "images/inventory/item_nico_drink.png",
            "desc": "Fizzy, radioactive-green, weirdly addictive. Minor pick-me-up.",
            "value": 10,
        },
        "reb_pistol": {
            "name": "Rebecca's Spare Heat",
            "rarity": "iconic",
            "type": "Weapon",
            "icon": "images/inventory/item_reb_pistol.png",
            "desc": "Rebecca shoved this into your hands 'just in case.' It's heavier "
                    "than it looks, and so is what it means that she trusts you with it.",
            "value": 600,
        },
        "jacket": {
            "name": "Worn Bomber Jacket",
            "rarity": "uncommon",
            "type": "Clothing",
            "icon": "images/inventory/item_jacket.png",
            "desc": "Your only decent jacket. Smells faintly of synth-coffee and regret.",
            "value": 60,
        },
        "apt_keycard": {
            "name": "Apartment Keycard",
            "rarity": "common",
            "type": "Key",
            "icon": "images/inventory/item_apt_keycard.png",
            "desc": "Gets you into your coffin of an apartment. Megabuilding H10.",
            "value": 0,
        },
    }


## ===========================================================================
## INVENTORY STATE  — dict of item_key -> count.
## ===========================================================================
default inventory = {
    "chip_cam": 1,
    "jacket": 1,
    "apt_keycard": 1,
    "nico_drink": 2,
}

init python:
    def inv_add(key, n=1):
        inventory[key] = inventory.get(key, 0) + n

    def inv_remove(key, n=1):
        if key in inventory:
            inventory[key] = max(0, inventory[key] - n)
            if inventory[key] == 0:
                del inventory[key]

    def inv_has(key):
        return inventory.get(key, 0) > 0

    def inv_count(key):
        return inventory.get(key, 0)


## ===========================================================================
## INVENTORY (BACKPACK) SCREEN — grid of slots, selectable, with tooltip panel.
## Used as the third tab inside the neural HUD.
## ===========================================================================
default _inv_sel = None    # currently selected item key

screen neural_inventory():
    python:
        keys = list(inventory.keys())

    hbox:
        spacing 40

        ## --- Left: backpack grid -----------------------------------------
        vbox:
            spacing 14
            text ">> BACKPACK":
                color gui.hud_yellow
                size 26
                font gui.text_font

            grid 5 2:
                spacing 12
                ## render exactly 10 slots (fill empties)
                for i in range(10):
                    if i < len(keys):
                        $ k = keys[i]
                        $ it = ITEM_DB.get(k, {})
                        $ rar = it.get("rarity", "common")
                        button:
                            xysize (120, 120)
                            background None
                            action SetScreenVariable("_inv_sel", k)
                            add ("inv_slot_" + rar) zoom 0.75 align (0.5, 0.5)
                            add it.get("icon", "inv_slot_empty") zoom 0.72 align (0.5, 0.5)
                            ## count badge
                            if inventory[k] > 1:
                                text "x[inventory[k]]":
                                    color "#ffffff"
                                    size 18
                                    align (1.0, 1.0)
                                    outlines [(2, "#000", 0, 0)]
                    else:
                        frame:
                            xysize (120, 120)
                            background None
                            add "inv_slot_empty" zoom 0.75 align (0.5, 0.5)

        ## --- Right: detail / tooltip panel -------------------------------
        vbox:
            spacing 14
            xsize 620
            text ">> ITEM DATA":
                color gui.hud_yellow
                size 26
                font gui.text_font

            $ sel = _inv_sel if (_inv_sel in inventory) else (keys[0] if keys else None)

            if sel:
                $ it = ITEM_DB.get(sel, {})
                $ rar = it.get("rarity", "common")
                $ rcol = RARITY_COL.get(rar, "#969ca0")

                frame:
                    background hud.panel_yellow
                    xfill True
                    padding (30, 24, 30, 24)
                    vbox:
                        spacing 12
                        hbox:
                            spacing 18
                            add ("inv_slot_" + rar) zoom 0.7 yalign 0.0
                            add it.get("icon") zoom 0.68 yalign 0.0 xoffset -118
                            vbox:
                                spacing 4
                                text it.get("name", sel):
                                    color rcol
                                    size 30
                                    font gui.text_font
                                text (rar.upper() + "  ·  " + it.get("type", "")):
                                    color rcol
                                    size 18
                                if it.get("value", 0) > 0:
                                    text ("VALUE: " + str(it.get("value")) + "€"):
                                        color gui.hud_cyan
                                        size 18

                        add Solid("#1f3b40") xysize (540, 2)

                        text it.get("desc", ""):
                            color "#bfe9e6"
                            size 20
                            xsize 540

                        ## quick actions for consumables
                        if it.get("type") == "Consumable":
                            textbutton "USE":
                                style "hudbtn_button"
                                xsize 180
                                action Function(use_consumable, sel)
            else:
                text "Backpack empty.":
                    color "#6f8e8a"
                    size 22


init python:
    def use_consumable(key):
        ## Simple effects for the demo consumables.
        if key == "maxdoc_stim":
            store.energy = min(100, store.energy + 40)
            renpy.notify("MaxDoc used. +40 energy.")
        elif key == "nico_drink":
            store.energy = min(100, store.energy + 15)
            renpy.notify("NiCola down the hatch. +15 energy.")
        inv_remove(key, 1)
