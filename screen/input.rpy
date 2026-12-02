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

    add "assets/ui/wota/registration-shade.png" xysize (1920, 1080)
    add "assets/ui/wota/registration.png" pos (556, 300)

    text "BEIHANG UNIVERSITY" style "registration_note" size 17 pos (676, 401) yanchor 0.5
    text "新生报到卡" style "registration_heading" pos (674, 444) yanchor 0.5
    text "报到" style "registration_stamp" pos (1215, 428) anchor (0.5, 0.5)

    text "姓名" style "registration_note" size 26 pos (674, 527) yanchor 0.5
    input id "input":
        alt prompt
        style "registration_signature"
        pos (674, 575)
        yanchor 0.5
        xmaximum 572

    text "请在横线上签名" style "registration_note" pos (674, 665) yanchor 0.5
    textbutton "确认报到  →":
        style_prefix "registration_confirm"
        pos (1061, 637)
        action Function(submit_registration)

    text "Enter 确认":
        style "registration_note"
        pos (960, 758)
        anchor (0.5, 0.5)
        color "#ffffff"
        outlines [(1, "#183550", 0, 1)]


## --------- Style ---------

style registration_note is default:
    size 22
    color "#47647b"

style registration_heading is default:
    font say_text_font
    size 47
    color "#233c55"

style registration_stamp is default:
    font say_text_font
    size 24
    color "#983c5b"

style registration_signature is input:
    font say_text_font
    size 48
    color "#244963"

style registration_confirm_button is button:
    background "assets/ui/wota/registration-button.png"
    hover_background Transform("assets/ui/wota/registration-button.png", matrixcolor=BrightnessMatrix(0.10))
    xysize (185, 55)
    padding (0, 0)
    activate_sound btn_sound

style registration_confirm_button_text is button_text:
    font say_text_font
    size 28
    color "#fcfff9"
    align (0.5, 0.5)
