from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''
import math
def xy(p):return f'({p[0]:.6f},{p[1]:.6f})'
def named(p,name,dx=0,dy=-.5):return point(*p)+label(p[0]+dx,p[1]+dy,name,B,11)
def alignment(cor=False,construct=False):
 pts={'A':(0,0),'B':(2,.4),'C':(6,1.2),'D':(4,2.3)}
 t=label(3,3.2,'Points à placer' if construct and not cor else 'Contrôler les points',B,12)
 visible=['A'] if construct and not cor else ['A','B','C']+(['D'] if cor else [])
 if cor:t+=rf'\draw[otGreenDark,line width=.9pt] (-.4,-.08)--(6.4,1.28);'
 for name in visible:t+=named(pts[name],name)
 if cor:t+=label(3,-1.5,r'A, B, C alignés\\D en dehors du trait',G,11)
 else:t+=label(3,-1.5,'Comparer les positions',B,11)
 SPECS[CURRENT]=dict(kind='alignment',cor=cor,construct=construct,points=pts,visible=visible)
 return t

def middle(length,cor=False,wrong=False):
 W=6.4;m=length/2;t=label(W/2,1.8,'Partager un segment',B,12)
 t+=rf'\draw[otNavy,line width=.9pt] (0,0)--({W},0);'
 t+=named((0,0),'A')+named((W,0),'B')
 if cor:
  t+=named((W/2,0),'M')
  for x in [W/4,3*W/4]:t+=label(x,.7,f'{m:g} cm',G,11)
 t+=label(W/2,-1.25,f'AB : {length} cm',B,11)
 if cor:t+=label(W/2,-2.05,'Deux parties égales',G,11)
 if wrong and cor:
  y=-4.4;x=W*4/length
  t+=rf'\draw[otNavy,line width=.9pt] (0,{y})--({W},{y});'
  t+=named((0,y),'A')+named((x,y),'P')+named((W,y),'B')
  t+=label(x/2,y+.7,'4 cm',G,11)+label((x+W)/2,y+.7,f'{length-4} cm',G,11)
  t+=label(W/2,y-1.2,'P n’est pas le milieu',G,11)
 SPECS[CURRENT]=dict(kind='middle',cor=cor,length=length,middle=m,width=W,middle_x=W/2,wrong=wrong,wrong_x=W*4/length)
 return t

def radial(r,a):
 theta=math.radians(a);return r*math.cos(theta),r*math.sin(theta)
def distance_label(p,q,text):
 dx=q[0]-p[0];dy=q[1]-p[1];d=math.hypot(dx,dy)
 return label((p[0]+q[0])/2-.65*dy/d,(p[1]+q[1])/2+.65*dx/d,text,G,10)
def circle(cor=False,construction=False,disk=False,numeric=True):
 r=3;O=(0,0);A=(3,0);points={'O':O,'A':A};t=label(0,4,'Construire le contour' if construction and not cor else 'Observer le contour',B,12)
 if not construction or cor:
  if disk and cor:t+=r'\fill[otNavy!5] (0,0) circle (3);'
  t+=r'\draw[otNavy,line width=.9pt] (0,0) circle (3);'
 t+=named(O,'O',.45,-.4)+named(A,'A',.4,-.35)
 if cor:
  for name,angle in [('Q',120),('R',240)]:
   p=radial(r,angle);points[name]=p;offset=radial(.5,angle);t+=named(p,name,dx=offset[0],dy=offset[1])
  for name in ['A','Q','R']:
   q=points[name];t+=rf'\draw[otGreenDark,dashed] {xy(O)}--{xy(q)};'
   if not disk and numeric:t+=distance_label(O,q,'3 cm')
  t+=label(0,-4,r'Disque : intérieur et bord' if disk else ('Même distance de O : 3 cm' if numeric else 'Distances à O égales'),G,11)
 elif construction:t+=r'\draw[otNavy,dashed] (0,0)--(3,0);'+label(1.5,.65,'3 cm',B,11)+label(0,-1.8,'Contour à tracer',B,11)
 else:t+=label(0,-4,'Repérer les marques O et A',B,11)
 SPECS[CURRENT]=dict(kind='circle',cor=cor,construction=construction,disk=disk,numeric=numeric,center=O,opening=r,points=points)
 return t

def two_circles(cor=False):
 if not cor:
  t=label(1.5,3.4,'Deux ouvertures à préparer',B,12)+named((0,2),'O',-.4,0)
  for y,length in [(0,2),(-1.8,3)]:
   t+=rf'\draw[otNavy] (0,{y})--({length},{y});\draw[otNavy] (0,{y-.1})--(0,{y+.1});\draw[otNavy] ({length},{y-.1})--({length},{y+.1});'
   t+=label(length/2,y+.65,str(length)+' cm',B,11)
  SPECS[CURRENT]=dict(kind='openings',cor=False,openings=[2,3],center=(0,2))
  return t
 O=(0,0);P=radial(2,135);Q=(3,0)
 t=label(0,4,'Même centre, deux contours',B,12)
 for r in [2,3]:t+=rf'\draw[otNavy,line width=.9pt] (0,0) circle ({r});'
 t+=named(O,'O',-.4,-.35)
 for p,r in [(P,2),(Q,3)]:
  t+=rf'\draw[otGreenDark,dashed] {xy(O)}--{xy(p)};'
  if r==2:t+=distance_label(O,p,'2 cm')
  else:t+=r'\fill[otGreenDark] (2.5,0) circle (.035);\draw[otGreenDark] (2.5,0)--(3.7,.6);'+label(3.9,1.05,'3 cm',G,10)
 t+=label(0,-4,'Les contours ne se touchent pas',G,11)
 SPECS[CURRENT]=dict(kind='two',cor=True,center=O,openings=[2,3],points=[P,Q])
 return t

