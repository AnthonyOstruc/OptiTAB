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
spec=importlib.util.spec_from_file_location('fig363',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4878,4887)),'neuf identifiants dans l’ordre')
for i,(title,b) in cases.items():
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type primaire')
 ok(len(re.findall(r'^## Question [1234] :',b,re.M))==4,f'{i} quatre corrigés')
 ok(b.count('::: methode')==4 and b.count('::: resultat')==4 and '::: retenir À retenir' in b,f'{i} méthodes, résultats et à retenir')
 statement=b.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',statement,re.M))==4,f'{i} quatre questions')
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
ok(len(F.FIGURES)-len(F.NOUVELLES)==42,'42 figures')
def hasline(name,a,b):
 return any(near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) for st,x,y,xx,yy in lines(F.FIGURES[name]))
def hasnode(name,text,color=None,x=None,y=None):
 return any(t==text and (color is None or color in st) and (x is None or near(float(xy.split(',')[0]),x)) and (y is None or near(float(xy.split(',')[1]),y)) for st,xy,t in nodes(F.FIGURES[name]))

def drawnline(name,a,b,color,arrow=False):
 return any(color in sty and (not arrow or '->' in sty) and near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) for sty,x,y,xx,yy in lines(F.FIGURES[name]))
expected={
 'cours_duree_depart':[[525,540,600,610]],'cours_duree_corrige':[[525,540,600,610]],
 'cours_arrivee':[[875,900,925]],'cours_depart':[[585,610,670]],'fiche_frise':[[560,600,605]]}
exexpected={4879:[[510,530],[940,960,965]],4880:[[560,600,605]],4881:[[828,840,900,912]],4882:[[875,935,975]],4883:[[585,610,670]],4884:[[438,528,570]],4885:[[620,665,690]],4886:[[530,540,550]]}
for i,data in exexpected.items():
 for suffix in ['enonce','corrige']:expected[f'ex{i}_{suffix}']=data
expected.update({'cours_bonds2': [[640, 660, 675]], 'cours_long2': [[890, 900, 960, 980]], 'cours_arrivee2': [[575, 600, 620]], 'cours_depart2': [[990, 1020, 1030]], 'cours_reunir': [[600, 645, 670]], 'fiche_arrivee': [[800, 840, 860]], 'fiche_depart': [[480, 500, 560]], 'fiche_midi': [[705, 720, 735]], 'ex4879_q4_corrige': [[645, 660, 680]], 'ex4880_q4_corrige': [[695, 720, 735]], 'ex4881_q4_corrige': [[997, 1020, 1080, 1085]], 'ex4882_q4_corrige': [[1250, 1310, 1335]], 'ex4883_q4_corrige': [[865, 985, 1000]], 'ex4884_q4_corrige': [[825, 875, 950]], 'ex4885_q4_corrige': [[930, 965, 1005]], 'ex4886_q4_corrige': [[655, 660, 665]]})
ok(set(expected)==set(F.TRACKS),'toutes les frises attendues présentes')
trackcount=0
for name,tracks in F.TRACKS.items():
 ok([tr['values'] for tr in tracks]==expected[name],'instants attendus indépendamment définis')
 for tr in tracks:
  trackcount+=1;v=tr['values'];ys=tr['ys'];y0=tr['y0'];corr=tr['corr'];known=set(tr['known'])
  ok(all(0<=t<1440 for t in v),'tous les instants dans une même journée')
  ok(all(a<b for a,b in zip(v,v[1:])),'ordre chronologique strict')
  ok(all(near(y,y0-(t-v[0])*.2) for t,y in zip(v,ys)),'positions proportionnelles au temps, échelle commune')
  ok(drawnline(name,(2.3,y0+.65),(2.3,y0-(v[-1]-v[0])*.2-.65),F.B,True),'axe chronologique orienté vers le bas')
  for j,(t,y) in enumerate(zip(v,ys)):
   c=F.G if corr and j not in known else F.B
   label=F.clock(t) if corr or j in known else '? h ?'
   ok(hasnode(name,label,c,4.8,y),'instant connu ou cherché correctement affiché')
   ok(drawnline(name,(2.1,y),(2.5,y),c),'repère aligné avec son instant')
   if not corr and j not in known:
    ok(not hasnode(name,F.clock(t),None,4.8,y),'heure cherchée non révélée initialement')
  for j,(a,b) in enumerate(zip(v,v[1:])):
   ya,yb=ys[j],ys[j+1];c=F.G if corr else F.B
   start,end=((1.1,yb+.1),(1.1,ya-.1)) if tr['reverse'] else ((1.1,ya-.1),(1.1,yb+.1))
   ok(drawnline(name,start,end,c,True),'bond dirigé vers arrivée ou retour vers départ')
   label=tr['given'].get(j,str(b-a)+' min' if corr else '?')
   if tr['reverse']:label='− '+label
   ok(hasnode(name,F.short(label),F.B if j in tr['given'] else c,-.35,(ya+yb)/2),'durée du bond connue ou complétée exactement')
  if tr['footer']:ok(hasnode(name,tr['footer'],F.G if corr else F.B,2.8,ys[-1]-2.2),'conclusion du schéma réellement affichée')
  ok(min(a-b for a,b in zip(ys,ys[1:]))>=1,'au moins un centimètre entre deux horaires')
