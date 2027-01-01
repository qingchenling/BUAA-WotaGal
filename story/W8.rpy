## CG

image glowstick_chem = Placeholder("bg")



label W8:

    $ week = 8
    $ has_acted = False

    $ save_name = "第 8 周"

    scene BG backstage with dissolve

    play music BGM1 fadeout 1.5 fadein 1.2

    "后场，几人挤在一张长桌前。桌上摊开了两箱化棒，按颜色排好。"

    P "「车万社真是财大气粗啊，免费发鼠标垫，还有这么多无料」"

    show Lin normal at bust_right with bust_dissolve

    C_lin "「别惦记那些了，趁还没上场，我来讲一下这个化棒怎么用」"

    "她把化棒往自己面前一拢，开始按编排顺序分发。每个人手里被塞进几根不同颜色的棒。"

# undo: 补齐化棒示意 CG 后取消注释。
    # show glowstick_chem

    C_lin "「完整化棒里面可以看到一个玻璃管，里面装着和荧光液不同的，另一种液体」"

    "她拿起一根未开封的化棒，举到灯光下，透明的外壳里隐约可见一根纤细的玻璃内管。"

    C_lin "「一旦里面的玻璃碎了，就代表棒已经开过了，这个时候最好换一根棒」"
    C_lin "「可以上下颠倒化棒，看里面有没有碎屑进行检查」"

    "我拿起自己之前开过的那根进行对比。"

    P "「真的诶，开过的棒使劲一摇都是碎砂声了」"

    C_lin "「一般来说化棒敲一下就能开，也可以双手掰开」"

    show Yonagi happy at bust_left with bust_dissolve

    NPC_yonagi "「单手也能开，像这样比6，大拇指发力就能顶开」"

    hide Yonagi with bust_dissolve
    show Huibai surprise at bust_left, bust_bounce with bust_dissolve

    NPC_huibai "「单手好帅，教练我要学这个！」"

    show Lin serious at bust_right

    C_lin "「单手开容易出事，而且你先把技打好吧」"

    "她瞪了一眼夜凪。"

    show Lin normal at bust_right

    C_lin "「一般来讲，像今天这种场合，咱们打完要换棒的时候，可以把棒扔向观众席」"

    P "「上次为什么没扔呢？」"

    "叶子从旁边探过头来，手里还在调试着一会用于录像的设备。"

    hide Huibai with bust_dissolve
    show Ye normal at bust_left with bust_dissolve

    C_ye "「院领导坐台的正前方，你敢扔棒？」"

    P "「嘶~这样啊」"

    C_lin "「要注意扔的力度，角度，方向，这里面学问也不少」"

    hide Ye with bust_dissolve
    show Yonagi normal at bust_left with bust_dissolve

    NPC_yonagi "「之前高中爬台的时候我们扔完棒棒还留在台上，很影响后面视频录出来的效果……」"

    P "「呃…」"

    C_lin "「不想扔留着也可以」"

    hide Yonagi with bust_dissolve
    show Huibai shy at bust_left, bust_shake with bust_dissolve

    NPC_huibai "「呃啊啊啊，马上要上台了啊，这个青雀还不熟，快带我再打一遍」"

    show Lin serious at bust_right

    C_lin "「台上如果忘了动作，就记住一定不要停下来。乱打总比直立不动强」"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left with bust_dissolve

    NPC_yonagi "「就说动作是这么设计的，尤其是C位，想怎么打就怎么打」"

    C_lin "「那怎么行！？别教坏新人。我再打一遍青雀，注意学」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

# undo: 启用化棒示意 CG 时，在此隐藏。
    # hide glowstick_chem

    hide Lin
    hide Yonagi
    with bust_dissolve

    stop music fadeout 1.0
    scene black with fade

    scene BG stage with flash_white

# undo: 补齐观众欢呼音效后取消注释。
    play music BGM4 fadein 0.3
    # play sound Applause

    "第二次爬台比第一次爬台熟练了很多。这次场地较小，是二三站位，按前后排打。"

    scene black with fade

    scene BG backstage with dissolve

    play music BGM2 fadeout 1.5 fadein 1.0

    P "「我去，这歌打的也太累了吧，后面我打的浑身发软，蹲下去再起来差点没直接躺喽」"

    show Huibai normal at bust_left, bust_shake with bust_dissolve

    NPC_huibai "「哈…呵…哈…呃……谁挑的…这歌？这速度……是要我这…老学长……的命啊~」"

    show Lin relax at bust_right with bust_dissolve

    C_lin "「主办方定的这歌…确实很累吧，不过这次给的歇的时间也不少了」"
    C_lin "「这次好多靠背景视频剪辑，而且还有北大援助，咱们真打整首可比这个累」"

    hide Huibai with bust_dissolve
    show Ye happy at bust_left with bust_dissolve

    C_ye "「这次打的不错啊！你新学的火把技看着帅得很啊」"

    P "「那是，也不看我练了多久。第一次爬台没经验，打完那个火把整个人都快虚脱了」"

    show Lin serious at bust_right

    C_lin "「……这次看视频好了很多，不过，夜凪，你就没什么要说的吗？」"

    hide Ye with bust_dissolve
    show Yonagi aggrieved at bust_left, bust_shake with bust_dissolve

    NPC_yonagi "「呃…不就是一开始棒脱手了嘛~而且本来也要扔棒的啦~诶嘿！」"

    "原来您第一根棒出去是失误啊……"

    C_lin "「灰白这里的技还是忘了？」"

    hide Yonagi with bust_dissolve
    show Huibai shy at bust_left with bust_dissolve

    NPC_huibai "「是……」"

    show Lin normal at bust_right

    C_lin "「唉，下次爬台前编排好了要多练练，最好形成肌肉记忆」"

    NPC_huibai "「这段时间有点忙，以后注意」"

    "一阵悠扬的口琴演奏传来。"

    P "「友社节目诶！咱们要不要去应个援？」"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left, bust_bounce with bust_dissolve

    NPC_yonagi "「走！去看看」"

    hide Lin
    hide Yonagi
    with bust_dissolve

    scene BG yongman with dissolve

    "于是你们一块儿来到观众席。"

    show Lin normal at bust_right with bust_dissolve

    C_lin "「我认识他们的社长，他们社大都是血统纯正的二刺螈，之前还想拉进飞梦来着，还好没进来」"
    C_lin "「他们社人特别多，统一买口琴，在百团开始前就在宿舍底下申请摊位招新了」"

    P "「没事，他们18年建的群，见了咱们的叫一声『老资历』」"

    show Yonagi normal at bust_left with bust_dissolve

    NPC_yonagi "「大学wota社曾经应该都辉煌过，经历了疫情之后黄了好多」"

    show Lin relax at bust_right

    C_lin "「…………」"

    hide Yonagi with bust_dissolve
    show Huibai surprise at bust_left with bust_dissolve

    NPC_huibai "「车万社人也好多啊，都坐满了」"

    "甚至因为坐的地方不够，后排站了一堆穿着痛衣的车万人。前面的桌子上堆满了fumo"

    hide Huibai with bust_dissolve
    show Yonagi normal at bust_left with bust_dissolve

    NPC_yonagi "「车万人团结的很啊，办这么大不奇怪」"

    P "「……总有一天，我要让焲痕座无虚席」"

    hide Lin
    hide Yonagi
    with bust_dissolve

    scene black with fade

    call week_action

    jump W9
