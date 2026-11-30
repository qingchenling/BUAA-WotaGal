## 学技选择：抽 5 个，点两个
##
## 和 old 一样：每周只给 5 个候选，只能挑 2 个。

screen practice_pick(options, picks_left):

    modal True
    zorder 120

    add Solid("#000000cc")

    frame:
        background "#101820ee"
        padding (36, 28)
        xalign 0.5
        yalign 0.5
        xsize 1000

        vbox:
            spacing 16

            text "今晚练什么" size 34 color "#FFFFFF"
            text "还能选 [picks_left] 个" size 20 color "#9FB3B8"

            null height 6

            for s in options:

                $ row_text = s["name"] + "　难度 " + str(s["difficulty"]) + "　魅力 " + str(s["charm"])

                textbutton row_text action Return(s["id"])
