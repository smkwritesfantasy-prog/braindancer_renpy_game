## BRAINDANCER MANAGER — Dialogue portraits (face in the textbox)
## Each speaking character's emote appears over the textbox while they talk:
##   Rebecca + Lucy  -> LEFT side (they're the on-screen NPCs)
##   David ("You")   -> RIGHT side (the player's own reaction face)
## Driven by per-character "face" image sets + a mood attribute. Showing a
## character's full-body sprite (e.g. `show rebecca shy`) auto-picks the mood,
## so existing scene scripts need no per-line edits.
## ---------------------------------------------------------------------------

init offset = -1

## ===========================================================================
## PORTRAIT IMAGE SETS
## ===========================================================================

## ---- Rebecca (tag: rebface) — 12 moods ------------------------------------
image rebface angry     = "images/portraits/reb_p_angry.png"
image rebface blushing  = "images/portraits/reb_p_blushing.png"
image rebface confused  = "images/portraits/reb_p_confused.png"
image rebface crying    = "images/portraits/reb_p_crying.png"
image rebface disgusted = "images/portraits/reb_p_disgusted.png"
image rebface excited   = "images/portraits/reb_p_excited.png"
image rebface happy     = "images/portraits/reb_p_happy.png"
image rebface laughing  = "images/portraits/reb_p_laughing.png"
image rebface sad        = "images/portraits/reb_p_sad.png"
image rebface shy        = "images/portraits/reb_p_shy.png"
image rebface surprised = "images/portraits/reb_p_surprised.png"
image rebface winking   = "images/portraits/reb_p_winking.png"

## ---- Lucy (tag: lucyface) — 16 moods --------------------------------------
image lucyface angry      = "images/portraits/lucy_p_angry.png"
image lucyface blushing   = "images/portraits/lucy_p_blushing.png"
image lucyface confused   = "images/portraits/lucy_p_confused.png"
image lucyface crying     = "images/portraits/lucy_p_crying.png"
image lucyface disgusted  = "images/portraits/lucy_p_disgusted.png"
image lucyface excited    = "images/portraits/lucy_p_excited.png"
image lucyface happy      = "images/portraits/lucy_p_happy.png"
image lucyface laughing   = "images/portraits/lucy_p_laughing.png"
image lucyface lovestruck = "images/portraits/lucy_p_lovestruck.png"
image lucyface sad        = "images/portraits/lucy_p_sad.png"
image lucyface scared     = "images/portraits/lucy_p_scared.png"
image lucyface shy        = "images/portraits/lucy_p_shy.png"
image lucyface sleepy     = "images/portraits/lucy_p_sleepy.png"
image lucyface smug       = "images/portraits/lucy_p_smug.png"
image lucyface surprised  = "images/portraits/lucy_p_surprised.png"
image lucyface winking    = "images/portraits/lucy_p_winking.png"

## ---- David (tag: daveface) — 16 moods -------------------------------------image daveface angry      = "images/portraits/david_p_angry.png"
image daveface blushing   = "images/portraits/david_p_blushing.png"
image daveface confused   = "images/portraits/david_p_confused.png"
image daveface crying     = "images/portraits/david_p_crying.png"
image daveface disgusted  = "images/portraits/david_p_disgusted.png"
image daveface excited    = "images/portraits/david_p_excited.png"
image daveface happy      = "images/portraits/david_p_happy.png"
image daveface laughing   = "images/portraits/david_p_laughing.png"
image daveface lovestruck = "images/portraits/david_p_lovestruck.png"
image daveface sad        = "images/portraits/david_p_sad.png"
image daveface scared     = "images/portraits/david_p_scared.png"
image daveface shy        = "images/portraits/david_p_shy.png"
image daveface sleepy     = "images/portraits/david_p_sleepy.png"
image daveface smug       = "images/portraits/david_p_smug.png"
image daveface surprised  = "images/portraits/david_p_surprised.png"
image daveface winking    = "images/portraits/david_p_winking.png"


## ---- Dorio (tag: dorioface) — 16 moods ------------------------------------
image dorioface angry      = "images/portraits/dorio_p_angry.png"
image dorioface blushing   = "images/portraits/dorio_p_blushing.png"
image dorioface confused   = "images/portraits/dorio_p_confused.png"
image dorioface crying     = "images/portraits/dorio_p_crying.png"
image dorioface disgusted  = "images/portraits/dorio_p_disgusted.png"
image dorioface excited    = "images/portraits/dorio_p_excited.png"
image dorioface happy      = "images/portraits/dorio_p_happy.png"
image dorioface laughing   = "images/portraits/dorio_p_laughing.png"
image dorioface lovestruck = "images/portraits/dorio_p_lovestruck.png"
image dorioface sad        = "images/portraits/dorio_p_sad.png"
image dorioface scared     = "images/portraits/dorio_p_scared.png"
image dorioface shy        = "images/portraits/dorio_p_shy.png"
image dorioface sleepy     = "images/portraits/dorio_p_sleepy.png"
image dorioface smug       = "images/portraits/dorio_p_smug.png"
image dorioface surprised  = "images/portraits/dorio_p_surprised.png"
image dorioface winking    = "images/portraits/dorio_p_winking.png"


## ===========================================================================
## PORTRAIT STATE — visibility flag + current mood, per character.
## ===========================================================================
default reb_portrait = False
default reb_mood = "happy"

