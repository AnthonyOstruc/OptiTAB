from pathlib import Path
import hashlib,importlib.util,json,re,math
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig326',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
R=sp.Rational;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
np=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
lp=r'\\draw\[([^,]+),line width=.85pt([^]]*)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
fp=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(.04\);'
cp=r'\\draw\[([^]]+),line width=.9pt\] \(([-\d.]+),([-\d.]+)\) circle \(([-\d.]+)\);'
pp=r'\\draw\[([^]]+)\] ((?:\([-\d.]+,[-\d.]+\)--)+)cycle;'
def nodes(k):return [(c,float(x),float(y),t) for c,x,y,t in re.findall(np,f.FIGURES[k])]
def lines(k):return [(c,opt,*map(float,[x,y,xx,yy])) for c,opt,x,y,xx,yy in re.findall(lp,f.FIGURES[k])]
def dots(k):return [(c,*map(float,[x,y])) for c,x,y in re.findall(fp,f.FIGURES[k])]
def circles(k):return [(c,*map(float,[x,y,r])) for c,x,y,r in re.findall(cp,f.FIGURES[k])]
def polys(k):return [(c,[(R(x),R(y)) for x,y in re.findall(r'\(([-\d.]+),([-\d.]+)\)',pts)]) for c,pts in re.findall(pp,f.FIGURES[k])]
eq(R(64,2),32,'milieu en millimètres');eq(R(32,10),R('3.2'),'conversion milieu');eq(R(8,2),4,'milieu cours');eq(R('2.5')*2,5,'diamètre exercice');eq(R(76,2),38,'rayon en millimètres');eq(R(38,10),R('3.8'),'rayon en cm');eq(2*2,4,'diamètre cours');eq(R(10,2),5,'rayon cours');eq(R(6,2),3,'rayon synthèse');eq(R(5,2),R('2.5'),'rayon programme cours');eq(3*2,6,'diamètre synthèse')
A,B,P=sp.Point(0,0),sp.Point(R('6.4'),0),sp.Point(R('3.2'),R('2.4'))
eq(A.distance(P),4,'distance AP donnée');eq(B.distance(P),4,'distance BP donnée');eq(sp.Segment(A,B).contains(P),False,'P n’est pas le milieu')
for bb in [sp.Point(8,0),sp.Point(8,2),sp.Point(3,7)]:
 mid=sp.Segment(A,bb).midpoint;eq(A.distance(mid),bb.distance(mid),'simulation exacte du déplacement de B');eq(sp.Segment(A,bb).contains(mid),True,'milieu reste sur le segment')
for k,scale,want in [('cours_milieu',R('.7'),4),('milieu_corrige',R('.8'),R('3.2'))]:
 md=[(x,y) for c,x,y in dots(k) if c==f.G];eq(len(md),1,'milieu unique réellement ajouté');eq(abs(md[0][0]/float(scale)-float(want))<1e-6,True,'position réelle du milieu');eq(md[0][1],0.,'milieu réellement sur le segment')
eq(any(c==f.G for c,x,y in dots('milieu_enonce')),False,'milieu absent de l’énoncé')
def vec(l):return l[4]-l[2],l[5]-l[3]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def incident(l,p):return abs(cross(vec(l),(p[0]-l[2],p[1]-l[3])))<1e-5
for k,points in [('cours_perpendiculaire',[(1.6,2.7)]),('perpendiculaires_corrige',[(2,2.5),(0,0)])]:
 full=[l for l in lines(k) if '<->' in l[1]];base=[l for l in full if l[0]==f.B];green=[l for l in full if l[0]==f.G];eq(len(base),1,'droite initiale unique');eq(len(green),len(points),'nombre de perpendiculaires construites')
 for l,p in zip(green,points):eq(abs(dot(vec(l),vec(base[0])))<1e-5,True,'perpendicularité réelle');eq(incident(l,p),True,'passage réel par le point demandé')
for k,P in [('cours_parallele',(1.7,2.8)),('parallele_corrige',(2,2.5))]:
 full=[l for l in lines(k) if '<->' in l[1]];base=[l for l in full if l[0]==f.B][0];aux=[l for l in full if l[0]==f.G and 'dashed' in l[1]][0];out=[l for l in full if l[0]==f.G and 'dashed' not in l[1]][0]
 eq(abs(dot(vec(base),vec(aux)))<1e-5,True,'auxiliaire perpendiculaire à la donnée');eq(abs(dot(vec(out),vec(aux)))<1e-5,True,'construction perpendiculaire à auxiliaire');eq(abs(cross(vec(base),vec(out)))<1e-5,True,'parallélisme réel');eq(incident(out,P),True,'parallèle passant par P')
