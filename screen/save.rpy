screen save():
    tag menu
    use game_menu("存档", "save", content_width=1500, subtitle="SAVE", watermark="MEMORY"):
        use file_slots("save")


screen load():
    tag menu
    use game_menu("读档", "load", content_width=1500, subtitle="LOAD", watermark="MEMORY"):
        use file_slots("load")


screen file_slots(mode):

    $ can_save = mode == "save" and FilePageName() != "a"

    # 胶卷页码切换器（右上对齐）
    hbox:
        style_prefix "lr_pager"
        xalign 1.0
        ypos -104
        spacing 8

        textbutton "‹" action FilePagePrevious()
        textbutton "A" action FilePage("auto") alt "自动存档"
        textbutton "Q" action FilePage("quick") alt "快速存档"
        text "|" style "lr_pager_sep"
        for page in range(1, 6):
            textbutton ("%02d" % page) action FilePage(page)
        textbutton "›" action FilePageNext(5)

    key "save_page_prev" action FilePagePrevious()
    key "save_page_next" action FilePageNext(5)

    # 3x2 拍立得/胶片记忆相册档位
    grid 3 2:
        xalign 0.5
        ypos 22
        xspacing 44
        yspacing 38

        for slot in range(1, 7):
            use lr_file_slot(slot, mode, can_save)


screen lr_file_slot(slot, mode, can_save):

    $ filled = FileLoadable(slot)
    $ screenshot = FileScreenshot(slot, empty=False) if filled else False
    $ slot_code = "NO." + FileSlotName(slot, 6, "A", "Q").zfill(2)

    button:
        style ("lr_slot_filled_button" if filled else "lr_slot_empty_button")
        action (FileSave(slot) if mode == "save" else FileLoad(slot))

        fixed:
            xysize (468, 332)

            if filled:
                if screenshot:
                    add Transform(screenshot, xysize=(424, 222), fit="cover"):
                        pos (22, 26)

                text slot_code:
                    style "lr_slot_num_dark"
                    pos (24, 256)

                text (FileSaveName(slot) or "未命名存档"):
                    style "lr_slot_title_dark"
                    pos (24, 282)
                    xmaximum 260
                    substitute False

                text FileTime(slot, format="%Y.%m.%d  %H:%M"):
                    style "lr_slot_time_dark"
                    xpos 444
                    xanchor 1.0
                    ypos 288
            else:
                text "EMPTY FRAME":
                    style "lr_slot_empty_en"
                    xalign 0.5
                    ypos 176

                text slot_code:
                    style "lr_slot_num_light"
                    pos (24, 256)

                text ("空档位 · 点击存档" if can_save else "空档位"):
                    style "lr_slot_empty_cn"
                    pos (24, 284)


## --------- Style ---------

style lr_pager_button is button:
    background None
    hover_background "assets/ui/lightrail/pager_active.png"
    selected_background "assets/ui/lightrail/pager_active.png"
    selected_hover_background "assets/ui/lightrail/pager_active.png"
    xysize (52, 44)
    padding (0, 0)
    activate_sound btn_sound

style lr_pager_button_text is button_text:
    font en_font
    size 25
    color "#c8d8eeaa"
    hover_color "#ffffff"
    selected_color "#ffebb8"
    align (0.5, 0.45)

style lr_pager_sep is default:
    size 24
    color "#c8d8ee66"
    yalign 0.45

style lr_slot_filled_button is button:
    background "assets/ui/lightrail/slot_filled.png"
    hover_background "assets/ui/lightrail/slot_filled_hover.png"
    selected_background "assets/ui/lightrail/slot_filled_hover.png"
    xysize (468, 332)
    padding (0, 0)
    activate_sound btn_sound

style lr_slot_empty_button is button:
    background "assets/ui/lightrail/slot_empty.png"
    hover_background "assets/ui/lightrail/slot_empty_hover.png"
    selected_background "assets/ui/lightrail/slot_empty_hover.png"
    xysize (468, 332)
    padding (0, 0)
    activate_sound btn_sound

style lr_slot_num_dark is default:
    font en_font
    size 18
    color "#5c6c84"

style lr_slot_title_dark is default:
    size 23
    color "#242e42"

style lr_slot_time_dark is default:
    font en_font
    size 17
    color "#727d8e"

style lr_slot_empty_en is default:
    font en_font
    size 17
    kerning 2
    color "#c8d8ee99"

style lr_slot_num_light is default:
    font en_font
    size 18
    color "#b8cae4aa"

style lr_slot_empty_cn is default:
    size 20
    color "#b8cae4aa"
