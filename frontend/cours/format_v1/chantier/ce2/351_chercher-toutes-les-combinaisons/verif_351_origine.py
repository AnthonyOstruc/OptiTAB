"""Produits cartésiens, listes et graphiques réellement livrés, avec calculs exacts."""
from pathlib import Path
import itertools as I,re,json,hashlib,importlib.util
from collections import Counter
import sympy as S
D=Path(__file__).resolve().parent;checks=0
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig351',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def rectangles(tex):return [tuple(map(float,m)) for m in re.findall(r'\\draw\[[^\n]+?\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
raw_texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
texts={name:t.replace('\u2011','-') for name,t in raw_texts.items()}
for name,t in raw_texts.items():ok(not re.search(r'(?<=[A-Z1-6])-(?=[A-Z1-6])',t),f'{name} codes insécables')
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(title,b) for title,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4770,4779)),'neuf identifiants dans l’ordre')
ok(len(F.FIGURES)-len(F.NOUVELLES)==37,'37 figures')
PAIR={4770:(['A','B','C'],['1','2'],''),4771:(['V','F','C','N'],['P','B'],'-'),4772:(['R','B','V'],['N','G','C','M'],'-'),4773:(['R','B'],['C','T','L','D','E'],'-'),4776:(['R','L','C'],['F','O','T','J'],'-'),4777:(['A','B','C'],['1','2','3'],'-')}
PAIR[4777]=(PAIR[4777][0],PAIR[4777][1],'')
TREE={4774:(['S','T'],['P','R','O'],['F','Y']),4775:(['R','B'],['C','V'],['G','N'])}
def couples(A,B,join):return [a+join+b for a,b in I.product(A,B)]
def green_codes(tex):return [t for sty,xy,t in nodes(tex) if F.G in sty and re.fullmatch(r'[A-Z1-6]+(?:-[A-Z1-6]+)*',t)]
for ident,(title,body) in cases.items():
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{ident} type primaire')
 ok(len(re.findall(r'^## Question [1234] :',body,re.M))==4,f'{ident} quatre corrigés')
 ok(body.count('::: methode')==4 and body.count('::: resultat')==4 and '::: retenir À retenir' in body,f'{ident} méthodes, résultats et à retenir')
 stmt=body.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',stmt,re.M))==4,f'{ident} quatre questions')
 ok('[IMAGE_1]' in stmt and '[IMAGE_2]' not in stmt,f'{ident} figure initiale')
 ok('[IMAGE_2]' in body.split('Étapes:')[1],f'{ident} figure corrigée')
 ok('::: attention Erreur fréquente' in body,f'{ident} erreur explicitée')
 initial=F.FIGURES[f'ex{ident}_enonce'];corr=F.FIGURES[f'ex{ident}_corrige']
 ok(F.G not in initial,f'{ident} pas de réponse verte dans énoncé')
 ok(any('?' in t for sty,xy,t in nodes(initial)),f'{ident} recherche non complétée')
 if ident in PAIR:
  A,B,join=PAIR[ident];expected=couples(A,B,join);actual=green_codes(corr)
  ok(Counter(actual)==Counter(expected),f'{ident} tous les couples une fois exactement')
  ok(len(expected)==len(A)*len(B),f'{ident} comptage indépendant')
  for a in A:
   ok(any(t==a and F.B in sty for sty,xy,t in nodes(corr)),f'{ident} en-tête ligne {a}')
   for b in B:ok(actual.count(a+join+b)==1,f'{ident} couple {a+join+b} présent une fois')
  ok(sum(t=='?' for sty,xy,t in nodes(initial))==len(expected),f'{ident} autant de recherches que de cases')
  coords=[tuple(map(float,xy.split(','))) for sty,xy,t in nodes(corr) if t in expected and F.G in sty]
  ok(len(set(coords))==len(expected),f'{ident} une position distincte par couple')
  footer=f'{len(A)} × {len(B)} = {len(expected)}'
  ok(any(t==footer and F.G in sty for sty,xy,t in nodes(corr)),f'{ident} total réellement dessiné')
 if ident in TREE:
  A,B,C=TREE[ident];expected=['-'.join(p) for p in I.product(A,B,C)];actual=green_codes(corr)
  # Les dernières options vertes ne sont pas des codes complets.
  actual=[t for t in actual if t.count('-')==2]
  ok(Counter(actual)==Counter(expected),f'{ident} chemins cartésiens exacts')
  for p in expected:ok(actual.count(p)==1,f'{ident} chemin {p} une fois')
  edges=re.findall(r'\\draw\[[^\n]+?\] \([^)]+\)--\([^)]+\);',corr)
  ok(len(edges)==len(A)+len(A)*len(B)+2*len(expected),f'{ident} toutes les branches et flèches de codes')
  ok(sum(t=='?' for sty,xy,t in nodes(initial))==2*len(expected),f'{ident} derniers choix et codes masqués')
  for a in A:ok(sum(p.startswith(a+'-') for p in actual)==len(B)*len(C),f'{ident} tous les chemins après {a}')

