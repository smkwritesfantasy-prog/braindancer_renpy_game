## BRAINDANCER MANAGER — LIVE CHAT SYSTEM
## A scrolling feed of viewer/commentator messages that reacts to Rebecca's
## posts (dates) and to live video performances. Cyberpunk streamer-economy vibe.
## ---------------------------------------------------------------------------

init offset = -1

## ===========================================================================
## CHAT DATA
## ===========================================================================
init python:
    ## Viewer handles — cyberpunk usernames.
    CHAT_USERS = [
        "ChromeDad", "n1ght_0wl", "SimpLord77", "EddieRichBoi", "V_was_here",
        "kabuki_kid", "DollHausFan", "BraindanceBilly", "neonsimp", "GonkGremlin",
        "MoxLover", "afterlife_andy", "preem_pixels", "ScavHunter", "wireheadwendy",
        "corpo_creep", "RippaRandy", "samurai_stan", "delamain_dan", "joytoy_jenny",
        " pizza_netrun", "MaelstromMike", "TygerClawTed", "input_lag_ian", "choomba99",
    ]

    ## Generic reaction pools by intensity. {name} is filled at runtime.
    CHAT_HYPE = [
        "SHE'S PERFECT", "first!!", "queen behavior", "ok she's the one",
        "subbed instantly", "take my eddies", "best BD on the net fr",
        "this is ART", "the GOAT", "no notes. flawless.", "+100 eddies dropped",
        "marry me rebecca", "she glanced at the cam I'm DECEASED", "premium tier worth it",
        "manager you're carrying", "screenshotted forever", "10/10 would jack in again",
    ]
    CHAT_THIRST = [
        "ok that's illegal", "I felt that one in my chrome", "down BAD rn",
        "she KNOWS what she's doing", "the chat is NOT okay", "send help",
        "premium tier UNLOCKED let's go", "I have no eddies left and no regrets",
        "that look-- ma'am??", "heart rate monitor exploded",
    ]
    CHAT_SNARK = [
        "mid", "ratio", "her manager picked this angle? gonk.", "I've seen better on the free tier",
        "where's the lore", "buffering on my cheap deck ugh", "is that a scav in the back lol",
        "the noodles are the real star", "first time? get a better cam choom",
    ]
    CHAT_DATE = {
        "lunch":  ["domestic queen", "I want a girl who eats noodles like that", "cozy hours"],
        "club":   ["the BASS the LIGHTS", "she can DANCE??", "clip this RIGHT now", "RIOT crowd goes hard", "Little China repping tonight"],
        "gym":    ["leg day with rebecca when", "those gains tho", "spotted: my new gym crush"],
        "arcade": ["high score on my HEART", "gamer gf real", "she's beating me at everything help"],
        "rooftop":["the skyline + her = cinema", "this belongs in a museum", "soft hours activated"],
        "ramen":  ["2am ramen dates >>>", "she shared the bowl I'm sobbing", "real ones eat street food"],
    }

    import random as _rng
    def _chat_line(pool):
        u = _rng.choice(CHAT_USERS).strip()
        return (u, _rng.choice(pool))

    def push_live_chat(flavor="hype", n=3):
        """Append new messages to the active video-shoot feed + bump viewers."""
        pools = {"hype": CHAT_HYPE, "thirst": CHAT_THIRST, "snark": CHAT_SNARK}
        base = pools.get(flavor, CHAT_HYPE)
        feed = list(getattr(store, "_live_feed", []))
        for _ in range(n):
            feed.append(_chat_line(base))
        feed = feed[-40:]   # cap so it doesn't grow forever
        store._live_feed = feed
        store._live_viewers = getattr(store, "_live_viewers", 100) + _rng.randint(5, 40)
        renpy.show_screen("live_chat_panel", store._live_feed,
                          store._live_viewers, store._live_title)
        renpy.restart_interaction()

    def push_chat_lines(specific=None, mix=2):
        """Push SPECIFIC (user,text) lines plus a couple random ones, so chat
        reacts to what was just said in a date conversation."""
        feed = list(getattr(store, "_live_feed", []))
        if specific:
            for pair in specific:
                feed.append((pair[0].strip(), pair[1]))
        for _ in range(mix):
            feed.append(_chat_line(CHAT_HYPE if _rng.random() < 0.7 else CHAT_THIRST))
        feed = feed[-40:]
        store._live_feed = feed
        store._live_viewers = getattr(store, "_live_viewers", 100) + _rng.randint(8, 50)
        renpy.show_screen("live_chat_panel", store._live_feed,
                          store._live_viewers, store._live_title)
        renpy.restart_interaction()

    def make_chat_feed(date_key=None, n=7, flavor="hype"):
        """Return a list of (user, message) tuples for a burst."""
        feed = []
        pools = {"hype": CHAT_HYPE, "thirst": CHAT_THIRST, "snark": CHAT_SNARK}
        base = pools.get(flavor, CHAT_HYPE)
        for i in range(n):
            roll = _rng.random()
            if date_key and date_key in CHAT_DATE and roll < 0.35:
                u = _rng.choice(CHAT_USERS).strip()
                feed.append((u, _rng.choice(CHAT_DATE[date_key])))
            elif roll < 0.78:
                feed.append(_chat_line(base))
            elif roll < 0.9:
                feed.append(_chat_line(CHAT_THIRST))
            else:
                feed.append(_chat_line(CHAT_SNARK))
        return feed


## ===========================================================================
## CHAT OVERLAY SCREEN  — a scrolling panel of messages (right side).
## `messages` is a list of (user, text). `viewers` shows a live count.
## ===========================================================================
screen live_chat_panel(messages, viewers=0, title="LIVE CHAT"):
    zorder 80
    frame:
        background hud.panel_cyan
        ## Sits in the shared right-hand HUD column, directly below the quest
        ## log (CHAT_Y), so the two panels stack as a grid and never overlap.
        xpos RCOL_X
        ypos CHAT_Y
        xsize RCOL_W
        ysize 580
        padding (18, 16, 18, 16)
        vbox:
            spacing 8
            hbox:
                text title:
                    color gui.hud_cyan
                    size 22
                    font gui.text_font
                text (" %d watching" % viewers):
                    color gui.hud_red
                    size 17
                    yalign 1.0
                    xalign 1.0
            add Solid("#1f3b40") xysize (398, 2)
            viewport:
                yinitial 1.0
                mousewheel True
                scrollbars "vertical"
                ysize 500
                vbox:
                    spacing 7
                    for u, m in messages:
                        text ("{color=#36e0d8}" + u + ":{/color} {color=#cfeae6}" + m + "{/color}"):
                            size 18


## ===========================================================================
## LIVECHAT BURST  — show a quick animated reaction feed after a date post.
## Call:  call livechat_burst("club")
## ===========================================================================
label livechat_burst(date_key=None):
    python:
        _feed = []
        _viewers = max(50, reb_fans * 3 + renpy.random.randint(20, 120))
        _full = make_chat_feed(date_key, n=8, flavor="hype")
    ## Reveal messages a couple at a time for a "live" feel.
    show screen live_chat_panel(_feed, _viewers, "POST REACTIONS")
    python:
        for i in range(0, len(_full), 2):
            _feed = _full[:i+2]
            renpy.show_screen("live_chat_panel", _feed, _viewers, "POST REACTIONS")
            renpy.pause(0.6)
    $ renpy.pause(0.8)
    hide screen live_chat_panel
    return