def slip(cor=False):
 r=3;O=(0,0);samples=[];centers=[]
 t=label(0,4,'Tracé corrigé' if cor else 'Tracé de Noé à contrôler',B,12)
 if cor:t+=r'\draw[otNavy,line width=.9pt] (0,0) circle (3);'
 else:
  for k in range(73):
   a=2*math.pi*k/72;c=(1.4*math.sin(a)**2,0);p=(c[0]+3*math.cos(a),3*math.sin(a));centers.append(c);samples.append(p)
  t+=r'\draw[otNavy,line width=.9pt] '+'--'.join(xy(p) for p in samples)+';'
 t+=named(O,'O',-.35,-.4)
 if cor:t+=label(0,-4,r'Pointe fixe sur O\\Ouverture constante',G,11)
 else:t+=label(0,-4,'Vérifier le geste et le contour',B,11)
 SPECS[CURRENT]=dict(kind='slip',cor=cor,opening=r,center=O,samples=samples,centers=centers)
 return t

def combined(cor=False):
 if not cor:
  t=middle(8,False);SPECS[CURRENT]['combined']=True;return t
 r=4;O=(0,0);A=(-4,0);Bpoint=(4,0)
 t=label(0,5,'Milieu et cercle complétés',B,12)+r'\draw[otNavy,line width=.9pt] (0,0) circle (4);\draw[otNavy] (-4,0)--(4,0);'
 t+=named(A,'A',-.4,-.35)+named(O,'M',0,-.5)+named(Bpoint,'B',.4,-.35)
 t+=label(-2,.65,'4 cm',G,11)+label(2,.65,'4 cm',G,11)+label(0,-5,r'A et B sur le cercle\\AB : 8 cm',G,11)
 SPECS[CURRENT]=dict(kind='combined',cor=True,center=O,opening=r,points={'A':A,'M':O,'B':Bpoint},length=8)
 return r'\begin{scope}[x=.9cm,y=.9cm]'+t+r'\end{scope}'

add('c_aligner',alignment,True)
add('c_milieu',middle,6,True)
add('c_cercle',circle,True)
add('c_disque',circle,True,False,True)
add('f_milieu',middle,6,True)
for k in range(1,11):
 for cor,suffix in [(False,'en'),(True,'cor')]:
  name=f'ex{k}_{suffix}'
  if k==1:add(name,alignment,cor)
  elif k==2:add(name,middle,6,cor)
  elif k==3:add(name,circle,cor,True)
  elif k==4:add(name,circle,cor,False,False,False)
  elif k==5:add(name,alignment,cor,True)
  elif k==6:add(name,circle,cor,False,True,False)
  elif k==7:add(name,middle,10,cor,True)
  elif k==8:add(name,two_circles,cor)
  elif k==9:add(name,slip,cor)
  elif k==10:add(name,combined,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
compiler=(D.parent/'395_formes-et-angles/395_compiler.py').read_text(encoding='utf-8').replace('395','396')
compiler=compiler.replace("'396':['c_angles','c_formes','c_rotation','c_triangle']","'397':['c_aligner','c_milieu','c_cercle','c_disque']").replace("'334':['f_angles']","'335':['f_milieu']")
a=compiler.index(' descriptions=');b=compiler.index(" plan['alt']",a)
compiler=compiler[:a]+" descriptions={k:'Construction géométrique calculée : marques des points, longueurs et distances au centre respectent les données du texte.' for k in ['alignment','middle','circle','openings','two','slip','combined']}\n"+compiler[b:]
compiler=compiler.replace("ids=[5191", "plan['alt']['ex9_en']='Tracé de Noé autour du point O, à contrôler avec les conditions indiquées dans l’énoncé.'\nids=[5191")
compiler=compiler.replace('5182,5183,5184,5185,5186,5187,5188,5189,5190','5191,5192,5193,5194,5195,5196,5197,5198,5199')
compiler=compiler.replace('pool.map(build,F.FIGURES)','pool.map(build,sys.argv[1:] or F.FIGURES)')
(D/'396_compiler.py').write_text(compiler,encoding='utf-8')
qa=(D.parent/'395_formes-et-angles/395_qa.py').read_text(encoding='utf-8').replace('395','396').replace('mobile-c396-','mobile-c397-').replace('mobile-f334-','mobile-f335-')
(D/'396_qa.py').write_text(qa,encoding='utf-8')
capture=(D.parent/'395_formes-et-angles/395_capturer.mjs').read_text(encoding='utf-8')
(D/'396_capturer.mjs').write_text(capture,encoding='utf-8')
print('25 figures préparées.')
