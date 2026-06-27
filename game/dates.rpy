## BRAINDANCER MANAGER — DATE QUESTS
## Each "pic quest" is now a themed DATE. You take Rebecca somewhere, go through
## a little date beat, then choose the photo vibe for her BD profile. Afterwards
## the live-chat reacts (see livechat.rpy).
## ---------------------------------------------------------------------------

init offset = -1

default _date_flavor = ""
default _date_tips = 0

## ===========================================================================
## DATE DATA  — each date type: location bg, title, Rebecca's mood, intro beat,
## and three photo-vibe options (each with stat payoffs + a flavor line).
## bg uses the mockup backgrounds (bg_mk <key>) so they always exist; swap to
## real bgs later by changing "scene_bg".
## ===========================================================================
init python:
    DATES = {
        "lunch": {
            "title": "LUNCH DATE",
            "scene_bg": "scene reb_lunch",
            "mood": "happy",
            "intro": [
                ("mc", None, "I booked us the corner table at that noodle place I scouted. Warm light, good angles. Today we sell 'cozy girlfriend.'"),
                ("reb", "happy", "You PLANNED this? Look at you. Fine — better not be a soy-paste joint, manager."),
                ("mc", None, "It's not. Sit, relax, let me run the shoot. I'll tell you when to look up."),
                ("reb", "winking", "Bossy. ...Okay, I kinda respect it. Your call."),
            ],
            "shots": [
                ("Candid mid-laugh over the table", {"fans": (6, 10), "trust": 3, "creative": 1},
                 "winking", "Real, warm, unposed. The 'I wish she was mine' shot. They melt."),
                ("Feeding-you-a-bite tease", {"fans": (8, 13), "heat": 3, "social": 1},
                 "blushing", "Chopsticks held out, sly look. Borderline. The chat loses it."),
                ("Quiet, soft, looking away", {"fans": (4, 7), "fame": 2, "tech": 1},
                 "shy", "Pensive, cinematic. Less thirst, more 'art.' Fame ticks up."),
            ],
        },
        "club": {
            "title": "CLUB DATE — CLUB RIOT",
            "scene_bg": "scene reb_club",
            "mood": "excited",
            "intro": [
                ("mc", None, "Tonight we're at Club Riot, down in Little China. I want energy — crowd, neon, motion. We make them FEEL the night."),
                ("reb", "excited", "Riot? Good pick. Loudest floor in Little China and the bouncers don't ask questions. Bass in your teeth, lights everywhere — yeah."),
                ("mc", None, "Get out there and move. I'll work the angles and call the shots. Trust me on this."),
                ("reb", "laughing", "Trust YOU? ...Don't drop the cam, gonk. Show me what you've got."),
            ],
            "shots": [
                ("Mid-dance, lights streaking", {"fans": (7, 12), "fame": 2, "creative": 1},
                 "excited", "Motion, sweat, neon. Pure energy. Goes wide on the feeds."),
                ("Pressed-in close, breathless", {"fans": (9, 14), "heat": 4, "social": 1},
                 "blushing", "Crowd-crushed, flushed, intimate. Heat spikes hard."),
                ("Cool silhouette against the strobe", {"fans": (5, 8), "fame": 3, "tech": 1},
                 "winking", "Stylish, iconic, poster-worthy. The fame shot."),
            ],
        },
        "gym": {
            "title": "GYM DATE",
            "scene_bg": "scene reb_gym",
            "mood": "excited",
            "intro": [
                ("mc", None, "Gym set today. Strong, confident, athletic. The 'gym girlfriend' angle prints eddies — I've seen the numbers."),
                ("reb", "excited", "You want me sweaty and flexing for the simps. ...Cold. Calculated. I'm into it."),
                ("mc", None, "Hit your sets. I'll position you and call each shot — focus on the lift, leave the framing to me."),
                ("reb", "winking", "Yes, boss. Don't waste my reps, though. Get the angle right the first time."),
            ],
            "shots": [
                ("Focused mid-lift, determined", {"fans": (6, 10), "fame": 2, "creative": 1},
                 "angry", "Grit, power, focus. Respect-the-grind energy. Solid."),
                ("Post-set glow, towel, smirk", {"fans": (9, 14), "heat": 4, "social": 1},
                 "winking", "Flushed, glistening, cocky grin. The chat overheats."),
                ("Stretching, playful peace-sign", {"fans": (5, 9), "trust": 3, "tech": 1},
                 "laughing", "Goofy, approachable, fun. Builds the parasocial bond."),
            ],
        },
        "arcade": {
            "title": "ARCADE DATE",
            "scene_bg": "scene reb_arcade",
            "mood": "laughing",
            "intro": [
                ("mc", None, "Retro arcade today. Bright, nostalgic, fun — 'cute gamer girlfriend' is trending hard. I want you playing, not posing."),
                ("reb", "laughing", "Oh I'll PLAY. I'll destroy every cabinet in here while you film it."),
                ("mc", None, "Perfect. Go win — I'll capture the real reactions. The genuine stuff is what sells."),
                ("reb", "excited", "Real reactions, huh. Then losers buy ramen. Better keep up, manager."),
            ],
            "shots": [
                ("Tongue-out focused on the joystick", {"fans": (6, 11), "trust": 3, "creative": 1},
                 "excited", "Competitive, dorky, adorable. The bond-builders love it."),
                ("Victory pose, leaning on you", {"fans": (8, 13), "heat": 3, "social": 1},
                 "winking", "Triumphant, close, teasing. Heat and fans both up."),
                ("Neon-lit profile, claw machine glow", {"fans": (5, 8), "fame": 2, "tech": 1},
                 "shy", "Soft, wistful, cinematic. Quiet fame gain."),
            ],
        },
        "rooftop": {
            "title": "ROOFTOP DATE",
            "scene_bg": "scene reb_rooftop",
            "mood": "shy",
            "intro": [
                ("mc", None, "I brought you up here on purpose. Skyline, quiet, just us. This is the premium-tier 'private moment' set."),
                ("reb", "shy", "...The city from up here. Okay. That's actually kinda nice. Don't make it weird."),
                ("mc", None, "I'm making it beautiful. Just be here with me and let me catch it. Don't perform — I'll handle the rest."),
                ("reb", "blushing", "...Yeah. Okay. Your shoot. Just... don't let me overthink it."),
            ],
            "shots": [
                ("Wind in her hair, city behind", {"fans": (7, 11), "fame": 3, "creative": 1},
                 "shy", "Epic, wistful, gorgeous. The signature fame shot."),
                ("Wrapped in your jacket, close", {"fans": (9, 14), "heat": 3, "trust": 2},
                 "blushing", "Soft, intimate, 'just for you' framing. Premium fans pay up."),
                ("Laughing at the edge, fearless", {"fans": (6, 9), "trust": 3, "social": 1},
                 "laughing", "Free, alive, magnetic. The bond deepens."),
            ],
        },
        "ramen": {
            "title": "RAMEN-STALL DATE",
            "scene_bg": "scene reb_ramen",
            "mood": "happy",
            "intro": [
                ("mc", None, "2am ramen stall. Lanterns, steam, grease. We're selling 'down-to-earth girlfriend' tonight — the fans trust real."),
                ("reb", "happy", "Worst stall in Kabuki at 2am? ...Okay, you actually GET me. My kinda set."),
                ("mc", None, "Then just eat, be yourself, and let me work. I'll grab the shots when you're not looking."),
                ("reb", "winking", "Don't you DARE catch me slurping like a gremlin. ...Fine. Your call, manager."),
            ],
            "shots": [
                ("Steam-framed, content and warm", {"fans": (6, 10), "trust": 3, "creative": 1},
                 "happy", "Cozy, genuine, inviting. The realness sells hard."),
                ("Sharing one bowl, leaning in", {"fans": (8, 13), "heat": 3, "social": 1},
                 "blushing", "Two sets of chopsticks, one bowl. The chat ships it instantly."),
                ("Neon-and-lantern glow portrait", {"fans": (5, 8), "fame": 2, "tech": 1},
                 "shy", "Moody, filmic, beautiful. Fame creeps up."),
            ],
        },
    }


