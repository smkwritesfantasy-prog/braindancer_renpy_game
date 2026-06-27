## BRAINDANCER MANAGER — game logic / state
## ---------------------------------------------------------------------------

init offset = -1

## ---- Time / day state ------------------------------------------------------
## 0 = Morning, 1 = Evening, 2 = Night
default day = 1
default time_block = 0
default quests_visible = False
## Whether the quest log panel is expanded (True) or minimized to its button.
default quest_log_open = True
## Whether the player has visited Dorio's gym at least once.
default gym_visited = False
## Whether David kissed Rebecca during the drunk club night.
default reb_kissed = False

init python:
    TIME_NAMES = ["Morning", "Evening", "Night"]

    def get_time_name():
        return TIME_NAMES[time_block]

## Exposed for screens.
default time_name = "Morning"

init python:
    def refresh_time_name():
        global time_name
        time_name = TIME_NAMES[time_block]


## ---- Player stats ----------------------------------------------------------
default tech = 1
default social = 1
default creative = 1
default energy = 100
default eddies = 50


## ---- Per-client stats ------------------------------------------------------
## Rebecca
default reb_fans = 10
default reb_fame = 0
default reb_heat = 0
default reb_trust = 0
default reb_stage = "Client"   # Client -> Regular -> Partner -> Star

## Lucy (introduced at demo end)
default lucy_unlocked = False
default lucy_fans = 0
default lucy_trust = 0


## ---- Quest system (sequential checkbox chain) ------------------------------
## A master ordered checklist with SEQUENTIAL gating: each quest stays hidden
## until the one before it ("requires") is completed. Completing a quest reveals
## the next. The log shows everything unlocked so far (done or pending) and stops
## at the first still-locked quest.
##
## QUEST_CHAIN is the full, fixed script of the demo. current_quests is the
## live view, rebuilt by rebuild_quest_log() whenever a quest is completed.

default quest_done = {}      # id -> True/False  (persists completion)
default current_quests = []  # live list of dicts shown in the HUD

init python:
    ## The full ordered chain. SEQUENTIAL: a quest only appears once its
    ## prerequisite ("requires") is completed. The first has requires=None.
    QUEST_CHAIN = [
        {"id": "d1_meet",    "title": "MEET REBECCA",         "desc": "Go to Rebecca's block.",           "urgent": True,  "requires": None},
        {"id": "d1_pics",    "title": "FIRST CONTENT",        "desc": "Lunch shoot, get chipped, arcade.", "urgent": False, "requires": "d1_meet"},
        {"id": "d2_build",   "title": "BUILD THE BRAND",      "desc": "Gym shoot. Late-night ramen.",     "urgent": False, "requires": "d1_pics"},
        {"id": "d2_chips",   "title": "THE BLANK CHIP",       "desc": "Decide her chip: clean or hacked.","urgent": True,  "requires": "d2_build"},
        {"id": "d3_build",   "title": "CLUB NIGHT",           "desc": "Celebrate at Club Riot.",          "urgent": False, "requires": "d2_chips"},
        {"id": "d4_tease",   "title": "THE MORNING AFTER",    "desc": "She went quiet. Go to her place.", "urgent": True,  "requires": "d3_build"},
        {"id": "d5_video",   "title": "REBECCA'S FIRST VIDEO","desc": "Meet outside, film her video.",    "urgent": True,  "requires": "d4_tease"},
        {"id": "d6_lucy",    "title": "MEET LUCY",            "desc": "New lead. Visit Lucy's block.",    "urgent": True,  "requires": "d5_video"},
        {"id": "d6_lucyvid", "title": "LUCY'S FIRST VIDEO",   "desc": "Return at night to film.",         "urgent": False, "requires": "d6_lucy"},
    ]

    def _quest_by_id(qid):
        for q in QUEST_CHAIN:
            if q["id"] == qid:
                return q
        return None

    def rebuild_quest_log():
        ## Live view = the chain, revealed sequentially:
        ##   - always show completed quests (checked off)
        ##   - show a quest if its prerequisite is done (or it has none)
        ##   - stop revealing after the first not-yet-unlocked one
        global current_quests
        lst = []
        for q in QUEST_CHAIN:
            done = quest_done.get(q["id"], False)
            req = q["requires"]
            unlocked = (req is None) or quest_done.get(req, False)
            if done or unlocked:
                lst.append({
                    "id": q["id"], "title": q["title"], "desc": q["desc"],
                    "urgent": q["urgent"] and not done,
                    "done": done,
                })
            else:
                ## first locked quest reached — stop (don't reveal the rest)
                break
        current_quests = lst

    def complete_quest(qid):
        quest_done[qid] = True
        rebuild_quest_log()

    def is_quest_done(qid):
        return quest_done.get(qid, False)

    ## Back-compat shims so older calls don't break.
    def add_quest(qid, title=None, desc=None, urgent=False):
        rebuild_quest_log()   # chain-driven now; explicit adds just refresh

    def clear_quest(qid):
        rebuild_quest_log()

    def clear_all_quests():
        global current_quests
        current_quests = []



## ---- Relationship stage helper --------------------------------------------
init python:
    def update_reb_stage():
        global reb_stage
        if reb_trust >= 80:
            reb_stage = "Star"
        elif reb_trust >= 50:
            reb_stage = "Partner"
        elif reb_trust >= 20:
            reb_stage = "Regular"
        else:
            reb_stage = "Client"


## ---- Time advance ----------------------------------------------------------
label advance_time:
    python:
        time_block += 1
        if time_block > 2:
            time_block = 0
            day += 1
            energy = 100
            rebuild_quest_log()   # refresh the log on day reset (harmless)
        refresh_time_name()
    return


## ---- Gallery (unlocked shoots) ---------------------------------------------
default gallery_unlocked = []

