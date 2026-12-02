"""Contours, cotes extérieures, reports au compas et tracés sur quadrillage."""
from pathlib import Path
import json,math as M
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=17):
 return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):
 return rf'\draw[{c},line width=.9pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def val(a,u='cm'):return f'{a} '+u
def formula(s):return '$'+s+'$'
def rectangle(a,b,corr,title,unit='cm',square=False,gate=None,forgot=False,width=6.3):
 # Les longueurs géométriques sont proportionnelles aux mesures données.
 scale=width/a;w=width;h=b*scale;c=G if corr else B
 L=[n(w/2,h+2.1,title,B,16)]
 if gate is None:
  edges=[(0,0,w,0),(w,0,w,h),(w,h,0,h),(0,h,0,0)]
  for j,(x,y,xx,yy) in enumerate(edges):
   opt='line width=1.9pt' if forgot and not corr and j in (1,2) else ''
   if forgot and not corr and j in (0,3):opt='dashed'
   L += [line(x,y,xx,yy,c,opt)]
 else:
  gap=gate*scale;left=(w-gap)/2;right=(w+gap)/2
  L += [line(0,0,left,0,c),line(right,0,w,0,c),line(left,0,right,0,B,'dashed'),line(w,0,w,h,c),line(w,h,0,h,c),line(0,h,0,0,c),n(w/2,-.85,val(gate,unit),B,17)]
 # Petits angles droits sans texte sur les traits.
 e=.18
 L += [line(e,0,e,e,c),line(e,e,0,e,c),line(w-e,h,w-e,h-e,c),line(w-e,h-e,w,h-e,c)]
 L += [n(w/2,h+.7,val(a,unit),B,19)]
 if not square:L += [n(w+.85,h/2,val(b,unit),B,19)]
 if corr:
  L += [n(-.85,h/2,val(b,unit),G,19)]
  if gate is None:L += [n(w/2,-.8,val(a,unit),G,19)]
  if square:L += [n(w+.85,h/2,val(a,unit),G,19)]
  if gate is None:
   L += [n(w/2,-2.3,'Périmètre : '+val(2*(a+b),unit),G,21)]
  else:
   L += [n(w/2,-2.7,'Contour : '+val(2*(a+b),unit),G,21),n(w/2,-4.4,'Clôture : '+val(2*(a+b)-gate,unit),G,21)]
 return pic(L)
def triangle(corr):
 # AB = 6, BC = 5 et CA = 4.
 C=(2.25,M.sqrt(16-2.25**2));points=[(0,0),(6,0),C]
 L=[n(3,C[1]+2,'Le contour d’un triangle',B,17)]
 col=G if corr else B
 for (x,y),(xx,yy),label in zip(points,points[1:]+points[:1],[6,5,4]):
  L += [line(x,y,xx,yy,col)]
  # Points parcourus dans le sens direct ; normale extérieure à droite.
  dx=xx-x;dy=yy-y;norm=M.hypot(dx,dy)
  L += [n((x+xx)/2+.85*dy/norm,(y+yy)/2-.85*dx/norm,val(label),B,19)]
 if corr:L += [n(3,-2.4,'Un tour : 15 cm',G,21),n(3,-4.1,'Deux tours : 30 cm',G,21)]
 return pic(L)