## ===========================================================================
## DATE QUEST  —  run a themed date, pick the photo vibe, post it.
## Call:  call date_quest("lunch", "d1_pics")
##   date_key : which DATES entry
##   quest_id : gallery/quest id to mark + unlock
## ===========================================================================
label date_quest(date_key, quest_id="date", bg=None):
    window hide
    $ _d = DATES.get(date_key, DATES["lunch"])

    ## Set the scene + Rebecca's portrait mood. Caller may pass a real bg
    ## (e.g. "bg reb_living_room"); otherwise use the date's mockup location.
    if bg:
        scene expression bg with dissolve
    else:
        scene expression _d["scene_bg"] with dissolve
    $ show_atmosphere("warm")
    $ set_reb_mood(_d["mood"])

    ## --- Spin up the LIVE CHAT sidebar (stays up the whole date) ---------
    python:
        store._live_viewers = max(60, reb_fans * 3 + renpy.random.randint(30, 140))
        store._live_feed = make_chat_feed(date_key, n=6, flavor="hype")
        store._live_title = "LIVE — " + _d["title"]
    show screen live_chat_panel(_live_feed, _live_viewers, _live_title)

    ## Intro date beat.
    $ renpy.notify(_d["title"] + " — chat is watching. Talk to her, then shoot.")
    python:
        for who_tag, mood, line in _d["intro"]:
            if who_tag == "reb":
                if mood:
                    set_reb_mood(mood)
                reb(line)
            else:
                mc(line)
        push_live_chat("hype", 2)

    ## --- SPECIAL BEAT: club date gets a "buy her a drink" moment ---------
    if date_key == "club":
        call club_drink_beat

    ## --- CONVERSATION PHASE: ask her things, chat reacts -----------------
    call date_conversation(date_key)

    ## --- Photo vibe choice ----------------------------------------------
    mc "(Alright — chat's warmed up. Time for the money shot.)"
    call screen date_shot_menu(_d)
    $ _shot = _return

    ## Apply payoffs.
    python:
        label_txt, payoff, _shotmood, _flavor = _shot
        store._date_flavor = _flavor
        if _shotmood:
            set_reb_mood(_shotmood)
        for stat, val in payoff.items():
            if isinstance(val, tuple):
                cur = getattr(store, "reb_" + stat, None)
                if cur is not None:
                    setattr(store, "reb_" + stat, cur + renpy.random.randint(val[0], val[1]))
                else:
                    setattr(store, stat, getattr(store, stat, 0) + val[0])
            else:
                if hasattr(store, "reb_" + stat):
                    setattr(store, "reb_" + stat, getattr(store, "reb_" + stat) + val)
                else:
                    setattr(store, stat, getattr(store, stat, 0) + val)
        update_reb_stage()
        unlock_gallery(quest_id)
        _tips = 120 + reb_fans // 2 + renpy.random.randint(20, 80)
        store._date_tips = _tips
        eddies += _tips
        push_chat_lines([("preem_pixels","THE SHOT 🔥"), ("EddieRichBoi","+200 eddies tipped")], mix=3)

    $ narrator(_date_flavor)

    $ renpy.pause(0.6)
    hide screen live_chat_panel

    $ renpy.notify("Posted! +%d€ in tips. Fans up." % _date_tips)
    return


