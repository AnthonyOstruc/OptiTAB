from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig319',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
R=sp.Rational
for a,b,value in [(7,10,'0.7'),(23,10,'2.3'),(38,100,'0.38'),(17,10,'1.7'),(143,100,'1.43'),(417,100,'4.17'),(235,100,'2.35'),(8,100,'0.08'),(307,100,'3.07'),(45,10,'4.5'),(604,100,'6.04'),(12,10,'1.2'),(120,100,'1.2'),(50,100,'0.5'),(5,100,'0.05'),(345,100,'3.45'),(275,100,'2.75'),(430,100,'4.3'),(305,100,'3.05'),(150,100,'1.5'),(24,10,'2.4'),(28,10,'2.8'),(27,10,'2.7'),(316,100,'3.16'),(318,100,'3.18')]:eq(R(a,b),R(value),'conversion exacte')
for n,d,whole,r in [(23,10,2,3),(17,10,1,7),(143,100,1,43),(417,100,4,17),(235,100,2,35),(307,100,3,7)]:eq(divmod(n,d),(whole,r),'décomposition en paquets')
for whole,tenth,hundred,expected in [(1,4,3,R(143,100)),(4,1,7,R(417,100)),(0,4,2,R(42,100)),(6,0,9,R(609,100)),(14,3,0,R(143,10)),(58,3,6,R(5836,100))]:eq(whole+R(tenth,10)+R(hundred,100),expected,'valeur des rangs')
eq(R('58.36')//1,58,'partie entière');eq(int(R('58.36')*10),583,'dixièmes complets');eq(R('58.36')-R(583,10),R(6,100),'centièmes restants')
for a,b,c,d in [(1,10,10,100),(3,10,30,100),(60,100,6,10),(50,100,5,10),(12,10,120,100)]:eq(R(a,b),R(c,d),'échange')
eq(10*10,100,'grille unité');eq(2*100+10,210,'deux unités un dixième');eq(R('0.5')==R('0.05'),False,'cinquante et cinq centièmes');eq(R('2.30'),R('2.3'),'Sara');eq(R('6.09')==R('6.9'),False,'Milo');eq(R('2.03')==R('2.3'),False,'zéro intérieur');eq(4*100+30,430,'euros en centimes');eq(50-5,45,'erreur monétaire');eq(143+7,150,'cases ajoutées');eq(200-150,50,'cases restantes')
for start,step,wanted in [('45.8','0.1',['45.9','46.0','46.1']),('2.98','0.01',['2.99','3.00','3.01']),('3.01','-0.01',['3.00','2.99','2.98'])]:eq([R(start)+(k+1)*R(step) for k in range(3)],list(map(R,wanted)),'compteur exact exécuté')
eq(R('45.10'),R('45.1'),'erreur d’échange expliquée');eq(R('45.9')+R('0.1'),46,'passage entier')

# Toutes les cases réellement colorées, leurs aires et l'absence de superposition.
fillpat=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def fills(k):return [(c,*map(float,[a,b,x,y])) for c,a,b,x,y in re.findall(fillpat,f.FIGURES[k])]
for k,n in [('cours_unite',10),('cours_centquarantetrois',146),('fiche_unite',10),('echanger_corrige',30),('grilles_enonce',143),('grilles_corrige',150),('convertir_corrige',8)]:
 rr=fills(k);eq(len(rr),n,'nombre réel de centièmes '+k);eq(len({(x,y) for c,x,y,xx,yy in rr}),n,'cases non superposées')
 for c,x,y,xx,yy in rr:eq(abs((xx-x)-.32)<1e-6 and abs((yy-y)-.32)<1e-6,True,'carreau carré identique')
for k in ['zeros_enonce','zeros_corrige','cours_zeros']:
 rr=fills(k);eq(sum(x<3.2 for c,x,y,xx,yy in rr),60 if k=='cours_zeros' else 50,'grille A');eq(sum(x>3.2 for c,x,y,xx,yy in rr),6 if k=='cours_zeros' else 5,'grille B')
eq(len(fills('dixiemes_corrige')),17,'dix-sept dixièmes dessinés')
for k in ['monnaie_enonce','monnaie_corrige']:
 eq(len(fills(k)),45,'quarante-cinq centimes dessinés');eq(len(re.findall(r'circle \(.44\)',f.FIGURES[k])),3,'trois pièces de un euro')
beadpat=r'\\filldraw\[draw=([^,]+),fill=[^]]+\] \(([-\d.]+),([-\d.]+)\) circle \(.105\);'
for k,counts in [('cours_boulier',[5,2,8]),('virgule_enonce',[4,1,7]),('virgule_corrige',[4,1,7]),('rangs_enonce',[5,8,3,6]),('rangs_corrige',[5,8,3,6])]:
 beads=[(c,float(x),float(y)) for c,x,y in re.findall(beadpat,f.FIGURES[k])];eq(len(beads),sum(counts),'nombre total de billes')
 for j,n in enumerate(counts):eq(sum(abs(x-j*1.55)<1e-6 for c,x,y in beads),n,'billes au bon rang')
 eq(len({(x,y) for c,x,y in beads}),sum(counts),'aucune bille superposée')
dotpat=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(2.2pt\);'
for k,wanted in [('graduer_enonce',[(2.24,0),(4.48,0),(3.36,-4.05)]),('graduer_corrige',[(2.24,0),(3.92,0),(4.48,0),(3.36,-4.05),(4.48,-4.05)])]:
 actual=[(float(x),float(y)) for c,x,y in re.findall(dotpat,f.FIGURES[k])];eq(len(actual),len(wanted),'points réellement dessinés')
 for (x,y),(a,b) in zip(actual,wanted):eq(abs(x-a)<1e-6 and abs(y-b)<1e-6,True,'abscisse réelle sur chaque échelle')
nodepat=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
nodes=[(c,float(x),float(y),t) for c,x,y,t in re.findall(nodepat,f.FIGURES['compteurs_corrige'])]
for row,expected in [(0,['45,8','45,9','46,0','46,1']),(-2.6,['2,98','2,99','3,00','3,01'])]:eq([t for c,x,y,t in nodes if abs(y-row)<1e-6],expected,'affichages dessinés')
for k,t in f.FIGURES.items():
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'pas de réponse verte dans énoncé')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé vert')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')

texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_320.txt','fiche_258.txt','exercices.txt']};arith=0
for n,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\times','*').replace(r'\div','/')
  for _ in range(4):z=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
  ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul exact extrait '+m);arith+=1
eq(arith>=80,True,'calculs réellement extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4392,4394,4395,4398,4397,4401,4400,4402,4403,4393],'progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix exercices')
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'320':texts['cours_320.txt']}),('fiches',{'258':texts['fiche_258.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),38,'trente-huit figures')
meta=json.loads((D/'sauvegardes/319_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/319_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_319 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 38 figures.')
