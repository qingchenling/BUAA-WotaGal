## 地图
##
## 坐标写成常量，别在界面里做算术——Ren'Py 的位置属性里写复杂表达式
## 会让控件静默不渲染（在 old 分支上踩过）。

# 三个地点在屏幕上的位置（1920x1080）
define LOC_YONGMAN_X = 589
define LOC_YONGMAN_Y = 716
define LOC_YONGMAN_TAG_Y = 774

define LOC_SKY_X = 958
define LOC_SKY_Y = 662
define LOC_SKY_TAG_Y = 720

define LOC_BEIJING_X = 1327
define LOC_BEIJING_Y = 868
define LOC_BEIJING_TAG_Y = 926


screen map():

    modal True

    default hovered_loc = None
    $ learned_count = len([s for s in skill_pool if s["mastery"] > 0])

    add "assets/ui/lightrail/map_twilight.jpg"

    # ---------------- 左上角：周程通行证 HUD ----------------
    vbox:
        xpos 44
        ypos 36
        spacing 14

        fixed:
            xysize (360, 140)
            add "assets/ui/lightrail/map_week_pass.png"

            vbox:
                pos (28, 22)
                spacing 4
                text ("WEEK %02d" % week) style "map_week_en"
                text "第 [week] 周 · 沙河校区行动" style "map_week_cn"

        vbox:
            spacing 10

            frame:
                style "map_stat_pill"
                hbox:
                    spacing 12
                    text "名气" style "map_stat_key" color "#7ff0e6"
                    text "[fame]" style "map_stat_val"

            frame:
                style "map_stat_pill"
                hbox:
                    spacing 12
                    text "技艺" style "map_stat_key" color "#ffd588"
                    text "[skill]" style "map_stat_val"

            frame:
                style "map_stat_pill"
                hbox:
                    spacing 12
                    text "已学" style "map_stat_key" color "#f6a4cc"
                    hbox:
                        spacing 6
                        text "[learned_count]" style "map_stat_val"
                        text "技" style "map_stat_key" color "#f4f8ff"

            button:
                style "map_stat_pill"
                activate_sound btn_sound
                action ShowMenu("skills")
                hbox:
                    spacing 10
                    text "✦" style "map_stat_key" color "#7ff0e6"
                    text "招式一览" style "map_stat_key" color "#f4f8ff"

    # ---------------- 右上角：悬停地点实景预览卡 ----------------
    if hovered_loc is not None:
        frame:
            style "map_preview_card"
            xpos 1876
            xanchor 1.0
            ypos 36

            vbox:
                spacing 10

                if hovered_loc == "yongman":
                    add Transform("assets/background/auditorium.png", xysize=(316, 178), fit="cover")
                    text "咏曼剧场" style "map_preview_title" color "#7ff0e6"
                    text "随机研习新技（5 选 2）" style "map_preview_desc"
                elif hovered_loc == "sky":
                    add Transform("assets/background/skymirror.png", xysize=(316, 178), fit="cover")
                    text "天空之境" style "map_preview_title" color "#ffd588"
                    text "已学技熟练度 +10 · 技艺 +10" style "map_preview_desc"
                elif hovered_loc == "beijing":
                    add Transform("assets/background/cafeinterior.png", xysize=(316, 178), fit="cover")
                    text "北京壹号" style "map_preview_title" color "#f6a4cc"
                    text "登台演出 · 换取社团名气" style "map_preview_desc"

    # ---------------- 咏曼剧场 ----------------
    imagebutton:
        idle "assets/ui/lightrail/pin_yongman_idle.png"
        hover "assets/ui/lightrail/pin_yongman_hover.png"
        xpos LOC_YONGMAN_X
        ypos LOC_YONGMAN_Y
        anchor (0.5, 0.62)
        activate_sound btn_sound
        hovered SetScreenVariable("hovered_loc", "yongman")
        unhovered SetScreenVariable("hovered_loc", None)
        action Return("yongman")

    fixed:
        xpos LOC_YONGMAN_X
        ypos LOC_YONGMAN_TAG_Y
        xanchor 0.5
        xysize (220, 74)
        add "assets/ui/lightrail/map_tag.png"
        vbox:
            align (0.5, 0.5)
            spacing 2
            text "咏曼剧场" style "map_loc_name" color "#e6fcfa"
            text "随机研习新技" style "map_loc_sub"

    # ---------------- 天空之境 ----------------
    imagebutton:
        idle "assets/ui/lightrail/pin_sky_idle.png"
        hover "assets/ui/lightrail/pin_sky_hover.png"
        xpos LOC_SKY_X
        ypos LOC_SKY_Y
        anchor (0.5, 0.62)
        activate_sound btn_sound
        hovered SetScreenVariable("hovered_loc", "sky")
        unhovered SetScreenVariable("hovered_loc", None)
        action Return("sky")

    fixed:
        xpos LOC_SKY_X
        ypos LOC_SKY_TAG_Y
        xanchor 0.5
        xysize (220, 74)
        add "assets/ui/lightrail/map_tag.png"
        vbox:
            align (0.5, 0.5)
            spacing 2
            text "天空之境" style "map_loc_name" color "#fff3d6"
            text "已学技熟练度 +10" style "map_loc_sub"

    # ---------------- 北京壹号 ----------------
    imagebutton:
        idle "assets/ui/lightrail/pin_beijing_idle.png"
        hover "assets/ui/lightrail/pin_beijing_hover.png"
        xpos LOC_BEIJING_X
        ypos LOC_BEIJING_Y
        anchor (0.5, 0.62)
        activate_sound btn_sound
        hovered SetScreenVariable("hovered_loc", "beijing")
        unhovered SetScreenVariable("hovered_loc", None)
        action Return("beijing")

    fixed:
        xpos LOC_BEIJING_X
        ypos LOC_BEIJING_TAG_Y
        xanchor 0.5
        xysize (220, 74)
        add "assets/ui/lightrail/map_tag.png"
        vbox:
            align (0.5, 0.5)
            spacing 2
            text "北京壹号" style "map_loc_name" color "#ffe2ef"
            text "演出换取名气" style "map_loc_sub"

    # ---------------- 右下角：结束本周 ----------------
    button:
        style "map_next_button"
        xpos 1872
        ypos 1036
        anchor (1.0, 1.0)
        action Return("end")

        hbox:
            align (0.5, 0.5)
            spacing 12
            text "结束本周" style "map_next_cn"
            text "NEXT WEEK →" style "map_next_en"


