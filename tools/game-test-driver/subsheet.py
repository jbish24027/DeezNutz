# Build contact sheets of the subtitle band from a run's pictures, so many frames can be read at once.
#   python -I subsheet.py <results dir> <out dir> [name prefix filter]
import sys, os, glob
from PIL import Image, ImageDraw

res, out = sys.argv[1], sys.argv[2]
prefix = sys.argv[3] if len(sys.argv) > 3 else ""
os.makedirs(out, exist_ok=True)
files = sorted(f for f in glob.glob(os.path.join(res, "*.jpg")) if prefix in os.path.basename(f))
ROWS, W = 36, 1000
rows = []
for f in files:
    im = Image.open(f).convert("RGB")
    w, h = im.size
    band = im.crop((int(w * 0.20), int(h * 0.70), int(w * 0.80), int(h * 0.86)))
    bh = int(band.size[1] * (W - 90) / band.size[0])
    band = band.resize((W - 90, bh))
    row = Image.new("RGB", (W, bh), (0, 0, 0))
    row.paste(band, (90, 0))
    ImageDraw.Draw(row).text((2, bh // 2 - 5), os.path.basename(f)[:13], fill=(255, 255, 0))
    rows.append(row)
print("frames:", len(rows), "source size:", Image.open(files[0]).size if files else None)
for i in range(0, len(rows), ROWS):
    chunk = rows[i:i + ROWS]
    sheet = Image.new("RGB", (W, sum(r.size[1] for r in chunk)), (0, 0, 0))
    y = 0
    for r in chunk:
        sheet.paste(r, (0, y)); y += r.size[1]
    p = os.path.join(out, "sheet-%s%02d.jpg" % (prefix, i // ROWS + 1))
    sheet.save(p, quality=80)
    print(p, sheet.size)
