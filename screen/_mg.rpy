## 学技小游戏 · 节奏判定版（原型，没接进主流程）
##
## 一拍 0.62 秒。演示完先给 0.8 秒起手，然后按拍子判定：
##   Perfect ±0.07 秒　Great ±0.13 秒　Good ±0.22 秒　其余 Miss
## 方向按错直接 Miss。八拍结束出成绩。

init python:
    import time

    MG_GLYPH = {"U": "↑", "D": "↓", "L": "←", "R": "→"}
    MG_NAME = {"U": "up", "D": "down", "L": "left", "R": "right"}
    MG_VARIANTS = 3

    MG_BEAT = 0.62          # 一拍时长
    MG_LEAD = 0.80          # 演示结束到第一拍的准备时间
    MG_W_PERFECT = 0.07
    MG_W_GREAT = 0.13
    MG_W_GOOD = 0.22

    MG_JUDGE_COLOR = {
        "perfect": "#FFD85E",
        "great": "#5FE38A",
        "good": "#5FB6FF",
        "miss": "#FF6B6B",
    }

    def mg_set_show(d):
        i = store.mg_var.get(d, 0)
        store.mg_var[d] = (i + 1) % MG_VARIANTS
        store.mg_show = d
        store.mg_img = "assets/characters/lin/chibi_%s%d.png" % (MG_NAME[d], i + 1)

    def mg_start(skill_id, skill_name="雷蛇"):
        store.mg_skill = skill_name
        store.mg_bars = [b for b in SKILL_SEQ.get(skill_id, "").split("/") if b]
        store.mg_bar = 0
        store.mg_var = {}
        store.mg_total = {"perfect": 0, "great": 0, "good": 0, "miss": 0}
        store.mg_begin_bar()

    def mg_begin_bar():
        store.mg_seq = store.mg_bars[store.mg_bar]
        store.mg_pos = 0
        store.mg_judged = {}
        store.mg_phase = "demo"
        store.mg_msg = "看好了"
        store.mg_judge = ""
        store.mg_t0 = 0.0
        mg_set_show(store.mg_seq[0])

    def mg_tick():
        """演示阶段：一拍亮一个。"""
        if store.mg_phase != "demo":
            return
        store.mg_pos += 1
        if store.mg_pos >= len(store.mg_seq):
            store.mg_phase = "input"
            store.mg_pos = 0
            store.mg_t0 = time.time() + MG_LEAD
            store.mg_msg = "跟着拍子按"
            store.mg_judge = ""
            mg_set_show(store.mg_seq[0])
        else:
            mg_set_show(store.mg_seq[store.mg_pos])

    def mg_elapsed():
        return time.time() - store.mg_t0

    def mg_cur_beat():
        e = mg_elapsed()
        if e < 0:
            return 0
        return int(e / MG_BEAT)

    def mg_judge_word(delta):
        a = abs(delta)
        if a <= MG_W_PERFECT:
            return "perfect"
        if a <= MG_W_GREAT:
            return "great"
        if a <= MG_W_GOOD:
            return "good"
        return "miss"

    def mg_flash(word):
        store.mg_judge = word
        store.mg_total[word] = store.mg_total.get(word, 0) + 1

    def mg_press(d):
        if store.mg_phase != "input":
            return

        e = mg_elapsed()
        if e < -MG_W_GOOD:
            return                          # 还没开始，忽略

        k = int(round(e / MG_BEAT))
        k = max(0, min(len(store.mg_seq) - 1, k))

        if k in store.mg_judged:
            return                          # 这一拍已经判过

        delta = e - k * MG_BEAT
        word = mg_judge_word(delta) if d == store.mg_seq[k] else "miss"

        store.mg_judged[k] = word
        mg_flash(word)
        mg_set_show(d)
        store.mg_msg = ""

    def mg_update():
        """每 40ms 更新：位置高亮、补 Miss、结束判定。"""
        if store.mg_phase != "input":
            return

        e = mg_elapsed()
        k = mg_cur_beat()

        # 亮当前拍对应的姿势
        if 0 <= k < len(store.mg_seq):
            if store.mg_show != store.mg_seq[k]:
                mg_set_show(store.mg_seq[k])

        # 过了判定窗口还没按 → Miss
        for i in range(len(store.mg_seq)):
            if i not in store.mg_judged and e > i * MG_BEAT + MG_W_GOOD:
                store.mg_judged[i] = "miss"
                mg_flash("miss")

        # 最后一拍窗口结束 → 结算
        if e > (len(store.mg_seq) - 1) * MG_BEAT + MG_W_GOOD + 0.15:
            store.mg_phase = "barend"
            store.mg_msg = "这个八拍结束"

    def mg_next_bar():
        store.mg_bar += 1
        if store.mg_bar >= len(store.mg_bars):
            store.mg_bar = len(store.mg_bars) - 1
            store.mg_phase = "win"
            store.mg_msg = "学会了「%s」" % store.mg_skill
            return
        store.mg_begin_bar()


