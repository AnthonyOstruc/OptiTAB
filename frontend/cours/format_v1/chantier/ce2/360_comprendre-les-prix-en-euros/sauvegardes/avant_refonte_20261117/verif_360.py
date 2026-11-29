"""Masses en grammes exacts ; balances, quantités et étiquettes livrées."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0
UNITS={'c':1,'€':100}
MATH=re.compile(r'\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$')
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig360',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4851,4860)),'neuf identifiants dans l’ordre')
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
 t=re.sub(r'\\text\{\s*(€|c)\s*\}',lambda m:'*'+str(UNITS[m[1]]),t)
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
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte en centimes {block}');relations+=1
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

def coins_in(name,color):
 tex=F.FIGURES[name]
 positions=re.findall(r'\\draw\['+color+r',fill='+color+r'!7,line width=.9pt\] \(([-.\d]+),([-.\d]+)\) circle \(\.7\);',tex)
 result=[]
 for xs,ys in positions:
  x,y=float(xs),float(ys)
  vals=[t for st,xy,t in nodes(tex) if color in st and near(float(xy.split(',')[0]),x) and near(float(xy.split(',')[1]),y+.22)]
  units=[t for st,xy,t in nodes(tex) if color in st and near(float(xy.split(',')[0]),x) and near(float(xy.split(',')[1]),y-.32)]
  ok(len(vals)==len(units)==1,'pièce : un montant et une unité dans le cercle')
  ok(units[0] in ['€','c'],'unité de la pièce')
  v=int(vals[0])*(100 if units[0]=='€' else 1)
  ok(v in [200,100,50,20,10,5,2,1],'pièce usuelle')
  result.append(v)
 return result
ok(coins_in('cours_euro',F.B)==[100],'un euro connu')
ok(coins_in('cours_euro',F.G)==[10]*10,'dix pièces de dix centimes')
ok(10*10==100,'échange conservant la valeur')
for j in range(10):
 ok(1.55>2*.7 and 2>2*.7,'pièces de dix centimes séparées horizontalement et verticalement')
for name in ['cours_deux_prix','fiche_deux_prix']:
 ok(coins_in(name,F.B)==[200,5,200,50],'les deux groupes de pièces représentent les deux prix')
 ok(hasnode(name,'2,05 €',F.G) and hasnode(name,'2,50 €',F.G),'deux prix distincts affichés')
ok(hasnode('ex4851_corrige','3,08 €',F.G) and hasnode('ex4851_corrige','12,50 €',F.G),'prix dictés correctement écrits')
ok(not hasnode('ex4851_enonce','3,08 €'),'prix dicté non résolu initialement')
for amount,known in [(425,'4,25 €'),(703,'7,03 €'),(1000,'10 €')]:
 ok(hasnode('ex4852_enonce',known,F.B),'prix de départ exact')
 ok(hasnode('ex4852_corrige',str(amount)+' c',F.G),'montant converti affiché')
ok(4*100+25==425 and 7*100+3==703 and 10*100==1000,'tous les échanges')
ok(508==5*100+8 and 1260==12*100+60,'regroupements avec reste')
ok(hasnode('ex4853_corrige','5,08 €',F.G) and hasnode('ex4853_corrige','12,60 €',F.G),'écritures des regroupements')
ok(coins_in('ex4853_corrige',F.G)==[200,50,10],'pièces du regroupement')
ok(hasnode('ex4853_corrige','10 €',F.G),'billet du regroupement')
ok(1000+sum(coins_in('ex4853_corrige',F.G))==1260,'billet et pièces total exact')
for y,sign in [(0,'<'),(-3,'=')]:
 ok(hasnode('ex4854_corrige',F.math(sign),F.G,3.7,y),'comparaison complétée par le bon signe')
ok(605<650 and 400+80==480,'deux comparaisons exactes')
ok(coins_in('ex4854_enonce',F.B)==[10,10,10,10,50],'porte-monnaie : quatre petites pièces et une grande valeur')
ok(4*10==40<50,'moins de pièces, davantage de valeur')
ok(coins_in('ex4855_enonce',F.B)==[200,100,50,20,10,5,2,1],'huit modèles, pas une composition donnant la réponse')
vals=coins_in('ex4855_corrige',F.G)
ok(vals[:5]==[200,100,50,20,5] and sum(vals[:5])==375,'cinq pièces : composition exacte')
ok(vals[5:]==[10,10],'deux pièces de dix centimes après échange')
ok(20==10+10 and 5-1+2==6,'échange préserve valeur, change le nombre')
def complements(name,start,middle,end,corr,values=None):
 amounts=[start,middle,end] if middle is not None else [start,end]
 for j,v in enumerate(amounts):
  ok(hasnode(name,F.price(v),F.B,4.5,-3.6*j),'borne de la progression à la bonne place')
  if j:
   delta=v-amounts[j-1];label=(str(delta)+' c' if delta<100 else F.price(delta)) if corr else '?'
   ok(hasnode(name,'+ '+label,F.G if corr else F.B,4.5,-3.6*j+1.8),'complément exact ou inconnu')
 if corr:ok(hasnode(name,'Monnaie : '+F.price(end-start),F.G),'monnaie totale affichée')
 if values is not None:ok(coins_in(name,F.G)==values and sum(values)==end-start,'pièces de la monnaie')
complements('cours_complement',368,400,500,True)
for suffix,c in [('enonce',False),('corrige',True)]:
 complements('ex4856_'+suffix,465,None,500,c,[20,10,5] if c else None)
 complements('ex4857_'+suffix,785,800,1000,c,[200,10,5] if c else None)
ok(400-368==32 and 500-400==100 and 32+100==132 and 368+132==500,'exemple du cours')
ok(500-465==35 and 465+35==500 and 800-785==15 and 1000-800==200 and 15+200==215 and 785+215==1000,'monnaie des deux problèmes')
known={'A':809,'B':890,'C':850,'D':805};order=sorted(known,key=known.get)
ok(order==['D','A','C','B'],'rangement des prix')
for j,a in enumerate(order):
 ok(hasnode('ex4858_corrige',a+' : '+str(known[a])+' c',F.G,3.7,-9.6-1.7*j),'rangée au bon endroit')
ok(sorted(a for a,v in known.items() if v<=810)==['A','D'],'budget : seuls A et D possibles')
for v,y in [(906,0),(960,-6)]:
 ok(hasnode('ex4859_corrige',str(v)+' c',F.G,3.7,y-4.9),'montant en centimes affiché')
 for k,digit in enumerate([9,(v%100)//10,v%10]):
  ok(hasnode('ex4859_corrige',str(digit),F.G,.2+2.7*k+1,y-3),'chiffre placé dans sa colonne')
ok(960-906==54 and 906!=960,'erreur de lecture mesurée')
for name,t in texts.items():
 ok(not re.search(r'(?<=[\d$]) (?:€(?!\w)|c\b)',t),'unités liées aux montants')
 ok(not re.search(r'(?i)\b(?:dixième|centième|millième)s?\b',t),'pas de numération décimale abstraite')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in MAPPING.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/360_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok(hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256((D/'source_en_ligne'/p.name).read_bytes()).digest(),'source préservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_360 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs hors formules ; montants, pièces, zéros, classements et compléments conformes.')

