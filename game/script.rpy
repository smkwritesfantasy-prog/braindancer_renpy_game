## BRAINDANCER MANAGER — story
## The 6-day demo arc. Rebecca = pretend-girlfriend BD idol; player manages her.
## ---------------------------------------------------------------------------

## ---- Characters ------------------------------------------------------------
## reb/lucy use callbacks that show their dialogue portrait on the LEFT.
## mc ("You" = David) uses a callback that shows his face on the RIGHT.
## A global default callback (set in portraits.rpy via config.character_callback)
## hides all portraits for any other speaker.
define reb = Character("Rebecca", who_color="#36e0d8", callback=_reb_cb)
define lucy = Character("Lucy", who_color="#c98fff", callback=_lucy_cb)
define mc = Character("You", who_color="#f5d020", callback=_dave_cb)
define phone = Character("PHONE", who_color="#ff3b3b")
define narrator = Character(None)
define centered = Character(None, what_style="centered_text", window_style="centered_window")


## ---- Background image definitions (exact filenames from project) -----------
## Each is wrapped in bg_fill so it stretches to exactly 1920x1080.
image bg bd_bedroom_morning = Transform("images/bg/bd_bedroom_morning.png", xysize=(1920, 1080))
image bg bd_bedroom_night = Transform("images/bg/bd_bedroom_night.png", xysize=(1920, 1080))
image bg bg_computer_room = Transform("images/bg/bg_computer_room.png", xysize=(1920, 1080))
image bg building_hallway_1 = Transform("images/bg/building_hallway_1.jpeg", xysize=(1920, 1080))
image bg building_hallway_stairs = Transform("images/bg/building_hallway_stairs.jpeg", xysize=(1920, 1080))
image bg computer_screen_2 = Transform("images/bg/computer_screen_2.png", xysize=(1920, 1080))
image bg computer_screen_intro = Transform("images/bg/computer_screen_intro.png", xysize=(1920, 1080))
image bg front_door_apartment_morning = Transform("images/bg/front_door_apartment_morning.png", xysize=(1920, 1080))
image bg lucy_apartment_day = Transform("images/bg/lucy_apartment_day.png", xysize=(1920, 1080))
image bg lucy_apartment_interior = Transform("images/bg/lucy_apartment_interior.jpeg", xysize=(1920, 1080))
image bg lucy_hallway = Transform("images/bg/lucy_hallway.jpg", xysize=(1920, 1080))
image bg lucy_livingroom = Transform("images/bg/lucy_livingroom.jpg", xysize=(1920, 1080))
image bg lucy_window_view = Transform("images/bg/lucy_window_view.jpg", xysize=(1920, 1080))
image bg map_screen = Transform("images/bg/map_screen.webp", xysize=(1920, 1080))
image bg no_tell_motel_bedroom = Transform("images/bg/no_tell_motel_bedroom.jpg", xysize=(1920, 1080))
image bg outside_1 = Transform("images/bg/outside_1.png", xysize=(1920, 1080))
image bg outside_2 = Transform("images/bg/outside_2.png", xysize=(1920, 1080))
image bg reb_apartment_building_day = Transform("images/bg/reb_apartment_building_day.jpg", xysize=(1920, 1080))
image bg reb_apartment_building_night = Transform("images/bg/reb_apartment_building_night.png", xysize=(1920, 1080))
image bg reb_apartment_hall = Transform("images/bg/reb_apartment_hall.png", xysize=(1920, 1080))
image bg reb_bedroom_1 = Transform("images/bg/reb_bedroom_1.jpg", xysize=(1920, 1080))
image bg reb_front_door = Transform("images/bg/reb_front_door.jpg", xysize=(1920, 1080))
image bg reb_living_room = Transform("images/bg/reb_living_room.png", xysize=(1920, 1080))


## ---- Rebecca QUEST-DATE scene art (real backgrounds for each date) ---------
image scene reb_lunch    = Transform("images/scenes/reb_date_lunch.png",   xysize=(1920, 1080))
image scene reb_ramen    = Transform("images/scenes/reb_date_ramen.png",   xysize=(1920, 1080))
image scene reb_gym      = Transform("images/scenes/reb_date_gym.png",     xysize=(1920, 1080))
image scene reb_arcade   = Transform("images/scenes/reb_date_arcade.png",  xysize=(1920, 1080))
image scene reb_rooftop  = Transform("images/scenes/reb_date_rooftop.png", xysize=(1920, 1080))
image scene reb_club     = Transform("images/scenes/reb_date_club.png",    xysize=(1920, 1080))
## Bar / drunk sequence (club night)
image scene reb_bar_1     = Transform("images/scenes/reb_bar_1.png",     xysize=(1920, 1080))
image scene reb_bar_2     = Transform("images/scenes/reb_bar_2.png",     xysize=(1920, 1080))
image scene reb_bar_3     = Transform("images/scenes/reb_bar_3.png",     xysize=(1920, 1080))
image scene reb_drunk_2   = Transform("images/scenes/reb_drunk_2.png",   xysize=(1920, 1080))
image scene reb_drunk_kiss = Transform("images/scenes/reb_drunk_kiss.png", xysize=(1920, 1080))
image scene reb_drunk_carry = Transform("images/scenes/reb_drunk_carry.png", xysize=(1920, 1080))
## Intro cold-open art
image scene reb_intro_gun_1 = Transform("images/scenes/reb_intro_gun_1.png", xysize=(1920, 1080))
image scene reb_intro_gun_2 = Transform("images/scenes/reb_intro_gun_2.png", xysize=(1920, 1080))


## ---- Rebecca sprites (exact filenames) -------------------------------------
## All share the tag 'rebecca' via attributes, so showing a new pose cleanly
## replaces the previous one (no stacked sprites). Show with e.g.:
##   show rebecca excited at sprite_center
## Old-style names (reb_excited_1 etc.) still work and are kept as aliases below.
image rebecca bye = "images/sprites/reb/reb_bye_1.png"
image rebecca compliment = "images/sprites/reb/reb_compliment_1.png"
image rebecca compliment2 = "images/sprites/reb/reb_compliment_2.png"
image rebecca excited = "images/sprites/reb/reb_excited_1.png"
image rebecca greeting = "images/sprites/reb/reb_greeting_1.png"
image rebecca gun_idle = "images/sprites/reb/reb_gun_idle_1.png"
image rebecca gundown_bargain1 = "images/sprites/reb/reb_gundown_bargain1.png"
image rebecca gundown_bargain2 = "images/sprites/reb/reb_gundown_bargain2.png"
image rebecca gundown_farewell = "images/sprites/reb/reb_gundown_farewell.png"
image rebecca gundown_idle1 = "images/sprites/reb/reb_gundown_idle_1.png"
image rebecca gundown_idle2 = "images/sprites/reb/reb_gundown_idle_2.png"
image rebecca gundown_idle3 = "images/sprites/reb/reb_gundown_idle_3.png"
image rebecca pretend = "images/sprites/reb/reb_pretend_1.png"
image rebecca pretend2 = "images/sprites/reb/reb_pretend_2.png"
image rebecca pretend3 = "images/sprites/reb/reb_pretend_3.png"
image rebecca shy = "images/sprites/reb/reb_shy_1.png"
image rebecca shy2 = "images/sprites/reb/reb_shy_2.png"
image rebecca wave = "images/sprites/reb/reb_wave_1.png"
image rebecca wave2 = "images/sprites/reb/reb_wave_2.png"
image rebecca wave3 = "images/sprites/reb/reb_wave_3.png"
image rebecca welcome = "images/sprites/reb/reb_welcome_1.png"


## ---- Lucy full-body sprites (tag: lucy_sp) ---------------------------------
## Shown with:  show lucy_sp idle at sprite_center
image lucy_sp idle        = "images/sprites/lucy/idle.png"
image lucy_sp bossy       = "images/sprites/lucy/bossy.png"
image lucy_sp challenging = "images/sprites/lucy/challenging.png"
image lucy_sp curious     = "images/sprites/lucy/curious.png"
image lucy_sp domineering = "images/sprites/lucy/domineering.png"
image lucy_sp foldedarms  = "images/sprites/lucy/foldedarms.png"
image lucy_sp shy         = "images/sprites/lucy/shy.png"

## ---- Dorio full-body sprites (tag: dorio_sp) ------------------------------
image dorio_sp drink      = "images/sprites/dorio/sports_drink.png"
image dorio_sp dumbbells  = "images/sprites/dorio/sports_dumbbells_workout.png"
image dorio_sp flex       = "images/sprites/dorio/sports_flex.png"
image dorio_sp foldedarms = "images/sprites/dorio/sports_foldedarms.png"
image dorio_sp suited     = "images/sprites/dorio/suited_foldedarms.png"


## ---- Lucy DATE scene art (full CGs) ---------------------------------------
image scene lucy_date_1 = Transform("images/scenes/lucy_date_1.png", xysize=(1920, 1080))
image scene lucy_date_2 = Transform("images/scenes/lucy_date_2.png", xysize=(1920, 1080))
image scene lucy_date_3 = Transform("images/scenes/lucy_date_3.png", xysize=(1920, 1080))
image scene lucy_date_4 = Transform("images/scenes/lucy_date_4.png", xysize=(1920, 1080))
image scene lucy_date_5 = Transform("images/scenes/lucy_date_5.png", xysize=(1920, 1080))
image scene lucy_date_6 = Transform("images/scenes/lucy_date_6.png", xysize=(1920, 1080))


