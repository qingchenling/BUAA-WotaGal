## CG

# 本周的可选 CG，按剧情中的演出备注接入。
image phone = Placeholder("bg")
image lightstick = Placeholder("bg")
image lightstick_lit = Placeholder("bg")
image Lin meeting = Placeholder("bg")



label W1:

    $ week = 1
    $ has_acted = False

    $ save_name = "第 1 周"

    scene BG yongman

    play music BGM1 fadeout 1.5 fadein 1.2

    P "「啊啊啊~今天的军训终于结束了，脚都要废了」"

    "我打开企鹅。"

# undo: 补齐亮屏手机 CG 后取消注释，也可用下方聊天记录制作 CG。
    # show phone

    P "「决定了，不管怎么样，我一定要去WOTA社看看」"

    C_ye "「hh你又染上新爱好了？」"

    P "「我是认真的！而且大学四年不体验些精彩的玫瑰色青春岂不是浪费了？」"
    P "「对啊，反倒是你，要不要跟我一块来玩玩？」"

    C_ye "「不了吧，我还有个迎新晚会要准备。」"
    C_ye "「你们在哪活动？」"

    "打开从学长那儿要到的宅艺研群，看起来也不像正在经历废社危机的样子。"
    "群公告“哇咔咔，欢迎各位初心者加入宅艺研，周常训练在每周五晚上沙河咏曼剧场旁边舞蹈房，关于wota艺教学训练可以来线下现场指导，欢迎新人参加！ヾ(๑╹ヮ╹๑)ﾉ””"
    "精华消息“本周正常活动”——周三。"

    P "「emmm…老东西还挺萌的」"
    P "「但看这安静的样子也不像是有人啊」"

# undo: 启用手机 CG 时，在推门前隐藏。
    # hide phone

    "回复完叶子，在舞蹈房门口犹豫了许久，最终还是决定推门而入。"
    "很暗，灯关了一半，只有一个人。但她瞬间吸引了你的目光。"

# undo: 补齐初见林若 CG 后取消注释。
    # scene Lin meeting

    "一蓝一红的光棒在空中划出饱满的光弧，留下一个又一个令人眼花缭乱的光圈。"
    "女生的身高不高，但身形上下翻飞，随光棒而动，充满了力度，赏心悦目的感觉油然而生。"
    "仔细观察，她正对着一个视频练习。音量不大。"
    "视频一会儿就停了，她停下动作，向我看来。"

# undo: 若启用初见林若 CG，此处切回剧场背景。
    # scene BG yongman

    show Lin serious at bust_center with bust_dissolve

    C_lin "「新人？」"

    P "「……啊！对」"

    C_lin "「有基础吗？」"

    P "「假期里自己看过一点」"

    show Lin normal at bust_center

    C_lin "「哦，那慢慢学吧，先从OAD开始，照着这个视频练习吧，练好了叫我来看」"

    "神秘号码BV1cF41127qG"

    P "「………………啊」"

    "想问的很多，一时竟不知从何说起。"

    C_lin "「哦，忘了介绍了。我叫林若，现wota社社长」"

    P "「……只有你一个人吗？」"

    C_lin "「………对」"

    P "「啊？！」"

    "……"
    "一阵沉默。"

    P "「宅艺群里那个公告是你写的吗？」"

    show Lin relax at bust_center

    C_lin "「那个……不是…是很久以前的了」"

    "……"
    "又一阵沉默。"

    P "「那……我开始？」"

# undo: 补齐动作声后，启用本章的 ActionSound。
    # play sound ActionSound

    stop music fadeout 1.5

    C_lin "「用这个吧」"

# undo: 补齐橙色电棒 CG 后取消注释。
    # show lightstick
    play music BGM5 fadein 1.5

    "她递过来一对棒子，底端有充电口，看起来可以反复使用。"
    "整个棒子显得很老旧，棒体乳白，底端裹着胶布。棒上有各种磨损的痕迹，还挂着一对已经变暗的手绳。"
    "不同于你在家时练习用的免费附赠的荧光棒，这对电棒的手感更细，配重更舒适。"

# undo: 补齐橙色电棒亮起的差分后取消注释。
    # hide lightstick
    # show lightstick_lit

    "长按开关，光棒亮起橙光，暖洋洋的灯光并不刺眼，在略暗的舞蹈室中煞是好看。灯柱的光点在棒中粒粒分明。边缘光滑的塑料壳用羽毛球握拍的手势握起来很舒服。"

# undo: 启用电棒 CG 时，隐藏 CG 以恢复剧场背景。
    # hide lightstick_lit
    # hide lightstick

    play music BGM1 fadeout 2.0 fadein 1.2

    "她已经再次开始了练习，再次看到她的动作与光弧，我仍感到十分震撼。"
    "不过……"

    P "（oi不会吧，这样的社团真的能招到新人吗？）"

    "若新人没有对应援的热情，恐怕早都被劝退了吧。"
    "我将目光放回她打开的OAD教学视频上。"

    P "（OAD嘛，之前倒是试过，不过倒没有这么细的研究过）"
    P "（正好现在还有落地镜，还有这么趁手的电棒……先来试试吧）"

    "我随着视频的教学划出OAD的光弧"
    "……"

    scene BG yongman with fade

