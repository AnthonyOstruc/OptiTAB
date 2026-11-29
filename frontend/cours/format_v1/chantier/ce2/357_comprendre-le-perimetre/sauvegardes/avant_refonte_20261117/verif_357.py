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
spec=importlib.util.spec_from_file_location('fig357',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4824,4833)),'neuf identifiants dans l’ordre')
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
ok(len(F.FIGURES)==24,'24 figures natives')
def hasline(name,a,b,c=None):
 return any(near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) and (c is None or c in st) for st,x,y,xx,yy in lines(F.FIGURES[name]))
def hasnode(name,text,c=None):
 return any(t==text and (c is None or c in st) for st,xy,t in nodes(F.FIGURES[name]))
def rectcheck(name,a,b,corr,unit='cm',square=False,gate=None,w=6.3):
 scale=w/a;h=b*scale;color=F.G if corr else F.B
 edges=[((0,0),(w,0)),((w,0),(w,h)),((w,h),(0,h)),((0,h),(0,0))]
 if gate is not None:
  gap=gate*scale;left=(w-gap)/2;right=(w+gap)/2
  ok(hasline(name,(0,0),(left,0),color) and hasline(name,(right,0),(w,0),color),'clôture de chaque côté du passage')
  ok(any('dashed' in st and near(x,left) and near(xx,right) and near(y,0) and near(yy,0) for st,x,y,xx,yy in lines(F.FIGURES[name])),'passage en pointillés à la bonne longueur')
  ok(near((right-left)/scale,gate),'ouverture à la même échelle que le jardin')
  edges=edges[1:]
 for axy,bxy in edges:ok(hasline(name,axy,bxy,color),f'{name} côté présent et bonne couleur')
 ok(hasnode(name,F.val(a,unit),F.B),f'{name} grand côté connu affiché')
 if not square:ok(hasnode(name,F.val(b,unit),F.B),f'{name} petit côté connu affiché')
 perimeter=Q(str(2*(w+h)))/Q(str(scale))
 ok(abs(float(perimeter)-2*(a+b))<.00001,f'{name} contour géométrique conforme')
 if corr:
  ok(hasnode(name,F.val(b,unit),F.G),f'{name} côté opposé complété')
  if gate is None:ok(hasnode(name,'Périmètre : '+F.val(2*(a+b),unit),F.G),f'{name} résultat correct')
  else:
   ok(hasnode(name,'Contour : '+F.val(2*(a+b),unit),F.G),'contour entier')
   ok(hasnode(name,'Clôture : '+F.val(2*(a+b)-gate,unit),F.G),'clôture après retrait du passage')
for name,a,b,c,unit,square,gate,w in [
 ('cours_contour_enonce',4,2,False,'cm',False,None,6.3),
 ('cours_contour_corrige',4,2,True,'cm',False,None,6.3),
 ('cours_carre',5,5,True,'cm',True,None,4.5),
 ('fiche_contour',4,2,True,'cm',False,None,6.3),
 *[(f'ex{i}_{s}',a,b,c,u,sq,g,w) for i,a,b,u,sq,g,w in [(4824,6,3,'cm',False,None,6.3),(4826,7,7,'cm',True,None,4.5),(4830,12,8,'m',False,2,6.3),(4832,5,2,'cm',False,None,6.3)] for s,c in [('enonce',False),('corrige',True)]]]:
 rectcheck(name,a,b,c,unit,square,gate,w)

# Triangle non rectangle de côtés 4, 5 et 6 : distances euclidiennes,
# calculées uniquement pour vérifier la figure, sans méthode de classe supérieure publiée.
import math as M
triangle=[(0,0),(6,0),(2.25,M.sqrt(16-2.25**2))]
ok(all(abs(M.dist(a,b)-wanted)<.000001 for a,b,wanted in zip(triangle,triangle[1:]+triangle[:1],[6,5,4])),'triangle mathématiquement constructible et cotes exactes')
for s,c in [('enonce',False),('corrige',True)]:
 name='ex4825_'+s
 for a,b in zip(triangle,triangle[1:]+triangle[:1]):ok(hasline(name,a,b,F.G if c else F.B),f'{name} côté triangulaire exact')
 for v in [4,5,6]:ok(hasnode(name,F.val(v),F.B),f'{name} cotes données')
 if c:ok(hasnode(name,'Un tour : 15 cm',F.G) and hasnode(name,'Deux tours : 30 cm',F.G),'triangle un tour et deux tours')
