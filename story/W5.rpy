## CG

image glowstick_cup = Placeholder("bg")
image glowstick_tower = Placeholder("bg")
image ktv = Placeholder("bg")



label W5:

    $ week = 5
    $ has_acted = False

    $ save_name = "第 5 周"

    scene BG stage with dissolve

    "从幕布侧面看出去，观众席是一片沉默的深渊。明明一半都没坐满，散坐在折叠椅上的轮廓却仿佛被黑暗连成了一整片陌生的旷野。"
    "我躲在幕布投下的阴影里，心跳声大得像有人在敲后台的铁架。紧攥着登台用的三对化棒，一遍又一遍地确认着它们的颜色，握棒的位置已经因手汗变得湿粘。"
    "那片黑暗太安静了，安静到让我觉得——只要我挥出第一道光，就会被它吞掉。"

    P "（怎么就变成这样了呢…）"

    scene BG yongman with flashback_in

    play music BGM1 fadeout 1.5 fadein 1.2

    show Lin normal at bust_right with bust_dissolve

    C_lin "「百团招的人还是太少了，想完整打完一首歌怎么也得分两队」"

    P "「网上发视频呢？夜凪不就这样来的吗？」"

    show Yonagi normal at bust_left with bust_dissolve

    NPC_yonagi "「首先咱们的体量太小了，视频没推流基本看不到的」"
    NPC_yonagi "「再就也只有像我这样整天关注wota的才会给我推出来。我们想要吸收新鲜血液的话，目标群体基本上是对二次元有一定喜好的人」"
    NPC_yonagi "「如果以前从来没接触过这方面，想被他们看到就更难了」"
    NPC_yonagi "「更别提网上看到的大多就不在我们学校」"

    P "「啊……百团不给摊位，飞梦也被禁了，网上也招不到人，感觉看不到未来啊…」"

    C_lin "「校园里最好的宣传其实是爬台，在各学院举办晚会的时候登台表演节目，顺便进行宣传，自然会有新人被吸引」"

    hide Yonagi with bust_dissolve
    show Ye normal at bust_left with bust_dissolve

    C_ye "「节目的话，正好周日晚上有个学院的晚会还缺节目，要不要给你们报上？」"

    C_lin "「嗯…有什么要求？」"

    C_ye "「他们缺节目，时间也不多了，应该有视频就能上。可以报销费用，记得留小票」"

    show Lin serious at bust_right

    C_lin "「…………现在的新人，水平还不够上台演出」"

    hide Ye with bust_dissolve
    show Yonagi normal at bust_left with bust_dissolve

    NPC_yonagi "「不能这么想啊，所谓wota，靠的就是心中的热情啊！」"
    NPC_yonagi "「高中的时候，我们也是想等练好再上。等了两年。然后社团就没了。」"
    NPC_yonagi "「这样，咱们就先打半首，新人就打OAD和雷蛇，不难吧」"

    P "「啊！刚学一个多月就要登台演出了？真的假的？」"

    show Yonagi happy at bust_left

    NPC_yonagi "「我看你这雷蛇打的也不错啊，雷蛇这种技人多才好看嘛」"

    P "（我的雷蛇在林若的监视下练了一个多月，打的能不好吗…）"

    NPC_yonagi "「新来的也上，就当开化棒玩，熟悉经验了」"

    show Lin serious at bust_right

    C_lin "「不行！新来的打OAD吧，就今天学的这个。上台前打给我看一下，能用就上」"

    hide Yonagi with bust_dissolve
    show Ye happy at bust_left with bust_dissolve

    C_ye "「OK，那给你们报上啦」"

    show Lin normal at bust_right

    C_lin "「行。那得赶紧想编排了。我可以打镜像的樱花…………」"
    C_lin "「…………」"

    P "「emmm…」"

    hide Lin
    hide Ye
    with bust_dissolve

    stop music fadeout 1.5
    scene BG stage with flashback_out

    "经过两三天死亡突击式的练习，我的动作已经形成了肌肉记忆。但……站在这里仍然控制不住地紧张。"
    "报幕结束了。登上舞台，馆内声音忽然全消失了。没有音乐，没有掌声，全场一片漆黑。"
    "台下那一片浓稠的黑暗里，观众们在看我。那些藏在黑暗里的视线，是一层薄薄的、寂静的重量，比聚光灯还烫。"
    "我低头看手中的棒。三对，三种颜色。现在它们全是黑的、黑的、黑的。"
    "哪根是开场该亮的？如果棒敲不开怎么办？"

    show Lin serious at bust_center with bust_dissolve

    C_lin "「你打Aメロ的OAD和第三个副歌的雷蛇」"

    "她小声地向每个人提醒注意事项。"

    C_lin "「你已经练了很多遍了。记得之前给你说的要点，相信自己，打就行了」"

    hide Lin with bust_dissolve

    "身后的屏幕亮了，林若剪辑的背景视频开始播放。"
    "看到台下应援的叶子，内心一下变得安定了许多。"
    "将手中的化棒往地面使劲一敲。{w=0.2}手中爆出了蓝色的光亮" with flash_white
    "将棒迅速地藏在背后，数着前奏的节拍。"

    scene black with fade

    scene BG backstage with dissolve

    play music BGM2 fadeout 1.0 fadein 1.0

    P "「啊！！！第一次爬台，拿下！没出大错！」"

    show Lin serious at bust_right with bust_dissolve

    C_lin "「这是台下叶子录的视频，都来总结一下问题」"
    C_lin "「谁尽力，谁犯罪，谁的打法不团队」"

    show Yonagi aggrieved at bust_left, bust_shake with bust_dissolve

    NPC_yonagi "「我艹了啊第一次爬台棒敲不开，这**是根坏棒」"
    NPC_yonagi "「人生最灰暗的30s，呃呃呃~~」"

    "林若死死地瞪着夜凪，仿佛要把他吃了。"

    NPC_yonagi "「呃…这种事情没办法的吧……好吧我错了，我上台前该仔细查一遍的」"

    show Lin normal at bust_right

    C_lin "「我的问题。看来确实得多点实战。下次我给新人讲讲化棒」"

    hide Yonagi with bust_dissolve
    show Huibai shy at bust_left with bust_dissolve

    NPC_huibai "「我这OAD从台下看好区啊」"

    P "「我都打对了嘿」"

    show Lin serious at bust_right

    C_lin "「灰白练的时间太少了，你这又对在哪？」"
    C_lin "「先不说棒开早之类的小问题，你这个雷蛇圈移重心太少了，还跟大家错开一点」"
    C_lin "「打雷蛇圈的时候要这样，让这个小圈与大圈相切」"

    "她开始示范雷蛇圈，经过了爬台的回放，你更加明显地感受到了差距。"
    "无论是力度感还是光弧，林若打出来的比自己打出来仿佛没有筋骨的雷蛇要好太多。"

    P "「我这不也才刚学嘛，第一次爬台……嘶~看来平时扣技确实得更认真一点了」"

    hide Huibai with bust_dissolve
    show Ye happy at bust_left with bust_dissolve

    C_ye "「OK，学院报销已经转过去了」"
    C_ye "「可能我不太了解，但我在台下看很震撼哦。观众们的反馈都不错呢」"

    P "「这次真是多亏叶子了，找了这么好的舞台」"

    hide Ye with bust_dissolve
    show Yonagi happy at bust_left, bust_bounce with bust_dissolve

    NPC_yonagi "「快快快，趁着化棒还没变暗，咱们摆一摆拍几张」"

