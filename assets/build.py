import base64, os

base = r"D:\AI\B费难绷小游戏"
assets = os.path.join(base, "assets")

def b64(p):
    with open(p, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()

crest = b64(os.path.join(assets, "crest_ball.png"))
bruno = b64(os.path.join(assets, "bruno_keeper.png"))

with open(os.path.join(assets, "template.html"), "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace("__CREST__", crest).replace("__BRUNO__", bruno)

out = os.path.join(base, "把曼联队徽当球踢.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)

print(out, round(os.path.getsize(out) / 1024 / 1024, 2), "MB")
print("crest", len(crest) // 1024, "KB  bruno", len(bruno) // 1024, "KB")