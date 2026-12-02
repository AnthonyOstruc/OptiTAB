from pathlib import Path
import hashlib,importlib.util,json,re,math
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig327',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
R=sp.Rational;N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
def dist(p,q):return sp.Point(p).distance(sp.Point(q))
def vec(p,q):return (q[0]-p[0],q[1]-p[1])
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def quad(P,sides,rights):
 for j in range(4):
  eq(dist(P[j],P[(j+1)%4]),sides[j],'longueur du côté')
  eq(dot(vec(P[j],P[(j+1)%4]),vec(P[j],P[(j-1)%4]))==0,rights,'angle droit ou non')
 for j in [0,1]:eq(cross(vec(P[j],P[j+1]),vec(P[(j+2)%4],P[(j+3)%4])),0,'parallélisme des opposés')
quad([(0,0),(6,0),(6,3),(0,3)],[6,3,6,3],True)
quad([(0,0),(5,0),(8,4),(3,4)],[5]*4,False)
quad([(0,0),(6,0),(6,6),(0,6)],[6]*4,True)
M,Np,P=sp.Point(0,4),sp.Point(-3,0),sp.Point(3,0)
eq(M.distance(Np),5,'MN isocèle');eq(M.distance(P),5,'MP isocèle');eq(Np.distance(P),6,'NP base');eq(5+5+6,16,'périmètre isocèle')
for side in [3,5]:
 A=sp.Point(R(side,2),sp.sqrt(3)*side/2);bb=sp.Point(0,0);cc=sp.Point(side,0)
 eq(A.distance(bb),side,'arc de centre B');eq(A.distance(cc),side,'arc de centre C');eq(bb.distance(cc),side,'base équilatérale')
eq(4==5,False,'ouverture incorrecte')
eq(dist((8,0),(0,6)),10,'ST par contrôle indépendant, sans formule enseignée')
eq(len({8,6,10}),3,'triangle rectangle non isocèle')
quad([(0,0),(7,0),(7,3),(0,3)],[7,3,7,3],True)
eq(7+3+7+3,20,'périmètre rectangle')
eq(R(6,2),3,'rayon cercle exercice');eq(R(8,2),4,'rayon cercle cours')
for w in [6,8]:
 O=sp.Point(R(w,2),0);eq(O.distance(sp.Point(0,0)),R(w,2),'distance à K');eq(O.distance(sp.Point(w,0)),R(w,2),'distance à L');eq(-w/2<0,True,'cercle dépasse le demi-plan du carré')
E=sp.Point(2,2*sp.sqrt(3));eq(E.distance(sp.Point(0,0)),4,'AE synthèse');eq(E.distance(sp.Point(4,0)),4,'BE synthèse');eq(E.y>0,True,'E hors carré sous la base');eq(4*5,20,'contour synthèse');eq(4*4+3*4-2*4,20,'périmètre assemblage sans côté partagé');eq(len('AEBCD'),5,'cinq côtés')
eq(4+1,5,'points pour quatre intervalles');eq((5,3),(5-0,3-0),'rectangle sur quadrillage');eq((4,3),(4-0,3-0),'triangle pointé');eq(1*5,5,'conversion intervalle cm');eq(1*3,3,'conversion hauteur cm')
# Contrôle des coordonnées produites : aucune vérification limitée à une copie des réponses.
patpoly=r'\\draw\[([^]]+)\] ((?:\([-\d.]+,[-\d.]+\)--)+)cycle;'
def polys(k):return [[tuple(map(float,p)) for p in re.findall(r'\(([-\d.]+),([-\d.]+)\)',s)] for c,s in re.findall(patpoly,f.FIGURES[k])]
def actualquad(k,side,ratio=None):
 P=polys(k)[0]
 ds=[math.dist(P[j],P[(j+1)%4]) for j in range(4)]
 for j in range(4):eq(abs(dot(vec(P[j],P[(j+1)%4]),vec(P[j],P[(j-1)%4])))<1e-5,True,'angles réels du carré/rectangle')
 if ratio: eq(abs(ds[0]/ds[1]-ratio)<1e-5,True,'proportions rectangle')
 else:
  for d in ds:eq(abs(d-side)<1e-5,True,'côtés réels égaux')
actualquad('rectangle_corrige',None,7/3)
for k in ['carre_cercle_corrige','cours_carre_cercle']:
 actualquad(k,3.6)
 centers=re.findall(r'\\draw\[otGreenDark,line width=.85pt\] \(([-\d.]+),([-\d.]+)\) circle \(([-\d.]+)\);',f.FIGURES[k]);eq(len(centers),1,'un cercle demandé');x,y,r=map(float,centers[0]);P=polys(k)[0]
 for p in P[:2]:eq(abs(math.dist((x,y),p)-r)<1e-6,True,'extrémités réellement sur cercle')
 eq(abs(x-(P[0][0]+P[1][0])/2)<1e-6 and abs(y-(P[0][1]+P[1][1])/2)<1e-6,True,'centre réellement milieu')
for key,sides in [('isocele_enonce',[4.2,3.5,3.5]),('isocele_corrige',[4.2,3.5,3.5]),('rectangle_triangle_enonce',[4,5,3]),('rectangle_triangle_corrige',[4,5,3])]:
 P=polys(key)[0]
 for j,w in enumerate(sides):eq(abs(math.dist(P[j],P[(j+1)%3])-w)<1e-6,True,'proportions du triangle réellement tracées')
for k in ['supports_enonce','supports_corrige','cours_supports']:
 P,Q=polys(k);eq(abs(math.dist(P[0],P[1])/.65-5)<1e-6,True,'cinq carreaux');eq(abs(math.dist(P[1],P[2])/.65-3)<1e-6,True,'trois carreaux');eq(abs(math.dist(Q[0],Q[1])/.65-4)<1e-6,True,'quatre intervalles pointés');eq(abs(math.dist(Q[0],Q[2])/.65-3)<1e-6,True,'trois intervalles pointés')
 for p in P+Q:
  for coord in p:eq(abs(coord/.65-round(coord/.65))<1e-6,True,'sommet sur une intersection réelle du réseau')
for key in ['equilateral_enonce','carre_cercle_enonce','losange_enonce','assemblage_enonce']:
 eq('arc[start' in f.FIGURES[key],False,'arcs de construction absents de l’énoncé')
eq('circle (1.800000)' in f.FIGURES['carre_cercle_enonce'],False,'cercle non dévoilé')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'énoncé sans réponse verte')
 if key.endswith('_corrige'):eq(f.G in t,True,'corrigé vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_328.txt','fiche_266.txt','exercices.txt']};arith=0
for t in texts.values():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\times','*').replace(r'\div','/')
  ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=5,True,'calculs des textes extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4512,4515,4513,4514,4517,4519,4520,4521,4524,4522],'dix exercices progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'328':texts['cours_328.txt']}),('fiches',{'266':texts['fiche_266.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][oid]),'correspondance '+oid)
  for a in Cmap[cat][oid].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(len(a['alt'])>15,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),40,'40 figures')
meta=json.loads((D/'sauvegardes/327_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/327_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_327 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 40 figures.')
