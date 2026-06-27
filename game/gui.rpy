## BRAINDANCER MANAGER — GUI base
## Cyberpunk palette: yellow HUD frames, cyan + red accents.
## ---------------------------------------------------------------------------

init offset = -2

init python:
    gui.init(1920, 1080)


## ---- Palette ---------------------------------------------------------------
define gui.hud_yellow = u'#f5d020'
define gui.hud_yellow_dim = u'#8a7414'
define gui.hud_cyan = u'#36e0d8'
define gui.hud_red = u'#ff3b3b'
define gui.hud_dark = u'#0a0d0f'

define gui.accent_color = gui.hud_yellow
define gui.idle_color = u'#9a9488'
define gui.idle_small_color = u'#bdb7aa'
define gui.hover_color = gui.hud_cyan
define gui.selected_color = u'#ffffff'
define gui.insensitive_color = u'#55555580'

define gui.muted_color = u'#3d3a2a'
define gui.hover_muted_color = u'#6b6442'

define gui.text_color = u'#efeadf'
define gui.interface_text_color = u'#efeadf'


## ---- Fonts -----------------------------------------------------------------
## Falls back to Ren'Py defaults if these aren't present.
## CyberpunkWaifus is the display/title font (logo-style); DejaVuSans stays the
## body/UI font for readability.
define gui.display_font = "gui/font/CyberpunkWaifus.ttf"
define gui.text_font = "DejaVuSans.ttf"
define gui.name_text_font = "gui/font/CyberpunkWaifus.ttf"
define gui.interface_text_font = "DejaVuSans.ttf"

define gui.text_size = 33
define gui.name_text_size = 45
define gui.interface_text_size = 30
define gui.label_text_size = 36
define gui.notify_text_size = 24
define gui.title_text_size = 75

## Use the CyberpunkWaifus display font for big titles + screen-menu labels.
define gui.title_text_font = gui.display_font
define gui.label_text_font = gui.display_font


## ---- Main / game menu backgrounds -----------------------------------------
## The animated parallax stack is built in the main_menu screen itself; this
## static image is the fallback used by sub-menus (Load/Preferences/About)
## opened from the title.
define gui.main_menu_background = "images/menu/menu_city.png"
define gui.game_menu_background = "images/bg/bg_computer_room.png"


## ---- Dialogue textbox ------------------------------------------------------
define gui.textbox_height = 278
define gui.textbox_yalign = 1.0

define gui.name_xpos = 360
define gui.name_ypos = 0
define gui.name_xalign = 0.0

define gui.namebox_width = None
define gui.namebox_height = None
define gui.namebox_borders = Borders(40, 10, 40, 10)
define gui.namebox_tile = False

define gui.dialogue_xpos = 402
define gui.dialogue_ypos = 75
define gui.dialogue_width = 1116
define gui.dialogue_text_xalign = 0.0


## ---- Buttons ---------------------------------------------------------------
define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(24, 16, 24, 16)
define gui.button_tile = False
define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0


## ---- Choice (HUD boxed) buttons --------------------------------------------
define gui.choice_button_width = 720
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(50, 22, 60, 22)
define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = 27
define gui.choice_button_text_xalign = 0.0
define gui.choice_button_text_idle_color = gui.hud_yellow
define gui.choice_button_text_hover_color = gui.hud_cyan
define gui.choice_button_text_insensitive_color = u'#555555'


## ---- Save slots ------------------------------------------------------------
define gui.slot_button_width = 414
define gui.slot_button_height = 309
define gui.slot_button_borders = Borders(15, 15, 15, 15)
define gui.slot_button_text_size = 21
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_small_color
define gui.slot_button_text_selected_idle_color = gui.selected_color
define gui.slot_button_text_selected_hover_color = gui.hover_color

define config.thumbnail_width = 384
define config.thumbnail_height = 216

define gui.file_slot_cols = 3
define gui.file_slot_rows = 2


## ---- Positioning -----------------------------------------------------------
define gui.navigation_xpos = 60
define gui.skip_ypos = 15
define gui.notify_ypos = 68
define gui.choice_spacing = 14
define gui.navigation_spacing = 6
define gui.pref_spacing = 15
define gui.pref_button_spacing = 0
define gui.page_spacing = 0
define gui.slot_spacing = 15
define gui.main_menu_text_xalign = 1.0


## ---- Frames ----------------------------------------------------------------
define gui.frame_borders = Borders(40, 40, 40, 40)
define gui.confirm_frame_borders = Borders(60, 60, 60, 60)
define gui.skip_frame_borders = Borders(24, 8, 75, 8)
define gui.notify_frame_borders = Borders(24, 8, 60, 8)
define gui.frame_tile = False


## ---- Bars ------------------------------------------------------------------
define gui.bar_size = 38
define gui.scrollbar_size = 18
define gui.slider_size = 38

define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False

define gui.bar_borders = Borders(6, 6, 6, 6)
define gui.scrollbar_borders = Borders(6, 6, 6, 6)
define gui.slider_borders = Borders(6, 6, 6, 6)
define gui.vbar_borders = Borders(6, 6, 6, 6)
define gui.vscrollbar_borders = Borders(6, 6, 6, 6)
define gui.vslider_borders = Borders(6, 6, 6, 6)

define gui.unscrollable = "hide"


## ---- History ---------------------------------------------------------------
define config.history_length = 250
define gui.history_height = 140
define gui.history_name_xpos = 233
define gui.history_name_ypos = 0
define gui.history_name_width = 233
define gui.history_name_xalign = 1.0
define gui.history_text_xpos = 255
define gui.history_text_ypos = 3
define gui.history_text_width = 1110
define gui.history_text_xalign = 0.0


define gui.language = "unicode"
