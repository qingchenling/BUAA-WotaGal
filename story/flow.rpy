## 周循环：每周一次行动，去地图选地点
##
## 和 old 一样：每周只能行动一次（has_acted 控制），
## 三个地点分别对应 学新技 / 练熟练度 / 换名气。

label week_action:

    # 进选择界面之前先把快进关掉，否则选完地点会继续一路跳过去。
    $ renpy.config.skipping = None

    if has_acted:
        return

    call screen map()

    $ pick = _return

    if pick == "yongman":
        call act_practice
    elif pick == "sky":
        call act_train
    elif pick == "beijing":
        call act_show
    else:
        return

    $ has_acted = True

    return


label act_practice:

    $ options = choose_skills(5)

    if not options:
        "能学的技都学完了。"
        return

    $ picks_left = 2

    "咏曼剧场旁边的舞蹈房。今晚是周常训练，林若把今天能练的技列给你。"
    "（抽 5 个，只能挑 2 个。）"

    while picks_left > 0:

        $ renpy.config.skipping = None

        call screen practice_pick(options=options, picks_left=picks_left)

        $ chosen_id = _return

        python:
            chosen = [s for s in options if s["id"] == chosen_id][0]
            gain, total = apply_practice(chosen)
            chosen_name = chosen["name"]
            chosen_title = get_mastery_title(total)
            options = [s for s in options if s["id"] != chosen_id]
            picks_left -= 1

        "「[chosen_name]」熟练度 +[gain]，现在 [total]。"

    "今晚就到这儿。"

    return


label act_train:

    python:
        n = boost_all_mastery(10)
        if n:
            skill += 10

    if n:
        "对着镜子把学过的技全过了一遍，[n] 个技各涨 10。技艺值 +10。"
    else:
        "一个技都还没学，练不出东西。"

    return


label act_show:

    python:
        gained, count = apply_show_fame()
        fame += gained

    if count:
        "把学过的 [count] 个技拿出去演了一遍。"
        "名气 +[gained]，现在 [fame]。"
    else:
        "什么都不会，上台只能站着。"

    return
