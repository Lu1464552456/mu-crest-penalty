from PIL import Image, ImageEnhance
import numpy as np
import os

d = r"D:\AI\B费难绷小游戏\assets"
src = Image.open(os.path.join(d, "B费摊手.jpg")).convert("RGB")
left = src.crop((30, 0, 355, src.height))          # 真人摊手那半张，裁紧一点

# 提亮一点，暗部不要糊成一团
left = ImageEnhance.Brightness(left).enhance(1.16)
left = ImageEnhance.Contrast(left).enhance(1.06)
left = ImageEnhance.Color(left).enhance(1.05)

W, H = left.size
yy = np.arange(H)[:, None] / H
xx = np.arange(W)[None, :] / W

def edge(v, a, b):
    return np.clip((v - a) / (b - a), 0, 1)

fx = np.minimum(edge(xx, 0.02, 0.17), edge(1 - xx, 0.02, 0.17))
fy = np.minimum(edge(yy, 0.02, 0.13), edge(1 - yy, 0.05, 0.26))
a = np.clip(np.minimum(fx, fy), 0, 1) ** 1.15

out = left.convert("RGBA")
o = np.array(out)
o[..., 3] = (a * 255).astype(np.uint8)
img = Image.fromarray(o, "RGBA")
img.thumbnail((560, 560), Image.LANCZOS)
img.save(os.path.join(d, "bruno_shrug_fade.webp"), "WEBP", quality=90, method=6)
print("saved", img.size, round(os.path.getsize(os.path.join(d, "bruno_shrug_fade.webp")) / 1024), "KB")

bgp = Image.new("RGBA", img.size, (10, 26, 18, 255))
bgp.alpha_composite(img)
bgp.convert("RGB").save(os.path.join(d, "prev_fade.png"))