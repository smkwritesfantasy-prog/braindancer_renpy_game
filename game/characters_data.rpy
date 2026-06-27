## BRAINDANCER MANAGER — Main character profiles, stats, corruption
## Stats use the Cyberpunk attribute set: Body, Reflexes, Intelligence,
## Technical, Cool, Empathy (0-10 scale, TTRPG-style).
## Plus a Corruption bar (0-100) per character.
## ---------------------------------------------------------------------------

init offset = -1

## ===========================================================================
## CORRUPTION — the moral spine of the game.
## The MC ("David") is morally grey: he can run clean or go corrupt.
## mc_corruption tracks the player's own slide.
## Each client also has a corruption value that can be raised via a hacked
## BD chip implant (see the Rebecca chip mechanic below).
## ===========================================================================
default mc_corruption = 0          # 0 = clean manager, 100 = full predator
default mc_path = "neutral"        # "clean" / "neutral" / "corrupt" (derived)
default mc_debt = 0                 # eddies owed to Finn (if floated the chips)
default _chip_return = "wrap"       # where chip_vendor returns to: "wrap" or "day5"

init python:
    def update_mc_path():
        global mc_path
        if mc_corruption >= 66:
            mc_path = "corrupt"
        elif mc_corruption <= 33:
            mc_path = "clean"
        else:
            mc_path = "neutral"

    def add_corruption(amount):
        global mc_corruption
        mc_corruption = max(0, min(100, mc_corruption + amount))
        update_mc_path()


## ===========================================================================
## MAIN CHARACTER PROFILES
## Lore-grounded Cyberpunk attributes (0-10). corruption is 0-100.
## ===========================================================================

## ---- The Player: "David" (David Martinez) ----------------------------------
## Edgerunners: street kid turned Edgerunner merc, fresh to Maine's crew.
## Strong body (Sandevistan-ready), sharp reflexes, scrappy tech. Loyal, hungry,
## with an empathy that can hold or rot as he runs Rebecca's BD hustle on the side.
default mc_name = "David"
default mc_body = 6
default mc_reflexes = 7   # Sandevistan kid — fast
default mc_int = 5
default mc_technical = 6  # picked up the BD/editing trade running with the crew
default mc_cool = 5
default mc_empathy = 6    # the swing stat; corruption erodes it

## ---- Rebecca ---------------------------------------------------------------
## Edgerunners: short, trigger-happy solo. High body (gorilla-arm chrome),
## high reflexes & cool (gunslinger), lower int, BIG personality.
## Her corruption rises if her chip is hacked.
default reb_body = 8
default reb_reflexes = 9
default reb_int = 4
default reb_technical = 5
default reb_cool = 7
default reb_empathy = 6    # loyal underneath the attitude
default reb_corruption = 0
default reb_chip_implanted = False
default reb_chip_hacked = False     # MC's hack is installed
default reb_chip_active = False      # toggle: is the hack currently ON

## ---- Lucy ------------------------------------------------------------------
## Edgerunners: elite netrunner, quiet, guarded, dreams of the moon.
## Top intelligence/technical, high cool, low body, guarded empathy.
default lucy_body = 4
default lucy_reflexes = 6
default lucy_int = 9       # master netrunner
default lucy_technical = 9
default lucy_cool = 7
default lucy_empathy = 5
default lucy_corruption = 0


