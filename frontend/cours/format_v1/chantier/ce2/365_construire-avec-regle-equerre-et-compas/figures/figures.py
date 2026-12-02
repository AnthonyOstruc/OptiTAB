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

SPECS={}
def dotpoint(x,y,label,c=B,dx=0,dy=-.65):
 return [rf'\fill[{c}] ({x:.6f},{y:.6f}) circle (.055);',n(x+dx,y+dy,label,c,18)]
def record(kind,c,**data):SPECS[CURRENT]=dict(kind=kind,corr=c,**data)
def middle(c):
 A=(.5,0);Bpt=(6.9,0);M=(3.7,0)
 L=[n(3.7,2,'Segment de 8 cm',B,19),line(*A,*Bpt)]+dotpoint(*A,'A')+dotpoint(*Bpt,'B')
 if c:
  L += [line(-.2,0,*A,G),line(*Bpt,7.6,0,G)]+dotpoint(*M,'M',G,0,.7)
  L+=hatch(A,M,1)+hatch(M,Bpt,1)
  L += [n(2.1,-1.8,'4 cm',G,20),n(5.3,-1.8,'4 cm',G,20),n(3.7,-3.3,'M est le milieu de [AB]',G,18)]
 record('middle',c,A=A,B=Bpt,M=M,scale=.8,length=8)
 return pic(L)
def circle(c,diam=False):
 O=(3.5,0);r=2.1;A=(5.6,0);Bpt=(1.4,0) if diam else (3.5,2.1)
 L=[n(3.5,4.4,'Construire un diamètre' if diam else 'Cercle passant par A',B,18)]
 if diam or c:L += [rf'\draw[{B if diam else G},line width=.9pt] (3.500000,0.000000) circle ({r});']
 L += [line(*O,*A)]+dotpoint(*O,'O',B,-.15,-.7)+dotpoint(*A,'A',B,.65,0)+[n(3.5,-3,'OA : 3 cm',B,19)]
 if c:
  if diam:L += [line(*Bpt,*A,G)]+dotpoint(*Bpt,'B',G,-.65,0)+[n(3.5,-4.7,'Diamètre AB : 6 cm',G,19)]
  else:L+=dotpoint(*Bpt,'B',G,0,.65)+[line(*O,*Bpt,G),n(2.5,.65,'3 cm',G,18),n(3.5,-4.7,'Pointe sèche en O',G,19)]
 record('diameter' if diam else 'circle',c,O=O,A=A,B=Bpt,r=r,scale=.7,radius=3)
 return pic(L)
def construction(c,kind):
 length,height=(7,3) if kind=='rectangle' else (6,6) if kind=='square' else (10,4)
 s=.6 if kind=='triangle' else .65;A=(.7,0);Bpt=(.7+s*length,0);C=(Bpt[0],s*height);Dpt=(.7,s*height)
 if kind=='triangle':C=Dpt
 pts=[A,Bpt,C] if kind=='triangle' else [A,Bpt,C,Dpt]
 title={'rectangle':'Rectangle : 7 cm sur 3 cm','square':'Carré de côté 6 cm','triangle':'Triangle rectangle en A'}[kind]
 L=[n((A[0]+Bpt[0])/2,s*height+2.2,title,B,18),line(*A,*Bpt),n((A[0]+Bpt[0])/2,-1.4,str(length)+' cm',B,20)]
 if c:
  L+=poly(pts,'right_triangle' if kind=='triangle' else kind,marks=True,labels=list('ABC') if kind=='triangle' else list('ABCD'))
  # Seul le premier côté était donné ; tous les nouveaux côtés sont verts.
  for a,b in list(zip(pts,pts[1:]+pts[:1]))[1:]:L += [line(*a,*b,G)]
  L += [n(-.6,s*height/2,str(height)+' cm',G,20)]
  if kind=='rectangle':L += [n((A[0]+Bpt[0])/2,s*height+1,'7 cm',G,20),n(Bpt[0]+1.2,s*height/2,'3 cm',G,20)]
  if kind=='square':L += [n((A[0]+Bpt[0])/2,s*height+1,'6 cm',G,20),n(Bpt[0]+1.2,s*height/2,'6 cm',G,20)]
  L += [n((A[0]+Bpt[0])/2,-3,'Longueurs et angles contrôlés',G,17)]
 else:L+=dotpoint(*A,'A',B,-.3,-.6)+dotpoint(*Bpt,'B',B,.3,-.6)
 record(kind,c,points=pts,scale=s,length=length,height=height)
 return pic(L)
