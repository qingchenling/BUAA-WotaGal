## 视觉规范
##
## 1. 背景一律「铺满不留缝」：fit="cover" 按 1920x1080 等比放大裁切。
## 2. 日常对话用半身像，等比缩放并以屏幕下沿的裁切点为锚。
## 3. 说话的人高亮：config.speaking_attribute 会给正在说话的角色临时加一个
##    属性（这里叫 focus），对应的图用 BrightnessMatrix 提亮。

define config.speaking_attribute = "focus"
define bust_dissolve = Dissolve(0.28)
define mg_dissolve = Dissolve(0.6)
define flash_white = Fade(0.15, 0.1, 0.35, color="#ffffff")
define flashback_in = Fade(0.4, 0.2, 0.4, color="#1a1a2e")
define flashback_out = Fade(0.4, 0.2, 0.4, color="#000000")

## 角色微动作动画

transform bust_bounce:
    linear 0.08 yoffset -18
    linear 0.10 yoffset 0

transform bust_shake:
    linear 0.05 xoffset -14
    linear 0.05 xoffset 14
    linear 0.05 xoffset -10
    linear 0.05 xoffset 10
    linear 0.05 xoffset 0

transform bust_nod:
    linear 0.12 yoffset 12
    linear 0.14 yoffset 0

## 半身像位置
## 将立绘原图约 46% 高度处固定在屏幕下沿，缩放时保持同一裁切位置。
## 980px 高的立绘以 1.8 倍显示时，屏内约可见 811px，接近四分之三屏。

transform bust_left:
    zoom 1.8
    xalign 0.22
    ypos 1.0
    yanchor 0.46

transform bust_center:
    zoom 1.8
    xalign 0.5
    ypos 1.0
    yanchor 0.46

transform bust_right:
    zoom 1.8
    xalign 0.78
    ypos 1.0
    yanchor 0.46


## 说话时的提亮版本
## 命名规则：原图名 + focus。Ren'Py 在角色说话时会自动找这个变体。

image Lin normal focus = Transform("assets/characters/lin/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin surprise focus = Transform("assets/characters/lin/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin serious focus = Transform("assets/characters/lin/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin relax focus = Transform("assets/characters/lin/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin happy focus = Transform("assets/characters/lin/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin eye_roll focus = Transform("assets/characters/lin/normal.png", matrixcolor=BrightnessMatrix(0.10))

image Song normal focus = Transform("assets/characters/song/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Song angry focus = Transform("assets/characters/song/normal.png", matrixcolor=BrightnessMatrix(0.10))

image Ye normal focus = Transform("assets/characters/ye/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Ye shy focus = Transform("assets/characters/ye/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Ye happy focus = Transform("assets/characters/ye/normal.png", matrixcolor=BrightnessMatrix(0.10))

image Yonagi normal focus = Transform("assets/characters/yonagi/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Yonagi happy focus = Transform("assets/characters/yonagi/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Yonagi aggrieved focus = Transform("assets/characters/yonagi/normal.png", matrixcolor=BrightnessMatrix(0.10))

image Huibai normal focus = Transform("assets/characters/huibai/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Huibai shy focus = Transform("assets/characters/huibai/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Huibai surprise focus = Transform("assets/characters/huibai/normal.png", matrixcolor=BrightnessMatrix(0.10))
image Huibai happy focus = Transform("assets/characters/huibai/normal.png", matrixcolor=BrightnessMatrix(0.10))

image Rover normal focus = Transform("assets/characters/rover/normal.png", matrixcolor=BrightnessMatrix(0.10))

image Feng normal focus = Transform("assets/characters/feng/normal.png", matrixcolor=BrightnessMatrix(0.10))
