## BRAINDANCER MANAGER — NEURAL HUD (cyberware implant interface)
## Not a phone — a holographic overlay projected in the MC's vision (BD POV).
## Tabs: QUESTS (ongoing/completed) and DOSSIER (character stats + corruption).
## ---------------------------------------------------------------------------

init offset = -1

## ---- Implant FX image defs -------------------------------------------------
image hud_scanlines = "images/hud_implant/scanlines.png"
image hud_frame = "images/hud_implant/frame_brackets.png"
image hud_sweep = "images/hud_implant/scan_sweep.png"


## ---- Boot / scan animations ------------------------------------------------
transform implant_boot:
    alpha 0.0 zoom 1.02
    easein 0.18 alpha 1.0 zoom 1.0

transform scan_sweep_anim:
    ypos -20 alpha 0.0
    linear 0.1 alpha 0.8
    linear 0.7 ypos 1080
    linear 0.1 alpha 0.0
    repeat

transform scanline_flicker:
    alpha 0.5
    block:
        ease 2.0 alpha 0.35
        ease 2.0 alpha 0.55
        repeat


## ---- State -----------------------------------------------------------------
default neural_tab = "quests"     # "quests" / "dossier"
default _dossier_sel = 0          # which character profile is open


## ===========================================================================
## STAT BAR — a 0..10 attribute rendered as segmented cyber bar.
## ===========================================================================
screen stat_row(name, value, maxv=10, col="#36e0d8"):
    hbox:
        spacing 16
        text name:
            color "#bfe9e6"
            size 22
            font gui.text_font
            xsize 220
            yalign 0.5
        ## segmented bar
        hbox:
            spacing 4
            yalign 0.5
            for i in range(maxv):
                frame:
                    xsize 26
                    ysize 22
                    background (col if i < value else "#1b2a32")
        text "[value]/[maxv]":
            color col
            size 20
            xsize 80
            xalign 1.0
            yalign 0.5


## ===========================================================================
## CORRUPTION BAR — red gradient, 0..100. Higher = more corrupt.
## ===========================================================================
screen corruption_bar(value):
    vbox:
        spacing 6
        hbox:
            text "CORRUPTION":
                color "#ff5b6e"
                size 22
                font gui.text_font
            text " [value]%":
                color "#ff5b6e"
                size 22
                xalign 1.0
        ## bar track
        frame:
            xsize 560
            ysize 26
            background "#220a10"
            bar:
                value value
                range 100
                xsize 556
                ysize 22
                left_bar Frame("gui/hud/bar_fill_red.png", 4, 0)
                right_bar Frame("gui/hud/btn_idle.png", 4, 0)
        text ("STATE: " + ("PREDATORY" if value >= 66 else ("SLIPPING" if value >= 33 else "STABLE"))):
            color ("#ff5b6e" if value >= 66 else ("#f5d020" if value >= 33 else "#36e0d8"))
            size 18


## ===========================================================================
## NEURAL HUD — main implant overlay
## ===========================================================================
screen neural_hud():
    modal True
    zorder 250

    ## Dim the world behind the overlay (BD pauses).
    add Solid("#02060aE0")

    ## Implant frame + scanlines + sweep
    add "hud_scanlines" at scanline_flicker
    add "hud_frame"
    add "hud_sweep" at scan_sweep_anim

    frame at implant_boot:
        background hud.panel_cyan
        xalign 0.5
        yalign 0.5
        xsize 1400
        ysize 860
        padding (50, 40, 50, 40)

        vbox:
            spacing 20

            ## --- Header / neural-link title ---------------------------------
            hbox:
                spacing 20
                text ">> NEURAL LINK":
                    color gui.hud_cyan
                    size 34
                    font gui.text_font
                text "// CORTEX OS v2.1":
                    color gui.hud_yellow
                    size 22
                    yalign 1.0
                text "[mc_name] @ NIGHT CITY":
                    color "#7fb8b3"
                    size 22
                    yalign 1.0
                    xalign 1.0

            ## --- Tab strip --------------------------------------------------
            hbox:
                spacing 12
                textbutton "QUESTS":
                    style "hudbtn_button"
                    action SetVariable("neural_tab", "quests")
                    text_color (gui.hud_cyan if neural_tab == "quests" else gui.hud_yellow)
                textbutton "DOSSIER":
                    style "hudbtn_button"
                    action SetVariable("neural_tab", "dossier")
                    text_color (gui.hud_cyan if neural_tab == "dossier" else gui.hud_yellow)
                textbutton "BACKPACK":
                    style "hudbtn_button"
                    action SetVariable("neural_tab", "inventory")
                    text_color (gui.hud_cyan if neural_tab == "inventory" else gui.hud_yellow)
                ## close
                textbutton "DISCONNECT":
                    style "hudbtn_button"
                    xalign 1.0
                    action Hide("neural_hud")

            ## divider
            add Solid("#1f3b40") xysize (1300, 2)

            ## --- Tab body ---------------------------------------------------
            if neural_tab == "quests":
                use neural_quests
            elif neural_tab == "inventory":
                use neural_inventory
            else:
                use neural_dossier


