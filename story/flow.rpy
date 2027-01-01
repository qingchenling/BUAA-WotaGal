## 周循环：每周一次行动，去地图选地点
##
## 和 old 一样：每周只能行动一次（has_acted 控制），
## 三个地点分别对应 学新技 / 练熟练度 / 换名气。

label week_action:

    while not has_acted:
        # 进选择界面之前先把快进关掉，否则选完地点会继续一路跳过去。
        $ renpy.config.skipping = None

        call screen map()

        $ pick = _return

        if pick == "yongman":
            call act_practice
            if _return:
                $ has_acted = True
        elif pick == "sky":
            call act_train
            if _return:
                $ has_acted = True
        elif pick == "beijing":
            call act_show
            if _return:
                $ has_acted = True
        else:
            $ has_acted = True

    return


label act_practice:

    $ options = choose_skills(5)

    if not options:
        "能学的技都学完了，去别处看看吧。"
        return False

    $ picks_left = 2

    "咏曼剧场旁边的舞蹈房。今晚是周常训练，林若把今天能练的技列给你。"
    "（抽 5 个，挑 2 个跟拍练习；不想手打也可在右上角直接跳过。）"

    while picks_left > 0:

        $ renpy.config.skipping = None

        call screen practice_pick(options=options, picks_left=picks_left)

        $ chosen_id = _return

        python:
            chosen = [s for s in options if s["id"] == chosen_id][0]
            chosen_name = chosen["name"]

        call screen wota_beat(skill_name=chosen_name, skill_diff=chosen["difficulty"], allow_skip=True)

        python:
            mg_res = _return
            if mg_res == "skip" or not isinstance(mg_res, dict):
                rank, mult, skill_bonus = "SKIP", 1.0, 0
            else:
                rank, mult, skill_bonus = calc_mg_bonus(mg_res)
            gain, total = apply_practice(chosen, mult=mult)
            if skill_bonus:
                skill += skill_bonus
            chosen_title = get_mastery_title(total)
            options = [s for s in options if s["id"] != chosen_id]
            picks_left -= 1

        if rank == "SKIP":
            "「[chosen_name]」基础练习完成，熟练度 +[gain]（当前 [total]）。"
        elif skill_bonus:
            "「[chosen_name]」跟拍评级 [rank]！熟练度 +[gain]（当前 [total]），技艺 +[skill_bonus]。"
        else:
            "「[chosen_name]」跟拍评级 [rank]，熟练度 +[gain]（当前 [total]）。"

    "今晚就到这儿。"

    return True


label act_train:

    python:
        n = boost_all_mastery(10)
        if n:
            skill += 10

    if n:
        "对着镜子把学过的技全过了一遍，[n] 个技各涨 10。技艺值 +10。"
        return True
    else:
        "一个技都还没学，先去咏曼剧场学两招再来练吧。"
        return False


label act_show:

    python:
        gained, count = apply_show_fame()
        if count:
            fame += gained

    if count:
        "把学过的 [count] 个技拿出去演了一遍。"
        "名气 +[gained]，现在 [fame]。"
        return True
    else:
        "什么都不会，上台只能站着。先去咏曼剧场学招式吧。"
        return False
