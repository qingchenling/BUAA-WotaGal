## System Screen

transform main_char_lin:
    subpixel True
    zoom 1.04
    xpos 1140
    ypos 150
    alpha 0.0
    xoffset 24
    easeout 0.65 alpha 1.0 xoffset 0

transform main_char_ye:
    subpixel True
    zoom 0.98
    xpos 1475
    ypos 215
    alpha 0.0
    xoffset 32
    pause 0.12
    easeout 0.65 alpha 1.0 xoffset 0

transform main_logo_in:
    subpixel True
    alpha 0.0
    yoffset -12
    easeout 0.55 alpha 1.0 yoffset 0


screen main_menu():
    tag menu

    add "assets/ui/lightrail/main_bg.jpg"

    add "assets/characters/ye_normal.png" at main_char_ye
    add "assets/characters/lin_normal.png" at main_char_lin

    add "assets/ui/lightrail/main_logo.png" pos (118, 138) at main_logo_in

    vbox:
        pos (122, 466)
        spacing 14

        use main_menu_entry("01", "开始故事", "NEW STORY", Start())
        use main_menu_entry("02", "继续旅途", "CONTINUE", Continue())
        use main_menu_entry("03", "记忆回溯", "LOAD", ShowMenu("load"))
        use main_menu_entry("04", "系统设定", "CONFIG", ShowMenu("config"))
        use main_menu_entry("05", "离开舞台", "EXIT", Quit())

    text "VER [config.version]  //  DAHUO LIGHT":
        style "main_menu_version"
        pos (136, 988)


screen main_menu_entry(num, title, subtitle, cmd):

    button:
        style "main_menu_entry_button"
        action cmd

        hbox:
            yalign 0.5
            spacing 20

            text num style "main_menu_entry_num"
            text title style "main_menu_entry_title"
            text subtitle style "main_menu_entry_sub"


## --------- Style ---------

style main_menu_entry_button is button:
    background None
    hover_background "assets/ui/lightrail/main_btn_hover.png"
    xysize (460, 68)
    padding (20, 0, 28, 4)
    activate_sound btn_sound

style main_menu_entry_num is button_text:
    font en_font
    size 25
    color "#9cc8d8"
    hover_color "#7ff0e6"
    insensitive_color "#5a6b80"
    yalign 0.5
    min_width 38

style main_menu_entry_title is button_text:
    size 34
    color "#f2f6fc"
    hover_color "#ffffff"
    insensitive_color "#78889c"
    outlines [(1, "#091224cc", 0, 1)]
    yalign 0.5

style main_menu_entry_sub is button_text:
    font en_font
    size 18
    kerning 2
    color "#98b0c8"
    hover_color "#ffd992"
    insensitive_color "#5a6b80"
    yalign 0.56

style main_menu_version is default:
    font en_font
    size 17
    kerning 3
    color "#b8cce0aa"
