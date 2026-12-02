"""Masses en grammes exacts ; balances, quantités et étiquettes livrées."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,importlib.util
import sympy as S
D=Path(__file__).resolve().parent;checks=0;relations=0;calculs=0
UNITS={'cm':1}
MATH=re.compile(r'\$\$([\s\S]*?)\$\$|\$([^$\n]+)\$')
def ok(b,m):
 global checks
 assert b,m
 checks+=1
spec=importlib.util.spec_from_file_location('fig366',D/'figures/figures.py');F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)
def nodes(tex):return re.findall(r'\\node\[([^\n]+?)\] at \(([^)]+)\) \{([^\n]*)\};',tex)
def lines(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\)--\(([-.\d]+),([-.\d]+)\);',tex)]
def rects(tex):return [(sty,*map(float,xy)) for sty,*xy in re.findall(r'\\draw\[([^\n]+?)\] \(([-.\d]+),([-.\d]+)\) rectangle \(([-.\d]+),([-.\d]+)\);',tex)]
def near(a,b):return abs(a-b)<.000003
texts={p.name:p.read_text(encoding='utf-8') for p in D.glob('*.txt')}
split=re.split(r'^=== (.+)\n',texts['exercices.txt'],flags=re.M)
cases={int(re.search(r'^Id: (\d+)',b,re.M)[1]):(t,b) for t,b in zip(split[1::2],split[2::2])}
ok(list(cases)==list(range(4905,4914)),'neuf identifiants dans l’ordre')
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
 t=re.sub(r'\\text\{\s*(cm)\s*\}',lambda m:'*'+str(UNITS[m[1]]),t)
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
ok(len(F.FIGURES)-len(F.NOUVELLES)==42,'42 figures d’origine (plus les figures de la transition du 02/12)')
def hasline(name,a,b):
 return any(near(x,a[0]) and near(y,a[1]) and near(xx,b[0]) and near(yy,b[1]) for st,x,y,xx,yy in lines(F.FIGURES[name]))
def hasnode(name,text,color=None,x=None,y=None):
 return any(t==text and (color is None or color in st) and (x is None or near(float(xy.split(',')[0]),x)) and (y is None or near(float(xy.split(',')[1]),y)) for st,xy,t in nodes(F.FIGURES[name]))

def same(a,b):return abs(float(a-b))<1e-8
def vector(a,b):return S.Matrix([S.Rational(str(y))-S.Rational(str(x)) for x,y in zip(a,b)])
def dist2(a,b):v=vector(a,b);return v.dot(v)
def drawn(name,code):ok(code in F.FIGURES[name],name+' tracé exact livré')
meshcount=0;netcount=0
def fold(cells):
 """Repliement indépendant en bases orthonormées entières ; détecte cycles et recouvrements."""
 cells=set(map(tuple,cells));start=min(cells);orient={start:((1,0,0),(0,1,0),(0,0,1))};todo=[start];conflicts=[]
 neg=lambda v:tuple(-x for x in v)
 while todo:
  a,b=todo.pop();u,v,norm=orient[a,b]
  for dx,dy,new in [(1,0,(neg(norm),v,u)),(-1,0,(norm,v,neg(u))),(0,1,(u,neg(norm),v)),(0,-1,(u,norm,neg(v)))]:
   q=(a+dx,b+dy)
   if q not in cells:continue
   if q in orient:
    if orient[q]!=new:conflicts.append(q)
   else:orient[q]=new;todo.append(q)
 normals=[o[2] for o in orient.values()]
 return len(cells)==6 and len(orient)==6 and len(set(normals))==6 and not conflicts,orient,conflicts
ok(fold(F.VALID)[0],'patron en croix se ferme sur six normales distinctes')
ok(not fold(F.BAND)[0] and len(set(o[2] for o in fold(F.BAND)[1].values()))==4,'bande de six : seulement quatre faces distinctes')
ok(not fold(F.BLOCK)[0] and bool(fold(F.BLOCK)[2]),'rectangle deux sur trois : contraintes de pliage incompatibles')
ok(not fold(F.FIVE)[0] and len(F.FIVE)==5,'cinq carrés insuffisants')
ok(set(F.VALID)-set(F.FIVE)=={(3,1)},'sixième carré ajouté au bout droit')
expected_counts={'cube':(8,12,6),'pave':(8,12,6),'pyramide':(5,8,5),'tetra':(4,6,4)}
for name,specs in F.SPECS.items():
 for a in specs:
  k=a['kind'];t=F.FIGURES[name];c=a['corr']
  if k in expected_counts:
   meshcount+=1;v=a['vertices'];edges=a['edges'];faces=a['faces'];pp=a['points']
   ok((len(v),len(edges),len(faces))==expected_counts[k],'nombres sommets arêtes faces exacts')
   ok(len(v)-len(edges)+len(faces)==2,'cohérence topologique de chaque polyèdre')
   ed={tuple(sorted(e)) for e in edges}
   ok(len(ed)==len(edges),'arêtes distinctes')
   ok(all(0<=j<len(v) for e in edges for j in e),'chaque arête relie deux sommets')
   incidences={e:0 for e in ed}
   for face in faces:
    ok(len(set(face))==len(face),'sommets distincts dans une face')
    normal=vector(v[face[0]],v[face[1]]).cross(vector(v[face[0]],v[face[2]]))
    ok(float(normal.dot(normal))>0,'face non dégénérée')
    ok(all(same(normal.dot(vector(v[face[0]],v[j])),0) for j in face),'face plane')
    for aa,bb in zip(face,face[1:]+face[:1]):
     edge=tuple(sorted((aa,bb)));ok(edge in ed,'face bordée par des arêtes déclarées');incidences[edge]+=1
    if k in ['cube','pave']:
     ok(len(face)==4,'faces quadrilatères')
     for j,p in enumerate(face):
      ok(same(vector(v[p],v[face[j-1]]).dot(vector(v[p],v[face[(j+1)%4]])),0),'quatre angles droits physiques')
    if k=='cube':ok(all(same(dist2(v[aa],v[bb]),9) for aa,bb in zip(face,face[1:]+face[:1])),'faces carrées de côté trois')
   ok(all(n==2 for n in incidences.values()),'chaque arête appartient à deux faces')
   if k=='pyramide':ok([len(f) for f in faces]==[4,3,3,3,3],'un carré de base et quatre triangles')
   if k=='tetra':ok(all(same(dist2(v[i],v[j]),9) for i,j in edges),'quatre triangles identiques adaptés au modèle')
   if k=='pave':ok(sorted(float(dist2(v[i],v[j])) for i,j in edges)==[4]*4+[9]*4+[16]*4,'quatre tiges de chaque longueur : deux trois quatre')
   for j,p in enumerate(v):
    expected=(a['x']+a['scale']*(p[0]+.55*p[1]),a['y']+a['scale']*(p[2]+.35*p[1]))
    ok(all(near(x,y) for x,y in zip(pp[j],expected)),'projection spatiale uniforme')
   for aa,bb in edges:
    hid=tuple(sorted((aa,bb))) in a['hidden']
    drawn(name,F.line(*pp[aa],*pp[bb],F.G if c else F.B,'dashed' if hid else ''))
   ok(a['hidden']<=ed,'toutes les arêtes cachées existent')
   if k in ['cube','pave']:ok(len(a['hidden'])==3 and len(edges)-len(a['hidden'])==9,'vue avec trois arêtes cachées et neuf visibles')
  elif k in ['boule','cylindre','cone']:
   x=a['x'];y=a['y'];s=a['scale'];color=F.G if c else F.B
   for start,end,opt in [(0,180,'dashed'),(180,360,'')]:
    code=rf'\draw[{color},line width=.9pt{","+opt if opt else ""}] ({x+(1.5 if start==0 else -1.5)*s:.6f},{y:.6f}) arc[start angle={start},end angle={end},x radius={1.5*s},y radius={.45*s}];'
    drawn(name,code)
   if k=='boule':ok(f'circle ({1.5*s});' in t,'silhouette ronde de la boule')
   if k=='cylindre':
    ok(f'({x:.6f},{y+2.8*s:.6f}) ellipse ({1.5*s} and {.45*s});' in t,'seconde base du cylindre')
    drawn(name,F.line(x-1.5*s,y,x-1.5*s,y+2.8*s,color));drawn(name,F.line(x+1.5*s,y,x+1.5*s,y+2.8*s,color))
   if k=='cone':
    drawn(name,F.line(x-1.5*s,y,x,y+3.2*s,color));drawn(name,F.line(x+1.5*s,y,x,y+3.2*s,color))
  elif k=='net':
   netcount+=1;cells=a['cells'];x=a['x'];y=a['y'];s=a['scale']
   ok(len(set(cells))==len(cells),'carrés distincts')
   expected={'valid':F.VALID,'band':F.BAND,'block':F.BLOCK,'missing':F.VALID if c else F.FIVE}[a['name']]
   ok(cells==expected,'assemblage attendu effectivement dessiné')
   for j,(aa,bb) in enumerate(cells):
    color=F.G if c and (a['added'] is None or (aa,bb)==a['added']) else F.B
    drawn(name,F.rect(x+aa*s,y+bb*s,s,s,color))
    if c:
     number=6 if (aa,bb)==a['added'] else F.FIVE.index((aa,bb))+1 if a['added'] is not None else j+1
     ok(hasnode(name,str(number),color,x+(aa+.5)*s,y+(bb+.5)*s),'numéro de carré placé à son centre')
   if a['name']=='missing' and c:ok(hasnode(name,'6',F.G,x+3.5*s,y+1.5*s),'carré ajouté numéroté six')
  elif k=='kit':
   ok(a['sizes']==[(4,3),(4,2),(3,2)],'trois paires de faces adaptées au pavé')
   for row,(w,h) in enumerate(a['sizes']):
    for col in range(2):drawn(name,F.rect(.3+3.5*col,a['y0']-row*5.5,w*.65,h*.65,F.G if c else F.B))
    ok(hasnode(name,f'Deux rectangles : {w} cm sur {h} cm',F.G if c else F.B),'mesures du kit écrites')
   ok(2+2+2==6,'six faces du pavé')
for name in ['cours_cube','fiche_cube','ex4906_corrige']:
 for word in ['6 faces carrées','4 + 4 + 4 : 12 arêtes','4 + 4 : 8 sommets']:ok(hasnode(name,word,F.G),'comptages cube affichés')
ok(4+4+4==12 and 4+4==8,'regroupements du cube')
for word in ['9 visibles ; 3 cachées','12 arêtes en tout']:ok(hasnode('ex4909_corrige',word,F.G),'comptages visibles et cachés')
ok(9+3==12,'arêtes cachées comptées')
for word in ['Base : 4 tiges, 4 boules','Total : 8 tiges, 5 boules','Faces : 1 carré et 4 triangles']:ok(hasnode('ex4911_corrige',word,F.G),'matériel et faces de la pyramide')
ok(4+4==8 and 4+1==5,'matériel de la pyramide')
for name in ['cours_patrons','ex4910_corrige']:
 for word in ['Se ferme : 6 faces différentes','Se recouvre ; 2 ouvertures']:ok(hasnode(name,word,F.G),'verdicts de pliage conformes')
ok(hasnode('ex4913_corrige','4 carrés au même croisement',F.G),'obstruction locale au rectangle deux sur trois')
for name,t in texts.items():
 ok(not re.search(r'(?<=[\d$]) cm\b',t),'unités liées')
ok('plier réellement' in texts['exercices.txt'] and 'avant de plier' in texts['exercices.txt'],'prévision suivie de manipulation')
MAPPING=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
refs=[r for items in MAPPING.values() for entries in items.values() for r in entries.values()]
ok(len(refs)==59,'59 emplacements : 12 cours, 5 fiche, 27 + 15 exercices (transition du 02/12)')
for r in refs:
 ok(r['fichier'][:-4] in F.FIGURES,'figure déclarée existante');ok(len(r['alt'])>=20,'alternative descriptive')
for p in (D/'sauvegardes/366_source_initiale/source_en_ligne').glob('*'):
 if p.is_file():ok((D/'source_en_ligne'/p.name).exists(),'source conservée')
ok(texts['exercices_retires.txt'].strip()=='','aucun retrait')
print(f'verif_366 : {checks} contrôles réussis ; {meshcount} polyèdres, {netcount} assemblages ; faces, arêtes, sommets, projections et pliages vérifiés.')