transform chibi_beat:
    alpha 0.0
    linear 0.10 alpha 1.0
    parallel:
        block:
            ease 0.14 yoffset -14
            ease 0.14 yoffset 0
            pause 0.34
            repeat


default mg_skill = "雷蛇"
default mg_bars = []
default mg_bar = 0
default mg_seq = ""
default mg_pos = 0
default mg_judged = {}
default mg_phase = "idle"
default mg_msg = ""
default mg_show = "U"
default mg_img = "assets/characters/lin/chibi_up1.png"
default mg_var = {}
default mg_total = {}
default mg_judge = ""
default mg_t0 = 0.0
default mg_freeze = False


screen mg():

    modal True
    zorder 150

    # 嵌套下标不能直接写进插值（[mg_total[perfect]] 会被当成变量 perfect），
    # 所以先算成字符串。
    $ stats_line = "Perfect %d　Great %d　Good %d　Miss %d" % (
        mg_total.get("perfect", 0), mg_total.get("great", 0),
        mg_total.get("good", 0), mg_total.get("miss", 0))

    add Solid("#0b1116")
    add Solid("#101f27"):
        xysize (1920, 300)
        ypos 780

    add mg_img:
        xalign 0.76
        yalign 0.98
        zoom 0.62
        at chibi_beat

    vbox:
        xpos 90
        ypos 60
        spacing 4
        text "练习：[mg_skill]" size 42 color "#FFFFFF"
        text "第 [mg_bar + 1] / [len(mg_bars)] 个八拍" size 24 color "#7FA6B4"

    # 八拍格子：判定后按结果上色
    hbox:
        xpos 90
        ypos 250
        spacing 14

        for i, d in enumerate(mg_seq):

            $ j = mg_judged.get(i, "")
            $ jc = MG_JUDGE_COLOR.get(j, "")
            $ cur = (mg_phase == "input" and i == mg_cur_beat())
            $ bg = jc if j else ("#1f6f8b" if cur else "#16232b")

            frame:
                background bg
                xsize 108
                ysize 108
                text MG_GLYPH[d]:
                    xalign 0.5
                    yalign 0.5
                    size 62
                    color ("#0b1116" if j else ("#FFFFFF" if cur else "#42606b"))

    # 判定文字
    if mg_judge:
        text mg_judge.upper():
            xpos 90
            ypos 380
            size 54
            color MG_JUDGE_COLOR.get(mg_judge, "#FFFFFF")

    text mg_msg:
        xpos 90
        ypos 452
        size 28
        color "#FFD98A"

    text "按拍子敲方向：↑ ↓ ← →" size 22 color "#6f8b96" xpos 90 ypos 500

    key "K_UP" action Function(mg_press, "U")
    key "K_DOWN" action Function(mg_press, "D")
    key "K_LEFT" action Function(mg_press, "L")
    key "K_RIGHT" action Function(mg_press, "R")

    if mg_phase == "demo" and not mg_freeze:
        timer 0.62 repeat True action Function(mg_tick)

    if mg_phase == "input":
        timer 0.04 repeat True action Function(mg_update)

    textbutton "跳过本次跟拍":
        xpos 1840
        xanchor 1.0
        ypos 64
        action Return("skip")
        text_size 24
        text_color "#9ab4c4"
        text_hover_color "#ffffff"

    if mg_phase == "barend":
        key "K_RETURN" action Function(mg_next_bar)
        key "K_SPACE" action Function(mg_next_bar)
        vbox:
            xpos 90
            ypos 540
            spacing 10
            text stats_line size 26 color "#DCE6E8"
            textbutton "下一个八拍 (Enter)" action Function(mg_next_bar) text_size 30

    if mg_phase == "win":
        key "K_RETURN" action Return("done")
        key "K_SPACE" action Return("done")
        vbox:
            xpos 90
            ypos 540
            spacing 10
            text stats_line size 26 color "#DCE6E8"
            textbutton "完成结算 (Enter)" action Return("done") text_size 30


init python:
    def mg_check_flag():
        import os
        p = os.path.join(config.basedir, "mg_start.flag")
        if os.path.exists(p):
            try:
                os.remove(p)
            except Exception:
                pass
            return True
        return False


label splashscreen:
    if mg_check_flag():
        jump mg_demo
    return


label mg_demo:
    $ mg_start("s01", "嘘月")
    call screen mg()
    return
