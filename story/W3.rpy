label W3:

    $ week = 3
    $ has_acted = False

    $ save_name = "第 3 周"

    scene BG BJOne with dissolve

# undo: 补齐环境嘈杂声后取消注释。
    # play sound Crowd
    play music BGM3 fadeout 1.5 fadein 1.5

    "看这情况，马上就要百团了诶"

    P "（……也不知道叶子百团打算去哪个社）"

# undo: 补齐亮屏手机 CG 后取消注释。
    # show phone

    P "「百团打算去哪儿？」"

# undo: 补齐手机消息音效后取消注释。
    # play sound Message

    show Ye normal at bust_left with bust_dissolve

    C_ye "「不知道…」"

    P "「你初高中就不关注这些，现在都到大学了还不试试嘛？」"
    P "「青春可只有一次啊」"

    "一阵沉默…"

    P "「百团我们准备招新，要不来看看？」"

    C_ye "「行吧」"

    hide Ye with bust_dissolve

# undo: 启用亮屏手机 CG 时，在此隐藏。
    # hide phone

    "奈斯！"
    "开始意淫叶子疯狂打call的场面…"

    P "（…………呃…想象不出呢……）"
    P "（嘛~先拉过来再说嘛）"

    scene black with fade

    "社团在B站上传的视频下出现一条评论。"

    NPC_yonagi "「北航有wota社啊？怎么招人啊？」"

    C_lin "残焲：「伍玖叁陆陆捌叁伍捌，欢迎」"

    scene BG yongman with dissolve

    play music BGM1 fadeout 1.5 fadein 1.2

    "几天后，一个瘦高的男生出现在咏曼剧场。"

    show Yonagi normal at bust_right with bust_dissolve

    NPC_yonagi "「我在学院路校区。那边有个场地拍出来效果应该不错，人还少，要不去看看？」"

    show Lin normal at bust_left with bust_dissolve

    C_lin "「学院路那边嘛…」"

    "林若若有所思，陷入沉默。"

    P "「我都没怎么去过学院路校区，正好想去看看呢」"

    show Yonagi happy at bust_right, bust_bounce

    NPC_yonagi "「那正好，那边附近有家不错的面馆，正好打完带你过去搓顿夜宵」"

    hide Lin
    hide Yonagi
    with bust_dissolve

    "搭校车前往学院路……"

    scene BG campus_night with mg_dissolve

    "一片旧活动区，角落有一块平整的空地。"

    scene BG restaurant with dissolve

    show Yonagi normal at bust_right
    show Lin normal at bust_left
    with bust_dissolve

    NPC_yonagi "「诶！？所以现在咱们社活跃的部员就咱们仨？」"

    C_lin "「是的」"

    NPC_yonagi "「我们那边打这个的也不少啊，怎么北京就遇不到了呢……」"

    P "「我看你今天打的这么好，练多久了？」"

    NPC_yonagi "「跟林若这种大手子比起来，我这也就算爱好了」"
    NPC_yonagi "「我高中打过两年艺，高三一年备考歇了。之前看到禁漫，还以为大学里见不到了」"
    NPC_yonagi "「刚入学的时候就留意wota社来着，结果愣是看不见，没想到都在沙河了」"
    NPC_yonagi "「emm…好像一共也没几个」"

    show Lin relax at bust_left

    C_lin "「其实学院路这边以前人不少的，倒不如说这边才是重心…」"
    C_lin "「…………」"

    P "「呃……」"

    show Yonagi aggrieved at bust_right

    NPC_yonagi "「嗐，不就这样吗，上面不想让你办有一万种方法给你停喽，我高中时候就是」"
    NPC_yonagi "「高三时候指导老师被压力了，找其他老师全都不敢挂名，活动室也被强制收回」"
    NPC_yonagi "「学习压力也大，学校也不承认，慢慢的就散了」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    show Lin serious at bust_left, bust_nod

    C_lin "「这次不会再解散了」"

    "林若的眼神一分薄凉，两分追忆，十分坚定，这是你首次看到她这样的反应。"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    show Yonagi happy at bust_right, bust_bounce with hpunch

    NPC_yonagi "「呱！老资历我们敬爱你口牙！我将永远追随老资历！」"

    P "「俺也一样！」"

    scene black with fade

    $ member_count += 1

    "社团人数+1。"

    call week_action

    jump W4
