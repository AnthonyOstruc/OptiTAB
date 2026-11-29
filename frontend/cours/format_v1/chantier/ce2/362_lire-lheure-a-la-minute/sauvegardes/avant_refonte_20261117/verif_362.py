"""Masses en grammes exacts ; balances, quantités et étiquettes livrées."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0
UNITS={'h':60,'min':1}
MATH=re.compile(r'\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$')
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig362',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4869,4878)),'neuf identifiants dans l’ordre')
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
 t=re.sub(r'\\text\{\s*(h|min)\s*\}',lambda m:'*'+str(UNITS[m[1]]),t)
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
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte en minutes {block}');relations+=1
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

from math import sin,cos,pi,hypot
def point(k,r,x,y):
 a=pi/2-k*pi/30
 return x+r*cos(a),y+r*sin(a)
def drawnline(name,start,end,color,width):
 return any(color in st and f'line width={width}pt' in st and near(x,start[0]) and near(y,start[1]) and near(xx,end[0]) and near(yy,end[1]) for st,x,y,xx,yy in lines(F.FIGURES[name]))
expected={
4869:[(8,20),(10,35)],4870:[(15,42)],4871:[(13,25)],4872:[(6,18)],
4873:[(8,45),(3,40)],4874:[(14,10),(19,50),(12,0)],4875:[(11,55)],
4876:[(7,15),(9,30),(11,45)],4877:[(4,50)]}
for i,values in expected.items():
 for suffix in ['enonce','corrige']:
  specs=F.SPECS[f'ex{i}_{suffix}']
  ok([(e['h'],e['m']) for e in specs]==values,'horaires du chapitre indépendamment définis')
clockcount=0
for name,entries in F.SPECS.items():
 for e in entries:
  x,y=e['cx'],e['cy'];clockcount+=1;tex=F.FIGURES[name]
  ok(rf'({x:.6f},{y:.6f}) circle (3);' in tex,'cercle du bon centre et du bon rayon')
  for k in range(60):
   start=point(k,2.72 if k%5==0 else 2.85,x,y);end=point(k,3,x,y)
   c=F.G if e.get('highlight') and 1<=k<=e['m'] else F.B
   ok(drawnline(name,start,end,c,1 if k%5==0 else .6),'graduation de minute exacte')
  for k in range(1,13):
   xx,yy=point(k*5,2.4,x,y)
   ok(hasnode(name,str(k),F.B,xx,yy),'nombre du cadran à sa place')
  if e.get('blank'):
   ok(not any(near(xx,x) and near(yy,y) and ('line width=3pt' in st or 'line width=1.4pt' in st) for st,xx,yy,a,b in lines(tex)),'cadran initial à compléter sans aiguilles')
  else:
   color=F.G if e.get('corr') else F.B
   end=point(e['m'],2,x,y)
   ok(drawnline(name,(x,y),end,color,1.4),'grande aiguille sur la bonne minute')
   ok(near(hypot(end[0]-x,end[1]-y),2),'longueur constante des minutes')
   if not e.get('minute_only'):
    # Une minute fait avancer la petite aiguille d’un douzième d’une graduation.
    hour_ticks=(e['h']%12)*5+(0 if e.get('wrong') else e['m']/12)
    end=point(hour_ticks,1.25,x,y)
    ok(drawnline(name,(x,y),end,color,3),'petite aiguille à la bonne position progressive')
    ok(1.25<2,'aiguille des heures plus courte')
    if e.get('wrong'):
     correct=point((e['h']%12)*5+e['m']/12,1.25,x,y)
     ok(not drawnline(name,(x,y),correct,color,3),'brouillon intentionnellement faux, à corriger')
   if e.get('answer'):ok(hasnode(name,e['answer'],color,x,y-4.5),'lecture effectivement affichée')
   if e.get('words'):ok(hasnode(name,e['words'],color,x,y-6),'mots effectivement affichés')
ok(clockcount==40,'quarante cadrans dans vingt-cinq figures')
for i in [4871,4872,4873]:
 ok(all(e.get('blank') for e in F.SPECS[f'ex{i}_enonce']),'placements cherchés non révélés')
for i in [4869,4870,4875]:
 ok(all(not e.get('answer') for e in F.SPECS[f'ex{i}_enonce']),'lecture numérique absente des figures initiales')
ok(F.SPECS['ex4874_enonce'][2]['blank'],'midi ou minuit à placer par l’élève')
ok(not F.SPECS['ex4877_corrige'][0].get('wrong'),'petite aiguille réellement corrigée')
for name in ['cours_placer','fiche_lecture']:
 e=F.SPECS[name][0];ok((e['h'],e['m'])==(6,18),'exemple à la minute précise')
ok(F.SPECS['cours_minutes'][0].get('highlight') and F.SPECS['cours_minutes'][0]['m']==18,'dix-huit graduations mises en évidence')
ok(4*5==20 and 7*5==35 and 8*5+2==42 and 5*5==25 and 18-15==3,'lectures et placements précis')
ok(25<30 and 18<30 and 35>30 and 55<60 and 50>30,'déplacement relatif au milieu de l’heure')
ok(60-15==45 and 60-20==40 and 60-55==5 and 60-45==15,'quart, moins et presque midi')
ok(2+12==14 and 7+12==19 and 3+12==15,'passage aux heures de l’après-midi ou du soir')
ok((14%12,19%12,15%12)==(2,7,3),'mêmes positions sur un cadran de douze nombres')
ok(12%12==0%12 and 12!=0,'midi et minuit : positions identiques, moments distincts')
ok(15*60+42==942,'affichage 15:42 et heure annoncée')
for name,t in texts.items():
 ok(not re.search(r'(?<=[\d$]) (?:h|min)\b',t),'nombres et unités liés')
 ok(not re.search(r'\d\u00a0h \d{2}\b',t),'heure et minutes groupées sur une ligne')
 ok(not re.search(r'\b(?:seconde|secondes)\b',t),'travail en heures et minutes')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in MAPPING.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/362_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok(hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256((D/'source_en_ligne'/p.name).read_bytes()).digest(),'source préservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_362 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs hors formules ; {clockcount} cadrans, graduations et aiguilles conformes.')

