# -*- coding: utf-8 -*-
from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig316',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def close(a,b,m):eq(abs(a-b)<1e-6,True,m)
x=sp.Symbol('x')
for left,right,result in [(128+x,350,222),(x-36,87,123),(6*x,102,17),(204-x,7*8,148),(30-18,x/4,48),(5+x,22,17),(148-x,6*7,106),(3*x-5,40,15),(9*x+5,86,9)]:
 eq(sp.solve(sp.Eq(left,right),x),[result],'inconnue indépendante');eq(left.subs(x,result) if hasattr(left,'subs') else left,right.subs(x,result) if hasattr(right,'subs') else right,'substitution')
eq(13+9,17+5,'égalité vraie');eq(8*4==40-7,False,'égalité proposée fausse');eq(7+5==12+4,False,'chaîne proposée fausse');eq(7+5+4,16,'chaîne corrigée');eq(12+8,17+3,'cours deux valeurs égales');eq(21//3,7,'trois boules');eq(2*3+4,10,'lettre générique cours')
t,c=sp.symbols('t c');eq(sp.solve([2*t+4-22,t+c-15],[t,c]),{t:9,c:6},'deux symboles');eq(9+9+4,22,'premier contrôle');eq(9+6,15,'second contrôle');eq(18+18+4,40,'confusion du total des triangles')
b,sac=sp.symbols('b sac');eq(sp.solve([2*b+sac-38,b+sac-24],[b,sac]),{b:14,sac:10},'deux pesées');eq(38-24,14,'objet supplémentaire');eq(24-14,10,'sac');eq(3*14+10,52,'nouvelle pesée')
def execute(start,ops):
 values=[start]
 for op,v in ops:
  start=start+v if op=='+' else start-v if op=='-' else start*v;values.append(start)
 return values
for n,out in [(7,[7,21,16]),(12,[12,36,31]),(15,[15,45,40])]:eq(execute(n,[('*',3),('-',5)]),out,'programme exécuté');eq(len(out)-1,2,'deux calculs au plus')
eq(execute(7,[('-',5),('*',3)]),[7,2,6],'ordre modifié');eq(execute(4,[('+',3),('*',5)]),[4,7,35],'programme cours');eq(execute(6,[('+',3),('*',5)]),[6,9,45],'programme cours inverse');eq(execute(4,[('*',5),('+',3)]),[4,20,23],'autre ordre cours');eq((40+5)//3,15,'inverse exercice');eq(45//5-3,6,'inverse cours')
eq([8+5*k for k in range(7)],[8,13,18,23,28,33,38],'suite additive');eq([2*3**k for k in range(7)],[2,6,18,54,162,486,1458],'suite multiplicative');eq([4+4*k for k in range(5)],[4,8,12,16,20],'première règle possible');eq([4*2**k for k in range(5)],[4,8,16,32,64],'seconde règle possible')
zig=[60]
for k in range(9):zig.append(zig[-1]+(7 if k%2==0 else -3))
eq(zig,[60,67,64,71,68,75,72,79,76,83],'alternance complète')
for i in range(8):eq(zig[i+2]-zig[i],4,'deux places plus loin')
eq([6+5*k for k in range(7)],[6,11,16,21,26,31,36],'suite cours');eq([3*2**k for k in range(7)],[3,6,12,24,48,96,192],'double cours')
eq([4,4+3,4+2*3,4+3*3,4+4*3,4+5*3],[4,7,10,13,16,19],'allumettes suite');eq(4+9*3,31,'dix carrés');eq([sum(range(1,n+1)) for n in range(1,7)],[1,3,6,10,15,21],'points triangulaires');eq([sum(range(2,n+2)) for n in range(1,7)],[2,5,9,14,20,27],'points cours');eq([10-6,15-10,21-15],[4,5,6],'ajouts variables')
for n,p in [(4,41),(7,68),(9,86)]:eq(n*9+5,p,'prix livré');eq(n*9+5-5,n*9,'forfait unique')
nodepat=r'\\node\[text=([^,\]]+)[^\]]*\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
def nodes(k):return [(c,float(x),float(y),v) for c,x,y,v in re.findall(nodepat,f.FIGURES[k])]
for key,starts,ops in [('316_cours_programme',[4],[('+',3),('*',5)]),('316_programme_corrige',[7,12],[('*',3),('-',5)])]:
 for j,start in enumerate(starts):eq([int(v) for c,x,y,v in nodes(key) if abs(y+j*2.1)<1e-6 and v.isdigit()],execute(start,ops),'chaîne réellement dessinée')
 for label in ([r'$+3$',r'$\times5$'] if key.startswith('316_cours') else [r'$\times3$',r'$-5$']):eq(sum(v==label for c,x,y,v in nodes(key)),len(starts),'instructions réellement dessinées')
for key,wanted in [('316_cours_egalite',[20,20]),('316_egalite_corrige',[22,22]),('316_symboles_corrige',[9,9,9,6]),('316_pesees_corrige',[14,14,10,14,10])]:eq([int(v) for c,x,y,v in nodes(key) if c=='otGreenDark' and v.isdigit()],wanted,'valeurs graphiques')
for key,wanted in [('316_cours_suites',[[26,31,36],[48,96,192]]),('316_suites_corrige',[[28,33,38],[162,486,1458]]),('316_alternance_corrige',[[79,76,83]])]:
 for j,vals in enumerate(wanted):eq([int(v.replace('~','')) for c,x,y,v in nodes(key) if abs(y+j*2.4)<1e-6 and re.fullmatch(r'[\d~]+',v)],vals,'termes suivants dessinés')
for key,total,known,answer in [('316_cours_inconnue',22,5,17),('316_inconnue_corrige',350,128,222)]:
 eq(total-known,answer,'partie manquante');eq(any(v==str(answer) and c=='otGreenDark' for c,x,y,v in nodes(key)),True,'partie trouvée verte')
eq([(x,y) for c,x,y,v in nodes('316_pesees_corrige') if v=='14'],[(.45,0),(1.8,0),(1.8,-1.9)],'boîtes communes alignées')
eq([(x,y) for c,x,y,v in nodes('316_pesees_corrige') if v=='10'],[(3.1,0),(3.1,-1.9)],'même sac aligné sur les deux pesées')
# Segments réellement dessinés, sans double compte du côté commun.
segpat=r'\\draw\[([^,\]]+)[^\]]*\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
for key,stages,corr in [('316_allumettes_enonce',[1,2,3],False),('316_allumettes_corrige',[4,5,6],True)]:
 segments=[(c,*map(float,[a,b,u,v])) for c,a,b,u,v in re.findall(segpat,f.FIGURES[key])];eq(len(segments),sum(3*n+1 for n in stages),'nombre exact d’allumettes')
 for row,n in enumerate(stages):
  y=-row*1.6;ss=[(c,a,b,u,v) for c,a,b,u,v in segments if min(b,v)>=y-1e-6 and max(b,v)<=y+.65+1e-6];eq(len(ss),3*n+1,'nombre par motif')
  expected=set()
  for j in range(n):
   for z in [y,y+.65]:expected.add(tuple(round(v,7) for v in [j*.65,z,(j+1)*.65,z]))
  for j in range(n+1):expected.add(tuple(round(v,7) for v in [j*.65,y,j*.65,y+.65]))
  eq({tuple(round(z,7) for z in [a,b,u,v]) for c,a,b,u,v in ss},expected,'tous les côtés uniques aux bonnes positions')
  eq(sum(c=='otGreenDark' for c,a,b,u,v in ss),3*(n-3) if corr else 0,'extensions vertes seulement')
# Tous les points réels et leurs coordonnées, y compris les ajouts variables.
dotpat=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(2pt\);'
for key,stages,extra,corr in [('316_cours_points',[1,2,3],1,True),('316_points_enonce',[1,2,3],0,False),('316_points_corrige',[4,5,6],0,True)]:
 actual=[(c,float(x),float(y)) for c,x,y in re.findall(dotpat,f.FIGURES[key])];eq(len(actual),sum(n*(n+1)//2+extra*n for n in stages),'nombre réel de points')
 expected=set()
 for cx,n in zip([.5,2.6,5.1],stages):
  for row in range(n):
   m=row+1+extra
   for k in range(m):expected.add((round(cx+(k-(m-1)/2)*.3,7),round(-row*.3,7)))
 eq({(round(x,7),round(y,7)) for c,x,y in actual},expected,'points aux positions attendues');eq(len(actual),len(expected),'aucun point doublé')
 if corr and not extra:eq(sum(c=='otGreenDark' for c,x,y in actual),4+9+15,'points ajoutés en vert')
rectpat=r'\(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\)'
eq(len(re.findall(rectpat,f.FIGURES['316_cours_carreaux'])),12,'carreaux des trois étapes')
for key in f.FIGURES:
 t=f.FIGURES[key]
 if key.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans réponse verte')
 if key.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé vert')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
texts={name:(D/name).read_text(encoding='utf8') for name in ['cours_317.txt','fiche_255.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  clean=m.replace(r'\,','').replace(r'\times','*').replace(r'\div','/');ps=re.split(r'(=|<|>)',clean)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul exact extrait '+m);arith+=1
eq(arith>=90,True,'calculs réellement extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4347,4348,4350,4351,4354,4355,4357,4358,4359,4360],'progression distincte')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix blocs importables')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques');eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente')
meta=json.loads((D/'sauvegardes/316_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),5,'cinq retraits');eq(len([k for k in f.FIGURES if k.startswith('316_')]),41,'quarante et une figures')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(isinstance(C,dict),True,'correspondances lues')
for cat,docs in [('cours',{'317':texts['cours_317.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][eid]),'appels images '+eid)
  for z in C[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(len(z['alt'])>=15,True,'texte alternatif')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/316_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_316 : {N} contrôles réussis, {arith} calculs extraits, quarante questions et quarante et une figures.')
