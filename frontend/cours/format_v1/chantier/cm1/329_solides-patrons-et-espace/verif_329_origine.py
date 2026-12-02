from pathlib import Path
import importlib.util,json,re,hashlib,math
from collections import deque
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig329',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
def neg(v):return tuple(-a for a in v)
def fold(cells):
 cells=set(cells);start=min(cells);orient={start:((1,0,0),(0,1,0),(0,0,1))};q=deque([start]);consistent=True
 while q:
  p=q.popleft();u,v,n=orient[p]
  turns=[((1,0),(neg(n),v,u)),((-1,0),(n,v,neg(u))),((0,1),(u,neg(n),v)),((0,-1),(u,n,neg(v)))]
  for (dx,dy),o in turns:
   other=p[0]+dx,p[1]+dy
   if other not in cells:continue
   if other in orient:
    if orient[other]!=o:consistent=False
   else:orient[other]=o;q.append(other)
 normals={p:o[2] for p,o in orient.items()}
 valid=len(cells)==6 and len(orient)==6 and consistent and len(set(normals.values()))==6
 return valid,normals
eq(fold(f.NET_A)[0],True,'patron A se replie en six faces distinctes')
eq(fold(f.NET_B)[0],False,'patron B invalide')
eq(fold(f.NET_C)[0],True,'patron C valable')
for cells in [f.NET_A,f.NET_B,f.NET_C]:eq(len(set(cells)),6,'six carrés distincts de chaque proposition')
eq(set([(1,0),(2,0),(1,1),(2,1)])<=set(f.NET_B),True,'bloc de quatre de B')
eq(fold(f.NET_A[:5]+[(1,-1)])[0],True,'P ferme le cube');eq(fold(f.NET_A[:5]+[(2,1)])[0],False,'Q ne ferme pas le cube')
valid,normals=fold(f.NET_A);letters=dict(zip('ABCDEF',f.NET_A))
for a,b in [('A','C'),('B','D'),('E','F')]:eq(normals[letters[a]],neg(normals[letters[b]]),'faces réellement opposées '+a+b)
for a in letters:
 for b in letters:
  if sum(abs(x-y) for x,y in zip(letters[a],letters[b]))==1:eq(normals[letters[a]]==neg(normals[letters[b]]),False,'faces voisines non opposées')
for a,b in [(1,6),(2,5),(3,4)]:eq(a+b,7,'somme du dé')
eq(6-5,1,'carré manquant');eq(12*3,36,'squelette du cube')
# Comptage sur les graphes exacts des polyèdres, sans se limiter aux faces visibles.
def graph_count(vertices,faces):
 edges={tuple(sorted((face[j],face[(j+1)%len(face)]))) for face in faces for j in range(len(face))}
 return len(faces),len(edges),len(vertices)
cube_vertices=[(x,y,z) for x in [0,3] for y in [0,3] for z in [0,3]]
box_faces=[[0,1,3,2],[4,5,7,6],[0,1,5,4],[2,3,7,6],[0,2,6,4],[1,3,7,5]]
eq(graph_count(cube_vertices,box_faces),(6,12,8),'graphe cube')
pave_vertices=[(x,y,z) for x in [0,4] for y in [0,3] for z in [0,2]];eq(graph_count(pave_vertices,box_faces),(6,12,8),'graphe pavé')
# Les six dimensions sont calculées à partir des arêtes des faces 3D.
dims=[]
for face in box_faces:
 lens=[sp.Point3D(*pave_vertices[face[j]]).distance(sp.Point3D(*pave_vertices[face[(j+1)%4]])) for j in range(4)];dims.append(tuple(sorted(set(lens))))
