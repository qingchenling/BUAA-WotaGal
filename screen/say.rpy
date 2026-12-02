## System Screen
## id="who"     接收 who_* 参数
## id="what"    接收 what_* 参数
## id="window"  接收 window_* 参数

transform say_slide_in(old_widget=None, new_widget=None):
    delay 0.32
    subpixel True
    new_widget
    alpha 0.0
    yoffset 72
    easeout 0.32 alpha 1.0 yoffset 0

transform say_slide_out(old_widget=None, new_widget=None):
    delay 0.24
    subpixel True
    old_widget
    alpha 1.0
    yoffset 0
    easein 0.24 alpha 0.0 yoffset 48
    new_widget
    alpha 1.0
    yoffset 0


screen say(who, what):
    window id "window":
        style "say_window"

        fixed:
            add "assets/ui/say_gradient.png":
                xysize (1920, 320)
                yalign 1.0

            if who is not None:
                fixed:
                    xpos 350
                    ypos 48
                    xysize (396, 56)

                    add "assets/ui/say_nameplate.png"

                    text who id "who":
                        style "say_who"
                        font say_text_font
                        size 36
                        xpos 18
                        yalign 0.5

            text what id "what":
                style "say_what"
                font say_text_font
                size 32
                xpos 368
                ypos (125 if who is not None else 100)
                xsize 1296

            hbox:
                style_prefix "say_quick"
                xalign 1.0
                yalign 1.0
                xoffset -28
                yoffset -13
                spacing 6

                textbutton _("SAVE") action ShowMenu("save")
                textbutton _("LOAD") action ShowMenu("load")
                textbutton _("Q.SAVE") action QuickSave()
                textbutton _("Q.LOAD") action QuickLoad()

                null width 8

                textbutton _("AUTO") action Preference("auto-forward", "toggle")
                textbutton _("SKIP") action Skip()
                textbutton _("CONFIG") action ShowMenu("config")

                null width 8

                textbutton _("TITLE") action MainMenu()
                textbutton _("QUIT") action Quit()


## --------- Style ---------

style say_window is window:
    background None
    padding (0, 0)
    xfill True
    ysize 320
    yalign 1.0

style say_who is default:
    color "#d9edef"
    outlines [(1, "#0b1728cc", 0, 1)]

style say_what is default:
    color "#edf4f7"
    line_spacing 8
    outlines [(1, "#0b1728dd", 0, 1)]

style say_quick_button is button:
    background None
    hover_background Solid("#bde5ec24")
    selected_background Solid("#bde5ec18")
    selected_hover_background Solid("#bde5ec30")
    padding (8, 4)
    yminimum 36

style say_quick_button_text is button_text:
    size 27
    color "#d6e0ec"
    hover_color "#ffffff"
    selected_color "#a8d8d9"
    selected_hover_color "#cdf7f7"
    insensitive_color "#91a0b0"
    outlines [(1, "#0b1728dd", 0, 1)]
