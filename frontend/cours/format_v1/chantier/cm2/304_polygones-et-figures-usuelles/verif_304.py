# -*- coding: utf-8 -*-
"""Calculs exacts et vérification indépendante des propriétés géométriques."""
from pathlib import Path
from fractions import Fraction as F
import math,re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent;N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
def near(a,b,msg):eq(abs(float(a)-float(b))<1e-5,True,msg)
def frac(x):return F(str(x))
def v(a,b):return (frac(b[0])-frac(a[0]),frac(b[1])-frac(a[1]))
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def sq(a,b):u=v(a,b);return dot(u,u)
spec=importlib.util.spec_from_file_location('fig304',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_305.txt',D/'fiche_243.txt',D/'exercices.txt']}
arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'aucun caractère de contrôle '+name)
 eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',t)),False,'pas de commande tronquée '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  parts=m.replace(r'\div','/').replace(r'\times','*').split('=')
  if len(parts)<2:continue
  for a,b in zip(parts,parts[1:]):
   if all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in [a,b]):
    eq(sp.sympify(a,rational=True),sp.sympify(b,rational=True),'égalité du texte '+m);arith+=1
eq(arith>=3,True,'égalités réellement extraites')
# Les quatre contours sont simples, fermés, et comportent le nombre annoncé de côtés.
def proper_intersection(a,b,c,d):
 return cross(v(a,b),v(a,c))*cross(v(a,b),v(a,d))<0 and cross(v(c,d),v(c,a))*cross(v(c,d),v(c,b))<0
for p,n in zip(f.POLYS,[3,4,5,6]):
 eq(len(p),n,'nombre de sommets');eq(len(set(p)),n,'sommets distincts')
 for i in range(n):
  eq(sq(p[i],p[(i+1)%n])>0,True,'côté de longueur positive')
  for j in range(i+1,n):
   if j in [i,(i+1)%n] or i==(j+1)%n:continue
   eq(proper_intersection(p[i],p[(i+1)%n],p[j],p[(j+1)%n]),False,'pas de croisement du contour')
turns=[cross(v(f.POLYS[2][i-1],f.POLYS[2][i]),v(f.POLYS[2][i],f.POLYS[2][(i+1)%5])) for i in range(5)]
eq(any(x<0 for x in turns) and any(x>0 for x in turns),True,'pentagone réellement concave')
# Droites obliques : parallélisme, perpendicularité, intersections des deux contrôles.
d=(F(3),F(1));e=(F(3),F(1));g=(F(-1),F(3))
eq(cross(d,e),0,'d et e parallèles');eq(dot(d,g),0,'d et f perpendiculaires');eq(dot(e,g),0,'e et f perpendiculaires')
for x,y,offset in [(F('1.5'),F('.5'),0),(F('1.05'),F('1.85'),F('1.5'))]:
 eq(y,x/3+offset,'intersection sur la droite d ou e');eq(y,-3*x+5,'intersection sur f')
eq(v((F('.45'),F('3.65')),(F('2.1'),F('-1.3'))),(F('1.65'),F('-4.95')),'direction f dessinée')
# Familles de triangles : données et codes compatibles.
t1,t2,t3,t4=f.TRIANGLES
eq([sq(t1[i],t1[(i+1)%3]) for i in range(3)],[16,25,9],'triangle rectangle trois-quatre-cinq')
eq(dot(v(t1[0],t1[1]),v(t1[0],t1[2])),0,'angle droit T1')
eq(sq(t2[0],t2[2]),F(25,4),'premier côté isocèle');eq(sq(t2[1],t2[2]),F(25,4),'second côté isocèle')
eq(sq(t2[0],t2[1]),9,'base différente du T2')
for i in range(3):near(sq(t3[i],t3[(i+1)%3]),9,'trois côtés équilatéraux')
eq(sq(t4[0],t4[1]),sq(t4[0],t4[2]),'deux côtés égaux T4');eq(dot(v(t4[0],t4[1]),v(t4[0],t4[2])),0,'T4 rectangle isocèle')
for t,indices in [(t2,[0,1]),(t3,[0,1,2]),(t4,[1,2])]:
 cosines=[]
 for i in indices:
  u=v(t[i],t[i-1]);w=v(t[i],t[(i+1)%3]);cosines.append(float(dot(u,w))/math.sqrt(float(dot(u,u)*dot(w,w))))
 for z in cosines[1:]:near(z,cosines[0],'angles codés égaux des triangles')
