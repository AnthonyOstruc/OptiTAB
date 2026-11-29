from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parent/'captures_finales'
for p in sorted(D.glob('mobile-ex*.png')):
 if '-partie' in p.stem:continue
 with Image.open(p) as im:
  if im.height<=2100:continue
  for j,y in enumerate(range(0,im.height,1720),1):
   im.crop((0,y,im.width,min(y+1800,im.height))).save(p.with_name(p.stem+f'-partie{j}.png'))
