import base64, os

base = r"D:\AI\B费难绷小游戏"
assets = os.path.join(base, "assets")

MIME = {".png": "image/png", ".webp": "image/webp"}

def b64(p):
    ext = os.path.splitext(p)[1].lower()
    with open(p, "rb") as f:
        return "data:" + MIME[ext] + ";base64," + base64.b64encode(f.read()).decode()

crest = b64(os.path.join(assets, "crest_ball.png"))
bruno = b64(os.path.join(assets, "bruno_keeper.png"))
meme = b64(os.path.join(assets, "bruno_shrug_fade.webp"))

with open(os.path.join(assets, "template.html"), "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace("__CREST__", crest).replace("__BRUNO__", bruno).replace("__MEME__", meme)

out = os.path.join(base, "曼B德比.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)

# index.html 与之一致，供 GitHub Pages 使用
import shutil
shutil.copyfile(out, os.path.join(base, "index.html"))

print(out, round(os.path.getsize(out) / 1024 / 1024, 2), "MB")
print("crest", len(crest) // 1024, "KB  bruno", len(bruno) // 1024, "KB  meme", len(meme) // 1024, "KB")