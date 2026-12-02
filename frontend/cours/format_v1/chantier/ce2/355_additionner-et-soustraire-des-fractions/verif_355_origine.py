"""Calculs exacts, équations à trou et portions réellement représentées."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0;unknowns=0
MATH=re.compile(r'\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$')
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig355',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4806,4815)),'neuf identifiants dans l’ordre')
for i,(title,b) in cases.items():
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type primaire')
 ok(len(re.findall(r'^## Question [1234] :',b,re.M))==4,f'{i} quatre corrections')
 ok(b.count('::: methode')==4 and b.count('::: resultat')==4 and '::: retenir À retenir' in b,f'{i} méthodes, résultats et à retenir')
 statement=b.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',statement,re.M))==4,f'{i} quatre questions')
 ok('[IMAGE_1]' in statement and '[IMAGE_2]' not in statement,f'{i} figure initiale')
 ok('[IMAGE_2]' in b.split('Étapes:')[1],f'{i} figure corrigée')
 ok('::: attention Erreur fréquente' in b,f'{i} erreur explicitée')
 ok(F.G not in F.FIGURES[f'ex{i}_enonce'],f'{i} pas de résultat vert initial')
 ok(F.G in F.FIGURES[f'ex{i}_corrige'],f'{i} compléments verts')
def mathcheck(t,name):
 global relations,unknowns
 for match in MATH.finditer(t):
  block=match[1] if match[1] is not None else match[2]
  for a,d in re.findall(r'\\dfrac\{(\d+)\}\{(\d+)\}',block):
   ok(0<int(d)<=12 and 0<=int(a)<=int(d),f'{name} fractions au plus égales à un')
  if not re.search('[<>=]',block):continue
  text=re.sub(r'\\dfrac\{(\d+)\}\{(\d+)\}',r'(\1/\2)',block)
  text=text.replace(r'\ldots','X')
  for token in [r'\begin{aligned}',r'\end{aligned}','&',r'\\']:text=text.replace(token,'')
  text=text.strip().rstrip('.')
  if 'X' in text:unknowns+=1
  text=re.sub(r'([0-9)])u',r'\1*u',text)
  parts=re.split(r'([<>=])',text)
  ok(len(parts)%2==1,f'{name} relation interprétable')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1],locals={'u':S.Integer(1),'X':S.Rational(1,8)})
   b=S.sympify(parts[j+1],locals={'u':S.Integer(1),'X':S.Rational(1,8)})
   op=parts[j]
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte {block}');relations+=1
for name,t in texts.items():
 ok(not re.search(r'(?<!\\)dfrac\{',t),f'{name} LaTeX intact')
 mathcheck(t,name)
 plain=MATH.sub('',t);plain=re.sub(r'^===.*$','',plain,flags=re.M);parsed=0
 for m in re.finditer(r'(\d+(?:\s*[×+−÷]\s*\d+)+)\s*=\s*(\d+)',plain):
  expr=m[1].translate(str.maketrans({'×':'*','−':'-','÷':'/'})).replace('\u00a0',' ')
  ok(S.sympify(expr)==int(m[2]),f'{name} calcul entier exact');calculs+=1;parsed+=1
 ok(parsed==plain.count('='),f'{name} toutes les égalités hors formules vérifiées')
textrels=relations
for name,tex in F.FIGURES.items():
 for sty,xy,t in nodes(tex):mathcheck(t,name)
figrels=relations-textrels
ok(unknowns==2,'deux équations à trou résolues')
ok(len(F.FIGURES)-len(F.NOUVELLES)==42,'42 figures')
# a, d, début du groupe compté, connu/nouveau, préfixe connu colorié.
def r(a,d,new=False,start=0,prefix=False):return (a,d,start,new,prefix)
EXPECTED={
4806:([r(3,12),r(5,12)],[r(8,12,True)]),
4807:([r(9,10),r(4,10)],[r(5,10,True)]),
4808:([r(1,3),r(1,6),r(5,6)],[r(2,6,True),r(3,6,True)]),
4809:([r(1,2),r(5,8),r(3,4)],[r(4,8,True),r(6,8,True)]),
4810:([r(1,12),r(1,3),r(1,4)],[r(4,12,True),r(3,12,True),r(8,12,True)]),
4811:([r(3,4)],[r(1,4,True,3,True),r(3,12,True,9,True)]),
4812:([r(1,4),r(3,8)],[r(2,8,True),r(5,8,True),r(3,8,True,5,True)]),
4813:([r(1,1),r(1,3),r(1,6)],[r(4,6,True),r(3,6,True)]),
4814:([r(1,2),r(1,4)],[r(2,4,True),r(3,4,True)]),
}
def barscheck(name,rows):
 tex=F.FIGURES[name];rs=rects(tex)
 ok(len(rs)==sum(d for a,d,start,new,prefix in rows),f'{name} nombre de parts')
 for j,(a,d,start,new,prefix) in enumerate(rows):
  cells=[x for x in rs if near(x[2],-3.3*j)]
  ok(len(cells)==d,f'{name} rangée {j} partagée en {d}')
  color=F.G if new else F.B;counted=0;prefixcount=0
  for k,(sty,x,y,xx,yy) in enumerate(cells):
   ok(near(x,k*7.2/d) and near(xx-x,7.2/d) and near(yy-y,.7),f'{name} parts égales et contiguës {j}/{k}')
   focus=start<=k<start+a
   fill=color+'!15' if focus else (F.B+'!15' if prefix and k<start else 'white')
   ok('fill='+fill+',' in sty,f'{name} coloriage de chaque part {j}/{k}')
   counted+=focus;prefixcount+=prefix and k<start
  ok(counted==a and (not prefix or prefixcount==start),f'{name} quantité comptée exacte')
  ok(any(t==F.fr(a,d) and color in sty and near(float(xy.split(',')[1]),-3.3*j+.35) for sty,xy,t in nodes(tex)),f'{name} bonne fraction à la bonne rangée')
  if prefix:ok(start+a==d,f'{name} reste et quantité connue reconstituent le tout')
for i,(inputs,extras) in EXPECTED.items():
 barscheck(f'ex{i}_enonce',inputs);barscheck(f'ex{i}_corrige',inputs+extras)
pair=[r(1,2),r(1,4)];add=[r(5,8),r(2,8)]
for name,rows in [
 ('cours_reunir_enonce',pair),
 ('cours_reunir_corrige',pair+[r(2,4,True),r(3,4,True)]),
 ('cours_addition',add+[r(7,8,True)]),
 ('cours_soustraction',[r(7,10),r(2,10),r(5,10,True)]),
 ('cours_recouper',[r(3,4),r(1,2),r(2,4,True),r(1,4,True)]),
 ('cours_complement',[r(5,6),r(1,6,True,5,True)]),
 ('fiche_addition',add+[r(7,8,True)])]:barscheck(name,rows)
ok(Q(3,12)+Q(5,12)==Q(8,12)==Q(2,3),'douzièmes réunis')
ok(Q(9,10)-Q(4,10)==Q(1,2),'dixièmes retirés')
ok(Q(1,3)+Q(1,6)==Q(5,6)-Q(1,3)==Q(1,2),'deux calculs même résultat')
ok(Q(5,8)-Q(1,2)==Q(3,4)-Q(5,8)==Q(1,8),'deux morceaux manquants')
ok(Q(1,12)+Q(1,3)+Q(1,4)==Q(2,3),'trois portions')
ok(1-Q(3,4)==Q(1,4)==Q(3,12),'partie verte complémentaire')
ok(1-Q(1,4)-Q(3,8)==Q(3,8),'reste du gâteau')
ok(1-Q(1,3)==Q(4,6) and 1-Q(1,3)-Q(1,6)==Q(1,2),'deux coupes successives')
ok(Q(1,2)+Q(1,4)==Q(3,4)!=Q(2,6),'erreur de Noé réfutée')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in M.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/355_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_355 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs entiers, {unknowns} équations à trou ; partages et portions conformes.')
