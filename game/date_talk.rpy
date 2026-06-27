## BRAINDANCER MANAGER — DATE CONVERSATIONS
## First-date / getting-to-know-her dialogue. The player picks questions to ask
## Rebecca; she answers (revealing character); the live chat reacts in a sidebar.
## Used by date_quest in dates.rpy.
## ---------------------------------------------------------------------------

init offset = -1

init python:
    ## ----------------------------------------------------------------------
    ## QUESTION BANK
    ## Each question: id, the button label (what you ask), Rebecca's mood + answer
    ## line(s), small stat payoff, and a few chat reactions that fire after.
    ## Some are universal; some are tagged to a date type for flavor.
    ## ----------------------------------------------------------------------
    DATE_QUESTIONS = {
        # ---- universal getting-to-know-you ----
        "why_bd": {
            "label": "\"Why braindances? Of all the hustles in this city.\"",
            "mood": "happy",
            "lines": [
                ("Honest answer? Bein' a solo gets you killed. Watched it happen. To people I loved."),
                ("BD idol work? Nobody shoots at you for smilin' pretty. Eddies without the body count. I'll take it."),
            ],
            "payoff": {"trust": 3},
            "chat": [("ChromeDad","damn she's deep"), ("V_was_here","real talk"), ("neonsimp","protect her")],
        },
        "real_you": {
            "label": "\"The girl on the chip — how much of her is the real you?\"",
            "mood": "shy",
            "lines": [
                ("...Tch. Loaded question, choom."),
                ("The attitude's real. The 'aw I'd date a fan' bit? That's the product. Don't confuse the two."),
                ("...But yeah. Some days the line gets blurry. Happy now?"),
            ],
            "payoff": {"trust": 4},
            "chat": [("DollHausFan","the LORE"), ("SimpLord77","she's so real"), ("corpo_creep","parasocial damage: critical")],
        },
        "dream": {
            "label": "\"If the eddies were no object — what would you actually do?\"",
            "mood": "shy",
            "lines": [
                ("Easy. Buy a little garage outside the city. Fix bikes. No cams, no simps, no... none of this."),
                ("...You tell anyone I said somethin' that soft and I'll deck you. On stream."),
            ],
            "payoff": {"trust": 4, "fame": 1},
            "chat": [("kabuki_kid","BIKE GIRL CONFIRMED"), ("MoxLover","i'd visit that garage"), ("GonkGremlin","she'd fix my bike fr")],
        },
        "type": {
            "label": "\"So what's your actual type? For the fans, obviously.\"",
            "mood": "winking",
            "lines": [
                ("Oh, FOR THE FANS, sure.")  ,
                ("Someone who can keep up. Quick mouth, quicker hands. Loyal. And NOT a pushover — I'll walk all over a pushover."),
                ("...Why. You takin' notes, manager?"),
            ],
            "payoff": {"heat": 3, "fans": (3, 6)},
            "chat": [("EddieRichBoi","TAKING NOTES"), ("SimpLord77","quick hands noted"), ("input_lag_ian","she's flirting w the manager??")],
        },
        "scared": {
            "label": "\"Anything actually scare you?\"",
            "mood": "sad",
            "lines": [
                ("...Endin' up a name nobody remembers. Just another gonk the city chewed up."),
                ("That's why the numbers matter. Long as they're watchin', I'm still here. Still real."),
            ],
            "payoff": {"trust": 5},
            "chat": [("V_was_here","we remember you reb"), ("neonsimp","NEVER forgotten"), ("afterlife_andy","this got real")],
        },
        "first_impression": {
            "label": "\"Be honest — your first impression of me, when I joined the crew?\"",
            "mood": "laughing",
            "lines": [
                ("Twitchy. Broke. Some Arasaka-school kid playin' edgerunner. Figured you'd be dead in a week."),
                ("But you didn't freeze when it got loud. Green, but no quitter. That bought you somethin'. Don't waste it, rookie."),
            ],
            "payoff": {"trust": 3, "social": 1},
            "chat": [("GonkGremlin","ARASAKA kid?? the lore"), ("choomba99","crew origin story"), ("samurai_stan","respect earned")],
        },
        # ---- crew / edgerunner life ----
        "crew_life": {
            "label": "\"What's it like, running with Maine's crew this long?\"",
            "mood": "happy",
            "lines": [
                ("Long enough to bury people. That's the job. You patch in, you get tight, you lose 'em. Rinse, repeat."),
                ("That's WHY this BD thing matters, choom. One gig that doesn't end with me scrapin' a friend off the asphalt. Just once."),
            ],
            "payoff": {"trust": 5},
            "chat": [("V_was_here","she's been THROUGH it"), ("afterlife_andy","real edgerunner hours"), ("ChromeDad","protect this woman")],
        },
        "teach_me": {
            "label": "\"You're the veteran. Teach me something that'll keep me alive.\"",
            "mood": "winking",
            "lines": [
                ("Rule one: the loud ones in the room ain't the dangerous ones. It's the quiet choom in the corner. Like Lucy. Watch the quiet ones."),
                ("Rule two: never let 'em see you flinch. Rule three — and this is the big one — don't die for eddies. Die for people. If you gotta die at all."),
                ("...Tch. Look at me, gettin' all mentor on ya. Don't tell the crew I got soft."),
            ],
            "payoff": {"trust": 4, "fame": 1},
            "chat": [("samurai_stan","watch the quiet ones. NOTED."), ("neonsimp","reb the mentor arc"), ("choomba99","she CARES care")],
        },
        "rookie_tease": {
            "label": "\"You always gonna call me 'rookie'?\"",
            "mood": "laughing",
            "lines": [
                ("Yep. Till you earn somethin' better. Right now you're a baby-faced gonk with good aim and a chip-cam."),
                ("...Keep showin' up, keep me alive, keep makin' me look good on the feeds? Maybe I upgrade you. 'Partner' has a ring to it. Don't let it go to your head."),
            ],
            "payoff": {"heat": 2, "trust": 3},
            "chat": [("SimpLord77","PARTNER?? they're so"), ("joytoy_jenny","the TENSION"), ("input_lag_ian","just kiss already")],
        },
        "food": {
            "label": "\"Comfort food. Go.\"",
            "mood": "happy",
            "lines": [
                ("Synth-ramen at 2am, extra chili oil, from the worst stall in Kabuki. Burns like betrayal. Perfect."),
            ],
            "payoff": {"trust": 2, "fans": (3, 5)},
            "chat": [("pizza_netrun","a woman of taste"), ("kabuki_kid","i KNOW that stall"), ("ScavHunter","2am ramen gang")],
        },
        "dance": {
            "label": "\"Where'd you learn to move like that?\"",
            "mood": "winking",
            "lines": [
                ("Nowhere. Pure instinct and zero shame. The two best skills in Night City."),
                ("Try to keep up and stop watchin' me through the cam, weirdo. ...Kidding. Keep watchin'. It pays the rent."),
            ],
            "payoff": {"heat": 3, "fans": (4, 7)},
            "chat": [("TygerClawTed","ZERO SHAME QUEEN"), ("neonsimp","im watching im watching"), ("joytoy_jenny","the confidence!!")],
        },
        "gym": {
            "label": "\"What are you actually training for?\"",
            "mood": "angry",
            "lines": [
                ("The day somebody THINKS the cute BD girl is an easy mark."),
                ("I want 'em to find out — fast and personal — that she's got a gorilla-arm and zero chill. Stay strapped, stay smilin'."),
            ],
            "payoff": {"trust": 3, "fame": 1},
            "chat": [("MaelstromMike","gorilla arm GANG"), ("ScavHunter","easy mark? not her"), ("samurai_stan","she could end me")],
        },
        "game": {
            "label": "\"Loser buys dinner — you actually any good?\"",
            "mood": "excited",
            "lines": [
                ("Am I— okay you're buyin' dinner AND breakfast, gonk. Rack 'em up."),
                ("I haven't lost at this cabinet since I was twelve. Prepare to weep."),
            ],
            "payoff": {"social": 1, "fans": (4, 6)},
            "chat": [("input_lag_ian","she's TRASH TALKING him"), ("GonkGremlin","my money's on reb"), ("choomba99","BREAKFAST TOO lmao")],
        },
        "view": {
            "label": "\"You ever just... stop and look at the city?\"",
            "mood": "shy",
            "lines": [
                ("...Sometimes. Up high, at night, when it's quiet and the neon looks almost kind."),
                ("From up here you can't smell the trash or hear the screamin'. Just lights. Almost pretty."),
                ("...Don't make it a thing."),
            ],
            "payoff": {"trust": 4, "fame": 1},
            "chat": [("DollHausFan","the most beautiful BD ever"), ("preem_pixels","im crying on the rooftop w her"), ("V_was_here","almost kind. damn.")],
        },
    }

    ## Which questions appear on which date (4 each; player asks 2 — a couple
    ## themed, a couple universal/crew). Crew questions add Edgerunners flavor.
    DATE_QUESTION_SETS = {
        "lunch":   ["food", "why_bd", "first_impression", "crew_life"],
        "club":    ["dance", "type", "rookie_tease", "scared"],
        "gym":     ["gym", "teach_me", "first_impression", "dream"],
        "arcade":  ["game", "rookie_tease", "type", "crew_life"],
        "rooftop": ["view", "dream", "real_you", "scared"],
        "ramen":   ["food", "why_bd", "teach_me", "crew_life"],
    }
