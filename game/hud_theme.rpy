## BRAINDANCER MANAGER — HUD theme
## Reusable boxed text-buttons + quest-log panels in the cyberpunk style.
## ---------------------------------------------------------------------------

init offset = -1

## ---- Frame helpers ---------------------------------------------------------
## 9-slice the generated HUD art. Border sizes match the px borders baked in.
define hud.panel_yellow = Frame("gui/hud/panel_yellow.png", 40, 40, 40, 40)
define hud.panel_cyan   = Frame("gui/hud/panel_cyan.png", 40, 40, 40, 40)
define hud.panel_red    = Frame("gui/hud/panel_red.png", 40, 40, 40, 40)

define hud.btn_idle     = Frame("gui/hud/btn_idle.png", 24, 16, 24, 16)
define hud.btn_hover    = Frame("gui/hud/btn_hover.png", 24, 16, 24, 16)
define hud.btn_selected = Frame("gui/hud/btn_selected.png", 24, 16, 24, 16)


## ---- Boxed text-button -----------------------------------------------------
## This is the "text inside a HUD box" button you asked for, replacing
## bare text buttons. Use style_prefix "hudbtn" or the hudbutton() helper.
style hudbtn_button:
    background hud.btn_idle
    hover_background hud.btn_hover
    selected_background hud.btn_selected
    insensitive_background hud.btn_idle
    padding (44, 18, 44, 18)
    xminimum 280
    yalign 0.5

style hudbtn_button_text:
    font gui.text_font
    size 30
    color gui.hud_yellow
    hover_color "#ffffff"
    selected_color "#ffffff"
    insensitive_color "#555555"
    xalign 0.0
    outlines [(1, "#000000aa", 0, 0)]


## Compact variant for list-heavy menus (date questions etc.) — less padding so
## rows of choices stay tight and don't overflow the panel.
style qbtn_button is hudbtn_button:
    padding (24, 10, 28, 10)
    xminimum 0

style qbtn_button_text is hudbtn_button_text:
    size 22


## A convenience screen: a boxed button with text + optional right-side value.
## Usage:  use hud_button("PIC SHOOT", action, sub="3 left")
screen hud_button(label, act, sub=None, xsize=420, sensitive=True):
    button:
        style "hudbtn_button"
        action act
        sensitive sensitive
        xsize xsize
        hbox:
            spacing 12
            text label style "hudbtn_button_text"
            if sub is not None:
                text "[sub]":
                    style "hudbtn_button_text"
                    color gui.hud_cyan
                    size 24
                    xalign 1.0
                    yalign 0.5


## ---- Quest-log panel (checkbox list) ---------------------------------------
## ---- HUD LAYOUT GRID -------------------------------------------------------
## Cyberpunk-2077-style stacked panels. The right edge of the screen is a single
## column; panels stack top-to-bottom inside it so they never overlap. Tune
## these in one place and every panel follows.
define RCOL_X = 1540          # left edge of the right-hand HUD column
define RCOL_W = 380           # width of every right-column panel
define RCOL_TOP = 56          # top margin where the column starts
define QUESTLOG_H = 300       # fixed height reserved for the quest log
define RCOL_GAP = 12          # vertical gap between stacked panels
## Chat starts right below the quest-log block.
define CHAT_Y = 56 + 300 + 12 # RCOL_TOP + QUESTLOG_H + RCOL_GAP = 368


## ---- Quest-log panel (checkbox list) ---------------------------------------
## Mirrors the HUD quest panel. Completed quests stay visible, checked off.
## Can be minimized to a small button via the [-] toggle (quest_log_open).
screen quest_log():
    zorder 90

    if quests_visible and current_quests:

        ## --- MINIMIZED: just a compact button that re-opens the log ---------
        if not quest_log_open:
            button:
                xpos RCOL_X
                ypos RCOL_TOP
                xsize RCOL_W
                background hud.btn_idle
                hover_background hud.btn_hover
                padding (18, 12, 18, 12)
                action SetVariable("quest_log_open", True)
                hbox:
                    spacing 10
                    add "gui/hud/quest_tick_cyan.png" zoom 0.5 yalign 0.5
                    text "QUEST LOG":
                        color gui.hud_yellow
                        size 20
                        font gui.text_font
                        yalign 0.5
                    ## count of open objectives
                    $ _open_n = len([q for q in current_quests if not q["done"]])
                    text ("[%d]" % _open_n):
                        color gui.hud_cyan
                        size 20
                        font gui.text_font
                        yalign 0.5
                        xalign 1.0

        ## --- EXPANDED: the full panel --------------------------------------
        else:
            frame:
                background hud.panel_yellow
                xpos RCOL_X
                ypos RCOL_TOP
                xsize RCOL_W
                ysize QUESTLOG_H
                padding (22, 18, 22, 18)

                vbox:
                    spacing 10

                    ## Header row: title + minimize button
                    hbox:
                        text "QUEST LOG":
                            color gui.hud_yellow
                            size 21
                            font gui.text_font
                            outlines [(1, "#000", 0, 0)]
                            yalign 0.5
                        ## minimize button (pushes to the right edge)
                        textbutton "_":
                            xalign 1.0
                            yalign 0.0
                            background hud.btn_idle
                            hover_background hud.btn_hover
                            padding (16, 2, 16, 8)
                            text_color gui.hud_cyan
                            text_hover_color "#ffffff"
                            text_size 24
                            action SetVariable("quest_log_open", False)

                    ## Scrollable list area (explicit size so text lays out + wraps).
                    viewport:
                        xsize 336
                        ysize 200
                        scrollbars "vertical"
                        mousewheel True
                        vbox:
                            xsize 310
                            spacing 10

                            for q in current_quests:
                                hbox:
                                    spacing 10
                                    ## tick: filled when done, hollow when open
                                    if q["done"]:
                                        add "gui/hud/quest_tick_yellow.png" zoom 0.5 yalign 0.0
                                    else:
                                        add "gui/hud/quest_tick_cyan.png" zoom 0.5 yalign 0.0
                                    vbox:
                                        spacing 1
                                        xsize 270
                                        text q["title"]:
                                            color ("#888888" if q["done"] else (gui.hud_red if q["urgent"] else gui.hud_yellow))
                                            size 19
                                            font gui.text_font
                                            strikethrough q["done"]
                                        text q["desc"]:
                                            color ("#666666" if q["done"] else gui.hud_cyan)
                                            size 16
                                            font gui.text_font
                                            strikethrough q["done"]