# undo: 补齐动作声后取消注释。
    # play sound ActionSound
    play music BGM2 fadeout 1.5 fadein 1.0

    show Lin serious at bust_center with bust_dissolve

    C_lin "「练的怎么样了」"

    P "「我觉得已经掌握了，来吧」"

    hide Lin with bust_dissolve

    "我将两棒交叉放在身体侧上方，腰部发力，像打高尔夫一样将双手甩到了身体的另一侧。"
    "镜中的光弧已极其顺畅，我沉浸在发力的感觉中。"

    show Lin serious at bust_center with bust_dissolve

    C_lin "「停一下」"

    "但刚打没多久就被叫停了。"

    show Lin normal at bust_center

    C_lin "「你的重心要跟着你的发力向对侧移动，首先你的站法就不对，怎么能移得了重心」"

    "是她和视频里一样，膝盖微弯，往地上一杵看上去充满力量感。"

    show Lin serious at bust_center

    C_lin "「首先你要把重心压下来，双脚略宽于肩或者更宽」"
    C_lin "「如果想站的更稳，两脚可以微微内扣，将自己牢牢地抓在地面上」"
    C_lin "「然后顺着发力的感觉移动重心，找到发力的感觉」"

    "两道饱满而顺畅的光弧在空中划过，稳稳地停在另一侧。"

    C_lin "「这个过程中外侧的腰腿成一条直线，内侧膝盖内曲，上半身微微后仰」"
    C_lin "「光棒交叉敲在太阳穴顶上，少了不好看，多了控制不住。还有最重要的…」"

    "她看了我一眼。"

    C_lin "「练习的时候就算了，打的时候别老盯着镜子，眼神要看向你发力的方向」"
    C_lin "「再来」"

    hide Lin with bust_dissolve

    "双腿站开，按照她说的发力方式做，明显感觉发力更加顺畅了。"

    show Lin serious at bust_center with bust_dissolve

    C_lin "「不对，等我给你录一下」"

    show Lin serious at bust_right with ease

    "她支起了一个三脚架，放上手机。"

    P "「呃……」"

    show Lin normal at bust_right

    C_lin "「没事，又不往外发，照着自己的视频纠错是技艺提升最快的路子」"
    C_lin "「好了，开始录了」"

    P "「呃……」"

    "我选择妥协，回想一遍刚才说的所有的技巧，按心中完美的光弧发力。"

    show Lin serious at bust_center with ease

    C_lin "「行了，来看」"

    "我看向刚才录的视频，身体姿态明显比刚才在镜子里顺畅多了。"
    "但这个光弧并没有呈现出我预想中的样子。"

    C_lin "「你的两道光弧都快叠到一起了。OAD这个动作，要像跃出水面的海豚一样」"
    C_lin "「想象你手上的动作是在一个伞面上完成的，手臂完全打开，伸直到位」"
    C_lin "「一旦你手臂向前向后偏了，光弧就会变窄变歪」"
    C_lin "「还有整个过程不是匀速的，不要太拘谨，把手臂甩起来」"

    P "「……我再试试」"

    "……"

    scene BG yongman with fade
    play music BGM1 fadeout 1.5 fadein 1.2
    show Lin normal at bust_center with bust_dissolve

    C_lin "「时间不早了，来录歌吧」"

    P "「录歌？」"

    show Lin relax at bust_center

    C_lin "「是的，每次来练习都要录歌，是对每次练习的总结以及留档」"

    show Lin normal at bust_center

    C_lin "「你有什么想录的歌吗？按规矩新人先选，bpm合适就行」"

    P "「打OAD吗？怎么打？」"

    C_lin "「哦，给你讲一遍。一首歌一般分为Aメロ、Bメロ、和副歌サビ」"
    C_lin "「所有的技一般都是4个八拍，在相应的位置打」"
    C_lin "「像Aメロ，会有约定俗成的打法，三个OAD一个四拍，ニーハイオーハイ四拍」"
    C_lin "「然后两个OAD八拍，四段突ソイヤ八拍，也就是你刚才那个视频后面学的」"

    show Lin serious at bust_center

    C_lin "「你就打Aメロ部分，跟我打就行。所以选什么歌想好了吗？」"

    P "「那就****吧」"

    scene black with dissolve

# undo: 如果 OP 改放 W1，在这里播放。
    # $ renpy.movie_cutscene(OP)

    scene BG BJOne with dissolve

    play music BGM3 fadeout 1.5 fadein 1.5

    "结果到了周常活动结束，舞蹈房还是只有我们两个人。"

    show Lin normal at bust_center with bust_dissolve

    C_lin "「就在这里分开吧」"

    P "「行，这对棒…」"

    show Lin relax at bust_center

    C_lin "「你拿着吧，也不是我的……好好保管，自己底下还可以练练。下次记得充好电带来」"

    P "「……好」"

    C_lin "「……你下次还会来吧」"

    P "「嗯，我对wota真的很感兴趣，想努力试试」"

    show Lin normal at bust_center

    C_lin "「……你今天进步很快，下周还是这个时间，地点看群，{nw}"

    show Lin happy at bust_center

    extend "我等你」"

    P "「好嘞」"

    # play sound ActionSound
    hide Lin with bust_dissolve

    "分开之后，我的内心依然激动不已。这是我第一次接触社团一类，还是wota这样，既帅气，又实用，还让我十分感兴趣的艺术类。"

    P "（不过…这个社长……）"

    "手臂还在发酸。"
    "今晚她没有说过一句“打得不错”，只有在最后分别的时候，说了句“进步很快”。"
    "不过现在回想起来，她从头到尾都在。她明明可以不管我的。"
    "不太会与人相处嘛……但她对动作的要求…"

    P "（真是严格啊……）"

    "不过这样也好，想必我一定能在这里学到很多技艺。"

    P "（嗯，良い世、来いよ！前途真是一片光明啊（喜）！）"

    scene black with fade

    call week_action

    jump W2
