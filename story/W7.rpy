label W7:

    $ week = 7
    $ has_acted = False

    $ save_name = "第 7 周"

    scene BG practice_room with dissolve

    play music BGM1 fadeout 1.5 fadein 1.2

    show Huibai shy at bust_left with bust_dissolve

    NPC_huibai "「......这样对吗？我感觉我手臂都快拧成麻花了。」"

    show Lin normal at bust_right with bust_dissolve

    C_lin "「不要太紧张。肩膀再放松点，手臂自然展开」"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left with bust_dissolve

    NPC_yonagi "「这首歌好听诶，『miku洛』的，今晚咱们打这首吧」"

    P "「我趣！有品！我爱米、库、洛！」"

    NPC_yonagi "「不如下次爬台咱们打个整首的，咱们现在人数轮着打也差不多了」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    hide Yonagi with bust_dissolve
    show Huibai shy at bust_left, bust_shake with bust_dissolve

    NPC_huibai "「ahhh~歇会儿，力竭了。不是这个胳膊到底是怎么转过去的啊，太难了」"

    show Lin serious at bust_right

    C_lin "「想打完整的一首歌至少需要打七八个技，现在他们体力不太行」"
    C_lin "「体力的话最好的提升方法就是跑步，沙河这边，灰白，还有你，以后都来夜跑吧」"

    P "「啊~我也要跑吗？不想跑步啊~」"

    C_lin "「打整首歌体力必不可少。」"

# undo: 补齐手机消息音效后取消注释。
    # play sound Message

    hide Huibai with bust_dissolve
    show Ye normal at bust_left, bust_bounce with bust_dissolve

    C_ye "「咦？你们看群里这条！」"

    show Lin normal at bust_right

    C_lin "「……这是北大元火的，一起打过艺。刚发消息问，北航是不是有车万社？」"

    P "「幻想乡，我在群里啊，不过练习太忙了，没太关注，怎么了吗？」"

    C_lin "「他们每年都会办『空之航路』。这次想搞个Wota艺节目。不知道北航有Wota社，去问了北大那边。北大那边来找我。」"

    hide Ye with bust_dissolve
    show Huibai surprise at bust_left with bust_dissolve

    NPC_huibai "「等等，所以是——本校的社团想找Wota艺，结果去问了北大，然后北大的人说'你们学校不是有吗'，然后才找到我们？」"

    C_lin "「……嗯。」"

    "一阵沉默。"

    P "「我们的存在感是有多低」"

    "夜凪笑了，笑完之后摇了摇头。"

    hide Huibai with bust_dissolve
    show Yonagi normal at bust_left with bust_dissolve

    NPC_yonagi "「这不正好，他们在找节目，我们需要舞台」"

    show Lin relax at bust_right

    C_lin "「不过毕竟是原飞梦友社，也挺艰难的，没法报销了」"

    show Lin normal at bust_right

    C_lin "「他们这次要打整首，不过北大那边也会来人支援」"

    P "「WOW！我被强化了！上啊！社长！让我体验一下飞梦的余晖吧！」"

    show Yonagi happy at bust_left, bust_bounce

    NPC_yonagi "「不开化棒的wota有什么意义？wota就是要 爆 发 ！要多爬台啊！」"

    hide Yonagi with bust_dissolve
    show Huibai happy at bust_left with bust_dissolve

    NPC_huibai "「上次爬完台还说要教化棒的用法呢，这不正好」"

    hide Huibai with bust_dissolve
    show Ye happy at bust_left with bust_dissolve

    C_ye "「正好那天我有空，可以帮你们录像」"

    show Lin serious at bust_right

    C_lin "「这首的bpm可不低，整首可不好打哦」"

    P "「干了！」" with vpunch

    hide Lin
    hide Ye
    with bust_dissolve

    scene black with fade

    call week_action

    jump W8
