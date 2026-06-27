## BRAINDANCER MANAGER — navigation
## Apartment -> EXIT -> Front Door -> City Map (static) -> location pin -> travel
## ---------------------------------------------------------------------------

init offset = -1


## ===========================================================================
## APARTMENT HUB
## Background swaps morning/night based on time_block. This is the player's
## home base between story beats.
## ===========================================================================
label apartment_hub:
    $ quests_visible = True
    $ refresh_time_name()
    window hide

    if time_block == 2:
        scene bg bd_bedroom_night with dissolve
    else:
        scene bg bd_bedroom_morning with dissolve

    call screen apartment_nav
    return _return

screen apartment_nav():
    ## Boxed buttons, bottom-centre.
    frame:
        background None
        xalign 0.5
        yalign 0.92

        vbox:
            spacing 16
            xalign 0.5

            text "YOUR APARTMENT":
                color gui.hud_yellow
                size 28
                font gui.text_font
                xalign 0.5
                outlines [(2, "#000", 0, 0)]

            hbox:
                spacing 20

                ## EXIT -> front door
                textbutton "EXIT APARTMENT":
                    style "hudbtn_button"
                    action Return("exit")

                ## Wait/skip time — only when nothing is gated here.
                textbutton "WAIT  (skip time)":
                    style "hudbtn_button"
                    action Return("wait")


## ===========================================================================
## FRONT DOOR — between apartment and the city map.
## ===========================================================================
label front_door:
    $ quests_visible = True
    window hide
    scene bg front_door_apartment_morning with dissolve
    call screen front_door_nav
    return _return

screen front_door_nav():
    frame:
        background None
        xalign 0.5
        yalign 0.9

        vbox:
            spacing 16
            xalign 0.5

            text "FRONT DOOR":
                color gui.hud_yellow
                size 28
                font gui.text_font
                xalign 0.5
                outlines [(2, "#000", 0, 0)]

            hbox:
                spacing 20
                textbutton "OPEN CITY MAP":
                    style "hudbtn_button"
                    action Return("map")
                textbutton "GO BACK INSIDE":
                    style "hudbtn_button"
                    action Return("inside")


## ===========================================================================
## CITY MAP — STATIC screenshot image with clickable location pins.
## Locked decision: static. No time-of-day cycling.
## Pins only appear when that location is currently visitable.
## ===========================================================================
label city_map:
    $ quests_visible = False   # hide quest HUD over the map for clarity
    window hide
    $ _map_choice = renpy.call_screen("city_map_screen")
    $ quests_visible = True
    return _map_choice

## The interactive city_map_screen and its markers now live in map.rpy.
## (Old static map screen + map_pin removed.)

## Whether Rebecca's pin shows (set true once Day 1 starts).
default map_reb_available = True

## Randomized ground-level position for the spriteless approach marker.
default _appr_x = 0.5
default _appr_y = 0.74


## ===========================================================================
## TRAVEL ROUTER — central hub the story calls into.
## Returns control to story labels based on where the player goes.
## ===========================================================================
label go_outside:
    ## From apartment, walk the exit chain.
    call apartment_hub
    $ _nav = _return

    if _nav == "wait":
        call advance_time
        jump go_outside

    # _nav == "exit"
    call front_door
    $ _nav = _return

    if _nav == "inside":
        jump go_outside

    # open map
    call city_map
    $ _dest = _return

    if _dest == "home":
        jump go_outside
    elif _dest == "rebecca":
        jump travel_to_rebecca
    elif _dest == "lucy":
        jump travel_to_lucy
    elif _dest == "gym":
        jump travel_to_gym

    jump go_outside


## ===========================================================================
## POINT-AND-CLICK APPROACH
## You arrive at a location and see the NPC standing at a distance. Click them
## to walk up and start the conversation.
##
## Usage from a story label:
##   call approach("bg outside_1", "rebecca", "wave", "Rebecca", atmos="warm")
##   # ...then your normal close-up `show rebecca ... at sprite_center` + dialogue
##
##   bg_expr : an image expression for the scene, e.g. "bg outside_1" or
##             "bg_mk club". Passed to `scene expression`.
##   sprite  : sprite image TAG to show distant (e.g. "rebecca"). If None, a
##             generic clickable marker is used instead (for spriteless NPCs).
##   pose    : the sprite attribute/pose to display (e.g. "wave"). Ignored if
##             sprite is None.
##   who     : display name shown in the "approach" hint label.
##   atmos   : optional atmosphere preset to apply ("warm"/"cool"/"night"/...).
## ===========================================================================
label approach(bg_expr, sprite=None, pose="wave", who="", atmos=None):
    window hide
    scene expression bg_expr with dissolve
    if atmos:
        $ show_atmosphere(atmos)

    ## Roll a random GROUND-LEVEL spot for the clickable marker (spriteless
    ## NPCs like Lucy). x spans most of the width; y sits in the lower band so
    ## the figure reads as standing on the ground. Re-rolled every approach.
    python:
        store._appr_x = renpy.random.uniform(0.20, 0.80)
        store._appr_y = renpy.random.uniform(0.66, 0.82)

    ## Show the location, then let the player click the distant figure.
    call screen approach_screen(sprite, pose, who)
    return


screen approach_screen(sprite, pose, who):
    ## Distant NPC (or a marker if spriteless), clickable to approach.
    if sprite:
        ## shadow under the distant figure (drawn first = sits behind the sprite)
        add "fx_shadow" at distant_shadow

        ## the clickable distant sprite
        imagebutton:
            at distant_idle
            idle (sprite + " " + pose)
            hover (sprite + " " + pose)
            focus_mask True
            action Return("approach")
    else:
        ## Spriteless NPC: a glowing clickable marker at a random ground-level
        ## spot (set in the approach label). Re-randomised on each approach.
        imagebutton:
            xpos _appr_x
            ypos _appr_y
            xanchor 0.5
            yanchor 0.5
            idle "approach_marker_idle"
            hover "approach_marker_hover"
            action Return("approach")

    ## --- "Click to approach" hint, bottom-centre -------------------------
    frame:
        background hud.panel_cyan
        xalign 0.5
        yalign 0.88
        padding (34, 16, 44, 16)
        hbox:
            spacing 14
            if who:
                text ("You spot [who] up ahead."):
                    color gui.hud_yellow
                    size 28
                    font gui.text_font
                    yalign 0.5
            else:
                text "Someone's waiting up ahead.":
                    color gui.hud_yellow
                    size 28
                    font gui.text_font
                    yalign 0.5
            text "▸ CLICK TO APPROACH":
                color gui.hud_cyan
                size 24
                font gui.text_font
                yalign 0.5

    ## Make the whole lower-screen area clickable too, as a fallback, so the
    ## player can't get stuck if they miss the sprite.
    button:
        xfill True
        yalign 1.0
        ysize 120
        background None
        action Return("approach")
        null


## A simple glowing marker for spriteless NPCs (e.g. Lucy until she has a sprite).
image approach_marker_idle = Solid("#36e0d8", xysize=(70, 70))
image approach_marker_hover = Solid("#f5d020", xysize=(86, 86))