init python:
    def unlock_gallery(entry):
        if entry not in gallery_unlocked:
            gallery_unlocked.append(entry)


## ===========================================================================
## PIC QUEST  —  quick photo shoot with a choice menu that adjusts stats.
## Runs OVER the current scene/location (caller sets the background + pose).
## Call:  call pic_quest("d2_morning", "reb_welcome_1", "STREET SHOOT")
## ===========================================================================
label pic_quest(pic_id, sprite, title="PHOTO SHOOT"):
    window hide
    ## Keep whatever location + sprite the caller already set up.
    $ renpy.notify("Picture quest: choose a vibe")

    menu:
        "[title] — pick the shot:"

        "Cute & playful":
            $ reb_fans += renpy.random.randint(4, 8)
            $ reb_trust += 2
            $ creative += 1
            "Soft, teasing — the simps eat it up."

        "Bold & flashy":
            $ reb_fans += renpy.random.randint(6, 12)
            $ reb_heat += 3
            $ social += 1
            "Loud, eddies-flexing energy. Heat goes up."

        "Cool & mysterious":
            $ reb_fans += renpy.random.randint(3, 7)
            $ reb_fame += 2
            $ tech += 1
            "Less is more. The fame ticks up."

    $ update_reb_stage()
    $ unlock_gallery(pic_id)
    ## Pics earn tips: a slice of the fanbase throws eddies.
    python:
        _tips = 120 + reb_fans // 2 + renpy.random.randint(20, 80)
        eddies += _tips
    $ renpy.notify("Posted! +%d€ in tips, fans up." % _tips)
    return


## ===========================================================================
## VIDEO SHOOT  —  fill a quality bar with limited DIRECT/ADJUST/REVIEW
##                actions, then WRAP. Big fan/fame jump + gallery entry.
## Call:  call video_shoot("reb_first_video", "Rebecca's First Drop")
## ===========================================================================
default _shoot_quality = 0
default _shoot_direct = 0
default _shoot_adjust = 0
default _shoot_review = 0
## Live-chat state (used during video shoots)
default _live_feed = []
default _live_viewers = 100
default _live_title = "LIVE"

screen video_shoot_ui(title):
    zorder 120
    modal True

    ## Background handled by caller. This is the action console.
    frame:
        background hud.panel_yellow
        xalign 0.5
        ypos 760
        xsize 1400
        padding (50, 36, 50, 36)

        vbox:
            spacing 24

            text "VIDEO SHOOT — [title]":
                color gui.hud_yellow
                size 30
                font gui.text_font

            ## Quality bar
            hbox:
                spacing 16
                text "QUALITY":
                    color gui.hud_cyan
                    size 24
                    yalign 0.5
                bar:
                    value _shoot_quality
                    range 100
                    xsize 1000
                    ysize 30
                    left_bar Frame("gui/hud/bar_fill_cyan.png", 6, 0)
                    right_bar Frame("gui/hud/btn_idle.png", 6, 0)
                text "[_shoot_quality]%":
                    color gui.hud_yellow
                    size 24
                    yalign 0.5

            ## Action buttons (boxed)
            hbox:
                spacing 20

                $ _dir_left = 3 - _shoot_direct
                $ _adj_left = 3 - _shoot_adjust
                $ _rev_left = 2 - _shoot_review

                textbutton "DIRECT  ([_dir_left] left)":
                    style "hudbtn_button"
                    sensitive (_shoot_direct < 3 and _shoot_quality < 100)
                    action [
                        SetVariable("_shoot_direct", _shoot_direct + 1),
                        SetVariable("_shoot_quality", min(100, _shoot_quality + 18)),
                        Function(push_live_chat, "hype"),
                        Notify("Directed the scene. +18 quality."),
                    ]

                textbutton "ADJUST  ([_adj_left] left)":
                    style "hudbtn_button"
                    sensitive (_shoot_adjust < 3 and _shoot_quality < 100)
                    action [
                        SetVariable("_shoot_adjust", _shoot_adjust + 1),
                        SetVariable("_shoot_quality", min(100, _shoot_quality + 12)),
                        Function(push_live_chat, "thirst"),
                        Notify("Adjusted lighting/pose. +12 quality."),
                    ]

                textbutton "REVIEW  ([_rev_left] left)":
                    style "hudbtn_button"
                    sensitive (_shoot_review < 2 and _shoot_quality < 100)
                    action [
                        SetVariable("_shoot_review", _shoot_review + 1),
                        SetVariable("_shoot_quality", min(100, _shoot_quality + 22)),
                        Function(push_live_chat, "hype"),
                        Notify("Reviewed the take. +22 quality."),
                    ]

                textbutton "WRAP":
                    style "hudbtn_button"
                    sensitive (_shoot_quality >= 100)
                    action Return(True)


label video_shoot(shoot_id, title="Video Shoot"):
    python:
        _shoot_quality = 0
        _shoot_direct = 0
        _shoot_adjust = 0
        _shoot_review = 0
        ## Spin up a live audience for this performance.
        _live_viewers = max(80, reb_fans * 4 + renpy.random.randint(40, 200))
        _live_feed = make_chat_feed(None, n=6, flavor="hype")
        _live_title = "LIVE — " + title
    window hide
    ## Live chat runs alongside the action console during the shoot.
    show screen live_chat_panel(_live_feed, _live_viewers, _live_title)
    call screen video_shoot_ui(title)
    hide screen live_chat_panel

    python:
        gain_fans = 40 + _shoot_quality // 2
        reb_fans += gain_fans
        reb_fame += 10
        reb_trust += 8
        update_reb_stage()
        unlock_gallery(shoot_id)
    $ renpy.notify("SHOOT WRAPPED — +%d fans, +10 fame!" % gain_fans)
    return
