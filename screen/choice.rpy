## System Screen

screen choice(items):
    modal True
    style_prefix "choice"

    add "#0a122466"

    vbox:
        xalign 0.5
        yalign 0.44
        spacing 16

        hbox:
            xpos 34
            spacing 12
            text "SELECT" style "choice_eyebrow_en"
            text "//  抉择" style "choice_eyebrow_cn"

        viewport:
            xsize 980
            ymaximum 640
            yfill False
            mousewheel "change"
            draggable True
            pagekeys True

            vbox:
                spacing 14

                for idx, item in enumerate(items, 1):
                    button:
                        style "choice_button"
                        action item.action
                        selected item.chosen

                        hbox:
                            yalign 0.5
                            spacing 34

                            text ("%02d" % idx) style "choice_num_text"
                            text item.caption style "choice_button_text"


## --------- Style ---------

style choice_eyebrow_en is default:
    font en_font
    size 20
    kerning 3
    color "#98d8e6"
    outlines [(1, "#081224cc", 0, 1)]

style choice_eyebrow_cn is default:
    size 20
    kerning 2
    color "#d8e4f2cc"
    outlines [(1, "#081224cc", 0, 1)]

style choice_button is button:
    background Frame("assets/ui/lightrail/choice_idle.png", Borders(120, 18, 48, 18))
    hover_background Frame("assets/ui/lightrail/choice_hover.png", Borders(120, 18, 48, 18))
    selected_background Frame("assets/ui/lightrail/choice_hover.png", Borders(120, 18, 48, 18))
    xfill True
    yminimum 88
    padding (42, 18, 56, 18)
    activate_sound btn_sound

style choice_num_text is button_text:
    font en_font
    size 30
    color "#9bb4cc"
    hover_color "#ffd588"
    selected_color "#ffd588"
    min_width 56
    yalign 0.5

style choice_button_text is button_text:
    font say_text_font
    size 34
    color "#eef5fc"
    hover_color "#ffffff"
    selected_color "#7ff0e6"
    insensitive_color "#8c9eb4"
    outlines [(1, "#081224cc", 0, 1)]
    yalign 0.5
