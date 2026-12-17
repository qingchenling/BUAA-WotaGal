## 学技选择：抽 5 个，点两个
## 直接复用分支选项的斜切光带视觉样式。

screen practice_pick(options, picks_left):
    modal True
    zorder 120
    style_prefix "choice"

    add "#0a12247a"

    vbox:
        xalign 0.5
        yalign 0.46
        spacing 16

        hbox:
            xpos 34
            spacing 16
            text "PRACTICE" style "choice_eyebrow_en"
            text "//  今晚练什么" style "choice_eyebrow_cn"
            text "（还能选 [picks_left] 个）" style "practice_pick_hint"

        viewport:
            xsize 980
            ymaximum 640
            yfill False
            mousewheel "change"
            draggable True
            pagekeys True

            vbox:
                spacing 14

                for idx, s in enumerate(options, 1):
                    $ stars = "★" * s["difficulty"] + "☆" * max(0, 3 - s["difficulty"])
                    $ meta = "难度 " + stars + "   ·   魅力 +" + str(s["charm"])

                    button:
                        style "choice_button"
                        action Return(s["id"])

                        hbox:
                            xfill True
                            yalign 0.5
                            spacing 34

                            text ("%02d" % idx) style "choice_num_text"

                            hbox:
                                xfill True
                                yalign 0.5

                                text s["name"] style "choice_button_text"
                                text meta style "practice_pick_meta" xalign 1.0


## --------- Style ---------

style practice_pick_hint is default:
    size 20
    color "#ffd588"
    outlines [(1, "#081224cc", 0, 1)]

style practice_pick_meta is button_text:
    font say_text_font
    size 22
    color "#a8bfd6"
    hover_color "#ffd588"
    outlines [(1, "#081224cc", 0, 1)]
    yalign 0.5
