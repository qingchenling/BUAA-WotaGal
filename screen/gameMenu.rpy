## 设置、存档与读档共用的菜单布局（统一顶栏 + 统一底部光轨导航栏）

screen game_menu(title, page, content_width=1500, subtitle="", watermark=""):

    add "assets/ui/lightrail/menu_backdrop.jpg"

    if main_menu:
        key "game_menu" action Return()

    if watermark:
        text watermark:
            style "lr_menu_watermark"
            xalign 0.96
            ypos -22

    # ---------------- 统一顶栏 ----------------
    hbox:
        pos (78, 42)
        spacing 16

        text "光轨" style "lr_brand_cn"

        vbox:
            yalign 0.56
            spacing 0
            text "DAHUO" style "lr_brand_en"
            text "LIGHT" style "lr_brand_en"

        text "✦" style "lr_brand_star"

        text title style "lr_page_title"

        if subtitle:
            text subtitle style "lr_page_subtitle"

    add Solid("#e6e0fa7a") pos (0, 128) xysize (560, 1)

    # ---------------- 主内容区 ----------------
    fixed:
        xalign 0.5
        ypos 164
        xysize (content_width, 760)
        transclude

    # ---------------- 统一底部光轨导航栏 ----------------
    hbox:
        xalign 0.5
        ypos 992
        spacing 14

        if not main_menu:
            use lr_bottom_nav_button("招式", ShowMenu("skills"), page == "skills")
            text "·" style "lr_nav_dot"
            use lr_bottom_nav_button("存档", ShowMenu("save"), page == "save")
            text "·" style "lr_nav_dot"

        use lr_bottom_nav_button("读档", ShowMenu("load"), page == "load")
        text "·" style "lr_nav_dot"

        use lr_bottom_nav_button("设置", ShowMenu("config"), page == "config")
        text "·" style "lr_nav_dot"

        if not main_menu:
            use lr_bottom_nav_button("主菜单", MainMenu())
            text "·" style "lr_nav_dot"

        use lr_bottom_nav_button("退出游戏", Quit())
        text "·" style "lr_nav_dot"

        use lr_bottom_nav_button(("返回主菜单" if main_menu else "返回游戏"), Return())


screen lr_bottom_nav_button(caption, command, active=False):

    button:
        style "lr_nav_button"
        action command
        selected active
        alt caption

        text caption style "lr_nav_label"


## --------- Style ---------

style lr_menu_watermark is default:
    font en_font
    size 180
    kerning 6
    color "#ffffff1a"

style lr_brand_cn is default:
    size 58
    color "#fcf8ff"
    outlines [(1, "#0a1226aa", 0, 1)]
    yalign 0.5

style lr_brand_en is default:
    font en_font
    size 17
    kerning 2
    color "#c8daeecc"

style lr_brand_star is default:
    font say_text_font
    size 20
    color "#ffe8b8e0"
    yalign 0.55

style lr_page_title is default:
    size 44
    color "#faf6ff"
    outlines [(1, "#0a1226aa", 0, 1)]
    yalign 0.52

style lr_page_subtitle is default:
    font en_font
    size 20
    kerning 3
    color "#c0d0e6bb"
    yalign 0.66

style lr_nav_button is button:
    background None
    hover_background "assets/ui/lightrail/nav_hover.png"
    selected_background "assets/ui/lightrail/nav_active.png"
    selected_hover_background "assets/ui/lightrail/nav_active.png"
    xysize (180, 64)
    padding (0, 0)
    activate_sound btn_sound

style lr_nav_label is button_text:
    size 27
    color "#cddaf0cc"
    hover_color "#ffffff"
    selected_color "#ffffff"
    align (0.5, 0.42)
    outlines [(1, "#081224cc", 0, 1)]

style lr_nav_dot is default:
    size 24
    color "#c8d8ee88"
    yalign 0.42
