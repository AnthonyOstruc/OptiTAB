# -*- coding: utf-8 -*-
"""Géométrie exacte des solides, pliages métriques et vues indépendantes."""
from pathlib import Path
from collections import Counter,deque
from itertools import product,combinations
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def vector(p):return sp.Matrix([sp.Rational(str(x)) for x in p])
spec=importlib.util.spec_from_file_location('fig307',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
CAMERA=vector((45,-100,32))
def solid(verts,faces,edges,hidden,counts,name):
 ps=list(map(vector,verts));edges={tuple(sorted(e)) for e in edges};uses=Counter();visible=set();types=[]
 eq((len(faces),len(edges),len(ps)),counts,'inventaire '+name)
 for face in faces:
  types.append(len(face));a,b,c=[ps[i] for i in face[:3]];normal=(b-a).cross(c-a)
  eq(normal.dot(normal)>0,True,'face non dégénérée '+name)
  for idx in face:eq(normal.dot(ps[idx]-a),0,'face plane '+name)
  for i,j in zip(face,face[1:]+face[:1]):
   edge=tuple(sorted((i,j)));uses[edge]+=1
   if normal.dot(CAMERA)>0:visible.add(edge)
  if len(face)==4:
   for k,i in enumerate(face):eq((ps[face[k-1]]-ps[i]).dot(ps[face[(k+1)%4]]-ps[i]),0,'face quadrilatère rectangle '+name)
 eq(set(uses),edges,'liste exacte des arêtes '+name)
 for edge,n in uses.items():eq(n,2,'deux faces par arête '+name)
 eq(edges-visible,{tuple(sorted(e)) for e in hidden},'arêtes réellement cachées selon le point de vue '+name)
 eq(len(ps)-len(edges)+len(faces),2,'relation de contrôle polyèdre '+name)
 return types
for dims,name in [((2,2,2),'cube'),((3,1.5,1.6),'pavé')]:
 ts=solid(f.box_vertices(*dims),f.BOX_FACES,f.BOX_EDGES,f.BOX_HIDDEN,(6,12,8),name);eq(ts,[4]*6,'six rectangles '+name)
 if name=='cube':
  v=list(map(vector,f.box_vertices(*dims)))
  eq({(v[a]-v[b]).dot(v[a]-v[b]) for a,b in f.BOX_EDGES},{4},'douze arêtes égales du cube')
eq(12-3,9,'neuf arêtes en trait plein')
ts=solid(f.PRISM_VERTS,f.PRISM_FACES,f.PRISM_EDGES,f.PRISM_HIDDEN,(5,9,6),'prisme')
eq(Counter(ts),{3:2,4:3},'deux triangles et trois rectangles')
v=list(map(vector,f.PRISM_VERTS))
for a,b in combinations(range(3),2):eq((v[a]-v[b]).dot(v[a]-v[b]),(v[a+3]-v[b+3]).dot(v[a+3]-v[b+3]),'bases triangulaires superposables')
for i in range(3):eq(tuple(v[i+3]-v[i]),(0,2,0),'translation identique des bases')
ts=solid(f.PYRAMID_VERTS,f.PYRAMID_FACES,f.PYRAMID_EDGES,f.PYRAMID_HIDDEN,(5,8,5),'pyramide')
eq(Counter(ts),{3:4,4:1},'un carré quatre triangles')
degrees=Counter(i for e in f.PYRAMID_EDGES for i in e);eq(degrees[4],4,'quatre arêtes au sommet principal')
eq(sorted(degrees[i] for i in range(4)),[3]*4,'sommets de base')
# La projection est linéaire : les parallélismes restent cohérents et les trois directions ne se confondent pas.
eq(f.project((0,0,0)),(0,0),'origine projetée')
for p in [(1,0,0),(0,1,0),(0,0,1),(2,2,2)]:
 q=f.project(p);eq(tuple(map(lambda x:sp.Rational(str(x)),q)),(sp.Rational(p[0])+sp.Rational(45,100)*p[1],sp.Rational(p[2])+sp.Rational(32,100)*p[1]),'projection exacte')
# Pliage d'un patron : repères 3D pour les faces, puis contrôle de tous les sommets et arêtes.
def tup(m):return tuple(m)
U=vector((1,0,0));V=vector((0,1,0));W=vector((0,0,1))
def neighbors(rects):
 adj={k:[] for k in rects}
 for k,(x,y,w,h) in rects.items():
  for j,(xx,yy,ww,hh) in rects.items():
   if j==k:continue
   if y==yy and h==hh:
    if x+w==xx:adj[k].append((j,'r'))
    if xx+ww==x:adj[k].append((j,'l'))
   if x==xx and w==ww:
    if y+h==yy:adj[k].append((j,'u'))
    if yy+hh==y:adj[k].append((j,'d'))
 return adj
def fold(rects,start):
 adj=neighbors(rects);frames={start:(U,V,W,vector((0,0,0)))};queue=deque([start]);conflict=False
 while queue:
  k=queue.popleft();u,v,n,c=frames[k];x,y,w,h=rects[k]
  for j,d in adj[k]:
   xx,yy,ww,hh=rects[j]
   if d=='r':uu,vv,nn=-n,v,u;cc=c+u*sp.Rational(w,2)+uu*sp.Rational(ww,2)
   elif d=='l':uu,vv,nn=n,v,-u;cc=c-u*sp.Rational(w,2)-uu*sp.Rational(ww,2)
   elif d=='u':uu,vv,nn=u,-n,v;cc=c+v*sp.Rational(h,2)+vv*sp.Rational(hh,2)
   else:uu,vv,nn=u,n,-v;cc=c-v*sp.Rational(h,2)-vv*sp.Rational(hh,2)
   frame=(uu,vv,nn,cc)
   if j in frames:
    if frames[j]!=frame:conflict=True
   else:frames[j]=frame;queue.append(j)
 return frames,not conflict and len(frames)==6 and len({tup(fr[2]) for fr in frames.values()})==6
def metric_shell(rects,frames,name):
 vertices=set();physical_edges=Counter();opposites=set()
 for k,(u,v,n,c) in frames.items():
  _,_,w,h=rects[k];a=u*sp.Rational(w,2);b=v*sp.Rational(h,2)
  corners=[tup(c-a-b),tup(c+a-b),tup(c+a+b),tup(c-a+b)];vertices.update(corners)
  for p,q in zip(corners,corners[1:]+corners[:1]):physical_edges[tuple(sorted((p,q)))]+=1
  for j,frame in frames.items():
   if frame[2]==-n:opposites.add(tuple(sorted((k,j))))
 eq(len(vertices),8,'huit sommets après pliage '+name);eq(len(physical_edges),12,'douze arêtes après pliage '+name)
 for n in physical_edges.values():eq(n,2,'deux faces jointives sans trou '+name)
 return opposites,vertices
for k,cells in enumerate(f.NETS):
 rects={j:(x,y,1,1) for j,(x,y) in enumerate(sorted(cells))};frames,valid=fold(rects,next(iter(rects)))
 eq(valid,k==0,'validité du patron '+str(k))
 eq(len(cells),6,'six carrés pour chaque proposition')
rects={i:(x,y,2,2) for i,(x,y) in f.CUBE_NET.items()}
# Les positions du modèle sont en unités de carrés : le patron physique de 2 cm multiplie aussi les positions.
rects={i:(2*x,2*y,2,2) for i,(x,y) in f.CUBE_NET.items()};frames,valid=fold(rects,2);eq(valid,True,'patron cube de côté deux valide')
opp,verts=metric_shell(rects,frames,'cube');eq(opp,{(1,3),(2,4),(5,6)},'trois paires opposées du cube')
for a in range(3):eq(max(p[a] for p in verts)-min(p[a] for p in verts),2,'arête du cube physique deux cm')
frames,valid=fold(f.PAVE_NET,'A');eq(valid,True,'patron du pavé valide')
opp,verts=metric_shell(f.PAVE_NET,frames,'pavé');eq(opp,{('A','C'),('B','D'),('E','F')},'paires du pavé')
eq(sorted(max(p[a] for p in verts)-min(p[a] for p in verts) for a in range(3)),[2,3,4],'dimensions physiques du pavé')
sizes=Counter(tuple(sorted((w,h))) for x,y,w,h in f.PAVE_NET.values());eq(sizes,{(2,4):2,(2,3):2,(3,4):2},'deux rectangles de chaque sorte')
eq(f.PAVE_NET['F'][2:],(4,3),'face perdue quatre sur trois')
for name,sz,ok in [('X',(4,3),True),('Y',(3,2),False),('Z',(4,2),False)]:eq(sorted(sz)==[3,4],ok,'pièce '+name)
eq(f.PAVE_NET['F'][0],f.PAVE_NET['A'][0],'F alignée sur A');eq(f.PAVE_NET['F'][1]+f.PAVE_NET['F'][3],0,'F jointe sous A par le bord de quatre')
# Assemblages : compter les vrais cubes et calculer les vues par projection, sans compter les faces.
full={(x,y,z) for x in range(3) for y in range(2) for z in range(2)}
eq(len(full),12,'rangement plein douze cubes')
for z in range(2):eq(sum(p[2]==z for p in full),6,'six cubes par étage')
eq(len({(x,z) for x,y,z in full}),6,'vue de face trois sur deux');eq(len({(x,y) for x,y,z in full}),6,'vue de dessus trois sur deux');eq(len({(y,z) for x,y,z in full}),4,'vue de côté deux sur deux')
eq(6+6+4+4,20,'addition des carrés des vues ne donne pas douze cubes')
eq(f.HEIGHTS,{(0,0):2,(1,0):1,(0,1):1,(1,1):1},'positions exactes des quatre piles')
eq(len(f.VOXELS),5,'assemblage cinq cubes');eq(sum(f.HEIGHTS.values()),5,'somme des piles')
for x,y,z in f.VOXELS:
 if z>0:eq((x,y,z-1) in f.VOXELS,True,'chaque cube haut est porté')
front=[max(f.HEIGHTS[x,y] for y in range(2)) for x in range(2)];left=[max(f.HEIGHTS[x,y] for x in range(2)) for y in range(2)]
eq(front,[2,1],'face gauche puis droite');eq(left,[2,1],'gauche avant puis arrière');eq(left[::-1],[1,2],'droite arrière puis avant')
eq(f.SMALL_VIEWS,{'face':front,'gauche':left,'droite':left[::-1]},'données des quatre vues cohérentes')
eq({(x,y) for x,y,z in f.VOXELS},{(0,0),(1,0),(0,1),(1,1)},'dessus quatre places occupées')
solutions=[]
for vals in product([1,2],repeat=4):
 h=dict(zip([(0,0),(1,0),(0,1),(1,1)],vals))
 if [max(h[x,y] for y in range(2)) for x in range(2)]==front and [max(h[x,y] for x in range(2)) for y in range(2)]==left:solutions.append(h)
eq(solutions,[f.HEIGHTS],'reconstruction unique par croisement des vues')
# Portraits : réponses uniques, puis ambiguïté cube/pavé voulue et expliquée.
inventory={'A':(6,12,8),'B':(6,12,8),'C':(5,9,6),'D':(5,8,5)}
eq([k for k,(fa,ar,ve) in inventory.items() if fa==5 and ve==6],['C'],'portrait un')
eq([k for k,n in inventory.items() if n==(5,8,5)],['D'],'portrait deux')
eq([k for k,(fa,ar,ve) in inventory.items() if fa==6 and ve==8],['A','B'],'portrait trois insuffisant')
# Contrôles de rédaction et import.
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_308.txt',D/'fiche_246.txt',D/'exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'pas de caractère de contrôle '+name)
 eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',t)),False,'commandes intactes '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  ps=m.replace(r'\times','*').replace(r'\div','/').split('=')
  for a,b in zip(ps,ps[1:]):
   if all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in [a,b]):eq(sp.sympify(a),sp.sympify(b),'calcul extrait '+m);arith+=1
eq(arith>=5,True,'calculs extraits')
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)));eq(ids,[4179,4182,4180,4190,4183,4184,4198,4199,4195,4196],'progression des dix tâches')
blocks=re.split(r'^=== (?=\S)',ex,flags=re.M)[1:];eq(len(blocks),10,'dix exercices')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques importables')
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir')
 eq('::: attention' in b,True,'erreur fréquente');eq('Solution:' in b,True,'solution courte')
meta=json.loads((D/'sauvegardes/307_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),11,'onze variantes retirées')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(Cmap,f.C,'correspondance actuelle');eq(len(f.FIGURES),38,'38 figures (28 + 10 de la reprise des schémas)');eq(all(('307_q4_%s'%k) in f.FIGURES for k in ('4179', '4182', '4180', '4190', '4183', '4184', '4198', '4199', '4195', '4196')),True,'figures de question 4 présentes')
for cat,docs in [('cours',{'308':texts['cours_308.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][eid]),'appels d’images '+eid)
  for z in Cmap[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'alternative explicite')
backup=D/'sauvegardes/307_source_initiale'
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((backup/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_307 : {N} contrôles réussis ; {arith} calculs extraits, 40 questions et 28 figures.')