def assembly(c):
 s=.65;A=(2.8,0);Bpt=(6.7,0);C=(6.7,3.9);Dpt=(2.8,3.9);r=2.6
 L=[n(3.8,6.3,'Carré et cercle de centre A',B,18),line(*A,*Bpt),n(4.75,4.95 if c else -1.05,'6 cm',B,20)]
 if c:
  pts=[A,Bpt,C,Dpt];L+=poly(pts,'square',True,labels=list('ABCD'))
  for a,b in [(Bpt,C),(C,Dpt),(Dpt,A)]:L += [line(*a,*b,G)]
  L += [rf'\draw[{G},line width=.9pt] (2.800000,0.000000) circle ({r});']
  # Rayon dirigé vers la gauche, hors du carré, libellé loin du trait.
  L += [line(*A,A[0]-r,0,G),n(1.5,-1.05,'4 cm',G,20),n(3.8,-4.1,'Centre A ; rayon de 4 cm',G,18)]
 else:L+=dotpoint(*A,'A',B,-.35,-.6)+dotpoint(*Bpt,'B',B,.35,-.6)+[n(3.8,-3.5,'Construire les deux figures',B,18)]
 record('assembly',c,points=[A,Bpt,C,Dpt],scale=s,r=r,radius=4)
 return pic(L)
def grid(x,y,points=False,height=5):
 if points:
  return [rf'\fill[otRule] ({x+i:.6f},{y+j:.6f}) circle (.035);' for i in range(7) for j in range(height+1)]
 return [line(x+i,y,x+i,y+height,'otRule') for i in range(7)]+[line(x,y+j,x+6,y+j,'otRule') for j in range(height+1)]
def gridcopy(c):
 model=[(1,1),(3,2),(2,4),(0,3)];offsets=[(.8,0),(.8,-9)]
 L=[]
 for j,(x,y) in enumerate(offsets):
  L+=grid(x,y);L += [n(x+3,y+6.5,'Modèle ABCD' if j==0 else 'Copie EFGH à compléter' if not c else 'Copie EFGH',B if j==0 else G if c else B,18)]
  p=[(x+a,y+b) for a,b in model]
  if j==0 or c:
   L+=poly(p,'square',marks=c and j==1,labels=list('ABCD' if j==0 else 'EFGH'))
   if j==1:
    for a,b in zip(p,p[1:]+p[:1]):L += [line(*a,*b,G)]
  else:L+=dotpoint(*p[0],'E',B,.45,-.55)
 record('grid',c,model=model,offsets=offsets)
 return pic(L)
def house(c):
 x=.8;y=0;A=(x+1,y+1);Bpt=(x+5,y+1);C=(x+5,y+3);Dpt=(x+1,y+3);P=(x+3,y+6)
 L=[n(3.8,8.7,'Maison sur papier pointé',B,18)]+grid(x,y,True,7)
 L += [line(*A,*Bpt)]+dotpoint(*P,'P',B,0,.6)
 if c:
  L+=poly([A,Bpt,C,Dpt],'rectangle',True,labels=list('ABCD'))
  for a,b in [(Bpt,C),(C,Dpt),(Dpt,A),(Dpt,P),(P,C)]:L += [line(*a,*b,G)]
  L += [n(3.8,-1.4,'[DC] : côté commun',G,19),n(3.8,-3,'Rectangle et triangle DPC',G,18)]
 else:
  L+=dotpoint(*A,'A',B,0,-.65)+dotpoint(*Bpt,'B',B,0,-.65)
  L+=[n(3.8,-1.4,'AB : quatre espaces',B,19),n(3.8,-3,'Compléter le rectangle et le toit',B,17)]
 record('house',c,points=[A,Bpt,C,Dpt],P=P,origin=(x,y))
 return pic(L)
