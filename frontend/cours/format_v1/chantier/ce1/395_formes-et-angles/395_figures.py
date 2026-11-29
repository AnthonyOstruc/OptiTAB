from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''
import math
def coord(p):return f'({p[0]:.6f},{p[1]:.6f})'
def transform(points,angle=0,cy=0):
 a=math.radians(angle);raw=[(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)) for x,y in points]
 mx=(max(x for x,y in raw)+min(x for x,y in raw))/2
 my=(max(y for x,y in raw)+min(y for x,y in raw))/2
 return [(x-mx,y-my+cy) for x,y in raw]
def unit(p,q):
 dx=q[0]-p[0];dy=q[1]-p[1];n=math.hypot(dx,dy);return dx/n,dy/n
def rights(points):
 out=[]
 for i,p in enumerate(points):
  a=unit(p,points[i-1]);b=unit(p,points[(i+1)%len(points)])
  if abs(a[0]*b[0]+a[1]*b[1])<1e-8:out.append(i)
 return out
def rightcode(points,i):
 p=points[i];a=unit(p,points[i-1]);b=unit(p,points[(i+1)%len(points)]);d=.25
 q=(p[0]+d*a[0],p[1]+d*a[1]);r=(q[0]+d*b[0],q[1]+d*b[1]);s=(p[0]+d*b[0],p[1]+d*b[1])
 return rf'\draw[otGreenDark,line width=.8pt] {coord(q)}--{coord(r)}--{coord(s)};'
SQUARE=[(0,0),(3,0),(3,3),(0,3)]
RECT=[(0,0),(5,0),(5,3),(0,3)]
TRI=[(0,0),(4,0),(0,3)]
RHOMB=[(0,0),(3,0),(4.5,3*math.sqrt(3)/2),(1.5,3*math.sqrt(3)/2)]
FIVE=[(0,0),(4,0),(4.8,2),(2.3,3.5),(-.5,2)]
ACUTE=[(0,0),(4,0),(1.5,3*math.sqrt(3)/2)]

def polygons(cases,cor=False,number=False,dimensions=False):
 t='';rows=[]
 for k,(points,angle,name,answer) in enumerate(cases):
  cy=-7*k;pts=transform(points,angle,cy);top=max(y for x,y in pts);bottom=min(y for x,y in pts)
  t+=label(0,top+.85,name,B,12)
  t+=rf'\draw[otNavy,line width=.9pt] '+'--'.join(coord(p) for p in pts)+r'--cycle;'
  ri=rights(pts)
  if cor:
   for i in ri:t+=rightcode(pts,i)
   t+=label(0,bottom-1.05,answer,G,11)
  if number and cor:
   for i,p in enumerate(pts):
    q=pts[(i+1)%len(pts)];mid=((p[0]+q[0])/2,(p[1]+q[1])/2);u=unit(p,q)
    t+=label(mid[0]+.48*u[1],mid[1]-.48*u[0],str(i+1),G,10)
  if dimensions:
   # Ces cas ont une rotation nulle ; les cotes sont à l’extérieur des deux côtés.
   for i,txt,offset in [(1,'4 cm',(0,-.55)),(2,'3 cm',(-.65,0))]:
    mid=((pts[0][0]+pts[i][0])/2,(pts[0][1]+pts[i][1])/2)
    t+=label(mid[0]+offset[0],mid[1]+offset[1],txt,B,10)
   for i,p in enumerate(pts):
    dx,dy=[(-.35,-.35),(.35,-.2),(-.35,.35)][i];t+=label(p[0]+dx,p[1]+dy,'ABC'[i],B,10)
  rows.append(dict(source=points,angle=angle,cy=cy,points=pts,right=ri,name=name,answer=answer))
 SPECS[CURRENT]=dict(kind='polygons',cor=cor,rows=rows,number=number,dimensions=dimensions)
 return t

def angles(cor=False):
 t='';rows=[]
 for k,(opening,name,word) in enumerate([(90,'A','Droit'),(45,'B','Aigu'),(120,'C','Obtus')]):
  cy=-4.7*k;p=(-.8,cy);orientation=15;ends=[]
  t+=label(0,cy+2.8,'Angle '+name,B,12)
  for a in [orientation,orientation+opening]:
   r=math.radians(a);q=(p[0]+2.3*math.cos(r),p[1]+2.3*math.sin(r));ends.append(q)
   t+=rf'\draw[otNavy,line width=.9pt] {coord(p)}--{coord(q)};'
  t+=point(*p)
  t+=rf'\draw[otNavy] ({p[0]+.45*math.cos(math.radians(orientation)):.6f},{p[1]+.45*math.sin(math.radians(orientation)):.6f}) arc[start angle={orientation},end angle={orientation+opening},radius=.45];'
  if cor:
   ref=(p[0]+1.9*math.cos(math.radians(orientation+90)),p[1]+1.9*math.sin(math.radians(orientation+90)))
   t+=rf'\draw[otMuted,dashed] {coord(p)}--{coord(ref)};'
   if opening==90:t+=rightcode([ends[0],p,ends[1]],1)
   t+=label(0,cy-.8,word,G,12)
  else:t+=label(0,cy-.8,'Comparer au coin droit',B,10)
  rows.append(dict(opening=opening,orientation=orientation,vertex=p,ends=ends,word=word))
 SPECS[CURRENT]=dict(kind='angles',cor=cor,rows=rows)
 return t