## ---- New location backgrounds (gym, Lucy's place, ramen, club, reb rooms) --
image bg gym_entrance_day   = Transform("images/bg/bg_gym_entrance_day.png",   xysize=(1920, 1080))
image bg gym_entrance_night = Transform("images/bg/bg_gym_entrance_night.png", xysize=(1920, 1080))
image bg gym_main_day       = Transform("images/bg/bg_gym_main_level_day.png", xysize=(1920, 1080))
image bg gym_main_night     = Transform("images/bg/bg_gym_main_level_night.png", xysize=(1920, 1080))
image bg gym_yoga_day       = Transform("images/bg/bg_gym_yoga_level_day.png", xysize=(1920, 1080))
image bg gym_yoga_night     = Transform("images/bg/bg_gym_yoga_level_night.png", xysize=(1920, 1080))
image bg gym_under          = Transform("images/bg/bg_gym_under_level.png",    xysize=(1920, 1080))
image bg gym_bathroom       = Transform("images/bg/bg_gym_bathroom_level.png", xysize=(1920, 1080))
image bg lucy_hallway       = Transform("images/bg/bg_lucy_apartment_hallway.png", xysize=(1920, 1080))
image bg lucy_bedroom       = Transform("images/bg/bg_lucy_bedroom.png",       xysize=(1920, 1080))
image bg lucy_livingroom2   = Transform("images/bg/bg_lucy_livingroom.png",    xysize=(1920, 1080))
image bg ramen_entrance     = Transform("images/bg/bg_ramenshop_entrance.png", xysize=(1920, 1080))
image bg riot_club_bar      = Transform("images/bg/bg_riot_club_bar.png",      xysize=(1920, 1080))
image bg riot_club_ent      = Transform("images/bg/bg_riot_club_ent.png",      xysize=(1920, 1080))
image bg reb_bedroom_new    = Transform("images/bg/bg_reb_bedroom_1.png",      xysize=(1920, 1080))
image bg reb_bedroom_floor  = Transform("images/bg/bg_reb_bedroom_floor_1.png", xysize=(1920, 1080))
image bg reb_bed_1          = Transform("images/bg/reb_bedroom_bed_bg_1.png",  xysize=(1920, 1080))
image bg reb_bed_2          = Transform("images/bg/reb_bedroom_bed_bg_2.png",  xysize=(1920, 1080))
image bg reb_couch_1        = Transform("images/bg/reb_bedroom_couch_bg_1.png", xysize=(1920, 1080))
image bg reb_couch_2        = Transform("images/bg/reb_bedroom_couch_bg_2.png", xysize=(1920, 1080))
image bg ramen_ent_2        = Transform("images/bg/reb_date1_ramen_ent_bg.png", xysize=(1920, 1080))
image bg arcade_bg          = Transform("images/bg/reb_date_arcade_bg.png",    xysize=(1920, 1080))
image bg club_bg            = Transform("images/bg/reb_date_club_bg.png",      xysize=(1920, 1080))
image bg ramen_ent_3        = Transform("images/bg/reb_date_ramen_ent_bg.png", xysize=(1920, 1080))
image bg club_drunk_street  = Transform("images/bg/reb_date_riot_club_drunk_street.png", xysize=(1920, 1080))
image bg rooftop_bg         = Transform("images/bg/reb_date_rooftop_bg.png",   xysize=(1920, 1080))

## Legacy single-name aliases (so existing show reb_* lines keep working).
image reb_bye_1 = "images/sprites/reb/reb_bye_1.png"
image reb_compliment_1 = "images/sprites/reb/reb_compliment_1.png"
image reb_compliment_2 = "images/sprites/reb/reb_compliment_2.png"
image reb_excited_1 = "images/sprites/reb/reb_excited_1.png"
image reb_greeting_1 = "images/sprites/reb/reb_greeting_1.png"
image reb_gun_idle_1 = "images/sprites/reb/reb_gun_idle_1.png"
image reb_gundown_bargain1 = "images/sprites/reb/reb_gundown_bargain1.png"
image reb_gundown_bargain2 = "images/sprites/reb/reb_gundown_bargain2.png"
image reb_gundown_farewell = "images/sprites/reb/reb_gundown_farewell.png"
image reb_gundown_idle_1 = "images/sprites/reb/reb_gundown_idle_1.png"
image reb_gundown_idle_2 = "images/sprites/reb/reb_gundown_idle_2.png"
image reb_gundown_idle_3 = "images/sprites/reb/reb_gundown_idle_3.png"
image reb_pretend_1 = "images/sprites/reb/reb_pretend_1.png"
image reb_pretend_2 = "images/sprites/reb/reb_pretend_2.png"
image reb_pretend_3 = "images/sprites/reb/reb_pretend_3.png"
image reb_shy_1 = "images/sprites/reb/reb_shy_1.png"
image reb_shy_2 = "images/sprites/reb/reb_shy_2.png"
image reb_wave_1 = "images/sprites/reb/reb_wave_1.png"
image reb_wave_2 = "images/sprites/reb/reb_wave_2.png"
image reb_wave_3 = "images/sprites/reb/reb_wave_3.png"
image reb_welcome_1 = "images/sprites/reb/reb_welcome_1.png"


## ===========================================================================
## START
## ===========================================================================
label start:
    $ day = 1
    $ time_block = 0
    $ refresh_time_name()
    $ quests_visible = False
    $ quest_done = {}
    $ rebuild_quest_log()

    jump day1_morning


## ===========================================================================
## DAY 1 — Gun-threat cold open, exposition, tutorial, then first content.
## Rebecca breaks into your apartment and "interviews" you at gunpoint.
## ===========================================================================
label day1_morning:
    scene black with fade
    $ quests_visible = False
    scene bg bd_bedroom_morning with dissolve
    $ show_atmosphere("warm")

    narrator "Morning bleeds through the blinds of your apartment. Megabuilding H10. Home, since Mom."
    $ set_dave_mood("sleepy")
    mc "...Five more minutes. Or five more years."

    narrator "Your holo buzzes. Then buzzes again. Then a fist hits the door like it's got a grudge."
    $ set_dave_mood("confused")
    mc "(Only one person on the crew knocks like she's trying to start a fight with the door.)"

    ## --- The cold open: senior crewmate Rebecca, already inside, messing around. --
    scene scene reb_intro_gun_1 with dissolve
    $ show_atmosphere("flare")
    $ set_reb_mood("winking")
    reb "Rise and SHINE, rookie. Door was basically open. You really oughta fix that lock — anybody could walk in. See?"

    $ set_dave_mood("scared")
    mc "(Rebecca. Of course it's Rebecca. Twirling a pistol in my doorway at the crack of dawn.)"
    $ set_dave_mood("angry")
    mc "Becca, it's early and you're waving a gun around my apartment. Again."

    scene scene reb_intro_gun_2 with dissolve
    $ set_reb_mood("laughing")
    reb "And YOU still flinch when I do it. Cute. You'll grow out of that — or you won't, and the city'll do it for ya."
    reb "Relax, safety's on. Probably. Get up — I'm not here to shoot you, I'm here to make you RICH. Sorta. Eventually."

    ## Holster away — back to the room with full-body sprites (no CG underneath).
    scene bg bd_bedroom_morning with dissolve
    $ show_atmosphere("warm")
    show rebecca gun_idle at sprite_center with dissolve

    menu:
        "How do you answer the crew's veteran?"

        "\"Whatever it is, I'm in. You've never steered me wrong.\"":
            $ social += 1
            $ set_dave_mood("happy")
            mc "If it's you asking? I'm in. You've kept me alive this far — that's a better record than I've got."
            show rebecca gundown_bargain1 at sprite_center with dissolve
            reb "See, THAT'S why I like you, kid. Loyal to a fault. Gonna get you killed one day. Not on my watch, though."

        "\"You're the senior here. So why come to the new guy?\"":
            $ tech += 1
            $ set_dave_mood("confused")
            mc "You've been doing this since before I knew what a Sandevistan was. Plenty of crew with more hours than me. Why ME?"
            show rebecca excited at sprite_center with dissolve
            reb "HA! He's got questions. Good. Means you're thinkin', not just shootin'. I'll get to that — siddown."
            show rebecca gundown_bargain1 at sprite_center with dissolve

        "Say nothing. Just stare at her until she explains.":
            $ creative += 1
            $ set_dave_mood("smug")
            mc "(Say nothing. Just look at her. She always cracks and starts talking first.)"
            show rebecca gundown_idle1 at sprite_center with dissolve
            reb "...Ugh, the silent stare. Maine does that too, y'know. You been pickin' up his tricks? Fine. FINE. I'll talk."

    ## --- Gun goes away. The pitch begins. ---------------------------------
    show rebecca gundown_idle2 at sprite_center with dissolve
    reb "Look — you're green, but you're not stupid, and Maine vouches for you. On this crew that's worth more than eddies. So I trust you. Don't make it weird."

    mc "...Okay. I'm listening. What's the job?"

    show rebecca gundown_bargain2 at sprite_center with dissolve
    reb "Not a job-job. No guns. Well — fewer guns. Siddown, 'cause I only pitch this once."

    ## --- EXPOSITION: shared history, why him, what she wants --------------
    scene bg bd_bedroom_morning with dissolve
    $ show_atmosphere("warm")
    show rebecca gundown_idle3 at sprite_center with dissolve

    reb "You've been runnin' with us, what, a couple weeks? And you already got an EYE. The way you frame a BD feed mid-run? That's talent, rookie."
    reb "Plus I did my homework. Word is you slung XBDs back at that fancy Arasaka school. You KNOW braindance — the dirty kind, the kind that sells."

    mc "(She's not wrong. Edited and pushed chips to get Mom's bills paid. Turns out the worst thing I ever did is the one skill worth eddies.)"
    mc "So that's why you came to me. The BD background."

    show rebecca compliment at sprite_center with dissolve
    reb "That, and 'cause you're crew and I can't do this with someone I don't trust. Lucy's the one who dragged you in, and Lucy doesn't vouch for gonks. So. Here we are."

    mc "Do WHAT, exactly?"

    show rebecca excited at sprite_center with dissolve
    reb "Here's the dream, choom. I been doin' this longer than you've been shavin'. Seen too many runs go bad. Watched people I love bleed out over a paycheck."
    reb "I'm DONE with gigs that get people killed. I want EDDIES. Passive ones. The kind you don't catch a bullet for."

    mc "Braindance. You want to be a BD idol."

    show rebecca compliment2 at sprite_center with dissolve
    reb "Bingo. People jack into a chip and live the date through your eyes — MY voice, MY vibe, MY everything."
    reb "Lonely corpos, broke gonks, simps with more eddies than sense. They'll pay to pretend I'm theirs."
    reb "And YOU — you point the chip-cam, you tell me what content slaps, you run the account. I get famous, we split the eddies. Side hustle. Off the books from Maine, got it?"

    mc "Pretend girlfriend. Sold through your point of view. Managed by me. While we're still pulling crew jobs."
    reb "Now you're cookin'. Look, I'm trustin' the NEW guy with this 'cause I got a feeling about you. Don't make me regret it. So? You in, or do I find some other edgerunner with a good eye and a pretty face?"

    ## --- TUTORIAL: player gives advice; game explains its systems ---------
    show rebecca gundown_idle1 at sprite_center with dissolve
    reb "But first — convince me you actually GET this racket. What's your big-brain advice, manager?"

    menu:
        "What advice do you give Rebecca?"

        "\"Start small and consistent. Pictures daily, build a base, THEN sell videos.\"":
            $ creative += 2
            $ reb_trust += 3
            mc "Start small. Cheap pic drops, every single day — that builds a loyal base."
            mc "Once they're hooked, THEN we sell the big braindance videos. That's where the real eddies are."
            show rebecca compliment at sprite_center with dissolve
            reb "Slow burn. Patient. I hate it... but it's smart. Fine."

        "\"Lean into the rude-but-lovable angle. Simps love a girl who insults them.\"":
            $ social += 2
            $ reb_heat += 3
            mc "Honestly? Lean into the attitude. Be mean to them. Insult them. They'll LOVE it."
            mc "A girl who threatens you and calls you a gonk? That's a whole market. Trust me."
            show rebecca excited at sprite_center with dissolve
            reb "...You're telling me being myself is the strategy? Choom, I was BORN for this."

        "\"Mystery sells. Stay anonymous, never show your real life, let them imagine.\"":
            $ tech += 2
            $ reb_fame += 2
            mc "Mystery. Never show your real life, your real name, where you live. Let them imagine the rest."
            mc "The less they know, the more they project. Anonymity is the product."
            show rebecca gundown_idle2 at sprite_center with dissolve
            reb "Smart. Keeps me safe AND keeps 'em thirsty. I knew there was a brain in there somewhere."

    ## --- Tutorial system explainer (HUD walk-through) ---------------------
    show rebecca gundown_idle3 at sprite_center with dissolve
    reb "Alright. You're hired. Try not to make it weird. Here's how this is gonna run."

    $ quests_visible = True
    $ rebuild_quest_log()
    $ renpy.notify("HUD online. Quest Log: top-right.")

    reb "Top-right's your QUEST LOG. Little checklist. Knock 'em off and new ones open up each day."
    reb "Top-left's the important stuff — what DAY it is, the time, your EDDIES, and your energy."

    mc "(Day's split into Morning, Evening, Night. Sleep at night, energy resets, next day's jobs unlock.)"

    show rebecca compliment2 at sprite_center with dissolve
    reb "You wanna find me? Don't just sit on your bunk. EXIT your apartment, hit the CITY MAP, click wherever I'm at."
    reb "I don't wait around between gigs, choom. I move. Bar, alley, motel, wherever the shot is."

    mc "(Two kinds of content: PICS are quick — pick a vibe, post it, fans tick up.)"
    mc "(VIDEOS are the big production — a full braindance shoot. Way more fans and fame, but they cost a real session.)"

    show rebecca gundown_bargain1 at sprite_center with dissolve
    reb "Watch my numbers. FANS is reach. FAME is clout. HEAT is how thirsty they are."
    reb "And TRUST — that's me an' you. Push me right, I go from your CLIENT, to a REGULAR, to a PARTNER, to a full-blown STAR."
    reb "Screw me over, that number tanks, and I remember. I always remember."

    mc "Understood. Build slow, keep you safe, hit the targets."

    show rebecca excited at sprite_center with dissolve
    reb "Tutorial's over. We start NOW. Meet me down at the street — I scoped a spot for our first shoot."
    show rebecca gundown_farewell at sprite_center with dissolve
    reb "Don't keep me waiting. I get bored. When I get bored, I get shooty."
    hide rebecca with dissolve

    $ complete_quest("d1_meet")
    $ show_atmosphere("warm")

    ## Hand control to navigation. First meeting is OUTSIDE, not her apartment.
    jump go_outside


