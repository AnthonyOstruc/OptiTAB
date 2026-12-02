from pathlib import Path
import hashlib,importlib.util,json,re,math
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig324',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
R=sp.Rational;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def area(points):return abs(sum(R(x)*R(yy)-R(xx)*R(y) for (x,y),(xx,yy) in zip(points,points[1:]+points[:1])))/2
eq(area(f.COURSE_POLY),6,'aire exemple cours');eq(area(f.HALF_POLY),R('7.5'),'aire avec trois moitiés');eq(len(f.L_CELLS),13,'aire L');eq(5+5+3,13,'rangées');eq(13*2,26,'triangles unités');eq(6+R(3,2),R('7.5'),'trois moitiés');eq(8-R('7.5'),R('.5'),'ajout minimum');eq(6*1,3*2,'deux aires égales');eq(6+1+6+1,14,'contour R');eq(3+2+3+2,10,'contour T');eq(4+2+4+2,12,'contour cours');eq(3+3+3+3,12,'autre contour cours');eq(4*2,8,'pavage cours');eq(3*3,9,'autre pavage cours');eq(2*2,4,'petit carré');eq(4*4,16,'grand carré');eq(16//4,4,'copies');eq(area([(0,0),(3,0),(0,3)]),R('4.5'),'triangle synthèse');eq(R('4.5')<=5,True,'aire Q admissible');eq(6<=5,False,'aire P trop grande')
np=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
lp=r'\\draw\[([^,]+),line width=.85pt([^]]*)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
pp=r'\\draw\[([^]]+)\] ((?:\([-\d.]+,[-\d.]+\)--)+)cycle;'
def nodes(k):return [(c,float(x),float(y),t) for c,x,y,t in re.findall(np,f.FIGURES[k])]
def lines(k):return [(c,opt,*map(float,[x,y,xx,yy])) for c,opt,x,y,xx,yy in re.findall(lp,f.FIGURES[k])]
def rects(k):return [(c,*map(R,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rp,f.FIGURES[k])]
def polys(k):return [(c,[(R(x),R(y)) for x,y in re.findall(r'\(([-\d.]+),([-\d.]+)\)',pts)]) for c,pts in re.findall(pp,f.FIGURES[k])]
for k in ['paver_enonce','paver_corrige']:
 rr=rects(k);eq(len(rr),13,'treize carreaux réellement dessinés');eq(sum((xx-x)*(yy-y) for c,x,y,xx,yy in rr)/R('.9')**2,13,'aire réelle du pavage')
 eq([sum(y==R('.9')*row for c,x,y,xx,yy in rr) for row in range(3)],[5,5,3],'comptage des rangées réelles')
for k,out,nhalf in [('cours_paver',6,2),('moities_enonce',R('7.5'),0),('moities_corrige',R('7.5'),3)]:
 ps=polys(k);eq(area(ps[0][1])/R('.9')**2,out,'aire du polygone dessiné');green=[pts for c,pts in ps if c.startswith(f.G)];eq(len(green),nhalf,'moitiés coloriées en vert')
 for pts in green:eq(area(pts)/R('.9')**2,R(1,2),'chaque morceau vert est une vraie moitié')
for k,expected in [('cours_decouper',4),('decouper_enonce',6),('decouper_corrige',6)]:
 rr=rects(k);ps=polys(k);eq(area(ps[0][1])/R('.8')**2,expected,'surface recomposée');eq((rr[0][3]-rr[0][1])*(rr[0][4]-rr[0][2])/R('.8')**2,expected,'surface initiale')
 if k.endswith('corrige'):
  green=[r for r in rr if r[0].startswith(f.G)];eq(len(green),2,'même morceau avant et après');eq((green[0][3]-green[0][1])*(green[0][4]-green[0][2]),(green[1][3]-green[1][1])*(green[1][4]-green[1][2]),'aire conservée dans le déplacement')
eq(any('dashed' in opt and abs(x-1.6)<1e-6 for c,opt,x,y,xx,yy in lines('decouper_enonce')),True,'coupe repérée sans réponse')
for k,n,r,low,high in [('cours_encadrer',4,R('1.8'),4,16),('encadrer_corrige',6,R('2.5'),12,32)]:
 inside=[];touched=[];center=R(n,2)
 for x in range(n):
  for y in range(n):
   corners=[(R(a)-center)**2+(R(b)-center)**2 for a in [x,x+1] for b in [y,y+1]]
   if max(corners)<=r*r:inside.append((x,y))
   nearx=max(R(x)-center,center-R(x+1),0);neary=max(R(y)-center,center-R(y+1),0)
   if nearx**2+neary**2<r*r:touched.append((x,y))
 rr=rects(k);eq(len(inside),low,'carreaux entièrement intérieurs exacts');eq(len(touched),high,'recouvrement exact');eq(len(rr),high,'carreaux de recouvrement réellement dessinés');eq({(int(x/R('.75')),int(y/R('.75'))) for c,x,y,xx,yy in rr if c.startswith(f.G)},set(inside),'carreaux verts aux positions exactes');eq(bool(low<sp.pi*r*r<high),True,'aire théorique encadrée, formule absente du cours')
for k in ['comparer_enonce','comparer_corrige']:
 for j,expected in enumerate([36,100,70]):
  base=-j*4.2;ll=[l for l in lines(k) if abs(l[2]-2.5)<1e-6 and abs(l[3]-base)<1e-6 and '->' in l[1]];eq(len(ll),2,'deux côtés réels de chaque angle');a,b=ll;u=(a[4]-a[2],a[5]-a[3]);v=(b[4]-b[2],b[5]-b[3]);opening=math.degrees(math.atan2(abs(u[0]*v[1]-u[1]*v[0]),u[0]*v[0]+u[1]*v[1]));eq(abs(opening-expected)<1e-4,True,'ouverture réellement dessinée')
eq(36<70<100,True,'ordre des angles');eq([36<90,100>90,70<90],[True]*3,'classement aigu et obtus')
P=[sp.Point(*v) for v in f.PANEL];signs=[]
for j,p in enumerate(P):
 u=P[j-1]-p;v=P[(j+1)%4]-p;signs.append(sp.sign(u.dot(v)))
eq(signs,[0,1,-1,0],'angles du panneau exacts');eq([t for c,x,y,t in nodes('panneau_corrige') if c==f.G],['A et D : droits','B : aigu ; C : obtus'],'classements du panneau réellement écrits')
for k in ['choisir_enonce','choisir_corrige']:
 ps=polys(k);rr=rects(k);eq(area(ps[0][1])/R('.9')**2,R('4.5'),'aire de Q réellement dessinée');eq((rr[0][3]-rr[0][1])*(rr[0][4]-rr[0][2])/R('.9')**2,6,'aire de P réellement dessinée')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans résultat vert')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé complété en vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_325.txt','fiche_263.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre');eq(bool(re.search(r'\d+\s*°',t)),False,'aucune mesure angulaire en degrés')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/').replace(r'\ \mathrm{cm}^2','')
  for _ in range(4):z=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
  ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=15,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4467,4468,4470,4472,4473,4475,4480,4476,4479,4481],'dix exercices et progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'325':texts['cours_325.txt']}),('fiches',{'263':texts['fiche_263.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),40,'40 figures')
meta=json.loads((D/'sauvegardes/324_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/324_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_324 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 40 figures.')