def construct(triangle=False,cor=False):
 if cor:
  if triangle:return polygons([(TRI,0,'Triangle ABC',r'Angle droit en A')],True,False,True)
  pts=[(0,3),(0,0),(4,0)];t=rf'\draw[otNavy,line width=.9pt] '+'--'.join(coord(p) for p in pts)+';'
  t+=rightcode(pts,1)+label(-.4,-.4,'A',B,11)+label(2,3.7,'Angle contrôlé et codé',B,12)
  t+=label(2,-1.1,'Même sommet ; coin droit',G,11)
 else:
  t=point(0,0)+label(-.3,-.4,'A',B,11)+label(2,1.8,'Construction à réaliser',B,12)
  if triangle:t+=rf'\draw[otNavy] (0,0)--(4,0);'+label(4.3,-.4,'B',B,11)+label(2,-.8,'AB : 4 cm ; AC : 3 cm',B,11)
  else:t+=label(2,-1.1,'Règle et équerre à préparer',B,11)
 SPECS[CURRENT]=dict(kind='construct',cor=cor,triangle=triangle,points=pts if cor else [(0,0)],right=cor)
 return t

def reference(cor=False):
 if cor:return angles(True)
 t=rf'\draw[otNavy,line width=.9pt] (0,2.5)--(0,0)--(2.5,0);'
 t+=label(1.25,3.3,'Gabarit fourni',B,12)+label(1.25,-1,'Chercher trois angles autour de soi',B,10)
 SPECS[CURRENT]=dict(kind='reference',cor=False,points=[(0,2.5),(0,0),(2.5,0)])
 return t

FORMS=[(SQUARE,30,'Figure A',r'Carré\\4 côtés égaux ; 4 angles droits'),(RECT,-15,'Figure B',r'Rectangle non carré\\4 angles droits'),(TRI,15,'Figure C',r'Triangle rectangle\\Un angle droit')]
ROTATION=[(RECT,0,'Avant de tourner',r'4 angles droits'),(RECT,30,'Après avoir tourné',r'Même rectangle\\4 angles droits')]
TWO=[(TRI,0,'Triangle A',r'Triangle rectangle'),(ACUTE,0,'Triangle B',r'Aucun angle droit')]
add('c_angles',angles,True)
add('c_formes',polygons,FORMS,True)
add('c_rotation',polygons,ROTATION,True)
add('c_triangle',construct,True,True)
add('f_angles',angles,True)
for k in range(1,11):
 for cor,suffix in [(False,'en'),(True,'cor')]:
  name=f'ex{k}_{suffix}'
  if k==1:add(name,angles,cor)
  elif k==2:add(name,polygons,FORMS,cor)
  elif k==3:add(name,polygons,[(RECT,0,'Figure à décrire',r'Rectangle\\4 côtés ; 4 sommets\\4 angles droits')],cor)
  elif k==4:add(name,construct,False,cor)
  elif k==5:add(name,polygons,[(RHOMB,0,'Quatre côtés égaux',r'Pas un carré\\Aucun angle droit')],cor)
  elif k==6:add(name,construct,True,cor)
  elif k==7:add(name,polygons,[(FIVE,0,'Suivre le contour',r'5 côtés et 5 sommets')],cor,True)
  elif k==8:add(name,reference,cor)
  elif k==9:add(name,polygons,ROTATION,cor)
  elif k==10:add(name,polygons,TWO,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
compiler=(D.parent/'394_calculer-des-durees/394_compiler.py').read_text(encoding='utf-8').replace('394','395')
compiler=compiler.replace("'395':['c_comparer','c_frise','c_jeux','c_lina']","'396':['c_angles','c_formes','c_rotation','c_triangle']").replace("'333':['f_frise']","'334':['f_angles']")
a=compiler.index(' descriptions=');b=compiler.index(" plan['alt']",a)
compiler=compiler[:a]+" descriptions={k:'Figure géométrique à observer ou construire ; côtés et ouvertures calculés depuis les données du texte.' for k in ['angles','polygons','construct','reference']}\n"+compiler[b:]
compiler=compiler.replace('5173,5174,5175,5176,5177,5178,5179,5180,5181','5182,5183,5184,5185,5186,5187,5188,5189,5190')
(D/'395_compiler.py').write_text(compiler,encoding='utf-8')
qa=(D.parent/'394_calculer-des-durees/394_qa.py').read_text(encoding='utf-8').replace('394','395').replace('mobile-c395-','mobile-c396-').replace('mobile-f333-','mobile-f334-')
(D/'395_qa.py').write_text(qa,encoding='utf-8')
capture=(D.parent/'394_calculer-des-durees/394_capturer.mjs').read_text(encoding='utf-8')
(D/'395_capturer.mjs').write_text(capture,encoding='utf-8')
print('25 figures préparées.')
