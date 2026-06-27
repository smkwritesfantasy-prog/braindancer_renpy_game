## BRAINDANCER MANAGER — config
## ---------------------------------------------------------------------------

define config.name = _("Brain Dancer")

define gui.show_name = True

define config.version = "0.1"

define gui.about = _p("""
A cyberpunk dating-sim + light management demo. Free parody fan project.
""")

define build.name = "BraindancerManager"


## Sound channels
define config.has_sound = True
define config.has_music = True
define config.has_voice = True


## Transitions
define config.enter_transition = Dissolve(.25)
define config.exit_transition = Dissolve(.25)
define config.intra_transition = Dissolve(.25)
define config.after_load_transition = None
define config.end_game_transition = None


## Window management
define config.window = "auto"
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## Preference defaults
default preferences.text_cps = 40
default preferences.afm_time = 15


## Save directory
define config.save_directory = "BraindancerManager-0_1"


## Icon
# define config.window_icon = "gui/window_icon.png"


init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    build.documentation('*.html')
    build.documentation('*.txt')
