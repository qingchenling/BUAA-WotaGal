
## 项目信息
define config.name = "Dahuo Light"
define config.version = "0.0.1"
define config.window_icon = None

define config.default_language = "schinese"

init 10 python:
    config.start_interact_callbacks.append(remember_say_portrait)
    if "mousedown_5" not in config.keymap["dismiss"]:
        config.keymap["dismiss"].append("mousedown_5")

## 存档缩略图
define config.thumbnail_height = 540
define config.thumbnail_width = 860

## Config 默认值
define config.main_menu_music = "audio/bgm/bgm5.mp3"
define config.fadeout_audio = 1.0
default preferences.text_cps = 20
default preferences.afm_time = 5
default persistent.say_opacity = 0.85
