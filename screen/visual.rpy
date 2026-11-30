## 视觉规范
##
## 1. 背景一律「铺满不留缝」：fit="cover" 按 1920x1080 等比放大裁切。
## 2. 日常对话用半身像：zoom 放大后以画面顶部为锚点，腿被屏幕裁掉。
## 3. 说话的人高亮：config.speaking_attribute 会给正在说话的角色临时加一个
##    属性（这里叫 focus），对应的图用 BrightnessMatrix 提亮。

define config.speaking_attribute = "focus"

## 半身像位置
## zoom 1.5：立绘 980 → 1470，比屏幕高 390，所以腿被裁掉，只留头部与上半身。
## yanchor 0 表示以图片顶部对齐（裁下半身而不是裁头）。
## ypos 405 的来历：头顶在原图 y≈0，头部高度约 180，乘 1.5 是 270，
## 头中心 = 405 + 135 = 540，正好落在 1080 高的屏幕中线。
## 想让头整体上移/下移，只改 ypos，公式：ypos = 540 - 135 = 405 为居中。

transform bust_left:
    zoom 1.5
    xalign 0.22
    ypos 405
    yanchor 0.0

transform bust_center:
    zoom 1.5
    xalign 0.5
    ypos 405
    yanchor 0.0

transform bust_right:
    zoom 1.5
    xalign 0.78
    ypos 405
    yanchor 0.0


## 说话时的提亮版本
## 命名规则：原图名 + focus。Ren'Py 在角色说话时会自动找这个变体。

image Lin normal focus = Transform("assets/characters/lin_normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin surprise focus = Transform("assets/characters/lin_normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin serious focus = Transform("assets/characters/lin_normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin relax focus = Transform("assets/characters/lin_normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin happy focus = Transform("assets/characters/lin_normal.png", matrixcolor=BrightnessMatrix(0.10))
image Lin eye_roll focus = Transform("assets/characters/lin_normal.png", matrixcolor=BrightnessMatrix(0.10))

image Ye normal focus = Transform("assets/characters/ye_normal.png", matrixcolor=BrightnessMatrix(0.10))
image Ye shy focus = Transform("assets/characters/ye_normal.png", matrixcolor=BrightnessMatrix(0.10))
image Ye happy focus = Transform("assets/characters/ye_normal.png", matrixcolor=BrightnessMatrix(0.10))
