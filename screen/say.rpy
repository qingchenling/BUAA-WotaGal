## System Screen
## id="who"     接收 who_* 参数
## id="what"    接收 what_* 参数
## id="window"  接收 window_* 参数

init python:
    def remember_say_portrait():
        # 对话界面会随每句对白重建，上一轮是否显示立绘由当前游戏上下文记录。
        portrait = renpy.get_widget("say", "portrait", layer=config.say_layer)
        renpy.context().say_portrait_visible = portrait is not None


transform say_slide_in(old_widget=None, new_widget=None):
    delay 0.32
    subpixel True
    new_widget
    alpha 0.0
    yoffset 56
    easeout 0.32 alpha 1.0 yoffset 0

transform say_slide_out(old_widget=None, new_widget=None):
    delay 0.24
    subpixel True
    old_widget
    alpha 1.0
    yoffset 0
    easein 0.24 alpha 0.0 yoffset 40
    new_widget
    alpha 1.0
    yoffset 0


transform say_portrait_enter:
    subpixel True
    alpha 0.0
    yoffset 28
    easeout 0.3 alpha 1.0 yoffset 0


image dialogue_ctc:
    Transform("assets/ui/lightrail/ctc_stick.png", xysize=(34, 34))
    alpha 1.0
    ease 0.65 alpha 0.55
    ease 0.65 alpha 1.0
    repeat


transform say_quick_fade:
    alpha 0.0

    on appear:
        alpha 1.0

    on show:
        easeout 0.18 alpha 1.0

    on hide:
        easeout 0.18 alpha 0.0


screen say(who, what, portrait=None):
    default portrait_enters = not getattr(renpy.context(), "say_portrait_visible", False)
    default quick_hovered = False

    window id "window":
        style "say_window"

        fixed:
            add Transform("assets/ui/lightrail/say_veil.png", alpha=persistent.say_opacity):
                xysize (1920, 350)
                yalign 1.0

            if portrait is not None:
                add portrait id "portrait":
                    at ([say_portrait_enter] if portrait_enters else [])
                    xpos 82
                    yalign 1.0
                    zoom 1.25

            if who is not None:
                fixed:
                    xpos 426
                    ypos 52
                    xysize (440, 74)

                    text who id "who":
                        style "say_who"
                        font say_text_font
                        size 40
                        xpos 8
                        ypos 2

                    add "assets/ui/lightrail/say_name_wisp.png":
                        pos (0, 44)

            text what id "what":
                style "say_what"
                font say_text_font
                size 33
                color ("#ffa94d" if (renpy.in_rollback() or renpy.is_seen()) else "#f2f7fb")
                xpos 434
                ypos 138
                xsize 1230

            mousearea:
                xfill True
                yfill True
                hovered SetScreenVariable("quick_hovered", True)
                unhovered SetScreenVariable("quick_hovered", False)

            showif quick_hovered:
                hbox at say_quick_fade:
                    style_prefix "say_quick"
                    xalign 1.0
                    yalign 1.0
                    xoffset -34
                    yoffset -14
                    spacing 4

                    textbutton _("SAVE") action ShowMenu("save")
                    textbutton _("LOAD") action ShowMenu("load")
                    textbutton _("Q.SAVE") action QuickSave()
                    textbutton _("Q.LOAD") action QuickLoad()

                    null width 10

                    textbutton _("AUTO") action Preference("auto-forward", "toggle")
                    textbutton _("SKIP") action Skip()
                    textbutton _("CONFIG") action ShowMenu("config")

                    null width 10

                    textbutton _("TITLE") action MainMenu()
                    textbutton _("QUIT") action Quit()


## --------- Style ---------

style say_window is window:
    background None
    padding (0, 0)
    xfill True
    ysize 350
    yalign 1.0

style say_who is default:
    color "#f6fbff"
    outlines [(2, "#091326cc", 0, 1)]

style say_what is default:
    color "#f2f7fb"
    line_spacing 10
    outlines [(2, "#081224dd", 0, 1)]

style say_quick_button is button:
    background None
    hover_background Solid("#7ff0e620")
    selected_background Solid("#7ff0e616")
    selected_hover_background Solid("#7ff0e62c")
    padding (9, 4)
    yminimum 34

style say_quick_button_text is button_text:
    font en_font
    size 21
    kerning 1
    color "#c8d8e8cc"
    hover_color "#ffffff"
    selected_color "#7ff0e6"
    selected_hover_color "#c4fcf7"
    insensitive_color "#7c8ca0"
    outlines [(1, "#081224dd", 0, 1)]
