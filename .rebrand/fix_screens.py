# Paint the Veilo logo + name over the brand area of the full-page README screenshots.
import sys, glob, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
root = sys.argv[1]
SVG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "veilo.svg")
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
p = os.path.join(tempfile.mkdtemp(), "i.png")
subprocess.run(["rsvg-convert", "-w", "26", "-h", "26", SVG, "-o", p], check=True)
ic = Image.open(p).convert("RGBA")
font = ImageFont.truetype(F, 17)
for f in sorted(glob.glob(os.path.join(root, "media/0*.png"))):
    im = Image.open(f)
    if im.size != (1440, 880):
        continue
    mode = im.mode
    im = im.convert("RGBA")
    bg = im.getpixel((10, 10))
    d = ImageDraw.Draw(im)
    d.rectangle([18, 12, 100, 46], fill=bg)
    im.paste(ic, (22, 15), ic)
    fg = (235, 235, 245, 255) if sum(bg[:3]) < 300 else (20, 18, 40, 255)
    b = d.textbbox((0, 0), "Veilo", font=font)
    d.text((53 - b[0], 23 - b[1]), "Veilo", font=font, fill=fg)
    im.convert(mode).save(f)
