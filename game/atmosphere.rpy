## BRAINDANCER MANAGER — atmospheric post-process overlays
## Vignette, god rays, lens flare, dust, sprite shadow.
## These are PNG overlays in images/fx/, layered over scenes with blend modes.
## ---------------------------------------------------------------------------

## ---- FX image definitions --------------------------------------------------
## Full-screen overlays are stretched to 1920x1080 to be safe.
image fx_vignette = Transform("images/fx/vignette.png", xysize=(1920, 1080))
image fx_vignette_cool = Transform("images/fx/vignette_cool.png", xysize=(1920, 1080))
image fx_godrays = Transform("images/fx/godrays.png", xysize=(1920, 1080))
image fx_godrays_cool = Transform("images/fx/godrays_cool.png", xysize=(1920, 1080))
image fx_lensflare = Transform("images/fx/lensflare.png", xysize=(1920, 1080))
image fx_dust = Transform("images/fx/dust.png", xysize=(1920, 1080))
image fx_shadow = "images/fx/sprite_shadow.png"


## ---- Blend-mode helpers ----------------------------------------------------
## NOTE: Ren'Py's `blend` transform property is build-dependent and can raise
## KeyError on some renderers. We use plain alpha compositing instead — the FX
## PNGs already have their light baked into RGB, so they read correctly as
## normal overlays. (If you want true additive glow and your build supports it,
## you can add `addition 1.0` to these transforms.)

transform godrays_anim:
    alpha 0.0
    xoffset -30
    linear 1.2 alpha 0.55
    block:
        parallel:
            ease 6.0 xoffset 30
            ease 6.0 xoffset -30
            repeat
        parallel:
            ease 4.0 alpha 0.40
            ease 4.0 alpha 0.60
            repeat


## ---- Lens flare: subtle pulse ----------------------------------------------
transform lensflare_anim:
    alpha 0.0
    zoom 1.0
    linear 1.0 alpha 0.7
    block:
        parallel:
            ease 3.5 alpha 0.5
            ease 3.5 alpha 0.8
            repeat
        parallel:
            ease 5.0 zoom 1.03
            ease 5.0 zoom 1.0
            repeat


## ---- Dust: slow vertical float + fade --------------------------------------
transform dust_anim:
    alpha 0.0
    yoffset 0
    linear 2.0 alpha 0.35
    block:
        parallel:
            linear 30.0 yoffset -60
            linear 0.0 yoffset 0
            repeat
        parallel:
            ease 5.0 alpha 0.25
            ease 5.0 alpha 0.40
            repeat


## ---- Vignette: static, just sits there -------------------------------------
transform vignette_show:
    alpha 0.0
    linear 0.6 alpha 1.0


## ===========================================================================
## ATMOSPHERE PRESETS
## Call:  show_atmosphere("warm")   /   hide_atmosphere()
## Presets stack the right overlays at the right zorders so you don't have to
## remember them. Add to a scene right after the `scene bg ...` line.
## ===========================================================================
##
## zorder convention:
##   scene bg          : default (0)
##   sprites           : default (~0, shown after)
##   fx (rays/dust)    : 50
##   vignette          : 80
##   lens flare        : 90
##
## Vignette goes ABOVE sprites for a framed look; rays/dust go below.

init python:
    def show_atmosphere(preset="warm"):
        # Clear any prior atmosphere first.
        for layer in ("atmos_rays", "atmos_dust", "atmos_vig", "atmos_flare"):
            renpy.hide(layer)

        # Respect the player's post-FX toggle.
        if not persistent.fx_enabled:
            return

        if preset == "warm":
            renpy.show("fx_godrays", at_list=[godrays_anim], tag="atmos_rays", zorder=50)
            renpy.show("fx_dust", at_list=[dust_anim], tag="atmos_dust", zorder=51)
            renpy.show("fx_vignette", at_list=[vignette_show], tag="atmos_vig", zorder=80)

        elif preset == "cool":
            renpy.show("fx_godrays_cool", at_list=[godrays_anim], tag="atmos_rays", zorder=50)
            renpy.show("fx_dust", at_list=[dust_anim], tag="atmos_dust", zorder=51)
            renpy.show("fx_vignette_cool", at_list=[vignette_show], tag="atmos_vig", zorder=80)

        elif preset == "flare":
            renpy.show("fx_lensflare", at_list=[lensflare_anim], tag="atmos_flare", zorder=90)
            renpy.show("fx_vignette", at_list=[vignette_show], tag="atmos_vig", zorder=80)

        elif preset == "night":
            # Cool vignette + dust, no rays (interiors at night)
            renpy.show("fx_dust", at_list=[dust_anim], tag="atmos_dust", zorder=51)
            renpy.show("fx_vignette_cool", at_list=[vignette_show], tag="atmos_vig", zorder=80)

        elif preset == "vignette":
            # Minimal: just the dark frame.
            renpy.show("fx_vignette", at_list=[vignette_show], tag="atmos_vig", zorder=80)

    def hide_atmosphere():
        for layer in ("atmos_rays", "atmos_dust", "atmos_vig", "atmos_flare"):
            renpy.hide(layer)


## ===========================================================================
## OPTIONAL: global toggle so players can turn post-FX off (perf / taste).
## Wired into Preferences as a checkbox.
## ===========================================================================
default persistent.fx_enabled = True

## Convenience label wrappers that respect the toggle.
label atmos(preset="warm"):
    if persistent.fx_enabled:
        $ show_atmosphere(preset)
    return

label atmos_off:
    $ hide_atmosphere()
    return
