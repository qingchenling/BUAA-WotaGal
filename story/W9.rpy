## CG

image bbq = Placeholder("bg")



label W9:

    $ week = 9
    $ has_acted = False

    $ save_name = "第 9 周"

    scene BG restaurant with dissolve

# undo: 补齐碰杯音效后取消注释。
    play music BGM3 fadeout 1.5 fadein 1.5
    # play sound GlassClink

    "桌面上摆满了肉盘、蔬菜、饮料瓶，烟从烤盘上升起"

    show Yonagi happy at bust_left, bust_bounce with bust_dissolve

    NPC_yonagi "「干杯——！庆祝焲痕社第一个学期圆满收官！」"

    hide Yonagi with bust_dissolve
    show Huibai normal at bust_left with bust_dissolve

    NPC_huibai "「呃……我怎么觉得期末周还没结束呢……我的论文……」"

    show Lin relax at bust_right with bust_dissolve

    C_lin "「这一学期，大家辛苦了…………谢谢大家。」"

    "她说得很轻。但所有人都安静了一瞬。这是她第一次主动说这种话。"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left, bust_bounce

    NPC_yonagi "「哇！老资历！你居然会道谢！我正好录下来了！」"

    show Lin eye_roll at bust_right with vpunch

    C_lin "「…………删掉！」"

    hide Yonagi with bust_dissolve
    show Huibai happy at bust_left with bust_dissolve

    NPC_huibai "「社长平时不怎么说……但好像每晚都去咏曼加练，我上次包落咏曼了，第二天去找还看到她在自己扣技。」"

    P "「真的假的？社长，你都不学习的吗？」"

    show Lin normal at bust_right

    C_lin "「……课内知识都还好吧，找个视频课刷刷就会了。」"

    P "「…………」"

    NPC_huibai "「…………」"

    hide Huibai with bust_dissolve
    show Yonagi normal at bust_left with bust_dissolve

    NPC_yonagi "「…………」"

    hide Yonagi with bust_dissolve
    show Ye shy at bust_left with bust_dissolve

    C_ye "「这才是真的凡尔赛吧。」"

    hide Ye with bust_dissolve

    "灰白夹起一片肉放到烤炉上，滋滋声变大"

    show Huibai normal at bust_left with bust_dissolve

    NPC_huibai "「这肉应该好了吧？我翻个面……嗯？」"

    "他试图用夹子把肉翻过来，但肉黏在了烤盘上，他用力一扯——整片肉被撕成了两半，焦黑的一边带着火星。"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left, bust_bounce

    NPC_yonagi "「好活儿！你这是要烤炭给咱吃啊！」"

    hide Yonagi with bust_dissolve
    show Huibai shy at bust_left, bust_shake with bust_dissolve

    NPC_huibai "「别笑！这……这不熟能生巧嘛！」"

    "夜凪眼疾手快，把那片焦肉夹到自己碗里，蘸了蘸酱料，直接塞进嘴里。"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left with bust_dissolve

    NPC_yonagi "「唔……焦香！懂不懂啊你们！」"

    C_lin "「…………」"

    "她嘴角极其轻微地往上抬了一下。"

    P "「卧槽，社长你笑了！」"
    P "「咱们社长之前有笑过吗」"

    hide Yonagi with bust_dissolve
    show Huibai normal at bust_left with bust_dissolve

    NPC_huibai "「我作证，咱们社长之前只会骂我打得烂」"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left, bust_bounce

    NPC_yonagi "「天哪！你到底是谁！？快从我们社长身上下来！」"

    show Lin serious at bust_right

    C_lin "「我没有笑。你们看错了。」"

    hide Yonagi with bust_dissolve
    show Ye shy at bust_left with bust_dissolve

    C_ye "「我作证，笑了。」"

    show Lin serious at bust_right with vpunch

    C_lin "「…………叶——子——」"

    "众宾欢也。"

    play music BGM2 fadeout 1.5 fadein 1.0

    "烤盘上的烟雾升腾，混着炭火和蘸料的香气。杯底碰出清脆的响。"

    hide Ye with bust_dissolve
    show Huibai normal at bust_left with bust_dissolve

    NPC_huibai "「说真的……虽然我才入社没多久，但这是我大学以来最……嗯……怎么说呢，最不孤单的一个学期。」"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left with bust_dissolve

    NPC_yonagi "「嗐，不就是找到组织了吗，说得那么文艺。」"

    hide Yonagi with bust_dissolve
    show Huibai normal at bust_left with bust_dissolve

    NPC_huibai "「你管我。」"

    "叶子低头翻了一下手机，然后抬头"

    hide Huibai with bust_dissolve
    show Ye shy at bust_left with bust_dissolve

    C_ye "「对了，看看这个。我之前加了几个北京的wota群，关注了一些这方面的信息，然后就找到了这个『北京高校联合企划』。」"

