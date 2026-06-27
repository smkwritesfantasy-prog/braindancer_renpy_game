## BRAINDANCER MANAGER — display transforms
## ---------------------------------------------------------------------------

## ---- Background: stretch to exactly 1920x1080 ------------------------------
## Applied to every bg via the image defs in script.rpy.
transform bg_fill:
    xysize (1920, 1080)
    pos (0, 0)
    anchor (0, 0)


## ---- Sprite: shrink and anchor feet to bottom-center -----------------------
## 'center' here means horizontally centered, feet on the floor.
transform sprite_center:
    zoom 0.39            # ~40% smaller than the previous 0.65
    xanchor 0.5
    xpos 0.5
    yanchor 1.0          # anchor = feet
    ypos 1.0             # sit on the bottom edge
    yoffset 10           # nudge below the textbox baseline; tune to taste


## Left / right variants if you want two-shots later.
transform sprite_left:
    zoom 0.39
    xanchor 0.5
    xpos 0.28
    yanchor 1.0
    ypos 1.0
    yoffset 10

transform sprite_right:
    zoom 0.39
    xanchor 0.5
    xpos 0.72
    yanchor 1.0
    ypos 1.0
    yoffset 10


## Entrance dissolve combined with placement (optional convenience).
transform sprite_center_in:
    sprite_center
    alpha 0.0
    linear 0.25 alpha 1.0


## ---- Contact shadow placed under the centered sprite's feet ----------------
## Matches sprite_center's footing (bottom-center). Tune zoom/yoffset to the art.
transform sprite_shadow_under:
    zoom 0.55
    xanchor 0.5
    xpos 0.5
    yanchor 0.5
    ypos 1.0
    yoffset -28        # lift the ellipse so feet sit in it; tune to taste
    alpha 0.0
    linear 0.3 alpha 0.85


## ---- DISTANT sprite: small, stood off to one side, for the "approach" beat -
## Used by the point-and-click approach screen: you arrive at a location and
## see the NPC small/far away, then click them to walk up and start talking.
transform sprite_distant:
    zoom 0.22            # noticeably smaller than sprite_center (0.39) = "far"
    xanchor 0.5
    xpos 0.62            # off to the right a little, like they're across the way
    yanchor 1.0
    ypos 0.94            # standing a bit higher = further back
    alpha 0.0
    linear 0.4 alpha 1.0

## A gentle idle "breathing" bob so the distant figure feels alive and
## invites a click.
transform distant_idle:
    sprite_distant
    block:
        ease 1.6 yoffset -8
        ease 1.6 yoffset 0
        repeat

## Shadow sized for the distant figure.
transform distant_shadow:
    zoom 0.30
    xanchor 0.5
    xpos 0.62
    yanchor 0.5
    ypos 0.965
    alpha 0.0
    linear 0.4 alpha 0.7


## ===========================================================================
## MAIN-MENU PARALLAX
## Layered title screen that auto-pans on an endless loop. Each layer drifts a
## different amount — far layers move least, near layers most — creating depth.
## Layers are slightly oversized (zoom > 1) so the pan never reveals an edge.
## ===========================================================================

## Far city: very subtle slow drift + faint breathing zoom.
transform menu_far:
    zoom 1.08
    subpixel True
    xcenter 0.5 ycenter 0.5
    block:
        parallel:
            ease 14.0 xoffset 24
            ease 14.0 xoffset -24
            repeat
        parallel:
            ease 18.0 zoom 1.11
            ease 18.0 zoom 1.08
            repeat

## Ring + accents: slow rotation-feel via wider horizontal sway + gentle pulse.
transform menu_ring:
    zoom 1.06
    subpixel True
    xcenter 0.5 ycenter 0.5
    alpha 0.9
    block:
        parallel:
            ease 11.0 xoffset -40
            ease 11.0 xoffset 40
            repeat
        parallel:
            ease 5.0 alpha 0.75
            ease 5.0 alpha 0.95
            repeat

## David (mid character): moves a touch more than the city, opposite phase.
transform menu_mid:
    zoom 1.05
    subpixel True
    xcenter 0.5 ycenter 0.52
    block:
        parallel:
            ease 10.0 xoffset 38
            ease 10.0 xoffset -38
            repeat
        parallel:
            ease 13.0 yoffset -10
            ease 13.0 yoffset 10
            repeat

## Lucy + Rebecca (front characters): largest drift = closest to camera.
transform menu_near:
    zoom 1.06
    subpixel True
    xcenter 0.5 ycenter 0.53
    block:
        parallel:
            ease 9.0 xoffset -58
            ease 9.0 xoffset 58
            repeat
        parallel:
            ease 12.0 yoffset 12
            ease 12.0 yoffset -12
            repeat

## Logo: tiny floaty bob so it feels alive without distracting.
transform menu_logo_float:
    subpixel True
    block:
        ease 4.0 yoffset -8
        ease 4.0 yoffset 8
        repeat

## A faint scanline/flicker drift for the whole composition (optional polish).
transform menu_drift_slow:
    subpixel True
    block:
        ease 16.0 xoffset 12
        ease 16.0 xoffset -12
        repeat


## ---- Per-character sprite placement (different art heights) -----------------
## Lucy sprites are ~2025px tall; Dorio ~1400px. These zooms seat them with
## feet near the bottom like Rebecca's sprite_center. Tune zoom to taste.
transform lucy_center:
    zoom 0.40
    xanchor 0.5
    xpos 0.5
    yanchor 1.0
    ypos 1.02
    yoffset 8

transform lucy_left:
    zoom 0.40
    xanchor 0.5
    xpos 0.28
    yanchor 1.0
    ypos 1.02

transform lucy_right:
    zoom 0.40
    xanchor 0.5
    xpos 0.72
    yanchor 1.0
    ypos 1.02

transform dorio_center:
    zoom 0.58
    xanchor 0.5
    xpos 0.5
    yanchor 1.0
    ypos 1.02
    yoffset 8

transform dorio_left:
    zoom 0.58
    xanchor 0.5
    xpos 0.30
    yanchor 1.0
    ypos 1.02

transform dorio_right:
    zoom 0.58
    xanchor 0.5
    xpos 0.70
    yanchor 1.0
    ypos 1.02
