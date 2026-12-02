from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig322',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0;R=sp.Rational
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
units={'km':1000,'hm':100,'dam':10,'m':1,'dm':R(1,10),'cm':R(1,100),'mm':R(1,1000)}
for v,a,w,b in [('2.35','m',235,'cm'),('4.2','hm',420,'m'),(37,'cm','.37','m'),(64,'mm','6.4','cm'),(R(1,4),'m',25,'cm'),(R(3,4),'m',75,'cm'),(R(1,2),'km',500,'m'),('12.3','hm',1230,'m'),(41,'cm','.41','m'),(230,'m',23,'dam'),('2.6','m',26,'dm'),(72,'mm','7.2','cm'),('.6','m',60,'cm'),('.05','dam',50,'cm'),('.7','m',70,'cm'),('.36','dam','3.6','m'),('.55','m',55,'cm'),('.75','m',75,'cm'),('2.5','m',250,'cm')]:eq(R(v)*units[a],R(w)*units[b],'conversion exacte')
for a,b,op,out in [('6.8','1.3','-','5.5'),('1.3','5.5','+','6.8'),('8.4','3.6','+','12'),('8.4','3.6','-','4.8'),('3.6','4.8','+','8.4'),('41','1.5','-','39.5'),('40','39.5','-','.5'),('60','55','-','5'),('75','60','-','15'),('23','14','-','9'),('9','2','/','4.5'),('23','10','*','230'),('250','230','-','20')]:
 x,y=R(a),R(b);eq({'+':lambda:x+y,'-':lambda:x-y,'*':lambda:x*y,'/':lambda:x/y}[op](),R(out),'opération indépendante')
for vals,out in [([6,R('2.5'),6,R('2.5')],17),([2,R('2.5'),3],R('7.5')),([R('2.5'),1,R('2.5'),1],7),([3,4,5],12),([R('4.5'),R('2.5'),R('4.5'),R('2.5')],14),([R('3.5'),2,R('3.5'),2],11),([R('12.5'),8,R('12.5'),8],41),([18,12,18,12],60),([3,3,3,3],12),([4,2,4,2],12),([5,1,5,1],12),([7,R('4.5'),7,R('4.5')],23)]:eq(sum(vals),out,'périmètre complet')
eq([k for k,v in sorted({'A':60,'B':58,'C':50,'D':70}.items(),key=lambda kv:kv[1])],['C','B','A','D'],'ordre des quatre longueurs');eq(3*10< R('39.5') <=4*10,True,'rouleaux minimum');eq(sp.sqrt(3**2+4**2),5,'vérification indépendante du troisième côté mesuré, non enseignée');eq(3+4>5,True,'triangle constructible')
nodepat=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
linepat=r'\\draw\[([^,]+),line width=.85pt([^]]*)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def nodes(k):return [(c,float(x),float(y),t) for c,x,y,t in re.findall(nodepat,f.FIGURES[k])]
def lines(k):return [(c,opt,*map(float,[x,y,xx,yy])) for c,opt,x,y,xx,yy in re.findall(linepat,f.FIGURES[k])]
for k,start,end in [('cours_regle',12,64),('regle_enonce',13,68),('regle_corrige',13,68)]:
 ticks=[l for l in lines(k) if l[0]==f.B and abs(l[3])<1e-6 and l[2]==l[4] and l[5]>0];eq(len(ticks),71,'71 graduations effectivement dessinées')
 seg=[l for l in lines(k) if l[0]=='red!70!black' and abs(l[3]-.95)<1e-6 and abs(l[5]-.95)<1e-6];eq(len(seg),1,'segment mesuré unique');eq(abs((seg[0][4]-seg[0][2])/.095-(end-start))<1e-5,True,'longueur graduée réellement dessinée')
for k in ['mesurer_enonce','mesurer_corrige']:
 ls=lines(k);main=ls[:3];lengths=sorted(round(((l[4]-l[2])**2+(l[5]-l[3])**2)**.5,6) for l in main);eq(lengths,[3.,4.,5.],'côtés effectifs du triangle');eq(any(t=='?' for c,x,y,t in nodes(k)),k.endswith('enonce'),'troisième côté inconnu puis complété')
for k,a,b,scale in [('cours_compas',R('7.5'),7,R('.65')),('fiche_compas',R('7.5'),7,R('.65')),('compas_corrige',12,11,R('.42'))]:
 for y,total,n in [(0,a,3),(-2.3,b,4)]:
  ls=[l for l in lines(k) if l[0]==f.G and abs(l[3]-y)<1e-6 and abs(l[5]-y)<1e-6];eq(len(ls),n,'reports réels en vert');eq(abs(sum(l[4]-l[2] for l in ls)-float(total*scale))<1e-6,True,'total effectivement reporté');eq(ls[0][2],0.,'origine commune O')
  for l,r in zip(ls,ls[1:]):eq(l[4],r[2],'reports sans trou ni recouvrement')
for k in ['cadre_enonce','cadre_corrige']:eq(sum(t=='?' for c,x,y,t in nodes(k)),2 if k.endswith('enonce') else 0,'deux côtés inconnus puis résolus')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'aucune réponse verte dans énoncé')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'résultat ajouté en vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_323.txt','fiche_261.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
  for _ in range(4):z=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
  ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=40,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4437,4438,4439,4442,4443,4440,4451,4444,4450,4449],'dix exercices et progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'323':texts['cours_323.txt']}),('fiches',{'261':texts['fiche_261.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),39,'39 figures')
meta=json.loads((D/'sauvegardes/322_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/322_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_322 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 39 figures.')
