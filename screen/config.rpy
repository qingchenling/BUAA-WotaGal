screen config():
    tag menu

    use game_menu("设置", "config"):
        hbox:
            spacing 26

            frame:
                style "wota_config_card"

                vbox:
                    spacing 24

                    text "画面与阅读" style "wota_config_heading"

                    vbox:
                        spacing 10
                        text "画面模式" style "wota_config_label"

                        hbox:
                            style_prefix "wota_chip"
                            spacing 12
                            textbutton "窗口模式" action Preference("display", "window") xsize 152
                            textbutton "全屏模式" action Preference("display", "fullscreen") xsize 152

                    vbox:
                        spacing 10
                        text "文本快进" style "wota_config_label"

                        hbox:
                            style_prefix "wota_chip"
                            spacing 12
                            textbutton "仅已读文本" action Preference("skip", "seen") xsize 152
                            textbutton "全部文本" action Preference("skip", "all") xsize 152

                    use wota_config_slider("文字显示速度", Preference("text speed"), "bar_mint")
                    use wota_config_slider("自动阅读等待", Preference("auto-forward time"), "bar_lilac")

            frame:
                style "wota_config_card"

                vbox:
                    spacing 32

                    text "声音" style "wota_config_heading" color "#FFD3E7"

                    use wota_config_slider("背景音乐", Preference("music volume"), "bar_pink")
                    use wota_config_slider("效果音", Preference("sound volume"), "bar_mint")
                    use wota_config_slider("语音", Preference("voice volume"), "bar_lilac")


screen wota_config_slider(label, setting, tint):

    vbox:
        spacing 8

        text label style "wota_config_label"

        bar:
            style "wota_config_bar"
            alt label
            value setting
            left_bar Frame("assets/ui/wota/" + tint + ".png", 14, 0)


## --------- Style ---------

style wota_config_card is frame:
    background None
    xysize (640, 703)
    padding (34, 32, 34, 26)

style wota_config_heading is default:
    font say_text_font
    size 43
    color "#B9F0E4"

style wota_config_label is default:
    size 27
    color "#ECEDF9"

style wota_config_bar is slider:
    xysize (568, 34)
    right_bar Frame("assets/ui/wota/track.png", 12, 0)
    thumb "assets/ui/wota/thumb.png"
    thumb_shadow None
    thumb_offset 17
    left_gutter 0
    right_gutter 0
    bar_invert False
    mouse "default"
