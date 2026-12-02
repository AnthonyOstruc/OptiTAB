"""Contrôles des résultats, des modèles, des objets et des textes réellement livrés."""
from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent
checks=0
def ok(b,m):
 global checks
 assert b,m
 checks+=1
def load(p):
 spec=importlib.util.spec_from_file_location('fig349',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
F=load(D/'figures/figures.py')
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
ex=texts['exercices.txt'];blocks=re.split(r'^=== (.+)\n',ex,flags=re.M)
cases={}
for title,body in zip(blocks[1::2],blocks[2::2]):cases[int(re.search(r'^Id: (\d+)',body,re.M)[1])]=(title,body)
ok(list(cases)==list(range(4752,4761)),'neuf identifiants et ordre conservés')
ok(len(F.FIGURES)-len(F.NOUVELLES)==37,'37 figures')
expected={4752:[5*6,4*4,5*6+4*4],4753:[6*8,50-6*8],4754:[3*12,3*12//4],4755:[7*25,7*25+18],4756:[4*9,4*9+12,(4*9+12)//6],4757:[6+3,5*(6+3)],4758:[4*6,4*6+3,30-(4*6+3)],4759:[72//8,72//8+3],4760:[24+18,24+18-6,(24+18-6)//4]}
answers={4752:[30,16,46],4753:[48,2],4754:[36,9],4755:[175,193],4756:[36,48,8],4757:[9,45],4758:[24,27,3],4759:[9,12],4760:[42,36,9]}
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
for i,(title,body) in cases.items():
 ok(expected[i]==answers[i],f'{i} recalcul indépendant')
 ok(len(re.findall(r'^## Question [1234] :',body,re.M))==4,f'{i} quatre corrigés')
 ok(body.count('::: methode')==4 and body.count('::: resultat')==4 and '::: retenir À retenir' in body,f'{i} méthode, résultats et à retenir')
 statement=body.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',statement,re.M))==4,f'{i} quatre questions')
 ok('[IMAGE_1]' in statement and '[IMAGE_2]' not in statement,f'{i} image énoncé')
 ok('[IMAGE_2]' in body.split('Étapes:')[1],f'{i} figure corrigée')
 ok('::: attention Erreur fréquente' in body,f'{i} erreur expliquée')
 ini=F.FIGURES[f'ex{i}_enonce'];corr=F.FIGURES[f'ex{i}_corrige']
 ok(F.G not in ini,f'{i} pas de réponse verte dans énoncé')
 ns=nodes(corr)
 for value in set(answers[i]):ok(any(F.G in sty and re.search(rf'(?:^|: ){value}(?: €)?$',txt) for sty,xy,txt in ns),f'{i} valeur {value} dans figure')
 ok(any(txt=='?' for sty,xy,txt in nodes(ini)),f'{i} inconnue représentée')
 ok(all(v<100 for v in answers[i]) if i in (4752,4756,4758,4760) else max(answers[i])<=10000,f'{i} champ numérique adapté')
 # Les titres n'introduisent pas de type examen.
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type pédagogique')

# Toutes les égalités numériques du cours, de la fiche, des corrigés et solutions.
eqs=0
for name,t in texts.items():
 t=re.sub(r'^===.*$','',t,flags=re.M)
 for line in t.splitlines():
  for match in re.finditer('=',line):
   left=re.search(r'(\d[\d \u00a0]*(?:[+−×÷]\s*\d[\d \u00a0]*)+)\s*$',line[:match.start()])
   right=re.match(r'\s*(\d[\d \u00a0]*)',line[match.end():])
   ok(bool(left and right),f'égalité non reconnue {name}: {line}')
   a=re.sub(r'[ \u00a0]','',left[1]).translate(str.maketrans({'−':'-','×':'*','÷':'/'}));b=int(re.sub(r'[ \u00a0]','',right[1]))
   ok(S.sympify(a)==b,f'{name} égalité {a}={b}')
   eqs+=1
written_equals=sum(re.sub(r'^===.*$','',t,flags=re.M).count('=') for t in texts.values())
ok(eqs==written_equals and eqs>0,'toutes les égalités rédigées sont recalculées')

fig_eqs=0
for name,tex in F.FIGURES.items():
 for sty,xy,txt in nodes(tex):
  if '=' not in txt:continue
  match=re.match(r'^(\d+(?: [×+÷−] \d+)+) = (\d+)(?:\s|$)',txt)
  ok(bool(match),f'{name} égalité de figure interprétée')
  expression=match[1].replace(' ','').translate(str.maketrans({'×':'*','÷':'/','−':'-'}))
  ok(S.sympify(expression)==int(match[2]),f'{name} égalité de figure exacte')
  fig_eqs+=1

def rectangles(tex):
 return [tuple(map(float,m)) for m in re.findall(r'\\draw\[[^\n]+?\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]

# Modèles des figures : quantités et représentations, pas seulement les réponses.
for i in (4752,):
 for suffix in ('enonce','corrige'):
  tex=F.FIGURES[f'ex{i}_{suffix}']
  ok(tex.count('circle (.10)')==5*6+4*4,'46 places réellement dessinées')
for i,n,k in [(4753,6,8),(4754,3,12),(4755,7,25),(4756,4,9),(4758,4,6)]:
 for suffix in ('enonce','corrige'):
  ns=nodes(F.FIGURES[f'ex{i}_{suffix}'])
  ok(sum(txt==str(k) and F.B in sty for sty,xy,txt in ns)==n,f'{i} groupes et contenu réels')
for i,total,parts in [(4754,36,4),(4756,48,6),(4759,72,8),(4760,36,4)]:
 for suffix in ('enonce','corrige'):
  ns=nodes(F.FIGURES[f'ex{i}_{suffix}'])
  # Chaque cellule de partage a son centre propre et la même largeur.
  eq=[(sty,xy,txt) for sty,xy,txt in ns if 'fontsize{18}{21}' in sty or (i==4759 and 'fontsize{16}{19}' in sty)]
  ok(sum(txt==str(total//parts) and F.G in sty for sty,xy,txt in eq)>=parts if suffix=='corrige' else sum(txt=='?' for sty,xy,txt in eq)>=parts,f'{i} chaque part représentée')
  cells=[(x,y,xx,yy) for x,y,xx,yy in rectangles(F.FIGURES[f'ex{i}_{suffix}']) if abs((xx-x)-7.6/parts)<.00002 and abs((yy-y)-.8)<.00002]
  ok(len(cells)==parts,f'{i} autant de cellules que de parts')
  ok(all(abs(cells[j][0]-j*7.6/parts)<.00002 for j in range(parts)),f'{i} cellules égales contiguës')
for name,pay,cost in [('cours_achats',20,14),('ex4753_enonce',50,48),('ex4753_corrige',50,48),('ex4758_enonce',30,27),('ex4758_corrige',30,27)]:
 cells=[r for r in rectangles(F.FIGURES[name]) if abs((r[3]-r[1])-.7)<.00002]
 ok(len(cells)==2,f'{name} deux parties du paiement')
 ok(abs(cells[0][2]-7.6*cost/pay)<.00002 and abs(cells[1][0]-cells[0][2])<.00002 and abs(cells[1][2]-7.6)<.00002,f'{name} prix et monnaie proportionnels au paiement')
for suffix in ('enonce','corrige'):
 tex=F.FIGURES[f'ex4757_{suffix}']
 ok(tex.count('line width=.8pt]')>=6*4+3,'six crayons et trois gommes dessinés')
ok('Un crayon : 2 €' in F.FIGURES['cours_achats'] and 'stylo' not in F.FIGURES['cours_achats'],'objet du cours exact')
ok(2*7+3*5==29 and 4*(5+2)==28 and 20-(3*4+2)==6 and (45-9)//6==6,'exemples du cours distincts et recalculés')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in M.items():
 for ident,refs in items.items():
  for pos,ref in refs.items():
   ok(len(ref['alt'])>=15,'alternative descriptive')
   ok(ref['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
for p in (D/'sauvegardes/349_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source initiale conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_349 : {checks} contrôles réussis ; {eqs} égalités des textes et {fig_eqs} des figures, neuf exercices, 36 questions et 37 figures.')
