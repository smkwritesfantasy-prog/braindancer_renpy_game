## BRAINDANCER MANAGER — Night City Map (v4: real detailed map, draggable)
## Uses the big hand-drawn 3D city image in a draggable viewport. Location
## pins sit at landmark coordinates; Rebecca uses her custom face icon.
## ---------------------------------------------------------------------------

init offset = -1

## ---- Map + pin images ------------------------------------------------------
image map_full = "images/map/nightcity_full.png"

image pin_rebecca_idle = "images/map/pin_rebecca_idle.png"
image pin_rebecca_hover = "images/map/pin_rebecca_hover.png"
image pin_home_idle = "images/map/pin_home_idle.png"
image pin_home_hover = "images/map/pin_home_hover.png"
image pin_lucy_idle = "images/map/pin_lucy_idle.png"
image pin_lucy_hover = "images/map/pin_lucy_hover.png"
image pin_afterlife_idle = "images/map/pin_afterlife_idle.png"
image pin_afterlife_hover = "images/map/pin_afterlife_hover.png"
image pin_clinic_idle = "images/map/pin_clinic_idle.png"
image pin_clinic_hover = "images/map/pin_clinic_hover.png"
image pin_market_idle = "images/map/pin_market_idle.png"
image pin_market_hover = "images/map/pin_market_hover.png"
image pin_gym_idle = "images/map/pin_gym_idle.png"
image pin_gym_hover = "images/map/pin_gym_hover.png"


## ---- Map display config ----------------------------------------------------
## The source image is 6688x3764. We show it at MAP_ZOOM inside a draggable
## viewport so the player can pan around the detailed city.
define MAP_ZOOM = 0.42      # 6688*0.42 ~= 2809 wide; bigger than 1920 -> scrolls
define MAP_W = 6688
define MAP_H = 3764


## ===========================================================================
## LOCATION DATA  — coordinates are in SOURCE-IMAGE pixels (0..6688, 0..3764).
## They get multiplied by MAP_ZOOM for placement inside the scaled viewport.
## ===========================================================================
init python:
    NC_LOCS = [
        # key,       label,                      src_x, src_y, gate,                 travel, pin
        {"key": "rebecca", "label": "REBECCA'S APARTMENT — Kabuki", "x": 4600, "y": 2050, "gate": "map_reb_available", "travel": True,  "pin": "rebecca"},
        {"key": "home",    "label": "MEGABUILDING H10 — Home",      "x": 1150, "y": 2050, "gate": None,                "travel": True,  "pin": "home"},
        {"key": "lucy",    "label": "MEGABUILDING H8 — Lucy's Apt", "x": 2850, "y": 950,  "gate": "lucy_unlocked",     "travel": True,  "pin": "lucy"},
        {"key": "afterlife","label": "AFTERLIFE — Merc Bar",        "x": 2350, "y": 1850, "gate": None,                "travel": False, "pin": "afterlife", "blurb": "Rogue's legendary merc bar."},
        {"key": "clinic",  "label": "RIPPERDOC — Finn",         "x": 5050, "y": 2550, "gate": None,                "travel": False, "pin": "clinic",   "blurb": "Finn installs chrome + BD chips."},
        {"key": "market",  "label": "NIGHT MARKET — Docks",          "x": 800,  "y": 2750, "gate": None,                "travel": False, "pin": "market",   "blurb": "Black-market bazaar by the docks."},
        {"key": "gym",     "label": "CREW GYM — Dorio's",            "x": 3650, "y": 2850, "gate": None,                "travel": True,  "pin": "gym",      "blurb": "Dorio trains the crew here. Drop in."},
    ]


## ===========================================================================
## CITY MAP SCREEN — draggable viewport over the full city
## ===========================================================================
screen city_map_screen():
    add Solid("#05070c")

    ## --- Draggable map viewport ------------------------------------------
    viewport id "mapvp":
        draggable True
        mousewheel False
        edgescroll (300, 800)
        xinitial 0.5
        yinitial 0.5

        fixed:
            xysize (int(MAP_W*MAP_ZOOM), int(MAP_H*MAP_ZOOM))

            ## the map image, scaled
            add "map_full" zoom MAP_ZOOM

            ## location pins (positioned in scaled coords)
            for loc in NC_LOCS:
                if loc["gate"] is None or getattr(store, loc["gate"], False):
                    use nc_pin(loc)

    ## --- Title plate (fixed over the viewport) ---------------------------
    frame:
        background hud.panel_cyan
        xpos 50
        ypos 36
        padding (30, 14, 40, 14)
        vbox:
            text "NIGHT CITY":
                color gui.hud_cyan
                size 34
                font gui.text_font
            text "DRAG TO EXPLORE  ·  CLICK A PIN":
                color gui.hud_yellow
                size 18
                font gui.text_font

    ## --- Close button -----------------------------------------------------
    frame:
        background None
        xpos 50
        yalign 0.94
        textbutton "CLOSE MAP":
            style "hudbtn_button"
            action Return("home_back")

    ## --- Hover label readout (bottom center) ------------------------------
    $ _tt = GetTooltip()
    if _tt:
        frame:
            background hud.panel_red
            yalign 0.9
            xalign 0.5
            padding (28, 12, 32, 12)
            text _tt:
                color "#ffffff"
                size 24
                font gui.text_font


## ---- One map pin (imagebutton, idle/hover) ------------------------------
## Anchored at its center so it sits exactly on the map coordinate, and so
## idle/hover (same canvas size) never shift.
screen nc_pin(loc):
    $ _idle = "pin_" + loc["pin"] + "_idle"
    $ _hover = "pin_" + loc["pin"] + "_hover"
    $ _px = int(loc["x"] * MAP_ZOOM)
    $ _py = int(loc["y"] * MAP_ZOOM)

    imagebutton:
        xpos _px
        ypos _py
        anchor (0.5, 0.5)
        focus_mask True
        idle _idle
        hover _hover
        tooltip loc["label"] + ("  —  " + loc["blurb"] if ("blurb" in loc) else "")
        if loc["travel"]:
            action Return(loc["key"])
        else:
            action NullAction()
