## System Screen

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    style_prefix "confirm"

    key "game_menu" action no_action

    if message == layout.QUIT:
        $ accept = _("确定退出")
        $ note = _("未保存的剧情进度将会丢失。") if not main_menu else None
    else:
        $ accept = _("确认")
        $ note = None

    # 直接以轻柔暗幕覆盖当前实际画面
    add "#0a101e8c"

    fixed:
        xfill True
        ysize 460
        yalign 0.49

        add "assets/ui/lightrail/confirm_band.png" align (0.5, 0.5)

        fixed:
            xfill True
            ypos 142
            ysize 226

            vbox:
                align (0.5, 0.5)
                spacing 10

                text message style "confirm_message"

                if note:
                    text note style "confirm_note"

                null height 10

                hbox:
                    xalign 0.5
                    spacing 72

                    textbutton _("取消"):
                        style "confirm_button"
                        action no_action
                        default_focus True

                    textbutton accept:
                        style "confirm_button"
                        action yes_action


## --------- Style ---------

style confirm_message is default:
    xalign 0.5
    text_align 0.5
    size 42
    color "#f8faff"
    outlines [(1, "#081224cc", 0, 1)]

style confirm_note is default:
    xalign 0.5
    text_align 0.5
    size 23
    color "#c4d2e4"
    outlines [(1, "#081224cc", 0, 1)]

style confirm_button is button:
    background "assets/ui/lightrail/confirm_btn_idle.png"
    hover_background "assets/ui/lightrail/confirm_btn_hover.png"
    selected_background "assets/ui/lightrail/confirm_btn_hover.png"
    xysize (240, 64)
    padding (0, 0)
    activate_sound btn_sound

style confirm_button_text is button_text:
    size 29
    color "#d6e2f2"
    hover_color "#fff8e8"
    selected_color "#fff8e8"
    align (0.5, 0.42)
    outlines [(1, "#081224cc", 0, 1)]
