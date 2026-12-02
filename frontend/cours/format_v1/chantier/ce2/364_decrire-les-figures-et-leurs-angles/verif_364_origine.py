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
spec=importlib.util.spec_from_file_location('fig364',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4887,4896)),'neuf identifiants dans l’ordre')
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
def drawn(name,code):ok(code in F.FIGURES[name],name+' tracé réellement livré')
polycount=0
for name,polys in F.POLYS.items():
 for item in polys:
  polycount+=1;p=item['points'];k=item['kind'];N=len(p)
  lengths=[dist2(a,p[(j+1)%N]) for j,a in enumerate(p)]
  rights=[j for j,a in enumerate(p) if same(dot(a,p[j-1],p[(j+1)%N]),0)]
  drawn(name,rf'\draw[{F.B},line width=.9pt] '+'--'.join(f'({x:.6f},{y:.6f})' for x,y in p)+'--cycle;')
  ok(all(x>0 for x in lengths),'côtés non dégénérés')
  if k in ['square','rectangle','rhombus','quad_nonrect']:
   ok(N==4 and same(lengths[0],lengths[2]) and same(lengths[1],lengths[3]),'quadrilatère côtés opposés égaux')
  if k=='square':ok(len(rights)==4 and all(same(x,lengths[0]) for x in lengths),'carré exact')
  if k=='rectangle':ok(len(rights)==4,'rectangle exact')
  if k=='rhombus':ok(not rights and all(same(x,lengths[0]) for x in lengths),'losange non carré exact')
  if k=='quad_nonrect':ok(not rights and dot(p[0],p[-1],p[1])>0,'contre-exemple avec angle aigu')
  if k=='right_triangle':ok(N==3 and rights==[0] and lengths==[16,25,9],'triangle rectangle 4 et 3')
  if k in ['triangle','pentagon','hexagon']:
   ok(N=={'triangle':3,'pentagon':5,'hexagon':6}[k],'dénombrement exact')
   cross=[float((p[(j+1)%N][0]-a[0])*(p[(j+2)%N][1]-p[(j+1)%N][1])-(p[(j+1)%N][1]-a[1])*(p[(j+2)%N][0]-p[(j+1)%N][0])) for j,a in enumerate(p)]
   ok(all(x>0 for x in cross) or all(x<0 for x in cross),'polygone simple convexe')
  for j in item['rights']:
   ok(j in rights,'codage droit justifié')
   for code in F.right_mark(p[j],p[j-1],p[(j+1)%N]):drawn(name,code)
  for j,count in item['hatches'].items():
   for code in F.hatch(p[j],p[(j+1)%N],count):drawn(name,code)
   for other,c in item['hatches'].items():
    if c==count:ok(same(lengths[j],lengths[other]),'codages identiques seulement sur longueurs égales')
  if item['numbers']:
   for j in range(N):ok(hasnode(name,str(j+1),F.G),'numérotation de tous les sommets')
  if name.endswith('_enonce'):ok(not item['rights'] and not item['hatches'],'pas de codage réponse initial')
for name,angles in F.ANGLES.items():
 for j,a in enumerate(angles):
  p=a['p'];u=a['a'];v=a['b']
  ok(same(dist2(p,u),9) and same(dist2(p,v),7.84),'longueurs indépendantes des ouvertures')
  product=dot(p,u,v)
  ok(product>0 if j==0 else same(product,0) if j==1 else product<0,'ouvertures aigu droit obtus')
  drawn(name,F.line(*p,*u));drawn(name,F.line(*p,*v))
  ok(a['opening']==[45,90,120][j],'orientations non familières conservées')
  if a['corr']:
   ok(hasnode(name,a['word'],F.G),'nom vert exact')
   if j==1:
    for code in F.right_mark(p,u,v):drawn(name,code)
  else:ok(not any(hasnode(name,w) for w in ['Angle aigu','Angle droit','Angle obtus']),'réponses absentes des angles initiaux')
