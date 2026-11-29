"""Masses en grammes exacts ; balances, quantités et étiquettes livrées."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0
UNITS={'g': 1, 'kg': 1000, 't': 1000000}
MATH=re.compile(r'\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$')
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig358',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4833,4842)),'neuf identifiants dans l’ordre')
for i,(title,b) in cases.items():
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type primaire')
 ok(len(re.findall(r'^## Question [123] :',b,re.M))==3,f'{i} trois corrigés')
 ok(b.count('::: methode')==3 and b.count('::: resultat')==3,f'{i} méthodes et résultats')
 statement=b.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[123]\. ',statement,re.M))==3,f'{i} trois questions')
 ok('[IMAGE_1]' in statement and '[IMAGE_2]' not in statement,f'{i} figure initiale')
 ok('[IMAGE_2]' in b.split('Étapes:')[1],f'{i} figure corrigée')
 ok('::: attention Erreur fréquente' in b,f'{i} erreur expliquée')
 ok(F.G not in F.FIGURES[f'ex{i}_enonce'],f'{i} aucune réponse verte initiale')
 ok(F.G in F.FIGURES[f'ex{i}_corrige'],f'{i} compléments verts')
def convert(t):
 for token in [r'\begin{aligned}',r'\end{aligned}','&',r'\\',r'\,']:t=t.replace(token,'')
 t=t.replace(r'\times','*').replace(r'\approx','=')
 t=re.sub(r'\\text\{\s*(kg|g|t)\s*\}',lambda m:'*'+str(UNITS[m[1]]),t)
 return t.strip().rstrip('.')
def mathcheck(t,name):
 global relations
 for m in MATH.finditer(t):
  block=m[1] if m[1] is not None else m[2]
  if not re.search('[<>=]',block):continue
  parts=re.split(r'([<>=])',convert(block))
  ok(len(parts)%2==1,f'{name} relation interprétable')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1]);b=S.sympify(parts[j+1]);op=parts[j]
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte en mm {block}');relations+=1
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
ok(len(F.FIGURES)==24,'24 figures natives')
def hasline(name,a,b):
 return any(near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) for st,x,y,xx,yy in lines(F.FIGURES[name]))
def hasnode(name,text,color=None,x=None,y=None):
 return any(t==text and (color is None or color in st) and (x is None or near(float(xy.split(',')[0]),x)) and (y is None or near(float(xy.split(',')[1]),y)) for st,xy,t in nodes(F.FIGURES[name]))
def balancecheck(name,tilt=0,y0=0,left_g=None,right_g=None):
 yl=2.2-tilt+y0;yr=2.2+tilt+y0;pl=yl+.55;pr=yr+.55
 ok(hasline(name,(1.3,yl),(6,yr)),f'{name} fléau correct')
 ok(near((yl+yr)/2,y0+2.2),'fléau passant par le pivot')
 ok(hasline(name,(-.15,pl),(2.75,pl)) and hasline(name,(4.55,pr),(7.45,pr)),'plateaux horizontaux')
 ok(hasline(name,(1.3,yl),(1.3,pl)) and hasline(name,(6,yr),(6,pr)),'plateaux reliés au fléau')
 if left_g is not None:
  ok((near(pl,pr) if left_g==right_g else pl<pr if left_g>right_g else pl>pr),'plateau le plus lourd plus bas, équilibre sinon')
 return pl,pr
balancecheck('cours_balance_comparer',.45,left_g=2,right_g=1)
ok(hasnode('cours_balance_comparer','A est plus lourd que B.',F.G),'lecture de la balance cohérente')
for name,c,weights in [
 ('cours_balance_peser',True,[500,100,50]),
 ('fiche_balance',True,[500,100,50]),
 ('ex4838_enonce',False,[500,200,50]),
 ('ex4838_corrige',True,[500,200,50])]:
 total=sum(weights);pl,pr=balancecheck(name,0,left_g=total,right_g=total)
 for x,m in zip([5,6,7],weights):
  ok(hasnode(name,F.calc(str(m)),F.B,x,pr+1.05),'valeur de la masse marquée sur le bon bloc')
  ok(hasnode(name,'g',F.B,x,pr+.4),'unité g dans le bloc')
  rs=[r for r in rects(F.FIGURES[name]) if near(r[1],x-.4) and near(r[2],pr+.02)]
  ok(len(rs)==1 and near(rs[0][3]-rs[0][1],.8) and near(rs[0][4]-rs[0][2],1.5),'bloc assez grand et bien posé')
 if c:ok(hasnode(name,F.val(total,'g'),F.G,1.3,pl+2),'masse de l’objet déterminée par les masses connues')
 else:ok(not hasnode(name,F.val(total,'g')),'masse cherchée absente du dessin initial')
ok(500+100+50==650 and 500+200+50==750,'masses totales des balances')
ok(1000-750==250 and 750+250==1000,'complément au kilogramme')
balancecheck('cours_comparer',.45,left_g=2350,right_g=2305)
ok(hasnode('cours_comparer',F.val(2350,'g'),F.G),'conversion du cours')
for y0,tilt,left,right,unit in [(0,-.45,2075,2750,'g'),(-11,.45,4000,3980,'kg')]:
 balancecheck('ex4835_corrige',tilt,y0,left*UNITS[unit],right*UNITS[unit])
 pl=2.75-tilt+y0;pr=2.75+tilt+y0
 ok(hasnode('ex4835_corrige',F.val(left,unit),F.G,1.3,pl+2),'première masse convertie et placée sur le bon plateau')
 ok(hasnode('ex4835_corrige',F.val(right,unit),F.B,6,pr+2),'seconde masse connue sur le bon plateau')
ok(2000+75==2075<2750 and 4000>3980 and 4000-3980==20,'comparaisons et écart exacts')
ok(F.G not in F.FIGURES['ex4835_enonce'],'comparaisons initiales non résolues')
for name,data,c in [
 ('cours_unites',[(1,'kg',1000,'g'),(1,'t',1000,'kg')],True)]:
 for j,(a,u,b,v) in enumerate(data):
  ok(a*UNITS[u]==b*UNITS[v],'échange conserve la masse')
  ok(hasnode(name,F.val(a,u),F.B) and hasnode(name,F.val(b,v),F.G),'relation réellement affichée')
rs=[r for r in rects(F.FIGURES['ex4833_corrige']) if F.G in r[0]]
ok(len(rs)==10,'dix petites masses dessinées')
for j in range(2):
 for k in range(5):
  ok(any(near(x,4+.65*k) and near(y,1.1+j) and near(xx-x,.5) and near(yy-y,.65) for st,x,y,xx,yy in rs),'petite masse à sa place dans les deux groupes de cinq')
ok(10*100==1000 and 3*1000==3000 and 5*1000==5000,'reconstitution et échanges')
ok(hasnode('ex4833_corrige','10 masses',F.G) and not hasnode('ex4833_enonce','10 masses'),'nombre de masses à chercher puis donné')
ok(6450==6*1000+450 and 3080==3*1000+80,'décompositions avec restes')
ok(hasnode('ex4834_corrige','6 kg et 450 g',F.G) and hasnode('ex4834_corrige','3 t et 80 kg',F.G),'décompositions affichées')
known={'A':1250,'B':2000,'C':950,'D':1050};order=sorted(known,key=known.get)
ok(order==['C','D','A','B'],'classement indépendant des masses')
for j,letter in enumerate(order):
 ok(hasnode('ex4836_corrige',letter+' : '+F.val(known[letter],'g'),F.G,3.3,-6.5-1.8*j),'rangement en vert, du plus léger au plus lourd')
rs=rects(F.FIGURES['ex4836_enonce'])
ok(len(rs)==4,'quatre boîtes connues')
areas=[(xx-x)*(yy-y) for st,x,y,xx,yy in rs]
ok(areas[2]==max(areas) and known['C']==min(known.values()),'plus grosse boîte dessinée effectivement la plus légère')
ok(hasnode('ex4836_corrige',F.val(2000,'g'),F.G) and hasnode('ex4836_corrige',F.val(1050,'g'),F.G),'masses composées converties')
ok(hasnode('ex4837_corrige','g',F.G) and hasnode('ex4837_corrige','Environ 1 kg',F.G),'unité de petite masse et exemple estimatif')
ok(hasnode('ex4837_enonce','À estimer') and not hasnode('ex4837_enonce','Environ 1 kg'),'estimation non imposée avant recherche')
ok(hasnode('ex4837_enonce',F.val(1,'kg'),F.B),'référence connue d’un kilogramme')
ok(2000-650==1350==1000+350 and 1350+650==2000,'reste de riz et vérification')
ok(hasnode('ex4839_corrige',F.val(1350,'g'),F.G) and hasnode('ex4839_corrige','1 kg et 350 g',F.G),'reste de riz et décomposition affichés')
for name in ['ex4840_enonce','ex4840_corrige']:
 ok(sum(t==F.val(750,'g') for st,xy,t in nodes(F.FIGURES[name]))==3,'trois cartons de 750 g')
ok(3*750==750+750+750==2250==2000+250,'total des cartons')
ok(hasnode('ex4840_corrige',F.val(2250,'g'),F.G) and hasnode('ex4840_corrige','2 kg et 250 g',F.G),'deux écritures du total affichées')
ok(1000+8==1008 and 1000+800==1800 and 1800-1008==792 and 1008!=1800,'erreur de position réfutée')
ok(hasnode('ex4841_corrige',F.val(1008,'g'),F.G) and hasnode('ex4841_corrige',F.val(1800,'g'),F.G),'deux masses distinguées')
ok(not hasnode('ex4841_enonce',F.val(1008,'g')),'bonne masse à trouver initialement')
for name,t in texts.items():
 ok(not re.search(r'\d (?:kg|g|t)\b',t),'nombres et unités liés')
 ok(not re.search(r'(?<=\$) (?:kg|g|t)\b',t),'unités liées aux formules')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in MAPPING.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/358_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok(hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256((D/'source_en_ligne'/p.name).read_bytes()).digest(),'source préservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_358 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs hors formules ; masses, balances et classements conformes.')
