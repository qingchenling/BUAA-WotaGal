
#游戏初始化是全局变量存储
#把所有变量尽量都写在这里，然后调整变量的方法写作api中，这样后续变量改变时可以看谁调用的api中函数
#基础属性（数值）
default player_name = "player"
default week = 1
default has_acted = False
default fame = 0
default skill = 18



#剧情变量


#地图锁
default shahe_unlocked =True
default yongman_unlocked = False
default echo_unlocked = False

#团体线
default member_count = 2


#个人线
default has_recruited = False
default has_first_stage =False
default selected_route = None


#技能池
default skill_pool = [
    {"id": "s01", "name": "嘘月", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s02", "name": "天照", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s03", "name": "月读", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s04", "name": "村正", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s05", "name": "樱华", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s06", "name": "水仙夫人", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s07", "name": "消力", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s08", "name": "烈剑", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s09", "name": "烈火舞", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s10", "name": "金刚", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s11", "name": "镇魂曲", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s12", "name": "雷蛇", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s13", "name": "青雀", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s14", "name": "龙击剑", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s15", "name": "不知火", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s16", "name": "娜露梅亚", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s17", "name": "圣白莲", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s18", "name": "旋空弧月", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s19", "name": "九吹雪", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s20", "name": "仙女座", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s21", "name": "北航拳", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s22", "name": "洛水天依", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s23", "name": "逆抚", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s24", "name": "宝石天照", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 2},
    {"id": "s25", "name": "天元ノ斩", "difficulty": 1, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s26", "name": "十拳剑·鲜血", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s27", "name": "和歌鸢舞", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s28", "name": "凤凰之舞", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s29", "name": "昭和四十七门", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s30", "name": "煌刀", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s31", "name": "神代樱", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s32", "name": "行界阵", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s33", "name": "ロトの纹章", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s34", "name": "伊奘诺尊", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s35", "name": "名刀·银纸竹光", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s36", "name": "如来像", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s37", "name": "摩耶", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s38", "name": "深雪", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s39", "name": "清华拳", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s40", "name": "炎火", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s41", "name": "烈火爆炎刃", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s42", "name": "煌珑", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s43", "name": "狩猎神忯大剑", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s44", "name": "白虎纹章", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s45", "name": "胧刀", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s46", "name": "蓝鸟", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s47", "name": "诗岚·极", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s48", "name": "霞斩", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s49", "name": "风雅", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 4},
    {"id": "s50", "name": "鹤望兰", "difficulty": 2, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s51", "name": "两生花", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 8},
    {"id": "s52", "name": "诗岚·双极", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 8},
    {"id": "s53", "name": "八雷神", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s54", "name": "伏魔御厨子", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s55", "name": "乖离剑", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s56", "name": "王虚之闪光", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s57", "name": "王虚·破", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s58", "name": "重奏虚闪", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s59", "name": "天地无双刀", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 6},
    {"id": "s60", "name": "唯我独尊", "difficulty": 3, "mastery": 0, "hidden_mastery": 0, "charm": 6},
]