## ===========================================================================
## DATE CONVERSATION  — ask Rebecca questions; she answers; chat reacts.
## Player picks 2 questions from this date's set; each removes itself after.
## ===========================================================================
label date_conversation(date_key):
    python:
        _qids = list(DATE_QUESTION_SETS.get(date_key, ["why_bd", "real_you", "type"]))
        _asked = 0
        _n_to_ask = 2   # how many questions per date

    label _date_q_loop:
        if _asked >= _n_to_ask or not _qids:
            mc "(Good. Chat loves it when she opens up. Let's get the shot.)"
            return

        call screen date_question_menu(_qids, _asked, _n_to_ask)
        $ _pick = _return

        if _pick == "_done":
            return

        python:
            q = DATE_QUESTIONS[_pick]
            # ask: show the player's question via mc
            mc(q["label"].strip('"'))
            # her answer
            if q.get("mood"):
                set_reb_mood(q["mood"])
            for ln in q["lines"]:
                reb(ln)
            # apply small payoff
            for stat, val in q.get("payoff", {}).items():
                if isinstance(val, tuple):
                    if hasattr(store, "reb_" + stat):
                        setattr(store, "reb_" + stat, getattr(store, "reb_" + stat) + renpy.random.randint(val[0], val[1]))
                else:
                    if hasattr(store, "reb_" + stat):
                        setattr(store, "reb_" + stat, getattr(store, "reb_" + stat) + val)
                    else:
                        setattr(store, stat, getattr(store, stat, 0) + val)
            # chat reacts to THIS answer
            push_chat_lines(q.get("chat", []), mix=2)
            # remove asked question, count it
            if _pick in _qids:
                _qids.remove(_pick)
            _asked += 1

        jump _date_q_loop


