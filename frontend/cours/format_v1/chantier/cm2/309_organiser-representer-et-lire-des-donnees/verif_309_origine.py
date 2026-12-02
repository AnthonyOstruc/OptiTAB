# -*- coding: utf-8 -*-
"""Calcul indépendant et lecture des coordonnées TikZ réelles, sans production."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import hashlib,importlib.util,json,math,re
import sympy as sp
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('fig309',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
def near(a,b,msg):eq(abs(a-b)<1e-6,True,msg)
# Les données sont reprises séparément des chaînes de rédaction.
raw='pied vélo bus pied vélo pied bus vélo pied bus pied vélo'.split()
eq(Counter(raw),{'pied':5,'vélo':4,'bus':3},'enquête');eq(raw,f.SURVEY,'liste de la figure');eq(len(raw),12,'total');eq(5>F(12,2),False,'pas de majorité')
table=[[14,10],[9,15]]
eq(table[1][1],15,'croisement');eq(sum(row[0] for row in table),23,'colonne musée');eq(sum(map(sum,table)),48,'total');eq(list(map(sum,table)),[24,24],'lignes');eq([sum(row[i] for row in table) for i in range(2)],[23,25],'colonnes')
book=[15,25,20,35];eq(book,f.BAR_VALUES,'barres');eq(sum(book),95,'prêts');eq(book[-1]-book[0],20,'écart');eq(book.index(max(book)),3,'jeudi')
animals=[8,6,4,2];eq(animals,f.ANIMALS,'animaux');eq([F(x,2) for x in animals],[4,3,2,1],'intervalles');eq(sum(animals),20,'total');eq(8>F(20,2),False,'chat pas majorité')
a=[6,10,12,18];b=[8,8,14,16];eq(a,f.PLANT_A,'mesures A');eq(b,f.PLANT_B,'mesures B');eq(b[2]-a[2],2,'écart semaine trois');eq(a[-1]-a[0],12,'croissance A');eq(b[-1]-b[0],8,'croissance B');eq([y-x for x,y in zip(b,b[1:])],[0,6,2],'croissances B');eq([y-x for x,y in zip(a,a[1:])],[4,2,6],'croissances A')
parts=[F(1,2),F(1,4),F(1,8),F(1,8)];eq(sum(parts),1,'disque complet');eq([40*p for p in parts],[20,10,5,5],'effectifs');eq(5+5,10,'bus et voiture');eq([F(z,360) for z,_ in f.PIE_PARTS],parts,'angles proportionnels aux effectifs')
# Les vrais secteurs TikZ sont analysés, pas seulement les paramètres du générateur.
for key in ['309_cours_disque','309_disque_enonce','309_disque_corrige']:
 arcs=re.findall(r'arc \(([-\d.]+):([-\d.]+):([-\d.]+)\)',f.FIGURES[key])
 eq(len(arcs),4,'quatre secteurs '+key)
 eq([F(end)-F(start) for start,end,r in arcs],[180,90,45,45],'angles exacts '+key)
 eq([F(r) for _,_,r in arcs],[F(165,100)]*4,'rayons communs')
eq(313-145,168,'pains mardi');eq(184-96,88,'goûters lundi');eq(313-184,129,'écart pains goûters');eq(168+96,264,'mardi');eq(313+184,497,'tous produits');eq(145+88,233,'lundi');eq(497-233,264,'vérification mardi')
temp=[16,20,24,22];rain=[50,30,20,40];eq(temp,f.CLIMATE_TEMP,'températures');eq(rain,f.CLIMATE_RAIN,'pluies');eq(temp.index(max(temp)),2,'juillet chaud');eq(rain.index(min(rain)),2,'juillet sec');eq(max(temp)-min(temp),8,'écart température');eq(max(rain)-min(rain),30,'écart pluie');eq(sum(rain[2:]),60,'juillet août');eq(80-sum(rain[2:]),20,'seuil')
eq(70-60,10,'écart ventes');eq([60-50,70-50],[10,20],'parties visibles');eq(F(20,10),2,'rapport visible');eq(2*60,120,'double réel');eq(70==120,False,'affirmation fausse')
stock=[12,18,10];borrow=[8,10,6];left=[x-y for x,y in zip(stock,borrow)];eq(stock,f.STOCK,'stock');eq(borrow,f.BORROWED,'emprunts');eq(left,[4,8,4],'restes');eq(left,f.REMAIN,'figures restes');eq(sum(left),16,'total disponible');eq(sum(stock),40,'stock total');eq(sum(borrow),24,'emprunts total');eq(sum(stock)-sum(borrow),16,'contrôle total');eq(8-6,2,'romans restants');eq(5-4,1,'BD manque');eq(6+5,11,'demande');eq(16>=11,True,'total suffit mais catégorie manque')
# Analyse des rectangles dessinés : origine, largeur commune et hauteur mise à l'échelle.
def check_bars(key,vals,maxval,origin=0):
 t=f.FIGURES[key]
 rs=re.findall(r'\((-?[\d.]+),(-?[\d.]+)\) rectangle \((-?[\d.]+),(-?[\d.]+)\)',t)
 eq(len(rs),len(vals),'nombre barres '+key)
 for k,(x,y,X,Y) in enumerate(rs):
  near(float(y),0,'base');near(float(X)-float(x),.64,'largeur commune');near(float(Y),(vals[k]-origin)/(maxval-origin)*3.2,'hauteur proportionnelle '+key)
  near((float(x)+float(X))/2,(k+.5)*5.2/len(vals),'abscisse catégorie')
for key,vals,m,origin in [
 ('309_cours_barres',book,40,0),('309_lecture_barres_enonce',book,40,0),('309_lecture_barres_corrige',book,40,0),
 ('309_construction_barres_corrige',animals,10,0),('309_synthese_corrige',left,10,0),
 ('309_origine_enonce',[60,70],75,50),('309_origine_corrige',[60,70],80,0),
 ('309_climat_pluie_enonce',rain,60,0),('309_climat_pluie_corrige',rain,60,0)]:check_bars(key,vals,m,origin)
for key in ['309_construction_barres_enonce','309_synthese_enonce']:eq('rectangle' in f.FIGURES[key],False,'repère sans barre réponse')
# Lecture des points ronds et carrés effectivement produits dans le TikZ.
for key,series,maxval in [('309_cours_courbes',[a,b],20),('309_points_corrige',[a,b],20),('309_climat_temperature_enonce',[temp],28),('309_climat_temperature_corrige',[temp],28)]:
 t=f.FIGURES[key]
 circles=re.findall(r'\\fill\[[^]]+\] \(([-\d.]+),([-\d.]+)\) circle',t)
 eq(len(circles),4,'quatre points A/temp '+key)
 for k,(x,y) in enumerate(circles):near(float(x),.5+k*4.2/3,'abscisse mesurée');near(float(y),series[0][k]/maxval*3.4,'ordonnée mesurée')
 if len(series)==2:
  rects=re.findall(r'\(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\)',t);eq(len(rects),4,'quatre carrés B')
  for k,(x,y,X,Y) in enumerate(rects):near((float(x)+float(X))/2,.5+k*4.2/3,'abscisse B');near((float(y)+float(Y))/2,b[k]/20*3.4,'ordonnée B')
eq('circle' in f.FIGURES['309_points_enonce'],False,'repère sans rond réponse');eq('rectangle' in f.FIGURES['309_points_enonce'],False,'repère sans carré réponse')
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_310.txt',D/'fiche_248.txt',D/'exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'pas de contrôle '+name)
 eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',t)),False,'commandes intactes '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  parts=m.replace(r'\times','*').replace(r'\div','/').replace(r'\,','').replace('{,}','.').split('=')
  for x,y in zip(parts,parts[1:]):
   if all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in [x,y]):eq(sp.sympify(x,rational=True),sp.sympify(y,rational=True),'arithmétique '+m);arith+=1
eq(arith>=60,True,'calculs réellement extraits')
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)));eq(ids,[4226,4222,4223,4230,4231,4232,4236,4238,4241,4240],'progression')
blocks=re.split(r'^=== (?=\S)',ex,flags=re.M)[1:];eq(len(blocks),10,'dix tâches')
eq(len([b for b in re.split(r'^===[ \t]*$',ex,flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]),10,'dix blocs selon découpage de l’importeur')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques importables');eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente')
meta=json.loads((D/'sauvegardes/309_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits');eq(len(ret),11,'onze variantes')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(len([k for k in f.FIGURES if k.startswith('309_')]),38,'38 figures (27 + 11 de la reprise des schémas)');eq(all(('309_q4_%s'%k) in f.FIGURES for k in ('4226', '4222', '4223', '4230', '4231', '4232', '4236', '4238', '4241', '4240')),True,'figures de question 4 présentes')
for cat,docs in [('cours',{'310':texts['cours_310.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][eid]),'appels image '+eid)
  for z in C[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'alt explicite')
backup=D/'sauvegardes/309_source_initiale'
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((backup/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_309 : {N} contrôles réussis ; {arith} calculs extraits ; 40 questions, 27 figures.')
