screen config():
    tag menu

    use game_menu("设置", "config", content_width=1440, subtitle="CONFIG", watermark="SYSTEM"):
        fixed:
            xfill True
            yfill True

            hbox:
                xalign 0.5
                ypos 36
                spacing 72

                # ---------------- 左栏：画面与阅读 ----------------
                vbox:
                    xsize 640
                    spacing 34

                    hbox:
                        spacing 12
                        text "✦" style "lr_cfg_sec_star" color "#7ef0e8"
                        text "画面与阅读" style "lr_cfg_heading"

                    hbox:
                        yalign 0.5
                        spacing 28
                        text "画面模式" style "lr_cfg_label" min_width 176
                        hbox:
                            style_prefix "lr_toggle"
                            spacing 16
                            textbutton "窗口模式" action Preference("display", "window")
                            textbutton "全屏模式" action Preference("display", "fullscreen")

                    hbox:
                        yalign 0.5
                        spacing 28
                        text "文本快进" style "lr_cfg_label" min_width 176
                        hbox:
                            style_prefix "lr_toggle"
                            spacing 16
                            textbutton "仅已读文本" action Preference("skip", "seen")
                            textbutton "全部文本" action Preference("skip", "all")

                    use lr_config_slider("文字显示速度", Preference("text speed"), "cyan")
                    use lr_config_slider("自动阅读等待", Preference("auto-forward time"), "amber")
                    use lr_config_slider("对话框透明度", FieldValue(persistent, "say_opacity", range=1.0, style="slider"), "cyan")

                # 极细竖向分隔线
                add Solid("#dce8f838") xysize (1, 510) yalign 0.5

                # ---------------- 右栏：声音 ----------------
                vbox:
                    xsize 640
                    spacing 42

                    hbox:
                        spacing 12
                        text "✦" style "lr_cfg_sec_star" color "#f6a4cc"
                        text "声音" style "lr_cfg_heading"

                    use lr_config_slider("背景音乐", Preference("music volume"), "pink")
                    use lr_config_slider("效果音", Preference("sound volume"), "cyan")
                    use lr_config_slider("语音", Preference("voice volume"), "amber")

            # 底部对话框透明度实时预览条
            fixed:
                xalign 0.5
                ypos 618
                xysize (980, 92)

                add Transform("assets/ui/lightrail/say_veil.png", xysize=(980, 92), alpha=persistent.say_opacity)

                text "「今晚的荧光棒之海，也一定能照亮那道光轨吧。」":
                    style "lr_cfg_preview"
                    align (0.5, 0.56)


screen lr_config_slider(label, setting, tint):

    hbox:
        yalign 0.5
        spacing 24

        text label style "lr_cfg_label" min_width 176

        bar:
            style "lr_cfg_bar"
            alt label
            value setting
            left_bar Frame("assets/ui/lightrail/slider_" + tint + ".png", 12, 0)
            thumb ("assets/ui/lightrail/thumb_" + tint + ".png")


## --------- Style ---------

style lr_cfg_sec_star is default:
    font say_text_font
    size 24
    yalign 0.5

style lr_cfg_heading is default:
    size 34
    color "#f8f4ff"
    outlines [(1, "#081224aa", 0, 1)]
    yalign 0.5

style lr_cfg_label is default:
    size 26
    color "#e4edf8"
    outlines [(1, "#081224aa", 0, 1)]
    yalign 0.5

style lr_toggle_button is button:
    background None
    hover_background "assets/ui/lightrail/toggle_hover.png"
    selected_background "assets/ui/lightrail/toggle_active.png"
    selected_hover_background "assets/ui/lightrail/toggle_active.png"
    xysize (176, 52)
    padding (0, 0)
    activate_sound btn_sound

style lr_toggle_button_text is button_text:
    size 25
    color "#b8cadfaa"
    hover_color "#ffffff"
    selected_color "#ffffff"
    align (0.5, 0.44)
    outlines [(1, "#081224aa", 0, 1)]

style lr_cfg_bar is slider:
    xysize (420, 34)
    right_bar Frame("assets/ui/lightrail/slider_track.png", 10, 0)
    thumb_shadow None
    thumb_offset 17
    left_gutter 0
    right_gutter 0
    bar_invert False
    mouse "default"
    yalign 0.5

style lr_cfg_preview is default:
    font say_text_font
    size 28
    color "#edf4fcee"
    outlines [(1, "#081224cc", 0, 1)]
