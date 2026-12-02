## 设置、存档与读档共用的菜单布局

screen game_menu(title, page, content_width=1306):

    add "assets/ui/wota/backdrop.jpg"

    if main_menu:
        key "game_menu" action Return()

    add "assets/ui/wota/lightsticks.png" pos (120, 74)
    text "光轨" style "wota_brand" pos (215, 77)
    text "WOTA" style "wota_brand_mark" pos (217, 130)

    text title:
        style "wota_page_title"
        xalign 0.5
        ypos 65

    add Solid("#A0DCD665") xalign 0.5 ypos 147 xysize (content_width, 1)

    fixed:
        xalign 0.5
        ypos 170
        xysize (content_width, 700)
        transclude

    add "assets/ui/wota/stage-rail.png" xalign 0.5 ypos 900

    hbox:
        xalign 0.5
        ypos 926
        spacing 8

        if not main_menu:
            use wota_stage_button("存档", "mint", ShowMenu("save"), page == "save")

        use wota_stage_button("读档", "lilac", ShowMenu("load"), page == "load")
        use wota_stage_button("设置", "pink", ShowMenu("config"), page == "config")

        if not main_menu:
            use wota_stage_button("主菜单", "peach", MainMenu())

        use wota_stage_button("退出游戏", "blue", Quit())
        use wota_stage_button(("返回主菜单" if main_menu else "返回游戏"), "gold", Return())


screen wota_stage_button(caption, tint, command, active=False):

    button:
        style "wota_stage_button"
        action command
        selected active
        alt caption

        vbox:
            align (0.5, 0.5)
            spacing 0

            add ("assets/ui/wota/stick-" + tint + ".png"):
                xalign 0.5
                alpha (1.0 if active else 0.68)

            text caption style "wota_stage_label"


## --------- Style ---------

style wota_brand is default:
    font say_text_font
    size 50
    color "#F5F1FC"

style wota_brand_mark is default:
    size 20
    kerning 4
    color "#A6E5D9"

style wota_page_title is default:
    font say_text_font
    size 61
    color "#F8F3FF"

style wota_stage_button is button:
    background None
    hover_background Frame("assets/ui/wota/hover.png", 26, 26)
    selected_background Frame("assets/ui/wota/selected.png", 26, 26)
    selected_hover_background Frame("assets/ui/wota/selected.png", 26, 26)
    xysize (174, 89)
    padding (0, 0)
    activate_sound btn_sound

style wota_stage_label is button_text:
    font say_text_font
    size 27
    color "#E1E9FD"
    hover_color "#FFFFFF"
    selected_color "#BEFAEC"
    xalign 0.5

style wota_chip_button is button:
    background Frame("assets/ui/wota/chip.png", 24, 24)
    hover_background Frame("assets/ui/wota/hover.png", 26, 26)
    selected_background Frame("assets/ui/wota/selected.png", 26, 26)
    selected_hover_background Frame("assets/ui/wota/selected.png", 26, 26)
    padding (14, 0)
    ysize 48
    activate_sound btn_sound

style wota_chip_button_text is button_text:
    size 22
    color "#DDE5F8"
    hover_color "#FFFFFF"
    selected_color "#BEFAEC"
    insensitive_color "#8898B8"
    align (0.5, 0.5)