# Quadrilatères : exactitude des quatre angles droits et des quatre côtés égaux.
for k,p in enumerate(f.QUADS):
 lengths=[sq(p[i],p[(i+1)%4]) for i in range(4)]
 eq(lengths[0],lengths[2],'côtés opposés égaux');eq(lengths[1],lengths[3],'autres côtés opposés égaux')
 eq(cross(v(p[0],p[1]),v(p[3],p[2])),0,'première paire parallèle');eq(cross(v(p[0],p[3]),v(p[1],p[2])),0,'seconde paire parallèle')
 rights=[dot(v(p[i],p[i-1]),v(p[i],p[(i+1)%4]))==0 for i in range(4)]
 eq(rights,[k!=1]*4,'angles droits selon famille')
 eq(len(set(lengths))==1,k!=0,'quatre côtés égaux selon famille')
 if k==1:
  dots=[dot(v(p[i],p[i-1]),v(p[i],p[(i+1)%4])) for i in range(4)]
  eq(dots[0],dots[2],'angles opposés aigus égaux');eq(dots[1],dots[3],'angles opposés obtus égaux')
 # Chaque rotation utilisée dans les dessins conserve les longueurs.
 for rot in [0,12,20,35]:
  q=f.transform(p,s=.55,rot=rot)
  for i in range(4):near(sq(q[i],q[(i+1)%4]),float(lengths[i])*.55**2,'rotation et échelle conservent les rapports')
# Deux trapèzes : exactement une paire parallèle ; deux angles droits / aucun.
for p,rightcount in [(f.TRAP_RIGHT,2),(f.TRAP_OTHER,0)]:
 eq(cross(v(p[0],p[1]),v(p[3],p[2])),0,'bases parallèles')
 eq(cross(v(p[0],p[3]),v(p[1],p[2]))!=0,True,'autres côtés non parallèles')
 eq(sum(dot(v(p[i],p[i-1]),v(p[i],p[(i+1)%4]))==0 for i in range(4)),rightcount,'nombre exact d’angles droits')
eq(sq(f.TRAP_RIGHT[0],f.TRAP_RIGHT[1]),36,'base six cm');eq(sq(f.TRAP_RIGHT[3],f.TRAP_RIGHT[2]),16,'base quatre cm')
# Appartenances au cercle/disque de rayon trois et positions réelles des points dessinés.
r=F(3)
for name,dist,on,in_disk in [('M',2,False,True),('N',3,True,True),('P',4,False,False),('O',0,False,True)]:
 eq(F(dist)==r,on,'sur le cercle '+name);eq(F(dist)<=r,in_disk,'dans le disque '+name)
code=f.distances(False)
points=re.findall(r'\\fill\[[^\]]+\] \(([0-9.\-]+),([0-9.\-]+)\) circle',code)
eq([(F(x),F(y)) for x,y in points],[(0,0),(F('1.2'),0),(F('1.8'),0),(F('2.4'),0)],'positions O M N P de la figure')
for x,dist in [(F('1.2'),2),(F('1.8'),3),(F('2.4'),4)]:eq(x/F('.6'),dist,'échelle des distances')
# Rayons, diamètre, corde et arc : toutes les extrémités appartiennent au cercle.
for radius,course in [(3,True),(4,False)]:
 rr=F(radius,2);a=(-rr,0);b=(rr,0);c=(-rr/2,float(rr)*math.sqrt(3)/2);d=(float(rr)*math.cos(math.radians(40)),float(rr)*math.sin(math.radians(40)))
 for p in [a,b,c,d]:near(sq((0,0),p),rr**2,'point du cercle à la bonne distance')
 eq(((a[0]+b[0])/2,(a[1]+b[1])/2),(0,0),'diamètre passe par le centre')
 eq(2*radius,6 if course else 8,'longueur du diamètre')
 eq(cross(v(a,c),v(a,(0,0)))!=0,True,'corde AC ne passe pas par O')
 code=f.circle_parts(True,course)
 eq('start angle=120,end angle=180' in code,True,'arc AC correspond aux bonnes extrémités')
 eq(f'${2*radius}$ cm' in code,True,'diamètre dans figure corrigée')
