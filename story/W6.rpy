label W6:

    $ week = 6
    $ has_acted = False

    $ save_name = "第 6 周"

# undo: 补齐亮屏手机 CG 后取消注释。
    # show phone

    C_lin "「今晚北投远征，咱们直接在那边吃饭。17:30从学院路出发，坐地铁过去。」"

# undo: 启用亮屏手机 CG 时，在此隐藏。
    # hide phone

    scene BG beitou with dissolve

    play music BGM1 fadeout 1.5 fadein 1.2

    "吃完饭出来天已经黑了。商店街将下沉广场四周用玻璃门围住，中间空出一大块。"
    "我和叶子、灰白都是第一次来，站在栏杆边环顾了一圈，看着如此多的光弧瞪大了眼睛。"

    P "「我天~我在北京还从未在漫展以外的场合见过这么多的打师」"

    show Yonagi happy at bust_left with bust_dissolve

    NPC_yonagi "「怎么样，没骗你们吧？这可是北京wota艺的圣地之一啊」"

    show Lin normal at bust_right with bust_dissolve

    C_lin "「先热身」"

    hide Yonagi
    hide Lin
    with bust_dissolve

    "你们找了块地方放下包裹，做了做拉伸。开始打一些要这次扣的技。"

    P "（在这里打确实不一样啊，周围全是大佬。）"

    show Yonagi happy at bust_left, bust_bounce with bust_dissolve

    NPC_yonagi "「我趣！佬！和歌鸢舞吧！这么帅~！」"

    "我方社牛已经开始炸场了。"
    "电棒开始亮起了红光。"

    P "「坏了！昨天电棒忘充电了」"

    show Lin normal at bust_right with bust_dissolve

    C_lin "「……下次记得充电。先拿这个吧，之前给你用过的」"

    P "「我带充电宝了。那我先用一会儿，下次一定提前充！」"
    P "「不过社长，我看他们打的好多地方和视频的感觉不一样啊」"

    hide Yonagi with bust_dissolve
    show Lin normal at bust_center with ease

    C_lin "「等你打多了就知道了。每个打师都有自己的打风」"
    C_lin "「那些追求凸显发力感的，和那些追求圆弧连贯圆润的，同一个技打出来的感觉可能完全不一样」"
    C_lin "「比如金刚这个技，从你的斜前挥过去，更有爆发力，动作看起来很有力度感」"
    C_lin "「但从头顶划一个圆弧，光弧的轨迹看起来会更圆润饱满」"
    C_lin "「每个打师喜欢的方式是不一样的。不过咱们打的一样，统一了就行」"

    hide Lin with bust_dissolve

    "继续练习。"
    "林若的动作突然卡了一拍。随她的视线，看到一个穿着风衣的身影。"
    "紫色电棒，动作干净利落，和林若的打风很像。"
    "感受到目光，那人收棒，站在原地看了几秒，朝这边走过来。"

    show Song normal at bust_left with bust_dissolve
    show Lin normal at bust_right with bust_dissolve

    C_song "「……林若。」"

    C_lin "「嗯。」"

    "夜凪立刻认出刚才那个技的水平，刚想开口，被林若一个眼神拦住了。"
    "气氛安静了一瞬。"

    P "「您是？」"

    "他看了一眼你手里的橙色电棒，目光顿了顿。"

    C_song "「那个棒，能给我看一下吗？」"

    "愣了一下，把电棒递过去。"
    "他接过来翻到底部，手指摩挲了一下已经凹陷进去的充电口。"

    C_song "「……灰原的？」"

    "林若几乎不可察觉地僵了一下。但宋柯没有看她，他继续翻看那根棒，像在确认什么。"

    C_song "「灰原大三退社。走的时候把棒留给你了。说『有人用的上』。」"

    "他抬眼看了你一眼，又看向林若。"

    C_song "「……用上了」"

    "不是问句。"

    show Huibai shy at bust_center with bust_dissolve

    NPC_huibai "「那个……我去给你们买个奶茶」"

    hide Huibai with bust_dissolve

    "他把满脸好奇的夜凪拖走了，夜凪被拖走之前朝你使了个眼色。"
    "一瞬间，广场角落只剩你、林若、宋柯还有叶子四个人。叶子专注于她的笔记本电脑。"
    "林若始终没有出声。她站在三步外，低头翻着b站的视频，像在给自己找事做。"
    "宋柯把电棒还给你。"

    C_song "「灰原发力的感觉是最好的。这棒子被他磨了两年，这里贴胶布，除了用于稳固棒身，还可以加大摩擦，帮助发力」"

    P "「……我不知道这棒还有这样的来历。」"

    C_song "「她没告诉你？」"

    "你摇摇头。"

    P "「那个……除了这棒，还有一张海报。据说是宅艺研传下来的，今年百团还用了。」"

    C_song "「PPT感很强的那个？」"

    P "「对，我还说这个是谁做的，审美怎么这么土来着，啊哈哈…哈……？」"

    C_song "「……我做的」"

    "他顿了一下，嘴角抽了抽。然后移开目光，看着夜色里空荡荡的广场。"

    C_song "「图片是网上找的」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    "林若在旁边把关上的光棒打开了，继续练习。"

    C_song "「唉，都过去啦。我现在在回声livehouse做灯光，就你们学校旁边那家」"
    C_song "「……加个企鹅吧，喏，扫我吧，备注宋柯就行」"

    P "「好」"

    "那是一个完全看不出一点二次元痕迹的企鹅账号。"
    "脑子忽然一热。"

    P "「那个……我们以后能去回声livehouse爬台吗」"

    "宋柯深沉地看了我一眼，突然笑了一下。"

    C_song "「我去给你们问问」"

    "他收回手机，看了一眼林若。林若仍在沉浸式练技。"

    C_song "「我该走了」"

    hide Song with bust_dissolve

    "他转身往广场出口走，说了些什么，可飘散在了风里。"
    "林若终于把棒关上了。她看着宋柯消失的方向，过了很久，低声说："

    show Lin relax at bust_center with ease

    C_lin "「……那个人，你怎么看」"

    $ renpy.config.skipping = None

    menu:
        "加了联系方式。以后有机会可以找他":
            $ echo_unlocked = True

            "林若没说什么。把「宋柯」的备注存好。"

        "我站着看。这里场地不错，下次可以再来":
            $ echo_unlocked = False
            $ fame += 15

            show Lin normal at bust_center

            C_lin "「……呵」"

            "林若笑了一下。"
            "最后我把「回声Livehouse」记在手机备忘录里，决定不主动联系。"

    hide Lin with bust_dissolve

    scene BG school_gate with dissolve

    play music BGM3 fadeout 1.5 fadein 1.5

    "回程。夜凪自己坐地铁回去。沙河四人打车。灰白靠窗睡觉，叶子翻着今晚录的视频，林若抱着她出勤用的帆布袋，里面装着那对红蓝电棒和灰原留下的橙色棒。"

    if echo_unlocked:

# undo: 补齐手机消息音效后取消注释。
        # play sound Message

        C_song "「有想看的livehouse场次可以找我，想来应援也行。」"

        P "【动画表情】"

    "窗外的城市灯火连成一条长线，像一道被快门定格的、没有开头也没有结尾的光弧。"

    show Ye normal at bust_left with bust_dissolve

    C_ye "【视频】"
    C_ye "【视频】"

    show Yonagi happy at bust_right with bust_dissolve

    NPC_yonagi "「灰白进步不小啊」"
    NPC_yonagi "「这什么鬼啊！」" with hpunch

    hide Ye
    hide Yonagi
    with bust_dissolve

    "群公告：下周周常照旧……"
    "灰白的手机响了，但他没醒。窗外，光还在走。"

    scene black with fade

    call week_action

    jump W7
