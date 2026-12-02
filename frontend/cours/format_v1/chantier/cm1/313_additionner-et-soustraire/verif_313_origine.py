# -*- coding: utf-8 -*-
"""Calculs exacts extraits, échanges recomposés et géométrie des schémas."""
from pathlib import Path
import hashlib, importlib.util, json, re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig313',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def close(a,b,m):eq(abs(a-b)<1e-6,True,m)
# Calculs de chaque situation, indépendants du générateur.
for a,b,c in [(134,226,360),(2867,1548,4415),(4437,1587,6024),(4876,3587,8463),(62435,8976,71411),(3235,1768,5003),(55343,24657,80000),(3856,2467,6323),(478,356,834),(834,366,1200),(350,16,366),(407,79,486),(486,407,893),(9805,2675,12480),(9805,1380,11185),(625,540,1165),(1165,635,1800),(684-127,58,615),(177,37,214),(214,177,391)]:eq(a+b,c,'somme ou vérification inverse');eq(c-a,b,'différence correspondante')
eq(5982+2067,8049,'somme exacte');eq(10004-1988,8016,'différence exacte');eq(8049-8000,49,'écart estimation');eq(6223-2467,3756,'contrôle de la proposition fausse');eq(6223==3856+2467,False,'proposition incorrecte');eq(6200<6223<6400,True,'proposition pourtant dans les bornes');eq(3800+2400,6200,'borne basse somme');eq(3900+2500,6400,'borne haute somme')
eq([256+n for n in [8,9,18,19]],[264,265,274,275],'quatre additions mentales');eq([643-n for n in [28,29,38,39]],[615,614,605,604],'quatre soustractions mentales');eq(643-198,445,'différence conservée');eq(645-200,445,'translation commune');eq(374+29,403,'mental cours');eq(582-38,544,'mental cours retrait');eq(726-199,527,'conservation cours');eq(727-200,527,'translation cours')
eq(125+368+75,568,'regroupement');eq(125+75,200,'paire ronde');eq(175+286+25,486,'cours regroupement');eq(1000-672,328,'complément cours');eq(28+300,328,'deux sauts cours');eq(1000-745,255,'complément exercice');eq(750-745+1000-750,255,'deux sauts exercice');eq((900-280)-120,500,'parenthèses premier');eq(900-(280-120),740,'parenthèses second');eq(750-(230+120),400,'parenthèses cours');eq(750-230+120,640,'sans parenthèses cours')
eq(1200-(478+356),366,'places libres');eq(366>=350,True,'groupe accueilli');eq(1200-834-350,16,'places finales');eq(486-79,407,'petite collection');eq(486-407,79,'écart conservé');eq(12480-2675,9805,'premier mouvement');eq(12480-2675+1380,11185,'stock final');eq(11185-1380+2675,12480,'histoire inversée');eq(625-85,540,'seconde étape');eq(1800-625-540,635,'troisième étape');eq(635-625,10,'comparaison des étapes')
# Extraction des valeurs effectivement dessinées aux coordonnées des rangées.
nodepat=r'\\node\[text=([^,\]]+)[^\]]*\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
def nodes(key):return [(c,float(x),float(y),v) for c,x,y,v in re.findall(nodepat,f.FIGURES[key])]
def row(key,y):return [(x,v,c) for c,x,z,v in nodes(key) if abs(z-y)<1e-6 and re.fullmatch(r'\d+',v)]
for key,a,b,op,top,carries in [
 ('313_cours_addition',2867,1548,'+',[2,8,6,7],[1,1,1,0]),
 ('313_4302_1_corrige',4876,3587,'+',[4,8,7,6],[1,1,1,0]),
 ('313_4302_2_corrige',62435,8976,'+',[6,2,4,3,5],[1,1,1,1,0]),
 ('313_audit_corrige',3856,2467,'+',[3,8,5,6],[1,1,1,0]),
 ('313_cours_soustraction',6024,1587,'-',[5,9,11,14],[0]*4),
 ('313_4303_1_corrige',5003,1768,'-',[4,9,9,13],[0]*4),
 ('313_4303_2_corrige',80000,24657,'-',[7,9,9,9,10],[0]*5)]:
 n=len(top);eq(sum(v*10**(n-1-j) for j,v in enumerate(top)),a,'valeur conservée après échanges')
 r=row(key,.3);eq([int(v) for x,v,c in r],top,'quantités dessinées');eq([x for x,v,c in r],[.85*j for j in range(n)],'colonnes alignées')
 R=a+b if op=='+' else a-b
 rr=row(key,-1.75);eq(''.join(v for x,v,c in rr),str(R),'résultat dessiné');eq(all(c=='otGreenDark' for x,v,c in rr),True,'résultat vert')
 eq([(x,int(v)) for x,v,c in row(key,1.0)],[(.85*j,v) for j,v in enumerate(carries) if v],'retenues réelles')
 bottom=row(key,-.6);eq(''.join(v for x,v,c in bottom),str(b),'deuxième terme');eq(bottom[-1][0],(n-1)*.85,'unités alignées même longueur différente')
 if op=='-':eq([v-int(d) for v,d in zip(top,str(b).zfill(n))],list(map(int,str(R))),'chaque différence de rang')