## --------- Style ---------

style map_week_en is default:
    font en_font
    size 44
    kerning 3
    color "#f8fbff"
    outlines [(1, "#081224cc", 0, 1)]

style map_week_cn is default:
    size 20
    color "#b8d6e8"

style map_stat_pill is frame:
    background Solid("#0e1a30cc")
    padding (20, 9)
    xminimum 196

style map_stat_key is default:
    size 21
    yalign 0.5

style map_stat_val is default:
    font en_font
    size 23
    color "#f4f8ff"
    yalign 0.5

style map_preview_card is frame:
    background Solid("#0d182ce0")
    padding (16, 16)
    xsize 348

style map_preview_title is default:
    size 27

style map_preview_desc is default:
    size 19
    color "#d0e0f0"

style map_loc_name is default:
    size 23
    xalign 0.5
    outlines [(1, "#081224cc", 0, 1)]

style map_loc_sub is default:
    size 16
    color "#b8cfe2"
    xalign 0.5

style map_next_button is button:
    background "assets/ui/lightrail/map_next_idle.png"
    hover_background "assets/ui/lightrail/map_next_hover.png"
    xysize (320, 68)
    padding (0, 0)
    activate_sound btn_sound

style map_next_cn is button_text:
    size 25
    color "#edf6ff"
    hover_color "#ffffff"
    yalign 0.5

style map_next_en is button_text:
    font en_font
    size 16
    kerning 1
    color "#98d8e6"
    hover_color "#ffd588"
    yalign 0.54