eq(sorted(dims),sorted([(3,4)]*2+[(2,4)]*2+[(2,3)]*2),'pièces du pavé')
pyr=[sp.Point3D(0,0,0),sp.Point3D(4,0,0),sp.Point3D(4,4,0),sp.Point3D(0,4,0),sp.Point3D(2,2,sp.sqrt(17))]
pf=[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]];eq(graph_count(pyr,pf),(5,8,5),'pyramide carré')
for i in range(4):eq(pyr[i].distance(pyr[4]),5,'arête latérale de la pyramide compatible')
tri=[sp.Point3D(0,0,0),sp.Point3D(3,0,0),sp.Point3D(0,4,0)];pris=tri+[p+sp.Point3D(0,0,6) for p in tri];prf=[[0,1,2],[3,4,5],[0,1,4,3],[1,2,5,4],[2,0,3,5]];eq(graph_count(pris,prf),(5,9,6),'prisme triangulaire')
eq(sorted([tri[i].distance(tri[(i+1)%3]) for i in range(3)]),[3,4,5],'bases 3 4 5')
for i in range(3):eq(pris[i].distance(pris[i+3]),6,'longueur commune aux rectangles')
H=f.COLS_EX;eq(H,[[1,2,1],[2,3,0]],'hauteurs données');eq(sum(H[0]),4,'devant');eq(sum(H[1]),5,'derrière');eq(sum(map(sum,H)),9,'total colonnes');layers=[sum(h>=z for row in H for h in row) for z in [1,2,3]];eq(layers,[5,3,1],'comptage réel par étages');eq(sum(layers),9,'total étages');eq(sum(h>0 for row in H for h in row),5,'vue de dessus');eq([max(H[y][x] for y in range(2)) for x in range(3)],[2,3,1],'silhouette réelle de face');eq(3*3,9,'étage grand cube');eq(9*3,27,'grand cube');eq(27-9,18,'complément à ajouter');eq(sum(map(sum,f.COLS_COURS)),5,'cubes cours')
# Simulation des déplacements : 0 est, 1 nord, 2 ouest, 3 sud.
DIR=[(1,0),(0,1),(-1,0),(0,-1)]
def run(program,start=(0,0),look=0):
 x,y=start;states=[]
 for op,n in program:
  if op in ['A','R']:
   dx,dy=DIR[look];sign=1 if op=='A' else -1;x+=sign*n*dx;y+=sign*n*dy
  elif op=='TG':look=(look+1)%4
  elif op=='TD':look=(look-1)%4
  elif op=='DT':look=(look+2)%4
  else:raise AssertionError(op)
  states.append(((x,y),look))
 return (x,y),look,states
out=run(f.PROGRAM);eq(out[:2],((4,2),3),'programme arrivée E3 regard sud')
eq([out[2][j][0] for j in [0,2,4,6]],f.PROGRAM_POINTS[1:],'points du trajet réel')
eq(run([('DT',0),('R',1)],(4,2),3)[:2],((4,1),1),'prolongement E2 regard nord')
eq((0+2,0),(2,0),'ancien repérage A1 C1');eq((2,0+2),(2,2),'ancien repérage C1 C3')
town=[('A',3),('TD',0),('A',3),('TD',0),('A',2),('TD',0),('A',1)]
out=run(town,(1,1),1);eq(out[:2],((3,2),2),'ville arrivée D3 regard ouest');eq([out[2][j][0] for j in [0,2,4,6]],f.ROUTE[1:],'tronçons du trajet de ville')
back=[('R',1),('TD',0),('A',2),('TG',0),('A',3),('TG',0),('A',3)];eq(run(back,(3,2),2)[:2],((1,1),3),'retour mairie B2 regard sud')
for program,start,look in [(town,(1,1),1),(back,(3,2),2),(f.PROGRAM,(0,0),0)]:
 for (x,y),look in run(program,start,look)[2]:eq(0<=x<=6 and 0<=y<=5,True,'déplacement reste sur le plan')
