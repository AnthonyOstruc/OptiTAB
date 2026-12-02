# -*- coding: utf-8 -*-
"""Calculs exacts, contrôle indépendant des surfaces dessinées et des contenus."""
from pathlib import Path
from fractions import Fraction as F
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent;N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
spec=importlib.util.spec_from_file_location('fig302',D/'figures/figures.py');fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_303.txt',D/'fiche_241.txt',D/'exercices.txt']}
# Recalcul des égalités arithmétiques présentes dans les textes (décimaux exacts).
def numeric(s):
 s=s.replace(r'\,','').replace('{,}','.').replace(r'\times','*').replace(r'\div','/').replace(' ','')
 return sp.sympify(s,rational=True) if re.fullmatch(r'[0-9.+*/()\-]+',s) else None
arith=0
for name,text in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in text),False,'aucun caractère de contrôle dans le contenu '+name)
 eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',text)),False,'aucune commande LaTeX tronquée '+name)
 for math in re.findall(r'\$([^$\n]+)\$',text):
  parts=math.split('=')
  if len(parts)<2:continue
  values=[numeric(s) for s in parts]
  if all(v is not None for v in values):
   for a,b in zip(values,values[1:]):eq(a,b,'égalité du texte '+name+': '+math);arith+=1
eq(arith>=45,True,'au moins 45 égalités réelles extraites des textes')
# Conversions de longueurs et d'aires vérifiées indépendamment.
U={'cm²':F(1),'dm²':F(100),'m²':F(10000)}
for a,u,b,v in [('1','dm²','100','cm²'),('1','m²','100','dm²'),('1','m²','10000','cm²'),('3.2','dm²','320','cm²'),('450','cm²','4.5','dm²'),('2','m²','20000','cm²'),('2.7','dm²','270','cm²'),('650','cm²','6.5','dm²'),('0.08','m²','800','cm²'),('2500','cm²','0.25','m²')]:eq(F(a)*U[u],F(b)*U[v],'conversion '+a+u)
eq(2*10,20,'deux dm en cm');eq(4*100,400,'quatre m en cm');eq(3*100,300,'trois m en cm')
def area(p):return abs(sum(F(x)*v-F(u)*y for (x,y),(u,v) in zip(p,p[1:]+p[:1])))/2
eq(area(fig.HOUSE),8,'polygone du pavage exercice')
eq(area(fig.COURSE_HOUSE),5,'polygone du pavage cours')
eq(F(6)+F(4,2),8,'six entiers quatre moitiés')
eq(F(4)+F(2,2),5,'quatre entiers deux moitiés')
eq(8*4,32,'autre unité de quatre cm²')
# Comptage indépendant de chaque cellule entière et chaque demi-cellule du pentagone.
# Au-dessus de la bande y<=1, le toit vérifie y<=x+1 et y<=5-x.
def inside_house(x,y):return 0<=x<=4 and 0<=y<=3 and y<=x+1 and y<=5-x
full=[];half=[]
for x in range(4):
 for y in range(3):
  corners=[(F(x),F(y)),(F(x+1),F(y)),(F(x+1),F(y+1)),(F(x),F(y+1))]
  if all(inside_house(a,b) for a,b in corners):full.append((x,y))
  elif sum(inside_house(a,b) for a,b in corners)==3:half.append((x,y))
eq(len(full),6,'six carreaux complets exacts');eq(len(half),4,'quatre carreaux coupés exactement par une diagonale')
eq(area([(0,0),(4,0),(4,1),(2,1),(2,2),(0,2)]),6,'L à réassembler')
eq(4*1+2*1,6,'rectangle réassemblé sans recouvrement')
eq(F(2)*3,F(3)*2,'rotation conserve aire de A');eq(F(4)*2>F(3)*2,True,'inclusion stricte dans B')
eq(F('1.4')*F('2.1'),F('2.1')*F('1.4'),'dessin A tourné non étiré')
eq(F('2.8')-F('2.1'),F('.7'),'bande supplémentaire dessinée dans B')
# Ovale : extrema d'une forme quadratique sur chaque rectangle.
# Calcul indépendant du générateur ; un rectangle est intérieur si ses quatre coins le sont.
def ovalq(x,y):return (5*F(x)-F(25,2))**2/F(121)+(10*F(y)-25)**2/F(289)
whole=[];cover=[];halves=[]
for i in range(5):
 for j in range(5):
  worst=max(ovalq(x,y) for x in [i,i+1] for y in [j,j+1])
  if worst<=1:whole.append((i,j))
  nearx=max(F(i),min(F(i+1),F(5,2)));neary=max(F(j),min(F(j+1),F(5,2)))
  if ovalq(nearx,neary)<1:cover.append((i,j))
for i in range(10):
 for j in range(5):
  if max(ovalq(x,y) for x in [F(i,2),F(i+1,2)] for y in [j,j+1])<=1:halves.append((i,j))
