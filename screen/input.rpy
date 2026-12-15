screen input(prompt):
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 60

        text prompt:
            size 32
        input id "input":
            size 48


init python:
    def submit_registration():
        field = renpy.get_displayable("registration_input", "input")
        name = field.content
        if field.edit_text:
            caret = field.caret_pos
            name = name[:caret] + field.edit_text + name[caret:]
        return name


screen registration_input(prompt):
    modal True

    # 轻柔暖雾压暗，保留背后天空之境的光感
    add "#0d1a2e66"

    # 左上角柔和章节角标
    hbox:
        pos (56, 38)
        spacing 14
        text "光轨" style "reg_corner_cn"
        text "//  DAHUO LIGHT" style "reg_corner_en"

    # 象牙纸纹北航新生报到卡（920x540）
    fixed:
        pos (500, 250)
        xysize (920, 540)

        add "assets/ui/lightrail/reg_card.png"

        text "FRESHMAN REGISTRATION":
            style "registration_en"
            pos (84, 96)

        text "新生报到卡":
            style "registration_heading"
            pos (82, 126)

        text "报到":
            style "registration_stamp"
            pos (686, 140)
            anchor (0.5, 0.5)

        vbox:
            pos (84, 272)
            spacing 0
            text "姓名" style "registration_label"
            text "NAME" style "registration_label_en"

        input id "input":
            alt prompt
            style "registration_signature"
            pos (176, 296)
            yanchor 0.5
            xmaximum 520

        text "请在横线上签名":
            style "registration_note"
            pos (84, 412)

        textbutton "确认报到  →":
            style_prefix "registration_confirm"
            pos (524, 396)
            action Function(submit_registration)

    text "ENTER  确认签名":
        style "registration_enter_hint"
        xalign 0.5
        ypos 834


## --------- Style ---------

style reg_corner_cn is default:
    size 38
    color "#fcfdff"
    outlines [(1, "#0a1628aa", 0, 1)]

style reg_corner_en is default:
    font en_font
    size 18
    kerning 3
    color "#d8e8f8cc"
    yalign 0.65

style registration_en is default:
    font en_font
    size 16
    kerning 2
    color "#54728e"

style registration_heading is default:
    font say_text_font
    size 38
    color "#203852"

style registration_stamp is default:
    font say_text_font
    size 30
    color "#b03444"

style registration_label is default:
    size 24
    color "#3e5872"

style registration_label_en is default:
    font en_font
    size 13
    kerning 2
    color "#6c86a0"

style registration_note is default:
    size 20
    color "#5c7690"

style registration_signature is input:
    font say_text_font
    size 48
    color "#1c3f5c"

style registration_confirm_button is button:
    background "assets/ui/lightrail/reg_btn_idle.png"
    hover_background "assets/ui/lightrail/reg_btn_hover.png"
    xysize (206, 58)
    padding (0, 0)
    activate_sound btn_sound

style registration_confirm_button_text is button_text:
    font say_text_font
    size 26
    color "#fcf9f0"
    hover_color "#fff2d0"
    align (0.5, 0.48)

style registration_enter_hint is default:
    font en_font
    size 20
    kerning 2
    color "#f2f8ffdd"
    outlines [(1, "#0a182ccc", 0, 1)]