for k,r in [('cours_cercle',1.6),('fiche_cercle',1.6),('cercle_enonce',2),('cercle_corrige',2)]:
 cc=circles(k);eq(len(cc),1,'cercle unique');eq(cc[0][1:],(0.,0.,r),'centre et rayon réellement dessinés');ds=dots(k);eq(len(ds),6,'centre et cinq points nommés')
 for c,x,y in ds[1:]:eq(abs(math.hypot(x,y)-r)<1e-6,True,'point réellement sur le cercle')
 # Une seule corde est horizontale et hors du centre.
 chords=[l for l in lines(k) if abs(l[3]-l[5])<1e-6 and abs(l[3])>.1];eq(len(chords),1,'corde distincte du diamètre');eq(chords[0][3]>0,True,'corde du haut')
for k in ['disque_enonce','disque_corrige']:
 ds=dots(k);eq(len(ds),4,'quatre points de la zone');distances=[math.hypot(x,y)/.62 for c,x,y in ds]
 for a,b in zip(distances,[0,2.5,3,4]):eq(abs(a-b)<1e-6,True,'distance donnée réellement respectée')
 if k.endswith('enonce'):eq(len(circles(k)),0,'zone non dévoilée')
 else:eq(circles(k)[0][3],1.86,'rayon réel du disque');eq('fill=otGreenDark!8' in f.FIGURES[k],True,'intérieur colorié')
C,Dp=sp.Point(2,sp.sqrt(5)),sp.Point(2,-sp.sqrt(5));AA,BB=sp.Point(0,0),sp.Point(4,0)
for p in [C,Dp]:eq(p.distance(AA),3,'intersection exacte cercle A');eq(p.distance(BB),3,'intersection exacte cercle B')
eq(R('2.5')==3,False,'E ne peut être commun')
cc=circles('croises_corrige');eq([r for c,x,y,r in cc],[1.95,1.95],'rayons effectivement tracés');eq([x for c,x,y,r in cc],[0.,2.6],'distance entre centres dessinés')
for c,x,y in dots('croises_corrige')[:2]:
 eq(abs(math.hypot(x,y)/.65-3)<1e-6,True,'intersection dessinée à distance 3 de A');eq(abs(math.hypot(x-2.6,y)/.65-3)<1e-6,True,'intersection dessinée à distance 3 de B')
eq(len(circles('croises_enonce')),0,'deux cercles à construire non dévoilés')
for k,scale,length,height in [('cours_programme',R('.55'),5,3),('programme_corrige',R('.55'),6,4)]:
 pts=polys(k)[0][1];eq(pts,[(0,0),(length*scale,0),(length*scale,height*scale),(0,height*scale)],'rectangle construit aux bonnes proportions');cs=circles(k);eq(len(cs),1,'cercle du programme');eq(abs(cs[0][3]/float(scale)-length/2)<1e-6,True,'ouverture égale à la moitié de AB');md=[(x,y) for c,x,y in dots(k) if c==f.G];eq(len(md),1,'milieu du programme');eq(abs(md[0][0]-cs[0][3])<1e-6 and md[0][1]==0,True,'M sur AB et sur le cercle')
eq(len(circles('programme_enonce')),0,'programme non terminé dans l’énoncé')
eq(sp.Line(sp.Point(0,0),sp.Point(3,0)).intersection(sp.Line(sp.Point(0,R(1,2)),sp.Point(4,R(3,2)))),[sp.Point(-2,0)],'intersection hors cadre');eq(-2<0,True,'S hors du cadre commençant à zéro')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé complété en vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_327.txt','fiche_265.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
  ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=8,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4497,4498,4501,4499,4502,4503,4506,4508,4500,4507],'dix exercices et progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'327':texts['cours_327.txt']}),('fiches',{'265':texts['fiche_265.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][id]),'correspondance '+id)
  for a in Cmap[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),41,'41 figures')
meta=json.loads((D/'sauvegardes/326_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/326_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_326 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 41 figures.')