## ---- Top-left status HUD ---------------------------------------------------
## Player energy/eddies + day/time, styled like the HUD health bar corner.
screen status_hud():
    zorder 90

    if quests_visible:
        frame:
            background None
            xpos 40
            ypos 36

            vbox:
                spacing 8

                ## Day + time block
                frame:
                    background hud.panel_cyan
                    padding (28, 14, 36, 14)
                    hbox:
                        spacing 16
                        text "DAY [day]":
                            color gui.hud_cyan
                            size 26
                            font gui.text_font
                        text time_name.upper():
                            color gui.hud_yellow
                            size 26
                            font gui.text_font

                ## Eddies + energy
                hbox:
                    spacing 8
                    frame:
                        background hud.panel_yellow
                        padding (24, 10, 30, 10)
                        text "€ [eddies]":
                            color gui.hud_yellow
                            size 24
                            font gui.text_font
                    frame:
                        background hud.panel_cyan
                        padding (24, 10, 30, 10)
                        text "PWR [energy]":
                            color gui.hud_cyan
                            size 24
                            font gui.text_font

                ## Neural-link (implant HUD) opener
                textbutton ">> NEURAL LINK":
                    style "hudbtn_button"
                    xsize 260
                    action Show("neural_hud")
                    text_color gui.hud_cyan


## Register both as overlay screens so they ride on top in-game.
init python:
    config.overlay_screens.append("quest_log")
    config.overlay_screens.append("status_hud")


## ===========================================================================
## CYBERPUNK PHONE MESSAGE  — incoming-message popup (CP2077-style).
## Instead of routing texts through the dialogue box, show a holo-message card
## centered on screen: sender portrait + name + message, with a DISMISS button.
##
## Usage from the story:   call txt("Rebecca", "New day, new thirst traps.")
## Optional mood:          call txt("Lucy", "Come by mine.", "shy")
## ===========================================================================

## Map a sender name -> (portrait image tag, accent color).
init python:
    PHONE_SENDERS = {
        "Rebecca": ("rebface",  "#36e0d8"),
        "Lucy":    ("lucyface", "#c98fff"),
        "Dorio":   ("dorioface","#c87f5b"),
        "David":   ("daveface", "#f5d020"),
        "Finn":    (None,       "#8fd6c0"),
        "Unknown": (None,       "#ff3b3b"),
    }

screen phone_message(sender, body, mood="happy"):
    modal True
    zorder 220
    style_prefix "phone"

    ## dim the world a touch behind the card
    add Solid("#00000088")

    python:
        _pinfo = PHONE_SENDERS.get(sender, (None, "#ff3b3b"))
        _ptag, _accent = _pinfo

    ## --- The holo message card, centered ---------------------------------
    frame:
        background hud.panel_cyan
        xalign 0.5
        yalign 0.42
        xsize 940
        padding (0, 0, 0, 0)

        hbox:
            spacing 0

            ## Left: portrait plate
            frame:
                background Solid("#0a1418")
                xsize 300
                ysize 300
                if _ptag:
                    add (_ptag + " " + mood):
                        fit "contain"
                        xalign 0.5
                        yalign 1.0
                else:
                    ## no portrait — show a generic comm glyph
                    text "✉":
                        xalign 0.5
                        yalign 0.5
                        size 120
                        color _accent

            ## Right: header + message
            vbox:
                xsize 640
                ysize 300
                spacing 0

                ## header bar: INCOMING MESSAGE + sender
                frame:
                    background Solid(_accent)
                    xfill True
                    padding (28, 12, 28, 12)
                    hbox:
                        text "▮ INCOMING MESSAGE":
                            color "#0a0d0f"
                            size 20
                            font gui.text_font
                            yalign 0.5
                        text sender.upper():
                            color "#0a0d0f"
                            size 22
                            font gui.text_font
                            xalign 1.0
                            yalign 0.5

                ## body
                frame:
                    background None
                    xfill True
                    yfill True
                    padding (32, 26, 32, 20)
                    vbox:
                        spacing 16
                        text body:
                            color "#eafcfb"
                            size 26
                            font gui.text_font
                        null height 4
                        textbutton "▸ DISMISS":
                            style "hudbtn_button"
                            xalign 1.0
                            text_color _accent
                            text_size 22
                            action Return(True)

    ## click anywhere / press enter to dismiss too
    key "dismiss" action Return(True)


style phone_frame is empty

## Story helper: show a phone text as a CP2077-style popup, parsing "Name: msg"
## or taking explicit (sender, body). Returns when the player dismisses it.
label txt(sender, body=None, mood="happy"):
    python:
        ## allow `call txt("Rebecca: hello")` single-string form too
        if body is None and ":" in sender:
            _s, _b = sender.split(":", 1)
            sender, body = _s.strip(), _b.strip()
        ## play an SMS blip if the asset exists
        if renpy.loadable("audio/sms.ogg"):
            renpy.play("audio/sms.ogg", channel="sound")
    call screen phone_message(sender, body, mood)
    return