## ===========================================================================
## CLUB DRINK BEAT  —  the MC buys Rebecca a drink at the bar mid-club-date.
## A small choice: what to order. Each option spends a few eddies and shifts
## stats differently (cheap/loyal vs flashy/heat vs her actual favorite/trust).
## The live chat reacts to whatever you put in her hand.
## Runs inside date_quest("club", ...), after the intro, before the questions.
## ===========================================================================
label club_drink_beat:
    $ set_reb_mood("excited")
    reb "Okay, the cam's hot and my throat's dry. You gonna buy a girl a drink, manager? Or just point lenses at her all night?"

    mc "(Riot's bar is right there, chrome and neon. A drink loosens her up — better content, and the chat loves a generous date.)"

    menu:
        "What do you buy Rebecca?"

        "House synth-beer. Cheap, honest, gets the job done. (€15)":
            if eddies >= 15:
                $ eddies -= 15
                $ reb_trust += 3
                $ social += 1
                $ set_reb_mood("happy")
                reb "Ha — no flexing, no fancy garbage. Just a cold one. ...You actually get me, gonk. Cheers."
                mc "(She clinks the bottle against the cam. The chat's eating it up.)"
                $ push_chat_lines([("kabuki_kid","a man of the PEOPLE"), ("V_was_here","cheap date REAL date"), ("choomba99","she's smiling for real")], mix=2)
                $ renpy.notify("Bought synth-beer. -15€. Trust up.")
            else:
                $ set_reb_mood("laughing")
                reb "You're tellin' me you can't even cover a SYNTH-BEER? Tragic. Tragic."
                mc "(...Note to self: bring eddies next time.)"

        "Top-shelf neon cocktail. Make it a show for the cam. (€60)":
            if eddies >= 60:
                $ eddies -= 60
                $ reb_heat += 4
                $ reb_fans += renpy.random.randint(4, 8)
                $ social += 1
                $ set_reb_mood("winking")
                reb "OH we're doing the glowing one with the smoke? Look at you spending. Hold the cam steady, this'll pop."
                mc "(She lifts the glowing glass to her lips, slow, eyes on the lens. The viewer count jumps.)"
                $ push_chat_lines([("EddieRichBoi","worth every eddie"), ("neonsimp","THAT SIP. im done."), ("preem_pixels","clip it CLIP IT")], mix=3)
                $ renpy.notify("Bought the neon cocktail. -60€. Heat + fans up.")
            else:
                $ set_reb_mood("winking")
                reb "Champagne taste on a synth-beer budget, huh? Come back when you're rich, big spender."
                mc "(The cocktail stays on the menu. My wallet thanks me.)"

        "Ask the bartender for HER usual. (€25)" if reb_trust >= 5:
            if eddies >= 25:
                $ eddies -= 25
                $ reb_trust += 5
                $ reb_heat += 2
                $ set_reb_mood("blushing")
                reb "...You asked for my usual? You— Tch. Nobody does that. ...Whiskey, neat. Don't make it weird."
                mc "(She didn't expect that. For half a second the attitude drops, and something honest slips through.)"
                $ push_chat_lines([("DollHausFan","HER USUAL?? the LORE"), ("SimpLord77","he KNOWS her order"), ("afterlife_andy","that blush. unscripted.")], mix=2)
                $ renpy.notify("Bought her usual. -25€. Trust up.")
            else:
                $ set_reb_mood("happy")
                reb "Nice thought, broke boy. Pour it on credit and we'll see."
                mc "(Short on eddies. The gesture lands, the drink doesn't.)"

        "Skip it. Keep the eddies, keep filming.":
            $ set_reb_mood("disgusted")
            reb "Wow. Cold. Not even a water? You're lucky you're useful, manager."
            mc "(Saved the eddies. Lost a little goodwill. ...Worth it? Maybe.)"
            $ reb_trust = max(0, reb_trust - 1)
            $ push_chat_lines([("GonkGremlin","cheapskate lmao"), ("corpo_creep","tip your talent choom")], mix=1)

    $ update_reb_stage()
    $ set_reb_mood("excited")
    reb "Alright. Drink's handled. Now point that thing at me and let's make 'em jealous."
    return


## ---- Question chooser (shows remaining date questions) ----------------------
screen date_question_menu(qids, asked, total):
    modal True
    zorder 90
    add Solid("#00000077")

    frame:
        background hud.panel_cyan
        xpos 60
        yalign 0.5
        xsize 1040
        padding (34, 26, 34, 26)
        vbox:
            spacing 12
            text ("ASK  —  question %d of %d" % (asked + 1, total)):
                color gui.hud_cyan
                size 25
                font gui.text_font
            null height 2
            for qid in qids:
                $ q = DATE_QUESTIONS[qid]
                textbutton q["label"]:
                    style "qbtn_button"
                    xfill True
                    action Return(qid)
            null height 4
            textbutton "(Enough talk — take the photo.)":
                style "qbtn_button"
                text_color gui.hud_yellow
                action Return("_done")


## ---- The photo-vibe chooser (themed per date) ------------------------------
screen date_shot_menu(d):
    modal True
    zorder 90
    add Solid("#00000088")

    frame:
        background hud.panel_cyan
        xalign 0.5
        yalign 0.5
        xsize 1000
        padding (40, 30, 40, 30)
        vbox:
            spacing 14
            text (d["title"] + "  —  pick the shot:"):
                color gui.hud_cyan
                size 26
                font gui.text_font
            null height 4
            for shot in d["shots"]:
                $ _label = shot[0]
                textbutton _label:
                    style "qbtn_button"
                    xfill True
                    action Return(shot)