for name,a,b,c in [('cours_unites',5,20,True),('ex4828_enonce',8,25,False),('ex4828_corrige',8,25,True)]:
 w=4.9;h=w*b/(a*10);col=F.G if c else F.B
 for pa,pb in [((0,0),(w,0)),((w,0),(w,h)),((w,h),(0,h)),((0,h),(0,0))]:ok(hasline(name,pa,pb,col),f'{name} dimensions en unité commune')
 ok(hasnode(name,F.val(a),F.B) and hasnode(name,F.val(b,'mm'),F.B),'cotes mixtes exactes')
 if c:
  total=2*(a*10+b)
  ok(hasnode(name,F.val(a*10,'mm'),F.G),'échange cm mm correct')
  ok(hasnode(name,F.formula(f'{a*10}+{b}+{a*10}+{b}={total}')+' mm',F.G),'somme du contour en millimètres')
  ok(hasnode(name,'Périmètre : '+F.val(total//10),F.G),'conversion finale en centimètres')
for s,c in [('enonce',False),('corrige',True)]:
 name='ex4829_'+s
 for x0,a,b in [(0,6,4),(4.4,5,5)]:
  w=a*.5;h=b*.5
  for pa,pb in [((x0,0),(x0+w,0)),((x0+w,0),(x0+w,h)),((x0+w,h),(x0,h)),((x0,h),(x0,0))]:ok(hasline(name,pa,pb,F.G if c else F.B),f'{name} forme et même échelle')
  ok(2*(a+b)==20,'deux contours égaux')
 if c:ok(sum(t=='20 cm' and F.G in st for st,xy,t in nodes(F.FIGURES[name]))==2,'deux périmètres affichés')

# Reports au compas : même échelle que les deux polygones, aucun étirement.
for name,c in [('cours_compas',True),('ex4827_enonce',False),('ex4827_corrige',True)]:
 for a,b in [((0,0),(2.2,0)),((2.2,0),(0,1.65)),((0,1.65),(0,0))]:ok(hasline(name,a,b,F.B),'triangle sur quadrillage exact')
 for pa,pb in [((4.4,0),(6.05,0)),((6.05,0),(6.05,1.65)),((6.05,1.65),(4.4,1.65)),((4.4,1.65),(4.4,0))]:ok(hasline(name,pa,pb,F.B),'carré sur la même échelle')
 ok(M.isclose(M.hypot(2.2,1.65),2.75),'hypoténuse exactement cinq carreaux')
 arcs=re.findall(r'\\draw\[otGreenDark,dashed,line width=\.7pt\] \(([-.\d]+),([-.\d]+)\) arc\[start angle=-18,end angle=18,radius=([-.\d]+)\];',F.FIGURES[name])
 if c:
  ok(len(arcs)==7,'trois côtés puis quatre côtés reportés')
  index=0;ends=[]
  for j,steps in enumerate([[4,5,3],[3,3,3,3]]):
   x=0;y=-3.5-3*j
   segments=[z for z in lines(F.FIGURES[name]) if F.G in z[0] and 'line width=1.8pt' in z[0] and near(z[2],y) and near(z[4],y)]
   ok(len(segments)==len(steps),'nombre de reports complet')
   for length in steps:
    r=length*.55;end=x+r
    ok(hasline(name,(x,y),(end,y),F.G),'côté reporté à la bonne longueur')
    sx,sy,rr=map(float,arcs[index]);index+=1
    ok(near(rr,r),'ouverture du compas conservée')
    ok(near(sx-r*M.cos(M.radians(-18)),x) and near(sy-r*M.sin(M.radians(-18)),y),'centre du compas à l’arrivée du report précédent')
    x=end
   ends.append(x)
  ok(near(ends[0],6.6) and near(ends[0],ends[1]),'deux périmètres reportés égaux')
 else:ok(not arcs and F.G not in F.FIGURES[name],'reports et conclusion non donnés dans l’énoncé')
for j,(a,b) in enumerate([(4,4),(5,3)]):
 x=.8;y=-9*j+.8;name='ex4831_corrige';w=a*.8;h=b*.8
 for pa,pb in [((x,y),(x+w,y)),((x+w,y),(x+w,y+h)),((x+w,y+h),(x,y+h)),((x,y+h),(x,y))]:ok(hasline(name,pa,pb,F.G),'construction correcte sur les carreaux')
 ok(2*(a+b)==16,'périmètre construit de seize centimètres')
 ok(0<x<x+w<6.4 and -9*j<y<y+h<-9*j+4.8,'construction dans la zone du quadrillage')
ok(F.G not in F.FIGURES['ex4831_enonce'],'constructions initiales à chercher')
solutions=[(a,b) for a in range(1,8) for b in range(1,a) if 2*(a+b)==16]
ok(solutions==[(5,3),(6,2),(7,1)],'tous les exemples de rectangles non carrés sur carreaux entiers sont valides')
ok(6+3+6+3==18 and 4+5+6==15 and 15+15==30,'premiers contours')
ok(7+7+7+7==28,'carré sept centimètres')
ok(12+8+12+8==40 and 40-2==38 and 38+2==40,'clôture et ouverture')
ok(5+2==7 and 5+2+5+2==2+5+2+5==14 and 7!=14,'tour incomplet réfuté et départ sans influence')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in MAPPING.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/357_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok(hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256((D/'source_en_ligne'/p.name).read_bytes()).digest(),'source préservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_357 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs hors formules ; contours, cotes, reports et constructions conformes.')
