"""Fractions exactes, partages et coloriages réellement dessinés."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig352',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def rectangles(tex):
 return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
for name,t in texts.items():ok(not re.search(r'(?<!\\)dfrac\{',t),f'{name} commandes LaTeX intactes')
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',body,re.M)[1]):(title,body) for title,body in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4779,4788)),'neuf identifiants conservés dans l’ordre')
ok(len(F.FIGURES)-len(F.NOUVELLES)==42,'42 figures')
for i,(title,body) in cases.items():
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type primaire')
 ok(len(re.findall(r'^## Question [1234] :',body,re.M))==4,f'{i} quatre corrigés')
 ok(body.count('::: methode')==4 and body.count('::: resultat')==4 and '::: retenir À retenir' in body,f'{i} méthodes, résultats et à retenir')
 stmt=body.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',stmt,re.M))==4,f'{i} quatre questions')
 ok('[IMAGE_1]' in stmt and '[IMAGE_2]' not in stmt,f'{i} figure initiale')
 ok('[IMAGE_2]' in body.split('Étapes:')[1],f'{i} figure complétée')
 ok('::: attention Erreur fréquente' in body,f'{i} erreur explicitée')
 ok(F.G not in F.FIGURES[f'ex{i}_enonce'],f'{i} aucune réponse verte initialement')
 ok(F.G in F.FIGURES[f'ex{i}_corrige'],f'{i} corrigé complété en vert')

def convert(t):
 t=re.sub(r'\\dfrac\{(\d+|\?)\}\{(\d+)\}',r'(\1/\2)',t)
 return t.replace('$','').replace(r'\,','')
ATOM=r'(?:\(\d+/\d+\)|\d+)'
def check_equalities(t,name):
 count=missing=0;t=convert(t)
 for line in t.splitlines():
  for m in re.finditer('=',line):
   left=re.search(r'('+ATOM+r'(?:\s*[+−×÷]\s*'+ATOM+r')*)\s*$',line[:m.start()])
   right=re.match(r'\s*('+ATOM+r')',line[m.end():])
   if not right and re.match(r'\s*\(\?/\d+\)',line[m.end():]):
    ok(name=='exercices.txt' and bool(left),'égalité à compléter explicitement prévue');missing+=1;continue
   ok(bool(left and right),f'{name} égalité interprétée : {line}')
   def value(s):return S.sympify(s.translate(str.maketrans({'−':'-','×':'*','÷':'/'})))
   ok(value(left[1])==value(right[1]),f'{name} égalité exacte {left[1]}={right[1]}');count+=1
 return count,missing
eqs=missing=0
for name,t in texts.items():
 a,b=check_equalities(re.sub(r'^===.*$','',t,flags=re.M),name);eqs+=a;missing+=b
 for a,d in re.findall(r'\\dfrac\{(\d+)\}\{(\d+)\}',t):ok(0<int(d)<=12 and 0<=int(a)<=int(d),f'{name} fraction dans le champ CE2')
ok(missing==2,'deux numérateurs à compléter seulement')
ok(eqs+missing==sum(re.sub(r'^===.*$','',t,flags=re.M).count('=') for t in texts.values()),'toutes les égalités textuelles parcourues')
feqs=0
for name,tex in F.FIGURES.items():
 for sty,xy,t in nodes(tex):
  if '=' in t:
   a,b=check_equalities(t,name);feqs+=a;ok(b==0,'aucune égalité finale incomplète')
  for a,d in re.findall(r'\\dfrac\{(\d+)\}\{(\d+)\}',t):ok(0<int(d)<=12 and 0<=int(a)<=int(d),f'{name} fraction de figure CE2')

# Reconstitution des rectangles par rangée : nombre de parts, égalité, contiguïté et coloriage.
EXPECTED={4779:[(1,2,'read'),(5,10,'read')],4780:[(1,2,'seek'),(2,4,'seek'),(4,8,'seek')],4781:[(1,4,'given'),(3,12,'seek'),(2,3,'given'),(6,9,'seek')],4783:[(2,5,'given'),(4,10,'seek')],4784:[(8,12,'given'),(2,3,'seek'),(4,6,'seek')],4785:[(1,2,'read'),(1,2,'read')],4786:[(5,5,'read'),(9,9,'read'),(12,12,'read')]}
def check_bands(name,rows,corr,widths=None):
 tex=F.FIGURES[name];rs=rectangles(tex)
 ok(len(rs)==sum(d for a,d,role in rows),f'{name} toutes les parts dessinées')
 for j,(a,d,role) in enumerate(rows):
  y=-2.8*j;w=7.2 if widths is None else widths[j]
  cells=sorted([r for r in rs if abs(r[2]-y)<.000001],key=lambda r:r[1])
  ok(len(cells)==d,f'{name} rangée {j} nombre de parts')
  for k,(sty,x,yy,xx,yyy) in enumerate(cells):
   ok(abs(x-k*w/d)<.000002 and abs((xx-x)-w/d)<.000002,f'{name} part {j}/{k} égale et bien placée')
   expected_paint=(role in ('read','given') or corr) and k<a
   ok(('fill=white' not in sty)==expected_paint,f'{name} part {j}/{k} coloriage exact')
   if corr and role=='seek':ok(F.G in sty,f'{name} part cherchée corrigée en vert')
  painted=sum((xx-x) for sty,x,yy,xx,yyy in cells if 'fill=white' not in sty)
  expected_ratio=Q(a,d) if role in ('read','given') or corr else Q(0)
  ok(abs(painted/w-float(expected_ratio))<.000003,f'{name} portion exacte de l’unité')
  label=F.fr(a,d)
  if corr:ok(any(t==label for sty,xy,t in nodes(tex)),f'{name} fraction réellement écrite')
for ident,rows in EXPECTED.items():
 for suffix,corr in [('enonce',False),('corrige',True)]:check_bands(f'ex{ident}_{suffix}',rows,corr,[7.2,4.68] if ident==4785 else None)
for name,corr in [('cours_recouper_enonce',False),('cours_recouper_corrige',True),('fiche_egalite',True)]:check_bands(name,[(2,3,'given'),(4,6,'seek')],corr)
check_bands('cours_unite',[(6,6,'read')],True)

fractions=[Q(2,4),Q(2,6),Q(3,6),Q(4,8),Q(5,12)]
ok([i for i,f in enumerate(fractions) if f==Q(1,2)]==[0,2,3],'trois moitiés de la liste, exactement')
for suffix in ('enonce','corrige'):
 tex=F.FIGURES['ex4782_'+suffix]
 check_bands('ex4782_'+suffix,[(1,2,'given')]+[(a,d,'given') for a,d in [(2,4),(2,6),(3,6),(4,8),(5,12)]],suffix=='corrige')
 ns=nodes(tex)
 if suffix=='corrige':
  ok(sum(t=='Même quantité : une moitié' and F.G in sty for sty,xy,t in ns)==3,'trois classifications égales')
  ok(sum(t=='Ce n’est pas une moitié' and F.G in sty for sty,xy,t in ns)==2,'deux classifications non égales')
 else:ok(not any('Même quantité' in t or 'Ce n’est pas' in t for sty,xy,t in ns),'classification non révélée initialement')

for prefix,a,d,b,e in [('cours_graduation',1,2,2,4),('ex4787_corrige',3,4,6,8)]:
 tex=F.FIGURES[prefix];points=[tuple(map(float,m)) for m in re.findall(r'\\fill\[otGreenDark\] \(([-.\d]+),([-.\d]+)\) circle',tex)]
 ok(len(points)==2,'deux points corrigés')
 ok(all(abs(x-7.2*float(Q(a,d)))<.000001 for x,y in points),'position commune exacte')
 ok(Q(a,d)==Q(b,e),'fractions égales sur la même unité')
 ok({y for x,y in points}=={0,-3},'un point sur chacune des deux règles')
ok('\\fill[otGreenDark]' not in F.FIGURES['ex4787_enonce'],'points à placer non donnés')
ok(Q(1,4)==Q(3,12) and Q(2,3)==Q(6,9),'deux numérateurs indépendamment calculés')
ok(Q(2,5)==Q(4,10) and 1-Q(2,5)==Q(3,5)==Q(6,10),'coloriage et parties blanches')
ok(Q(8,12)==Q(2,3)==Q(4,6),'deux regroupements exacts')
ok(Q('7.2')*Q(1,2)!=Q('4.68')*Q(1,2),'mêmes fractions mais longueurs physiques différentes')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in M.items():
 for ident,refs in items.items():
  for pos,ref in refs.items():
   ok(len(ref['alt'])>=15,'alternative descriptive')
   ok(ref['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
for p in (D/'sauvegardes/352_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source initiale conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_352 : {checks} contrôles réussis ; {eqs} égalités des textes, {feqs} des figures et deux numérateurs cherchés ; partages et coloriages conformes.')