# undo: 补齐杯中化棒 CG 后取消注释。
    # show glowstick_cup

    NPC_yonagi "「看！把光棒插进水里！我们高中每次爬完台都这么干」"
    NPC_yonagi "「来！宅艺社第一次爬台圆满结束，向光明的未来，乾杯 - ( ゜- ゜)つロ」"

# undo: 补齐敲脑袋音效后取消注释。
    # play sound Impact

    show Lin serious at bust_right with vpunch

    C_lin "「倒是给我认真总结爬台失误啊！」"

    show Yonagi aggrieved at bust_left, bust_shake

    NPC_yonagi "「哎哟~」"

# undo: 启用杯中化棒 CG 时，在此隐藏。
    # hide glowstick_cup

    show Lin relax at bust_right

    C_lin "「不过，宅艺研之前爬完台，他们会把用过的化棒搭起来」"

# undo: 补齐化棒塔 CG 后取消注释。
    # show glowstick_tower

    "她露出了怅然若失的表情。"

    P "「我算了吧，我想把第一次爬台的化棒收藏起来」"

    show Yonagi normal at bust_left

    NPC_yonagi "「哈，打完的化棒直接扔掉就行啦。话说台都爬完了，不得一块儿去搓一顿？」"

    hide Yonagi with bust_dissolve
    show Huibai happy at bust_left with bust_dissolve

    NPC_huibai "「正好我在门口KTV有张卡，一块儿去唱歌吧」"

    hide Huibai with bust_dissolve
    show Ye normal at bust_left with bust_dissolve

    C_ye "「可以。我去跟主办说一声，等我一下」"

    "入社新人：「我一会儿还有事，得先走了」"

    hide Ye with bust_dissolve
    show Yonagi happy at bust_left with bust_dissolve

    NPC_yonagi "「行，咱们收拾收拾，扫辆车，出发！」"

    show Lin happy at bust_right

    C_lin "（…………呵，也不赖）"

    hide Lin
    hide Yonagi
    with bust_dissolve

# undo: 启用化棒塔 CG 时，在此隐藏。
    # hide glowstick_tower

    scene black with mg_dissolve

# undo: 补齐 KTV CG 与亮屏手机 CG 后取消注释。
    # scene ktv with dissolve
    # show phone

    $ member_count -= 1
    $ has_first_stage = True

    "「入社新人」因学业紧张为由退社，社团人数-1。"

    show Lin normal at bust_right with bust_dissolve

    C_lin "「为了方便宣传还有避学校风头，咱们社该重新想个名字了」"
    C_lin "「我先提两个，零焲，待ち火，你们有想法就说说」"

    show Huibai normal at bust_left with bust_dissolve

    NPC_huibai "「这两个名字…好孤独的感觉，星火怎么样？」"

    P "「星火感觉好土啊…」"

    hide Huibai with bust_dissolve
    show Yonagi normal at bust_left with bust_dissolve

    NPC_yonagi "「社名要有气势一点嘛~光痕怎么样？」"

    C_lin "「不像社名」"

    hide Yonagi with bust_dissolve
    show Ye normal at bust_left with bust_dissolve

    C_ye "「折中一下，焲痕怎么样？焲痕不是光。是光走过之后留下的东西。」"
    C_ye "「就像化棒熄灭之后，在视网膜上残留的那一道弧线。」"
    C_ye "「光太快了。它亮起来，划过去，消失，甚至来不及确认它是不是真的存在过。」"
    C_ye "「但痕迹是证据。是光对黑暗说：我来过。是火对灰烬说：我还在。」"

    P "「叶子，有没有人对你说过，你真的很有中二的天赋」"

    C_ye "「滚啊」" with vpunch

    hide Lin
    hide Ye
    with bust_dissolve

# undo: 启用亮屏手机 CG 时，在此隐藏。
    # hide phone

    "宅艺研更名为「焲痕wota社」。"

    scene black with fade

    call week_action

    jump W6
