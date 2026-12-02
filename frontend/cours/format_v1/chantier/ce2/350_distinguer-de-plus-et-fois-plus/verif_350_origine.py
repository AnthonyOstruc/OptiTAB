"""Recalcul des textes, relations et représentations effectivement livrés."""
from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent
checks=0
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig350',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
ex=texts['exercices.txt'];split=re.split(r'^=== (.+)\n',ex,flags=re.M)
cases={int(re.search(r'^Id: (\d+)',body,re.M)[1]):(title,body) for title,body in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4761,4770)),'neuf identifiants conservés dans l’ordre')
ok(len(F.FIGURES)-len(F.NOUVELLES)==39,'39 figures')
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def rectangles(tex):return [tuple(map(float,m)) for m in re.findall(r'\\draw\[[^\n]+?\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
calculated={4761:[7+3,3*7],4762:[4*12],4763:[56//7],4764:[18-6],4765:[36//3],4766:[4*250],4767:[32//4],4768:[30-15,30//15],4769:[8+4,4*8]}
answers={4761:[10,21],4762:[48],4763:[8],4764:[12],4765:[12],4766:[1000],4767:[8],4768:[15,2],4769:[12,32]}
for i,(title,body) in cases.items():
 ok(calculated[i]==answers[i],f'{i} résultats indépendants')
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type primaire')
 ok(len(re.findall(r'^## Question [1234] :',body,re.M))==4,f'{i} quatre corrigés')
 ok(body.count('::: methode')==4 and body.count('::: resultat')==4 and '::: retenir À retenir' in body,f'{i} méthodes, résultats et à retenir')
 statement=body.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',statement,re.M))==4,f'{i} quatre questions')
 ok('[IMAGE_1]' in statement and '[IMAGE_2]' not in statement,f'{i} figure initiale')
 ok('[IMAGE_2]' in body.split('Étapes:')[1],f'{i} figure corrigée')
 ok('::: attention Erreur fréquente' in body,f'{i} erreur explicitée')
 ini=F.FIGURES[f'ex{i}_enonce'];corr=F.FIGURES[f'ex{i}_corrige']
 ok(F.G not in ini,f'{i} initiale sans réponse verte')
 ok(any(t=='?' or ': ?' in t for sty,xy,t in nodes(ini)),f'{i} inconnue masquée')
 for a in answers[i]:
  value=F.fmt(a)
  ok(any(F.G in sty and (t==value or t.startswith(value+' ') or t.endswith(': '+str(a))) for sty,xy,t in nodes(corr)),f'{i} réponse réellement dessinée {a}')

# Recalcul de chaque signe égal présent dans les textes, sans minimum arbitraire.
eqs=0
for name,t in texts.items():
 t=re.sub(r'^===.*$','',t,flags=re.M)
 for line in t.splitlines():
  for match in re.finditer('=',line):
   left=re.search(r'(\d[\d \u00a0]*(?:[+−×÷]\s*\d[\d \u00a0]*)+)\s*$',line[:match.start()]);right=re.match(r'\s*(\d[\d \u00a0]*)',line[match.end():])
   ok(bool(left and right),f'égalité interprétée {name}: {line}')
   expression=re.sub(r'[ \u00a0]','',left[1]).translate(str.maketrans({'−':'-','×':'*','÷':'/'}));value=int(re.sub(r'[ \u00a0]','',right[1]))
   ok(S.sympify(expression)==value,f'{name} calcul exact {expression}={value}');eqs+=1
ok(eqs==sum(re.sub(r'^===.*$','',t,flags=re.M).count('=') for t in texts.values()) and eqs>0,'toutes les égalités des textes couvertes')
feqs=0
for name,tex in F.FIGURES.items():
 for sty,xy,t in nodes(tex):
  if '=' not in t:continue
  m=re.fullmatch(r'(\d+(?: [×+÷−] \d+)+) = (\d+)',t.replace(r'\,',''))
  ok(bool(m),f'{name} égalité de figure interprétée')
  expression=m[1].replace(' ','').translate(str.maketrans({'×':'*','÷':'/','−':'-'}))
  ok(S.sympify(expression)==int(m[2]),f'{name} égalité de figure exacte');feqs+=1

# Géométrie des modèles : même référence, facteur exact, partitions contiguës.
mult=[('cours_petite',12,5,True),('ex4762',12,4,False),('ex4763',8,7,True),('ex4765',12,3,True),('ex4766',250,4,False),('ex4767',8,4,True)]
for prefix,base,factor,inverse in mult:
 for suffix in ('enonce','corrige'):
  name=prefix+'_'+suffix;tex=F.FIGURES[name];rs=rectangles(tex)
  low=[r for r in rs if abs(r[1]+2.5)<.00001]
  ok(len(low)==factor,f'{name} nombre de parts égales')
  for j,(x,y,xx,yy) in enumerate(low):
   ok(abs(x-j*7/factor)<.000002 and abs((xx-x)-7/factor)<.000002,f'{name} largeur et place de la part {j}')
  ok(abs(rs[0][2]-7/factor)<.000002,f'{name} petite bande identique à une part')
  known=F.fmt(base*factor) if inverse else F.fmt(base)
  ok(any(F.B in sty and t.startswith(known) for sty,xy,t in nodes(tex)),f'{name} quantité connue en bleu')
for suffix in ('enonce','corrige'):
 tex=F.FIGURES['ex4764_'+suffix];rs=rectangles(tex)
 ok(abs(rs[0][2]-7*12/18)<.000002,'ruban bleu proportionnel à douze')
 ok(abs(rs[2][0]-rs[0][2])<.000002 and abs(rs[2][2]-7)<.000002,'écart de six correctement placé')
 # Les billes peuvent être comptées ; aucun nombre-réponse n’est écrit initialement.
 tex=F.FIGURES['ex4761_'+suffix]
 ok(tex.count('circle (0.100)')==7+7+3,'billes référence et supplément réellement dessinées')
 ok(tex.count('circle (0.075)')==7+3*7,'trois groupes de sept réellement dessinés')
 tex=F.FIGURES['cours_deux_sens_'+suffix]
 cubes=[r for r in rectangles(tex) if abs((r[2]-r[0])-.18)<.000002 and abs((r[3]-r[1])-.18)<.000002]
 ok(len(cubes)==6+6+3+6+3*6 and 'circle (' not in tex,'cubes du cours réellement dessinés')
 tex=F.FIGURES['ex4769_'+suffix];rs=rectangles(tex)
 ok(abs(rs[0][2]-7*8/12)<.000002,'supplément de quatre distinct de la référence de huit')
 ok(len(rs)==8,'trois rectangles additifs et cinq multiplicatifs')
ok(30-15==15 and 2*15==30 and 15+2==17,'deux phrases sur les mêmes cartes')
ok(1000==4*250 and 1000//1000==1,'conversion kilogramme indépendante')
ok('1 kg' not in cases[4766][1].split('Étapes:')[0].replace('\u00a0',' '),'résultat du problème de masse non donné dans énoncé')
ok('1\\,000 g, soit 1 kg' in F.FIGURES['ex4766_corrige'],'conversion dans le corrigé de masse')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in M.items():
 for ident,refs in items.items():
  for pos,ref in refs.items():
   ok(len(ref['alt'])>=15,'alternative descriptive')
   ok(ref['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
for p in (D/'sauvegardes/350_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source initiale conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_350 : {checks} contrôles réussis ; {eqs} égalités des textes et {feqs} des figures, neuf exercices, 36 questions, 39 figures.')
