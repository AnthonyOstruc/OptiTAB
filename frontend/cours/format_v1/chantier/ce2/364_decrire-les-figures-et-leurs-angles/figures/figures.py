"""Polygones, angles et cercle : propriétés exactes et codages verts."""
from pathlib import Path
from math import hypot,sin,cos,pi,atan2
import json
B='otNavy';G='otGreenDark';CURRENT='';POLYS={};ANGLES={};CIRCLES={}
def n(x,y,t,c=B,size=18):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.9pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def unit(p):l=hypot(*p);return p[0]/l,p[1]/l
def right_mark(p,a,b,c=G,r=.27):
 u=unit((a[0]-p[0],a[1]-p[1]));v=unit((b[0]-p[0],b[1]-p[1]))
 x=(p[0]+r*u[0],p[1]+r*u[1]);z=(p[0]+r*v[0],p[1]+r*v[1]);y=(x[0]+r*v[0],x[1]+r*v[1])
 return [line(*x,*y,c),line(*y,*z,c)]
def hatch(a,b,count):
 d=unit((b[0]-a[0],b[1]-a[1]));per=(-d[1],d[0]);mid=((a[0]+b[0])/2,(a[1]+b[1])/2);L=[]
 for j in range(count):
  t=(j-(count-1)/2)*.16;x=mid[0]+t*d[0];y=mid[1]+t*d[1]
  L += [line(x-.14*per[0],y-.14*per[1],x+.14*per[0],y+.14*per[1],G)]
 return L
def poly(points,kind,marks=False,labels=None,numbers=False):
 L=[rf'\draw[{B},line width=.9pt] '+'--'.join(f'({x:.6f},{y:.6f})' for x,y in points)+'--cycle;']
 rights=[];hatches={}
 if marks:
  for j,p in enumerate(points):
   a=points[j-1];b=points[(j+1)%len(points)]
   dot=(a[0]-p[0])*(b[0]-p[0])+(a[1]-p[1])*(b[1]-p[1])
   if abs(dot)<.000001:rights.append(j);L+=right_mark(p,a,b)
  if kind in ['square','rhombus','rectangle','quad_nonrect']:
   for j,p in enumerate(points):
    count=1 if kind in ['square','rhombus'] else 1+j%2
    hatches[j]=count;L+=hatch(p,points[(j+1)%len(points)],count)
 cx=sum(p[0] for p in points)/len(points);cy=sum(p[1] for p in points)/len(points)
 if labels or numbers:
  for j,p in enumerate(points):
   dx,dy=unit((p[0]-cx,p[1]-cy))
   text=labels[j] if labels else str(j+1)
   L += [n(p[0]+.6*dx,p[1]+.6*dy,text,G if numbers else B,18)]
 POLYS.setdefault(CURRENT,[]).append(dict(points=points,kind=kind,rights=rights,hatches=hatches,labels=labels,numbers=numbers))
 return L
def shifted(points,cx,cy,s=1):return [(cx+s*x,cy+s*y) for x,y in points]
SQUARE=[(-2,0),(0,-2),(2,0),(0,2)]
RECT=[(-3,-1.5),(3,-1.5),(3,1.5),(-3,1.5)]
RHOMBUS=[(-2.5,0),(0,-1.5),(2.5,0),(0,1.5)]
def quadrilaterals(c):
 L=[]
 for j,(letter,kind,pts,word) in enumerate([('A','square',SQUARE,'Carré'),('B','rectangle',RECT,'Rectangle'),('C','rhombus',RHOMBUS,'Losange')]):
  y=-9*j
  L += [n(3.5,y+3.4,letter,B,21)]+poly(shifted(pts,3.5,y),kind,c)
  if c:L += [n(3.5,y-3.4,word,G,22)]
 return pic(L)
def polygons(c,course=False):
 data=[('P',5,'Pentagone'),('H',6,'Hexagone')]
 if course:data=[('T',3,'Triangle')]+data
 L=[]
 for j,(letter,count,word) in enumerate(data):
  y=-11*j;pts=[(3.5+2*cos(pi/2+2*pi*k/count),y+2*sin(pi/2+2*pi*k/count)) for k in range(count)]
  L += [n(3.5,y+3.8,letter,B,21)]+poly(pts,{3:'triangle',5:'pentagon',6:'hexagon'}[count],numbers=c)
  if c:L += [n(3.5,y-3.5,word,G,21),n(3.5,y-5,f'{count} côtés et {count} sommets',G,17)]
 return pic(L)
