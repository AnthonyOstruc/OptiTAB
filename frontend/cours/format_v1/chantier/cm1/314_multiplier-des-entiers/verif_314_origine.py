# -*- coding: utf-8 -*-
from pathlib import Path
import hashlib,importlib.util,itertools,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig314',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def close(a,b,m):eq(abs(a-b)<1e-6,True,m)
products=[(4,32,128),(34,100,3400),(7,60,420),(8,400,3200),(20,50,1000),(26,8,208),(86,5,430),(32,14,448),(376,4,1504),(326,24,7824),(512,203,103936),(124,4,496),(6,24,144),(13,10,130),(204,100,20400),(7,1000,7000),(58,10,580),(8,40,320),(6,700,4200),(30,60,1800),(45,4,180),(23,8,184),(136,5,680),(78,5,390),(548,6,3288),(427,36,15372),(684,207,141588),(28,13,364),(21,46,966),(146,3,438),(146,4,584),(18,125,2250),(24,36,864),(24,35,840),(12,70,840),(48,70,3360)]
for a,b,p in products:eq(a*b,p,'produit indépendant');eq(b*a,p,'ordre des facteurs')
eq([23*2**j for j in range(4)],[23,46,92,184],'trois doubles');eq([2*n for n in [17,35,75,150,600]],[34,70,150,300,1200],'faits doubles');eq(1360//2,680,'moitié de dix groupes');eq(780//2,390,'autre moitié');eq(7*(20-4),112,'parenthèses');eq(7*20-4,136,'autre regroupement');eq(4788+1368,6156,'mauvais rang repéré');eq(684*200+684*7,141588,'décomposition exacte');eq(2250+864,3114,'commande totale');eq(3114-3000,114,'objectif');eq(438-146,292,'comparaison additive');eq(146+3,149,'de plus différent');eq(840*4,3360,'deux facteurs doublés')
for n,wanted in [(840,[True,True,True]),(675,[False,True,False]),(1008,[True,False,False])]:eq([n%k==0 for k in [2,5,10]],wanted,'critères')
couples=list(itertools.product(['eau','jus','lait','thé'],['fromage','œuf','poulet']));eq(len(couples),12,'couples exhaustifs');eq(len(set(couples)),12,'aucun doublon');eq(len(list(itertools.product(couples,['pomme','poire']))),24,'triplets exhaustifs')
nodepat=r'\\node\[text=([^,\]]+)[^\]]*\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
def nodes(k):return [(c,float(x),float(y),v) for c,x,y,v in re.findall(nodepat,f.FIGURES[k])]
def digits(k,y):return [(x,int(v),c) for c,x,z,v in nodes(k) if abs(z-y)<1e-6 and v.isdigit()]
for k,a,b in [('314_cours_simple',376,4),('314_cours_double',326,24),('314_cours_zero',512,203),('314_simple_corrige',548,6),('314_pose_1_corrige',427,36),('314_pose_2_corrige',684,207)]:
 n=len(str(a*b));eq(''.join(str(v) for x,v,c in digits(k,.3)),str(a),'premier facteur réel');eq(''.join(str(v) for x,v,c in digits(k,-.5)),str(b),'second facteur réel')
 for y,value in [(.3,a),(-.5,b)]:eq([x for x,v,c in digits(k,y)],[.75*j for j in range(n-len(str(value)),n)],'unités alignées')
 if b<10:
  carry=0;expected={}
  for j in range(len(str(a))-1,-1,-1):
   carry=(int(str(a)[j])*b+carry)//10
   if carry:expected[(j+n-len(str(a))-1)*.75]=carry
  eq({x:v for x,v,c in digits(k,1.0)},expected,'retenues de la multiplication')
  out=digits(k,-1.75)
 else:
  total=0
  for j,d in enumerate(reversed(str(b))):
   factor=int(d)*10**j;partial=a*factor;row=digits(k,-1.7-j*.8);eq(''.join(str(v) for x,v,c in row),str(partial),'produit partiel dessiné');eq(all(c=='otGreenDark' for x,v,c in row),True,'partiel vert');total+=partial
  eq(total,a*b,'somme des partiels');out=digits(k,-1.7-(len(str(b))-1)*.8-1.1)
 eq(''.join(str(v) for x,v,c in out),str(a*b),'résultat exact dessiné');eq(all(c=='otGreenDark' for x,v,c in out),True,'résultat vert')
for k,a,p in [('314_cours_rangs',34,2),('314_rangs_corrige',13,1)]:
 n=len(str(a*10**p));eq(''.join(str(v) for x,v,c in digits(k,.9)),str(a),'nombre initial rangs');eq(''.join(str(v) for x,v,c in digits(k,-.9)),str(a*10**p),'nombre final rangs')
 segments=re.findall(r'\\draw\[[^]]*->\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);',f.FIGURES[k]);eq(len(segments),len(str(a)),'flèche par chiffre')
 for x,y,u,v in segments:close(float(x)-float(u),p*.9,'gain de rangs exact')
rectpat=r'\(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\)'
for k,count,value in [('314_cours_groupes',4,32),('314_groupes_enonce',6,24),('314_groupes_corrige',6,24)]:
 eq(len(re.findall(rectpat,f.FIGURES[k])),count,'nombre de sachets');eq(sum(v==str(value) for c,x,y,v in nodes(k)),count,'contenu des sachets')
for k,rows in [('314_cours_choix',2),('314_choix_enonce',4),('314_choix_corrige',4)]:
 eq(len(re.findall(rectpat,f.FIGURES[k])),rows*3,'cases des couples')
 if k!='314_choix_enonce':eq([int(v) for c,x,y,v in nodes(k) if c=='otGreenDark' and v.isdigit()],list(range(1,rows*3+1)),'chaque couple une fois')
for k,a in [('314_cours_doubles',26),('314_doubles_corrige',23)]:eq([int(v) for c,x,y,v in nodes(k) if y==0 and v.isdigit()],[a*2**j for j in range(4)],'chaîne réelle')
for k,count,value in [('314_cours_comparaison',4,124),('314_comparaison_enonce',3,146),('314_comparaison_corrige',3,146)]:
 rs=[tuple(map(float,r)) for r in re.findall(rectpat,f.FIGURES[k])];eq(len(rs),count+1,'groupes de comparaison')
 for a,b,c,d in rs:close(c-a,5.6/count,'même longueur pour groupes égaux')
 if not k.endswith('_enonce'):
  eq(any(v.endswith(': '+f.num(value*count)) for c,x,y,v in nodes(k)),True,'total du grand groupe dessiné')
  eq(any(v=='Ensemble : '+f.num(value*(count+1)) for c,x,y,v in nodes(k)),True,'total des deux collections dessiné')
for key,expected in [('314_distribution_corrige',['280','84']),('314_commande_corrige',['2~250','864']),('314_conserver_corrige',['840','840'])]:
 vals=[v for c,x,y,v in nodes(key) if c=='otGreenDark' and re.fullmatch(r'[\d~]+',v)];eq(vals,expected,'valeurs de réponse réelles')
for k in f.FIGURES:
 t=f.FIGURES[k]
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'pas de réponse ajoutée')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'réponses vertes')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
texts={name:(D/name).read_text(encoding='utf8') for name in ['cours_315.txt','fiche_253.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  if r'\approx' in m:continue
  clean=m.replace(r'\,','').replace(r'\times','*').replace(r'\div','/');ps=re.split(r'(=|<|>)',clean)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',z) for z in [a,b]):
    x,y=(sp.sympify(z,rational=True) for z in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'égalité extraite '+m);arith+=1
 for m in re.findall(r'\$\$([\s\S]*?)\$\$',t):
  clean=m.replace(r'\begin{aligned}','').replace(r'\end{aligned}','').replace('\\\\','').replace('&','').replace('\n','').replace(r'\,','').replace(r'\times','*');ps=clean.split('=')
  for a,b in zip(ps,ps[1:]):eq(sp.sympify(a,rational=True),sp.sympify(b,rational=True),'chaîne affichée');arith+=1
eq(arith>100,True,'calculs réellement extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4318,4319,4321,4320,4322,4323,4326,4329,4327,4331],'dix tâches distinctes')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix blocs importables')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques');eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente')
meta=json.loads((D/'sauvegardes/314_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),5,'cinq retraits');eq(len([k for k in f.FIGURES if k.startswith('314_')]),43,'quarante-trois figures')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(isinstance(C,dict),True,'correspondances lues')
for cat,docs in [('cours',{'315':texts['cours_315.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][eid]),'appels images '+eid)
  for z in C[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(len(z['alt'])>=15,True,'description accessible')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/314_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_314 : {N} contrôles réussis, {arith} calculs extraits, quarante questions et quarante-trois figures.')
