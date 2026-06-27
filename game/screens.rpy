## BRAINDANCER MANAGER — core screens
## ---------------------------------------------------------------------------

init offset = -1

################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")

style frame:
    padding gui.frame_borders.padding
    background hud.panel_yellow


################################################################################
## Say screen
################################################################################

screen say(who, what):
    style_prefix "say"

    window:
        id "window"

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"

    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

    ## Dialogue portraits — drawn AFTER the textbox so they OVERLAY on top of it.
    ## Rebecca + Lucy speak from the LEFT (they're the on-screen NPCs).
    if reb_portrait and not renpy.variant("small"):
        add ("rebface " + reb_mood):
            xpos 50
            yalign 1.0
            yoffset 6
            zoom 0.62

    if lucy_portrait and not renpy.variant("small"):
        add ("lucyface " + lucy_mood):
            xpos 50
            yalign 1.0
            yoffset 6
            zoom 0.62

    if dorio_portrait and not renpy.variant("small"):
        add ("dorioface " + dorio_mood):
            xpos 50
            yalign 1.0
            yoffset 6
            zoom 0.62

    ## David ("You") — the MC. Shows on the LEFT, same spot as Rebecca/Lucy
    ## (only one face is ever visible at a time, so they never overlap).
    if dave_portrait and not renpy.variant("small"):
        add ("daveface " + dave_mood):
            xpos 50
            yalign 1.0
            yoffset 6
            zoom 0.62


style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue
style namebox is default
style namebox_label is say_label

style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background Frame("gui/hud/panel_yellow.png", 40, 40, 40, 40, tile=False)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    ypos gui.name_ypos
    background Frame("gui/hud/panel_cyan.png", 40, 20, 40, 20)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    color gui.hud_cyan
    xalign gui.name_xalign
    yalign 0.5
    outlines [(1, "#000", 0, 0)]

style say_dialogue:
    properties gui.text_properties("dialogue")
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos


################################################################################
## Input screen
################################################################################

screen input(prompt):
    style_prefix "input"

    window:
        vbox:
            xalign gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos
            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


################################################################################
## Choice screen — BOXED HUD BUTTONS (text inside a frame)
################################################################################

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action

define config.narrator_menu = True

style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 380
    yanchor 0.5
    spacing gui.choice_spacing

style choice_button is default:
    background hud.btn_idle
    hover_background hud.btn_hover
    selected_background hud.btn_selected
    padding (36, 12, 44, 12)
    xminimum gui.choice_button_width
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    font gui.choice_button_text_font
    size gui.choice_button_text_size
    color gui.hud_yellow
    hover_color "#ffffff"
    insensitive_color "#555555"
    xalign 0.0
    outlines [(1, "#000", 0, 0)]


################################################################################
## Quick Menu
################################################################################

screen quick_menu():
    zorder 100

    if quick_menu:
        frame:
            background None
            xalign 0.5
            yalign 1.0
            yoffset -6

            hbox:
                style_prefix "quick"
                spacing 6
                textbutton _("Back") action Rollback()
                textbutton _("History") action ShowMenu('history')
                textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
                textbutton _("Auto") action Preference("auto-forward", "toggle")
                textbutton _("Save") action ShowMenu('save')
                textbutton _("Menu") action ShowMenu()

init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_button is default:
    background hud.btn_idle
    hover_background hud.btn_hover
    padding (20, 8, 24, 8)

style quick_button_text is button_text:
    size 22
    color gui.hud_yellow
    hover_color gui.hud_cyan


################################################################################
## Navigation (menus)
################################################################################

screen navigation():
    vbox:
        style_prefix "navigation"
        xpos gui.navigation_xpos
        ## Main menu: buttons sit lower-left over the scrim. In-game game menu:
        ## keep them vertically centered as before.
        if main_menu:
            yalign 1.0
            yoffset -40
        else:
            yalign 0.5
        spacing gui.navigation_spacing

        if main_menu:
            textbutton _("Start") action Start()
        else:
            textbutton _("History") action ShowMenu("history")
            textbutton _("Save") action ShowMenu("save")

        textbutton _("Load") action ShowMenu("load")
        textbutton _("Preferences") action ShowMenu("preferences")

        if not main_menu:
            textbutton _("Main Menu") action MainMenu()

        textbutton _("About") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            textbutton _("Help") action ShowMenu("help")

        if renpy.variant("pc"):
            textbutton _("Quit") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    background hud.btn_idle
    hover_background hud.btn_hover
    padding (30, 12, 40, 12)
    xsize 320

style navigation_button_text:
    properties gui.button_text_properties("navigation_button")
    size 33
    color gui.hud_yellow
    hover_color gui.hud_cyan
    outlines [(1, "#000", 0, 0)]


################################################################################
## Main Menu
################################################################################

