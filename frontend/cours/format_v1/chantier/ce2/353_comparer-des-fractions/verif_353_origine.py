"""Comparaisons exactes et contrôle des représentations réellement livrées."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig353',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
for name,t in texts.items():ok(not re.search(r'(?<!\\)dfrac\{',t),f'{name} LaTeX intact')
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(title,b) for title,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4788,4797)),'neuf identifiants dans l’ordre')
ok(len(F.FIGURES)-len(F.NOUVELLES)==43,'43 figures')
for i,(title,body) in cases.items():
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type primaire')
 ok(len(re.findall(r'^## Question [1234] :',body,re.M))==4,f'{i} quatre corrigés')
 ok(body.count('::: methode')==4 and body.count('::: resultat')==4 and '::: retenir À retenir' in body,f'{i} méthodes, résultats et à retenir')
 stmt=body.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',stmt,re.M))==4,f'{i} quatre questions')
 ok('[IMAGE_1]' in stmt and '[IMAGE_2]' not in stmt,f'{i} figure initiale')
 ok('[IMAGE_2]' in body.split('Étapes:')[1],f'{i} figure corrigée')
 ok('::: attention Erreur fréquente' in body,f'{i} erreur explicitée')
 ok(F.G not in F.FIGURES[f'ex{i}_enonce'],f'{i} pas de réponse verte initiale')
 ok(F.G in F.FIGURES[f'ex{i}_corrige'],f'{i} conclusion ou positions vertes')

relations=0;equalities=0;products=0;symbols=0
def mathcheck(t,name):
 global relations,equalities,symbols
 for block in re.findall(r'\$([^$]+)\$',t):
  for a,d in re.findall(r'\\dfrac\{(\d+)\}\{(\d+)\}',block):ok(0<int(d)<=12 and 0<=int(a)<=int(d),f'{name} champ des fractions CE2')
  if block.strip() in ('<','>','='):
   symbols+=1;continue
  if not re.search('[<>=]',block):continue
  converted=re.sub(r'\\dfrac\{(\d+)\}\{(\d+)\}',r'(\1/\2)',block)
  parts=re.split(r'([<>=])',converted)
  ok(len(parts)>=3 and len(parts)%2==1,f'{name} chaîne interprétable')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1]);b=S.sympify(parts[j+1]);op=parts[j]
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte {a}{op}{b}')
   relations+=1;equalities+=op=='='
for name,t in texts.items():
 mathcheck(t,name)
 plain=re.sub(r'\$[^$]+\$','',t);plain=re.sub(r'^===.*$','',plain,flags=re.M)
 for m in re.finditer(r'(\d+(?:\s*[×+−÷]\s*\d+)+)\s*=\s*(\d+)',plain):
  expr=m[1].translate(str.maketrans({'×':'*','−':'-','÷':'/'}))
  ok(S.sympify(expr)==int(m[2]),f'{name} produit exact');products+=1
 raw_equals=re.sub(r'^===.*$','',t,flags=re.M).count('=')
 math_equals=sum(b.count('=') for b in re.findall(r'\$([^$]+)\$',t))
 plain_equals=plain.count('=')
 ok(raw_equals==math_equals+plain_equals,f'{name} toutes les égalités réparties')
 parsed=len(list(re.finditer(r'(\d+(?:\s*[×+−÷]\s*\d+)+)\s*=\s*(\d+)',plain)))
 ok(parsed==plain_equals,f'{name} toutes les égalités hors formules recalculées')
text_relations=relations
for name,tex in F.FIGURES.items():
 for sty,xy,t in nodes(tex):mathcheck(t,name)
figure_relations=relations-text_relations

EXPECTED={
4788:[(3,8,'given'),(3,4,'given'),(6,8,'rewrite')],
4789:[(5,12,'given'),(8,12,'given'),(7,10,'given'),(3,10,'given')],
4790:[(2,3,'given'),(2,9,'given'),(5,8,'given'),(5,12,'given'),(6,9,'rewrite')],
4791:[(2,5,'given'),(4,10,'rewrite'),(5,10,'given')],
4794:[(2,6,'given'),(1,3,'given'),(2,6,'rewrite')],
4795:[(3,5,'given'),(6,10,'rewrite'),(7,10,'given')],
4796:[(4,12,'given'),(4,6,'given'),(8,12,'rewrite')],
}
def barscheck(name,rows,corr):
 tex=F.FIGURES[name];rs=rects(tex)
 ok(len(rs)==sum(d for a,d,role in rows),f'{name} nombre total de cases')
 for j,(a,d,role) in enumerate(rows):
  cells=sorted([r for r in rs if abs(r[2]+2.8*j)<.000001],key=lambda r:r[1])
  ok(len(cells)==d,f'{name} nombre de parts rangée {j}')
  for k,(sty,x,y,xx,yy) in enumerate(cells):
   ok(abs(x-k*7.2/d)<.000002 and abs((xx-x)-7.2/d)<.000002,f'{name} part égale et contiguë {j}/{k}')
   ok(('fill=white' not in sty)==((role=='given' or corr) and k<a),f'{name} coloriage exact {j}/{k}')
   if role=='rewrite' and corr:ok(F.G in sty,f'{name} réécriture en vert')
  paint=sum(xx-x for sty,x,y,xx,yy in cells if 'fill=white' not in sty)
  target=Q(a,d) if role=='given' or corr else Q(0)
  ok(abs(paint/7.2-float(target))<.000003,f'{name} portion exacte')
  expected=F.fr(a,d) if role=='given' or corr else F.fr('?',d)
  ok(any(t==expected for sty,xy,t in nodes(tex)),f'{name} étiquette exacte')
for i,rows in EXPECTED.items():
 for suffix,c in [('enonce',False),('corrige',True)]:barscheck(f'ex{i}_{suffix}',rows,c)
for name,rows,c in [
 ('cours_memes_parts_enonce',[(2,7,'given'),(5,7,'given')],False),
 ('cours_memes_parts_corrige',[(2,7,'given'),(5,7,'given')],True),
 ('cours_meme_nombre',[(3,5,'given'),(3,10,'given')],True),
 ('cours_recouper',[(1,3,'given'),(2,6,'rewrite'),(5,6,'given')],True),
 ('fiche_comparaison',[(2,7,'given'),(5,7,'given')],True)]:barscheck(name,rows,c)

for prefix,points in [('cours_graduation',[(2,7),(5,7)]),('ex4792_corrige',[(1,2),(7,12),(2,3)]),('ex4793_corrige',[(1,4),(2,4),(3,4),(4,4)])]:
 tex=F.FIGURES[prefix];drawn=[float(x) for x in re.findall(r'\\fill\[otGreenDark\] \(([-.\d]+),0\) circle',tex)]
 ok(len(drawn)==len(points),f'{prefix} nombre de points')
 for x,(a,d) in zip(drawn,points):ok(abs(x-7.2*float(Q(a,d)))<.000001,f'{prefix} point {a}/{d} correctement placé')
 for a,d in points:ok(any(t==F.fr(a,d) and F.G in sty for sty,xy,t in nodes(tex)),f'{prefix} fraction attachée au point')
for i in (4792,4793):ok(r'\fill[otGreenDark]' not in F.FIGURES[f'ex{i}_enonce'],f'{i} points à placer non donnés')
ok(Q(1,2)<Q(7,12)<Q(2,3),'encadrement indépendant')
ok([Q(1,4),Q(2,4),Q(3,4),Q(4,4)]==sorted([Q(1,4),Q(3,4),Q(2,4),Q(4,4)]),'rangement indépendant')
ok(Q(2,6)==Q(1,3),'portions de gâteaux égales')
ok(Q(3,5)==Q(6,10)<Q(7,10),'coloriages comparés')
ok(1-Q(3,5)==Q(4,10)>Q(3,10)==1-Q(7,10),'blancs dans le sens inverse')
ok(Q(4,12)<Q(4,6)==Q(8,12),'affirmation de Noé réfutée')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in M.items():
 for ident,refs in items.items():
  for pos,ref in refs.items():
   ok(len(ref['alt'])>=15,'alternative descriptive')
   ok(ref['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
for p in (D/'sauvegardes/353_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source initiale conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_353 : {checks} contrôles réussis ; {text_relations} relations des textes, {figure_relations} des figures, {products} produits ; parts, recoupages et placements conformes.')