## ---- QUESTS TAB: ongoing + completed ---------------------------------------
screen neural_quests():
    hbox:
        spacing 40

        ## ONGOING
        vbox:
            spacing 14
            xsize 640
            text ">> ONGOING":
                color gui.hud_yellow
                size 26
                font gui.text_font
            $ _ongoing = [q for q in current_quests if not q["done"]]
            if _ongoing:
                for q in _ongoing:
                    frame:
                        background hud.btn_idle
                        xfill True
                        padding (20, 12, 20, 12)
                        vbox:
                            spacing 2
                            text (u"\u25CB " + q["title"]):
                                color (gui.hud_red if q["urgent"] else gui.hud_yellow)
                                size 22
                            text q["desc"]:
                                color "#9fd6d0"
                                size 18
            else:
                text "No active objectives.":
                    color "#6f8e8a"
                    size 20

        ## COMPLETED
        vbox:
            spacing 14
            xsize 600
            text ">> COMPLETED":
                color "#7fb8b3"
                size 26
                font gui.text_font
            $ _done = [q for q in current_quests if q["done"]]
            if _done:
                for q in _done:
                    hbox:
                        spacing 10
                        text u"\u25C9":
                            color gui.hud_cyan
                            size 20
                        text q["title"]:
                            color "#6f8e8a"
                            size 20
                            strikethrough True
            else:
                text "Nothing logged yet.":
                    color "#6f8e8a"
                    size 20


## ---- DOSSIER TAB: character stats + corruption -----------------------------
screen neural_dossier():
    python:
        profiles = char_profiles()
        sel = min(_dossier_sel, len(profiles) - 1)
        prof = profiles[sel]

    hbox:
        spacing 30

        ## left: character selector
        vbox:
            spacing 10
            xsize 320
            text ">> SUBJECTS":
                color gui.hud_yellow
                size 24
                font gui.text_font
            for idx, p in enumerate(profiles):
                textbutton ((p["name"]) + ("  (LOCKED)" if p.get("locked") else "")):
                    style "hudbtn_button"
                    xsize 300
                    action SetVariable("_dossier_sel", idx)
                    text_color (gui.hud_cyan if idx == sel else gui.hud_yellow)
                    sensitive (not p.get("locked"))

        ## right: profile panel
        vbox:
            spacing 14
            xsize 950

            if prof.get("locked"):
                text "// SUBJECT DATA ENCRYPTED":
                    color "#6f8e8a"
                    size 26
                text "Unlock this client to view their dossier.":
                    color "#6f8e8a"
                    size 20
            else:
                ## name + role
                text prof["name"]:
                    color gui.hud_cyan
                    size 38
                    font gui.text_font
                text prof["role"]:
                    color gui.hud_yellow
                    size 22
                text prof["extra"]:
                    color "#9fd6d0"
                    size 20

                add Solid("#1f3b40") xysize (900, 2)

                ## bio
                text prof["bio"]:
                    color "#bfe9e6"
                    size 19
                    xsize 920

                ## stats grid
                hbox:
                    spacing 50
                    vbox:
                        spacing 8
                        for sname in ["BODY", "REFLEXES", "INTELLIGENCE"]:
                            use stat_row(sname, prof["stats"][sname])
                    vbox:
                        spacing 8
                        for sname in ["TECHNICAL", "COOL", "EMPATHY"]:
                            use stat_row(sname, prof["stats"][sname])

                add Solid("#1f3b40") xysize (900, 2)

                ## corruption
                use corruption_bar(prof["corruption"])

                ## --- Rebecca chip controls (only on her dossier) -----------
                if prof["key"] == "rebecca" and reb_chip_implanted and reb_chip_hacked:
                    hbox:
                        spacing 16
                        textbutton ("CHIP OVERRIDE: ON" if reb_chip_active else "CHIP OVERRIDE: OFF"):
                            style "hudbtn_button"
                            action Function(toggle_rebecca_chip)
                            text_color (gui.hud_red if reb_chip_active else gui.hud_cyan)
                        text ("Subject compliance ELEVATED." if reb_chip_active else "Subject behaving naturally."):
                            color ("#ff5b6e" if reb_chip_active else "#9fd6d0")
                            size 18
                            yalign 0.5


## ===========================================================================
## OPEN THE HUD — call from a quick button or story.
## ===========================================================================
label open_neural_hud:
    $ renpy.call_screen("neural_hud")
    return