## Parallax layer images (back -> front).
image menu_layer_city  = "images/menu/menu_city.png"
image menu_layer_ring  = "images/menu/menu_ring.png"
image menu_layer_david = "images/menu/menu_david.png"
image menu_layer_girls = "images/menu/menu_girls.png"
## Title logo (BRAIN DANCER), transparent.
image main_menu_logo = "images/menu/menu_title.png"

screen main_menu():
    tag menu

    ## --- Auto-parallax background stack (back to front) ------------------
    add "menu_layer_city"  at menu_far
    add "menu_layer_ring"  at menu_ring
    add "menu_layer_david" at menu_mid
    add "menu_layer_girls" at menu_near

    ## Very light overall tint, plus a faint, smaller shade in the lower-left
    ## so the navigation buttons stay readable without hiding the splash art.
    add Solid("#00000022")
    add Solid("#0a0d1155") xysize (440, 340) xpos 0 yalign 1.0

    ## --- Title logo across the top (with a gentle float) -----------------
    if gui.show_name:
        add "main_menu_logo" at menu_logo_float

    use navigation

    ## Version, bottom-right corner.
    if gui.show_name:
        text "v[config.version]":
            style "main_menu_version"
            xalign 0.99
            yalign 0.99


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_vbox:
    xalign 1.0
    xoffset -40
    yalign 1.0
    yoffset -40

style main_menu_title:
    properties gui.text_properties("title")
    color gui.hud_yellow
    outlines [(2, "#000", 0, 0)]

style main_menu_version:
    properties gui.text_properties("version")
    color gui.hud_cyan
    outlines [(1, "#000", 0, 0)]


################################################################################
## Game Menu wrapper
################################################################################

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background
    add Solid("#000000c0")

    frame:
        style "game_menu_outer_frame"
        background None

        hbox:
            frame:
                style "game_menu_navigation_frame"
                background None

            frame:
                style "game_menu_content_frame"
                background None

                if scroll == "viewport":
                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True
                        side_yfill True
                        vbox:
                            spacing spacing
                            transclude
                elif scroll == "vpgrid":
                    vpgrid:
                        cols 1
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True
                        side_yfill True
                        transclude
                else:
                    transclude

    use navigation

    textbutton _("Return"):
        style "return_button"
        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_label is gui_label
style game_menu_label_text is gui_label_text
style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    top_padding 45
    bottom_padding 45
    left_padding 60
    right_padding 60

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size gui.title_text_size
    color gui.hud_yellow
    yalign 0.5
    outlines [(2, "#000", 0, 0)]

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


################################################################################
## Save / Load
################################################################################

screen save():
    tag menu
    use file_slots(_("Save"))

screen load():
    tag menu
    use file_slots(_("Load"))

screen file_slots(title):
    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):
        fixed:
            order_reverse True

            button:
                style "page_label"
                key_events True
                xalign 0.5
                action page_name_value.Toggle()
                input:
                    style "page_label_text"
                    value page_name_value

            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"
                xalign 0.5
                yalign 0.5
                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1
                    button:
                        action FileAction(slot)
                        has vbox
                        add FileScreenshot(slot) xalign 0.5
                        text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                            style "slot_time_text"
                        text FileSaveName(slot):
                            style "slot_name_text"
                        key "save_delete" action FileDelete(slot)

            hbox:
                style_prefix "page"
                xalign 0.5
                yalign 1.0
                spacing gui.page_spacing
                textbutton _("<") action FilePagePrevious()
                if config.has_autosave:
                    textbutton _("{#auto_page}A") action FilePage("auto")
                if config.has_quicksave:
                    textbutton _("{#quick_page}Q") action FilePage("quick")
                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)
                textbutton _(">") action FilePageNext()


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text
style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5

style page_label_text:
    text_align 0.5
    layout "subtitle"
    hover_color gui.hud_cyan

style page_button:
    properties gui.button_properties("page_button")
    background hud.btn_idle
    hover_background hud.btn_hover
    padding (16, 8, 16, 8)

style page_button_text:
    properties gui.button_text_properties("page_button")
    color gui.hud_yellow
    hover_color gui.hud_cyan

style slot_button:
    properties gui.button_properties("slot_button")
    background hud.btn_idle
    hover_background hud.btn_hover
    xsize gui.slot_button_width
    ysize gui.slot_button_height
    padding (15, 15, 15, 15)

style slot_button_text:
    properties gui.button_text_properties("slot_button")
    size gui.slot_button_text_size
    color gui.idle_small_color
    hover_color gui.hud_cyan
    xalign 0.5


################################################################################
## Preferences
################################################################################