for key,vals in [('313_cours_changements',[684,557,615]),('313_stock_corrige',[12480,9805,11185])]:
 got=[int(v.replace('~','')) for c,x,y,v in nodes(key) if x==1.25 and re.fullmatch(r'[\d~]+',v)];eq(got,vals,'trois stocks dessinés')
for key,rows in [('313_cours_mental',[[374,404,403],[582,542,544]]),('313_mental_corrige',[[256,266,264],[643,603,605]])]:
 for j,values in enumerate(rows):
  got=[int(v) for c,x,y,v in nodes(key) if abs(y+j*2.1)<1e-6 and v.isdigit()];eq(got,values,'chaîne mentale dessinée')
rectpat=r'\(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\)'
for key,total,values in [('313_cours_parties',360,[134,226]),('313_places_enonce',1200,[478,356,366]),('313_places_corrige',1200,[478,356,366]),('313_parcours_enonce',1800,[625,540,635]),('313_parcours_corrige',1800,[625,540,635])]:
 rs=[tuple(map(float,r)) for r in re.findall(rectpat,f.FIGURES[key])];eq(len(rs),len(values),'nombre de parties');close(sum(c-a for a,b,c,d in rs),5.8,'largeur du tout')
 x=0
 for (a,b,c,d),v in zip(rs,values):close(a,x,'parties contiguës');close((c-a)/5.8,v/total,'proportion de la partie');close(d-b,.9,'hauteur commune');x=c
for key,big,delta in [('313_cours_comparaison',214,37),('313_comparaison_enonce',486,79),('313_comparaison_corrige',486,79)]:
 rs=[tuple(map(float,r)) for r in re.findall(rectpat,f.FIGURES[key])];eq(len(rs),2,'deux collections');a,b,c,d=rs[1];close(c-a,5.8*(big-delta)/big,'longueur relative petite collection');eq(any(v==str(delta) for co,x,y,v in nodes(key)),True,'écart donné dessiné')
for key in f.FIGURES:
 t=f.FIGURES[key]
 if key.endswith('_enonce'):eq('otGreenDark' in t,False,'aucune réponse verte en énoncé')
 if key.endswith('_corrige'):eq('otGreenDark' in t,True,'correction verte')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ sans caractère de contrôle')
# Égalités et inégalités réellement écrites, y compris chaînes de calcul.
texts={name:(D/name).read_text(encoding='utf8') for name in ['cours_314.txt','fiche_252.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  if r'\approx' in m:continue
  clean=m.replace(r'\,','').replace(r'\times','*').replace(r'\div','/');ps=re.split(r'(=|<|>)',clean)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
 for m in re.findall(r'\$\$([\s\S]*?)\$\$',t):
  clean=m.replace(r'\begin{aligned}','').replace(r'\end{aligned}','').replace('\\\\','').replace('&','').replace('\n','').replace(r'\,','').replace(r'\times','*')
  values=clean.split('=')
  for a,b in zip(values,values[1:]):eq(sp.sympify(a,rational=True),sp.sympify(b,rational=True),'chaîne affichée extraite');arith+=1
eq(arith>=100,True,'recalcul effectif des formules')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4302,4303,4305,4307,4306,4311,4310,4313,4312,4315],'progression de dix tâches')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix blocs importables')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques');eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions corrigées');eq(b.count('::: methode'),4,'quatre méthodes');eq(b.count('::: resultat'),4,'quatre résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente')
meta=json.loads((D/'sauvegardes/313_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),5,'cinq variantes');eq(len([k for k in f.FIGURES if k.startswith('313_')]),43,'quarante-trois figures')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(isinstance(C,dict),True,'correspondances lues')
for cat,docs in [('cours',{'314':texts['cours_314.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][eid]),'appels image '+eid)
  for z in C[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(len(z['alt'])>=15,True,'texte alternatif explicite')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/313_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_313 : {N} contrôles réussis ; {arith} calculs extraits, quarante questions et quarante-trois figures.')