## ---------------------------------------------------------------------------
## Day 1 first shoot — happens OUTSIDE (street), then a second spot.
## Locations vary; never Lucy's places.
## ---------------------------------------------------------------------------
label travel_to_rebecca:
    ## Day 1 routes to the varied first-day locations.
    if day == 1 and not is_quest_done("d1_pics"):
        jump day1_firstshoot
    ## Later days handled by the per-day go_outside_dayN labels.
    jump reb_default_visit


label day1_firstshoot:
    window hide
    ## --- Location 1: out on the street -----------------------------------
    ## Point-and-click: arrive, see Rebecca at a distance, click her to walk up.
    call approach("bg outside_1", "rebecca", "wave", "Rebecca", atmos="warm")

    scene bg outside_1 with dissolve
    $ show_atmosphere("warm")
    narrator "Street level, Night City humming around you. Different kind of work than the last gig you ran with the crew — same streets, no bullets. For once."

    show fx_shadow at sprite_shadow_under zorder 1
    show rebecca wave at sprite_center with dissolve
    reb "There he is! Took you long enough. I was THIS close to startin' without you."

    show rebecca greeting at sprite_center with dissolve
    mc "First rule of BD idol work — we don't shoot in a sad little apartment. Location sells the fantasy."
    mc "Today: gritty street date. Real Night City. The fans eat up 'authentic.'"

    show rebecca happy at sprite_center with dissolve
    reb "...Huuh. You actually know this racket. Color me surprised, manager."

    mc "It's my job to know. You bring the face, I bring the plan. Now let's move."

    show rebecca excited at sprite_center with dissolve
    reb "Ha — okay, okay. Lead the way, boss. This better be good."

    call date_quest("lunch", "d1_morning")
    call advance_time   # -> evening

    ## --- Day 1 evening: buy + install the BD chips (blank, no hack yet) ---
    show rebecca compliment at sprite_center with dissolve
    mc "Before we go further — if we ever want to scale past pics to a real braindance, we need matching BD chips. Yours records your POV, mine syncs to direct."
    show rebecca pretend at sprite_center with dissolve
    reb "A chip in my skull wired to YOU? ...Bold first-date energy, manager. But the eddies don't lie. There's a ripperdoc I trust — Finn. Let's go get fitted."
    mc "(Smart to lock the hardware in early. We can decide what we shoot with it later.)"

    call advance_time   # -> night (head to Finn)
    ## Buy + install the pair. Chip goes in BLANK — the hack/clean call comes later.
    call chip_install_flow

    ## --- Day 1 night: arcade date ---------------------------------------
    call approach("bg_mk club", "rebecca", "excited", "Rebecca", atmos="night")
    scene scene reb_arcade with dissolve
    $ show_atmosphere("night")
    $ set_reb_mood("excited")
    reb "Chip's seated and my skull's still in one piece. Celebration: I destroy you at every cabinet in this arcade while you film it."
    reb "Cute gamer-girlfriend content. The simps love a girl who trash-talks."
    call date_quest("arcade", "d1_night")
    $ complete_quest("d1_pics")
    call advance_time   # -> next morning

    scene bg bd_bedroom_night with dissolve
    $ show_atmosphere("night")
    show rebecca gundown_farewell at sprite_center with dissolve
    reb "Not bad for day one, manager. Chip's in, numbers are twitchin'. Get some sleep. Tomorrow we keep buildin'."
    hide rebecca with dissolve

    jump day_wrap


## Fallback generic visit (used if player revisits Rebecca's pin off-script).
label reb_default_visit:
    window hide
    scene bg reb_living_room with dissolve
    $ show_atmosphere("warm")
    show rebecca gundown_idle1 at sprite_center with dissolve
    reb "Nothin' new right now, choom. Come back when there's a job on the board."
    hide rebecca with dissolve
    jump go_outside


## ===========================================================================
## DAY WRAP / DISPATCH — between-day beat where you "manage" the account.
## ===========================================================================
label day_wrap:
    $ quests_visible = True

    ## If we've rolled to a new morning, route to the right day.
    if time_block == 0:
        scene bg bd_bedroom_morning with dissolve
        narrator "A new day in Night City. Rebecca's numbers ticked up overnight."
        narrator "Fans: [reb_fans]   Fame: [reb_fame]   Trust: [reb_trust]   Stage: [reb_stage]"

        if day == 2:
            jump day2
        elif day == 3:
            jump day3
        elif day == 4:
            jump day4
        elif day == 5:
            jump day5
        elif day == 6:
            jump day6
        else:
            jump sandbox

    ## Otherwise sleep to push to next morning.
    scene bg bd_bedroom_night with dissolve
    $ show_atmosphere("night")
    narrator "Nothing left to shoot tonight. You crash."
    call advance_time
    jump day_wrap


## ===========================================================================
## DAY 2 — Two more pic quests (morning + night).
## ===========================================================================
label day2:
    call txt("Rebecca", "New day, new thirst traps. Get over here.", "winking")
    jump go_outside_day2