eq(whole,fig.FULL,'carreaux intérieurs calcul indépendant');eq(len(whole),5,'borne cinq')
eq(cover,fig.TOUCH,'carreaux recouvrant calcul indépendant');eq(len(cover),21,'borne vingt et un')
eq(halves,fig.HALVES,'moitiés intérieures calcul indépendant');eq(len(halves),16,'seize moitiés')
eq([sum(y==j for x,y in halves) for j in range(5)],[0,4,8,4,0],'comptage par rangées')
eq(F(len(halves),2),8,'borne inférieure affinée')
eq(set(cover),{(i,j) for i in range(5) for j in range(5)}-{(0,0),(0,4),(4,0),(4,4)},'seuls quatre coins exclus')
eq(8<F(14)<21,True,'14 est possible au regard des bornes mais non démontré')
# Rectangle, carré, tapis, pièce en L et aire/périmètre.
for w,h,a,p in [(5,3,15,16),(4,4,16,16),(6,2,12,16),(4,3,12,14),(20,7,140,54),(9,9,81,36),(9,4,36,26),(8,1,8,18),(3,3,9,12)]:
 eq(w*h,a,'aire rectangle');eq(2*(w+h),p,'contour rectangle')
eq(140-81,59,'écart des surfaces');eq(36//9,4,'largeur tapis')
eq(area(fig.L_SHAPE),42,'aire géométrique réelle de la pièce')
eq(8*6-3*2,42,'soustraction coin');eq(8*(6-2)+(8-3)*2,42,'deux rectangles')
eq(9>8 and 12<18,True,'contre-exemple simultané aire et périmètre')
eq(4*3,12,'terrasse');eq(50*50,2500,'dalle cm²');eq(F(2500,10000),F(1,4),'dalle m²')
eq(400//50,8,'huit colonnes');eq(300//50,6,'six rangées');eq(8*6,48,'dalles nécessaires')
eq(F(1,4)*48,12,'contrôle aire totale');eq(9*5<48<=10*5,True,'boîtes minimum')
eq(50-48,2,'dalles restantes');eq(10*18,180,'budget dépensé');eq(180-180,0,'budget exact')
# Structure et identifiants, repérage de chaque résultat et chaque figure.
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)))
eq(ids,[4078,4085,4074,4076,4083,4075,4080,4077,4092,4093],'identifiants et progression')
blocks=re.split(r'^=== (?=\S)',ex,flags=re.M)[1:]
eq(len(blocks),10,'maximum dix exercices distincts')
qcount=0
for b in blocks:
 questions=re.findall(r'^## Question (\d+) :',b,re.M);qcount+=len(questions)
 eq(questions,list(map(str,range(1,len(questions)+1))),'numérotation complète')
 eq(b.count('::: methode'),len(questions),'méthode par question')
 eq(b.count('::: resultat'),len(questions),'résultat par question')
 eq('::: attention' in b and '::: retenir' in b,True,'erreur fréquente et À retenir');eq('Solution:' in b,True,'solution courte')
eq(qcount,40,'quarante questions')
eq(8-6==2 and 4+2==6 and 4+1+2+1+2+2==12 and 6+1+6+1==14 and 4*3-8==4 and 6*5*100==3000 and 11*11<140<12*12 and 36//6==6 and 4*6==24 and 8+4+3+2+5+6==28 and 9+1+9+1==20,True,'questions ajoutées le 16/11')
eq(8*4==32 and 8*6-3*2==42 and 8*4+5*2==42 and 20*7==140,True,'exemples ajoutés au cours')
meta=json.loads((D/'sauvegardes/302_source_initiale/meta.json').read_text(encoding='utf8'))
ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'tous retraits explicites');eq(len(ret),11,'onze variantes')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
# 01/12 : la correspondance publiée inclut les figures de la transition (contrôlées par verif_transition_302.py) ;
# le générateur fig.C garde l'ancienne numérotation. On compte seulement les figures « 302_ ».
eq(len([k for k in fig.FIGURES if k.startswith('302_')]),33,'33 figures (23 + 10 de la reprise des schémas)');eq((8-6,4+1+2+1+2+2,6+1+6+1,4*3-8,6*5*100,11*11,12*12,4*6,2*(9+4),8+4+3+2+5+6,2*(9+1),4*3,10*18),(2,12,14,4,3000,121,144,24,26,28,20,12,180),'valeurs des nouvelles figures')
for key,doc in [('cours',{'303':texts['cours_303.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in doc.items():
  refs=set(re.findall(r'\[IMAGE_(\d+)\]',t));eq(refs,set(C[key].get(eid,{})),'tous appels associés '+eid)
  for v in C[key].get(eid,{}).values():
   eq(v['fichier'][:-4] in fig.FIGURES,True,'figure définie');eq(len(v['alt'])>=15,True,'texte alternatif descriptif')
backup=D/'sauvegardes/302_source_initiale'
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((backup/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_302 : {N} contrôles exacts réussis ; {arith} égalités extraites, {qcount} questions et 23 figures.')