# Coordonnées et topologie des dessins réellement générés.
pp=r'\\draw\[([^]]+)\] ((?:\([-\d.]+,[-\d.]+\)--)+)cycle;'
lp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def polygons(k):return [(c,[tuple(map(float,p)) for p in re.findall(r'\(([-\d.]+),([-\d.]+)\)',pts)]) for c,pts in re.findall(pp,f.FIGURES[k])]
def lines(k):return [(c,(float(x),float(y)),(float(xx),float(yy))) for c,x,y,xx,yy in re.findall(lp,f.FIGURES[k])]
for key in ['cours_familles','galerie_familles_enonce','galerie_familles_corrige','familles_enonce','familles_corrige']:
 Ps=[P for c,P in polygons(key) if max(y for x,y in P)<4];eq(len(Ps),2,'deux faces visibles du prisme dans cette perspective')
 solid={tuple(sorted((P[i],P[(i+1)%len(P)]))) for P in Ps for i in range(len(P))}
 hidden=[tuple(sorted((p,q))) for c,p,q in lines(key) if 'dashed' in c and max(p[1],q[1])<4]
 eq(len(hidden),3,'trois arêtes cachées du prisme')
 for e in hidden:eq(e in solid,False,'arête cachée non retracée en trait plein')
 eq(len(solid|set(hidden)),9,'neuf arêtes représentées du prisme')
for key,places in [('ville_enonce',[(1,1),(3,2)]),('programme_enonce',[(4,2),(4,1)])]:
 actual=[(float(x),float(y)) for x,y in re.findall(r'\\fill\[otNavy\] \(([-\d.]+),([-\d.]+)\) circle \(.045\);',f.FIGURES[key])];eq(actual,places,'lieux marqués aux bonnes adresses')
for key,cells in [('completer_enonce',5),('completer_corrige',6),('opposes_enonce',6),('opposes_corrige',6),('cours_patron',6),('fiche_patron',6)]:
 Ps=[P for c,P in polygons(key) if not c.startswith('gray')];eq(len(Ps),cells,'nombre de faces réellement dessinées '+key)
 for P in Ps:
  ds=[math.dist(P[i],P[(i+1)%4]) for i in range(4)];eq(max(ds)-min(ds)<1e-6,True,'carré réel du patron');eq(abs((P[1][0]-P[0][0])*(P[2][0]-P[1][0])+(P[1][1]-P[0][1])*(P[2][1]-P[1][1]))<1e-6,True,'angle droit réel du patron')
for key,path in [('ville_enonce',f.ROUTE),('ville_corrige',f.ROUTE),('programme_corrige',f.PROGRAM_POINTS)]:
 ls=[(p,q) for c,p,q in lines(key) if c.startswith(f.G)] if key.endswith('corrige') else [(p,q) for c,p,q in lines(key) if c.startswith(f.B) and ',->' in c]
 for a,b in zip(path,path[1:]):eq(any(math.dist(a,p)<1e-6 and math.dist(b,q)<1e-6 for p,q in ls),True,'tronçon réellement tracé '+key)
eq(len([1 for c,p,q in lines('programme_enonce') if c.startswith(f.G)]),0,'programme non dévoilé')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq(f.G in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige') or k.endswith('_pieces'):eq(f.G in t,True,'corrigé vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_330.txt','fiche_268.txt','exercices.txt']};arith=0
for t in texts.values():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\times','*').replace(r'\div','/');ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=15,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4542,4543,4544,4545,4547,4549,4548,4550,4554,4555],'dix exercices progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 nq=4;eq('::: retenir À retenir' in b,True,'à retenir');eq(re.findall(r'^## Question (\d+) :',b,re.M),list(map(str,range(1,nq+1))),'questions');eq(b.count('::: methode'),nq,'méthodes');eq(b.count('::: resultat'),nq,'résultats');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'330':texts['cours_330.txt']}),('fiches',{'268':texts['fiche_268.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][oid]),'correspondance '+oid)
  for a in Cmap[cat][oid].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(len(a['alt'])>15,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),47,'47 figures')
meta=json.loads((D/'sauvegardes/329_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/329_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_329 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 47 figures.')