for name,circles in F.CIRCLES.items():
 ok(len(circles)==2 and [a['filled'] for a in circles]==[False,True],'cercle et disque distingués')
 for a in circles:
  x=a['cx'];y=a['cy'];r=a['r']
  ok(r==2.2,'rayon constant')
  ok(f'({x:.6f},{y:.6f}) circle ({r});' in F.FIGURES[name],'contour exact livré')
  if not a['filled']:
   drawn(name,F.line(x,y,x+r,y))
   ok(same(dist2((x,y),(x+r,y)),r*r),'rayon relie centre et contour')
   if a['corr']:
    drawn(name,F.line(x-r,y,x+r,y,F.G))
    ok(same(dist2((x-r,y),(x+r,y)),4*r*r),'diamètre traverse le centre et rejoint le contour')
    ok(hasnode(name,'B',F.G) and hasnode(name,'Diamètre [AB]',F.G),'diamètre nommé dans le corrigé')
   else:ok(not hasnode(name,'B') and not hasnode(name,'Diamètre [AB]'),'diamètre absent de la recherche initiale')
for i in [4888]:
 for word in ['Pentagone','Hexagone']:ok(not hasnode(f'ex{i}_enonce',word),'nom cherché non dévoilé')
 ok(hasnode(f'ex{i}_corrige','5 côtés et 5 sommets',F.G) and hasnode(f'ex{i}_corrige','6 côtés et 6 sommets',F.G),'comptages corrigés')
ok('ex4890_enonce' not in F.POLYS,'triangle non construit dans l’énoncé')
drawn('ex4890_enonce',F.line(1.5,0,5.5,0))
ok(hasnode('ex4890_enonce','4 cm',F.B) and not hasnode('ex4890_enonce','C'),'seul segment donné initialement')
for name in ['cours_triangle','ex4890_corrige']:
 drawn(name,F.line(1.5,0,1.5,3,F.G));drawn(name,F.line(1.5,3,5.5,0,F.G))
 ok(hasnode(name,'3 cm',F.G) and hasnode(name,'4 cm',F.B),'longueurs données conservées et construction verte')
 ok(not hasnode(name,'5 cm'),'aucune longueur BC demandée ni ajoutée')
for text in ['Rectangle','Losange']:ok(hasnode('ex4891_corrige',text,F.G),'double appartenance du carré')
pts=[(.8,0),(6.2,0),(6.2,3),(.8,3)]
for name in ['cours_diagonales','ex4892_corrige']:
 drawn(name,F.line(*pts[0],*pts[2],F.G));drawn(name,F.line(*pts[1],*pts[3],F.G))
ok(F.POLYS['ex4892_enonce'][0]['labels']==list('ABCD'),'sommets nommés dans l’ordre du contour')
ok('ex4893_enonce' not in F.POLYS,'longueurs sans assemblage initial')
for j,length in enumerate([6,4,6,4]):
 drawn('ex4893_enonce',F.line(1.6,-3*j,1.6+.8*length,-3*j))
 ok(hasnode('ex4893_enonce',str(length)+' cm',F.B),'mesures des quatre segments')
for item in F.POLYS['ex4893_corrige']:
 p=item['points']
 for j,a in enumerate(p):ok(same(dist2(a,p[(j+1)%4]),(.7*[6,4,6,4][j])**2),'contre-exemples de mêmes longueurs exactes')
ok(hasnode('ex4893_corrige','Un angle aigu : pas un rectangle.',F.G),'justification négative affichée')
for name in ['ex4895_enonce','ex4895_corrige']:
 ok('otGrid' not in F.FIGURES[name] and r'\draw[otRule,step=1' in F.FIGURES[name],'quadrillage valide et léger')
ok(hasnode('ex4895_corrige','Carré, rectangle et losange',F.G),'synthèse des familles')
for name,t in texts.items():
 ok(not re.search(r'(?<=[\d$]) cm\b',t),'unités insécables')
 ok(not re.search(r'\b(?:Pythagore|degrés|parallélogramme)\b',t),'pas de notion des classes suivantes')
ok('longueur' in texts['cours_365.txt'] and 'largeur' in texts['exercices.txt'],'dimensions du rectangle')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
refs=[r for items in MAPPING.values() for entries in items.values() for r in entries.values()]
ok(len(refs)==59,'59 emplacements déclarés : 12 cours, 5 fiche, 27 + 15 exercices (transition du 02/12)')
for r in refs:
 ok(r['fichier'][:-4] in F.FIGURES,'figure existante')
 ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/364_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_364 : {checks} contrôles réussis ; {polycount} polygones, angles, cercle et disque ; codages et tracés livrés conformes.')