def angles(c):
 L=[]
 for j,(letter,base,opening,word) in enumerate([('A',-20,45,'Angle aigu'),('B',30,90,'Angle droit'),('C',-15,120,'Angle obtus')]):
  cy=-9*j
  a=(3*cos(base*pi/180),3*sin(base*pi/180));b=(2.8*cos((base+opening)*pi/180),2.8*sin((base+opening)*pi/180))
  xs=[0,a[0],b[0]];ys=[0,a[1],b[1]];p=(3.5-(min(xs)+max(xs))/2,cy-(min(ys)+max(ys))/2)
  aa=(p[0]+a[0],p[1]+a[1]);bb=(p[0]+b[0],p[1]+b[1])
  L += [n(3.5,cy+3.6,letter,B,21),line(*p,*aa),line(*p,*bb)]
  if c:
   if opening==90:L+=right_mark(p,aa,bb)
   else:
    start=(p[0]+.45*cos(base*pi/180),p[1]+.45*sin(base*pi/180))
    L += [rf'\draw[{G},line width=.9pt] ({start[0]:.6f},{start[1]:.6f}) arc[start angle={base},end angle={base+opening},radius=.45];']
   L += [n(3.5,cy-3.2,word,G,21)]
  ANGLES.setdefault(CURRENT,[]).append(dict(p=p,a=aa,b=bb,opening=opening,corr=c,word=word,base=base,cy=cy))
 return pic(L)
def triangle(c):
 A=(1.5,0);Bpt=(5.5,0);C=(1.5,3)
 L=[n(3.5,5.4,'Triangle à construire',B,18)]
 if c:
  L += poly([A,Bpt,C],'right_triangle',marks=True,labels=['A','B','C'])
  # Côtés déjà donné et construits différenciés.
  L += [line(*A,*C,G),line(*C,*Bpt,G),n(.2,1.5,'3 cm',G,20),n(3.5,-2.4,'Rectangle en A',G,21)]
 else:L += [line(*A,*Bpt),n(1.05,-.45,'A',B,18),n(5.95,-.45,'B',B,18)]
 L += [n(3.5,-.9,'4 cm',B,20)]
 return pic(L)
def family(c):
 pts=shifted([(-1.5,-1.5),(1.5,-1.5),(1.5,1.5),(-1.5,1.5)],3.5,4.5)
 L=[n(3.5,7.4,'Un carré',B,21)]+poly(pts,'square',c)
 if c:
  for x,text,word in [(1.5,'4 angles droits','Rectangle'),(5.6,'4 côtés égaux','Losange')]:
   L += [line(3.5,2.8,x,1.6,G,'->'),rect(x-1.65,0,3.3,1.35,G),n(x,.675,text,G,16),n(x,-1.4,word,G,21)]
 return pic(L)
def diagonals(c):
 pts=[(.8,0),(6.2,0),(6.2,3),(.8,3)]
 L=[n(3.5,5,'Relier les sommets opposés',B,17)]+poly(pts,'rectangle',labels=list('ABCD'))
 if c:L += [line(*pts[0],*pts[2],G),line(*pts[1],*pts[3],G),n(3.5,-2,'Deux diagonales : [AC] et [BD]',G,18)]
 return pic(L)
def counterexample(c):
 if not c:
  L=[n(3.5,2.4,'Quatre longueurs données',B,18)]
  for j,(letters,length) in enumerate([('AB',6),('BC',4),('CD',6),('DA',4)]):
   y=-3*j;L += [n(.2,y,letters,B,19),line(1.6,y,1.6+.8*length,y),n(1.6+.4*length,y+.85,str(length)+' cm',B,20)]
  return pic(L)
 L=[]
 data=[('Rectangle R',[(-3,-2),(3,-2),(3,2),(-3,2)],'rectangle','Quatre angles droits : rectangle.'),
       ('Figure Q',[(-4.2,-1.6),(1.8,-1.6),(4.2,1.6),(-1.8,1.6)],'quad_nonrect','Un angle aigu : pas un rectangle.')]
 for j,(title,base,kind,caption) in enumerate(data):
  cy=-11*j;pts=shifted(base,3.5,cy,.7)
  L += [n(3.5,cy+4,title,B,18)]+poly(pts,kind,True)
  for k,a in enumerate(pts):
   b=pts[(k+1)%4];dx,dy=unit((b[0]-a[0],b[1]-a[1]));x=(a[0]+b[0])/2+1.3*dy;y=(a[1]+b[1])/2-1.3*dx
   L += [n(x,y,('6' if k%2==0 else '4')+' cm',B,18)]
  if kind=='quad_nonrect':
   p=pts[0];ang=atan2(pts[3][1]-p[1],pts[3][0]-p[0])*180/pi
   L += [rf'\draw[{G},line width=.9pt] ({p[0]+.4:.6f},{p[1]:.6f}) arc[start angle=0,end angle={ang:.6f},radius=.4];']
  L += [n(3.5,cy-3.5,caption,G,17)]
 return pic(L)