# undo: 补齐动作声后取消注释。
    # play sound ActionSound

    show Lin relax at bust_right

    C_lin "「……我去问问」"

    C_ye "「目前是草拟阶段，但看这个规模，来的人应该不会少」"

    hide Ye with bust_dissolve
    show Yonagi happy at bust_left, bust_bounce

    NPC_yonagi "「嚯！下学期第一炮？」"

    show Lin normal at bust_right

    C_lin "「问到了。这事儿靠谱。咱们可以联合附近几所高校，比如北邮北理，清华北大，一块儿出个节目。」"

    P "「！？强 强？！」"

    show Lin relax at bust_right

    C_lin "「以前飞梦还在的时候，北京高校Wota社之间是有联动的。我经常跑附近的高校，像之前的北大，还有清华，北邮。」"

    show Lin normal at bust_right

    C_lin "「那会疫情刚结束人都不多，来就能一块打。现在…也是时候重建北京高校联盟了」"

    hide Yonagi with bust_dissolve
    show Huibai surprise at bust_left with bust_dissolve

    NPC_huibai "「那样岂不是……真的能打出圈？」"

    C_lin "「前提是下学期训练强度要翻倍。」"

    hide Huibai with bust_dissolve
    show Yonagi happy at bust_left, bust_bounce

    NPC_yonagi "「翻！给我翻！我早就想跟其他学校的人打一架了！」"

    P "「是打技，不是打架。」"

    NPC_yonagi "「都一样！咱们都快成清华健身房了。之前我还自创了个ori技北航拳，都没多少流量，这次可以直接打他们脸上了」"

    hide Yonagi with bust_dissolve
    show Ye shy at bust_left with bust_dissolve

    C_ye "「那我提前申请一下喽？」"

    show Lin normal at bust_right

    C_lin "「…………」"

    "她看着叶子，目光里有一点复杂，但很快被压下去了"

    play music BGM3 fadeout 2.0 fadein 1.5

    P "（下学期……感觉会变得很不一样啊。）"

    "你低头看着自己手边那对电棒。棒体上已经有了细小的划痕，顶上的商标已经快被磨掉了。"

    hide Ye with bust_dissolve
    show Yonagi happy at bust_left with bust_dissolve

    NPC_yonagi "「别发呆啦！肉快被灰白烤完了！」"

    hide Yonagi with bust_dissolve
    show Huibai shy at bust_left, bust_shake with bust_dissolve

    NPC_huibai "「什么叫被我烤完了！明明是你一直在吃！」"

    hide Huibai with bust_dissolve
    show Ye happy at bust_left with bust_dissolve

    C_ye "「自助怕啥，不够我再去加两盘。」"

    hide Lin
    hide Ye
    with bust_dissolve

# undo: 补齐炭火声、碰杯声与烤肉 CG 后取消注释。
    # play sound [Charcoal, GlassClink]
    # scene bbq with dissolve

    scene black with mg_dissolve

    call week_action

    jump W10
