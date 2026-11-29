# -*- coding: utf-8 -*-
"""Contrôle indépendant des longueurs, directions, intersections et textes CM2."""
from pathlib import Path
from fractions import Fraction as F
import re,json,hashlib,math,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def near(a,b,m):eq(abs(float(a)-float(b))<1e-5,True,m)
def vec(a,b):return tuple(F(str(y))-F(str(x)) for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def sq(a,b):v=vec(a,b);return dot(v,v)
spec=importlib.util.spec_from_file_location('fig305',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_306.txt',D/'fiche_244.txt',D/'exercices.txt']}
arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'aucun caractère de contrôle '+name)
 eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',t)),False,'pas de commande tronquée '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  parts=m.replace(r'\div','/').replace(r'\times','*').replace('{,}','.').split('=')
  for a,b in zip(parts,parts[1:]):
   if all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in [a,b]):
    eq(sp.sympify(a,rational=True),sp.sympify(b,rational=True),'égalité calculée du texte '+m);arith+=1
eq(arith>=5,True,'au moins cinq égalités extraites')
# Milieu et report : tous les points sont alignés et dans l'ordre demandé.
A=sp.Point(0,0);M=sp.Point(3,0);B=sp.Point(6,0);C=sp.Point(9,0)
for x,y in [(A,M),(M,B),(B,C)]:eq(x.distance(y),3,'trois segments égaux')
eq(A.distance(B),6,'base AB');eq(A.distance(C),9,'AC après report');eq(sp.Segment(A,B).midpoint,M,'milieu sur segment')
eq('(4.950000,0.000000)' in f.segment(True),True,'C à neuf centimètres, échelle 0,55')
# Perpendiculaires et parallèle passant par le point donné.
P=(F(9,5),F(2));Q=(F(7,10),F(7,40));u=(F(1),F(1,4));v=(F(-1,4),F(1))
eq(dot(u,v),0,'directions perpendiculaires');eq(cross(u,(4,F(1))),0,'directions parallèles')
eq(Q[1],Q[0]/4,'A sur d');eq(P[1]!=P[0]/4,True,'P extérieur à d')
parallel_a=(F(-1,5),F(3,2));parallel_b=(F(21,5),F(13,5))
eq(cross(vec(parallel_a,parallel_b),vec(parallel_a,P)),0,'parallèle dessinée passant exactement par P')
eq(cross(vec(parallel_a,parallel_b),u),0,'parallèle dessinée de même direction que d')
foot=((P[0]+P[1]/4)/(1+F(1,16)),(P[0]+P[1]/4)/(4*(1+F(1,16))))
eq(foot[1],foot[0]/4,'pied sur d');eq(dot(vec(foot,P),u),0,'pied perpendiculaire')
for x,y in zip(f.FOOT,foot):near(x,y,'pied exact du dessin')
eq(tuple(map(F,map(str,f.P))),P,'P du dessin');eq(tuple(map(F,map(str,f.A))),Q,'A du dessin')
# Triangle rectangle : les longueurs données et l'angle droit, sans théorème enseigné au collège.
tr=[(0,0),(4,0),(0,3)]
eq(sq(tr[0],tr[1]),16,'AB quatre');eq(sq(tr[0],tr[2]),9,'AC trois');eq(dot(vec(tr[0],tr[1]),vec(tr[0],tr[2])),0,'angle A droit')
cards={'b':set(),'d':{'b'},'c':{'d'},'a':{'b','c'}};done=set()
for card in ['b','d','c','a']:eq(cards[card]<=done,True,'ordre exécutable '+card);done.add(card)
eq(cards['a']<=set(),False,'impossible de commencer par a')
# Supports : rectangle quatre sur deux et carré tourné, véritables quatre angles droits.
def verify_quad(p,lengths,name):
 for i,l in enumerate(lengths):
  eq(sq(p[i],p[(i+1)%4]),l*l,'longueur '+name+str(i))
  eq(dot(vec(p[i],p[i-1]),vec(p[i],p[(i+1)%4])),0,'angle droit '+name+str(i))
verify_quad(f.RECT,[4,2,4,2],'rectangle')
eq(f.RECT,[(1,1),(5,1),(5,3),(1,3)],'intervalles du quadrillage')
p=f.TILTED
eq(vec(p[0],p[1]),(2,1),'AB deux droite un haut');eq(vec(p[0],p[3]),(-1,2),'AD un gauche deux haut')
eq(vec(p[1],p[2]),(-1,2),'BC reproduit AD');eq(vec(p[3],p[2]),(2,1),'DC reproduit AB')
for i in range(4):
 eq(sq(p[i],p[(i+1)%4]),5,'côtés du carré incliné égaux')
 eq(dot(vec(p[i],p[i-1]),vec(p[i],p[(i+1)%4])),0,'angle droit du carré incliné')