def round_figures(c):
 L=[]
 for j,filled in enumerate([False,True]):
  cx=3.5;cy=-12*j;r=2.2
  title=('Cercle' if not filled else 'Disque') if c else 'Figure '+str(j+1)
  L += [n(cx,cy+4,title,G if c else B,21),rf'\draw[{B},fill={G+"!12" if c and filled else B+"!10" if filled else "white"},line width=.9pt] ({cx:.6f},{cy:.6f}) circle ({r});']
  if not filled:
   L += [line(cx,cy,cx+r,cy),rf'\fill[{B}] ({cx:.6f},{cy:.6f}) circle (.055);',n(cx+.25,cy+.45,'O',B,18),n(cx+r+.5,cy,'A',B,18)]
   if c:L += [line(cx-r,cy,cx+r,cy,G),n(cx-r-.5,cy,'B',G,18),n(cx,cy-3.6,'Centre O ; rayon [OA]',G,17),n(cx,cy-5,'Diamètre [AB]',G,19)]
  elif c:L += [n(cx,cy-3.6,'Contour et intérieur',G,18)]
  CIRCLES.setdefault(CURRENT,[]).append(dict(cx=cx,cy=cy,r=r,filled=filled,corr=c))
 return pic(L)
def turned(c):
 L=[n(3.5,4.3,'Le carré tourné de Noé',B,18)]
 # Quadrillage léger, sans modifier les longueurs ni les angles.
 L += [r'\draw[otRule,step=1,line width=.35pt] (.5,-3) grid (6.5,3);']
 L+=poly(shifted(SQUARE,3.5,0),'square',c)
 if c:L += [n(3.5,-4.5,'4 côtés égaux ; 4 angles droits',G,18),n(3.5,-6.1,'Carré, rectangle et losange',G,19)]
 return pic(L)
