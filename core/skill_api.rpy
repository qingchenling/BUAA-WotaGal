## 技能与熟练度
##
## 公式和判定全部沿用 old 分支的数值：技艺值 / 6 得到每次练习的基准收益，
## 熟练度越高衰减越厉害；显示封顶 100，隐藏值可以继续涨。

init python:

    def calc_mastery_gain(ps, difficulty, hidden):
        """一次练习能涨多少隐藏熟练度。"""
        eff = ps / 6.0
        if hidden <= 100:
            decay = 1.0 - 0.7 * (hidden / 100.0)
        else:
            decay = 0.3 / (1.0 + (hidden - 100) / 100.0)
        return max(1, int(eff * decay / difficulty))

    def get_mastery_color(hidden):
        if hidden >= 220:
            return "#FFD700"   # 造极
        elif hidden >= 160:
            return "#AA55FF"   # 登峰
        elif hidden >= 100:
            return "#00DDFF"   # 大成
        elif hidden >= 50:
            return "#00FF88"   # 熟练
        return "#FFFFFF"

    def get_mastery_title(hidden):
        if hidden >= 220:
            return "造极"
        elif hidden >= 160:
            return "登峰"
        elif hidden >= 100:
            return "大成"
        elif hidden >= 50:
            return "熟练"
        return ""

    def learned_skills():
        return [s for s in skill_pool if s["hidden_mastery"] > 0]

    def apply_practice(skill, ps=None, mult=1.0):
        """练习一个技，返回 (涨了多少, 新的隐藏熟练度)。"""
        if ps is None:
            ps = renpy.store.skill
        base = calc_mastery_gain(ps, skill["difficulty"], skill["hidden_mastery"])
        gain = max(1, int(round(base * mult)))
        skill["hidden_mastery"] = min(500, skill["hidden_mastery"] + gain)
        skill["mastery"] = min(100, skill["hidden_mastery"])
        return gain, skill["hidden_mastery"]

    def calc_mg_bonus(total):
        """根据节奏跟拍小游戏成绩计算评级、熟练度倍率与技艺加成。"""
        p = total.get("perfect", 0)
        gr = total.get("great", 0)
        gd = total.get("good", 0)
        ms = total.get("miss", 0)
        n = p + gr + gd + ms
        if n <= 0:
            return "SKIP", 1.0, 0
        score = (p * 1.0 + gr * 0.75 + gd * 0.4) / float(n)
        if score >= 0.90:
            return "S", 1.5, 3
        elif score >= 0.75:
            return "A", 1.3, 2
        elif score >= 0.55:
            return "B", 1.15, 1
        return "C", 1.0, 0

    def get_top_learned_skill():
        """返回隐藏熟练度最高的已学招式，若未学任何技则返回 None。"""
        learned = learned_skills()
        if not learned:
            return None
        return max(learned, key=lambda s: s["hidden_mastery"])

    def boost_all_mastery(amount):
        """所有已学的技一起涨（天空之境用）。"""
        n = 0
        for s in skill_pool:
            if s["hidden_mastery"] > 0:
                s["hidden_mastery"] = min(500, s["hidden_mastery"] + amount)
                s["mastery"] = min(100, s["hidden_mastery"])
                n += 1
        return n

    def apply_show_fame():
        """拿已学的技出去演，按魅力合计换名气。"""
        learned = learned_skills()
        gained = sum(s["charm"] for s in learned)
        return gained, len(learned)

    def choose_skills(n=5):
        """抽 n 个还没学过的技；难度按周次开放（d2 从第 4 周、d3 从第 10 周）。"""
        import random
        week = renpy.store.week
        allowed = [1]
        if week >= 4:
            allowed.append(2)
        if week >= 10:
            allowed.append(3)
        pool = [s for s in skill_pool
                if s["hidden_mastery"] == 0 and s["difficulty"] in allowed]
        random.shuffle(pool)
        return pool[:n]
