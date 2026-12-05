# 曼B德比

一个纯前端单文件小游戏：球是曼联队徽，门将是 B费，你把队徽踢进网窝，把比分打成 **3:0 / 4:0**。终场结算页 B费摊手。

## 玩法

- 选「3:0」或「4:0」，前者门将反应慢一点。
- **鼠标**：直接点门框内想打的位置，松手即射门。
- **手机 / 触屏**：按住屏幕任意位置拖动，黄色准星跟着走，拖到门框内松手射门，手指不用挡住球门。
- 门将左右摇摆盯人，往离他最远的那个角打最容易进；每进一球他反应更快。
- 进球才计分，被扑或打飞要重踢这一脚，终场会统计失误次数。

## 运行

直接用浏览器打开 `index.html` 即可，无任何依赖、无构建步骤、无外部请求（图片全部内联成 base64）。

也可以本地起个静态服务：

```bash
python -m http.server 8000
# 打开 http://localhost:8000
```

## 文件结构

```
index.html                     游戏本体（单文件，图片已内联）
assets/crest_ball.png          去底队徽（处理后的球素材）
assets/bruno_keeper.png        去底人像（守门员素材）
assets/B费摊手.jpg             结算页摊手原图
assets/bruno_shrug_fade.webp   结算页摊手（裁切 + 羽化边缘）
assets/template.html           带占位符的源码模板
assets/prep.py                 图片处理：黑底 / 灰底抠图、去水印、裁切
assets/prep_meme3.py           摊手素材裁切与边缘羽化
assets/build.py                把素材内联进模板，生成 index.html
assets/shot.js                 本地无头浏览器截图工具（调试用）
```

改完模板或素材后重新生成：

```bash
python assets/prep.py        # 从原始图片重新抠队徽与门将
python assets/prep_meme3.py  # 重新处理结算页摊手图
python assets/build.py       # 内联生成 曼B德比.html，再复制成 index.html
```

## 技术说明

- 原生 Canvas 2D + 原生 JS，单文件，无框架、无构建。
- 音效由 WebAudio 实时合成（踢球、进球、扑救），无音频文件。
- 射门判定：落点在门框内 → 计算门将是否猜对方向，再按身体可移动距离（0.26 倍门宽）判断能否够到。

## 版权声明

曼联队徽、球员肖像的版权归原权利人所有，本仓库仅作个人娱乐 / 学习用途，不作商业使用。