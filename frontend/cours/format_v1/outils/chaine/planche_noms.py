"""montage_noms.py <dossier_images> <sortie.png> nom1 nom2 ... : planche des images données (sans .png), avec le nom."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
d, out, noms = sys.argv[1], sys.argv[2], sys.argv[3:]
ims = [Image.open(os.path.join(d, n + '.png')).convert('RGB') for n in noms]
W = 1500
sc = []
for im in ims:
    s = min(1.0, 700 / im.width)
    sc.append(im.resize((int(im.width * s), int(im.height * s))))
rows, row, w = [], [], 0
for n, im in zip(noms, sc):
    if w + im.width + 20 > W and row:
        rows.append(row); row, w = [], 0
    row.append((n, im)); w += im.width + 20
rows.append(row)
H = sum(max(im.height for _, im in r) + 40 for r in rows) + 10
P = Image.new('RGB', (W, H), (226, 230, 238))
dr = ImageDraw.Draw(P)
try:
    f = ImageFont.truetype('arialbd.ttf', 18)
except Exception:
    f = ImageFont.load_default()
y = 5
for r in rows:
    x = 10
    for n, im in r:
        dr.text((x, y), n, fill=(20, 40, 120), font=f)
        P.paste(im, (x, y + 25))
        x += im.width + 20
    y += max(im.height for _, im in r) + 40
P.save(out)
print(out, P.size)