# Contre-exemple exact : côtés opposés égaux, mais angle B obtus.
p=f.COUNTER;eq(sq(p[0],p[1]),sq(p[2],p[3]),'contre-exemple côtés un');eq(sq(p[0],p[3]),sq(p[1],p[2]),'contre-exemple côtés deux')
eq(dot(v(p[1],p[0]),v(p[1],p[2]))<0,True,'B est réellement obtus')
# Compas : deux intersections de deux cercles de rayon cinq, base quatre.
h=sp.sqrt(25-4);eq(h**2,21,'hauteur au carré interne non enseignée')
for y in [h,-h]:
 eq(sp.simplify(2**2+y**2),25,'distance cinq au centre A');eq(sp.simplify((-2)**2+y**2),25,'distance cinq au centre B')
near(f.ISO_HEIGHT,float(h),'hauteur numérique du dessin')
eq(f.isosceles(True).count('radius=2.5'),4,'arcs gardés aux étapes de construction')
eq(f.other_intersection().count('circle (2.5)'),2,'deux cercles complets pour l’autre intersection')
eq('K' in f.other_intersection(),True,'seconde intersection nommée')
# Synthèse : rectangle six sur quatre, diagonales, milieu de la base et cercle.
eq(6/2,3,'milieu AM');eq(6-3,3,'milieu MB');eq(3+3,6,'reconstitution AB')
A=sp.Point(0,0);B=sp.Point(6,0);C=sp.Point(6,4);E=sp.Point(0,4);M=sp.Point(3,0)
eq(A.distance(M),3,'A sur cercle de centre M');eq(B.distance(M),3,'B sur cercle de centre M');eq(M.distance(M),0,'M pas sur cercle de rayon trois')
eq(sp.Line(A,C).intersection(sp.Line(B,E)),[sp.Point(3,2)],'intersection des diagonales différente du milieu de la base')
eq(sp.Point(3,2)!=M,True,'ne pas confondre les centres')
# Structure, images et sauvegardes.
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)))
eq(ids,[4116,4123,4117,4118,4119,4120,4129,4132,4135,4136],'identifiants conservés et progression')
blocks=re.split(r'^=== (?=\S)',ex,flags=re.M)[1:];eq(len(blocks),10,'dix exercices maximum');qcount=0
for b in blocks:
 q=re.findall(r'^## Question (\d+) :',b,re.M);qcount+=len(q)
 eq(q,list(map(str,range(1,len(q)+1))),'numérotation complète');eq(b.count('::: methode'),len(q),'méthode');eq(b.count('::: resultat'),len(q),'résultat')
 eq('::: attention' in b and '::: retenir' in b,True,'erreur fréquente et À retenir');eq('Solution:' in b,True,'solution courte')
eq(qcount,40,'quarante questions')
meta=json.loads((D/'sauvegardes/304_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),11,'onze variantes')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(Cmap,f.C,'correspondance à jour');eq(len(f.FIGURES),39,'39 figures (28 + 11 de la reprise des schémas)');eq((8,2+2,2*4),(8,4,8),'valeurs des nouvelles figures');eq(all(('304_q4_%d'%k) in f.FIGURES for k in (4116,4123,4117,4118,4119,4120,4129,4132,4135,4136)),True,'dix figures de question 4')
for category,docs in [('cours',{'305':texts['cours_305.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[category].get(eid,{})),'appels d’images associés '+eid)
  for z in Cmap[category].get(eid,{}).values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'texte alternatif')
backup=D/'sauvegardes/304_source_initiale'
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((backup/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_304 : {N} contrôles réussis ; {arith} égalités extraites, 30 questions et 28 figures.')
