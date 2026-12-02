# -*- coding: utf-8 -*-
"""Points, figures et cases vérifiés indépendamment par géométrie exacte."""
from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
spec=importlib.util.spec_from_file_location('fig306',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
def axisline(axis):
 kind,k=axis
 if kind=='v':return sp.Line(sp.Point(k,0),sp.Point(k,1))
 if kind=='h':return sp.Line(sp.Point(0,k),sp.Point(1,k))
 if kind=='up':return sp.Line(sp.Point(0,0),sp.Point(1,1))
 return sp.Line(sp.Point(0,k),sp.Point(k,0))
def check_point(p,a,expected):
 P=sp.Point(p);Q=P.reflect(axisline(a));eq(Q,sp.Point(expected),'image indépendante')
 eq(sp.Point(f.reflect(p,a)),Q,'image calculée par le dessin')
 eq(axisline(a).distance(P),axisline(a).distance(Q),'mêmes distances à l’axe')
 eq(Q.reflect(axisline(a)),P,'retour au point initial')
 if P!=Q:
  eq(axisline(a).contains(sp.Segment(P,Q).midpoint),True,'milieu sur l’axe')
  eq(axisline(a).is_perpendicular(sp.Line(P,Q)),True,'segment et axe perpendiculaires')
 else:eq(axisline(a).contains(P),True,'point fixe sur l’axe')
 return Q
def check_figure(points,a,expected):
 qs=[check_point(p,a,q) for p,q in zip(points,expected)];ps=list(map(sp.Point,points))
 for i in range(len(ps)):
  for j in range(i+1,len(ps)):eq(ps[i].distance(ps[j]),qs[i].distance(qs[j]),'toutes les distances conservées')
 if len(ps)>=3:
  eq(abs(sp.Polygon(*ps).area),abs(sp.Polygon(*qs).area),'aire conservée')
  for i in range(len(ps)):
   u=ps[i-1]-ps[i];v=ps[(i+1)%len(ps)]-ps[i];uu=qs[i-1]-qs[i];vv=qs[(i+1)%len(ps)]-qs[i]
   eq(u.dot(v)/(u.distance(sp.Point(0,0))*v.distance(sp.Point(0,0))),uu.dot(vv)/(uu.distance(sp.Point(0,0))*vv.distance(sp.Point(0,0))),'angles conservés')
 return qs
for n,expected in [('A',(6,4)),('B',(7,1)),('M',(4,2))]:check_point(f.VERTICAL[n],f.VAX,expected)
eq(axisline(f.VAX).distance(sp.Point(f.VERTICAL['A'])),2,'A deux intervalles de l’axe')
eq(axisline(f.VAX).distance(sp.Point(f.VERTICAL['B'])),3,'B trois intervalles de l’axe')
flag_expected={'S':(2,3),'T':(2,1),'U':(5,1),'V':(2,2)}
for n,p in f.FLAG.items():check_point(p,f.HAX,flag_expected[n])
eq(min(flag_expected,key=lambda n:axisline(f.HAX).distance(sp.Point(flag_expected[n]))),'S','S prime le plus proche')
eq(flag_expected['T'][1]<flag_expected['S'][1],True,'haut du mât devient bas')
check_figure([f.FLAG[n] for n in 'TUV'],f.HAX,[flag_expected[n] for n in 'TUV'])
# Diagonales de chacun des deux sens ; trajets relatifs depuis un point de l'axe.
for n,p,q in [('A',f.UP_POINTS['A'],(2,4)),('M',f.UP_POINTS['M'],(3,3)),('O',f.UP_POINTS['O'],(1,1))]:check_point(p,f.UPAX,q)
eq(tuple(sp.Point(f.UP_POINTS['A'])-sp.Point(f.UP_POINTS['O'])),(3,1),'trajet vers A')
eq(tuple(sp.Point(2,4)-sp.Point(f.UP_POINTS['O'])),(1,3),'trajet vers A prime')
check_point(f.DOWN_POINTS['A'],f.DOWNAX,(4,5));check_point(f.DOWN_POINTS['B'],f.DOWNAX,(4,3));check_point(f.DOWN_POINTS['O'],f.DOWNAX,(3,3))
eq(sp.Point(f.DOWN_POINTS['A']).distance(sp.Point(f.DOWN_POINTS['B'])),2,'segment horizontal deux intervalles')
eq(sp.Point(4,5).distance(sp.Point(4,3)),2,'segment vertical deux intervalles')
eq(sp.Point(4,5).x,sp.Point(4,3).x,'image verticale')
for p,q in [((1,0),(0,1)),((0,1),(1,0)),((-1,0),(0,-1)),((0,-1),(-1,0))]:check_point(p,f.UPAX,q)
for p,q in [((4,3),(3,2)),((3,2),(4,3)),((2,3),(3,4)),((3,4),(2,3))]:check_point(p,f.DOWNAX,q)
# Triangle, y compris tous les côtés, angles et l'aire.
check_figure(list(f.TRIANGLE.values()),f.TRIAX,[(9,1),(6,1),(8,4)])
for n,d in [('A',4),('B',1),('C',3)]:eq(axisline(f.TRIAX).distance(sp.Point(f.TRIANGLE[n])),d,'distance du sommet '+n)
eq(sp.Point(f.TRIANGLE['A']).distance(sp.Point(f.TRIANGLE['B'])),3,'AB trois intervalles')
# Axes usuels : égalité des ensembles de sommets par réflexion et échec des diagonales du rectangle.
sq=[sp.Point(0,0),sp.Point(2,0),sp.Point(2,2),sp.Point(0,2)]
rect=[sp.Point(0,0),sp.Point(3,0),sp.Point(3,sp.Rational(3,2)),sp.Point(0,sp.Rational(3,2))]
sqaxes=[sp.Line(sp.Point(1,0),sp.Point(1,1)),sp.Line(sp.Point(0,1),sp.Point(1,1)),sp.Line(sq[0],sq[2]),sp.Line(sq[1],sq[3])]
for a in sqaxes:eq({p.reflect(a) for p in sq},set(sq),'axe du carré')
eq(len(sqaxes),4,'quatre axes du carré')
rectaxes=[sp.Line(sp.Point(sp.Rational(3,2),0),sp.Point(sp.Rational(3,2),1)),sp.Line(sp.Point(0,sp.Rational(3,4)),sp.Point(1,sp.Rational(3,4)))]
for a in rectaxes:eq({p.reflect(a) for p in rect},set(rect),'axe du rectangle')
for a in [sp.Line(rect[0],rect[2]),sp.Line(rect[1],rect[3])]:eq({p.reflect(a) for p in rect}!=set(rect),True,'diagonale du rectangle non axe')
tri=[sp.Point(0,0),sp.Point(2,0),sp.Point(1,sp.sqrt(3))]
for i,p in enumerate(tri):
 a=sp.Line(p,sp.Segment(tri[(i+1)%3],tri[(i+2)%3]).midpoint);eq({q.reflect(a) for q in tri},set(tri),'axe du triangle équilatéral')
for v in [(1,0),(0,1),(1,1),(2,3),(-3,1)]:
 a=sp.Line(sp.Point(0,0),sp.Point(v));q=sp.Point(3,4).reflect(a);eq(q.distance(sp.Point(0,0)),5,'toute droite par le centre conserve le cercle')
# Mauvais glissement : même forme, mauvaise distance à l'axe ; vrai reflet retourné.
eq(axisline(f.GLIDEAX).distance(sp.Point(3,2)),1,'P à un intervalle');eq(axisline(f.GLIDEAX).distance(sp.Point(7,2)),3,'R à trois intervalles')
q=check_figure(f.GLIDE_ORIGINAL,f.GLIDEAX,[(7,1),(7,4),(5,2)])
eq(f.GLIDE_BAD,[(x+4,y) for x,y in f.GLIDE_ORIGINAL],'fausse image est une translation')
eq(set(map(sp.Point,f.GLIDE_BAD))!=set(q),True,'copie glissée différente du reflet')
# Reconstruction dans l'autre sens : les primes sont dans le nom, aucune irréversibilité.
check_figure(list(f.INVERSE.values()),f.HAX,[(2,7),(5,7),(4,5),(2,5)])
for n,d in [('A',3),('B',3),('C',1),('D',1)]:eq(axisline(f.HAX).distance(sp.Point(f.INVERSE[n])),d,'distance de la figure connue '+n)
# Vérifier chaque case par les quatre coins, indépendamment de la formule des cases.
def verify_cell(p,a):
 x,y=p;corners=[sp.Point(x,y),sp.Point(x+1,y),sp.Point(x+1,y+1),sp.Point(x,y+1)];q=[v.reflect(axisline(a)) for v in corners]
 low=(min(v.x for v in q),min(v.y for v in q));eq(tuple(f.reflect_cell(p,a)),low,'case image correcte')
 eq(abs(sp.Polygon(*q).area),1,'case image aire un');return tuple(map(int,low))
ref={verify_cell(p,f.UPAX) for p in f.LOGO};eq(ref,{(0,3),(0,4),(1,4),(2,4)},'quatre cases du logo')
eq(len(f.LOGO),4,'quatre cases initiales');eq(f.LOGO & ref,set(),'aucun chevauchement');eq(len(f.LOGO|ref),8,'huit cases finales')
for x,y in f.LOGO:eq(y+1<x,True,'cases initiales strictement sous la diagonale')
eq(len(ref)*1,4,'aire ajoutée quatre cm2');eq(len(f.LOGO|ref)*1,8,'aire totale huit cm2')
left={verify_cell(p,f.VAX) for p in f.MOTIF};eq(left,{(2,5),(1,5),(1,6)},'premier reflet vertical')
top=f.MOTIF|left;eq(len(top),6,'six cases du haut');bottom={verify_cell(p,f.HAX) for p in top};allcells=top|bottom
eq(len(allcells),12,'douze cases finales');eq(len(top&bottom),0,'groupes distincts')
for a in [f.VAX,f.HAX]:eq({verify_cell(p,a) for p in allcells},allcells,'motif invariant par chaque pliage')
for right,up in [(True,True),(False,True),(True,False),(False,False)]:eq(sum((x>4)==right and (y>4)==up for x,y in allcells),3,'trois cases par partie')
# Textes, calculs et structure importable.
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_307.txt',D/'fiche_245.txt',D/'exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'pas de caractères de contrôle '+name)
 eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',t)),False,'commandes intactes '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  ps=m.replace(r'\times','*').replace(r'\div','/').split('=')
  for a,b in zip(ps,ps[1:]):
   if all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in [a,b]):eq(sp.sympify(a),sp.sympify(b),'calcul textuel '+m);arith+=1
