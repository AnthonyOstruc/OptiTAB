"""Polygones, angles et cercle : propriétés exactes et codages verts."""
from pathlib import Path
from math import hypot,sin,cos,pi,atan2
import json
B='otNavy';G='otGreenDark';CURRENT='';POLYS={};ANGLES={};CIRCLES={}
def n(x,y,t,c=B,size=18):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.9pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'

SPECS={}
def point(p,c=B):return rf'\fill[{c}] ({p[0]:.6f},{p[1]:.6f}) circle (.055);'
def project(p,x,y,s=1):return x+s*(p[0]+.55*p[1]),y+s*(p[2]+.35*p[1])
def solid(kind,x,y,c=False,annot=False,s=1):
 """Graphe spatial exact ; projection commune, arêtes cachées explicites."""
 if kind in ['cube','pave']:
  w,d,h=(3,3,3) if kind=='cube' else (4,2,3)
  vertices=[(0,0,0),(w,0,0),(w,d,0),(0,d,0),(0,0,h),(w,0,h),(w,d,h),(0,d,h)]
  edges=[(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
  faces=[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
  hidden={(2,3),(0,3),(3,7)}
 elif kind=='pyramide':
  vertices=[(0,0,0),(3,0,0),(3,3,0),(0,3,0),(1.5,1.5,4)]
  edges=[(0,1),(1,2),(2,3),(3,0),(0,4),(1,4),(2,4),(3,4)]
  faces=[(0,1,2,3),(0,1,4),(1,2,4),(2,3,4),(3,0,4)]
  hidden={(0,3),(2,3),(3,4)}
 else:
  # Tétraèdre régulier, pour un kit de quatre triangles identiques.
  vertices=[(0,0,0),(3,0,0),(1.5,3**.5*1.5,0),(1.5,3**.5/2,6**.5)]
  edges=[(0,1),(1,2),(2,0),(0,3),(1,3),(2,3)]
  faces=[(0,1,2),(0,1,3),(1,2,3),(2,0,3)]
  hidden={(0,2)}
 pp=[project(p,x,y,s) for p in vertices];L=[]
 for a,b in edges:
  hid=tuple(sorted((a,b))) in hidden
  L += [line(*pp[a],*pp[b],G if c else B,'dashed' if hid else '')]
 if c and annot:
  for p in pp:L += [point(p,G)]
 SPECS.setdefault(CURRENT,[]).append(dict(kind=kind,vertices=vertices,edges=edges,faces=faces,hidden=hidden,points=pp,x=x,y=y,scale=s,corr=c))
 return L
def roundsolid(kind,x,y,c=False,s=1):
 color=G if c else B;L=[]
 def ell(yy):return rf'\draw[{color},line width=.9pt] ({x:.6f},{yy:.6f}) ellipse ({1.5*s} and {.45*s});'
 if kind=='boule':
  L += [rf'\draw[{color},line width=.9pt] ({x:.6f},{y:.6f}) circle ({1.5*s});']
  for start,end,opt in [(0,180,'dashed'),(180,360,'')]:
   L += [rf'\draw[{color},line width=.9pt{","+opt if opt else ""}] ({x+(1.5 if start==0 else -1.5)*s:.6f},{y:.6f}) arc[start angle={start},end angle={end},x radius={1.5*s},y radius={.45*s}];']
 else:
  for start,end,opt in [(0,180,'dashed'),(180,360,'')]:
   L += [rf'\draw[{color},line width=.9pt{","+opt if opt else ""}] ({x+(1.5 if start==0 else -1.5)*s:.6f},{y:.6f}) arc[start angle={start},end angle={end},x radius={1.5*s},y radius={.45*s}];']
  if kind=='cylindre':L += [ell(y+2.8*s),line(x-1.5*s,y,x-1.5*s,y+2.8*s,color),line(x+1.5*s,y,x+1.5*s,y+2.8*s,color)]
  else:L += [line(x-1.5*s,y,x,y+3.2*s,color),line(x+1.5*s,y,x,y+3.2*s,color)]
 SPECS.setdefault(CURRENT,[]).append(dict(kind=kind,x=x,y=y,scale=s,corr=c))
 return L
def collection(c):
 L=[];words=['Cube','Pavé','Boule','Cylindre','Cône','Pyramide à base carrée']
 for j,(kind,word) in enumerate(zip(['cube','pave','boule','cylindre','cone','pyramide'],words)):
  cy=-9*j;L += [n(3.5,cy+5.7,chr(65+j),B,21)]
  if kind in ['cube','pave','pyramide']:L+=solid(kind,1.3,cy,c,s=.85)
  else:L+=roundsolid(kind,3.5,cy+1.3 if kind=='boule' else cy,c)
  if c:L += [n(3.5,cy-1.8,word,G,19)]
 return pic(L)
def cubeview(c,hidden=False):
 L=[n(3.5,6.4,'Observer aussi les arêtes cachées' if hidden else 'Explorer le cube',B,18)]
 L+=solid('cube',1,0,False)
 data=SPECS[CURRENT][-1]
 if c:
  if hidden:
   for a,b in data['edges']:
    if tuple(sorted((a,b))) in data['hidden']:L += [line(*data['points'][a],*data['points'][b],G,'dashed')]
   L += [n(3.5,-1.8,'9 visibles ; 3 cachées',G,20),n(3.5,-3.5,'12 arêtes en tout',G,21)]
  else:
   for p in data['points']:L += [point(p,G)]
   L += [n(3.5,-1.8,'6 faces carrées',G,21),n(3.5,-3.4,'4 + 4 + 4 : 12 arêtes',G,19),n(3.5,-5,'4 + 4 : 8 sommets',G,19)]
 return pic(L)
def pyramids(c,tri=False):
 L=[];data=[('tetra','Base triangulaire')] if tri else [('pyramide','Base carrée'),('tetra','Base triangulaire')]
 for j,(kind,title) in enumerate(data):
  cy=-12*j
  L += [n(3.5,cy+6.5,title,B,20)]+solid(kind,1.3,cy,c,True)
  if c:
   L += [n(3.5,cy-1.8,'4 faces triangulaires' if kind=='tetra' else '1 carré ; 4 triangles',G,20),
         n(3.5,cy-3.5,'6 arêtes ; 4 sommets' if kind=='tetra' else '8 arêtes ; 5 sommets',G,19)]
 return pic(L)
def skeleton(c):
 L=[n(3.5,6.7,'Tiges et boules de pâte',B,19)]+solid('pyramide',1.2,0,c,True)
 # Les petites boules représentent des jonctions, pas des faces.
 for p in SPECS[CURRENT][-1]['points']:L += [rf'\fill[{G if c else B}] ({p[0]:.6f},{p[1]:.6f}) circle (.10);']
 if c:L += [n(3.5,-1.9,'Base : 4 tiges, 4 boules',G,19),n(3.5,-3.5,'Total : 8 tiges, 5 boules',G,19),n(3.5,-5.1,'Faces : 1 carré et 4 triangles',G,18)]
 return pic(L)
def square(x,y,s=1.1,c=B):
 return rect(x,y,s,s,c)
VALID=[(0,1),(1,1),(2,1),(3,1),(1,0),(1,2)]
BAND=[(j,0) for j in range(6)]
FIVE=VALID[:3]+VALID[4:]
BLOCK=[(j,k) for k in range(2) for j in range(3)]
def net(c,cells,x,y,name,label='',added=None):
 s=1.1;L=[n(x+3.3,y+5,label,B,20)] if label else []
 for j,(a,b) in enumerate(cells):
  color=G if c and (added is None or (a,b)==added) else B
  L += [square(x+a*s,y+b*s,s,color)]
  if c:
   number=6 if (a,b)==added else FIVE.index((a,b))+1 if added is not None else j+1
   L += [n(x+(a+.5)*s,y+(b+.5)*s,str(number),color,18)]
 SPECS.setdefault(CURRENT,[]).append(dict(kind='net',cells=cells,x=x,y=y,scale=s,corr=c,added=added,name=name))
 return L
def nets(c):
 L=net(c,VALID,.2,0,'valid','A')
 if c:L += [n(3.5,-1.7,'Se ferme : 6 faces différentes',G,18)]
 L+=net(c,BAND,.2,-10,'band','B')
 if c:L += [n(3.5,-12,'Se recouvre ; 2 ouvertures',G,18)]
 return pic(L)
def missing(c):
 cells=VALID if c else FIVE
 L=[n(3.5,5.8,'Compléter puis vérifier le pliage',B,18)]+net(c,cells,.2,0,'missing',added=(3,1))
 if c:L += [n(3.5,-1.8,'Un carré ajouté à droite',G,19),n(3.5,-3.5,'6 faces : le cube peut se fermer',G,18)]
 return pic(L)
def block(c):
 L=[n(3.5,5.5,'Six carrés en rectangle',B,19)]+net(c,BLOCK,1.8,0,'block')
 if c:
  # Sommet intérieur où quatre carrés se rejoignent.
  p=(2.9,1.1);L += [rf'\draw[{G},line width=1.1pt] ({p[0]:.6f},{p[1]:.6f}) circle (.18);',
   n(3.5,-1.8,'4 carrés au même croisement',G,18),n(3.5,-3.5,'Le pliage ne ferme pas un cube',G,18)]
 return pic(L)
def facekit(c,compare=False):
 L=[]
 if compare:
  for j,kind in enumerate(['cube','pave']):
   cy=-9*j;L += [n(3.5,cy+5.7,'A' if j==0 else 'B',B,21)]+solid(kind,1,cy,False,s=.85)
  if c:L += [n(3.5,-11.1,'Chacun : 6 faces, 12 arêtes,',G,17),n(3.5,-12.5,'8 sommets',G,19)]
 y0=-19 if compare else 0
 if not compare or c:
  L += [n(3.5,y0+3.4,'Six faces pour le pavé',G if c else B,19)]
  for row,(w,h) in enumerate([(4,3),(4,2),(3,2)]):
   for col in range(2):
    x=.3+3.5*col;y=y0-row*5.5
    L += [rect(x,y,w*.65,h*.65,G if c else B)]
   L += [n(3.5,y0-row*5.5-1.2,f'Deux rectangles : {w} cm sur {h} cm',G if c else B,16)]
  SPECS.setdefault(CURRENT,[]).append(dict(kind='kit',sizes=[(4,3),(4,2),(3,2)],scale=.65,y0=y0,corr=c))
 return pic(L)
FIGURES={}
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('cours_solides',lambda:collection(True))
add('cours_cube',lambda:cubeview(True))
add('cours_pyramides',lambda:pyramids(True))
add('cours_faces',lambda:facekit(True))
add('cours_squelette',lambda:skeleton(True))
add('cours_patrons',lambda:nets(True))
add('fiche_cube',lambda:cubeview(True))
CASES={4905:collection,4906:cubeview,4907:lambda c:facekit(c,True),4908:lambda c:pyramids(c,True),4909:lambda c:cubeview(c,True),4910:nets,4911:skeleton,4912:missing,4913:block}
for i,fn in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:add(f'ex{i}_{suffix}',lambda fn=fn,c=c:fn(c))
M={'cours':{'367':{}},'fiches':{'305':{}},'exercices':{}}
alts=['Six représentations de solides : cube, pavé, boule, cylindre, cône et pyramide à base carrée.','Cube avec arêtes cachées pointillées ; six faces carrées, douze arêtes et huit sommets.','Pyramides à base carrée et à base triangulaire, faces, arêtes et sommets complétés en vert.','Six rectangles regroupés par paires, pour assembler un pavé de quatre centimètres sur trois sur deux.','Squelette de pyramide à base carrée : huit tiges pour les arêtes et cinq boules pour les sommets.','Assemblage A en croix et bande B, chacun de six carrés ; verdicts de pliage complétés en vert.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['367'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['305']['1']={'fichier':'fiche_cube.png','alt':alts[1]}
initials=['Six solides A à F à reconnaître, sans leurs noms.','Représentation d’un cube avec arêtes cachées pointillées, sans comptages affichés.','Cube A et pavé B à comparer, sans comptages affichés.','Pyramide à base triangulaire avec arêtes cachées, à décrire et à compter.','Vue du cube avec traits pleins et pointillés, sans comptages affichés.','Deux assemblages A et B à découper et à tester, sans verdict de pliage.','Squelette de pyramide à base carrée ; tiges et jonctions à compter.','Assemblage de cinq carrés identiques, sans sixième carré placé.','Rectangle de six carrés identiques, sans verdict de pliage.']
for i,alt in zip(CASES,initials):
 for pos,suffix in [(1,'enonce'),(2,'corrige')]:M['exercices'].setdefault(str(i),{})[str(pos)]={'fichier':f'ex{i}_{suffix}.png','alt':alt if pos==1 else alt+' Comptages, assemblages ou conclusions complétés en vert.'}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def mynet(cells,title,caption,c=True,added=None,s=1.0):
 xs=[a for a,b in cells];ys=[b for a,b in cells];w=(max(xs)+1)*s;x0=3.5-w/2;top=(max(ys)+1)*s
 L=[n(3.5,top+1.2,title,B,18)]
 for j,(a,b) in enumerate(cells):
  col=G if c and (added is None or (a,b)==added) else B
  L += [rect(x0+a*s,b*s,s,s,col),n(x0+(a+.5)*s,(b+.5)*s,str(j+1),col,16)]
 for k,t in enumerate(caption):L += [n(3.5,-1.1-1.5*k,t,G,17)]
 return pic(L)
def solidcap(kind,title,caps,annot=True,big=False):
 L=[n(3.5,6.4,title,B,18)]+solid(kind,1.2 if kind!='pave' else .9,0,True,annot)
 if big:
  for p in SPECS[CURRENT][-1]['points']:L += [rf'\fill[{G}] ({p[0]:.6f},{p[1]:.6f}) circle (.10);']
 for k,t in enumerate(caps):L += [n(3.5,-1.8-1.6*k,t,G,19)]
 return pic(L)
def ronds():
 L=[]
 for j,(kind,word) in enumerate([('boule','Boule : aucune face plane'),('cylindre','Cylindre : deux disques'),('cone','Cône : un disque et une pointe')]):
  cy=-8*j;L += roundsolid(kind,3.5,cy+1.3 if kind=='boule' else cy,True)+[n(3.5,cy-1.8,word,G,18)]
 return pic(L)
def cylindre1():
 return pic([n(3.5,5,'Une boîte de conserve',B,18)]+roundsolid('cylindre',3.5,0,True)+[n(3.5,-1.8,'Cylindre',G,21),n(3.5,-3.4,'Deux bases en forme de disque',G,17)])
def kit2():
 sc=.6;L=[n(3.5,3.6,'Les six faces du pavé',B,18),n(3.5,2.5,'5 cm sur 2 cm sur 2 cm',B,16)]
 for col in range(4):
  x=.3+(col%2)*3.6;y=-(col//2)*1.7
  L += [rect(x,y,5*sc,2*sc,G)]
 L += [n(3.5,-3,'Quatre rectangles : 5 cm sur 2 cm',G,16)]
 for col in range(2):L += [rect(1.6+col*2.6,-6.2,2*sc,2*sc,G)]
 L += [n(3.5,-7.3,'Deux carrés : 2 cm sur 2 cm',G,16)]
 return pic(L)
add('cours_pave',lambda:solidcap('pave','Le pavé',['6 faces rectangulaires','12 arêtes ; 8 sommets'],annot=True))
add('cours_ronds',ronds)
add('cours_tetra',lambda:solidcap('tetra','Pyramide à base triangulaire',['4 faces triangulaires','6 arêtes ; 4 sommets']))
add('cours_patron_zig',lambda:mynet([(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (3, 0)],'Un autre patron du cube',['Se ferme : 6 faces différentes']))
add('cours_patron_faux',lambda:mynet([(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1)],'Six carrés qui ne forment pas un cube',['Deux carrés se recouvrent']))
add('fiche_pave',lambda:solidcap('pave','Le pavé',['6 faces ; 12 arêtes ; 8 sommets']))
add('fiche_patron',lambda:mynet([(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (3, 0)],'Un patron du cube',['Six carrés, six faces différentes']))
add('fiche_pyramide',lambda:solidcap('pyramide','Pyramide à base carrée',['1 carré et 4 triangles','8 arêtes ; 5 sommets']))
add('ex4905_q4_corrige',cylindre1)
add('ex4906_q4_corrige',lambda:solidcap('cube','Le squelette d’un cube',['12 pailles pour les arêtes','8 boules pour les sommets'],big=True))
add('ex4907_q4_corrige',kit2)
add('ex4908_q4_corrige',lambda:solidcap('pyramide','Pyramide à base carrée',['5 faces : 1 carré et 4 triangles','8 arêtes ; 5 sommets']))
add('ex4909_q4_corrige',lambda:solidcap('pave','Les arêtes cachées du pavé',['9 visibles ; 3 cachées','12 arêtes en tout'],annot=False))
add('ex4910_q4_corrige',lambda:mynet([(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (3, 0)],'L’assemblage C',['Se ferme : 6 faces différentes']))
add('ex4911_q4_corrige',lambda:solidcap('cube','Un cube en tiges et boules',['12 tiges ; 8 boules'],big=True))
add('ex4912_q4_corrige',lambda:mynet([(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (2, 0)],'Compléter un autre assemblage',['Le carré 6 ajouté en bas','Le cube peut se fermer'],added=(2,0)))
add('ex4913_q4_corrige',lambda:mynet([(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (1, 1)],'Cinq carrés en ligne et un au-dessus',['Le 1er et le 5e carré se recouvrent','Ce n’est pas un patron'],s=.95))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