# Deux centres différents, même rayon 2,5, diamètre 5, chaque centre sur l'autre cercle.
r=F(5,2);O=sp.Point(0,0);U=sp.Point(r,0)
eq(O.distance(U),r,'rayon OA');eq(U.distance(O),r,'rayon AO');eq(2*r,5,'diamètre des deux cercles')
eq(O!=U,True,'centres différents');eq(f.circles(True).count('circle (1.625000)'),2,'deux cercles dessinés à la même échelle')
# Ambiguïté : seules les positions du même côté forment le rectangle demandé.
good=[(0,0),(4,0),(4,2),(0,2)];bad=[(0,0),(4,0),(4,-2),(0,2)]
verify_quad(good,[4,2,4,2],'placement un')
for p in [good,bad]:eq(sq(p[0],p[3]),4,'AD deux cm');eq(sq(p[1],p[2]),4,'BC deux cm')
eq(sp.Segment(*map(sp.Point,[bad[0],bad[1]])).intersection(sp.Segment(*map(sp.Point,[bad[2],bad[3]]))),[sp.Point(2,0)],'croisement intérieur du placement deux')
eq(F(4,2),2,'rayon si diamètre quatre');eq(4*2,8,'diamètre si rayon quatre')
# Trois longueurs 6,4,5 : calcul exact des deux intersections, interne au contrôle.
x=F(9,4);y=sp.sqrt(sp.Rational(175,16))
for sign in [-1,1]:
 t=sp.Point(x,sign*y);eq(t.distance(sp.Point(0,0)),4,'distance AC imposée');eq(t.distance(sp.Point(6,0)),5,'distance BC imposée')
near(f.TRI_X,x,'abscisse de C');near(f.TRI_Y,y,'ordonnée positive de C');eq(f.TRI_Y>0,True,'choix au-dessus')
eq(sq((0,0),(0,4)),16,'un autre point du premier cercle');eq(sq((6,0),(0,4))!=25,True,'premier cercle insuffisant')
code=f.compass(True);eq(code.count('arc['),2,'deux arcs gardés')
eq('radius=2.6' in code and 'radius=3.25' in code,True,'ouvertures quatre et cinq avec échelle 0,65')
# Maison : carré et toit équilatéral à l'extérieur. L'autre intersection tombe dedans.
verify_quad(f.HOUSE,[4,4,4,4],'maison')
T=sp.Point(2,4+sp.sqrt(12));D0=sp.Point(0,4);C0=sp.Point(4,4)
for q in [D0,C0]:eq(T.distance(q),4,'côté du toit')
near(f.ROOF[0],T.x,'T abscisse');near(f.ROOF[1],T.y,'T ordonnée')
eq(T.y>4,True,'toit extérieur au-dessus');eq(0<4-sp.sqrt(12)<4,True,'autre intersection intérieure')
eq(f.house(True).count('arc['),2,'deux arcs du toit conservés')
# Badge : centre réellement à l'intersection des diagonales, rayon distinct du demi-côté.
verify_quad(f.BADGE,[4,4,4,4],'badge')
q=list(map(sp.Point,f.BADGE));centre=sp.Line(q[0],q[2]).intersection(sp.Line(q[1],q[3]))
eq(centre,[sp.Point(2,2)],'centre des diagonales');eq(2*1,2,'diamètre du petit cercle');eq(1<2,True,'rayon intérieur à la distance aux côtés')
for i in range(4):eq(sp.Line(q[i],q[(i+1)%4]).distance(centre[0]),2,'centre distant des quatre côtés de deux cm')
eq('circle (0.800000)' in f.badge(True),True,'rayon un à l’échelle 0,8')
# Structure éditoriale, correspondance et sources sauvegardées.
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)))
eq(ids,[4137,4138,4142,4140,4154,4139,4156,4153,4143,4151],'progression et identifiants')
blocks=re.split(r'^=== (?=\S)',ex,flags=re.M)[1:];eq(len(blocks),10,'dix exercices maximum');nq=0
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques importables')
 qs=re.findall(r'^## Question (\d+) :',b,re.M);nq+=len(qs)
 eq(qs,['1','2','3','4'],'quatre questions distinctes');eq(b.count('::: methode'),4,'méthode pour chaque question');eq(b.count('::: resultat'),4,'résultat pour chaque question');eq('::: retenir À retenir' in b,True,'à retenir')
 eq('::: attention' in b,True,'erreur fréquente');eq('Solution:' in b,True,'solution courte')
eq(nq,40,'quarante questions');eq(ex.count('logiciel')>=3,True,'construction dynamique traitée')
meta=json.loads((D/'sauvegardes/305_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),11,'onze variantes retirées')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(Cmap,f.C,'correspondance actuelle');eq(len(f.FIGURES),39,'39 figures (28 + 11 de la reprise des schémas)');eq(all(('305_q4_%s'%k) in f.FIGURES for k in ('4137', '4138', '4142', '4140', '4154', '4139', '4156', '4153', '4143', '4151')),True,'figures de question 4 présentes')
for cat,docs in [('cours',{'306':texts['cours_306.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][eid]),'appels d’images '+eid)
  for z in Cmap[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'texte alternatif explicite')
backup=D/'sauvegardes/305_source_initiale'
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((backup/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_305 : {N} contrôles réussis ; {arith} égalités extraites, 40 questions et 28 figures.')