FIGURES={}
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('cours_milieu',lambda:middle(True))
add('cours_compas',lambda:circle(True,True))
add('cours_rectangle',lambda:construction(True,'rectangle'))
add('cours_triangle',lambda:construction(True,'triangle'))
add('cours_assemblage',lambda:assembly(True))
add('cours_quadrillage',lambda:gridcopy(True))
add('fiche_milieu',lambda:middle(True))
CASES={4896:middle,4897:circle,4898:lambda c:circle(c,True),4899:lambda c:construction(c,'rectangle'),4900:lambda c:construction(c,'square'),4901:lambda c:construction(c,'triangle'),4902:assembly,4903:gridcopy,4904:house}
for i,fn in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:add(f'ex{i}_{suffix}',lambda fn=fn,c=c:fn(c))
M={'cours':{'366':{}},'fiches':{'304':{}},'exercices':{}}
alts=['Segment AB de huit centimètres, milieu M et deux moitiés de quatre centimètres ; droite prolongée en vert.','Cercle de centre O passant par A et B, rayons de trois centimètres et tracé ajouté en vert.','Rectangle ABCD de sept centimètres sur trois, côtés nouveaux et contrôles codés en vert.','Triangle rectangle en A, premier côté de dix centimètres et côté construit de quatre centimètres.','Carré ABCD de six centimètres avec cercle vert de centre A et de rayon quatre centimètres.','Carré oblique ABCD sur quadrillage et copie EFGH complétée et codée en vert.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['366'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['304']['1']={'fichier':'fiche_milieu.png','alt':alts[0]}
descriptions={
4896:('Segment AB donné de huit centimètres, sans milieu placé.','Milieu M placé, deux moitiés de quatre centimètres codées ; droite prolongée en vert.'),
4897:('Points O et A reliés par un segment de trois centimètres ; cercle à construire.','Cercle vert de centre O passant par A et par un autre point B ; rayons de trois centimètres.'),
4898:('Cercle de centre O, point A sur le contour et rayon de trois centimètres ; diamètre à construire.','Point B ajouté à l’opposé de A ; diamètre AB vert de six centimètres passant par O.'),
4899:('Premier côté AB de sept centimètres ; rectangle à construire au-dessus.','Rectangle ABCD de sept centimètres sur trois ; trois côtés et codages ajoutés en vert.'),
4900:('Premier côté AB de six centimètres ; carré à construire au-dessus.','Carré ABCD de six centimètres ; nouveaux côtés, quatre angles droits et côtés égaux codés en vert.'),
4901:('Premier côté AB de dix centimètres ; triangle rectangle à construire.','Triangle ABC rectangle en A, avec AC de quatre centimètres et nouveaux côtés verts.'),
4902:('Premier côté AB de six centimètres ; carré et cercle de centre A à construire.','Carré ABCD de six centimètres et cercle vert de centre A et de rayon quatre centimètres.'),
4903:('Carré oblique ABCD sur quadrillage ; second quadrillage avec seulement le point E pour commencer la copie.','Modèle ABCD et copie EFGH complétée en vert avec quatre angles droits et quatre côtés égaux codés.'),
4904:('Papier pointé avec le côté AB de quatre espaces et le point P donné ; maison à compléter.','Rectangle ABCD de quatre espaces sur deux, avec toit triangulaire DPC et côté commun DC, complété en vert.')}
for i in CASES:
 for pos,suffix in [(1,'enonce'),(2,'corrige')]:
  M['exercices'].setdefault(str(i),{})[str(pos)]={'fichier':f'ex{i}_{suffix}.png','alt':descriptions[i][pos-1]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
S6=.6
def addc(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
def seg_mid(total,title,a='C',b='D',m='I'):
 A=(.5,0);Bp=(.5+S6*total,0);M=((A[0]+Bp[0])/2,0)
 L=[n(M[0],2,title,B,19),line(*A,*Bp)]+dotpoint(*A,a)+dotpoint(*Bp,b)+dotpoint(*M,m,G,0,.7)+hatch(A,M,1)+hatch(M,Bp,1)
 L += [n((A[0]+M[0])/2,-1.8,f'{total//2} cm',G,20),n((M[0]+Bp[0])/2,-1.8,f'{total//2} cm',G,20),n(M[0],-3.3,f'{m} est le milieu de [{a}{b}]',G,18)]
 return pic(L)
def circ(rcm,title,diam=False,through=False):
 O=(3.5,0);r=S6*rcm if rcm>=3 else .95*rcm;A=(3.5+r,0)
 L=[n(3.5,r+2,title,B,18),rf'\draw[{G},line width=.9pt] ({O[0]:.6f},{O[1]:.6f}) circle ({r:.6f});',line(*O,*A,G)]
 L+=dotpoint(*O,'O',B,-.15,-.7)+dotpoint(*A,'A',B,.65,0)
 if diam:
  Bp=(3.5-r,0);L += [line(*Bp,*O,G)]+dotpoint(*Bp,'B',G,-.65,0)+[n(3.5,-r-1.3,f'Rayon : {rcm} cm',G,18),n(3.5,-r-2.8,f'Diamètre AB : {2*rcm} cm',G,19)]
 else:
  L += [n(3.5+r/2,.6,f'{rcm} cm',G,18),n(3.5,-r-1.3,f'Ouverture du compas : {rcm} cm',G,18),n(3.5,-r-2.8,'Pointe sèche en O',G,18)]
 return pic(L)
def rectfig(lc,hc,kind,title,labels='ABCD'):
 A=(.7,0);Bp=(.7+S6*lc,0);C=(Bp[0],S6*hc);Dp=(.7,S6*hc);pts=[A,Bp,C,Dp]
 L=[n((A[0]+Bp[0])/2,S6*hc+2.2,title,B,18)]+poly(pts,kind,True,list(labels))
 L += [n((A[0]+Bp[0])/2,-1.4,f'{lc} cm',B,20),n(-.6,S6*hc/2,f'{hc} cm',G,20),n((A[0]+Bp[0])/2,-3,'Longueurs et angles contrôlés',G,17)]
 return pic(L)
def trifig(ac,bc,title):
 A=(.7,0);Bp=(.7+S6*ac,0);C=(.7,S6*bc)
 L=[n((A[0]+Bp[0])/2,S6*bc+2.2,title,B,18)]+poly([A,Bp,C],'right_triangle',True,list('ABC'))
 L += [n((A[0]+Bp[0])/2,-1.4,f'{ac} cm',B,20),n(-.6,S6*bc/2,f'{bc} cm',G,20),n((A[0]+Bp[0])/2,-3,'Angle droit codé en A',G,18)]
 return pic(L)
def carre_cercle(side,rcm):
 A=(3.3,0);Bp=(3.3+S6*side,0);C=(Bp[0],S6*side);Dp=(3.3,S6*side);r=S6*rcm
 L=[n(4.8,S6*side+2.6,'Carré et cercle de centre A',B,18)]+poly([A,Bp,C,Dp],'square',True,list('ABCD'))
 L += [rf'\draw[{G},line width=.9pt] ({A[0]:.6f},{A[1]:.6f}) circle ({r:.6f});',line(*A,A[0]-r,0,G),n(A[0]-r/2,-.7,f'{rcm} cm',G,18)]
 L += [n(4.8,-r-1.4,'Le cercle passe par B et par D',G,18)]
 return pic(L)
def gridrect():
 L=grid(.8,0)+[n(3.8,6.4,'Copier un rectangle sur quadrillage',B,17)]
 p=[(1.8,1),(5.8,1),(5.8,3),(1.8,3)]
 L += poly(p,'rectangle',True,list('EFGH'))+[n(3.8,-1.2,'4 carreaux sur 2 carreaux',G,18)]
 return pic(L)
def maison2():
 x=.8;A=(x+1,1);Bp=(x+5,1);C=(x+5,4);Dp=(x+1,4);P=(x+3,6)
 L=[n(3.8,8.7,'Une maison plus haute',B,18)]+grid(x,0,True,7)
 L += poly([A,Bp,C,Dp],'rectangle',True,list('ABCD'))+[line(*Dp,*P,G),line(*P,*C,G)]+dotpoint(*P,'P',G,0,.6)
 L += [n(3.8,-1.4,'Rectangle de 4 espaces sur 3',G,18),n(3.8,-3,'Toit DPC sur le côté [DC]',G,18)]
 return pic(L)
addc('cours_segment',lambda:seg_mid(6,'Segment de 6 cm'))
addc('cours_cercle2',lambda:circ(2,'Cercle de centre O, rayon 2 cm'))
addc('cours_rectangle2',lambda:rectfig(5,2,'rectangle','Rectangle : 5 cm sur 2 cm'))
addc('cours_carre2',lambda:rectfig(4,4,'square','Carré de côté 4 cm'))
addc('cours_quadrillage2',gridrect)
addc('fiche_cercle',lambda:circ(3,'Tracer un cercle de rayon 3 cm'))
addc('fiche_rectangle',lambda:rectfig(6,3,'rectangle','Rectangle : 6 cm sur 3 cm'))
addc('fiche_triangle',lambda:trifig(5,3,'Triangle rectangle en A'))
addc('ex4896_q4_corrige',lambda:seg_mid(10,'Segment de 10 cm'))
addc('ex4897_q4_corrige',lambda:circ(4,'Cercle de centre O, rayon 4 cm'))
addc('ex4898_q4_corrige',lambda:circ(4,'Un diamètre de 8 cm',True))
addc('ex4899_q4_corrige',lambda:rectfig(6,4,'rectangle','Rectangle : 6 cm sur 4 cm'))
addc('ex4900_q4_corrige',lambda:rectfig(5,5,'square','Carré de côté 5 cm'))
addc('ex4901_q4_corrige',lambda:trifig(6,5,'Triangle rectangle en A'))
addc('ex4902_q4_corrige',lambda:carre_cercle(5,5))
addc('ex4903_q4_corrige',gridrect)
addc('ex4904_q4_corrige',maison2)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
