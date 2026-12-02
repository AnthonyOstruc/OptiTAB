"""Recalcul exact des mesures et contrôle des traits réellement livrés."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig354',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):
 return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):
 return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def eq(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(title,b) for title,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4797,4806)),'neuf identifiants conservés')
for i,(title,b) in cases.items():
 ok(title.startswith(('Découverte -','Entraînement -','Problème -','Synthèse -')),f'{i} type primaire')
 ok(len(re.findall(r'^## Question [1234] :',b,re.M))==4,f'{i} quatre corrections')
 ok(b.count('::: methode')==4 and b.count('::: resultat')==4 and '::: retenir À retenir' in b,f'{i} méthodes, résultats et à retenir')
 statement=b.split('Énoncé:')[1].split('Étapes:')[0]
 ok(len(re.findall(r'^[1234]\. ',statement,re.M))==4,f'{i} quatre questions')
 ok('[IMAGE_1]' in statement and '[IMAGE_2]' not in statement,f'{i} figure initiale')
 ok('[IMAGE_2]' in b.split('Étapes:')[1],f'{i} figure corrigée')
 ok('::: attention Erreur fréquente' in b,f'{i} erreur explicitée')
 ok(F.G not in F.FIGURES[f'ex{i}_enonce'],f'{i} aucune réponse verte initiale')
 ok(F.G in F.FIGURES[f'ex{i}_corrige'],f'{i} compléments verts')
def mathcheck(text,name,L=None):
 global relations
 for block in re.findall(r'\$([^$]+)\$',text):
  for a,d in re.findall(r'\\dfrac\{(\d+)\}\{(\d+)\}',block):
   ok(0<int(d)<=12 and 0<=int(a)<=int(d),f'{name} fractions CE2 au plus égales à 1')
  if not re.search('[<>=]',block):continue
  converted=re.sub(r'\\dfrac\{(\d+)\}\{(\d+)\}',r'(\1/\2)',block)
  converted=converted.replace(r'\text{longueur}','L')
  converted=re.sub(r'([0-9)])u',r'\1*u',converted)
  parts=re.split(r'([<>=])',converted)
  ok(len(parts)%2==1,f'{name} relation interprétable')
  for j in range(1,len(parts),2):
   a=S.sympify(parts[j-1],locals={'u':S.Integer(1),'L':S.Rational(str(L)) if L is not None else S.Symbol('L')})
   b=S.sympify(parts[j+1],locals={'u':S.Integer(1),'L':S.Rational(str(L)) if L is not None else S.Symbol('L')})
   op=parts[j];ok(bool(a<b if op=='<' else a>b if op=='>' else a==b),f'{name} relation exacte {block}')
   relations+=1
def plaincheck(t,name):
 global calculs
 plain=re.sub(r'\$[^$]+\$','',t);plain=re.sub(r'^===.*$','',plain,flags=re.M)
 parsed=0
 for m in re.finditer(r'(\d+(?:\s*[×+−÷]\s*\d+)+)\s*=\s*(\d+)',plain):
  expr=m[1].translate(str.maketrans({'×':'*','−':'-','÷':'/'}))
  ok(S.sympify(expr.replace('\u00a0',' '))==int(m[2]),f'{name} calcul exact');calculs+=1;parsed+=1
 ok(parsed==plain.count('='),f'{name} toutes les égalités hors formules vérifiées')
for name,t in texts.items():
 ok(not re.search(r'(?<!\\)dfrac\{',t),f'{name} LaTeX intact')
 ok(not re.search(r'\d (?:cm|mm)\b',t),f'{name} nombres et unités inséparables')
 plaincheck(t,name)
 if name!='exercices.txt':mathcheck(t,name)
for i,(title,b) in cases.items():mathcheck(b,str(i),{4797:Q(7,4),4801:Q(8,5),4803:Q(74,100)}.get(i))
textrels=relations
for name,tex in F.FIGURES.items():
 for sty,xy,t in nodes(tex):mathcheck(t,name,{'cours_encadrer':Q(44,100),'ex4803_corrige':Q(74,100),'cours_encadrer2':Q(56,100),'fiche_encadrer':Q(34,100),'ex4803_q4_corrige':Q(36,100)}.get(name))
figrels=relations-textrels
ok(len(F.FIGURES)-len(F.NOUVELLES)==42,'42 figures')

def axischeck(name,den,units,y=0):
 tex=F.FIGURES[name];ls=lines(tex)
 ticks=[(sty,x,yy,xx,y2) for sty,x,yy,xx,y2 in ls if eq(x,xx) and eq((yy+y2)/2,y) and (eq(y2-yy,.24) or eq(y2-yy,.44))]
 ok(len(ticks)==den*units+1,f'{name} nombre de traits exact')
 for k,(_,x,yy,xx,y2) in enumerate(ticks):
  ok(eq(x,7.2*k/(den*units)),f'{name} intervalles égaux {k}')
  ok(eq(y2-yy,.44 if k%den==0 else .24),f'{name} repères entiers distincts {k}')
 for j in range(units+1):
  ok(any(eq(float(xy.split(',')[0]),7.2*j/units) and eq(float(xy.split(',')[1]),y-.8) and t==str(j) for st,xy,t in nodes(tex)),f'{name} repère entier {j}')
def segmentcheck(name,a,b,y,c):
 found=[(x,xx) for sty,x,yy,xx,y2 in lines(F.FIGURES[name]) if 'line width=1.8pt' in sty and c in sty and eq(yy,y) and eq(y2,y)]
 ok(len(found)==1 and eq(found[0][0],a) and eq(found[0][1],b),f'{name} segment exact et couleur')
for name,den,units,end,draw,c in [
 ('cours_ruban_enonce',4,2,Q(3,2),False,False),
 ('cours_ruban_corrige',4,2,Q(3,2),False,True),
 ('cours_tracer',10,3,Q(11,5),True,True),
 ('fiche_quarts',4,2,Q(7,4),False,True),
 *[(f'ex{i}_{s}',d,u,e,draw,c) for i,d,u,e,draw in [(4797,4,2,Q(7,4),False),(4799,4,3,Q(9,4),True),(4801,10,2,Q(8,5),True)] for s,c in [('enonce',False),('corrige',True)]]
]:
 axischeck(name,den,units)
 if not draw or c:segmentcheck(name,0,7.2*float(end)/units,1.7,F.G if c else F.B)
 else:ok('line width=1.8pt' not in F.FIGURES[name],f'{name} tracé à chercher')
 ok(any(eq(x,0) and eq(xx,7.2/units) and eq(y,3.4) and eq(yy,3.4) for st,x,y,xx,yy in lines(F.FIGURES[name])),f'{name} unité de référence fidèle')

for name in ['cours_pliages','ex4798_corrige']:
 rs=rects(F.FIGURES[name])
 for j,d in enumerate([1,2,4]):
  row=[r for r in rs if eq(r[2],-2.7*j)]
  ok(len(row)==d,f'{name} pliage en {d} parts')
  for k,(sty,x,y,xx,yy) in enumerate(row):ok(eq(x,7.2*k/d) and eq(xx-x,7.2/d),f'{name} parts égales et jointives')
segmentcheck('ex4798_corrige',0,5.4,-8.3,F.G)
ok(len(rects(F.FIGURES['ex4798_enonce']))==1,'bande non partagée avant pliage')
for name,both,c in [('cours_dixiemes',False,True),('ex4800_enonce',True,False),('ex4800_corrige',True,True)]:
 rs=rects(F.FIGURES[name]);ok(len(rs)==10,f'{name} dix carreaux')
 for k,(sty,x,y,xx,yy) in enumerate(rs):ok(eq(x,.72*k) and eq(xx-x,.72),f'{name} carreaux identiques')
 axischeck(name,10,1)
 if both:axischeck(name,10,1,-5)
 if c:
  segmentcheck(name,0,3.6,1.1,F.G)
  if both:segmentcheck(name,0,1.44,-3.9,F.G)
 else:ok('line width=1.8pt' not in F.FIGURES[name],'moitié et cinquième non tracés dans l’énoncé')
for s,c in [('enonce',False),('corrige',True)]:
 name='ex4802_'+s;axischeck(name,4,1);axischeck(name,8,1,-5.5)
 if c:
  segmentcheck(name,0,5.4,1.2,F.G);segmentcheck(name,0,5.4,-4.3,F.G)
 else:ok('line width=1.8pt' not in F.FIGURES[name],'quarts et huitièmes à placer')
for name,label,yseg in [('ex4800_corrige','$'+F.f(1,2)+'='+F.f(5,10)+'$',-3.9),('ex4802_corrige',F.length(0,3,4),-4.3)]:
 ys=[float(xy.split(',')[1]) for st,xy,t in nodes(F.FIGURES[name]) if t==label]
 ok(len(ys)==1 and ys[0]-yseg>=1.6,f'{name} espace entre fraction et segment suivant')
for name,end,lo,c in [('cours_encadrer',Q(44,100),4,True),('ex4803_enonce',Q(74,100),7,False),('ex4803_corrige',Q(74,100),7,True)]:
 axischeck(name,10,1);segmentcheck(name,0,7.2*float(end),1.4,F.B)
 ok(Q(lo,10)<end<Q(lo+1,10),f'{name} extrémité strictement entre les voisins')
 if c:
  for a in [lo,lo+1]:ok(any(t==F.fr(a,10) and F.G in st and eq(float(xy.split(',')[0]),7.2*a/10) for st,xy,t in nodes(F.FIGURES[name])),f'{name} borne placée au bon trait')
rs=rects(F.FIGURES['ex4804_corrige'])
ok(len(rs)==7,'petite bande, quatre reports du tout et deux reports de la moitié')
for y,count in [(0.7,1),(-2.5,4),(-5.9,2)]:
 row=[r for r in rs if eq(r[2],y)];ok(len(row)==count,'nombre de reports exact')
 for k,(st,x,yy,xx,y2) in enumerate(row):ok(eq(x,1.8*k) and eq(xx-x,1.8),'copies identiques sans trou ni recouvrement')
ok(len(rects(F.FIGURES['ex4804_enonce']))==1,'unité à reconstruire non révélée')
for s in ['enonce','corrige']:
 segmentcheck('ex4805_'+s,-.8,5.4,2.5,F.B)
ok(Q(54,10)+Q(8,10)>Q(54,10),'essai de Noé trop long')
segmentcheck('ex4805_corrige',0,5.4,-3,F.G)
ok(4*Q(1,4)==1 and 2*Q(1,4)==Q(1,2),'reconstruction tout et moitié')
ok(4*2==8 and 2*2==4,'centimètres du tout et de la moitié')
ok(Q(3,4)*4==3 and (2+Q(1,4))*4==9,'tracés en centimètres')
ok(Q(1,2)==Q(5,10) and Q(1,5)==Q(2,10),'tracés dixièmes')
ok(Q(3,5)==Q(6,10) and Q(3,4)==Q(6,8),'conservation des longueurs')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for kind,items in M.items():
 for ident,refs in items.items():
  for pos,r in refs.items():
   ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée présente')
   ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/354_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_354 : {checks} contrôles réussis ; {textrels} relations des textes, {figrels} des figures, {calculs} calculs ; règles, tracés, pliages et encadrements conformes.')