label go_outside_day2:
    call apartment_hub
    if _return == "wait":
        call advance_time
        jump go_outside_day2
    call front_door
    if _return == "inside":
        jump go_outside_day2
    call city_map
    if _return != "rebecca":
        jump go_outside_day2

    call approach("bg outside_2", "rebecca", "welcome", "Rebecca", atmos="warm")
    scene bg outside_2 with dissolve
    $ show_atmosphere("warm")
    show fx_shadow at sprite_shadow_under zorder 1
    show rebecca welcome at sprite_center with dissolve
    reb "Day two! Different block, different backdrop. Variety keeps the simps refreshing."
    reb "I had ideas in the shower. Expensive ideas. New scenery, same gorgeous me."
    reb "Today's set's the crew gym. Sweaty, strong, 'gym girlfriend' energy. Dorio lets me shoot there if I don't break her stuff."

    ## --- Dorio cameo: she's training at the gym when you arrive ----------
    scene bg gym_main_day with dissolve
    $ show_atmosphere("cool")
    show dorio_sp foldedarms at dorio_left with dissolve
    $ set_dorio_mood("smug")
    dorio "Rebecca. You brought the rookie. This the cameraman you keep stealin'?"
    show rebecca excited at sprite_right with dissolve
    reb "MY cameraman, Dorio. Hands off, he's got a job. We're shootin', not sparrin'."
    show dorio_sp flex at dorio_left with dissolve
    $ set_dorio_mood("laughing")
    dorio "Relax. I'm not pokin' your toy. Though..."
    $ set_dorio_mood("happy")
    dorio "Rookie. You ever want to learn which end of a fist to be on, you know where the gym is. Any night she doesn't need you."
    $ set_dave_mood("shy")
    mc "(Rebecca's giving me a look that could strip paint. ...Noted.)"
    show rebecca angry at sprite_right with dissolve
    reb "He's BUSY. C'mon, cameraman, before she recruits you. Lights, angles, GO."
    show dorio_sp foldedarms at dorio_left with dissolve
    $ set_dorio_mood("winking")
    dorio "Offer stands, kid. Don't let her work you to death."
    hide dorio_sp with dissolve
    show rebecca welcome at sprite_center with dissolve
    reb "Ignore her. Big arms, no patience. Now make me look incredible."

    call date_quest("gym", "d2_morning")
    call advance_time   # -> night

    ## --- Day 2 night: ramen-stall date ----------------------------------
    scene scene reb_ramen with dissolve
    $ show_atmosphere("night")
    $ set_reb_mood("happy")
    reb "2am ramen stall. Lanterns, steam, grease. We're sellin' 'down-to-earth girlfriend' tonight — the fans trust real."
    reb "Plus I'm actually starvin'. Shoot fast, manager, before I inhale the set."
    call date_quest("ramen", "d2_night")
    $ complete_quest("d2_build")
    call advance_time   # -> next day

    scene bg bd_bedroom_night with dissolve
    $ show_atmosphere("night")
    show rebecca gundown_farewell at sprite_center with dissolve
    reb "Good haul today. Get some rest — tomorrow we celebrate properly. Club. Drinks. The works."
    hide rebecca with dissolve
    jump day_wrap


## ===========================================================================
## DAY 3 — Hack decision (morning), then the club celebration: bar -> dance ->
## carry home -> kiss.
## ===========================================================================
label day3:
    call txt("Rebecca", "Tonight we CELEBRATE. Club Riot. Wear somethin' that films good. Don't be late, manager.", "excited")
    jump go_outside_day3

label go_outside_day3:
    call apartment_hub
    if _return == "wait":
        call advance_time
        jump go_outside_day3
    call front_door
    if _return == "inside":
        jump go_outside_day3
    call city_map
    if _return != "rebecca":
        jump go_outside_day3

    ## --- Day 3: before heading out, David sits with the blank chip -------
    call chip_hack_decision

    ## --- Day 3 night: CLUB celebration — bar, dance, carry home, kiss ----
    call reb_club_night

    $ complete_quest("d3_build")
    call advance_time
    jump day_wrap


## Callable wrapper: run the whole vendor + clean/hack decision, then RETURN
## to the caller (legacy day-5 path).
label chip_vendor_flow:
    $ _chip_return = "club"
    call chip_vendor
    return


## Variant entry: buy the chip mid-Day-5, then continue the shoot.
label chip_vendor_before_shoot:
    $ _chip_return = "day5"
    jump chip_vendor

label day5_continue:
    scene bg reb_apartment_building_day with dissolve
    show rebecca wave at sprite_center with dissolve
    reb "FINALLY. Okay. NOW we go up and make some eddies. C'mon."
    jump day5_shoot_body


## ===========================================================================
## CHIP INSTALL (Day 1) — buy the matched BD pair from Finn and install
## Rebecca's BLANK. No hack/clean decision yet; that comes later (Day 3),
## once David has the blank chip on his deck before the big shoot.
## ===========================================================================
label chip_install_flow:
    window hide
    scene bg_mk ripperdoc with dissolve
    $ show_atmosphere("cool")
    narrator "Finn's clinic. Antiseptic and hot solder. Tools you don't want to think about."

    show npc finn at sprite_center with dissolve
    finn "You two. Rebecca said you'd be buyin' a matched BD pair. Surgical-grade, paired sync. Six hundred eddies. No haggling."

    menu:
        "Buy the BD chip pair? (€600)"

        "Pay full price. (€600)" if eddies >= 600:
            $ eddies -= 600
            finn "Smart. Cheap chrome cooks your brain. These won't."

        "Try to talk him down.":
            show npc finn at sprite_center with dissolve
            if social >= 3:
                finn "...You carry yourself like someone who knows the scene. Five-fifty. Final."
                if eddies >= 550:
                    $ eddies -= 550
                    mc "Deal."
                else:
                    $ mc_debt += 550
                    $ renpy.notify("Finn floated you the chips. DEBT: %d€" % mc_debt)
            else:
                finn "...No. Six hundred or walk."
                if eddies >= 600:
                    $ eddies -= 600
                else:
                    $ mc_debt += 600
                    $ renpy.notify("Finn floated you the chips. DEBT: %d€" % mc_debt)

    $ renpy.notify("BD chip pair acquired.")
    finn "Hers goes in now — blank. Yours is keyed to you. She jacks in, you sync, and you're live."
    hide npc with dissolve

    ## Rebecca gets hers seated (blank). David keeps the paired blank too.
    scene bg reb_apartment_hall with dissolve
    $ show_atmosphere("cool")
    show rebecca shy at sprite_center with dissolve
    $ set_reb_mood("shy")
    reb "Okay. It's in. Feels weird — like there's a door in my head that wasn't there this mornin'."
    $ set_dave_mood("confused")
    mc "(Her chip's seated. Blank. Mine's paired to it. ...Whatever I'd ever do to it, I'd do before a shoot. Not tonight.)"
    $ set_reb_mood("happy")
    reb "Quit makin' that face, manager. We bought toys, now let's go PLAY. Arcade. Move."
    $ reb_chip_implanted = True
    hide rebecca with dissolve
    return


## ===========================================================================
## CHIP HACK DECISION (Day 3) — the morning of the club celebration, David
## has Rebecca's blank chip on his deck. Corrupt it or leave it clean.
## ===========================================================================
label chip_hack_decision:
    window hide
    scene bg bg_computer_room with dissolve
    $ show_atmosphere("night")
    $ set_dave_mood("confused")
    mc "(Her chip's blank on my deck. Tonight we celebrate, then in two days we shoot the premium video. If I'm gonna touch this code, it's now.)"
    $ set_dave_mood("disgusted")
    mc "(A compliance subroutine. She'd follow my direction. Never argue a shot. Never push back.)"
    $ set_dave_mood("sad")
    mc "(Or I leave it clean. She stays exactly who she is. Loud. Difficult. Hers.)"

    menu:
        "What do you do with Rebecca's chip?"

        "Leave it clean. She's a person, not a puppet.":
            $ install_clean_chip()
            $ add_corruption(-5)
            $ inv_add("bd_chip_clean", 1)
            $ set_dave_mood("happy")
            mc "(...No. She trusts me to manage her, not to rewrite her. Clean.)"
            $ renpy.notify("Clean chip. Rebecca stays herself.")

        "Hack it. A subroutine to make her... easier to direct.":
            $ hack_rebecca_chip()
            $ inv_add("bd_chip_hacked", 1)
            $ set_dave_mood("smug")
            mc "(Just a nudge. Compliance. She'll thank me when the numbers spike.)"
            mc "(...I can toggle it. On for shoots, off the rest. She'll never know.)"
            $ renpy.notify("Compliance subroutine installed. Toggle it in NEURAL LINK > DOSSIER.")

    $ complete_quest("d2_chips")
    return


## ===========================================================================
## (legacy) TECH SHOP VENDOR — kept for the Day-5 fallback path.
## ===========================================================================
label chip_vendor:
    window hide
    scene bg_mk ripperdoc with dissolve
    $ show_atmosphere("cool")
    narrator "Finn's clinic. Smells of antiseptic and hot solder. Tools you don't want to think about."

    show npc finn at sprite_center with dissolve
    finn "You're the manager. Rebecca pinged me. Said you'd be buying a matched BD pair."
    finn "Two chips, surgical-grade, paired sync. Top shelf. Six hundred eddies. No haggling."

    menu:
        "Buy the BD chip pair? (€600)"

        "Pay full price. (€600)" if eddies >= 600:
            $ eddies -= 600
            finn "Smart. Cheap chrome cooks your brain. These won't."
            jump chip_vendor_handle

        "Try to talk her down.":
            show npc finn at sprite_center with dissolve
            finn "...You're cute. The answer's still no. But—"
            if social >= 3:
                finn "—you carry yourself like someone who knows the scene. Five-fifty. Final."
                if eddies >= 550:
                    $ eddies -= 550
                    mc "Deal."
                    jump chip_vendor_handle
                else:
                    jump chip_vendor_credit
            else:
                finn "—no. Six hundred or walk."
                if eddies >= 600:
                    $ eddies -= 600
                    jump chip_vendor_handle
                else:
                    jump chip_vendor_credit

        "Not yet. (leave)":
            if _chip_return == "day5" or _chip_return == "club":
                finn "Rebecca's waitin' on you RIGHT NOW, choom. Quit stallin' — yes or no."
                jump chip_vendor
            finn "Door's behind you. Chips'll be here. Rebecca won't wait forever, though."
            jump day_wrap