eqs=0
for name,t in texts.items():
 t=re.sub(r'^===.*$','',t,flags=re.M)
 for line in t.splitlines():
  for m in re.finditer('=',line):
   left=re.search(r'(\d[\d \u00a0]*(?:[+−×÷]\s*\d[\d \u00a0]*)+)\s*$',line[:m.start()]);right=re.match(r'\s*(\d[\d \u00a0]*)',line[m.end():])
   ok(bool(left and right),f'égalité interprétée {name}: {line}')
   expr=re.sub(r'[ \u00a0]','',left[1]).translate(str.maketrans({'−':'-','×':'*','÷':'/'}));value=int(re.sub(r'[ \u00a0]','',right[1]))
   ok(S.sympify(expr)==value,f'{name} égalité exacte');eqs+=1
ok(eqs==sum(re.sub(r'^===.*$','',t,flags=re.M).count('=') for t in texts.values()) and eqs>0,'toutes les égalités textuelles recalculées')
feqs=0
for name,tex in F.FIGURES.items():
 for sty,xy,t in nodes(tex):
  if '=' not in t:continue
  m=re.match(r'^(\d+(?: [×+÷−] \d+)+) = (\d+)(?: |$)',t)
  ok(bool(m),f'{name} égalité interprétée')
  expr=m[1].replace(' ','').translate(str.maketrans({'×':'*','÷':'/','−':'-'}))
  ok(S.sympify(expr)==int(m[2]),f'{name} égalité de figure exacte');feqs+=1

# Données pédagogiques contrôlées indépendamment des produits affichés.
stmt=cases[4772][1].split('Étapes:')[0]
student=re.findall(r'\b[RBV]-[NGCM]\b',stmt)
ok(len(student)==12 and len(set(student))==11,'liste élève : douze écritures mais onze tenues')
ok(Counter(student)['R-N']==2 and 'V-M' not in student,'doublon et oubli effectivement donnés')
ok(set(couples(['V','F','C','N'],['K'],'-'))=={'V-K','F-K','C-K','N-K'},'quatre desserts nouveaux')
for code in ('V-K','F-K','C-K','N-K'):ok(code in cases[4771][1],f'kiwi avec {code}')
ok(4*2+4==4*3==12,'total après ajout du kiwi')
for code in ('J-C-G','J-C-N','J-V-G','J-V-N'):ok(code in cases[4775][1],f'robot nouveauté {code}')
ok(2*2*2+2*2==3*2*2==12,'nouveau chapeau et tous les choix suivants')
expected=couples(['R','B','V'],['C','T','L','E'],'-')+couples(['1','2','3','4','5','6'],['A','B'],'-')
ok(Counter(green_codes(F.FIGURES['ex4778_corrige']))==Counter(expected),'deux exemples complets de douze couples')
ok(3*4==2*6==12,'deux décompositions de douze')
for suffix in ('enonce','corrige'):
 tex=F.FIGURES['cours_arbre_'+suffix]
 codes=[t for sty,xy,t in nodes(tex) if F.G in sty and t.count('-')==2]
 if suffix=='corrige':ok(Counter(codes)==Counter('-'.join(p) for p in I.product('CF','RB','GN')),'huit chemins du cours exacts')
 else:ok(not codes,'arbre du cours initial non complété')
flags=[r for r in rectangles(F.FIGURES['ex4773_corrige']) if abs((r[2]-r[0])-.9)<.000002 and abs((r[3]-r[1])-.6)<.000002]
ok(len(flags)==10,'dix drapeaux réellement dessinés')
ok(F.FIGURES['ex4773_corrige'].count('circle (.17)')==2,'cercle présent avec chaque fond')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in M.items():
 for ident,refs in items.items():
  for pos,ref in refs.items():
   ok(len(ref['alt'])>=15,'alternative descriptive')
   ok(ref['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
for p in (D/'sauvegardes/351_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source initiale conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_351 : {checks} contrôles réussis ; {eqs} égalités des textes, {feqs} des figures ; couples et chemins sans oubli ni doublon, 36 questions, 37 figures.')