## ===========================================================================
## CHARACTER REGISTRY  — drives the phone "DOSSIER" tab.
## Each profile pulls live values via a getter so the UI always shows current.
## ===========================================================================
init python:
    def char_profiles():
        return [
            {
                "key": "grey",
                "name": store.mc_name,
                "role": "Edgerunner  ·  Rebecca's BD Manager  (You)",
                "bio": "Street kid who just patched into Maine's Edgerunner crew. "
                       "Fast, fearless, and in over his head. Rebecca pulled him aside "
                       "to run her braindance hustle on the side — eddies without the "
                       "body count. The chip in your head edits more than video.",
                "stats": {
                    "BODY": store.mc_body, "REFLEXES": store.mc_reflexes,
                    "INTELLIGENCE": store.mc_int, "TECHNICAL": store.mc_technical,
                    "COOL": store.mc_cool, "EMPATHY": store.mc_empathy,
                },
                "corruption": store.mc_corruption,
                "extra": "PATH: " + store.mc_path.upper(),
            },
            {
                "key": "rebecca",
                "name": "Rebecca",
                "role": "Edgerunner (Senior)  ·  BD Idol  ·  Client #1",
                "bio": "Short, loud, trigger-happy gunner — and the seasoned hand who "
                       "pulled the new guy into her braindance hustle. Done with gigs "
                       "that get people killed; wants eddies, passive, and a fanbase of "
                       "simps. Abrasive and mercenary, fiercely loyal once she trusts "
                       "you. Too much heart for this line of work, and she hates that "
                       "you noticed. Maybe more than crew where you're concerned.",
                "stats": {
                    "BODY": store.reb_body, "REFLEXES": store.reb_reflexes,
                    "INTELLIGENCE": store.reb_int, "TECHNICAL": store.reb_technical,
                    "COOL": store.reb_cool, "EMPATHY": store.reb_empathy,
                },
                "corruption": store.reb_corruption,
                "extra": ("CHIP: " + ("HACKED" if store.reb_chip_hacked else "CLEAN")
                          + (" / ON" if store.reb_chip_active else (" / OFF" if store.reb_chip_implanted else ""))
                          if store.reb_chip_implanted else "CHIP: NONE"),
            },
            {
                "key": "lucy",
                "name": "Lucy",
                "role": "Crew Netrunner  ·  Client #2",
                "bio": "Elite netrunner, quiet and guarded — and the one who dragged you "
                       "onto Maine's crew in the first place. Dreams of the Moon and a "
                       "way out of Night City, and runs every gig with that exit in mind. "
                       "Reserved where Rebecca is loud. Trust comes slow, she notices "
                       "everything, and she sees a little of herself in you.",
                "stats": {
                    "BODY": store.lucy_body, "REFLEXES": store.lucy_reflexes,
                    "INTELLIGENCE": store.lucy_int, "TECHNICAL": store.lucy_technical,
                    "COOL": store.lucy_cool, "EMPATHY": store.lucy_empathy,
                },
                "corruption": store.lucy_corruption,
                "extra": "LOCKED" if not store.lucy_unlocked else "ACTIVE CLIENT",
                "locked": not store.lucy_unlocked,
            },
        ]


## ===========================================================================
## REBECCA BD-CHIP MECHANIC
## In her arc, David suggests buying matching BD chip implants. If the player
## chooses to HACK her chip before she implants it, he gains a toggle that
## makes her docile/subservient (better at following film ideas) — at the cost
## of corruption and her empathy/agency. Clean route: she stays her abrasive self.
## ===========================================================================
init python:
    def hack_rebecca_chip():
        store.reb_chip_hacked = True
        store.reb_chip_active = True
        add_corruption(25)
        store.reb_corruption = min(100, store.reb_corruption + 40)
        store.reb_empathy = max(0, store.reb_empathy - 2)

    def install_clean_chip():
        store.reb_chip_hacked = False
        store.reb_chip_active = False
        # a clean implant still slightly professionalizes her
        store.reb_technical = min(10, store.reb_technical + 1)

    def toggle_rebecca_chip():
        ## Only meaningful if the hack is installed.
        if not store.reb_chip_hacked:
            return
        store.reb_chip_active = not store.reb_chip_active
        ## Flipping it on nudges corruption; she remembers being switched.
        if store.reb_chip_active:
            add_corruption(3)

    def reb_is_docile():
        ## True when the hacked chip is implanted AND currently active.
        return store.reb_chip_implanted and store.reb_chip_hacked and store.reb_chip_active
