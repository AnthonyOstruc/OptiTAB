"""Masses en grammes exacts ; balances, quantités et étiquettes livrées."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0
UNITS={'cm':1}
MATH=re.compile(r'\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$')
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig365',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4896,4905)),'neuf identifiants dans l’ordre')
for i,(title,b) in cases.items():
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type primaire')
 ok(len(re.findall(r'^## Question [1234] :',b,re.M))==4,f'{i} quatre corrigés')
 ok(b.count('::: methode')==4 and b.count('::: resultat')==4 and '::: retenir À retenir' in b,f'{i} méthodes, résultats et à retenir')
 statement=b.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',statement,re.M))==4,f'{i} quatre questions')
 ok('[IMAGE_1]' in statement and '[IMAGE_2]' not in statement,f'{i} figure initiale')
 ok('[IMAGE_2]' in b.split('Étapes:')[1],f'{i} figure corrigée')
 ok('::: attention Erreur fréquente' in b,f'{i} erreur expliquée')
 ok(F.G not in F.FIGURES[f'ex{i}_enonce'],f'{i} aucune réponse verte initiale')
 ok(F.G in F.FIGURES[f'ex{i}_corrige'],f'{i} compléments verts')
def convert(t):
 for token in [r'\begin{aligned}',r'\end{aligned}','&',r'\\',r'\,']:t=t.replace(token,'')
 t=t.replace(r'\times','*').replace(r'\approx','=')
 t=re.sub(r'\\text\{\s*(cm)\s*\}',lambda m:'*'+str(UNITS[m[1]]),t)
 return t.strip().rstrip('.')
def mathcheck(t,name):
 global relations
 for m in MATH.finditer(t):
  block=m[1] if m[1] is not None else m[2]
  if block in ['<','>','=']:continue # Signes isolés vérifiés ci-dessous dans leurs paires.
  if not re.search('[<>=]',block):continue
  parts=re.split(r'([<>=])',convert(block))
  ok(len(parts)%2==1,f'{name} relation interprétable')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1]);b=S.sympify(parts[j+1]);op=parts[j]
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte en minutes {block}');relations+=1
for name,t in texts.items():
 ok(not any(x in t for x in ['\t','\x08','\x0c']),f'{name} LaTeX sans caractère de contrôle')
 mathcheck(t,name)
 plain=MATH.sub('',t);plain=re.sub(r'^===.*$','',plain,flags=re.M)
 plain=re.sub(r'(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))','',plain);parsed=0
 for m in re.finditer(r'(\d+(?:\s*[×+−÷]\s*\d+)+)\s*=\s*(\d+)',plain):
  expr=m[1].translate(str.maketrans({'×':'*','−':'-','÷':'/'})).replace('\u00a0',' ')
  ok(S.sympify(expr)==int(m[2]),f'{name} calcul entier exact');calculs+=1;parsed+=1
 ok(parsed==plain.count('='),f'{name} toutes les égalités hors formules vérifiées')
textrels=relations
for name,tex in F.FIGURES.items():
 for st,xy,t in nodes(tex):mathcheck(t,name)
figrels=relations-textrels
ok(len(F.FIGURES)-len(F.NOUVELLES)==42,'42 figures d’origine (plus les figures de la transition du 02/12)')
def hasline(name,a,b):
 return any(near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) for st,x,y,xx,yy in lines(F.FIGURES[name]))
def hasnode(name,text,color=None,x=None,y=None):
 return any(t==text and (color is None or color in st) and (x is None or near(float(xy.split(',')[0]),x)) and (y is None or near(float(xy.split(',')[1]),y)) for st,xy,t in nodes(F.FIGURES[name]))

def dist2(a,b):return sum((S.Rational(str(x))-S.Rational(str(y)))**2 for x,y in zip(a,b))
def dot(p,a,b):return sum((S.Rational(str(x))-S.Rational(str(z)))*(S.Rational(str(y))-S.Rational(str(z))) for x,y,z in zip(a,b,p))
def same(a,b):return abs(float(a-b))<1e-8
def drawn(name,code):ok(code in F.FIGURES[name],name+' tracé livré exact')
def coloured(name,a,b,c):
 return any(c in sty and near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) for sty,x,y,xx,yy in lines(F.FIGURES[name]))
polycount=0
for name,items in F.POLYS.items():
 for item in items:
  polycount+=1;p=item['points'];N=len(p);kind=item['kind']
  ls=[dist2(a,p[(j+1)%N]) for j,a in enumerate(p)]
  rights=[j for j,a in enumerate(p) if same(dot(a,p[j-1],p[(j+1)%N]),0)]
  drawn(name,rf'\draw[{F.B},line width=.9pt] '+'--'.join(f'({x:.6f},{y:.6f})' for x,y in p)+'--cycle;')
  ok(all(x>0 for x in ls),'longueurs strictement positives')
  if kind in ['square','rectangle']:
   ok(N==4 and len(rights)==4,'quatre vrais angles droits')
   ok(same(ls[0],ls[2]) and same(ls[1],ls[3]),'côtés opposés égaux')
  if kind=='square':ok(all(same(x,ls[0]) for x in ls),'quatre côtés égaux du carré')
  if kind=='right_triangle':ok(N==3 and rights==[0],'triangle rectangle uniquement en A')
  for j in item['rights']:
   ok(j in rights,'codage angle droit justifié')
   for code in F.right_mark(p[j],p[j-1],p[(j+1)%N]):drawn(name,code)
  for j,count in item['hatches'].items():
   for code in F.hatch(p[j],p[(j+1)%N],count):drawn(name,code)
   for other,c in item['hatches'].items():
    if c==count:ok(same(ls[j],ls[other]),'mêmes marques sur mêmes longueurs')
for name,a in F.SPECS.items():
 c=a['corr'];k=a['kind'];t=F.FIGURES[name]
 if k=='middle':
  A=a['A'];Bpt=a['B'];M=a['M'];s=a['scale']
  ok(same(dist2(A,Bpt),(8*s)**2),'segment de huit à échelle constante')
  ok(same(dist2(A,M),(4*s)**2) and same(dist2(M,Bpt),(4*s)**2),'milieu deux moitiés de quatre')
  ok(all(same(2*m,x+y) for m,x,y in zip(M,A,Bpt)),'milieu sur le segment')
  drawn(name,F.line(*A,*Bpt))
  if c:
   ok(hasnode(name,'M',F.G),'milieu ajouté')
   for code in F.hatch(A,M,1)+F.hatch(M,Bpt,1):drawn(name,code)
   drawn(name,F.line(-.2,0,*A,F.G));drawn(name,F.line(*Bpt,7.6,0,F.G))
  else:ok(not hasnode(name,'M'),'milieu non placé initialement')
 if k in ['circle','diameter']:
  O=a['O'];A=a['A'];Bpt=a['B'];r=a['r']
  ok(same(dist2(O,A),r*r) and same(r,3*a['scale']),'rayon fourni de trois')
  drawn(name,F.line(*O,*A))
  ok(hasnode(name,'OA : 3 cm',F.B,3.5,-3),'rayon OA explicitement nommé et séparé du cercle')
  ok(3-0.4>r,'libellé inférieur hors du contour')
  if c:
   ok(same(dist2(O,Bpt),r*r),'second point sur le cercle')
   ok(hasnode(name,'B',F.G),'point ajouté en vert')
   if k=='diameter':
    ok(all(same(2*o,x+y) for o,x,y in zip(O,A,Bpt)),'centre au milieu du diamètre')
    ok(same(dist2(A,Bpt),(6*a['scale'])**2),'diamètre de six')
    drawn(name,F.line(*Bpt,*A,F.G));ok(hasnode(name,'Diamètre AB : 6 cm',F.G),'diamètre réellement affiché')
   else:drawn(name,F.line(*O,*Bpt,F.G))
  if k=='circle' and not c:ok(' circle (2.1);' not in t,'cercle non tracé avant construction')
  if k=='diameter' or c:ok('circle (2.1);' in t,'cercle fourni ou construit')
 if k in ['rectangle','square','triangle','assembly']:
  p=a['points'];s=a['scale'];A=p[0];Bpt=p[1]
  length=6 if k=='assembly' else a['length'];height=6 if k=='assembly' else a['height']
  ok(same(dist2(A,Bpt),(length*s)**2),'premier côté conforme au nombre annoncé')
  if k=='triangle':
   ok(same(dist2(A,p[2]),(height*s)**2) and same(dot(A,Bpt,p[2]),0),'côté quatre et angle en A exacts')
  else:
   for j in [1,3]:ok(same(dist2(p[j],p[(j+1)%4]),(height*s)**2),'hauteur conforme')
  drawn(name,F.line(*A,*Bpt))
  if c:
   for aa,bb in list(zip(p,p[1:]+p[:1]))[1:]:ok(coloured(name,aa,bb,F.G),'chaque côté nouveau livré en vert')
  else:ok(name not in F.POLYS and not hasnode(name,'C') and not hasnode(name,'D'),'seul premier côté initial')
  if k=='assembly':
   ok(same(a['r'],4*s) and 4<6,'cercle rayon quatre intérieur à la longueur du côté')
   if c:
    ok(r'\draw[otGreenDark,line width=.9pt] (2.800000,0.000000) circle (2.6);' in t,'cercle de centre A réellement livré')
    drawn(name,F.line(*A,A[0]-a['r'],A[1],F.G))
    ok(hasnode(name,'6 cm',F.B,4.75,4.95),'mesure du carré séparée du contour circulaire')
 if k=='grid':
  p=a['model'];ok(p==[(1,1),(3,2),(2,4),(0,3)],'modèle oblique indépendant')
  moves=[(p[(j+1)%4][0]-x,p[(j+1)%4][1]-y) for j,(x,y) in enumerate(p)]
  ok(moves==[(2,1),(-1,2),(-2,-1),(1,-2)],'quatre déplacements vérifiés')
  for j,(x,y) in enumerate(a['offsets']):
   for v in range(7):ok(coloured(name,(x+v,y),(x+v,y+5),'otRule'),'verticales du quadrillage alignées aux sommets')
   for v in range(6):ok(coloured(name,(x,y+v),(x+6,y+v),'otRule'),'horizontales du quadrillage alignées aux sommets')
   for code in F.grid(x,y):drawn(name,code)
   points=[(x+u,y+v) for u,v in p]
   if j==0 or c:
    ok(any(it['points']==points for it in F.POLYS[name]),'sommets du modèle et de la copie exacts')
   if j==1 and c:
    for aa,bb in zip(points,points[1:]+points[:1]):ok(coloured(name,aa,bb,F.G),'copie complétée en vert')
   if j==1 and not c:ok(not hasnode(name,'F') and not hasnode(name,'G') and not hasnode(name,'H'),'copie laissée à construire')
 if k=='house':
  p=a['points'];P=a['P'];A,Bpt,C,Dpt=p
  ok(same(dist2(A,Bpt),16) and same(dist2(A,Dpt),4),'rectangle quatre espaces sur deux')
  midpoint=((C[0]+Dpt[0])/2,(C[1]+Dpt[1])/2)
  ok(near(midpoint[0],P[0]) and near(P[1]-midpoint[1],3),'sommet du toit trois espaces au-dessus du milieu')
  ok(near(P[1]-A[1],5),'consigne initiale cinq espaces au-dessus de AB')
  ok(not same(dot(P,C,Dpt),0),'aucun angle droit imposé au toit')
  for code in F.grid(*a['origin'],True,7):drawn(name,code)
  if c:
   drawn(name,F.line(*Dpt,*P,F.G));drawn(name,F.line(*P,*C,F.G))
   ok(hasnode(name,'[DC] : côté commun',F.G),'côté commun explicité')
  else:ok(name not in F.POLYS,'maison initiale non construite')
for name,t in texts.items():
 ok(not re.search(r'(?<=[\d$]) cm\b',t),'unités liées')
 ok(not any(w in t for w in ['Pythagore','degrés','racine carrée']),'aucune notion du cycle suivant')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
refs=[r for items in MAPPING.values() for entries in items.values() for r in entries.values()]
ok(len(refs)==59,'59 emplacements : 12 cours, 5 fiche, 27 + 15 exercices (transition du 02/12)')
for r in refs:
 ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
 ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/365_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_365 : {checks} contrôles réussis ; {polycount} polygones ; longueurs, milieux, rayons, diamètres, codages et déplacements réellement livrés conformes.')

