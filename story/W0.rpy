## CG

image flash = Placeholder("bg")
image flash_fade = Placeholder("bg")
image flash_trio = Placeholder("bg")
image flash_departure = Placeholder("bg")



label W0:

    $ week = 0
    $ has_acted = False

    $ save_name = "序章：第 0 周"

    # 闪回使用同一构图，分四段让旧社员陆续淡出。
    # 灰原、宋柯、林若与其他社员同场打艺。
    scene flash
    pause 0.8

    # 第一组社员消失，画面开始褪色。
    scene flash_fade with dissolve
    pause 0.8

    # 第二组社员消失，只剩林若、宋柯与灰原。
    scene flash_trio with dissolve
    pause 0.8

    # 灰原消失，画面褪色至几乎看不清。
    scene flash_departure with dissolve
    pause 0.8
    scene black with dissolve
    pause 0.4

    scene BG yongman with dissolve

    play music BGM6 fadein 1.5
    show Song normal at bust_left
    show Lin normal at bust_right
    with bust_dissolve

    C_lin "「你在看什么？歇了这么久？帮我磨一下这个莉莉丝吧。」"

    C_song "「……」"

    C_lin "「……嗯？」"

    C_song "「……………………我打算……退出宅艺研了。」"

    show Lin surprise at bust_center with ease

    C_lin "「诶……？」"

    C_song "「你让我冷静一下。」"

    C_lin "「是因为上次的爬台吗？如果是因为咱们技艺不行，那就得赶紧来多加练啊！」"

    show Lin surprise at bust_right
    show Song angry at bust_center
    with ease

    C_song "「够了！你技练的再好有什么用？」"
    C_song "「这种唐氏活动到底哪里好玩了？」"
    C_song "「我从没觉得打艺开心过！」"

    play sound Breath

    "……"

# undo: 补齐动作声和跑步声后取消注释。
    # play sound [ActionSound, Run]
    hide Song with bust_dissolve

    C_lin "「啊…」"

    show Lin normal at bust_center with ease

    C_lin "「…………………」"

    stop music fadeout 2.0
    scene black with fade

    scene BG sky with fade

    $ player_name = renpy.input("请输入你的名字：", screen="registration_input", pixel_width=560)
    $ player_name = player_name.strip()

    P "「……」"
    P "「……嗯？」"

    C_ye "「快到了，起来吧。」"

    "我猛地坐起来。"
    "下了高铁，在车站前面叫了辆出租车，好像不知不觉地就睡着了。"

    NPC_driver "「差不多到地方了，该停在哪里好呢?」"

    P "「诶? 啊，能往前开一点，拐一下么」"

    NPC_driver "「啊——就给你放这吧，进去掉头太麻烦了」"

    P "(服务态度真恶劣啊，这个司机……)"
    P "（又不是让你给我送到惠织，为什么不能再走一段？）"

    "停车，搬运行李。"

    NPC_driver "「北航啊，最近的事闹得够大的」"

    "在下车时候听到了司机的嘟囔。"

    play music BGM2 fadeout 1.5 fadein 1.0
    scene BG school_gate with dissolve

    P "「好多行李……嘛，算了，假期瘫好久了」"

    "吐了口气，双手叉腰，把背大幅后仰。"
    "大概是一直坐在车上的缘故吧，腰际的骨头嘎嘎作响。"

    show Ye normal at bust_center with bust_dissolve

    C_ye "「去放行李吧，别让梦拓等久了」"
    C_ye "「女生宿舍应该是在那边，我先过去了」"

    hide Ye with bust_dissolve

    "小学时叶子便和我同班，我们在同一个初中，同一个高中，然后…进入了同一所大学。"
    "中学时叶子比我优秀得多，征文拿奖，学生会干部，是公认的学习机器。"
    "相比之下，我对什么都是三分钟热度。练了羽毛球，高三因学业繁重放弃了，高考完想着自学画画和日语，结果只完成了五十音图的学习。"
    "比起光芒万丈的现充，我仿佛更像一只沉迷纸片人的阴暗私斋。"
    "她能来这里靠的是实力，进的直博班，而我则是走的强基。"

    P "「嗯——！累死人啦啊啊啊————！」"

    "因为从小学家长会便认识，双方父母又都喜欢放养，便让我跟叶子俩人搭伴儿过来。"
    "从家里出来，睡了一晚的硬卧，又坐了两个小时的车。"
    "但站到校门前的这一刻，我的内心无比激动。"
    "凭借我高中三年来的不懈努力与高考时的超常发挥，最终我与叶子一同踏入了这所高等学府的大门。我相信这将是崭新生活的开始。"

    scene BG BJOne
    play music BGM1 fadeout 1.5 fadein 1.2

    "路上有背着电脑的成熟老登，停满飞机的小公园……我对大学的新生活充满期待。"
    "更重要的是…"

    P "「飞梦ACG联盟！」"

    "作为北航的知名社团，可追溯至1998年，是北京最早的高校ACG社团之一。"
    "曾连续多年被评为北航“艺术类五星级社团” ，在社团认可度投票中常年位列第一。"
    "下辖超过10个分部和50余个分群，覆盖了ACGN文化的几乎所有领域。"
    "甚至拥有自己的虚拟歌姬兼看板娘——飞梦姬。"
    "近年来，冬梦节，空之航路在b站上广为流传。在入学前我便对这个社团心存向往。"
    "尤其是其中的宅艺研，我在暑假便被那应援的光弧吸引，更是自己观看练习了小半个假期。"

    NPC_senior "「……」"
    NPC_senior "「嗯…你是******班的**吗？」"

    P "「啊！是的」"

    NPC_senior "「我是你的航研梦拓，咱们组就差你了，放完行李我带你转转学校吧」"

    P "「誒，好嘞」"

    play sound ActionSound

    P "「先辈先辈（，能先给我讲讲咱们学校的飞梦嘛」"

    NPC_senior "「哈，你对二次元感兴趣啊，不过，北航最近的事你不知道吗」"

    P "「嗯？」"

    stop music fadeout 0.3

    NPC_senior "「就这个啊，学校禁止一切动漫相关，据说什么活动都不给批，现在飞梦快停摆了」"

    "《不算抗议的抗议》"
    "……"
    "…………"

    P "「诶？」"
    P "「诶！！！！！！！！！！」"

    scene black with fade

# undo: 补齐 OP 后取消注释。原稿也允许放在 W1 的预留位置。
    # $ renpy.movie_cutscene(OP)

    "……"
    "我缓了好一会儿，终于接受了这个消息。"

    NPC_senior "「其实像飞梦这样的社团，只是名义上停止了活动，被强制废了社」"
    NPC_senior "「但是大家都知道，有像你们这样的同好，私下的交流啊活动啊是管不到的」"
    NPC_senior "「现在各种飞梦下属的企鹅群应该都活跃着呢」"

    P "「是啊，我相信我们之间的羁绊，不是一纸禁令就能禁止的」"

    NPC_senior "「现在校方疯狂管控消息。想要破局，飞梦的知名度还是不够啊」"

    P "（看来只有足够的知名度才能够复兴飞梦…）"
    P "（那就让我，来成为学园偶像，拯救社团吧！（bushi））"

    # 主线任务：复兴飞梦。
    jump W1