eq(arith>=4,True,'calculs extraits')
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)));eq(ids,[4158,4159,4160,4161,4172,4162,4177,4175,4174,4178],'progression des dix tâches')
blocks=re.split(r'^=== (?=\S)',ex,flags=re.M)[1:];eq(len(blocks),10,'dix exercices')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques importables')
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq('::: retenir À retenir' in b,True,'à retenir')
 eq(b.count('::: methode'),4,'méthodes complètes');eq(b.count('::: resultat'),4,'résultats complets');eq('::: attention' in b,True,'erreur fréquente');eq('Solution:' in b,True,'solution courte')
meta=json.loads((D/'sauvegardes/306_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),11,'onze variantes retirées')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(Cmap,f.C,'correspondance à jour');eq(len(f.FIGURES),38,'38 figures (27 + 11 de la reprise des schémas)');eq(all(('306_q4_%s'%k) in f.FIGURES for k in ('4158', '4159', '4160', '4161', '4172', '4162', '4177', '4175', '4174', '4178')),True,'figures de question 4 présentes')
for cat,docs in [('cours',{'307':texts['cours_307.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][eid]),'appels d’images '+eid)
  for z in Cmap[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'alternative explicite')
backup=D/'sauvegardes/306_source_initiale'
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((backup/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_306 : {N} contrôles réussis ; {arith} calculs extraits, 40 questions et 27 figures.')