## Can't afford it — Finn extends credit (keeps the story moving, adds debt hook).
label chip_vendor_credit:
    show npc finn at sprite_center with dissolve
    finn "...Short on eddies, huh. Tch."
    finn "Tell you what. Rebecca vouched for you, so I'll float you the chips. You owe me."
    finn "Don't make me come collecting. I know where your little apartment is."
    $ eddies = max(0, eddies)
    $ mc_debt += 600
    $ renpy.notify("Finn floated you the chips. DEBT: %d€" % mc_debt)
    jump chip_vendor_handle


## --- Chip in hand: the clean-vs-hack decision (legacy day-5 path) -----------
label chip_vendor_handle:
    $ renpy.notify("BD chip pair acquired.")
    finn "Yours is keyed to you. Hers is blank until she jacks in. Don't lose 'em."
    hide npc with dissolve
    $ reb_chip_implanted = True
    call chip_hack_decision

    ## Return to wherever we came from.
    if _chip_return == "day5":
        $ _chip_return = "wrap"
        jump day5_continue
    elif _chip_return == "club":
        $ _chip_return = "wrap"
        return
    jump day_wrap


## ===========================================================================
## CLUB NIGHT — the club date, then it spills into a drunk after-party at the
## bar. Rebecca gets loaded, the night gets honest, and there's a KISS choice.
## Called from Day 2 night. Tone shifts on whether her chip is hacked.
## ===========================================================================
label reb_club_night:
    window hide

    ## --- 1) The bar FIRST: she needs a few to loosen up ----------------
    scene scene reb_bar_1 with dissolve
    $ show_atmosphere("night")
    $ set_reb_mood("happy")
    reb "Before you point that cam at me — a girl does NOT dance sober, manager. Bar. Now. We warm up proper."
    $ set_dave_mood("happy")
    mc "(She orders the first round before we've even found a booth. One drink turns into three.)"

    scene scene reb_bar_2 with dissolve
    $ set_reb_mood("winking")
    reb "Y'know what your problem is, choom? You're TOO careful. Always pointin' the cam, never... in the shot."
    $ set_dave_mood("shy")
    mc "Somebody's gotta run the production. That's the job."
    $ set_reb_mood("laughing")
    reb "Booo. The JOB. Drink with me, loosen up — THEN we shoot. That's an ORDER from your talent."

    scene scene reb_bar_3 with dissolve
    $ set_reb_mood("excited")
    reb "Okay. OKAY. The good stuff's in my blood now and the bass is callin'. NOW I can dance. C'mon, cam up — let's give 'em a show."
    $ set_dave_mood("happy")
    mc "(Three drinks deep and glowing. THIS is the version of her the lens loves. Time to move.)"

    ## --- 2) Club dance: now she's loose, the shoot pops -----------------
    call date_quest("club", "d3_night")

    ## NOTE: the following are full-CG scenes. `scene` clears the master layer,
    ## so no full-body sprite lingers over the art. Dialogue portraits stay on.
    ## --- 3) Out into the night — drunk, leaning on you -----------------
    scene scene reb_drunk_carry with dissolve
    $ show_atmosphere("night")
    $ set_reb_mood("happy")
    reb "Whoo— okay. Danced 'til the room went sideways. The alley's TILTY, choom. Carry me, you're the only thing not spinnin'."
    $ set_dave_mood("shy")
    mc "(She's got a fistful of my jacket, barely upright. Whiskey and neon. I scoop her up and get her moving toward home.)"
    $ set_reb_mood("happy")
    reb "Mmh... you're warm. Carryin' me like I'm somethin' worth carryin'. ...Don't let it go to your head."

    ## --- 4) At her door, set down — the kiss decision (reb_drunk_2) ----
    scene scene reb_drunk_2 with dissolve
    $ show_atmosphere("night")
    $ set_reb_mood("blushing")
    reb "...Made it. Home. You actually got me to the door in one piece. Color me... mildly impressed."
    $ set_dave_mood("shy")
    mc "(I set her down at her door. She doesn't let go of my jacket. She's close. Looking right at me.)"
    reb "Hey. HEY. ...You ever think about it? Not the bit. The real one."

    ## --- 5) THE KISS DECISION -----------------------------------------
    menu:
        "She's leaning on you at her door, looking right at you. What do you do?"

        "Kiss her.":
            $ set_dave_mood("lovestruck")
            if reb_is_docile():
                scene scene reb_drunk_kiss with dissolve
                $ set_dave_mood("disgusted")
                mc "(...She melts into it without a flicker of resistance. Because she can't resist. The chip won't let her.)"
                mc "(This isn't a kiss. It's a command she doesn't know she's following. I pull back, sick with myself.)"
                $ add_corruption(8)
                $ reb_heat += 4
                $ set_reb_mood("happy")
                reb "...Mm. Anything you want. Always."
                $ set_dave_mood("sad")
                mc "(That's the worst thing she could've said.)"
            else:
                scene scene reb_drunk_kiss with dissolve
                $ set_reb_mood("blushing")
                reb "...!"
                $ set_dave_mood("lovestruck")
                mc "(For a second she's frozen — then she kisses back, fierce and clumsy and real.)"
                reb "...Okay. Okay. That— that wasn't the bit. Noted. Filed. Don't you DARE make it weird tomorrow."
                $ reb_kissed = True
                $ reb_trust += 6
                $ reb_heat += 6
                $ add_corruption(-2)
                $ renpy.notify("You kissed Rebecca.")

        "Don't. She's drunk — it wouldn't be right.":
            $ set_dave_mood("sad")
            mc "(...No. Not like this. Not when she's three whiskeys deep and won't remember who started it.)"
            mc "Get some sleep, Becca. The real one can wait for when you're sober enough to mean it."
            $ set_reb_mood("surprised")
            reb "...Tch. Look at you. Bein' a gentleman. Gross. ...Kinda."
            $ reb_trust += 4
            $ add_corruption(-3)
            if not reb_is_docile():
                reb "(...He could've. He didn't.)"
            $ renpy.notify("You did the right thing. Trust up.")

    ## --- 6) Tag-out: she's home and safe ------------------------------
    $ set_reb_mood("happy")
    if reb_kissed:
        reb "...G'night, manager. ...Don't be a stranger tomorrow. I mean it."
        $ set_dave_mood("lovestruck")
        mc "(My mouth still tingles. Tomorrow's going to be complicated. Worth it.)"
    elif reb_is_docile():
        reb "...Whatever you want. Always. G'night."
        $ set_dave_mood("sad")
        mc "(She'd have let me do anything tonight. That's exactly why I couldn't.)"
    else:
        reb "...G'night, gonk. Tell anyone I leaned on ya and I'll deny it to my grave."
        $ set_dave_mood("happy")
        mc "(Whatever this is turning into, it's not in the contract. And I'm okay with that.)"

    $ _hide_all_portraits()
    return


