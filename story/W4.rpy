label W4:

    $ week = 4
    $ has_acted = False

    $ save_name = "第 4 周"

    scene BG sports_field with dissolve

    play music BGM2 fadeout 1.5 fadein 1.0

    "百团大战开始了。"
    "由于禁漫政策的影响，除了一些与飞梦联系密切的友舍，所有飞梦旗下的社团惨遭迫害。"
    "不让出c，不给批摊位，不让出现任何日语元素。"
    "架开易拉宝，调好音响，我们蹲到了友社口琴社摊位后面，开始商讨「战术规划」。"

    show Yonagi aggrieved at bust_left with bust_dissolve

    NPC_yonagi "「刚才我试着打了一下，白天光棒效果和蛆一样」"

    show Yonagi happy at bust_left

    NPC_yonagi "「咱直接全当地下蛆得了」"

    show Lin normal at bust_right with bust_dissolve

    C_lin "「……」"

    P "「咱们毕竟招新，还是正经点」"
    P "「我觉得只要能把我们应援的热情，对wota的喜爱展现出来，就能吸引到新人的」"

    C_lin "「我这…有幅社里传下来的易拉宝」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    "我们一起支开易拉宝，上面印着各种延时摄影的光弧图片，但是……"

    P "（这个审美……）"
    P "「老大，我们这样真的能招到新人吗…？」"

    show Yonagi happy at bust_left, bust_bounce

    NPC_yonagi "「我生成了一个好点子」"
    NPC_yonagi "「百团招新不是有舞台嘛，咱们碰到合适的歌就在下面不碍事的地方打」"
    NPC_yonagi "「到时候易拉宝拉开，打完就喊招新，有人管就跑」"

    P "「会不会影响其他人？」"

    NPC_yonagi "「见机行事嘛」"

    "友社社长：「我们一会儿有个上台表演，不如你们来给我们应援？」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    show Ye normal at bust_center with bust_dissolve

    P "（诶！终于来了！）"
    P "「叶子！这边」"

    hide Yonagi
    hide Lin
    with bust_dissolve

    C_ye "「这就是你说的wota社？wota是什么？平时主要都做些什么呢？」"

    P "（冷颤~嘶~感到气氛突然不对劲了~在这种游戏里女生碰面就会这样吗…）"

    show Ye normal at bust_right
    show Lin normal at bust_left
    with ease

    C_lin "「wota艺是一种源自日本偶像应援文化的荧光棒舞蹈，通过整齐、有力的挥棒动作和呐喊，向台上的偶像传达自己的热情」"
    C_lin "「后来漫展发展，网络平台也加速了传播。wota也逐渐完成了从『喊』到『舞』的蜕变，发展成一种独立的表演形式，展示光弧与动作的美。」"
    C_lin "「而我们每天除了训练，要完成的成果，被称为——『企划』」"
    C_lin "「选定V曲动漫歌曲之类的，自己从开头到结尾对每个动作与光弧进行编排」"
    C_lin "「最后将成果录制、剪辑、发布……喏，就像这些视频」"

    C_ye "「唔…没怎么在现实里见过呢。要不要下次学院表演给你们报上？」"

    P "「呃…如你所见，我们现在人不太够」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    "叶子深深地看了我一眼，然后拿出手机扫了宅艺群"

    show Ye happy at bust_right, bust_nod

    C_ye "「听起来很有意思的样子，那我也来试试吧」"

    show Ye normal at bust_right

    C_ye "「先说好，我对二次元的东西不太了解，而且学生部工作很忙，平时可能没空哦」"

    P "「没事，随便玩玩嘛」"

    "被林若瞪了一眼……"

    show Lin serious at bust_left

    C_lin "「最好能按时来，认真练」"

    C_ye "「嗯……行，我先来试试。一会儿还有个会，我先走啦」"

    show Lin normal at bust_left

    C_lin "「嗯，周常每次都会发群通知，不来提前说」"

    P "「拜拜~」"

    show Ye happy at bust_right

    C_ye "「加油！」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    hide Ye with bust_dissolve

    show Lin normal at bust_left
    show Yonagi normal at bust_right
    with bust_dissolve

    NPC_yonagi "「友社已经上台了，接下来咱们怎么招新？」"

    "林若把电棒从包里拿了出来，放在桌上。"

    P "「就这样？没有宣传单？没有海报？」"

    C_lin "「日语歌不能用。」"

    show Lin serious at bust_left

    C_lin "「还没摊位…这样，咱们打游击。有人看就打一段。没人看就换个地方。来吧。」"

    hide Lin
    hide Yonagi
    with bust_dissolve

    "那天下午你们换了三个地方。有时刚打一会儿就有保安过来赶我们走。"
    "林若每次都点头，收棒，换到下一个角落，重新开始。她的脸上看不出任何情绪。"
    "在第三个角落，一个戴眼镜的男生停下脚步。他看了很久，等到你们打完一段停下来擦汗的时候，才犹豫着走近。"

    show Huibai normal at bust_center with bust_dissolve

    NPC_huibai "「零基础可以来吗？我完全没接触过。就是……知道有这么个圈子」"

    "他说话的时候，眼神一直落在林若手里的电棒上。不是在看技术，是在看那道光。"

    show Huibai shy at bust_center

    NPC_huibai "「但是看到漫展里你们打的时候那个感觉……就是那种，全身上下都在发光的投入感。我也想试试。可以吗？」"

    "林若看了他一眼。"

    show Huibai normal at bust_right with ease
    show Lin normal at bust_left with bust_dissolve

    C_lin "「可以。加群就行，时间会通知。咏曼剧场舞蹈房。别迟到」"

    show Huibai happy at bust_right, bust_nod

    "灰白连忙点头，推了推镜框。"

    hide Huibai
    hide Lin
    with bust_dissolve

    scene black with fade

    $ member_count += 2
    $ has_recruited = True

    "百团当天包括灰白在内共两人加群。"

    call week_action

    jump W5