def mixed(corr,a=8,b=25):
 # Géométrie calculée dans une seule unité : le millimètre.
 w=4.9;h=w*b/(a*10);c=G if corr else B;total=2*(a*10+b)
 L=[n(w/2,h+2,'Des côtés dans deux unités',B,17)]
 for x,y,xx,yy in [(0,0,w,0),(w,0,w,h),(w,h,0,h),(0,h,0,0)]:L += [line(x,y,xx,yy,c)]
 L += [n(w/2,h+.7,val(a),B,18),n(w+1.15,h/2,val(b,'mm'),B,17)]
 if corr:
  L += [n(w/2,-.8,val(a*10,'mm'),G,18),n(-1.15,h/2,val(b,'mm'),G,17),n(w/2,-2.5,formula(f'{a*10}+{b}+{a*10}+{b}={total}')+' mm',G,18),n(w/2,-4.1,'Périmètre : '+val(total//10),G,21)]
 return pic(L)
def two_contours(corr):
 # Échelle commune 0.5 cm de dessin par cm de longueur, figures non superposées.
 L=[n(3.5,6,'Deux formes à comparer',B,17)]
 for x0,a,b,name in [(0,6,4,'Rectangle'),(4.4,5,5,'Carré')]:
  s=.5;w=a*s;h=b*s;c=G if corr else B
  L += [n(x0+w/2,h+1.3,name,B,16)]
  for x,y,xx,yy in [(x0,0,x0+w,0),(x0+w,0,x0+w,h),(x0+w,h,x0,h),(x0,h,x0,0)]:L += [line(x,y,xx,yy,c)]
  L += [n(x0+w/2,h+.5,val(a),B,17)]
  if name=='Rectangle':L += [n(x0-.8,h/2,val(b),B,17)]
  if corr:L += [n(x0+w/2,-1.8,'20 cm',G,21)]
 if corr:L += [n(4.1,-3.8,'Les périmètres sont égaux.',G,18)]
 return pic(L)
def grid(x,y,cols,rows,s=.55):
 L=[]
 for k in range(cols+1):L += [line(x+s*k,y,x+s*k,y+s*rows,B+'!25')]
 for j in range(rows+1):L += [line(x,y+s*j,x+s*cols,y+s*j,B+'!25')]
 return L
def compass(corr):
 s=.55;L=[n(3.3,4.1,'Comparer les contours au compas',B,16)]
 L += grid(0,0,4,3,s)+grid(4.4,0,3,3,s)
 for pts in [[(0,0),(4*s,0),(0,3*s)],[(4.4,0),(4.4+3*s,0),(4.4+3*s,3*s),(4.4,3*s)]]:
  for (x,y),(xx,yy) in zip(pts,pts[1:]+pts[:1]):L += [line(x,y,xx,yy,B,'line width=1.6pt')]
 L += [n(1.1,2.65,'A',B,18),n(5.2,2.65,'B',B,18),n(3.3,-1.35,'Sur la feuille : un carreau de 1 cm',B,16)]
 for j,steps in enumerate([[4,5,3],[3,3,3,3]]):
  y=-3.5-3*j
  L += [line(0,y,7.2,y,B,'->'),n(-.65,y,'A' if j==0 else 'B',B,18),n(0,y-.7,'O',B,16)]
  if corr:
   x=0
   for length in steps:
    r=length*s;end=x+r
    L += [line(x,y,end,y,G,'line width=1.8pt'),line(end,y-.14,end,y+.14,G)]
    # Arc de centre au report précédent, passant par l’extrémité du côté.
    startx=x+r*M.cos(M.radians(-18));starty=y+r*M.sin(M.radians(-18))
    L += [rf'\draw[{G},dashed,line width=.7pt] ({startx:.6f},{starty:.6f}) arc[start angle=-18,end angle=18,radius={r:.6f}];']
    x=end
   L += [rf'\fill[{G}] ({x:.6f},{y:.6f}) circle (.06);']
 if corr:L += [n(3.3,-8.7,'Les deux arrivées sont alignées.',G,17),n(3.3,-10.2,'Les périmètres sont égaux.',G,18)]
 return pic(L)
def constructions(corr):
 s=.8;L=[n(3.2,7.4,'Deux contours à construire sur papier',B,16),n(3.2,6.3,'Un carreau représente 1 cm',B,16)]
 for j in range(2):
  y=-9*j;L += grid(0,y,8,6,s)
  caption='Carré' if j==0 else 'Rectangle différent du carré'
  if corr:caption='Carré : côtés de 4 cm' if j==0 else 'Exemple : côtés de 5 cm et 3 cm'
  L += [n(3.2,y+5.5,caption,G if corr else B,16)]
  if corr:
   a,b=(4,4) if j==0 else (5,3);x0=s;y0=y+s
   for x,yy,xx,y2 in [(x0,y0,x0+a*s,y0),(x0+a*s,y0,x0+a*s,y0+b*s),(x0+a*s,y0+b*s,x0,y0+b*s),(x0,y0+b*s,x0,y0)]:
    L += [line(x,yy,xx,y2,G,'line width=1.8pt')]
   L += [n(3.2,y-1.3,'Périmètre : 16 cm',G,20)]
 return pic(L)
FIGURES={
 'cours_contour_enonce':rectangle(4,2,False,'Le tour complet d’un rectangle'),
 'cours_contour_corrige':rectangle(4,2,True,'Le tour complet d’un rectangle'),
 'cours_carre':rectangle(5,5,True,'Quatre côtés de même longueur',square=True,width=4.5),
 'cours_compas':compass(True),
 'cours_unites':mixed(True,5,20),
 'fiche_contour':rectangle(4,2,True,'Suivre tous les côtés une fois'),
}
CASES={
4824:('Faire le tour du rectangle',lambda c:rectangle(6,3,c,'Faire le tour du rectangle')),
4825:('Parcourir un triangle',triangle),
4826:('Compter quatre côtés égaux',lambda c:rectangle(7,7,c,'Quatre côtés égaux',square=True,width=4.5)),
4827:('Comparer les reports au compas',compass),
4828:('Réunir des côtés dans la même unité',mixed),
4829:('Comparer deux formes',two_contours),
4830:('Clôturer avec une ouverture',lambda c:rectangle(12,8,c,'Le jardin et le passage',unit='m',gate=2)),
4831:('Construire deux contours de 16 cm',constructions),
4832:('Corriger un tour incomplet',lambda c:rectangle(5,2,c,'Deux côtés ne font pas tout le tour',forgot=True)),
}
for i,(title,fn) in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(c)
M={'cours':{'358':{}},'fiches':{'296':{}},'exercices':{}}
alts=['Un rectangle avec deux côtés voisins connus, pour identifier tout le contour.','Les quatre côtés du rectangle sont comptés et le périmètre de 12 cm est écrit en vert.','Quatre côtés égaux de 5 cm donnent un périmètre de 20 cm, en vert.','Les côtés d’un triangle et d’un carré sont reportés au compas ; les arrivées sont alignées en vert.','Un rectangle a deux côtés de 5 cm et deux de 20 mm ; échanges et périmètre complétés en vert.']
for j,name in enumerate(list(FIGURES)[:5],1):M['cours']['358'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['296']['1']={'fichier':'fiche_contour.png','alt':'Un rectangle de 4 cm sur 2 cm ; les quatre côtés et le périmètre de 12 cm complétés en vert.'}
for i,(title,fn) in CASES.items():
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : données ou support de construction, résultat à chercher.' if j==1 else ' : côtés, reports, construction ou résultat complétés en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
_M_corresp=M
import math as M
def pair(r1,r2,title,foot,s=.5,names=('Rectangle','Carré'),gap=1.9):
 wmax=max(r1[0],r2[0])*s;cx=wmax/2
 L=[n(cx,1.2,title,B,17)];y=0
 for (a,b),name in zip([r1,r2],names):
  w=a*s;h=b*s;x0=(wmax-w)/2;top=y-1.6;bot=top-h
  L += [n(cx,y-.35,name,B,16),n(cx,top+.45,val(a),B,17)]
  for x,yy,xx,y2 in [(x0,bot,x0+w,bot),(x0+w,bot,x0+w,top),(x0+w,top,x0,top),(x0,top,x0,bot)]:L += [line(x,yy,xx,y2,G)]
  if a!=b:L += [n(x0-.8,(top+bot)/2,val(b),B,17)]
  L += [n(cx,bot-.75,'Périmètre : '+val(2*(a+b)),G,18)]
  y=bot-1.9
 L += [n(cx,y-.2,foot,G,18)]
 return pic(L)
def tri_eq(side,title):
 pts=[(0,0),(5,0),(2.5,5*M.sqrt(3)/2)]
 L=[n(2.5,pts[2][1]+1.6,title,B,17)]
 for (x,y),(xx,yy) in zip(pts,pts[1:]+pts[:1]):
  L += [line(x,y,xx,yy,G)]
  dx=xx-x;dy=yy-y;norm=M.hypot(dx,dy)
  L += [n((x+xx)/2+.85*dy/norm,(y+yy)/2-.85*dx/norm,val(side),B,19)]
 L += [n(2.5,-2.4,'Un tour : '+val(3*side),G,21)]
 return pic(L)
FIGURES['cours_triangle'] = triangle(True)
FIGURES['cours_rectangle2'] = rectangle(7,3,True,'Un autre rectangle')
FIGURES['cours_cloture'] = rectangle(10,6,True,'Un enclos avec une porte',unit='m',gate=1)
FIGURES['cours_meme_perimetre'] = pair((7,1),(4,4),'Deux formes, un même périmètre','Même périmètre, formes différentes',s=.45)
FIGURES['cours_carre3'] = rectangle(3,3,True,'Un carré de 3 cm',square=True,width=3.6)
FIGURES['fiche_carre'] = rectangle(6,6,True,'Un carré de 6 cm',square=True,width=4.5)
FIGURES['fiche_cloture'] = rectangle(9,5,True,'Clôturer un potager',unit='m',gate=2)
FIGURES['fiche_unites'] = mixed(True,7,30)
FIGURES['ex4824_q4_corrige'] = rectangle(8,3,True,'Un rectangle plus long')
FIGURES['ex4825_q4_corrige'] = tri_eq(5,'Trois côtés de 5 cm')
FIGURES['ex4826_q4_corrige'] = rectangle(9,9,True,'Un carré de 9 cm',square=True,width=4.5)
FIGURES['ex4827_q4_corrige'] = pair((5,1),(3,3),'Le rectangle C et le carré B','Les périmètres sont égaux.',s=.6,names=('Rectangle C','Carré B'))
FIGURES['ex4828_q4_corrige'] = mixed(True,6,15)
FIGURES['ex4829_q4_corrige'] = pair((8,2),(5,5),'Un rectangle plus allongé','Les périmètres sont égaux.',s=.4)
FIGURES['ex4830_q4_corrige'] = rectangle(12,8,True,'Une ouverture plus large',unit='m',gate=3)
FIGURES['ex4831_q4_corrige'] = rectangle(6,2,True,'Un autre rectangle de 16 cm')
FIGURES['ex4832_q4_corrige'] = rectangle(6,4,True,'Quatre côtés, pas trois')
M=_M_corresp


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