## ===========================================================================
## DAY 4 — The morning after the kiss. Rebecca goes silent (shy). David worries,
## goes to her place. She answers the door at gunpoint by reflex, realizes it's
## him, gets shy, invites him in. They head up to the rooftop (her idea), then
## back down to her bedroom — and decide to shoot the premium video stream.
## ===========================================================================
label day4:
    ## --- Morning: no message. The silence is loud. ----------------------
    scene bg bd_bedroom_morning with dissolve
    $ show_atmosphere("warm")
    $ set_dave_mood("confused")
    mc "(Morning. ...Nothing. No ping, no 'get over here,' no thirst-trap brief. Rebecca ALWAYS messages by now.)"
    $ set_dave_mood("sad")
    mc "(Did I screw it up? The club. The... the thing at the club. Is she pissed? Is she freaked?)"

    call advance_time   # -> evening, still nothing
    scene bg bd_bedroom_night with dissolve
    $ show_atmosphere("night")
    $ set_dave_mood("sad")
    mc "(Evening now. Still radio silence. All day. This isn't like her at all.)"
    mc "(...Screw it. I'm not gonna sit here spiraling. I'm going over there. I have to know.)"

    ## one timid text finally arrives as he's leaving
    call txt("Rebecca", "...hey. sorry. been weird today. it's not you. ...ok it's kinda you. come over? if you want. whatever.", "shy")
    $ set_dave_mood("surprised")
    mc "(That's the least Rebecca text Rebecca's ever sent. Something's really up. I'm going.)"

    ## --- Travel to her place --------------------------------------------
    call advance_time   # -> night
    scene bg reb_apartment_building_night with dissolve
    $ show_atmosphere("night")
    narrator "Her building. The lift smells of ozone and someone else's cigarettes. Her floor. Her door."

    ## --- The gunpoint mishap at the door --------------------------------
    scene bg reb_front_door with dissolve
    $ set_dave_mood("confused")
    mc "(I knock. Footsteps. A pause too long. Then—)"

    scene scene reb_intro_gun_1 with dissolve
    $ show_atmosphere("flare")
    reb "DON'T move. Whoever you are, you picked the wrong door, choom. I will paint this hallway with—"
    $ set_dave_mood("scared")
    mc "BECCA—! It's me! It's ME, it's the manager, don't—!"

    scene scene reb_intro_gun_2 with dissolve
    $ set_reb_mood("surprised")
    reb "...!! ...You— oh. OH. Hh. ...It's you."
    narrator "The barrel drops. So does the breath she was holding."
    $ set_reb_mood("shy")
    reb "...Of course I answer the door heatpacked, I'm not an IDIOT, I— ...you scared me. Don't— don't just KNOCK like that."
    $ set_dave_mood("happy")
    mc "(Gun's down. Her hands are shaking just a little. So are mine.)"
    mc "I texted. You said come over. ...You okay, Becca?"
    $ set_reb_mood("blushing")
    reb "...Yeah. No. ...C'mon. Get in here before my neighbor calls Trauma Team. Don't make it a thing."

    ## --- Inside: shy, the air thick with the un-discussed kiss -----------
    scene bg reb_living_room with dissolve
    $ show_atmosphere("night")
    show rebecca shy at sprite_center with dissolve
    $ set_reb_mood("shy")
    reb "So. I ghosted you all day. ...I know. I'm not good at the after part. The club, the— look, I don't DO the soft stuff, okay?"
    if reb_is_docile():
        $ set_dave_mood("disgusted")
        mc "(She's fighting through the chip-fog to even say this. The shyness is real, underneath the haze. ...God, what did I do.)"
    elif reb_kissed:
        $ set_dave_mood("shy")
        mc "(She kissed me back. And then vanished for a day. This is Rebecca terrified, doing it anyway.)"
    else:
        $ set_dave_mood("happy")
        mc "(Nothing even happened and she's still rattled. ...That tells me something. Something good.)"
    show rebecca blushing at sprite_center with dissolve
    reb "...Anyway. I didn't invite you to stew in my feelings. C'mere. There's somethin' I wanna show you. Up."

    ## --- Up to the rooftop (her idea) -----------------------------------
    scene scene reb_rooftop with dissolve
    $ show_atmosphere("night")
    $ set_reb_mood("happy")
    reb "My spot. Nobody comes up here but me. The whole city, and not one person lookin' at me for once."
    $ set_dave_mood("happy")
    mc "(She brought me to the one place that's hers. Not a set. Not content. Just... hers.)"
    $ set_reb_mood("shy")
    reb "I don't bring people here. So don't— don't make it weird. I just... wanted you to see it. That's all."
    $ set_dave_mood("happy")
    mc "It's beautiful, Becca. ...You're full of surprises tonight."
    $ set_reb_mood("blushing")
    reb "...Okay. Standin' up here all soft is gonna give me hives. Let's go back down. I got an idea, and it's a GOOD one."

    ## --- Back to her bedroom: the video-stream decision -----------------
    scene bg reb_bedroom_1 with dissolve
    $ show_atmosphere("night")
    show rebecca pretend at sprite_center with dissolve
    $ set_reb_mood("excited")
    reb "Okay. Manager hat ON. I've been sittin' on this all day instead of textin' you like a normal person."
    reb "The chips. The sync. Let's USE 'em. A live braindance stream — you and me, my bedroom, premium tier. The fans FEEL the whole date. Pay triple."
    $ set_dave_mood("surprised")
    mc "A live BD stream? That's the deep end, Becca. Once we go live, they feel everything you feel."
    show rebecca happy at sprite_center with dissolve
    reb "I KNOW what it is. I'm the one jackin' in. I set the limits, you run the board. ...And after today, I trust you on the board."
    if reb_is_docile():
        $ set_dave_mood("disgusted")
        mc "(She trusts me. With a compliance subroutine sitting live on her chip. ...I could still pull it. I should.)"
    else:
        $ set_dave_mood("happy")
        mc "(She trusts me. Clean chip, real choice, her call. ...Don't make me regret earning that.)"

    menu:
        "Go live with Rebecca's first BD stream?"

        "\"Let's do it. Plug in — I've got the board.\"":
            $ set_reb_mood("excited")
            reb "THAT'S my manager. Okay. Jackin' in. Don't drop me, gonk. ...I mean it. Don't drop me."
            call reb_video_stream

        "\"Not tonight. You've had a hell of a day.\"":
            $ set_dave_mood("happy")
            mc "Not tonight. You answered the door with a GUN, Becca. Big stream when you're steady, not running on no sleep and adrenaline."
            $ set_reb_mood("surprised")
            reb "...Tch. Look at you, protectin' my brand from myself. ...Fine. Tomorrow. But we DO it. Promise me."
            $ reb_trust += 3
            mc "Promise. Get some sleep, Becca."
            hide rebecca with dissolve
            ## Deferred — run the stream first thing as the day rolls.
            call advance_time
            call reb_video_stream

    $ complete_quest("d4_tease")
    $ set_dave_mood(show=False)
    call advance_time
    jump day_wrap


## ===========================================================================
## REBECCA'S BD VIDEO STREAM — the premium live braindance. Tone + outcome
## branch on whether her chip is clean or hacked.
## ===========================================================================
label reb_video_stream:
    window hide
    scene scene reb_drunk_kiss with dissolve
    $ show_atmosphere("night")
    narrator "The chip syncs. Her POV floods your deck — you're seeing the room through her eyes, feeling the edges of what she feels. The premium feed goes live."

    if reb_is_docile():
        $ set_dave_mood("disgusted")
        mc "(I bring the compliance line up on the board. She softens instantly — perfect, pliant, smiling on command.)"
        mc "(The numbers EXPLODE. Eddies pouring in. And every one of them is buying a girl who isn't allowed to say no.)"
        $ reb_fans += renpy.random.randint(40, 60)
        $ eddies += 1200
        $ add_corruption(10)
        $ set_dave_mood("sad")
        mc "(...She'll never know. That's the part I can't scrub off.)"
        $ renpy.notify("Hacked stream. Huge numbers. Heavier conscience.")
    else:
        $ set_dave_mood("shy")
        mc "(No subroutine. Just her — nervous, real, finding her rhythm. When she laughs it's because something's actually funny.)"
        mc "(The numbers climb steady. Not explosive. EARNED. The fans can tell the difference, even if they can't say how.)"
        $ reb_fans += renpy.random.randint(20, 35)
        $ eddies += 700
        $ reb_trust += 5
        if reb_kissed:
            $ reb_heat += 5
            $ set_reb_mood("blushing")
            reb "(...When the cam's off, manager. We're gonna talk about the club. For real. ...I'd like that.)"
        $ renpy.notify("Clean stream. Honest numbers. Trust up.")

    $ set_dave_mood(show=False)
    hide rebecca with dissolve
    return


## ===========================================================================
## VISIT THE GYM (from the map) — click the blank Dorio sprite to chat.
## Repeatable drop-in: first visit unlocks her, later visits offer a quick spar.
## ===========================================================================
label travel_to_gym:
    window hide
    ## Point-and-click: arrive at the gym, click Dorio's silhouette to talk.
    if time_block == 2:
        call approach("bg gym_main_night", "npc", "dorio_blank", "Dorio", atmos="cool")
        scene bg gym_main_night with dissolve
    else:
        call approach("bg gym_main_day", "npc", "dorio_blank", "Dorio", atmos="cool")
        scene bg gym_main_day with dissolve
    $ show_atmosphere("cool")
    show dorio_sp dumbbells at dorio_center with dissolve

    if not gym_visited:
        $ gym_visited = True
        $ set_dorio_mood("smug")
        dorio "Well, look who wandered into my gym on his own. Rebecca finally let you off the leash?"
        $ set_dave_mood("happy")
        mc "Figured I'd see where the crew trains. ...And maybe learn something."
        show dorio_sp flex at dorio_center with dissolve
        $ set_dorio_mood("happy")
        dorio "Good instinct, rookie. Tell you what — any night Rebecca doesn't need you, you come here. I'll make you harder to kill."
        dorio "For now? Wrap your hands. Let's see what you've got."
        menu:
            "Train with Dorio now?"
            "\"Let's do it.\"":
                $ set_dave_mood("excited")
                mc "Let's do it."
                jump gym_quick_spar
            "\"Another time — I should get back.\"":
                $ set_dorio_mood("smug")
                dorio "Suit yourself. Door's always open. Don't come cryin' when somethin' chrome-plated puts you down."
                hide dorio_sp with dissolve
                jump go_outside
    else:
        $ set_dorio_mood("happy")
        dorio "Back for more. I like that. Hands up — quick round, then get gone."
        menu:
            "Spar with Dorio?"
            "\"Quick round. Let's go.\"":
                jump gym_quick_spar
            "\"Just checking in.\"":
                $ set_dorio_mood("smug")
                dorio "Then check out. I've got a crew to keep breathin'. Go on."
                hide dorio_sp with dissolve
                jump go_outside


label gym_quick_spar:
    show dorio_sp flex at dorio_center with dissolve
    $ set_dorio_mood("angry")
    dorio "Hands up. Move your feet. Don't THINK — react. Again. AGAIN."
    $ set_dave_mood("scared")
    mc "(She hits like a freight loader. But every round, I read her a half-second sooner.)"
    $ set_dorio_mood("excited")
    dorio "THERE it is. Clean slip. Your body's learnin' even when your brain's draggin'."
    python:
        store.mc_body = min(10, mc_body + 1)
        store.mc_reflexes = min(10, mc_reflexes + 1)
    $ renpy.notify("Sparred with Dorio. BODY +1, REFLEXES +1.")
    show dorio_sp drink at dorio_center with dissolve
    $ set_dorio_mood("happy")
    dorio "That's enough for tonight. Water, rest, come back. Now beat it, rookie."
    hide dorio_sp with dissolve
    jump go_outside