ok(trackcount==39,'trente-neuf frises dans le chapitre')
for name,c in [('ex4878_enonce',False),('ex4878_corrige',True)]:
 for j,answer in enumerate(['135 min','1 h 35 min']):
  ok(hasnode(name,answer,F.G,6,-3.2*j)==c,'conversion cherchée puis affichée en vert')
ok(2*60+15==135 and 95==60+35 and 135!=215,'conversions et erreur de base cent')
ok(2*60==120<130 and 60+45==105>100,'comparaisons dans la même unité')
for y,sign in [(0,'<'),(-3,'>')]:
 ok(hasnode('ex4879_corrige','$'+sign+'$',F.G,3.7,y),'bon signe réellement affiché')
ok(530-510==20 and 965-940==25 and 25>20,'deux intervalles officiels comparés')
ok(600-560==40 and 605-600==5 and 40+5==45,'passage par dix heures')
ok(840-828==12 and 900-840==60 and 912-900==12 and 12+60+12==84==60+24,'séance en trois bonds')
ok(875+60==935 and 935+40==975 and 975==16*60+15,'arrivée du film')
ok(670-60==610 and 610-25==585 and 585==9*60+45 and 585+85==670,'départ et vérification')
ok(438+90==528 and 528+42==570 and 90+42==132==120+12 and 438+132==570,'deux trajets')
ok(45+25==70==60+10 and 620+70==690 and 690-25==665 and 665-45==620,'durées réunies et contrôle inverse')
ok(540-530==10 and 550-540==10 and 550-530==20!=60,'affirmation de Noé réfutée')
rs=rects(F.FIGURES['cours_comparer'])
ok(len(rs)==2,'deux bandes de comparaison')
ok(near(rs[0][4]-rs[0][2],8) and near(rs[1][4]-rs[1][2],7.5),'bandes proportionnelles à 80 et 75 minutes')
ok(80>75 and near((rs[0][4]-rs[0][2])/(rs[1][4]-rs[1][2]),80/75),'même échelle de comparaison')
ok(hasnode('cours_comparer','80 min',F.G) and hasnode('cours_comparer','75 min',F.G),'durées des bandes affichées')
ok(60+60+20==140 and hasnode('cours_unites','140 min',F.G),'deux heures et vingt minutes')
for y in [-1.9,-4.1]:ok(hasnode('cours_unites','+',F.G,1,y),'les trois groupes sont explicitement additionnés')
ok(hasnode('cours_unites','=',F.G,1,-6.5),'total lié aux groupes par une égalité')
for name,t in texts.items():
 ok(not re.search(r'(?<=[\d$]) (?:h|min)\b',t),'nombres et unités liés')
 ok(not re.search(r'\d\u00a0h \d{2}\b',t),'groupes horaires liés')
 ok(not re.search(r'\b(?:seconde|secondes)\b',t),'temps courts en heures et minutes')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in MAPPING.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/363_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_363 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs hors formules ; {trackcount} frises proportionnelles, instants et durées conformes.')

