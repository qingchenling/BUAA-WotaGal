
## Background

# 咏曼剧场
image BG yongman = Transform("assets/background/auditorium.png", xysize=(1920, 1080), fit="cover")
image BG practice_room = Transform("assets/background/practice_room.png", xysize=(1920, 1080), fit="cover")
image BG sky = Transform("assets/background/skymirror.png", xysize=(1920, 1080), fit="cover")
image BG school_gate = Transform("assets/background/bg uni.jpg", xysize=(1920, 1080), fit="cover")
image BG BJOne = Transform("assets/background/cafeinterior.png", xysize=(1920, 1080), fit="cover")

# 校内场景
image BG dorm = Placeholder("bg")
image BG sports_field = Transform("assets/background/lawn.png", xysize=(1920, 1080), fit="cover")
image BG canteen = Transform("assets/background/cafeinterior.png", xysize=(1920, 1080), fit="cover")
image BG hospital = Placeholder("bg")
image BG hospital_bench = Placeholder("bg")
image BG study_room = Transform("assets/background/quietcorner.png", xysize=(1920, 1080), fit="cover")
image BG campus_night = Transform("assets/background/bg meadow.jpg", xysize=(1920, 1080), fit="cover")
image BG campus_sunset = Placeholder("bg")
image BG recruitment_booth = Placeholder("bg")

# 校外场景
image BG restaurant = Transform("assets/background/cafeinterior.png", xysize=(1920, 1080), fit="cover")
image BG beitou = Transform("assets/background/bg lecturehall.jpg", xysize=(1920, 1080), fit="cover")
image BG pku_practice = Placeholder("bg")
image BG subway = Placeholder("bg")

# 演出场景
image BG stage = Transform("assets/background/stage.png", xysize=(1920, 1080), fit="cover")
image BG backstage = Placeholder("bg")
image BG side_stage = Placeholder("bg")
image BG echo = Placeholder("bg")
image BG echo_entrance = Placeholder("bg")
image BG echo_alley = Placeholder("bg")



# OP 暂缺，W0 在文件可用时播放。
define OP = "assets/op.mp4"



## Characters

## 对话角色继承继续提示，旁白保留引擎的样式。
define -999 adv = Character(kind=adv, ctc="dialogue_ctc", ctc_pause="dialogue_ctc",
    ctc_timedpause=Null(), ctc_position="nestled-close")
define narrator = Character(kind=adv_narrator, ctc="dialogue_ctc", ctc_pause="dialogue_ctc",
    ctc_timedpause=Null(), ctc_position="nestled-close")

# 差分编号见 docs/start.md。以下按剧本已有的出场标记预留立绘，目前所有差分统一使用各角色的 normal 图。
define C_lin = Character("林若", show_portrait=Transform("Lin normal", crop=(82, 0, 235, 256)))
image Lin normal = "assets/characters/lin/normal.png"
image Lin surprise = "assets/characters/lin/normal.png"
image Lin serious = "assets/characters/lin/normal.png"
image Lin relax = "assets/characters/lin/normal.png"
image Lin happy = "assets/characters/lin/normal.png"
image Lin eye_roll = "assets/characters/lin/normal.png"

define C_song = Character("宋柯")
image Song normal = "assets/characters/song/normal.png"
image Song angry = "assets/characters/song/normal.png"

define C_ye = Character("叶子", show_portrait=Transform("Ye normal", crop=(82, 0, 235, 256)))
image Ye normal = "assets/characters/ye/normal.png"
image Ye shy = "assets/characters/ye/normal.png"
image Ye happy = "assets/characters/ye/normal.png"

define NPC_yonagi = Character("夜凪")
image Yonagi normal = "assets/characters/yonagi/normal.png"
image Yonagi happy = "assets/characters/yonagi/normal.png"
image Yonagi aggrieved = "assets/characters/yonagi/normal.png"

define NPC_huibai = Character("灰白")
image Huibai normal = "assets/characters/huibai/normal.png"
image Huibai shy = "assets/characters/huibai/normal.png"
image Huibai surprise = "assets/characters/huibai/normal.png"
image Huibai happy = "assets/characters/huibai/normal.png"

define NPC_rover = Character("Rover")
image Rover normal = "assets/characters/rover/normal.png"

define NPC_feng = Character("枫")
image Feng normal = "assets/characters/feng/normal.png"

define NPC_huiyuan = Character("灰原")

define NPC_driver = Character("司机")
define NPC_senior = Character("学长")



## BGM

define BGM1 = "audio/bgm/bgm1.mp3" # 日常
define BGM2 = "audio/bgm/bgm2.mp3" # 活跃日常
define BGM3 = "audio/bgm/bgm3.mp3" # 温暖日常
define BGM4 = "audio/bgm/bgm4.mp3" # 战斗燃
define BGM5 = "audio/bgm/bgm5.mp3" # 煽情
define BGM6 = "audio/bgm/bgm6.mp3" # 肖邦《雨滴前奏曲》降 D 大调 No.15



## Sound

# None 表示素材待定，由 Ren'Py 跳过播放。
define ActionSound = None
define Run = None
define Breath = None
define Message = None
define PhoneRing = None
define Impact = None
define Crowd = None
define Applause = None
define GlassClink = None
define Charcoal = None
define GlowstickRattle = None
define SubwayAnnouncement = None
define Heartbeat = None



define P = Character("[player_name]")



# 游戏在此开始。
label start:

    window auto

    if not persistent.secondPlay:

        "光不会熄灭。"
        "只要还有人记得它划过的痕迹，"
        "只要还有人曾在那道光里并肩过——"
        "焲痕就在，羁绊就在。"

    else:

        "凡曾见过那道光的人，"
        "不会真正离散。"
        "他们只是散落在不同的时间里，"
        "等待——"
        "在下一个春天，重新亮起。"

    jump W0
