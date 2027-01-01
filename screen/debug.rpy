## 调试屏幕
##
## 按 F9 或点右上角「调试」打开。只在开发时用，发布前要撤掉。

init python:
    config.overlay_screens.append("debug_hud")


screen debug_hud():

    zorder 200

    key "K_F9" action Show("debug_menu")

    textbutton "调试":
        xpos 1856
        ypos 6
        xanchor 1.0
        text_size 16
        action Show("debug_menu")


screen debug_menu():

    modal True
    zorder 210

    add Solid("#00000088")

    frame:
        background "#101820EE"
        padding (28, 24)
        xalign 0.5
        yalign 0.5
        xsize 620

        vbox:
            spacing 12

            text "调试菜单" size 30 color "#FFFFFF"
            text "第 [week] 周　名气 [fame]　技艺值 [skill]" size 18 color "#9FB3B8"

            null height 6

            textbutton "技能表（60）" text_size 22 action Show("debug_skills")
            textbutton "变量快照" text_size 22 action Show("debug_stats")
            textbutton "跑周循环（第 2→4 周）" text_size 22 action [Hide("debug_menu"), Jump("week_loop")]
            textbutton "WOTA BEAT 学技小游戏" text_size 22 action [Hide("debug_menu"), Jump("mg_demo")]
            textbutton "关闭" text_size 22 action Hide("debug_menu")


screen debug_skills():

    modal True
    zorder 220

    $ learned = len([x for x in skill_pool if x["mastery"] > 0])

    add Solid("#000000CC")

    frame:
        background "#101820"
        padding (20, 16)
        xalign 0.5
        yalign 0.5
        xsize 1100
        ysize 900

        vbox:
            spacing 8

            fixed:
                ysize 40
                text "技能表 60 条　已学 [learned]" size 26 color "#FFFFFF"
                textbutton "关闭":
                    xalign 1.0
                    text_size 18
                    action Hide("debug_skills")

            # 双列排，60 条一屏放得下；不用 viewport（它会吞掉内容）
            hbox:
                spacing 40

                vbox:
                    spacing 3
                    for s in skill_pool[:30]:
                        text ("d" + str(s["difficulty"]) + "  " + s["name"] + "  魅" + str(s["charm"]) + "  熟" + str(s["mastery"])) size 19 color "#FFFFFF"

                vbox:
                    spacing 3
                    for s in skill_pool[30:]:
                        text ("d" + str(s["difficulty"]) + "  " + s["name"] + "  魅" + str(s["charm"]) + "  熟" + str(s["mastery"])) size 19 color "#FFFFFF"


screen debug_stats():

    modal True
    zorder 220

    $ n_all = len(skill_pool)
    $ n1 = len([x for x in skill_pool if x["difficulty"] == 1])
    $ n2 = len([x for x in skill_pool if x["difficulty"] == 2])
    $ n3 = len([x for x in skill_pool if x["difficulty"] == 3])
    $ learned = len([x for x in skill_pool if x["mastery"] > 0])
    $ total_mastery = sum([x["mastery"] for x in skill_pool])

    add Solid("#000000CC")

    frame:
        background "#101820"
        padding (24, 20)
        xalign 0.5
        yalign 0.5
        xsize 780

        vbox:
            spacing 10

            text "变量快照" size 26 color "#FFFFFF"

            text "week　　　　　[week]" size 20 color "#DCE6E8"
            text "fame　　　　　[fame]" size 20 color "#DCE6E8"
            text "skill　　　　　[skill]" size 20 color "#DCE6E8"
            text "member_count　[member_count]" size 20 color "#DCE6E8"
            text "shahe_unlocked [shahe_unlocked]" size 20 color "#DCE6E8"
            text "yongman_unlocked [yongman_unlocked]" size 20 color "#DCE6E8"

            null height 6

            text "技能池　　　　[n_all] 条（d1 [n1] / d2 [n2] / d3 [n3]）" size 20 color "#DCE6E8"
            text "已学　　　　　[learned]" size 20 color "#DCE6E8"
            text "熟练度合计　　[total_mastery]" size 20 color "#DCE6E8"

            null height 8

            textbutton "关闭" text_size 20 action Hide("debug_stats")
