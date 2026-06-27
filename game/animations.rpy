transform delay_screen:
    alpha 0.0
    pause 0.6
    linear 0.2 alpha 1.0

transform stretch(delay):
    yzoom 0.0
    pause delay
    linear 0.2 yzoom 1.0

transform fadein:
    alpha 0.0
    linear 0.1 alpha 1.0

transform slidein:
    alpha 0.0
    xoffset -50
    linear 0.5 alpha 1.0 xoffset 0

image ctc_blink:
       "gui/ctc.png"
       linear 0.75 alpha 1.0
       linear 0.75 alpha 0.0
       repeat