FIGURES={}
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('cours_polygones',lambda:polygons(True,True))
add('cours_angles',lambda:angles(True))
add('cours_quadrilateres',lambda:quadrilaterals(True))
add('cours_triangle',lambda:triangle(True))
add('cours_diagonales',lambda:diagonals(True))
add('cours_cercle_disque',lambda:round_figures(True))
add('fiche_figures',lambda:quadrilaterals(True))
CASES={4887:quadrilaterals,4888:polygons,4889:angles,4890:triangle,4891:family,4892:diagonals,4893:counterexample,4894:round_figures,4895:turned}
for i,fn in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:add(f'ex{i}_{suffix}',lambda fn=fn,c=c:fn(c))
M={'cours':{'365':{}},'fiches':{'303':{}},'exercices':{}}
alts=['Triangle, pentagone et hexagone : sommets et dénombrements complétés en vert.','Trois ouvertures différentes : angle aigu, angle droit codé et angle obtus.','Carré tourné, rectangle non carré et losange non carré avec codages des propriétés en vert.','Triangle rectangle en A ; les côtés de l’angle droit portent quatre centimètres et trois centimètres.','Rectangle ABCD avec deux diagonales vertes reliant A à C et B à D.','Contour d’un cercle de centre O, rayon OA et diamètre AB, puis disque avec sa surface colorée.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['365'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['303']['1']={'fichier':'fiche_figures.png','alt':alts[2]}
titles=['Reconnaître les quadrilatères','Compter les côtés et les sommets','Comparer les ouvertures','Construire un triangle rectangle','Justifier les familles du carré','Relier les sommets opposés','Vérifier les propriétés utiles','Distinguer contour et surface','Vérifier le carré tourné']
for i,title in zip(range(4887,4896),titles):
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : données et figures à observer ; propriétés ou tracés à chercher.' if j==1 else ' : codages, propriétés ou tracés complétés en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
SQ2=[(-2,-2),(2,-2),(2,2),(-2,2)]
def coded(title,pts,kind,lines_,labels=None):
 L=[n(3.5,3.8,title,B,18)]+poly(shifted(pts,3.5,0),kind,True,labels)
 for j,t in enumerate(lines_):L += [n(3.5,-3.4-1.5*j,t,G,18)]
 return pic(L)
def with_diagonals(title,pts,kind,labels,caption):
 P=shifted(pts,3.5,0)
 L=[n(3.5,3.8,title,B,18)]+poly(P,kind,False,labels)+[line(*P[0],*P[2],G),line(*P[1],*P[3],G),n(3.5,-3.4,caption,G,18)]
 return pic(L)
def numbered(title,count,word):
 pts=[(3.5+2.2*cos(pi/2+2*pi*k/count+pi/count),2.2*sin(pi/2+2*pi*k/count+pi/count)) for k in range(count)]
 return pic([n(3.5,3.8,title,B,18)]+poly(pts,'polygone',numbers=True)+[n(3.5,-3.5,word,G,21),n(3.5,-5,f'{count} côtés et {count} sommets',G,17)])
def right_angle_alone(title,base):
 p=(3.5-1,0-1);a=(p[0]+3*cos(base*pi/180),p[1]+3*sin(base*pi/180));b=(p[0]+2.8*cos((base+90)*pi/180),p[1]+2.8*sin((base+90)*pi/180))
 return pic([n(3.5,3.8,title,B,18),line(*p,*a),line(*p,*b)]+right_mark(p,a,b)+[n(3.5,-3.4,'Angle droit',G,21)])
def triangle2():
 Dp=(1,0);E=(6,0);Fp=(1,2)
 L=[n(3.5,4,'Le triangle DEF',B,18)]+poly([Dp,E,Fp],'triangle_rect',True,['D','E','F'])
 L += [n(3.5,-.9,'5 cm',B,19),n(.1,1,'2 cm',G,19),n(3.5,-2.6,'Rectangle en D',G,20)]
 return pic(L)
def circle2():
 cx,cy,r=3.5,0,2.4
 L=[n(3.5,3.8,'Un cercle de rayon 3 cm',B,18),rf'\draw[{B},line width=.9pt] ({cx:.6f},{cy:.6f}) circle ({r});',rf'\fill[{B}] ({cx:.6f},{cy:.6f}) circle (.055);']
 L += [line(cx-r,cy,cx+r,cy,G),n(cx,cy+.45,'O',B,18),n(cx+r+.5,cy,'A',B,18),n(cx-r-.5,cy,'B',G,18),n(cx+1.2,cy-.5,'3 cm',B,16),n(cx,-3.4,'Diamètre [AB] : 6 cm',G,19)]
 return pic(L)
RH2=[(-1.25*cos(pi/6)*2+0, -2.5*sin(pi/6)), (1.5*sin(pi/6)*1, -1.5*cos(pi/6)), (2.5*cos(pi/6), 2.5*sin(pi/6)), (-1.5*sin(pi/6), 1.5*cos(pi/6))]
RH2=[(x,y) for x,y in [(-2.5*cos(pi/6),-2.5*sin(pi/6)),(1.5*sin(pi/6),-1.5*cos(pi/6)),(2.5*cos(pi/6),2.5*sin(pi/6)),(-1.5*sin(pi/6),1.5*cos(pi/6))]]
add('cours_carre_code',lambda:coded('Un carré codé',SQ2,'square',['Quatre côtés égaux','Quatre angles droits']))
add('cours_rectangle_code',lambda:coded('Un rectangle codé',RECT,'rectangle',['Côtés opposés égaux','Quatre angles droits']))
add('cours_losange_code',lambda:coded('Un losange codé',RHOMBUS,'rhombus',['Quatre côtés égaux','Aucun angle droit']))
add('cours_quadrilatere',lambda:numbered('Un quadrilatère',4,'Quadrilatère'))
add('cours_diag_carre',lambda:with_diagonals('Les diagonales d’un carré',SQ2,'square',list('ABCD'),'Diagonales [AC] et [BD]'))
add('fiche_angles',lambda:angles(True))
add('fiche_cercle',lambda:round_figures(True))
add('fiche_codes',lambda:coded('Lire les codages',RECT,'rectangle',['Même codage : même longueur','Petit carré : angle droit']))
add('ex4887_q4_corrige',lambda:coded('La figure D',SQ2,'square',['Carré']))
add('ex4888_q4_corrige',lambda:numbered('Le polygone O',8,'Octogone'))
add('ex4889_q4_corrige',lambda:right_angle_alone('L’angle D',60))
add('ex4890_q4_corrige',triangle2)
add('ex4891_q4_corrige',lambda:coded('Un rectangle',RECT,'rectangle',['Quatre angles droits','Côtés pas tous égaux : pas un carré']))
add('ex4892_q4_corrige',lambda:with_diagonals('Le carré EFGH',SQ2,'square',list('EFGH'),'Diagonales [EG] et [FH]'))
add('ex4893_q4_corrige',lambda:coded('Quatre côtés de 5 cm',RHOMBUS,'rhombus',['Quatre côtés égaux, aucun angle droit','Losange, pas un rectangle']))
add('ex4894_q4_corrige',circle2)
add('ex4895_q4_corrige',lambda:coded('Le losange tourné',RH2,'rhombus',['Toujours quatre côtés égaux','Toujours un losange']))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