## ===========================================================================
## DORIO GYM NIGHT — a night Rebecca doesn't need you. Dorio, the crew's
## second-in-command, pings you to come to the gym. She offers to personally
## put you through your paces. Senior merc / green rookie dynamic.
## ===========================================================================
label dorio_gym_night:
    window hide
    call txt("Dorio", "You're not on shoot tonight. Good. Gym. Now. Bring water, rookie. — D", "smug")

    scene bg gym_main_night with dissolve
    $ show_atmosphere("cool")
    narrator "The crew's gym. Half a converted warehouse — rusted plates, a heavy bag patched with tape, and the smell of sweat and ozone off the old gear."

    show dorio_sp foldedarms at dorio_center with dissolve
    $ set_dorio_mood("smug")
    dorio "There he is. Maine's new project. Heard Rebecca's got you playin' cameraman half the week."
    $ set_dave_mood("confused")
    mc "Word travels fast. ...You wanted to see me?"

    $ set_dorio_mood("happy")
    dorio "I run this crew's body count down by makin' sure my people can take a hit. You? You're soft, rookie. Fast, but soft."
    dorio "Rebecca's not callin' tonight. So tonight you're mine. I'm gonna train you myself."

    $ set_dave_mood("surprised")
    mc "Personally? Don't you have, like, an actual crew to run?"
    $ set_dorio_mood("laughing")
    dorio "The crew runs fine without me holdin' its hand. You're the one who'll get somebody killed if you freeze up. So shut up and wrap your hands."

    menu:
        "How do you take Dorio's offer?"

        "\"Yes ma'am. Teach me everything.\"":
            $ social += 1
            $ set_dave_mood("excited")
            mc "Yes ma'am. Whatever you've got — I'll keep up."
            $ set_dorio_mood("happy")
            dorio "'Ma'am.' Ha. Polite AND eager. Maine picked a good one. Let's see if it's more than manners."

        "\"You think I can't handle myself?\"":
            $ tech += 1
            $ set_dave_mood("angry")
            mc "I've held my own on every run so far. You think I can't handle myself?"
            $ set_dorio_mood("smug")
            dorio "I think you've been lucky. Luck runs out. Skill doesn't. Tonight I give you a little less to leave to luck. On the mat."

        "\"...Why are you really doing this?\"":
            $ creative += 1
            $ set_dave_mood("confused")
            mc "Crew leaders don't usually pull a night to drill the new guy one-on-one. Why me, why now?"
            $ set_dorio_mood("sad")
            dorio "...Because I've buried enough of my people. I don't like buryin' the green ones. Easier to teach you now than mourn you later. Don't read more into it."

    ## --- The training montage beat --------------------------------------
    $ set_dorio_mood("angry")
    dorio "Hands up. Elbows in. When somebody comes at you, you don't think — you move. Again. AGAIN."
    $ set_dave_mood("scared")
    mc "(She hits like a Militech loader. Every block rattles my teeth. But... I'm learning. Reading her shoulders, her hips.)"

    show dorio_sp flex at dorio_center with dissolve
    $ set_dorio_mood("excited")
    dorio "THERE it is. You slipped that one clean. See? Your body already knew. I just had to shut your brain off."

    $ set_dave_mood("happy")
    mc "(For the first time since I patched into this crew, I don't feel like the kid they're babysitting.)"

    ## small stat payoff for the night
    $ mc_body = min(10, mc_body + 1)
    $ mc_reflexes = min(10, mc_reflexes + 1)
    $ renpy.notify("Trained with Dorio. BODY +1, REFLEXES +1.")

    ## --- Wind-down: a rare softer beat -----------------------------------
    scene bg gym_main_night with dissolve
    $ show_atmosphere("night")
    show dorio_sp drink at dorio_center with dissolve
    $ set_dorio_mood("happy")
    dorio "Sit. Drink. You earned the water at least."
    $ set_dave_mood("smug")
    mc "So do I pass, coach?"
    $ set_dorio_mood("smug")
    dorio "You pass tonight. Come back when Rebecca doesn't need you and I'll make you actually dangerous."
    $ set_dorio_mood("winking")
    dorio "And rookie — what happens on my mat stays on my mat. Becca finds out I'm sharpenin' her cameraman, she'll want one too. Can't have that."
    $ set_dave_mood("laughing")
    mc "Our secret, ma'am."

    $ set_dorio_mood("happy")
    dorio "Good. Now get gone. Big day tomorrow. Don't let me hear you froze."
    hide dorio_sp with dissolve
    $ reb_trust += 0   # (Dorio night doesn't touch Rebecca's trust)
    return


## ===========================================================================
## DAY 5 — Video shoot day. Meet outside in person, go up, film. Unlocks Lucy.
## ===========================================================================
label day5:
    call txt("Rebecca", "It's the day. Meet me OUTSIDE my building. In person. Don't be weird.", "happy")
    jump go_outside_day5

label go_outside_day5:
    call apartment_hub
    if _return == "wait":
        call advance_time
        jump go_outside_day5
    call front_door
    if _return == "inside":
        jump go_outside_day5
    call city_map
    if _return != "rebecca":
        jump go_outside_day5

    ## First real face-to-face — approach her outside her building.
    call approach("bg reb_apartment_building_day", "rebecca", "wave2", "Rebecca", atmos="warm")

    ## Safety: if the player skipped buying the chip, handle it now.
    if not reb_chip_implanted:
        scene bg reb_apartment_building_day with dissolve
        show rebecca compliment2 at sprite_center with dissolve
        reb "Wait — you never picked up the chips from Finn?! We can't shoot a braindance without 'em, gonk!"
        reb "Go. NOW. I'll wait here."
        jump chip_vendor_before_shoot

    scene bg reb_apartment_building_day with dissolve
    show rebecca wave2 at sprite_center with dissolve
    reb "Hey. Look at you, showin' up on time for once. I'm honored."
    show rebecca wave at sprite_center with dissolve
    reb "C'mon. Up to mine. Let's make something that pays for itself."
    show rebecca compliment at sprite_center with dissolve
    reb "Oh — here. Backup piece. I know you carry on crew jobs, but this one's mine. Want you holdin' it."
    reb "Don't shoot your foot off. Or do, it'd be funny."
    $ inv_add("reb_pistol", 1)
    $ reb_trust += 3
    $ renpy.notify("Received: Rebecca's Spare Heat (Iconic).")

label day5_shoot_body:
    scene bg reb_apartment_hall with dissolve
    narrator "You ride up together. She's quieter in person. Almost normal."

    scene bg reb_living_room with dissolve
    $ show_atmosphere("flare")

    if reb_is_docile():
        show rebecca shy at sprite_center with dissolve
        reb "Chip's warm. I feel... floaty. Calm. Whatever you want me to do, David, just say it."
        mc "(She's not arguing. Not one quip. Just... waiting for instructions.)"
        reb "Tell me how to pose. Tell me what to say. I trust you completely."
    else:
        show rebecca pretend2 at sprite_center with dissolve
        reb "Alright. Chip's hot, cam's rolling. Direct me — but I swear if you make me do something dumb I'll deck you."
        mc "(There she is. Difficult to the end. ...Good.)"

    mc "Okay — eyes on the lens, soft smile, lean in on my mark. I'll call every beat. Let's make them fall in love."

    $ complete_quest("d5_video")
    call video_shoot("reb_first_video", "Rebecca's First Drop")

    scene bg reb_living_room with dissolve
    $ show_atmosphere("warm")
    if reb_is_docile():
        show rebecca compliment at sprite_center with dissolve
        reb "Did we do good? I hope we did good. I just want you to be happy with it."
        mc "(The numbers spiked harder than I've ever seen. And she's... thanking me for it.)"
    else:
        show rebecca excited at sprite_center with dissolve
        reb "Did you SEE that spike?! We're real now. People are SUBSCRIBING."

    ## Unlock Lucy.
    show rebecca compliment at sprite_center with dissolve
    reb "Listen. You know Lucy — our Lucy. Crew netrunner, quiet, scary good. She needs eddies too. For her Moon thing."
    reb "I floated her the idea. Told her you're the one runnin' my account. She went real quiet, then said she'd 'consider it.' That's Lucy for yes."

    show rebecca shy at sprite_center with dissolve
    reb "...She asked about you, by the way. Specifically. Not gonna lie, rookie, that stung a little. Whatever. Go see her tomorrow."
    mc "(Was that... jealousy? From Rebecca? ...Nah. Read too much into it.)"

    $ lucy_unlocked = True

    call advance_time
    call advance_time
    call advance_time
    jump day_wrap


## ===========================================================================
## DAY 6 — Meet Lucy (morning), film Lucy's first video (night) -> demo end.
## Lucy has NO sprite yet — handled with backgrounds + offscreen voice.
## ===========================================================================
label day6:
    call txt("Lucy", "Heard you've been busy with Rebecca. Come by mine. We should talk. — L", "shy")
    jump go_outside_day6

label go_outside_day6:
    call apartment_hub
    if _return == "wait":
        call advance_time
        jump go_outside_day6
    call front_door
    if _return == "inside":
        jump go_outside_day6
    call city_map
    if _return == "rebecca":
        ## Optional Rebecca check-in (sandbox flavor + character beat).
        scene bg reb_living_room with dissolve
        show rebecca wave3 at sprite_center with dissolve
        reb "Back already? Thought you'd be at Lucy's by now."
        show rebecca shy at sprite_center with dissolve
        reb "...She's good people, Lucy. Bit much with the brooding, but good. Don't let her ice-queen act fool you — she likes you. Anyone with eyes can see it."
        mc "And that bugs you."
        show rebecca angry at sprite_center with dissolve
        reb "Pfft. It does NOT. I'm a professional. You're my MANAGER. That'd be— that'd be weird. Shut up."
        show rebecca compliment at sprite_center with dissolve
        reb "...Go on. Go see her, rookie. I'm fine. Numbers are pretty, you did good. We're good."
        mc "(Senior crewmate, business partner, and absolutely terrible at hiding things. Noted.)"
        hide rebecca with dissolve
        jump go_outside_day6
    if _return != "lucy":
        jump go_outside_day6

    jump travel_to_lucy


