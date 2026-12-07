# Render Veilo logo assets from .rebrand/veilo.svg (needs rsvg-convert + Pillow).
import sys, os, subprocess, shutil, tempfile
from PIL import Image, ImageDraw, ImageFont
root = sys.argv[1]
SVG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "veilo.svg")
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
tmp = tempfile.mkdtemp()
def icon(size):
    p = os.path.join(tmp, f"{size}.png")
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), SVG, "-o", p], check=True)
    return Image.open(p).convert("RGBA")
for n in (16, 24, 32, 64, 192, 512):
    icon(n).save(os.path.join(root, f"frontend/public/icons/veilo-{n}.png"))
shutil.copy(SVG, os.path.join(root, "frontend/src/assets/veilo-logo.svg"))
for mode, fg in (("dark", (240, 240, 255)), ("light", (20, 18, 40))):
    im = Image.new("RGBA", (400, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ic = icon(112); im.paste(ic, (24, 44), ic)
    d.text((152, 56), "Veilo", font=ImageFont.truetype(F, 68), fill=fg)
    im.save(os.path.join(root, f"media/veilo-{mode}.png"))
icon(256).save(os.path.join(root, "winres/icon.png"))
docs = os.path.join(root, "docs/public")
if os.path.isdir(docs):
    icon(256).save(os.path.join(docs, "favicon.png"))
    icon(512).save(os.path.join(docs, "icon.png"))
    for mode in ("dark", "light"):
        shutil.copy(os.path.join(root, f"media/veilo-{mode}.png"), os.path.join(docs, f"logo-{mode}.png"))
