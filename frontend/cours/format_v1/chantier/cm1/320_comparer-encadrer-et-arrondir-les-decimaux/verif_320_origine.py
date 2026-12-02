from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig320',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
R=sp.Rational
def round_half_up(v):return int(sp.floor(R(v)+R(1,2)))
for a,op,b in [('3.5','>','3.45'),('6.08','<','6.8'),('12.34','>','9.99'),('8.20','=','8.2'),('6.7','>','6.07'),('0.6','>','0.59'),('4.05','<','4.5'),('12.34','<','12.5')]:
 x,y=R(a),R(b);eq(bool({'<':x<y,'>':x>y,'=':x==y}[op]),True,'comparaison exacte')
eq(R(67,10),R(670,100),'dixièmes convertis');eq(R(607,100),R('6.07'),'centièmes convertis');eq(R(209,100),R('2.09'),'écriture mixte');eq(R(1234,100),R('12.34'),'synthèse premier');eq(R(1250,100),R('12.5'),'synthèse second')
eq(sorted([R('2.12'),R(209,100),R('2.6')]),list(map(R,['2.09','2.12','2.6'])),'rangement mixte');eq(sorted([R(2),R(14,10),R(120,100),R(9,10)]),list(map(R,['0.9','1.2','1.4','2'])),'rangement fractions décimales');eq(sorted(map(R,['3.45','3.5','3.09']),reverse=True),list(map(R,['3.5','3.45','3.09'])),'sauts décroissants')
for val,a,b in [('4.62',4,5),('0.85',0,1),('135.78',135,136),('6.7',6,7),('6.07',6,7),('17.48',17,18),('3.45',3,4),('3.5',3,4),('3.09',3,4)]:eq(a<R(val)<b,True,'encadrement');eq(int(sp.floor(R(val))),a,'partie entière')
eq(4<=R('4.00')<5,True,'encadrement borne exacte');eq(4<R('4.00')<5,False,'strict impossible sur un entier')
for val,wanted in [('7.3',7),('7.83',8),('12.5',13),('9.8',10),('0.49',0),('0.50',1),('4.05',4),('4.5',5),('4.40',4),('3.45',3),('3.5',4),('3.09',3),('12.34',12),('12.4',12)]:
 eq(round_half_up(val),wanted,'arrondi exact avec moitié supérieure');v=R(val);lo=int(sp.floor(v));hi=lo+1;eq(abs(v-wanted)<=min(abs(v-lo),abs(v-hi)),True,'distance minimale')
for lo,v,hi in [('2.4','2.45','2.5'),('2.4','2.49','2.5'),('2.9','2.95','3'),('1.4','1.45','1.5'),('3.45','3.48','3.50'),('12.34','12.4','12.5')]:eq(R(lo)<R(v)<R(hi),True,'intercalation vérifiée des deux côtés')
eq(R(145,100),R('1.45'),'fraction intercalée');eq([v for v in range(831,833) if 831<v<832],[],'aucun centième entre deux centièmes consécutifs');eq([round_half_up(R(v,100)) for v in range(1235,1250)],[12]*15,'tous les centièmes entre les bornes s’arrondissent à douze')
eq((R('5.4')+R('5.5'))/2,R('5.45'),'milieu entre deux dixièmes');eq(R('5.8')>R('5.45')>R('5.3'),True,'positions rangées');eq(600-580,min(600-530,600-545,600-580),'B plus proche de six');eq(R('4.05')*100,405,'prix A centimes');eq(R('4.5')*100,450,'prix B centimes')

# Surfaces réellement dessinées : même taille unité, proportions justes, aucun doublon.
fillpat=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def fills(k):return [(c,*map(float,[a,b,x,y])) for c,a,b,x,y in re.findall(fillpat,f.FIGURES[k])]
for k,counts,size in [('comparer_enonce',[50,45],.32),('comparer_corrige',[50,45],.32),('fractions_enonce',[70,7],.32),('fractions_corrige',[70,7],.32),('prix_enonce',[5,50],.32),('prix_corrige',[5,50],.32),('ranger_enonce',[12,9,60],.21),('ranger_corrige',[12,9,60],.21)]:
 rr=fills(k);eq(len(rr),sum(counts),'cases coloriées '+k);eq(len({(x,y) for c,x,y,xx,yy in rr}),len(rr),'aucune case superposée')
 step=2.6 if size==.21 else 3.9
 for j,n in enumerate(counts):eq(sum(j*step-1e-6<=x<(j*step+10*size)-1e-6 for c,x,y,xx,yy in rr),n,'cases de chaque grille')
 for c,x,y,xx,yy in rr:eq(abs(xx-x-size)<1e-6 and abs(yy-y-size)<1e-6,True,'carrés égaux')
dotpat=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(2.2pt\);'
def dots(k):return [(c,float(x),float(y)) for c,x,y in re.findall(dotpat,f.FIGURES[k])]
for k,wanted in [('placer_enonce',[(1.68,0),(4.48,0)]),('placer_corrige',[(1.68,0),(2.52,0),(4.48,0)]),('encadrer_enonce',[]),('encadrer_corrige',[(0,0)]),('intercaler_enonce',[]),('intercaler_corrige',[(2.8,0),(5.04,0)]),('synthetiser_enonce',[]),('synthetiser_corrige',[(1.904,0),(2.24,0),(2.8,0)]),('sauts_enonce',[(4.2,0),(R(14,3),-2.6),(.84,-5.2)])]:
 actual=dots(k);eq(len(actual),len(wanted),'nombre de points '+k)
 for (_,x,y),(a,b) in zip(actual,wanted):eq(abs(x-float(a))<1e-6 and abs(y-float(b))<1e-6,True,'position effective '+k)
segpat=r'\\draw\[([^,]+),line width=.85pt([^]]*)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
for k in ['arrondir_corrige','cours_arrondir','fiche_arrondir']:
 arrows=[(float(x),float(y),float(xx),float(yy)) for c,opt,x,y,xx,yy in re.findall(segpat,f.FIGURES[k]) if c==f.G and '->' in opt]
 eq(arrows,[(1.12,-1.35,0,-1.35),(4.256,-2.4,5.6,-2.4)] if k=='cours_arrondir' else [(1.68,-1.35,0,-1.35),(4.648,-2.4,5.6,-2.4)],'flèches vers les bons entiers')
for k,t in f.FIGURES.items():
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'compléments verts')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')

texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_321.txt','fiche_259.txt','exercices.txt']};arith=0
for n,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre');eq(bool(re.search(r'\{,\}\d{3,}',t)),False,'aucun millième')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\times','*').replace(r'\div','/').replace(r'\leq','≤')
  for _ in range(4):z=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
  ps=re.split(r'(=|<|>|≤)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y,'≤':x<=y}[op]),True,'formule exacte extraite '+m);arith+=1
eq(arith>=100,True,'comparaisons et calculs réellement extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4407,4408,4409,4410,4412,4414,4413,4420,4417,4421],'progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix exercices')
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'321':texts['cours_321.txt']}),('fiches',{'259':texts['fiche_259.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),39,'trente-neuf figures')
meta=json.loads((D/'sauvegardes/320_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/320_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_320 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 39 figures.')
