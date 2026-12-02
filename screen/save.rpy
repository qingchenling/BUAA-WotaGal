screen save():
    tag menu
    use game_menu("存档", "save", content_width=1664):
        use file_slots("save")


screen load():
    tag menu
    use game_menu("读档", "load", content_width=1664):
        use file_slots("load")


screen file_slots(mode):

    $ can_save = mode == "save" and FilePageName() != "a"

    hbox:
        style_prefix "wota_chip"
        xalign 0.5
        spacing 8

        textbutton "‹" action FilePagePrevious() xsize 48
        textbutton "A" action FilePage("auto") xsize 48 alt "自动存档"
        textbutton "Q" action FilePage("quick") xsize 48 alt "快速存档"
        for page in range(1, 6):
            textbutton str(page) action FilePage(page) xsize 48
        textbutton "›" action FilePageNext(5) xsize 48

    key "save_page_prev" action FilePagePrevious()
    key "save_page_next" action FilePageNext(5)

    grid 5 2:
        ypos 71
        spacing 16

        for slot in range(1, 11):
            use wota_file_slot(slot, mode, can_save)


screen wota_file_slot(slot, mode, can_save):

    $ filled = FileLoadable(slot)
    $ screenshot = FileScreenshot(slot, empty=False) if filled else False

    button:
        style "wota_slot_button"
        action (FileSave(slot) if mode == "save" else FileLoad(slot))

        fixed:
            text ("档位 " + FileSlotName(slot, 10, "A", "Q")):
                style "wota_slot_number"
                pos (2, 1)

            fixed:
                pos (0, 38)
                xysize (294, 166)

                add Frame("assets/ui/wota/empty.png", 24, 24) xysize (294, 166)

                if screenshot:
                    add Transform(screenshot, xysize=(286, 158), fit="cover"):
                        align (0.5, 0.5)
                else:
                    add "assets/ui/wota/empty_slot.png":
                        xysize (68, 68)
                        align (0.5, 0.5)

            if filled:
                text (FileSaveName(slot) or "未命名存档"):
                    style "wota_slot_title"
                    pos (2, 211)
                    xmaximum 290
                    substitute False

                text FileTime(slot, format="%Y.%m.%d  %H:%M"):
                    style "wota_slot_time"
                    pos (2, 257)
            else:
                text "空档位":
                    style "wota_slot_empty"
                    pos (2, 211)

                if can_save:
                    text "点击存档":
                        style "wota_slot_time"
                        pos (2, 257)


## --------- Style ---------

style wota_slot_button is button:
    background Frame("assets/ui/wota/card.png", 26, 26)
    hover_background Frame("assets/ui/wota/hover.png", 26, 26)
    selected_background Frame("assets/ui/wota/selected.png", 26, 26)
    selected_hover_background Frame("assets/ui/wota/hover.png", 26, 26)
    xysize (320, 306)
    padding (13, 12, 13, 12)
    activate_sound btn_sound

style wota_slot_number is default:
    size 22
    color "#B8EEDE"

style wota_slot_title is default:
    size 25
    color "#F2ECFC"

style wota_slot_empty is default:
    size 25
    color "#ACBBDD"

style wota_slot_time is default:
    size 18
    color "#9EAFD0"
