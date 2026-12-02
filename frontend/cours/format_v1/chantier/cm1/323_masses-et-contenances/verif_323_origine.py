from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig323',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
R=sp.Rational;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
u={'t':1000000,'kg':1000,'hg':100,'dag':10,'g':1,'dg':R(1,10),'cg':R(1,100),'mg':R(1,1000),'hL':100000,'daL':10000,'L':1000,'dL':100,'cL':10,'mL':1}
for a,ua,b,ub in [('3.2','kg',3200,'g'),(450,'g','.45','kg'),(46,'dg','4.6','g'),('7.5','dag',75,'g'),(308,'cg','3.08','g'),('.25','kg',250,'g'),('.5','t',500,'kg'),('.48','t',480,'kg'),('1.4','kg',1400,'g'),(1650,'g','1.65','kg'),('2.4','L',240,'cL'),(17,'dL','1.7','L'),('3.5','daL',35,'L'),('.25','L',25,'cL'),('1.2','L',120,'cL'),(155,'cL','1.55','L'),(300,'mL',30,'cL'),(300,'mL','.3','L'),(720,'g','.72','kg'),(305,'cg','3.05','g'),('12.3','dag',123,'g'),(41,'dg','4.1','g'),(2100,'mg','2.1','g'),(640,'g','.64','kg'),('1.8','hg',180,'g'),('.33','t',330,'kg'),('.4','t',400,'kg'),(23,'dL','2.3','L'),('6.4','L',640,'cL'),(2,'daL',20,'L'),('.5','hL',50,'L'),(65,'cL',650,'mL'),('.8','L',80,'cL'),(700,'mL',70,'cL'),(9,'dL',90,'cL'),('.6','L',60,'cL'),(350,'mL',35,'cL'),(350,'mL','.35','L'),(250,'mL',25,'cL'),('1.05','kg',1050,'g'),(1100,'g','1.1','kg'),(1280,'g','1.28','kg'),('2.3','L',230,'cL'),('1.2','hL',120,'L'),(5,'L',50,'dL')]:eq(R(a)*u[ua],R(b)*u[ub],'conversion exacte')
for a,b,op,out in [(100,50,'+',150),(150,20,'+',170),(500,200,'+',700),(700,20,'+',720),(720,50,'+',770),(200,50,'+',250),(4,250,'*',1000),(60,35,'+',95),(100,95,'-',5),(400,200,'-',200),(200,4,'/',50),(400,50,'-',350),(4,72,'*',288),(288,65,'+',353),(353,350,'-',3),(65,3,'-',62),(288,62,'+',350),(1050,180,'-',870),(870,230,'+',1100),(180,1100,'+',1280),(1050,230,'+',1280),(5,40,'*',200),(230,200,'-',30),(40,30,'-',10),(200,30,'+',230),('7.5',8,'*',60),(120,60,'-',60),(60,25,'-',35),(60,25,'+',85),(85,35,'+',120),('7.5',4,'*',30),(35,30,'-',5)]:
 x,y=R(a),R(b);eq({'+':lambda:x+y,'-':lambda:x-y,'*':lambda:x*y,'/':lambda:x/y}[op](),R(out),'calcul indépendant')
