## 招式一览与社团状态
## 复用 game_menu 顶栏与底部导航栏，展示当前数值与已掌握招式的熟练度/称号。

screen skills():

    tag menu

    $ _learned = sorted(learned_skills(), key=lambda s: (-s["hidden_mastery"], s["id"]))
    $ _learned_n = len(_learned)
    $ _total_n = len(skill_pool)
    $ _total_charm = sum(s["charm"] for s in _learned)

    use game_menu("招式一览", page="skills", content_width=1500, subtitle="SKILLS & STATUS", watermark="SKILLS"):

        vbox:
            spacing 24
            xfill True
            yfill True

            # ---------------- 顶部：社团与个人数值总览 ----------------
            hbox:
                spacing 18

                frame:
                    style "skills_stat_card"
                    vbox:
                        spacing 4
                        text "WEEK" style "skills_stat_en"
                        text "第 [week] 周" style "skills_stat_val" color "#f8fbff"

                frame:
                    style "skills_stat_card"
                    vbox:
                        spacing 4
                        text "FAME" style "skills_stat_en"
                        text "名气 [fame]" style "skills_stat_val" color "#7ff0e6"

                frame:
                    style "skills_stat_card"
                    vbox:
                        spacing 4
                        text "SKILL" style "skills_stat_en"
                        text "技艺 [skill]" style "skills_stat_val" color "#ffd588"

                frame:
                    style "skills_stat_card"
                    vbox:
                        spacing 4
                        text "LEARNED" style "skills_stat_en"
                        text "已学 [_learned_n] / [_total_n]" style "skills_stat_val" color "#f6a4cc"

                frame:
                    style "skills_stat_card"
                    vbox:
                        spacing 4
                        text "STAGE CHARM" style "skills_stat_en"
                        text "演出魅力 +[_total_charm]" style "skills_stat_val" color "#b8f0a8"

            # ---------------- 主体：已学招式列表 ----------------
            if _learned_n == 0:
                frame:
                    style "skills_empty_card"
                    xfill True
                    yfill True
                    vbox:
                        align (0.5, 0.5)
                        spacing 12
                        text "目前还没有掌握任何 Wota 艺招式" style "skills_empty_title"
                        text "每周行动前往「咏曼剧场」即可抽选并跟拍练习新技。" style "skills_empty_desc"
            else:
                viewport:
                    xfill True
                    yfill True
                    mousewheel "change"
                    draggable True
                    pagekeys True
                    scrollbars "vertical"

                    vbox:
                        spacing 12
                        xfill True

                        for s in _learned:
                            $ _h = s["hidden_mastery"]
                            $ _m = s["mastery"]
                            $ _col = get_mastery_color(_h)
                            $ _title = get_mastery_title(_h)
                            $ _stars = "★" * s["difficulty"] + "☆" * max(0, 3 - s["difficulty"])
                            $ _badge = (" [%s]" % _title) if _title else ""

                            frame:
                                style "skills_row_card"
                                xfill True

                                hbox:
                                    xfill True
                                    yalign 0.5
                                    spacing 24

                                    hbox:
                                        xsize 340
                                        yalign 0.5
                                        spacing 10
                                        text s["name"] style "skills_row_name" color _col
                                        if _badge:
                                            text _badge style "skills_row_badge" color _col

                                    text ("难度 " + _stars) style "skills_row_meta" xsize 180
                                    text ("魅力 +" + str(s["charm"])) style "skills_row_meta" xsize 140

                                    bar:
                                        style "skills_mastery_bar"
                                        value _m
                                        range 100
                                        xsize 360
                                        yalign 0.5

                                    text ("熟练 %d" % _h) style "skills_row_score" color _col xalign 1.0


## --------- Style ---------

style skills_stat_card is frame:
    background Solid("#0e1a30cc")
    padding (24, 14)
    xminimum 240

style skills_stat_en is default:
    font en_font
    size 15
    kerning 2
    color "#98b8d0"

style skills_stat_val is default:
    size 26
    outlines [(1, "#081224cc", 0, 1)]

style skills_empty_card is frame:
    background Solid("#0e1a3099")
    padding (40, 40)

style skills_empty_title is default:
    size 32
    color "#edf6ff"
    xalign 0.5

style skills_empty_desc is default:
    size 22
    color "#a8bfd6"
    xalign 0.5

style skills_row_card is frame:
    background Solid("#0d182ccc")
    padding (26, 16)

style skills_row_name is default:
    size 27
    outlines [(1, "#081224cc", 0, 1)]
    yalign 0.5

style skills_row_badge is default:
    size 20
    yalign 0.55

style skills_row_meta is default:
    size 21
    color "#b8cfe2"
    yalign 0.5

style skills_row_score is default:
    font en_font
    size 23
    yalign 0.5

style skills_mastery_bar is bar:
    ysize 14
    left_bar Solid("#7ff0e6")
    right_bar Solid("#20344d")