label travel_to_lucy:
    $ complete_quest("d6_lucy")
    window hide
    ## Approach: arrive at Lucy's building, click to head in (she has no sprite
    ## yet, so the approach uses a glowing marker at her door).
    call approach("bg lucy_apartment_day", None, "", "Lucy", atmos="cool")

    scene bg lucy_apartment_day with dissolve
    $ show_atmosphere("cool")
    narrator "Lucy's place. Cleaner than Rebecca's. Colder, too — everything squared away, nothing personal left out. Like she could vanish in five minutes and leave no trace."

    scene bg lucy_livingroom with dissolve
    $ show_atmosphere("cool")
    ## Lucy has no full-body sprite — her face is driven by set_lucy_mood().
    $ set_lucy_mood("smug")
    lucy "...You actually came. Half thought you'd chicken out, rookie."
    $ set_dave_mood("happy")
    mc "You're the one who pulled me into this crew, Lucy. Figured I owed you a house call at least."

    $ set_lucy_mood("confused")
    lucy "I vouched for you to Maine. Don't make me look stupid for it."
    $ set_dave_mood("shy")
    mc "(She did. When everyone else wanted me gone, she's the one who said I was worth keeping. I don't forget that.)"

    $ set_lucy_mood("happy")
    lucy "Rebecca won't shut up about the eddies you two are pulling. The whole crew's heard about it."
    $ set_dave_mood("smug")
    mc "She talks. It's kind of her thing. ...Is that why you called me here?"

    $ set_lucy_mood("sad")
    lucy "Maybe. I need eddies too. For something. Doesn't matter what."
    $ set_dave_mood("confused")
    mc "(The Moon. Everyone on the crew knows Lucy's saving for the Moon, even if nobody says it out loud.)"

    $ set_lucy_mood("angry")
    lucy "But I don't do loud. I don't do fake-bubbly, I don't do gun-twirling theatrics like Rebecca. If we do this, we do it my way."
    $ set_dave_mood("happy")
    mc "Quiet sells too. Intimacy. Slow burn — let them lean in instead of shoving it at them. I can work with that."

    $ set_lucy_mood("surprised")
    lucy "...Huh. You actually listened. That's rarer than it should be around here."
    $ set_dave_mood("sad")
    mc "I learned BD the hard way. Selling XBDs to keep the lights on. I know how this works."

    $ set_lucy_mood("shy")
    lucy "...Yeah. I read your file. We're more alike than you'd think, you and me. Both did ugly things to survive."
    lucy "...Look. Before we point any cameras — I haven't eaten all day, and I think better full. There's a ramen stall I like. Come with me. We'll talk the shoot over a bowl."
    $ set_dave_mood("surprised")
    mc "(Lucy Kushinada is asking me to dinner. ...To talk shop. Obviously. Just business.)"
    mc "Lead the way. I never say no to ramen."

    ## ====================================================================
    ## LUCY DATE — Part 1: the ramen store
    ## ====================================================================
    call advance_time   # -> evening, head out to eat
    scene bg ramen_entrance with dissolve
    $ show_atmosphere("night")
    show lucy_sp idle at lucy_center with dissolve
    $ set_lucy_mood("happy")
    lucy "Here. Best stall in the district and nobody knows it but me. ...And now you. Don't make me regret that."
    $ set_dave_mood("happy")
    mc "(She actually relaxes here — shoulders down, hood off, guard cracked open an inch.)"

    ## CG: sitting at the stall together
    scene scene lucy_date_1 with dissolve
    $ set_lucy_mood("happy")
    lucy "Two bowls, extra chili oil, spicy miso. Don't argue, you'll thank me."
    $ set_lucy_mood("shy")
    lucy "...I don't do this. Sit. Eat with people. Usually I'm in and out, eyes on the exit. This is... nice. Annoyingly nice."
    $ set_dave_mood("blushing")
    mc "For the record, this is the best 'business meeting' I've ever had."

    scene scene lucy_date_2 with dissolve
    $ set_lucy_mood("blushing")
    lucy "...It's not a— tch. Shut up and eat, rookie. ...Okay. Fine. It's a little bit a date. Don't let it inflate your head."
    $ set_lucy_mood("sad")
    lucy "When I get to the Moon, I'm gonna miss two things about this city. This stall. And maybe — maybe — the company tonight."
    $ set_dave_mood("happy")
    mc "Then let's earn you that ticket. Starting tonight. ...And let's come back here before you go."
    $ set_lucy_mood("smug")
    lucy "...Deal. Now finish your bowl. Then you're walkin' me home, and we're makin' somethin' that pays for the trip."

    ## ====================================================================
    ## LUCY DATE — Part 2: back to her apartment, chill a bit
    ## ====================================================================
    call advance_time   # -> night, walk back
    scene bg lucy_hallway with dissolve
    $ show_atmosphere("night")
    show lucy_sp foldedarms at lucy_center with dissolve
    $ set_lucy_mood("confused")
    lucy "My floor. It's quiet up here. I pay extra for quiet. ...Come in. Mind the wires."

    scene bg lucy_livingroom2 with dissolve
    $ show_atmosphere("night")
    show lucy_sp curious at lucy_center with dissolve
    $ set_lucy_mood("shy")
    lucy "Sit. Breathe. We don't have to jump straight to the cam — I hate people who rush the warm-up."
    $ set_dave_mood("happy")
    mc "(Her place is clean to the point of empty. But there's a blanket on the couch, one mug in the rack. A life pared down to what fits in a go-bag.)"

    ## CG: chilling on the couch together
    scene scene lucy_date_3 with dissolve
    $ set_lucy_mood("confused")
    lucy "So. The rookie who sells himself short. Tell me somethin' true while it's just us, no cam runnin'."
    menu:
        "What do you tell Lucy?"

        "\"I think you're the most interesting person on this crew.\"":
            $ social += 1
            $ set_dave_mood("lovestruck")
            mc "Honestly? You're the most interesting person on this whole crew. And the hardest to read."
            $ set_lucy_mood("blushing")
            lucy "...Flatterer. ...Keep going and I might start believing you. Dangerous habit."
            $ lucy_trust += 3

        "\"I want to help you reach the Moon. For real.\"":
            $ creative += 1
            $ set_dave_mood("happy")
            mc "I want to get you to that Moon. Not as a paycheck — for real. Whatever it takes."
            $ set_lucy_mood("surprised")
            lucy "...People don't say things like that to me and mean 'em. ...You'd better mean it, rookie."
            $ lucy_trust += 4

        "\"Why'd you really vouch for me to Maine?\"":
            $ tech += 1
            $ set_dave_mood("confused")
            mc "Why'd you really go to bat for me with Maine? You barely knew me."
            $ set_lucy_mood("shy")
            lucy "...Saw somethin' in you I recognized. Someone the city hadn't finished chewin' up yet. Wanted to keep it that way."
            $ lucy_trust += 3

    scene scene lucy_date_4 with dissolve
    $ set_lucy_mood("happy")
    lucy "...This is the most I've talked to anyone in months. You're easy to talk to. Annoying. But easy."
    $ set_dave_mood("blushing")
    mc "(For a second the guard's all the way down. Then she catches herself, and that quiet smile goes sly.)"

    ## ====================================================================
    ## LUCY DATE — Part 3: the braindance — to the Moon
    ## ====================================================================
    $ set_lucy_mood("smug")
    lucy "Okay. Enough soft. Manager hat on, rookie — I know exactly the BD I want to make. Not a date sim. Somethin' real."
    scene bg lucy_bedroom with dissolve
    $ show_atmosphere("night")
    show lucy_sp domineering at lucy_center with dissolve
    $ set_lucy_mood("angry")
    lucy "We jack in together. Paired sync, like you ran with Rebecca. But where I take it? That's mine. You just keep the signal clean."
    $ set_dave_mood("confused")
    mc "Where ARE you taking it, Lucy?"
    $ set_lucy_mood("shy")
    lucy "...Up. C'mon. Plug in and I'll show you the thing I've never shown anybody."

    ## CG: jacked in, the dive begins
    scene scene lucy_date_5 with dissolve
    $ show_atmosphere("flare")
    narrator "The chips sync. Her world floods your deck — and then the ceiling, the city, the smog all peel away."
    $ set_dave_mood("surprised")
    mc "(We're... up. Past the megabuildings. Past the ad-blimps. Past the haze. The braindance is taking us OFF-WORLD.)"

    ## CG: the Moon
    scene scene lucy_date_6 with dissolve
    $ set_lucy_mood("happy")
    lucy "...There. The Moon. I built it from every photo, every spec sheet, every stupid brochure I ever saved. Down to the dust."
    lucy "This is where I'm goin'. This is the whole reason. And you're the first person I've ever let stand here with me."
    $ set_dave_mood("lovestruck")
    mc "(It's silent. It's grey and endless and freezing and the most peaceful thing I've ever felt. She built herself a way out, one byte at a time.)"
    $ set_lucy_mood("shy")
    lucy "...The fans'll pay a fortune to feel this. But that's not why I made it. I made it 'cause down here, some nights, it's the only thing that lets me breathe."
    mc "Then let's sell the view — and get you the real thing."

    ## Run the actual shoot mechanic for the numbers payoff.
    call video_shoot("lucy_first_video", "Lucy's First Drop — The Moon")
    $ complete_quest("d6_lucyvid")

    scene bg lucy_livingroom2 with dissolve
    $ show_atmosphere("night")
    show lucy_sp shy at lucy_center with dissolve
    $ set_lucy_mood("happy")
    lucy "...That wasn't terrible. Numbers are already movin'. You kept the signal clean the whole way. You know what you're doin'."
    $ set_dave_mood("happy")
    mc "You made it easy. You're a natural when you stop fighting it."
    $ set_lucy_mood("blushing")
    lucy "Don't push your luck, rookie."
    $ set_lucy_mood("shy")
    lucy "...But. We'll talk a real contract. Next time. And maybe — maybe not just business."
    $ set_dave_mood("lovestruck")
    mc "(Did she just—? ...The numbers aren't the only thing moving.)"
    hide lucy_sp with dissolve

    jump demo_end


## ===========================================================================
## DEMO END
## ===========================================================================
label demo_end:
    $ quests_visible = False
    scene black with dissolve

    narrator "Two clients. A growing fanbase. Eddies trickling in while the crew thinks you're just running errands for Rebecca."
    narrator "Rebecca — [reb_stage]. Fans: [reb_fans]. Fame: [reb_fame]. Senior crewmate, business partner, and something she'd never say out loud."
    narrator "Lucy — signed on. The girl who got you into this life, now letting you into hers. The empire's just getting started."

    centered "{size=60}{color=#f5d020}BRAIN DANCER{/color}{/size}\n{color=#36e0d8}Demo v0.1 — End{/color}\n\nThanks for playing the demo build.\nLucy becomes a full client in v0.2."

    return


## ===========================================================================
## SANDBOX — Rebecca stays repeatable after her arc.
## ===========================================================================
label sandbox:
    $ quests_visible = True
    scene bg bd_bedroom_morning with dissolve
    narrator "Sandbox mode: keep building Rebecca toward bonus videos."
    jump go_outside
