# -*- coding: utf-8 -*-
"""Horloges contrôlées par angles indépendants et calculs par datetime/timedelta."""
from pathlib import Path
from datetime import datetime,timedelta
from fractions import Fraction as F
import math,re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def near(a,b,m,tol=1e-5):eq(abs(float(a)-float(b))<tol,True,m)
spec=importlib.util.spec_from_file_location('fig308',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
def instant(h,m=0,s=0,day=0):return datetime(2000,1,3,h,m,s)+timedelta(days=day)
def seconds(h=0,m=0,s=0):return h*3600+m*60+s
def duration(sec):return (sec//3600,(sec%3600)//60,sec%60)
# Positions effectives des aiguilles extraites du TikZ, puis comparées aux fractions de tour exactes.
expected_angles={f.COURSE_TIME:(F(1221,4),F(63),F(180)),f.READ_TIME:(F(2001,8),F(243,2),F(90)),f.PLACE_TIME:(F(151,4),F(93),F(180))}
for t,expect in expected_angles.items():
 h,m,s=t;total=seconds(h,m,s)
 independent=(F((total%43200)*360,43200),F((total%3600)*360,3600),F(s*360,60))
 eq(independent,expect,'angles horaires de référence '+str(t))
 for corr in [False,True]:
  code=f.clock(t,corr)
  for k,key,r,width,angle in zip(range(3),['h','m','s'],[.78,1.0,1.1],['2.3pt','1.5pt','.7pt'],expect):
   pat=r'\\draw\[[^\]]*line width='+re.escape(width)+r'\] \(0\.0000000,0\.0000000\)--\(([-0-9.]+),([-0-9.]+)\);'
   match=re.search(pat,code);eq(match is not None,True,'aiguille présente '+key)
   x,y=map(float,match.groups());near(math.hypot(x,y),r,'longueur de l’aiguille '+key)
   actual=math.degrees(math.atan2(x,y))%360;near(actual,angle,'direction effective de l’aiguille '+key)
  eq(code.count('circle (1.65)'),1,'cadran unique')
 eq(tuple(f.hand_angles(*t).values()),tuple(map(float,expect)),'angles internes du dessin')
eq(f.hand_angles(20,20,15),f.hand_angles(8,20,15),'mêmes aiguilles matin soir')
eq(8+12,20,'écriture sur vingt-quatre heures')
eq(F(151,4)>F(75,2),True,'heure un peu après le quart du chemin')
eq(F(93)>90,True,'minute juste après le trois à quinze minutes trente')
blank=f.clock(f.PLACE_TIME,blank=True)
for width in ['2.3pt','1.5pt','.7pt']:eq('line width='+width in blank,False,'énoncé de placement sans aiguille')
# Les soixante graduations et les nombres du cadran sont régulièrement répartis.
for k in range(60):
 p=f.end(k*6,1.62);near(math.hypot(*p),1.62,'graduation sur cercle')
 near((math.degrees(math.atan2(p[0],p[1]))%360-k*6)%360 if k==0 else math.degrees(math.atan2(p[0],p[1]))%360,k*6,'direction graduation')
for k in range(1,13):eq('{' + str(k) + '};' in blank,True,'nombre du cadran '+str(k))
# Relations et conversions : jour, heures, minutes, secondes.
eq(seconds(h=24),86400,'jour de vingt-quatre heures');eq(seconds(h=1),3600,'une heure en secondes');eq(seconds(m=1),60,'minute en secondes')
eq(2*24+3,51,'deux jours trois heures');eq(60+25,85,'une heure vingt-cinq en minutes');eq(85*60,5100,'une heure vingt-cinq en secondes')
eq(duration(185),(0,3,5),'regroupement cent quatre-vingt-cinq secondes');eq(2*60+15,135,'deux minutes quinze')
eq(F(3,2)*3600,5400,'une virgule cinq heure');eq(seconds(1,30),5400,'une heure trente')
eq(seconds(1,50)-5400,1200,'écart vingt minutes');eq(F(130,100)*3600,4680,'une virgule trente heure ne vaut pas une heure trente')
eq(F(60,2),30,'demi-heure');eq(95-seconds(m=1,s=30),5,'comparaison du cours')
def parse_duration(t):
 t=re.sub(r'(?<=\d) (?=\d)','',t);units={'h':3600,'min':60,'s':1}
 return sum(int(n)*units[u] for n,u in re.findall(r'(\d+)\s*(h|min|s)\b',t))
calc={}
for name,text,display in f.COMPARE:
 calc[name]=parse_duration(text);eq(calc[name],display,'valeur donnée sur carte '+name)
eq(calc,{'A':4200,'B':4320,'C':3930,'D':4200},'quatre conversions indépendantes')
eq(calc['C']<calc['A']==calc['D']<calc['B'],True,'classement complet')
eq(calc['B']-calc['D'],120,'écart en secondes');eq(duration(120),(0,2,0),'écart deux minutes')
# Durée avec secondes : vérifier séparément chacun des quatre sauts et la somme.
dt=[instant(*t) for t in f.ELAPSED];jumps=[int((b-a).total_seconds()) for a,b in zip(dt,dt[1:])]
eq(jumps,[24,720,7200,1335],'sauts réels de la frise');eq(jumps,f.ELAPSED_JUMPS,'données de figure cohérentes')
eq(sum(jumps),int((dt[-1]-dt[0]).total_seconds()),'somme égale au temps écoulé');eq(duration(sum(jumps)),(2,34,39),'durée finale exacte')
eq(duration(jumps[0]+jumps[1]),(0,12,24),'jusqu’à neuf heures');eq(duration(sum(jumps[2:])),(2,22,15),'depuis neuf heures')
# Fin, début et marge : vérification par l'addition, indépendante du raisonnement à rebours.
dt=[instant(*t) for t in f.BACKWARD]
eq([(int((b-a).total_seconds())) for a,b in zip(dt,dt[1:])],[1240,600,5745],'trajet marge animation')
eq(dt[0]+timedelta(minutes=20,seconds=40),dt[1],'arrivée après trajet')
eq(dt[1]+timedelta(minutes=10),dt[2],'début après marge')
eq(dt[2]+timedelta(hours=1,minutes=35,seconds=45),dt[3],'fin après animation')
eq(instant(17,10,20)-timedelta(hours=1,minutes=35,seconds=45),instant(15,34,35),'début par soustraction datetime')
eq(instant(15,24,35)-timedelta(minutes=20,seconds=40),instant(15,3,55),'départ exact')
# Minuit et changement de jour ; aucun calcul de numéros d'heures isolés.
begin=instant(23,35);finish=instant(0,50,day=1)
eq(begin.weekday(),0,'départ lundi fictif');eq(finish.weekday(),1,'arrivée mardi')
eq(int((instant(0,day=1)-begin).total_seconds()),1500,'vingt-cinq minutes jusqu’à minuit')
eq(int((finish-instant(0,day=1)).total_seconds()),3000,'cinquante minutes après minuit')
eq(duration(int((finish-begin).total_seconds())),(1,15,0),'trajet d’une heure quinze')
late=finish+timedelta(minutes=20);eq((late.hour,late.minute),(1,10),'nouvelle arrivée');eq(late.weekday(),1,'toujours mardi')
eq(duration(int((late-begin).total_seconds())),(1,35,0),'durée augmentée')
eq(int((instant(0,15,day=1)-instant(23,40)).total_seconds()),2100,'minuit exemple du cours')
# Deux activités : durées, temps restant, heure de fin ; bandes proportionnelles à leurs durées.
activity1=seconds(m=25,s=40);activity2=seconds(m=18,s=35);total=activity1+activity2
eq((activity1,activity2,total),(1540,1115,2655),'deux activités et somme');eq(duration(total),(0,44,15),'somme regroupée')
eq(50*60-total,345,'reste cinq minutes quarante-cinq');eq(duration(345),(0,5,45),'reste exprimé')
eq(instant(9,12,50)+timedelta(seconds=total),instant(9,57,5),'fin de l’atelier')
eq(F(activity1,600)+F(activity2,600)+F(345,600),5,'bandes exactes dans budget de cinquante minutes')
eq(seconds(m=3,s=45)+seconds(m=2,s=30),375,'addition du cours');eq(duration(375),(0,6,15),'six minutes quinze')
# Sortie : tous les horaires et la totalité du temps, attente comprise.
dt=[instant(*t) for t in f.TRIP];jumps=[int((b-a).total_seconds()) for a,b in zip(dt,dt[1:])]
eq(jumps,[5700,4800,2400,900,5700],'trajets visite repas attente retour');eq(jumps,f.TRIP_JUMPS,'frise cohérente')
eq(duration(sum(jumps)),(5,25,0),'durée totale cinq heures vingt-cinq');eq(dt[-1],instant(14,10),'heure de retour')
eq(int((instant(10,5)-instant(8,35)).total_seconds()),5400,'durée du cours une heure trente')
eq(instant(9,50)+timedelta(minutes=25),instant(10,15),'fin exemple du cours');eq(instant(14,10)-timedelta(minutes=35),instant(13,35),'début exemple du cours')
# Calculs des textes, contrôle des unités et structure de publication.
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_309.txt',D/'fiche_247.txt',D/'exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'pas de caractères de contrôle '+name)
 eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',t)),False,'commandes intactes '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  ps=m.replace(r'\times','*').replace(r'\div','/').replace(r'\,','').replace('{,}','.').split('=')
  for a,b in zip(ps,ps[1:]):
   if all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in [a,b]):eq(sp.sympify(a,rational=True),sp.sympify(b,rational=True),'calcul extrait '+m);arith+=1
eq(arith>=25,True,'nombre suffisant de calculs réellement extraits')
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)));eq(ids,[4201,4200,4206,4208,4207,4209,4219,4217,4214,4218],'progression des dix tâches')
blocks=re.split(r'^=== (?=\S)',ex,flags=re.M)[1:];eq(len(blocks),10,'dix exercices')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques importables')
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir')
 eq('::: attention' in b,True,'erreur fréquente');eq('Solution:' in b,True,'solution courte')
meta=json.loads((D/'sauvegardes/308_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),11,'onze variantes retirées')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(Cmap,f.C,'correspondance actuelle');eq(len(f.FIGURES),39,'39 figures (28 + 11 de la reprise des schémas)');eq(all(('308_q4_%s'%k) in f.FIGURES for k in ('4201', '4200', '4206', '4208', '4207', '4209', '4219', '4217', '4214', '4218')),True,'figures de question 4 présentes')
for cat,docs in [('cours',{'309':texts['cours_309.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][eid]),'appels d’images '+eid)
  for z in Cmap[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'alternative explicite')
backup=D/'sauvegardes/308_source_initiale'
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((backup/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_308 : {N} contrôles réussis ; {arith} calculs extraits, 40 questions et 28 figures.')
