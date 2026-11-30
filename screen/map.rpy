## 地图
##
## 坐标写成常量，别在界面里做算术——Ren'Py 的位置属性里写复杂表达式
## 会让控件静默不渲染（在 old 分支上踩过）。

define MAP_ZOOM = 1.0854

# 三个地点在屏幕上的位置（1920x1080）
define LOC_YONGMAN_X = 589
define LOC_YONGMAN_Y = 716
define LOC_SKY_X = 958
define LOC_SKY_Y = 662
define LOC_BEIJING_X = 1327
define LOC_BEIJING_Y = 868

screen map():

    modal True

    add Solid("#002E3B")
    add "assets/background/map.png" zoom MAP_ZOOM xalign 0.5 yalign 0.5

    $ learned_count = len([s for s in skill_pool if s["mastery"] > 0])

    # ---------------- 顶部信息 ----------------
    frame:
        background "#0B1A1FCC"
        padding (18, 12)
        xpos 24
        ypos 20
        vbox:
            spacing 3
            text "第 [week] 周" size 30 color "#FFFFFF"
            text "名气 [fame]　技艺值 [skill]" size 20 color "#DCE6E8"
            text "已学 [learned_count] 技" size 18 color "#9FB3B8"

    # ---------------- 咏曼剧场 ----------------
    imagebutton:
        idle "assets/ui/icon_yongman.png"
        hover "assets/ui/icon_yongman_hover.png"
        insensitive "assets/ui/icon_yongman_off.png"
        xpos LOC_YONGMAN_X
        ypos LOC_YONGMAN_Y
        xanchor 0.5
        yanchor 0.5
        action Return("yongman")

    text "咏曼剧场" size 24 xanchor 0.5 color "#FFFFFF" outlines [(3, "#002E3B", 0, 0)] xpos LOC_YONGMAN_X ypos (LOC_YONGMAN_Y + 88)
    text "随机学一个新技" size 17 xanchor 0.5 color "#CFE0E4" outlines [(2, "#002E3B", 0, 0)] xpos LOC_YONGMAN_X ypos (LOC_YONGMAN_Y + 118)

    # ---------------- 天空之境 ----------------
    imagebutton:
        idle "assets/ui/icon_sky.png"
        hover "assets/ui/icon_sky_hover.png"
        insensitive "assets/ui/icon_sky_off.png"
        xpos LOC_SKY_X
        ypos LOC_SKY_Y
        xanchor 0.5
        yanchor 0.5
        action Return("sky")

    text "天空之境" size 24 xanchor 0.5 color "#FFFFFF" outlines [(3, "#002E3B", 0, 0)] xpos LOC_SKY_X ypos (LOC_SKY_Y + 88)
    text "已学技熟练度 +10" size 17 xanchor 0.5 color "#CFE0E4" outlines [(2, "#002E3B", 0, 0)] xpos LOC_SKY_X ypos (LOC_SKY_Y + 118)

    # ---------------- 北京壹号 ----------------
    imagebutton:
        idle "assets/ui/icon_beijing.png"
        hover "assets/ui/icon_beijing_hover.png"
        insensitive "assets/ui/icon_beijing_off.png"
        xpos LOC_BEIJING_X
        ypos LOC_BEIJING_Y
        xanchor 0.5
        yanchor 0.5
        action Return("beijing")

    text "北京壹号" size 24 xanchor 0.5 color "#FFFFFF" outlines [(3, "#002E3B", 0, 0)] xpos LOC_BEIJING_X ypos (LOC_BEIJING_Y + 88)
    text "换名气" size 17 xanchor 0.5 color "#CFE0E4" outlines [(2, "#002E3B", 0, 0)] xpos LOC_BEIJING_X ypos (LOC_BEIJING_Y + 118)

    # ---------------- 结束 ----------------
    textbutton "结束本周 →":
        xpos 1860
        ypos 1030
        xanchor 1.0
        yanchor 1.0
        action Return("end")
