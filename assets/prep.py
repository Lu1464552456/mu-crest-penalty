from PIL import Image
import numpy as np
import os

base = r"D:\AI\B费难绷小游戏"
out = os.path.join(base, "assets")
os.makedirs(out, exist_ok=True)


def green_preview(img, path):
    bg = Image.new("RGBA", img.size, (0, 200, 0, 255))
    bg.alpha_composite(img)
    bg.convert("RGB").save(path)


# ---------- 1. 队徽 ----------
crest = Image.open(os.path.join(base, "曼联队徽.webp")).convert("RGBA")
a = np.array(crest).astype(np.float32)
rgb = a[:, :, :3]
mx = rgb.max(axis=2)
mn = rgb.min(axis=2)
bright = mx
sat = (mx - mn) / np.maximum(mx, 1)
alpha = np.clip((bright - 30) / 45.0, 0, 1)
alpha = np.maximum(alpha, np.where(sat > 0.30, 1.0, 0.0))
a[:, :, 3] = alpha * 255

h, w = a.shape[:2]
# 找水印：左下角区域里接近白色的像素（黑底上的白字/白爪）
sub = rgb[int(h * 0.78):, :int(w * 0.32)]
mask = (sub.min(axis=2) > 150) & (sub.max(axis=2) - sub.min(axis=2) < 40)
ys, xs = np.where(mask)
print("watermark-ish px:", len(ys))
if len(ys) > 0:
    y0 = int(h * 0.78) + ys.min(); y1 = int(h * 0.78) + ys.max()
    x0 = xs.min(); x1 = xs.max()
    print("watermark bbox", x0, y0, x1, y1)
    pad = 6
    a[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad, 3] = 0
    a[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad, :3] = 0

crest_out = Image.fromarray(a.astype(np.uint8), "RGBA")
crest_out = crest_out.crop(crest_out.getbbox())
side = max(crest_out.size)
pad = int(side * 0.02)
canvas = Image.new("RGBA", (side + pad * 2, side + pad * 2), (0, 0, 0, 0))
canvas.paste(crest_out, ((canvas.width - crest_out.width) // 2,
                         (canvas.height - crest_out.height) // 2))
canvas = canvas.resize((600, 600), Image.LANCZOS)
canvas.save(os.path.join(out, "crest_ball.png"))
green_preview(canvas, os.path.join(out, "preview_crest.png"))

# ---------- 2. B费 ----------
b = Image.open(os.path.join(base, "B非.webp")).convert("RGBA")
arr = np.array(b).astype(np.float32)
rgb = arr[:, :, :3]
H, W = rgb.shape[:2]
# 用左右两侧各 12 列估计逐行背景色，再横向插值
strip = np.concatenate([rgb[:, :12], rgb[:, -12:]], axis=1)
bgrow = strip.mean(axis=1)                      # (H,3)
dist = np.sqrt(((rgb - bgrow[:, None, :]) ** 2).sum(axis=2))
mx = rgb.max(axis=2); mn = rgb.min(axis=2)
sat = (mx - mn) / np.maximum(mx, 1)
print("bg dist percentiles", np.percentile(dist, [50, 80, 90, 95, 99]))
alpha = np.clip((dist - 26) / 30.0, 0, 1)
alpha = np.where((dist < 22) & (sat < 0.22), 0.0, alpha)
arr[:, :, 3] = alpha * 255

# 水印在左下角
wsub = rgb[int(H * 0.90):, :int(W * 0.28)]
wm = (wsub.min(axis=2) > 170)
ys, xs = np.where(wm)
if len(ys):
    y0 = int(H * 0.90) + ys.min(); y1 = int(H * 0.90) + ys.max()
    print("bruno watermark bbox", xs.min(), y0, xs.max(), y1)
    arr[max(0, y0 - 4):y1 + 4, max(0, xs.min() - 4):xs.max() + 4, 3] = 0
    arr[max(0, y0 - 4):y1 + 4, max(0, xs.min() - 4):xs.max() + 4, :3] = 0

b_out = Image.fromarray(arr.astype(np.uint8), "RGBA")
bbox = b_out.getbbox()
print("bruno bbox", bbox)
b_out = b_out.crop(bbox)
b_out = b_out.resize((int(b_out.width * 0.6), int(b_out.height * 0.6)), Image.LANCZOS)
b_out.save(os.path.join(out, "bruno_keeper.png"))
green_preview(b_out, os.path.join(out, "preview_bruno.png"))
print("sizes", canvas.size, b_out.size)