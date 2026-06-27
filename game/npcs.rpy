## BRAINDANCER MANAGER — NPCs + new world locations
## Placeholder silhouette sprites + mockup sketch backgrounds.
## Replace the art later; names/defs stay the same.
## ---------------------------------------------------------------------------

init offset = -1

## ===========================================================================
## CHARACTER DEFINITIONS
## ===========================================================================
define jax    = Character("Jax",     who_color="#f0a020")   # fixer/mentor (Jackie cameo elsewhere)
define kiwi   = Character("Kiwi",    who_color="#7ad0ff")   # netrunner
define finn   = Character("Finn",    who_color="#8fd6c0")   # ripperdoc (Finn Gerstatt)
define kit    = Character("Kit",     who_color="#d6e070")
define gia    = Character("Gia",     who_color="#e0a070")
define thorn  = Character("Thorn",   who_color="#9aa0a8")
## --- dealer / fan cast ---
define vurt   = Character("Vurt",    who_color="#8a9a5b")   # hobo drug dealer
define bubba  = Character("Bubba",   who_color="#ff8f4f")   # #1 fan (big guy)
define marcus = Character("Marcus",  who_color="#5bc8ff")   # gym-bro fan
## --- added named cast ---
define gloria = Character("Gloria",  who_color="#d98fa0")   # Gloria Martinez
define dorio  = Character("Dorio",   who_color="#c87f5b", callback=_dorio_cb)   # merc leader
define mere   = Character("Meredith",who_color="#c0203a")   # Meredith Stout, corpo
define judy   = Character("Judy",    who_color="#5bd0c8")   # Judy Alvarez, BD tech
define panam  = Character("Panam",   who_color="#e0a050")   # Panam Palmer, nomad
define evelyn = Character("Evelyn",  who_color="#b06fd0")   # Evelyn Parker, doll


## ===========================================================================
## NPC PLACEHOLDER SPRITES
## Show with:  show npc kit at sprite_center
## ===========================================================================
image npc jax    = "images/sprites/npc/jax_placeholder.png"
image npc kiwi   = "images/sprites/npc/kiwi_placeholder.png"
image npc finn   = "images/sprites/npc/finn_placeholder.png"
image npc kit    = "images/sprites/npc/kit_placeholder.png"
image npc gia    = "images/sprites/npc/gia_placeholder.png"
image npc thorn  = "images/sprites/npc/thorn_placeholder.png"
image npc vurt   = "images/sprites/npc/vurt_placeholder.png"
image npc bubba  = "images/sprites/npc/bubba_placeholder.png"
image npc marcus = "images/sprites/npc/marcus_placeholder.png"
image npc gloria = "images/sprites/npc/gloria_placeholder.png"
image npc dorio  = "images/sprites/npc/dorio_placeholder.png"
## Blank human silhouette for Dorio — used as the clickable gym sprite.
image npc dorio_blank = "images/sprites/npc/dorio_blank.png"
image npc mere   = "images/sprites/npc/mere_placeholder.png"
image npc judy   = "images/sprites/npc/judy_placeholder.png"
image npc panam  = "images/sprites/npc/panam_placeholder.png"
image npc evelyn = "images/sprites/npc/evelyn_placeholder.png"


## ===========================================================================
## NEW WORLD LOCATIONS — mockup sketch backgrounds
## Use with:  scene bg_mk market
## ===========================================================================
image bg_mk market    = Transform("images/bg_mockup/market.png",    xysize=(1920, 1080))
image bg_mk mercbar   = Transform("images/bg_mockup/mercbar.png",   xysize=(1920, 1080))
image bg_mk studio    = Transform("images/bg_mockup/studio.png",    xysize=(1920, 1080))
image bg_mk ripperdoc = Transform("images/bg_mockup/ripperdoc.png", xysize=(1920, 1080))
image bg_mk rooftop   = Transform("images/bg_mockup/rooftop.png",   xysize=(1920, 1080))
image bg_mk atrium    = Transform("images/bg_mockup/atrium.png",    xysize=(1920, 1080))
image bg_mk alley     = Transform("images/bg_mockup/alley.png",     xysize=(1920, 1080))
image bg_mk corpo     = Transform("images/bg_mockup/corpo.png",     xysize=(1920, 1080))
image bg_mk club      = Transform("images/bg_mockup/club.png",      xysize=(1920, 1080))
image bg_mk noodle    = Transform("images/bg_mockup/noodle.png",    xysize=(1920, 1080))


## ===========================================================================
## DEMO / TEST LABEL — preview every NPC + location.
## Open the console (Shift+O) and run:  jump npc_showcase
## ===========================================================================
label npc_showcase:
    scene bg_mk mercbar with dissolve
    "NPC SHOWCASE — placeholder sprites over mockup locations."

    scene bg_mk market with dissolve
    show npc kit at sprite_center with dissolve
    kit "Kit — street runner. Fast, scrappy, knows all the gossip."

    scene bg_mk alley with dissolve
    show npc vurt at sprite_center with dissolve
    vurt "Pssst... hey. You lookin' to buy? Chrome, chips, somethin' to take the edge off?"

    scene bg_mk noodle with dissolve
    show npc bubba at sprite_center with dissolve
    bubba "You — you MANAGE Rebecca?! I'm her number one fan! I've got ALL the chips!"

    scene bg_mk club with dissolve
    show npc marcus at sprite_center with dissolve
    marcus "Rebecca's the best, choom. I never skip her drops. Or leg day. Respect."

    scene bg_mk ripperdoc with dissolve
    show npc finn at sprite_center with dissolve
    finn "Finn Gerstatt. Hold still — chip socket goes at the base of the skull. Don't squirm."

    scene bg_mk studio with dissolve
    show npc judy at sprite_center with dissolve
    judy "Judy Alvarez. I edit braindances. If your tech's sloppy, I'll know. And I'll fix it."

    scene bg_mk club with dissolve
    show npc evelyn at sprite_center with dissolve
    evelyn "Evelyn Parker. I know what people will pay for. Question is whether you can deliver it."

    scene bg_mk mercbar with dissolve
    show npc dorio at sprite_center with dissolve
    dorio "Dorio. I run a crew. You keep your people safe, I respect that. Cross 'em, I don't."

    scene bg_mk corpo with dissolve
    show npc mere at sprite_center with dissolve
    mere "Meredith Stout. Militech. I don't do favors — I do leverage. Remember that."

    scene bg_mk rooftop with dissolve
    show npc panam at sprite_center with dissolve
    panam "Panam Palmer. Nomad, not a city rat. You need something moved quiet, you call me."

    scene bg_mk atrium with dissolve
    show npc gloria at sprite_center with dissolve
    gloria "Gloria Martinez. I keep my head down and my family fed. Don't bring trouble to my door."

    scene bg_mk alley with dissolve
    show npc gia at sprite_center with dissolve
    gia "Gia. I pour drinks and I hear everything. Could be useful to you."

    scene bg_mk atrium with dissolve
    show npc thorn at sprite_center with dissolve
    thorn "..."
    "Thorn — muscle for hire. Good for shoots in bad neighborhoods."

    scene bg_mk rooftop with dissolve
    show npc kiwi at sprite_center with dissolve
    kiwi "Kiwi. I keep your streams from getting traced. Don't ask how."

    scene bg_mk market with dissolve
    show npc jax at sprite_center with dissolve
    jax "Jax Moreno! Your old fixer, choom. I still owe you one — or you owe me. Eh, whatever."

    hide npc with dissolve
    scene black with dissolve
    "End of showcase."
    return
