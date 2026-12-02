# -*- coding: utf-8 -*-
"""Recompositions indépendantes, recherche exhaustive et géométrie TikZ effective."""
from pathlib import Path
import hashlib, importlib.util, itertools, json, re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig312',D/'figures/figures.py')
f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def total(v):return sum(a*b for a,b in zip(v,[1000,100,10,1]))
for v,n in [([2,23,14,19],4459),([4,4,5,9],4459),([3,14,5,9],4459),([3,24,16,27],5587),([5,5,8,7],5587),([4,15,8,7],5587),([28,14,7,5],29475)]:eq(total(v),n,'valeur de la collection')
for n,q,r,k in [(7582,758,2,10),(7582,75,82,100),(368514,36851,4,10),(368514,3685,14,100),(236048,236,48,1000),(307052,307,52,1000),(307052,306,1052,1000)]:
 eq(q*k+r,n,'recomposition');eq(n//k,q if r<k else q+1,'paquets complets');eq(0<=r<n,True,'reste positif inférieur au total')
for n,rank,digit,value in [(236048,100000,2,200000),(236048,10000,3,30000),(236048,1000,6,6000),(236048,100,0,0),(236048,10,4,40),(236048,1,8,8),(368514,10000,6,60000),(368514,10,1,10),(150048,10000,5,50000),(70040,100,0,0),(70040,1,0,0)]:
 eq(n//rank%10,digit,'chiffre du rang');eq((n//rank%10)*rank,value,'valeur du chiffre')
eq(200000+30000+6000+40+8,236048,'décomposition cours');eq(300000+7000+50+2,307052,'décomposition exercice');eq(70000+40,70040,'dictée avec zéros');eq(60000+8,60008,'lecture avec zéros');eq(402000+708,402708,'deux classes');eq(40278==402708,False,'zéro supprimé');eq(23648==236048,False,'autre zéro supprimé')
eq(62409<62490,True,'comparaison cours');eq(86400>86040,True,'comparaison exercice');eq(9980<100000,True,'nombre de chiffres')
order=[9980,85999,86040,86400,100000]
eq(sorted([86400,9980,86040,100000,85999]),order,'ordre indépendant');eq(f.ORDER_VALUES,[86400,9980,86040,100000,85999],'données dessinées')
for n,k,lo,hi in [(27436,100,27400,27500),(27436,1000,27000,28000),(45678,10,45670,45680),(45678,100,45600,45700),(45678,1000,45000,46000),(105480,1000,105000,106000),(105480,100,105400,105500)]:
 eq((n//k)*k,lo,'borne inférieure');eq(lo+k,hi,'borne suivante');eq(lo<n<hi,True,'encadrement strict')
eq(27400<27450<27500,True,'intercaler');eq([n for n in range(45301,45400) if n//10%10==7],list(range(45370,45380)),'tous les nombres possibles');eq(len(range(45370,45380)),10,'exhaustivité');eq(89999-1,89998,'précédent');eq(89999+1,90000,'suivant')
# Recherche exhaustive de toutes les permutations, indépendante de la méthode proposée.
perms=[int(''.join(p)) for p in itertools.permutations('024679') if p[0]!='0']
eq(len(perms),600,'six cartes sans zéro initial');eq(max(perms),976420,'maximum');eq(min(perms),204679,'minimum');eq(max(n for n in perms if n<500000),497620,'maximum contraint');eq(int('024679'),24679,'zéro initial');eq(len(str(int('024679'))),5,'cinq chiffres')
eq(100*10,1000,'carton');eq(divmod(278460,1000),(278,460),'cartons et reste');eq(divmod(460,100),(4,60),'boîtes et reste');eq(1000-460,540,'complément');eq(278460+540,279000,'total suivant')
inv=[('Alizé',105408),('Bouleau',105480),('Cèdre',99508),('Dune',150048),('Érable',105048)]
eq(f.INVENTORY,inv,'tableau initial');eq([n for n,v in sorted(inv,key=lambda z:z[1],reverse=True)],['Dune','Bouleau','Alizé','Érable','Cèdre'],'inventaires décroissants');eq(105408//10%10,0,'dizaines Alizé');eq(105480//10%10,8,'dizaines Bouleau')
# Coordonnées, graduations, points et étiquettes des six droites réellement dessinées.
expected=[(7420,1,'A',3,True),(18500,10,'B',2,False),(34000,100,'C',3,True),(150000,1000,'D',2,False),(200000,10000,'E',3,True),(100000,100000,'F',2,False)]
eq(f.AXES,expected,'paramètres des six échelles')
pointpat=r'\\fill\[[^]]+\] \(([-\d.]+),([-\d.]+)\) circle'
linepat=r'\\draw\[[^]]+\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def label(t,value):return '{'+str(value).replace(' ','~')+'};' in t
for pair in range(3):
 for corr in [False,True]:
  key=f'312_axes_{pair+1}_'+('corrige' if corr else 'enonce');t=f.FIGURES[key]
  points=[tuple(map(float,z)) for z in re.findall(pointpat,t)]
  wanted=[]
  segments=[tuple(map(float,z)) for z in re.findall(linepat,t)]
  eq(len(segments),12,'deux axes et dix graduations')
  for k,(origin,step,letter,pos,given) in enumerate(expected[pair*2:pair*2+2]):
   y=-k*3.2;end=origin+step*4
   eq((end-origin)//4,step,'pas indépendant');eq(label(t,f.num(origin)),True,'borne initiale');eq(label(t,f.num(end)),True,'borne finale')
   eq(segments[k*6],(0,y,5.35,y),'axe exact')
   for j in range(5):eq(segments[k*6+j+1],(j*1.25,round(y-.1,7),j*1.25,round(y+.1,7)),'graduation exacte')
   if corr or given:wanted.append((pos*1.25,y))
   if corr:eq(f'{letter} = {f.num(origin+step*pos)}' in t,True,'réponse du point')
  eq(points,wanted,'points aux bonnes coordonnées')
  eq(('otGreenDark' in t),corr,'vert uniquement dans la correction')
eq((43000-41000)//4,500,'pas cours');eq(41000+3*500,42500,'point cours');eq(re.findall(pointpat,f.FIGURES['312_cours_axe']),[('3.75','0')],'coordonnée cours')
# Rangées numériques effectivement insérées dans les TikZ.
for key,n in [('312_cours_classes',236048),('312_classes_enonce',402708),('312_classes_corrige',402708),('312_rangs_enonce',368514),('312_decomposition_enonce',307052)]:
 got=re.findall(r' at \(([-\d.]+),-0\.3500000\) \{(\d)\};',f.FIGURES[key]);eq(''.join(v for x,v in got),str(n),'chiffres dessinés');eq([float(x) for x,v in got],[.4,1.2,2.,2.8,3.6,4.4],'rangs des chiffres')
for key,values in [('312_cours_echanges',[4,4,5,9]),('312_collection_enonce',[3,24,16,27]),('312_collection_corrige',[5,5,8,7])]:
 got=re.findall(r' at \(2\.6000000,[-\d.]+\) \{(\d+)\};',f.FIGURES[key]);eq(list(map(int,got)),values,'quantités en paquets')
for key,ordered in [('312_ordre_enonce',f.ORDER_VALUES),('312_ordre_corrige',order)]:
 got=re.findall(r' at \(2\.0000000,[-\d.]+\) \{([\d~]+)\};',f.FIGURES[key]);eq([int(v.replace('~','')) for v in got],ordered,'ordre dessiné')
for key in ['312_cartons_enonce','312_cartons_corrige']:
 t=f.FIGURES[key];eq(len(re.findall(r'\{100\};',t)),10,'dix boîtes dessinées');eq(len(re.findall(r' rectangle ',t)),11,'carton et boîtes')
for key in f.FIGURES:
 t=f.FIGURES[key]
 if key.endswith('_enonce'):eq('otGreenDark' in t,False,'aucune réponse verte en énoncé')
 if key.endswith('_corrige'):eq('otGreenDark' in t,True,'réponse verte dans le corrigé')
 for control in ['\t','\b','\x0c']:eq(control in t,False,'TikZ sans commande tronquée')
# Recalcul des égalités et inégalités des formules présentes dans les textes finaux.
texts={name:(D/name).read_text(encoding='utf8') for name in ['cours_313.txt','fiche_251.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'aucun caractère de contrôle '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  clean=m.replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
  parts=re.split(r'(=|<|>)',clean)
  for j in range(1,len(parts)-1,2):
   a,op,b=parts[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',z) for z in [a,b]):
    x,y=(sp.sympify(z,rational=True) for z in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'formule extraite '+m);arith+=1
 for m in re.findall(r'\$\$([\s\S]*?)\$\$',t):
  clean=m.replace(r'\begin{aligned}','').replace(r'\end{aligned}','').replace(r'\quad','').replace('\\\\','').replace('&','').replace('\n','').replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
  a,b=clean.split('=');eq(sp.sympify(a,rational=True),sp.sympify(b,rational=True),'égalité affichée extraite');arith+=1
eq(arith>=60,True,'calculs réellement extraits')
ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)));eq(ids,[4287,4288,4290,4296,4292,4294,4295,4300,4298,4301],'dix tâches distinctes')
blocks=[b for b in re.split(r'^===[ \t]*$',ex,flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix exercices importables')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques');eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente')
meta=json.loads((D/'sauvegardes/312_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),5,'cinq variantes retirées');eq(len([k for k in f.FIGURES if k.startswith('312_')]),41,'41 figures (31 + 10 de la reprise des schémas)');eq(all(('312_q4_%s'%k) in f.FIGURES for k in ('4287', '4288', '4290', '4296', '4292', '4294', '4295', '4300', '4298', '4301')),True,'figures de question 4 présentes')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(isinstance(C,dict),True,'correspondance lue')
for cat,docs in [('cours',{'313':texts['cours_313.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][eid]),'appels image '+eid)
  for z in C[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'description accessible')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/312_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_312 : {N} contrôles réussis ; {arith} calculs extraits, 40 questions et 31 figures.')
