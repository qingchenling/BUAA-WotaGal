label W2:

    $ week = 2
    $ has_acted = False

    $ save_name = "第 2 周"

    scene BG practice_room with dissolve

    play music BGM1 fadeout 1.5 fadein 1.2

    show Lin serious at bust_center with bust_dissolve

    C_lin "「上周教你的OAD，打一遍。」"

    "摆好姿势。双脚内扣略宽于肩，膝盖微弯，两棒交叉在太阳穴上方。光弧划过。"

    show Lin happy at bust_center

    C_lin "「不错，{nw}"

    show Lin normal at bust_center

    extend "学的挺快」"

    "我愣了一下，她刚才好像是笑了。"

    P "（她说……我打得不错？）"

    show Lin serious at bust_center

    C_lin "「不过，打磨好雷蛇才能算是彻底入门」"

    show Lin normal at bust_center

    C_lin "「马上就要百团招新了，尽快把动作记熟，咱们一块去」"

# undo: 补齐手机消息音效后取消注释。
    # play sound Message

    "划开手机，又是一个b站视频链接，是雷蛇的教学。"

    show Lin serious at bust_center

    C_lin "「副歌技是最能体现打师技术的部分，而想要练好副歌技，雷蛇、天照、村正又是基础中的基础，最经典的部分」"
    C_lin "「我一直很反对过早地接触火把，只有身形和发力成型后再学习才不算揠苗助长」"

    show Lin normal at bust_center

    C_lin "「哦，你暂时可以把所有圈特别多的理解为火把技」"
    C_lin "「开始吧，还像上周一样」"

    hide Lin with bust_dissolve

    "……"

    scene black with fade

    scene BG BJOne with dissolve

    play music BGM3 fadeout 1.5 fadein 1.5

    show Lin normal at bust_center with bust_dissolve

    "学习新技，纠正动作，选歌，录制。今天学会了副歌技，也算完整地打了半首。"

    C_lin "「你说你想买一对新棒？」"

    P "「啊！对」"

    "上周回去时我们便加了企鹅联系方式。"
    "因脑海中对她一红一蓝两种颜色的光弧印象深刻，便想自己再入手一对。"
    "我向她询问如何选棒以及新手推荐，可她只甩过来一个视频链接，之后便沉默了。"

    P "「你给的那个视频参考点太多了，我分不清啊~，自己去搜发现价格波动很大不敢买」"

    C_lin "「…推荐仁光社大火，老牌子坚实耐操电量足，外壳跟同家化棒一致，易于上手」"
    C_lin "「还有虹光堂的RL3，亮度可调，光线更均匀，最高档更亮，还能爆闪」"

    P "「缺点呢？」"

    show Lin relax at bust_center

    C_lin "「嗯……大火的开关容易误触，RL3续航不太行，容易碎，按钮不好分辨」"

    show Lin normal at bust_center

    C_lin "「想买哪个还是看你喜好」"

    "比她给的测评视频还要详细得多。"

    P "「哦。啊还有，我上周回去自己也试着录了，为什么录不出你那种视频的效果？」"

    C_lin "「视频啊……你得下个专业相机app。系统自带的自动曝光会在光弧亮起来的时候调低亮度，光轨会断。」"
    C_lin "「你得手动调参数：ISO越低越好，快门速度1/50以上，白平衡锁在日光。」"

    "她讲这些的时候根本没有停顿，就像报菜名一般。这些参数她仿佛真的一个一个试过。"

    C_lin "「这样，你回去可以先照这个视频调一下，调不出来下次再来问」"
    C_lin "「还有问题吗？」"

    P "「呃…没了。」"

    "……"
    "一阵沉默。"

    P "「……就到这吧，我走这条小路快一点」"

    C_lin "「嗯，拜拜」"

    P "「拜拜」"

    C_lin "「哦对，今天你OAD打的…{nw}"

    show Lin happy at bust_center

    extend "比上周好多了」"

    hide Lin with bust_dissolve

    "我愣了一下，然后意识到这大概是她能说出的最接近表扬的话。"

    P "（呵……）"

    "我站在原地，脑子里塞满了ISO、快门速度、仁光社大火和虹光堂RL。今晚回去有的查了。"

    P "（……真是一个让人摸不透的社长。）"

    scene black with fade

    scene BG dorm with dissolve

# undo: 补齐亮屏手机 CG 后取消注释。
    # show phone

    P "「最近怎么样？」"

# undo: 补齐手机消息音效后取消注释。
    # play sound Message

    show Ye normal at bust_left with bust_dissolve

    C_ye "「还行，不错」"

    P "「链接1，链接2，帮我看看这两款棒」"

    hide Ye with bust_dissolve

# undo: 启用亮屏手机 CG 时，在此隐藏。
    # hide phone

    scene black with fade

    call week_action

    jump W3
