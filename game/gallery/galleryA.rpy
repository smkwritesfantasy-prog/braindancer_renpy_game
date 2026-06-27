init python:
    g = Gallery()

    g.button("pg1_1")
    g.condition("persistent.pg1_1")
    g.image("gallery/images/CGs/1.png")

    g.button("pg1_2")
    g.condition("persistent.pg1_2")
    g.image("gallery/images/CGs/2.png")

    g.button("pg1_3")
    g.condition("persistent.pg1_3")
    g.image("gallery/images/CGs/3.png")

    g.button("pg1_4")
    g.condition("persistent.pg1_4")
    g.image("gallery/images/CGs/4.png")

    g.button("pg1_5")
    g.condition("persistent.pg1_5")
    g.image("gallery/images/CGs/5.png")

    g.button("pg2_1")
    g.condition("persistent.pg2_1")
    g.image("gallery/images/CGs/1.png")

    g.button("pg2_2")
    g.condition("persistent.pg2_2")
    g.image("gallery/images/CGs/2.png")

    g.button("pg2_3")
    g.condition("persistent.pg2_3")
    g.image("gallery/images/CGs/3.png")

    g.button("pg2_4")
    g.condition("persistent.pg2_4")
    g.image("gallery/images/CGs/4.png")

    g.button("pg2_5")
    g.condition("persistent.pg2_5")
    g.image("gallery/images/CGs/5.png")

default gallery_action = 0
screen gallery():

    if gallery_action == 0:
        use galleryA
    elif gallery_action == 1:
        use galleryB
    #elif gallery_action == 2:
    #    use galleryC
    #elif gallery_action == 3:
    #    use galleryD

screen galleryA:
    tag menu
    use game_menu

    viewport at slidein:

        add g.make_button("pg1_1","gallery/images/thumbnail/pg1_1.png", locked = "gallery/images/thumbnail/locked.png") xpos 484 ypos 312
        add g.make_button("pg1_2","gallery/images/thumbnail/pg1_2.png", locked = "gallery/images/thumbnail/locked.png") xpos 802 ypos 312
        add g.make_button("pg1_3","gallery/images/thumbnail/pg1_3.png", locked = "gallery/images/thumbnail/locked.png") xpos 1120 ypos 312
        add g.make_button("pg1_4","gallery/images/thumbnail/pg1_4.png", locked = "gallery/images/thumbnail/locked.png") xpos 643 ypos 477
        add g.make_button("pg1_5","gallery/images/thumbnail/pg1_5.png", locked = "gallery/images/thumbnail/locked.png") xpos 961 ypos 477


        #imagebutton auto "gui/gallery_buttons/prev_%s.png" action NullAction() focus_mask True xpos 737 ypos 335
        imagebutton auto "gui/gallery_buttons/next_%s.png" action SetVariable("gallery_action", 1) focus_mask True xpos 1055 ypos 335

screen galleryB:
    tag menu
    use game_menu

    viewport at slidein:
        add g.make_button("pg2_1","gallery/images/thumbnail/pg2_1.png", locked = "gallery/images/thumbnail/locked.png") xpos 484 ypos 312
        add g.make_button("pg2_2","gallery/images/thumbnail/pg2_2.png", locked = "gallery/images/thumbnail/locked.png") xpos 802 ypos 312
        add g.make_button("pg2_3","gallery/images/thumbnail/pg2_3.png", locked = "gallery/images/thumbnail/locked.png") xpos 1120 ypos 312
        add g.make_button("pg2_4","gallery/images/thumbnail/pg2_4.png", locked = "gallery/images/thumbnail/locked.png") xpos 643 ypos 477
        add g.make_button("pg2_5","gallery/images/thumbnail/pg2_5.png", locked = "gallery/images/thumbnail/locked.png") xpos 961 ypos 477


        imagebutton auto "gui/gallery_buttons/prev_%s.png" action SetVariable("gallery_action", 0) focus_mask True xpos 737 ypos 335
        #imagebutton auto "gui/gallery_buttons/next_%s.png" action SetVariable("gallery_action", 2) focus_mask True xpos 1055 ypos 335