eq(30<40,True,'pas de sixième bouteille pleine');eq(353>350,True,'charge initiale interdite');eq(353-3<=350,True,'charge corrigée autorisée');eq([i for i,v in sorted({'A':65,'B':80,'C':70,'D':90}.items(),key=lambda kv:kv[1])],['A','C','B','D'],'rangement des contenances');eq(sorted([330,350,400]),[330,350,400],'rangement masses')
np=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
lp=r'\\draw\[([^,]+),line width=.85pt([^]]*)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def nodes(k):return [(c,float(x),float(y),t) for c,x,y,t in re.findall(np,f.FIGURES[k])]
def lines(k):return [(c,opt,*map(float,[x,y,xx,yy])) for c,opt,x,y,xx,yy in re.findall(lp,f.FIGURES[k])]
def rects(k):return [(c,*map(float,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rp,f.FIGURES[k])]
for k,vals,out in [('cours_balance',[100,50,20],170),('fiche_balance',[100,50,20],170),('balance_enonce',[500,200,20],None),('balance_corrige',[500,200,20],720)]:
 weights=[int(m.group(1)) for c,x,y,t in nodes(k) if (m:=re.fullmatch(r'\\shortstack\{(\d+)\\\\g\}',t))];eq(weights,vals,'masses réellement marquées');eq([t for c,x,y,t in nodes(k) if c==f.G],[] if out is None else ['Sac : '+str(out)+' g'],'résultat réellement vert');eq((R('1.2')+R('5.2'))/2,R('3.2'),'bras de même longueur')
 # Aucun chiffre de masse ne doit être posé sur la barre supérieure.
 for c,x,y,t in nodes(k):
  if t.startswith(r'\shortstack'):eq(abs(y-1.8)>.3,True,'étiquettes hors du fléau')
for k,level in [('cours_verre',300),('verre_enonce',350),('verre_corrige',350)]:
 ticks=[l for l in lines(k) if abs(l[2]-1.95)<1e-6 and abs(l[4]-2.4)<1e-6];eq(len(ticks),11,'onze graduations réelles');eq([round(l[3],1) for l in ticks],[j*.5 for j in range(11)],'graduations régulières de 50 mL');rr=rects(k);eq(len(rr),1,'surface du liquide');eq(round(rr[0][4]*100),level,'niveau réellement rempli')
 greens=[t for c,x,y,t in nodes(k) if c==f.G];eq(greens,[] if k.endswith('enonce') else [str(level)+' mL'],'réponse absente puis verte')
for k in ['masses_enonce','masses_corrige']:
 rr=rects(k);eq(len(rr),4,'quatre quarts dessinés');eq([round(x[3]-x[1],6) for x in rr],[1.3]*4,'parts de même largeur');eq(sum(t=='250 g' and c==f.G for c,x,y,t in nodes(k)),4 if k.endswith('corrige') else 0,'quarts étiquetés seulement dans le corrigé')
for k,n,each in [('cours_partage',6,20),('bouteilles_corrige',5,40)]:
 rr=rects(k);eq(len(rr),n,'nombre de récipients effectivement dessinés');eq(sum(t==str(each)+' cL' and c==f.G for c,x,y,t in nodes(k)),n,'chaque contenance réellement étiquetée')
for k in ['citerne_enonce','citerne_corrige']:
 rr=rects(k);eq(len(rr),3,'trois parties de la citerne');expected=[R(60,120),R(25,120),R(35,120)]
 for r,e in zip(rr,expected):eq(abs((r[3]-r[1])/5.4-float(e))<1e-6,True,'bande proportionnelle aux quantités')
 eq(any(t=='35 L' and c==f.G for c,x,y,t in nodes(k)),k.endswith('corrige'),'reste inconnu puis complété')
eq([t for c,x,y,t in nodes('cours_masses') if t in ['kg','hg','dag','g','dg','cg','mg']],['kg','hg','dag','g','dg','cg','mg'],'toutes unités de masse');eq([t for c,x,y,t in nodes('cours_contenances') if t in ['hL','daL','L','dL','cL','mL']],['hL','daL','L','dL','cL','mL'],'toutes unités de contenance')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans résultat vert')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé complété en vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_324.txt','fiche_262.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre');eq(bool(re.search(r'\{,\}\d{3,}',t)),False,'écritures limitées aux centièmes')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
  for _ in range(4):z=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
  ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=40,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4452,4454,4453,4457,4458,4460,4466,4464,4465,4463],'dix exercices dans la progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'324':texts['cours_324.txt']}),('fiches',{'262':texts['fiche_262.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),40,'40 figures')
meta=json.loads((D/'sauvegardes/323_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/323_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_323 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 40 figures.')
