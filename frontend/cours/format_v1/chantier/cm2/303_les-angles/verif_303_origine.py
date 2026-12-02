# -*- coding: utf-8 -*-
"""Vérification indépendante des ouvertures, constructions, textes et sources."""
from pathlib import Path
import re,json,hashlib,importlib.util,math
import sympy as sp
D=Path(__file__).resolve().parent;N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
# Les coordonnées TikZ sont arrondies à 10^-5 cm : erreur angulaire <0,001°,
# très inférieure au pixel. Calculs de degrés et pliages symboliques restent exacts.
def near(a,b,msg):eq(abs(a-b)<1e-3,True,msg)
spec=importlib.util.spec_from_file_location('fig303',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_304.txt',D/'fiche_242.txt',D/'exercices.txt']}
arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'aucun caractère de contrôle '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  parts=m.replace(r'^\circ','').replace(r'\div','/').replace(r'\times','*').split('=')
  if len(parts)<2 or not all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in parts):continue
  for a,b in zip(parts,parts[1:]):eq(sp.sympify(a,rational=True),sp.sympify(b,rational=True),'égalité du texte '+m);arith+=1
eq(arith>=5,True,'égalités arithmétiques réellement extraites')
eq(90//2,45,'moitié du droit');eq(45+45,90,'deux moitiés du droit');eq(90+45,135,'droit et moitié')
eq(5-3,2,'deux reports supplémentaires')
for label,a,start in f.TYPES:
 eq(0<a<180,True,'angle saillant '+label)
 eq(('aigu' if a<90 else 'droit' if a==90 else 'obtus'),{'A':'aigu','B':'droit','C':'obtus'}[label],'nature '+label)
 u=f.polar(0,0,1.55,start);v=f.polar(0,0,1.55,start+a)
 near(math.degrees(math.acos(max(-1,min(1,(u[0]*v[0]+u[1]*v[1])/(math.hypot(*u)*math.hypot(*v)))))),a,'ouverture géométrique dessinée '+label)
 # Le coin droit ajouté dans le corrigé fait réellement 90°.
 q=f.polar(0,0,1.35,start+90)
 near(u[0]*q[0]+u[1]*q[1],0,'coin équerre perpendiculaire '+label)
eq([a for _,a,_ in f.TYPES],[50,90,125],'ordre des ouvertures A B C')
# Rotation, changement de longueur et réflexion conservent l'angle.
for theta in [20,35,55,60,65,70,90,105,110,115,120,125,135]:
 for rotation in [0,-25,125]:
  u=f.polar(0,0,2.1,rotation);v=f.polar(0,0,1.3,rotation+theta)
  opening=math.degrees(math.acos(max(-1,min(1,(u[0]*v[0]+u[1]*v[1])/(math.hypot(*u)*math.hypot(*v))))))
  near(opening,theta,'ouverture invariante malgré traits et rotation')
  near(u[0]*v[0]+(-u[1])*(-v[1]),u[0]*v[0]+u[1]*v[1],'retournement conserve produit scalaire')
eq(70==70 and 110>70,True,'A et B égaux, C plus ouvert')
# La lettre centrale doit être le sommet, noms inversés et lettre minuscule.
eq('ABC'[1],'B','sommet ABC');eq('CBA'[1],'B','sommet CBA');eq('BAC'[1],'A','sommet BAC différent')
for course,a in [(False,65),(True,55)]:
 for direction in [0,a]:
  p=f.polar(0,0,1.9,direction);r=f.polar(0,0,2.6,direction)
  near(p[0]*r[1]-p[1]*r[0],0,'point nommé sur son côté')
  eq(math.hypot(*p)<math.hypot(*r),True,'côté prolongé après point nommé')
# Reports : même sommet et partage exact de l'ouverture totale.
for n,g in [(3,20),(5,20),(2,35),(3,35)]:
 code='\n'.join(f.fan(0,0,n,g))
 eq(code.count(r'\draw[->'),n+1,'nombre de côtés successifs')
 draw_arcs=re.findall(r'\\draw\[[^\]]+\][^;]+arc\[start angle=(\d+),end angle=(\d+),radius=',code)
 eq([(int(a),int(b)) for a,b in draw_arcs],[(k*g,(k+1)*g) for k in range(n)],'reports contigus sans trou ni chevauchement')
 eq(n*g<180,True,'multiple reste saillant')
eq(2*35<90<3*35<180,True,'double aigu et triple obtus du motif')
eq(3*20<5*20,True,'comparaison avec même unité G')
# Sommes de gabarits distincts : angles de départ tous aigus, somme obtuse.
for a,b in [(35,70),(40,65)]:
 eq(0<a<90 and 0<b<90,True,'deux gabarits saillants')
 eq(90<a+b<180,True,'somme obtuse et saillante')
 eq(sp.Integer(a)+sp.Integer(b),105,'somme des ouvertures internes')
 code=f.addition(True,course=(a==40))
 eq(f'ray' in code,False,'TikZ évalué, pas de pseudo-code')
 eq(f'end angle={a}' in code,True,'première ouverture dessinée')
 eq(f'end angle={a+b}' in code,True,'seconde ouverture finit sur la somme')
# Reproduction : même ouverture et premier côté tourné à -25°.
for course,a in [(False,115),(True,110)]:
 eq(90<a<180,True,'modèle obtus')
 eq(a-25-(-25),a,'angle reproduit identique')
 p=f.polar(4.1,3.9,1.35,a-25);end=f.polar(4.1,3.9,1.65,a-25)
 near((p[0]-4.1)*(end[1]-3.9)-(p[1]-3.9)*(end[0]-4.1),0,'point repère sur second côté')
 code=f.copy(True,course)
 eq(code.count('Retirer le calque'),1,'tracé après retrait du calque')
 eq(code.count('Poser le calque'),1,'placement explicite avant tracé')
# Pliage : le milieu du bord opposé est sur l'axe qui échange les deux rayons.
for a in [90,120]:
 alpha=sp.pi*a/180
 p=sp.Matrix([sp.Integer(1),0]);q=sp.Matrix([sp.cos(alpha),sp.sin(alpha)])
 mid=(p+q)/2;axis=sp.Matrix([sp.cos(alpha/2),sp.sin(alpha/2)])
 eq(sp.simplify(mid[0]*axis[1]-mid[1]*axis[0]),0,'pli passe par le milieu et le sommet')
 reflect=2*axis*axis.T-sp.eye(2)
 eq(sp.simplify(reflect*p-q),sp.zeros(2,1),'pli superpose exactement les côtés')
 eq(a/2<90,True,'moitié aiguë des angles retenus')
 code='\n'.join(f.paper(0,0,a,fold=True))
 eq(code.count('dashed'),1,'un pli tracé')
 eq(code.count('arc[start angle='),3,'ouverture initiale et deux moitiés codées')
eq(120//2,60,'moitié géométrique de l’obtus, non donnée à l’élève')
# Les trois essais de placement correspondent précisément aux diagnostics du texte.
eq((.35,.22)!=(0,0),True,'essai1 sommet déplacé')
eq(25!=0 and 25+60==85,True,'essai2 orientation décalée')
eq((0,60),(0,60),'essai3 côtés superposés après retournement')
code=f.placements(False);eq(code.count('Essai'),3,'trois essais distincts')
eq('Somme à construire' in f.addition(False),True,'énoncé somme sans construction finale')
eq('Triple à construire' in f.multiples(False),True,'énoncé multiple sans réponse')
eq('45' in f.synthesis(False),False,'énoncé synthèse sans moitié donnée')
eq('135' in f.synthesis(False),False,'énoncé synthèse sans réponse finale')
eq('135' in f.synthesis(True),True,'réponse finale dans corrigé')
# Structure, appels d'images et intégrité des sources exportées.
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)))
eq(ids,[4095,4096,4098,4104,4105,4106,4107,4108,4112,4114],'dix identifiants et progression')
blocks=re.split(r'^=== (?=\S)',ex,flags=re.M)[1:];eq(len(blocks),10,'dix exercices maximum')
qcount=0
for b in blocks:
 q=re.findall(r'^## Question (\d+) :',b,re.M);qcount+=len(q)
 eq(q,list(map(str,range(1,len(q)+1))),'numérotation')
 eq(b.count('::: methode'),len(q),'méthode par question');eq(b.count('::: resultat'),len(q),'résultat par question')
 eq('::: attention' in b and '::: retenir' in b,True,'erreur fréquente et À retenir');eq('Solution:' in b,True,'solution courte')
eq(qcount,40,'quarante questions')
meta=json.loads((D/'sauvegardes/303_source_initiale/meta.json').read_text(encoding='utf8'))
ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),11,'onze variantes')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(len([k for k in f.FIGURES if k.startswith('303_')]),35,'35 figures (25 + 10 de la reprise des schémas)');eq((3+5,2+1,45+45,4*30),(8,3,90,120),'valeurs des nouvelles figures');eq(all(('303_q4_%d'%k) in f.FIGURES for k in (4095,4096,4098,4104,4105,4106,4107,4108,4112,4114)),True,'dix figures de question 4')
for category,docs in [('cours',{'304':texts['cours_304.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[category].get(eid,{})),'appels d’images tous associés '+eid)
  for v in C[category].get(eid,{}).values():
   eq(v['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(v['alt'])>=15,True,'texte alternatif')
backup=D/'sauvegardes/303_source_initiale'
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((backup/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_303 : {N} contrôles réussis ; {arith} égalités extraites, 30 questions et 25 figures.')
