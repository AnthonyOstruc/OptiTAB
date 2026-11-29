from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'395_formes-et-angles/figures/figures.py').read_text(encoding='utf-8').split('SQUARE=')[0]
source+=r'''
def mark(p,name,dx,dy):return point(*p)+label(p[0]+dx,p[1]+dy,name,B,10)
def construction(a,b,cor=False,start='point',triangle=False,diagonal=False,circle=False):
 pts=[(0,0),(a,0),(0,b)] if triangle else [(0,0),(a,0),(a,b),(0,b)]
 names='ABC' if triangle else 'ABCD';t=label(a/2,b+1.15,'Construction contrôlée' if cor else 'Construction à réaliser',B,12)
 visible=list(range(len(pts))) if cor else ([0,1,3] if start=='two' else [0])
 if cor:
  t+=r'\draw[otNavy,line width=.9pt] '+'--'.join(coord(p) for p in pts)+r'--cycle;'
  for i in rights(pts):t+=rightcode(pts,i)
  if diagonal:t+=rf'\draw[otGreenDark,dashed,line width=.9pt] {coord(pts[0])}--{coord(pts[2])};'
  if circle:t+=rf'\draw[otGreenDark,line width=.9pt] (0,0) circle ({b});'
 elif start=='two':
  t+=rf'\draw[otNavy,line width=.9pt] {coord(pts[1])}--{coord(pts[0])}--{coord(pts[3])};'
  # Angle en A donné dans cette consigne, pas ajouté par le corrigé.
  code=rightcode(pts,0).replace('otGreenDark','otNavy');t+=code
 offsets=[(-.35,-.35),(.35,-.3),(-.35,.35)] if triangle else [(-.35,-.35),(.35,-.35),(.35,.35),(-.35,.35)]
 for i in visible:t+=mark(pts[i],names[i],*offsets[i])
 if cor or start=='two':
  t+=label(a/2,-.8,f'{a} cm',B,11)+label(-.7,b/2,f'{b} cm',B,11)
 else:t+=label(a/2,-1.2,f'AB : {a} cm ; '+('AC' if triangle else 'AD')+f' : {b} cm',B,11)
 if cor:
  caption=r'Triangle rectangle en A' if triangle else (r'Centre A ; ouverture 2 cm' if circle else (r'Deux triangles rectangles' if diagonal else r'Angles et longueurs vérifiés'))
  t+=label(a/2,(-b-1.2) if circle else -1.8,caption,G,11)
 if circle:t=r'\begin{scope}[x=.88cm,y=.88cm]'+t+r'\end{scope}'
 SPECS[CURRENT]=dict(kind='construction',cor=cor,a=a,b=b,start=start,triangle=triangle,diagonal=diagonal,circle=circle,points=pts,visible=visible)
 return t

def gridcopy(shape='square',cor=False):
 raw=[(1,3),(3,5),(5,3),(3,1)] if shape=='square' else [(1,1),(5,1),(1,4)]
 t='';panels=[]
 for k in range(1 if cor else 2):
  cy=-9*k;complete=cor or k==0;pts=[(x-3,y-3+cy) for x,y in raw]
  title='Copie contrôlée' if cor else ('Modèle' if k==0 else 'À reproduire depuis A')
  t+=label(0,cy+3.9,title,B,12)
  for v in range(-3,4):
   t+=rf'\draw[otMuted!35,line width=.35pt] ({v},{cy-3})--({v},{cy+3});\draw[otMuted!35,line width=.35pt] (-3,{cy+v})--(3,{cy+v});'
  if complete:
   t+=r'\draw[otNavy,line width=1.1pt] '+'--'.join(coord(p) for p in pts)+r'--cycle;'
   if cor:
    for i in rights(pts):t+=rightcode(pts,i)
  for i,p in enumerate(pts if complete else pts[:1]):
   if shape=='square':dx,dy=[(-.35,-.35),(.35,.35),(.35,-.35),(-.35,-.35)][i]
   else:dx,dy=[(-.35,-.35),(.35,-.25),(-.35,.35)][i]
   t+=mark(p,'ABCD'[i],dx,dy)
  panels.append(dict(cy=cy,complete=complete,points=pts))
 if cor:t+=label(0,-4.2,r'Mêmes déplacements\\Angles contrôlés',G,11)
 SPECS[CURRENT]=dict(kind='grid',cor=cor,shape=shape,raw=raw,panels=panels)
 return t

def candidates(cor=False):
 cases=[([(0,0),(3,0),(3,3),(0,3)],'A',r'4 côtés égaux\\4 angles droits'),([(0,0),(3,0),(4.5,3*math.sqrt(3)/2),(1.5,3*math.sqrt(3)/2)],'B',r'4 côtés égaux\\Angles non droits')]
 t='';rows=[]
 for k,(raw,name,caption) in enumerate(cases):
  cy=-6.5*k;pts=transform(raw,0,cy);top=max(y for x,y in pts);bottom=min(y for x,y in pts)
  t+=label(0,top+.8,'Exemple '+name,B,12)
  t+=r'\draw[otNavy,line width=.9pt] '+'--'.join(coord(p) for p in pts)+r'--cycle;'
  if cor:
   for i in rights(pts):t+=rightcode(pts,i)
   t+=label(0,bottom-1,caption,G,11)
  rows.append(dict(points=pts,raw=raw,right=rights(pts)))
 SPECS[CURRENT]=dict(kind='candidates',cor=cor,rows=rows)
 return t

add('c_quadrillage',gridcopy,'square',True)
add('c_rectangle',construction,5,3,True)
add('c_partage',construction,3,3,True,'point',False,True)
add('c_assemblage',construction,6,2,True,'point',False,False,True)
add('f_rectangle',construction,5,3,True)
for k in range(1,11):
 for cor,suffix in [(False,'en'),(True,'cor')]:
  name=f'ex{k}_{suffix}'
  if k==1:add(name,gridcopy,'square',cor)
  elif k==2:add(name,construction,5,3,cor)
  elif k==3:add(name,construction,4,2,cor,'two')
  elif k==4:add(name,construction,4,3,cor,'point',True)
  elif k==5:add(name,construction,3,3,cor,'point',False,True)
  elif k==6:add(name,gridcopy,'triangle',cor)
  elif k==7:add(name,construction,6,2,cor,'point',False,False,True)
  elif k==8:add(name,candidates,cor)
  elif k==9:add(name,construction,5,2,cor)
  elif k==10:add(name,construction,4,4,cor,'two')
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
compiler=(D.parent/'396_alignements-milieux-et-cercles/396_compiler.py').read_text(encoding='utf-8').replace('396','397')
compiler=compiler.replace("'397':['c_aligner','c_milieu','c_cercle','c_disque']","'398':['c_quadrillage','c_rectangle','c_partage','c_assemblage']").replace("'335':['f_milieu']","'336':['f_rectangle']")
a=compiler.index(' descriptions=');b=compiler.index(" plan['alt']",a)
compiler=compiler[:a]+" descriptions={k:'Modèle ou construction à réaliser avec les instruments ; positions des sommets, longueurs et angles calculés.' for k in ['construction','grid','candidates']}\n"+compiler[b:]
compiler=compiler.replace("plan['alt']['ex9_en']='Tracé de Noé autour du point O, à contrôler avec les conditions indiquées dans l’énoncé.'\n",'')
compiler=compiler.replace('5191,5192,5193,5194,5195,5196,5197,5198,5199','5200,5201,5202,5203,5204,5205,5206,5207,5208')
(D/'397_compiler.py').write_text(compiler,encoding='utf-8')
qa=(D.parent/'396_alignements-milieux-et-cercles/396_qa.py').read_text(encoding='utf-8').replace('396','397').replace('mobile-c397-','mobile-c398-').replace('mobile-f335-','mobile-f336-')
(D/'397_qa.py').write_text(qa,encoding='utf-8')
capture=(D.parent/'396_alignements-milieux-et-cercles/396_capturer.mjs').read_text(encoding='utf-8')
(D/'397_capturer.mjs').write_text(capture,encoding='utf-8')
print('25 figures préparées.')