screen preferences():
    tag menu

    use game_menu(_("Preferences"), scroll="viewport"):
        vbox:
            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):
                    vbox:
                        style_prefix "radio"
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                vbox:
                    style_prefix "check"
                    label _("Graphics")
                    textbutton _("Atmospheric FX"):
                        action ToggleVariable("persistent.fx_enabled", True, False)
                        selected persistent.fx_enabled

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:
                    label _("Text Speed")
                    bar value Preference("text speed")
                    label _("Auto-Forward Time")
                    bar value Preference("auto-forward time")

                vbox:
                    if config.has_music:
                        label _("Music Volume")
                        hbox:
                            bar value Preference("music volume")
                    if config.has_sound:
                        label _("Sound Volume")
                        hbox:
                            bar value Preference("sound volume")
                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)
                    if config.has_voice:
                        label _("Voice Volume")
                        hbox:
                            bar value Preference("voice volume")
                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox
style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox
style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox
style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_vbox is pref_vbox

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0
    color gui.hud_cyan

style pref_vbox:
    xsize 450

style radio_button:
    properties gui.button_properties("radio_button")
    foreground None

style radio_button_text:
    color gui.hud_yellow
    hover_color gui.hud_cyan
    selected_color "#ffffff"

style check_button:
    properties gui.button_properties("check_button")
    foreground None

style check_button_text:
    color gui.hud_yellow
    hover_color gui.hud_cyan
    selected_color "#ffffff"

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_vbox:
    xsize 675


################################################################################
## History
################################################################################

screen history():
    tag menu
    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0):
        style_prefix "history"
        for h in _history_list:
            window:
                has fixed:
                    yfit True
                if h.who:
                    label h.who:
                        style "history_name"
                        substitute False
                        if "color" in h.who_args:
                            text_color h.who_args["color"]
                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what substitute False
        if not _history_list:
            label _("The dialogue history is empty.")

define gui.history_allow_tags = { "alt", "noalt" }

style history_window is empty
style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text
style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    text_align gui.history_name_xalign
    color gui.hud_cyan

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xsize gui.history_text_width
    min_width gui.history_text_width
    text_align gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")


################################################################################
## Help
################################################################################

screen help():
    tag menu
    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):
        style_prefix "help"
        vbox:
            spacing 23
            hbox:
                textbutton _("Keyboard") action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") action SetScreenVariable("device", "mouse")
                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help

screen keyboard_help():
    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")
    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")
    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")
    hbox:
        label _("Escape")
        text _("Accesses the game menu.")
    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")
    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")
    hbox:
        label "H"
        text _("Hides the user interface.")

screen mouse_help():
    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")
    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")
    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

screen gamepad_help():
    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")
    hbox:
        label _("Start, Guide")
        text _("Accesses the game menu.")
    textbutton _("Calibrate") action GamepadCalibrate()

style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12
    background hud.btn_idle
    hover_background hud.btn_hover
    padding (24, 10, 30, 10)

style help_button_text:
    color gui.hud_yellow
    hover_color gui.hud_cyan

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    text_align 1.0
    color gui.hud_cyan


################################################################################
## About
################################################################################

screen about():
    tag menu
    use game_menu(_("About"), scroll="viewport"):
        style_prefix "about"
        vbox:
            label "[config.name!t]"
            text _("Version [config.version!t]\n")
            if gui.about:
                text "[gui.about!t]\n"
            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")

style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size
    color gui.hud_yellow


################################################################################
## Confirm / Skip / Notify
################################################################################

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    style_prefix "confirm"
    add Solid("#000000cc")

    frame:
        vbox:
            xalign .5
            yalign .5
            spacing 45
            label _(message):
                style "confirm_prompt"
                xalign 0.5
            hbox:
                xalign 0.5
                spacing 150
                textbutton _("Yes") action yes_action
                textbutton _("No") action no_action

    key "game_menu" action no_action

style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_button
style confirm_button_text is gui_button_text

style confirm_frame:
    background hud.panel_yellow
    padding (80, 80, 80, 80)
    xalign .5
    yalign .5

style confirm_prompt_text:
    text_align 0.5
    layout "subtitle"
    color "#ffffff"

style confirm_button:
    background hud.btn_idle
    hover_background hud.btn_hover
    padding (40, 14, 50, 14)

style confirm_button_text:
    size 33
    color gui.hud_yellow
    hover_color gui.hud_cyan


screen skip_indicator():
    zorder 100
    style_prefix "skip"
    frame:
        hbox:
            spacing 9
            text _("Skipping")
            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"

transform delayed_blink(delay, cycle):
    alpha .5
    pause delay
    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat

style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background hud.panel_cyan
    padding (24, 8, 60, 8)

style skip_text:
    size gui.notify_text_size
    color gui.hud_cyan

style skip_triangle:
    font "DejaVuSans.ttf"
    color gui.hud_yellow


screen notify(message):
    zorder 100
    style_prefix "notify"
    frame at notify_appear:
        text "[message!tq]"
    timer 3.25 action Hide('notify')

transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0

style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos
    background hud.panel_cyan
    padding (24, 10, 60, 10)
    xmaximum 700

style notify_text:
    size gui.notify_text_size
    color gui.hud_yellow
