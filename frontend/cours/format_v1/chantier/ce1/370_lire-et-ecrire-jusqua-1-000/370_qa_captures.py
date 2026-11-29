from pathlib import Path
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
shots=D/'370_captures'
sources=sorted(shots.glob('mobile-c371-*.png'))+list(shots.glob('mobile-f309-*.png'))
sources += [shots/f'mobile-ex{k:02}-etapes.png' for k in [1,5,10]]
sources += [shots/'mobile-ex01-enonce.png',shots/'mobile-ex02-enonce.png']
for source in sources:
 if not source.exists():continue
 im=Image.open(source).convert('RGB')
 cuts=[]
 for y in range(0,im.height,1200):
  cuts.append(im.crop((0,y,im.width,min(y+1200,im.height))))
 for j in range(0,len(cuts),3):
  group=cuts[j:j+3]
  canvas=Image.new('RGB',(sum(c.width for c in group),max(c.height for c in group)+30),'#e2e6ee')
  draw=ImageDraw.Draw(canvas);x=0
  for k,c in enumerate(group,j+1):
   draw.text((x+5,5),f'{source.stem} partie {k}',fill='black')
   canvas.paste(c,(x,30));x+=c.width
  canvas.save(D/f'370_qa_{source.stem}_{j//3+1}.png')
print('Planches de captures préparées.')