default lucy_portrait = False
default lucy_mood = "happy"

default dave_portrait = False
default dave_mood = "happy"

default dorio_portrait = False
default dorio_mood = "happy"

## Global toggle: show David's ("You") reaction face on the right whenever he
## speaks. Default ON (the MC is David, so his face appears like any character).
## Set False if you ever want to hide it for a stretch.
default dave_face_enabled = True


## ===========================================================================
## CALLBACKS + MOOD HELPERS
## Callbacks must exist before any Character define references them, so use a
## low init priority.
## ===========================================================================
init -100 python:

    ## ---- Rebecca: sprite attribute -> portrait mood -----------------------
    REB_SPRITE_MOOD = {
        "excited": "excited", "compliment": "happy", "compliment2": "winking",
        "greeting": "happy", "welcome": "happy", "wave": "happy",
        "wave2": "happy", "wave3": "laughing", "shy": "shy", "shy2": "blushing",
        "pretend": "winking", "pretend2": "excited", "pretend3": "laughing",
        "bye": "sad", "gun_idle": "angry",
        "gundown_bargain1": "confused", "gundown_bargain2": "surprised",
        "gundown_farewell": "winking", "gundown_idle1": "angry",
        "gundown_idle2": "disgusted", "gundown_idle3": "confused",
    }

    def _sprite_mood(tag, table):
        ## Inspect a character sprite's shown attributes to pick a mood.
        try:
            attrs = renpy.get_attributes(tag, "master") or ()
            for a in attrs:
                if a in table:
                    return table[a]
        except Exception:
            pass
        return None

    def _hide_all_portraits():
        store.reb_portrait = False
        store.lucy_portrait = False
        store.dave_portrait = False
        store.dorio_portrait = False

    ## ---- Rebecca callback -------------------------------------------------
    def _reb_cb(event, **kwargs):
        if event == "begin":
            _hide_all_portraits()
            ## If a full-body Rebecca sprite is currently on the master layer,
            ## DON'T also show the dialogue-face portrait — that would double her
            ## up (sprite + floating face). Portrait is only for CG / no-sprite
            ## scenes. We detect the sprite via its shown attributes.
            try:
                on_screen = renpy.showing("rebecca", layer="master")
            except Exception:
                on_screen = False
            if on_screen:
                store.reb_portrait = False
                return
            m = _sprite_mood("rebecca", REB_SPRITE_MOOD)
            if m:
                store.reb_mood = m
            store.reb_portrait = True

    ## ---- Lucy callback ----------------------------------------------------
    ## Lucy has no full-body sprite in the demo, so there's no sprite->mood
    ## table; her mood is driven manually via set_lucy_mood(...).
    def _lucy_cb(event, **kwargs):
        if event == "begin":
            _hide_all_portraits()
            try:
                if renpy.showing("lucy_sp", layer="master"):
                    store.lucy_portrait = False
                    return
            except Exception:
                pass
            store.lucy_portrait = True

    ## ---- Dorio callback ---------------------------------------------------
    ## Dorio (NPC, left side). No full-body sprite; mood set via set_dorio_mood.
    def _dorio_cb(event, **kwargs):
        if event == "begin":
            _hide_all_portraits()
            try:
                if renpy.showing("dorio_sp", layer="master"):
                    store.dorio_portrait = False
                    return
            except Exception:
                pass
            store.dorio_portrait = True

    ## ---- David callback ---------------------------------------------------
    ## David is the player ("You"); his face shows on the RIGHT whenever he
    ## speaks — symmetric with Rebecca/Lucy. Because `mc` also narrates inner
    ## monologue, a global toggle (dave_face_enabled) lets you switch his
    ## portrait off entirely if it feels too busy. Mood is set per-beat with
    ## set_dave_mood("..."); it persists until changed.
    def _dave_cb(event, **kwargs):
        if event == "begin":
            _hide_all_portraits()
            if store.dave_face_enabled:
                store.dave_portrait = True

    ## ---- Default (everyone else hides all faces) --------------------------
    def _noreb_cb(event, **kwargs):
        if event == "begin":
            _hide_all_portraits()

    ## ---- Manual mood setters ---------------------------------------------
    ## Optionally pass show=True/False to also toggle visibility.
    def set_reb_mood(m=None, show=True):
        if m:
            store.reb_mood = m
        store.reb_portrait = show

    def set_lucy_mood(m=None, show=True):
        if m:
            store.lucy_mood = m
        store.lucy_portrait = show

    def set_dorio_mood(m=None, show=True):
        if m:
            store.dorio_mood = m
        store.dorio_portrait = show

    def set_dave_mood(m=None, show=True):
        ## Change David's reaction-face mood. His face shows globally whenever he
        ## speaks (dave_face_enabled); pass show=False to hide it for this beat.
        if m:
            store.dave_mood = m
        if not show:
            store.dave_portrait = False
            store.dave_face_enabled = False
        else:
            store.dave_face_enabled = True

    def dave_face_off():
        ## Hide David's reaction face (rarely needed now that it's global-on).
        store.dave_face_enabled = False
        store.dave_portrait = False


## Make _noreb_cb the default for every character that doesn't set its own
## callback (so any non-portrait speaker hides all faces).
define config.character_callback = _noreb_cb
