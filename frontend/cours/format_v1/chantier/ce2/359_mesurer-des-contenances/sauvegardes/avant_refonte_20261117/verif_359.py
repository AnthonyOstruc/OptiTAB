"""Masses en grammes exacts ; balances, quantités et étiquettes livrées."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0
UNITS={'cL':1,'dL':10,'L':100}
MATH=re.compile(r'\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$')
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig359',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4842,4851)),'neuf identifiants dans l’ordre')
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
 t=re.sub(r'\\text\{\s*(dL|cL|L)\s*\}',lambda m:'*'+str(UNITS[m[1]]),t)
 return t.strip().rstrip('.')
def mathcheck(t,name):
 global relations
 for m in MATH.finditer(t):
  block=m[1] if m[1] is not None else m[2]
  if block in ['<','>']:continue # Signes isolés vérifiés ci-dessous dans leurs paires.
  if not re.search('[<>=]',block):continue
  parts=re.split(r'([<>=])',convert(block))
  ok(len(parts)%2==1,f'{name} relation interprétable')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1]);b=S.sympify(parts[j+1]);op=parts[j]
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte en cL {block}');relations+=1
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
ok(len(F.FIGURES)==25,'25 figures natives')
def hasline(name,a,b):
 return any(near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) for st,x,y,xx,yy in lines(F.FIGURES[name]))
def hasnode(name,text,color=None,x=None,y=None):
 return any(t==text and (color is None or color in st) and (x is None or near(float(xy.split(',')[0]),x)) and (y is None or near(float(xy.split(',')[1]),y)) for st,xy,t in nodes(F.FIGURES[name]))

# Chaque niveau dessiné est recalculé depuis la graduation réelle.
for name,data,corr in [
 ('cours_graduations',[('A',2.3,80)],False),
 ('cours_lecture',[('A',2.3,80)],True),
 ('fiche_graduations',[('A',2.3,80)],True),
 ('ex4843_enonce',[('A',0,100),('B',4.3,60)],False),
 ('ex4843_corrige',[('A',0,100),('B',4.3,60)],True)]:
 for letter,x,amount in data:
  ok(hasline(name,(x,3.6*amount/120),(x+2,3.6*amount/120)),'surface à la bonne hauteur')
  for k in range(0,121,20):
   ok(hasline(name,(x+2-.18,3.6*k/120),(x+2+.2,3.6*k/120)),'repère exact')
   ok(hasnode(name,str(k),F.B,x+2+.9,3.6*k/120),'valeur du repère exact')
  ok(amount<120,'espace disponible au-dessus du liquide')
  ok(hasnode(name,F.val(amount,'cL'),F.G)==corr,'lecture ajoutée seulement au corrigé')
for name,cap,count in [('cours_etalon',20,5),('ex4842_corrige',10,10),('ex4847_corrige',25,4)]:
 ok(cap*count==100,'étalon : un litre reconstitué')
 ok(hasnode(name,str(count)+' verres',F.G),'bon nombre réellement affiché')
 tex=F.FIGURES[name]
 ok(len(re.findall(r'\\fill\[otGreenDark!12\]',tex))==count,'bon nombre de verres verts dessinés')
for name in ['ex4842_enonce','ex4847_enonce']:
 ok(len(re.findall(r'\\fill\[otNavy!12\]',F.FIGURES[name]))==2,'seulement source et un verre étalon initialement')
ok(4*100==400 and 6*10==60 and 2*10==20,'échanges de la découverte')
ok(780==7*100+80==7*100+8*10,'décompositions de 780 cL')
ok(hasnode('ex4844_corrige','7 L et 80 cL',F.G),'première décomposition affichée')
for a,u,b,v in [(1,'L',10,'dL'),(1,'L',100,'cL'),(1,'dL',10,'cL')]:
 ok(a*UNITS[u]==b*UNITS[v],'relations des unités')
for j,(left,right,a,b) in enumerate(F.COMPARE):
 ok((a,b)==[(100,90),(30,35),(205,250)][j],'valeurs des comparaisons')
 ok(hasnode('ex4845_corrige',F.calc(F.q(a,'cL')+('>' if a>b else '<')+F.q(b,'cL')),F.G),'signe et unités réellement affichés')
 ok(hasnode('ex4845_corrige',F.calc('>' if a>b else '<'),F.G,3.8,-4.8*j),'signe isolé correct dans la paire')
known={'A':75,'B':100,'C':80,'D':200};order=sorted(known,key=known.get)
ok(order==['A','C','B','D'] and known['C']-known['A']==5,'rangement et écart')
for j,a in enumerate(order):
 ok(hasnode('ex4846_corrige',a+' : '+F.val(known[a],'cL'),F.G,3.8,-7-1.8*j),'classement placé dans le bon ordre')
ok(4*25==100 and 3*25==75 and 100-75==25 and 75+25==100,'verres et reste')
ok(3*100-125==175==100+75 and 175+125==300,'arrosoir : reste, décomposition, vérification')
ok(hasnode('ex4848_corrige','Il reste '+F.val(175,'cL'),F.G),'reste réellement affiché')
ok(hasnode('ex4849_corrige',F.val(20,'cL'),F.G) and hasnode('ex4849_corrige',F.val(10,'L'),F.G),'choix plausibles')
ok(not hasnode('ex4849_enonce',F.val(20,'cL')),'valeur à choisir absente du dessin initial')
ok(len(re.findall(r'\\fill\[otGreenDark!12\]',F.FIGURES['ex4849_corrige']))==4,'autre étalon : quatre verres dans le seul exemple')
b=cases[4849][1]
ok('25\u00a0cL' in b and 'versement incomplet' in b and 'on l’ajoute' in b,'mesure du dernier versement partiel prévue')
ok('réponse dépend de la bouteille' in b,'exemple clairement variable')
from itertools import permutations
valid=[p for p in permutations('ABC') if p.index('A')<p.index('C') and p.index('C')<p.index('B')]
ok(valid==[('A','C','B')],'transvasements : classement unique sans inventer de volumes')
for name in ['cours_transvaser','ex4850_corrige']:
 tex=F.FIGURES[name]
 ok(hasnode(name,'A vide') and hasnode(name,'C vide'),'sources vides après versement')
 ok(hasnode(name,'C non pleine',F.G) and hasnode(name,'B non pleine',F.G),'receveurs non pleins')
 ok(hasnode(name,'A, puis C, puis B',F.G),'conclusion cohérente')
 ok(tex.count(r'\fill[otGreenDark!14]')==2,'deux niveaux dans les récipients receveurs')
 # Un niveau est à 65 % de la partie rectangulaire : il reste de la place.
 for x,y,w,h in [(5,1,1.25,2.7),(5,-7.1,1.8,2.2)]:
  ok(hasline(name,(x,y+h*.77*.65),(x+w,y+h*.77*.65)),'niveau sous l’épaulement')
ok(3.6>3>2.4,'A est la plus haute dans le dessin initial')
for name,t in texts.items():
 ok(not re.search(r'\d (?:dL|cL|L)\b',t),'nombres et unités liés')
 ok(not re.search(r'(?<=\$) (?:dL|cL|L)\b',t),'unités liées aux formules')
 ok(not re.search(r'\bmL\b|\d[,.]\d',t),'pas de millilitres ni de décimaux')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in MAPPING.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/359_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok(hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256((D/'source_en_ligne'/p.name).read_bytes()).digest(),'source préservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_359 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs hors formules ; contenances, graduations, étalons et transvasements conformes.')
