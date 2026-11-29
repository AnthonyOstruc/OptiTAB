from pathlib import Path
import json,subprocess,sys
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
O=D.parents[2]/'outils'
if '--planches' in sys.argv:
 plan=json.loads((D/'figures/plan.json').read_text(encoding='utf-8'))
 names=list(plan['alt'])
 for j in range(0,len(names),3):
  subprocess.run([sys.executable,str(O/'chaine/planche_noms.py'),str(D/'figures/images'),str(D/f'371_planche_{j//3+1:02}.png'),*names[j:j+3]],check=True)
if '--captures' in sys.argv:
 shots=D/'371_captures'
 files=sorted(shots.glob('mobile-c372-*.png'))+sorted(shots.glob('mobile-f310-*.png'))
 for k in [1,5,10]:files.extend([shots/f'mobile-ex{k:02}-{part}.png' for part in ['enonce','etapes']])
 for source in files:
  if not source.exists():continue
  im=Image.open(source).convert('RGB')
  cuts=[im.crop((0,y,im.width,min(y+1200,im.height))) for y in range(0,im.height,1200)]
  for j in range(0,len(cuts),3):
   group=cuts[j:j+3]
   canvas=Image.new('RGB',(sum(c.width for c in group),max(c.height for c in group)+30),'#e2e6ee');draw=ImageDraw.Draw(canvas);x=0
   for k,c in enumerate(group,j+1):
    draw.text((x+4,5),f'{source.stem} partie {k}',fill='black');canvas.paste(c,(x,30));x+=c.width
   canvas.save(D/f'371_qa_{source.stem}_{j//3+1}.png')
if '--preparer' in sys.argv:
 old=D.parent/'370_lire-et-ecrire-jusqua-1-000/370_capturer.mjs'
 (D/'371_capturer.mjs').write_text(old.read_text(encoding='utf-8'),encoding='utf-8')
