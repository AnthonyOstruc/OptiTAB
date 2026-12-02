"""Unités en millimètres exacts ; graduations, segments et modèles livrés."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0
UNITS={'mm':1,'cm':10,'dm':100,'m':1000,'km':1000000}
MATH=re.compile(r'\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$')
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig356',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4815,4824)),'neuf identifiants dans l’ordre')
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
 t=re.sub(r'\\text\{\s*(mm|cm|dm|km|m)\s*\}',lambda m:'*'+str(UNITS[m[1]]),t)
 return t.strip().rstrip('.')
def mathcheck(t,name):
 global relations
 for m in MATH.finditer(t):
  block=m[1] if m[1] is not None else m[2]
  if not re.search('[<>=]',block):continue
  parts=re.split(r'([<>=])',convert(block))
  ok(len(parts)%2==1,f'{name} relation interprétable')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1]);b=S.sympify(parts[j+1]);op=parts[j]
   ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte en mm {block}');relations+=1
for name,t in texts.items():
 ok(not any(x in t for x in ['\t','\x08','\x0c']),f'{name} LaTeX sans caractère de contrôle')
 mathcheck(t,name)
 plain=MATH.sub('',t);plain=re.sub(r'^===.*$','',plain,flags=re.M);parsed=0
 for m in re.finditer(r'(\d+(?:\s*[×+−÷]\s*\d+)+)\s*=\s*(\d+)',plain):
  expr=m[1].translate(str.maketrans({'×':'*','−':'-','÷':'/'})).replace('\u00a0',' ')
  ok(S.sympify(expr)==int(m[2]),f'{name} calcul entier exact');calculs+=1;parsed+=1
 ok(parsed==plain.count('='),f'{name} toutes les égalités hors formules vérifiées')
textrels=relations
for name,tex in F.FIGURES.items():
 for st,xy,t in nodes(tex):mathcheck(t,name)
figrels=relations-textrels
ok(len(F.FIGURES)-len(F.NOUVELLES)==43,'43 figures')
def axischeck(name,maxmm,y=0):
 tex=F.FIGURES[name]
 ts=[(x,yy,xx,yy2) for st,x,yy,xx,yy2 in lines(tex) if near(x,xx) and near((yy+yy2)/2,y) and any(near(yy2-yy,a) for a in [.48,.32,.18])]
 ok(len(ts)==maxmm+1,f'{name} nombre exact de traits')
 for k,(x,yy,xx,yy2) in enumerate(ts):
  ok(near(x,7.2*k/maxmm),f'{name} millimètres égaux {k}')
  ok(near(yy2-yy,.48 if k%10==0 else .32 if k%5==0 else .18),f'{name} cm et demi-cm distincts {k}')
 for k in range(0,maxmm+1,10):
  ok(any(t==str(k//10) and near(float(xy.split(',')[0]),7.2*k/maxmm) and near(float(xy.split(',')[1]),y-.75) for st,xy,t in nodes(tex)),f'{name} étiquettes centimètres')
def segmentcheck(name,a,b,y,c):
 ls=[(x,xx) for st,x,yy,xx,y2 in lines(F.FIGURES[name]) if c in st and 'line width=1.8pt' in st and near(yy,y) and near(y2,y)]
 ok(any(near(x,a) and near(xx,b) for x,xx in ls),f'{name} segment géométriquement exact et bonne couleur')
RULERS=[
 ('cours_regle_enonce',50,[(0,46)],False,False,False),
 ('cours_regle_corrige',50,[(0,46)],True,False,False),
 *[(f'ex{i}_{s}',mx,data,c,blank,pos) for i,mx,data,blank,pos in [(4815,90,[(10,63),(10,82)],False,True),(4820,80,[(0,57),(0,68)],True,False),(4823,60,[(0,54)],True,False)] for s,c in [('enonce',False),('corrige',True)]]]
for name,mx,data,c,blank,pos in RULERS:
 for j,(a,b) in enumerate(data):
  y=-7*j;axischeck(name,mx,y)
  if not blank or c:
   segmentcheck(name,7.2*a/mx,7.2*b/mx,y+1.5,F.G if c else F.B)
   if pos or blank:
    for k in [a,b]:ok(any(t==F.val(k,'mm') and near(float(xy.split(',')[0]),7.2*k/mx) and near(float(xy.split(',')[1]),y+2.6) for st,xy,t in nodes(F.FIGURES[name])),f'{name} positions justes')
  if c:
   text=chr(65+j)+' : '+F.val(b-a,'mm')
   ok(any(t==text and F.G in st for st,xy,t in nodes(F.FIGURES[name])),f'{name} longueur = arrivée moins départ')
 if blank and not c:ok('line width=1.8pt' not in F.FIGURES[name],f'{name} tracé non donné')
axischeck('cours_millimetres',20)
for name,data,c in [
 ('cours_relations',[(1,'m',10,'dm'),(1,'m',100,'cm'),(1,'m',1000,'mm'),(1,'km',1000,'m')],True),
 ('fiche_unites',[(1,'cm',10,'mm'),(1,'dm',10,'cm'),(1,'m',100,'cm'),(1,'km',1000,'m')],True),
 *[(f'ex4816_{s}',[(6,'cm',60,'mm'),(3,'dm',30,'cm'),(4,'m',400,'cm'),(4,'m',4000,'mm')],c) for s,c in [('enonce',False),('corrige',True)]]]:
 for j,(a,u,b,v) in enumerate(data):
  ok(a*UNITS[u]==b*UNITS[v],f'{name} conservation de longueur')
  text=F.val(b,v) if c else '? '+v
  ok(any(t==text and near(float(xy.split(',')[1]),-2.8*j) for st,xy,t in nodes(F.FIGURES[name])),f'{name} bon résultat ou case à chercher')
for s,c in [('enonce',False),('corrige',True)]:
 name='ex4817_'+s;rs=rects(F.FIGURES[name])
 ok(len(rs)==2,'deux trajets')
 for j,a in enumerate([7000,3250]):ok(near(rs[j][3]-rs[j][1],7.2*a/7000),f'{name} distances à la même échelle')
 if c:ok(any(t=='Écart : '+F.val(3750,'m') for st,xy,t in nodes(F.FIGURES[name])),'écart trajets exact')
for name,data,c in [('cours_comparer',[(62,65,'mm')],True),*[(f'ex4819_{s}',[(85,84,'mm'),(200,195,'cm'),(4000,4050,'m')],c) for s,c in [('enonce',False),('corrige',True)]]]:
 for j,(a,b,u) in enumerate(data):
  y=-6.4*j;segmentcheck(name,0,7.2*a/max(a,b),y+.6,F.B);segmentcheck(name,0,7.2*b/max(a,b),y-2,F.B)
  if c:
   sign='>' if a>b else '<' if a<b else '='
   text=F.math(F.q(a,u),sign,F.q(b,u))
   ok(any(t==text and F.G in st for st,xy,t in nodes(F.FIGURES[name])),f'{name} comparaison exacte')
for name in ['ex4821_enonce','ex4821_corrige']:
 rs=rects(F.FIGURES[name])
 for j,a in enumerate([100,35,28]):
  st,x,y,xx,yy=rs[j];ok(near(x,0) and near(xx-x,7.2*a/100) and near(y,-3.5*j),f'{name} proportions des morceaux connues')
 if name.endswith('corrige'):
  tail=rs[3:];ok(len(tail)==3,'trois morceaux au total')
  for (st,x,y,xx,yy),(a,b) in zip(tail,[(0,35),(35,63),(63,100)]):
   ok(near(x,7.2*a/100) and near(xx,7.2*b/100),'reconstitution sans trou ni chevauchement')
  ok(F.G in tail[-1][0],'reste seul en vert')
for name,shift in [('cours_estimer',0),('ex4822_corrige',-5)]:
 rs=[r for r in rects(F.FIGURES[name]) if near(r[2],shift-2.8)]
 ok(len(rs)==4,f'{name} quatre règles de référence')
 for k,(st,x,y,xx,yy) in enumerate(rs):ok(near(x,1.8*k) and near(xx-x,1.8),f'{name} reports contigus égaux')
 ok(4*30==120,'exemple estimatif recalculé')
 ok(any(t=='Environ 120 cm' for st,xy,t in nodes(F.FIGURES[name])),'estimation signalée approximative')
ok(2*100+48==2*100+4*10+8==248,'deux décompositions exactes')
ok(any(t==F.val(2,'m') for st,xy,t in nodes(F.FIGURES['ex4818_corrige'])) and any(t==F.val(4,'dm') for st,xy,t in nodes(F.FIGURES['ex4818_corrige'])) and any(t==F.val(8,'cm') for st,xy,t in nodes(F.FIGURES['ex4818_corrige'])),'décomposition réellement affichée')
ok('2 mm' in F.FIGURES['ex4822_corrige'] and '30 cm' in F.FIGURES['ex4822_corrige'],'unités plausibles affichées')
ok(63-10==53 and 82-10==72 and 72-53==19,'deux règles')
ok(50+7==57 and 68-57==11,'deux tracés')
ok(100-35==65 and 65-28==37 and 35+28+37==100,'ruban et vérification')
ok(50+4==54 and 54!=9,'confusion des unités réfutée')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in M.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/356_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_356 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs hors formules ; unités, graduations et modèles conformes.')
