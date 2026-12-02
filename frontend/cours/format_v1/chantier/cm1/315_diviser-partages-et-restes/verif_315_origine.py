# -*- coding: utf-8 -*-
from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig315',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def close(a,b,m):eq(abs(a-b)<1e-6,True,m)
cases=[(28,4,7,0),(30,5,6,0),(32,5,6,2),(77,3,25,2),(1847,6,307,5),(27436,4,6859,0),(59,7,8,3),(146,8,18,2),(95,4,23,3),(4069,8,508,5),(43875,6,7312,3),(254,6,42,2),(96,6,16,0),(96,7,13,5),(65,9,7,2),(384,4,96,0),(480,6,80,0),(170,7,24,2),(180,7,25,5),(187,7,26,5)]
for a,d,q,r in cases:eq(divmod(a,d),(q,r),'division indépendante');eq(d*q+r,a,'recomposition');eq(0<=r<d,True,'reste autorisé')
eq(divmod(3,5),(0,3),'quotient nul');eq(5*0+3,3,'contrôle quotient nul');eq(0<=3<5,True,'reste quotient nul')
eq(3*24+5,77,'égalité vraie mais division inachevée cours');eq(5>=3,True,'reste interdit cours');eq(4*22+7,95,'égalité vraie mais division inachevée exercice');eq(7>=4,True,'reste interdit exercice');eq(22+7//4,23,'groupe supplémentaire');eq(7%4,3,'nouveau reste')
eq([9*j for j in range(1,6)],[9,18,27,36,45],'cinq multiples');eq(63<65<72,True,'multiples consécutifs');eq([d for d in range(1,11) if 96%d==0],[1,2,3,4,6,8],'tous les diviseurs demandés');eq([n for n in [348,725,910] if n%2==0],[348,910],'pairs');eq([n for n in [348,725,910] if n%5==0],[725,910],'multiples cinq');eq([n for n in [348,725,910] if n%10==0],[910],'multiples dix')
eq([n//2 for n in [18,70,150,600,1200]],[9,35,75,300,600],'moitiés usuelles');eq(860//2,430,'moitié entière');eq(248//2,124,'première moitié');eq(124//2,62,'seconde moitié');eq(248//4,62,'quart');eq(1596//2,798,'moitié grand entier');eq(798//2,399,'quart exact');eq(1600//4,400,'estimation');eq(364//4,91,'cours quart');eq(399*4,1596,'contrôle quart');eq(384+96,480,'réunion comparaison inverse');eq(6*80,480,'répartition finale')
eq(254//6,42,'boîtes complètes');eq((254+5)//6,43,'contenants minimaux');eq(6-254%6,4,'compléter');eq(254+4,43*6,'toutes boîtes pleines');eq(146//8,18,'cours boîtes');eq((146+7)//8,19,'cours tous les objets')
for stocks,needs,maximum in [([7,29,31],[1,4,5],6),([11,58,47,35],[1,6,4,3],9)]:
 feasible=[n for n in range(101) if all(n*b<=s for s,b in zip(stocks,needs))];eq(max(feasible),maximum,'maximum exhaustif sous toutes contraintes');eq(min(s//b for s,b in zip(stocks,needs)),maximum,'ressource limitante');eq(all(maximum*b<=s for s,b in zip(stocks,needs)),True,'fabrication possible');eq(all((maximum+1)*b<=s for s,b in zip(stocks,needs)),False,'une de plus impossible')
eq([11-9,58-9*6,47-9*4,35-9*3],[2,4,11,8],'stocks après fabrication');eq([n for n in range(161,190) if n%5==0],[165,170,175,180,185],'candidats exhaustifs');eq([n for n in range(161,190) if n%5==0 and n%2==0],[170,180],'candidats pairs');eq([n for n in range(161,190) if n%5==0 and n%2==0 and n%7==5],[180],'unicité');eq(divmod(180+7,7),(26,5),'un groupe ajouté')
nodepat=r'\\node\[text=([^,\]]+)[^\]]*\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
def nodes(k):return [(c,float(x),float(y),v) for c,x,y,v in re.findall(nodepat,f.FIGURES[k])]
def row(k,y):return [(x,v,c) for c,x,z,v in nodes(k) if abs(z-y)<1e-6 and v.isdigit()]
longs=[
 ('315_cours_definition',77,3,[(7,2,6,1,0),(17,5,15,2,1)]),
 ('315_cours_zero',1847,6,[(18,3,18,0,1),(4,0,0,4,2),(47,7,42,5,3)]),
 ('315_cours_cinq_chiffres',27436,4,[(27,6,24,3,1),(34,8,32,2,2),(23,5,20,3,3),(36,9,36,0,4)]),
 ('315_simple_corrige',95,4,[(9,2,8,1,0),(15,3,12,3,1)]),
 ('315_pose_1_corrige',4069,8,[(40,5,40,0,1),(6,0,0,6,2),(69,8,64,5,3)]),
 ('315_pose_2_corrige',43875,6,[(43,7,42,1,1),(18,3,18,0,2),(7,1,6,1,3),(15,2,12,3,4)])]
for k,a,d,steps in longs:
 eq(f.division_steps(a,d),steps,'étapes indépendantes de division');q,r=divmod(a,d);eq(''.join(str(s[1]) for s in steps),str(q),'chiffres du quotient, zéro compris')
 sep=len(str(a))*.65+.2;eq(''.join(v for x,v,c in row(k,0) if x<sep),str(a),'dividende dessiné');eq(''.join(v for x,v,c in row(k,0) if x>sep),str(d),'diviseur dessiné');eq(''.join(v for x,v,c in row(k,-1.1)),str(q),'quotient réellement dessiné')
 for j,(p,digit,product,rem,end) in enumerate(steps):
  eq(digit*d+rem,p,'calcul de chaque étape');eq(0<=rem<d,True,'reste intermédiaire valide');y=-.8-j*1.55;actual=row(k,y);eq(''.join(v for x,v,c in actual),str(product),'produit soustrait réel');eq(all(c=='otGreenDark' for x,v,c in actual),True,'calculs verts')
  for (x,v,c),col in zip(actual,range(end-len(str(product))+1,end+1)):close(x,col*.65,'alignement du produit')
  value=str(rem)+str(a)[end+1] if j<len(steps)-1 else str(rem);eq(''.join(v for x,v,c in row(k,y-.8)),value,'reste et chiffre abaissé réels')
for k,count,val in [('315_cours_partages',4,7),('315_partages_corrige',5,6)]:
 rr=[v for c,x,y,v in nodes(k) if y==0 and v.isdigit()];eq(rr,[str(val)]*count,'parts équitables dessinées')
for k,a in [('315_cours_moities',364),('315_moities_corrige',248)]:eq([int(v) for c,x,y,v in nodes(k) if y==0 and v.isdigit()],[a,a//2,a//4],'chaîne réelle de moitiés')
for k,stock,needs in [('315_cours_contraintes',[7,29,31],[1,4,5]),('315_bracelets_corrige',[11,58,47,35],[1,6,4,3])]:
 got=[int(v) for c,x,y,v in nodes(k) if x==4.7 and v.isdigit()];eq(got,[s//b for s,b in zip(stock,needs)],'limites réellement dessinées')
for k,d,r in [('315_cours_boites',8,2),('315_boites_corrige',6,2)]:
 t=f.FIGURES[k];eq(len(re.findall(r' circle \(\.22\)',t)),d,'places de la boîte');eq(len(re.findall(r'fill=otGreenDark',t)),r,'places occupées dans la dernière boîte')
eq([int(v) for c,x,y,v in nodes('315_diviseurs_corrige') if x==2.1 and v.isdigit()],[96//d for d in range(1,11)],'tous les quotients du tableau réels')
eq([int(v) for c,x,y,v in nodes('315_diviseurs_corrige') if x==4.1 and v.isdigit()],[96%d for d in range(1,11)],'tous les restes du tableau réels')
eq([v for c,x,y,v in nodes('315_filtres_corrige') if c=='otGreenDark'],['165, 170, 175, 180, 185','170 et 180','180 : quotient 25, reste 5'],'candidats successifs réellement dessinés')
eq([int(v) for c,x,y,v in nodes('315_comparaison_corrige') if c=='otGreenDark' and v.isdigit()],[96]*5,'cinq parts identiques réelles')
for k in f.FIGURES:
 t=f.FIGURES[k]
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé en vert')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
texts={name:(D/name).read_text(encoding='utf8') for name in ['cours_316.txt','fiche_254.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  if r'\approx' in m:continue
  clean=m.replace(r'\,','').replace(r'\times','*').replace(r'\div','/').replace(r'\leq','<=');ps=re.split(r'(<=|=|<|>)',clean)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y,'<=':x<=y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=80,True,'recalcul réel des formules')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4337,4332,4336,4335,4338,4341,4342,4344,4343,4345],'dix tâches distinctes')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'blocs importables')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques');eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente')
meta=json.loads((D/'sauvegardes/315_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),5,'cinq retraits');eq(len([k for k in f.FIGURES if k.startswith('315_')]),43,'quarante-trois figures')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(isinstance(C,dict),True,'correspondances lues')
for cat,docs in [('cours',{'316':texts['cours_316.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][eid]),'appels images '+eid)
  for z in C[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(len(z['alt'])>=15,True,'description accessible')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/315_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_315 : {N} contrôles réussis, {arith} calculs extraits, quarante questions et quarante-trois figures.')
