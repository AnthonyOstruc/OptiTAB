# -*- coding: utf-8 -*-
"""Dénombrements exacts indépendants et figures réelles, sans production."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('fig310',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
die=list(range(1,7));eq([x for x in die if x%2==0],[2,4,6],'pairs');eq([x for x in die if x%3==0],[3,6],'multiples trois');eq([x for x in die if 10%x==0],[1,2,5],'diviseurs dix');eq([x for x in die if 1<=x<=6],die,'certain');eq([x for x in die if x==8],[],'impossible');eq(1 in die,True,'face une')
bag=['R']*2+['V']*3+['B']*5;eq(len(bag),10,'total sac');eq([bag.count(c) for c in ['R','V','B']],[2,3,5],'effectifs');eq(sum(c!='B' for c in bag),5,'pas bleu');eq(F(5,10),F(1,2),'moitié')
eq([F(a,360) for a in [90]*4],[F(1,4)]*4,'roue égale');eq([F(a,360) for a in [180,90,90]],[F(1,2),F(1,4),F(1,4)],'roue inégale')
families=['cœur','carreau','pique','trèfle'];ranks=['as']+list(range(2,11))+['valet','dame','roi'];cards=list(product(families,ranks));eq(len(cards),52,'jeu cinquante-deux');eq(len(set(cards)),52,'cartes distinctes')
kings=[(s,r) for s,r in cards if r=='roi'];faces=[(s,r) for s,r in cards if r in ['valet','dame','roi']];redaces=[(s,r) for s,r in cards if s in ['cœur','carreau'] and r=='as'];nineclubs=[(s,r) for s,r in cards if s=='trèfle' and r==9]
eq(len(kings),4,'rois');eq(kings,[(s,'roi') for s in families],'liste rois');eq(len(faces),12,'figures');eq(len(redaces),2,'as rouges');eq(redaces,[('cœur','as'),('carreau','as')],'liste as rouges');eq(nineclubs,[('trèfle',9)],'neuf trèfle');eq(sum(s=='pique' for s,r in cards),13,'piques');eq(sum(r=='as' for s,r in cards),4,'as');eq(F(13,52)>F(4,52),True,'comparaison');eq(F(13,52)<F(1,2),True,'piques sous moitié');eq(F(4,52)<F(1,2),True,'as sous moitié')
eq(F(3,6),F(1,2),'sac A moitié');eq(F(4,10)<F(1,2),True,'sac B sous moitié');eq(F(3,6),F(15,30),'A même total');eq(F(4,10),F(12,30),'B même total');eq(F(3,6)>F(4,10),True,'choix A')
coins=list(product('PF',repeat=2));eq(coins,[('P','P'),('P','F'),('F','P'),('F','F')],'quatre chemins');eq(len([x for x in coins if x.count('P')==1]),2,'exactement un pile');eq(len([x for x in coins if 'P' in x]),3,'au moins un pile');eq(len([x for x in coins if x[0]==x[1]]),2,'identiques');eq(('P','F')!=('F','P'),True,'ordre')
# Indépendance : les deux prolongements d'un même passé gardent le même compte.
for past in [(),('P',),('P','P','P'),('F','P','F')]:
 outcomes=[past+(x,) for x in 'PF'];eq(sum(x[-1]=='P' for x in outcomes),1,'pile suivant');eq(sum(x[-1]=='F' for x in outcomes),1,'face suivant')
eq(len([x for x in product('PF',repeat=10) if x.count('P')!=5])>0,True,'cinq piles non garantis')
wheel=list(product(range(1,5),repeat=2));eq(len(wheel),16,'couples roue');eq(len(set(wheel)),16,'tous distincts');win=[x for x in wheel if sum(x)==5];eq(win,[(1,4),(2,3),(3,2),(4,1)],'somme cinq');eq([x for x in wheel if sum(x)==2],[(1,1)],'somme deux');eq(wheel.count((2,3)),1,'couple précis');eq(F(len(win),16)>F(1,16),True,'sommes non équiprobables')
eq(8-3,5,'bleus construction');eq(F(3,8)<F(1,2),True,'trois verts sous moitié');eq(8//2,4,'quatre verts requis');eq(4-3,1,'minimum recoloriage');eq(4+4,8,'nouveau total')
eq(F(3,8),F(6,16),'jeu A');eq(F(4,16)<F(3,8),True,'jeu A plus favorable');extra=[(1,1),(4,4)];eq(set(extra).isdisjoint(win),True,'nouveaux gagnants');eq(len(set(win+extra)),6,'six gagnants');eq(F(len(set(win+extra)),16),F(3,8),'règle équitable');eq(6-4,2,'minimum ajouts')
# Les secteurs réellement dessinés et le nombre de jetons dans les figures.
for key,expected in [('310_cours_roue',[90]*4),('310_roues_enonce',[90]*4+[180,90,90]),('310_roues_corrige',[90]*4+[180,90,90])]:
 arcs=re.findall(r'arc \(([-\d.]+):([-\d.]+):([-\d.]+)\)',f.FIGURES[key]);eq([F(b)-F(a) for a,b,r in arcs],expected,'secteurs TikZ '+key);eq(set(F(r) for a,b,r in arcs),{F(5,4)},'même rayon')
for key,n in [('310_sac_enonce',10),('310_sac_corrige',10),('310_construction_enonce',8),('310_construction_corrige',8),('310_comparaison_enonce',16),('310_comparaison_corrige',16)]:eq(len(re.findall(r'circle \(\.3[04]?\)',f.FIGURES[key])),n,'jetons dessinés '+key)
for key in ['310_tableau_corrige','310_cours_tableau','310_synthese_corrige']:
 t=f.FIGURES[key];couples=[tuple(map(int,x)) for x in re.findall(r'\{\((\d);(\d)\)\}',t)];eq(couples,wheel,'seize cases exactes '+key)
 for a,b in wheel:
  x=(b+.5)*1.1;y=.4-(a+.5)*.78
  eq(f'({x:.7f},{y:.7f}) {{({a};{b})}}' in t,True,'case ligne colonne réelle')
for key in ['310_tableau_enonce','310_synthese_enonce']:
 eq(len(re.findall(r'\{\?\}',f.FIGURES[key])),16,'seize cases sans réponse');eq(bool(re.search(r'\{\(\d;\d\)\}',f.FIGURES[key])),False,'pas de couple réponse')
eq(len(re.findall(r'rectangle',f.FIGURES['310_synthese_corrige'])),6,'six cases encadrées gagnantes')
eq(len(re.findall(r'\{\(\? ; \?\)\}',f.FIGURES['310_arbre_enonce'])),4,'arbre à compléter')
for a,b in coins:eq(f'({a} ; {b})' in f.FIGURES['310_arbre_corrige'],True,'couple de l’arbre')
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_311.txt',D/'fiche_249.txt',D/'exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'pas de contrôle '+name);eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',t)),False,'commandes intactes '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  ps=m.replace(r'\times','*').replace(r'\div','/').split('=')
  for x,y in zip(ps,ps[1:]):
   if all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in [x,y]):eq(sp.sympify(x,rational=True),sp.sympify(y,rational=True),'calcul '+m);arith+=1
eq(arith>=15,True,'calculs extraits');ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)));eq(ids,[4242,4243,4246,4249,4255,4251,4252,4254,4257,4262],'progression')
blocks=[b for b in re.split(r'^===[ \t]*$',ex,flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'blocs importables')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques');eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente')
meta=json.loads((D/'sauvegardes/310_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits');eq(len(ret),11,'onze variantes');eq(len(f.FIGURES),37,'37 figures (27 + 10 de la reprise des schémas)');eq(all(('310_q4_%s'%k) in f.FIGURES for k in ('4242', '4243', '4246', '4249', '4255', '4251', '4252', '4254', '4257', '4262')),True,'figures de question 4 présentes')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(C,f.C,'correspondance')
for cat,docs in [('cours',{'311':texts['cours_311.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][eid]),'appels image '+eid)
  for z in C[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'alt explicite')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/310_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_310 : {N} contrôles réussis ; {arith} calculs extraits, 40 questions et 27 figures.')
