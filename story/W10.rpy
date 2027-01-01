label W10:

    $ week = 10
    $ has_acted = False

    $ save_name = "第 10 周"

    scene BG dorm with dissolve

# undo: 补齐亮屏手机 CG 与消息音效后取消注释。
    # show phone
    # play sound Message

    "手机在枕边震了一下。你翻了个身，眯着眼划开屏幕。"

    show Lin normal at bust_right with bust_dissolve

    C_lin "「下学期训练强度会加大。高校联合演出已经敲定了。做好准备。」"

    show Ye normal at bust_left with bust_dissolve

    C_ye "「我把这学期咱们每个人掌握的技数量大概整理了一下，下次再编排就好选团技了。」"
    C_ye "「下学期的舞蹈室预约申请我也跑完了，周五周日晚八到十，咏曼不用再去挤了。」"

    NPC_yonagi "「我趣！」"

    NPC_huibai "「我趣！」"

    P "「我的天，这我刚学的技，你怎么知道我会的？」"

    C_ye "「之前练习的时候你打过呀，搜一下就知道了」"
    C_ye "「你们会什么技我也不全知道，共享文档格式已经调好了，自己往里填就行。」"

    "叶子从来没有在训练时问过什么，也没上手打过。她只是在旁边处理自己的学生会工作，偶尔帮我们架三脚架，帮我们找视频、放音乐。"
    "你一直以为她只是「顺便来帮忙」。但那张表上，我会的每个技都被填上了。"

    C_lin "「帮大忙了」"

    if echo_unlocked:

# undo: 补齐手机消息音效后取消注释。
        # play sound Message

        "又一条消息弹了进来。"

        C_song "「老板想搞个年度企划，我打算让焲痕社上个节目。你有兴趣的话可以把你们社都叫上来一起筹备。你们可以自己选歌，报上来编排好就行了。来的话提前两周说一声。」"

        "你盯着那条消息看了几秒，然后顺手往群里一转。"

    P "（下学期……要忙起来喽。）"

    hide Lin
    hide Ye
    with bust_dissolve

# undo: 启用亮屏手机 CG 时，在此隐藏。
    # hide phone

    "你放下手机。窗外的夜空泛着北京冬天那种浑浊的暗红色。"
    "你心里忽然很清楚地意识到一件事。这个社团，已经不仅仅是「你在的地方」了。"
    "它正在变成某种比你想像中更结实的东西。"

    scene black with fade

    "不知不觉一学期已经结束了。好像有些事情一直想问，但不知道该怎么说。"

    $ renpy.config.skipping = None

    menu:
        "林若为什么总是一个人在练？":
            $ selected_route = "lin"

# undo: 补齐林若线 W10 后改为 jump 林若线入口。
            "（已选择：林若线。后续个人线剧情待补。）"

        "叶子为什么要帮社团做这些呢？":
            $ selected_route = "ye"

# undo: 补齐叶子线 W10 后改为 jump 叶子线入口。
            "（已选择：叶子线。后续个人线剧情待补。）"

        "艺欲症犯了想这么多干嘛，打就完事了":
            if echo_unlocked:
                $ selected_route = "song"

# undo: 补齐宋柯线后改为 jump 宋柯线入口。
                "（已选择：宋柯线。后续剧情待补。）"

            else:
                $ selected_route = "club"

# undo: 补齐社团主线后改为 jump 社团主线入口。
                "（已选择：社团主线。后续剧情待补。）"

    scene black with mg_dissolve

    python:
        persistent.secondPlay = True
        _learned_n = len(learned_skills())
        _top_s = get_top_learned_skill()
        _top_text = "「%s」（熟练度 %d）" % (_top_s["name"], _top_s["hidden_mastery"]) if _top_s else "暂无"
        _route_names = {
            "lin": "林若个人线",
            "ye": "叶子个人线",
            "song": "宋柯线",
            "club": "社团主线",
        }
        _route_label = _route_names.get(selected_route, "未定")

    "—— 第一学期（前 10 周试玩版）完 ——"
    "玩家：[player_name]　|　社团名气：[fame]　|　个人技艺：[skill]"
    "已掌握招式：[_learned_n] 技　|　最熟练招式：[_top_text]"
    "已锁定下学期分支：[_route_label]。二周目开场白已解锁，感谢试玩《光轨》！"

    return
