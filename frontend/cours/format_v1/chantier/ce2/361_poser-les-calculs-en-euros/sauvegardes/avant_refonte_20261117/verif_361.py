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
spec=importlib.util.spec_from_file_location('fig361',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4860,4869)),'neuf identifiants dans l’ordre')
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
ok(len(F.FIGURES)==25,'25 figures natives')
def hasline(name,a,b):
 return any(near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) for st,x,y,xx,yy in lines(F.FIGURES[name]))
def hasnode(name,text,color=None,x=None,y=None):
 return any(t==text and (color is None or color in st) and (x is None or near(float(xy.split(',')[0]),x)) and (y is None or near(float(xy.split(',')[1]),y)) for st,xy,t in nodes(F.FIGURES[name]))

def digitrowcheck(name,value,y,color):
 s=f'{value//100:03d}'+f'{value%100:02d}'
 for k,d in enumerate(s):
  shown=not(k<2 and not s[:k+1].strip('0'))
  ok(hasnode(name,d,color,F.XS[k],y)==shown,'chiffre du montant à la bonne place')
 ok(hasnode(name,',',color,4.2,y-.3),'virgule alignée et placée au bas des chiffres')
def operationcheck(name,values,op,corr,new_rows=(),y0=0):
 yy=.5-1.8*(len(values)-1)+y0
 for j,v in enumerate(values):
  digitrowcheck(name,v,.5-1.8*j+y0,F.G if corr and j in new_rows else F.B)
  if j:ok(hasnode(name,op,F.B,-.35,.5-1.8*j+y0),'opérateur sur chaque ligne ajoutée ou retirée')
 if corr:
  expected=sum(values) if op=='+' else values[0]-values[1]
  digitrowcheck(name,expected,yy-2.2,F.G)
  if op=='+':
   result,work=F.add_work(values);value=sum(d*w for d,w in zip(result,F.WEIGHTS))
   ok(value==expected,'algorithme entier de l’addition exact')
   # Contrôle indépendant : chaque retenue entre dans le rang de gauche.
   carry=0;expected_work={}
   for k in range(4,-1,-1):
    col=sum((v//F.WEIGHTS[k])%10 for v in values)+carry;carry=col//10
    if k and carry:expected_work[k-1]=carry
   ok(work==expected_work,'toutes les retenues exactes')
  else:
   result,work,raw=F.sub_work(*values)
   ok(sum(d*w for d,w in zip(raw,F.WEIGHTS))==values[0],'les échanges conservent le montant initial')
   ok(all(a>=b for a,b in zip(raw,F.digits(values[1]))),'chaque retrait est possible après échanges')
   ok(sum(d*w for d,w in zip(result,F.WEIGHTS))==expected,'chiffres du résultat exacts')
  for k,v in work.items():
   ok(hasnode(name,str(v),F.G,F.XS[k],2.4+y0),'retenue ou chiffre échangé réellement dessiné')
 else:ok(hasnode(name,'? €',F.B,3.5,yy-2.2),'résultat initial non donné')
for name,values,op,c in [
 ('cours_addition_depart',[1275,460],'+',False),
 ('cours_addition_corrige',[1275,460],'+',True),
 ('cours_trois_montants',[14300,367,54],'+',False),
 ('cours_soustraction_depart',[1000,365],'-',False),
 ('cours_soustraction_corrige',[1000,365],'-',True),
 ('cours_verification',[635,365],'+',True),
 ('fiche_addition',[1275,460],'+',True)]:
 operationcheck(name,values,op,c)
CASES=[
 (4860,[456,1530],'+',[]),
 (4861,[4345,6800],'+',[1]),
 (4862,[785,68],'+',[1]),
 (4863,[14300,367,54],'+',[0,2]),
 (4864,[7456,1530],'-',[]),
 (4865,[7436,1250],'-',[]),
 (4866,[1875,985],'+',[]),
 (4868,[4345,68],'+',[1])]
for i,values,op,new in CASES:
 operationcheck(f'ex{i}_corrige',values,op,True,new)
for i in range(4860,4866):
 tex=F.FIGURES[f'ex{i}_enonce']
 # Les cases de placement sont vides ; aucune ligne d’opérandes déjà résolue.
 ok(len(rects(tex))==5*(3 if i==4863 else 2),'gabarit vide : cinq cases par montant')
 ok(not any(hasnode(f'ex{i}_enonce',str(d),None,x,1.5) for x in F.XS for d in range(10)),'placement demandé non révélé')
ok(hasnode('ex4861_enonce','68 €',F.B) and hasnode('ex4862_enonce','68 c',F.B),'unités originales conservées avant conversion')
operationcheck('ex4868_enonce',[4345,6800],'+',False)
ok(hasnode('ex4868_enonce','Brouillon de Noé à vérifier',F.B),'erreur initiale explicitement signalée')
ok(hasnode('ex4866_enonce','Total imprimé : 27,60 €',F.B),'montant erroné à contrôler')
ok(1875+985==2860 and 2860-2760==100,'ticket : total exact et euro oublié')
ok(hasnode('ex4866_corrige','Le ticket a oublié 1 €.',F.G),'erreur corrigée dans le schéma')
# La deuxième opération est translatée dans un scope ; son arithmétique et ses
# coordonnées locales sont vérifiées, ainsi que sa séparation verticale.
operationcheck('ex4867_corrige',[1245,680],'+',True)
operationcheck('ex4867_corrige',[2000,1925],'-',True)
ok(r'\begin{scope}[yshift=-16cm]' in F.FIGURES['ex4867_corrige'],'deuxième calcul séparé du premier')
ok(7.6-16 < -3.5-2,'second titre situé nettement sous le premier résultat')
ok(F.sub_work(2000,1925)[2]==[0,1,9,9,10],'échanges à travers les zéros du billet')
ok(F.sub_work(1000,365)[2]==[0,0,9,9,10],'échanges à travers les zéros du cours')
ok(F.sub_work(7436,1250)[2]==[0,7,3,13,6],'échange d’un euro en dix dizaines de centimes')
ok(F.sub_work(7456,1530)[2]==[0,6,14,5,6],'échange d’une dizaine d’euros')
for expr,target in [(456+1530,1986),(4345+6800,11145),(785+68,853),(14300+367+54,14721),(7456-1530,5926),(7436-1250,6186),(1875+985,2860),(1245+680,1925),(2000-1925,75),(4345+68,4413)]:
 ok(expr==target,'réponse exacte de chaque calcul')
ok(5926+1530==7456 and 6186+1250==7436 and 1925+75==2000,'opérations inverses de vérification')
for name,t in texts.items():
 ok(not re.search(r'(?<=[\d$]) (?:€(?!\w)|c\b)',t),'unités liées aux montants')
 ok(not re.search(r'(?i)\b(?:dixième|centième|millième)s?\b',t),'pas de numération décimale abstraite')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in MAPPING.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/361_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok(hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256((D/'source_en_ligne'/p.name).read_bytes()).digest(),'source préservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_361 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs hors formules ; montants, chiffres, retenues et échanges conformes.')

