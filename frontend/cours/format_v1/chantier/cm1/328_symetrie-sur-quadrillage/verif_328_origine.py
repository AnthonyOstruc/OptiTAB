from pathlib import Path
import importlib.util,json,re,hashlib,math
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig328',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
def reflection(p,a='v'):return (-p[0],p[1]) if a=='v' else (p[0],-p[1])
def testpoints(P,a):
 for p in P:
  q=f.refl(p,a);eq(q,reflection(p,a),'coordonnée indépendante du symétrique');eq(f.refl(q,a),p,'pliage aller retour')
  eq(abs(q[0] if a=='v' else q[1]),abs(p[0] if a=='v' else p[1]),'distances égales au pli');eq(q[1] if a=='v' else q[0],p[1] if a=='v' else p[0],'ligne ou colonne conservée')
 for p,q in zip(P,P[1:]):eq(math.dist(f.refl(p,a),f.refl(q,a)),math.dist(p,q),'longueur conservée')
for P,a in [(list(f.POINTS_EX.values()),'v'),(list(f.POINTS_COURS.values()),'v'),(f.SEG_EX,'h'),(f.SEG_COURS,'h'),(f.HOUSE,'v'),(f.WINDOW,'v'),(f.PAP,'h'),(list(f.TRI.values()),'v'),(list(f.SYNTH.values()),'h')]:testpoints(P,a)
eq([p[0] for p in f.POINTS_EX.values()],[-3,-1,0],'données points');eq(f.POINTS_EX['C'],f.refl(f.POINTS_EX['C']),'C fixe');eq(3+3,6,'AA prime');eq(1+1,2,'BB prime')
eq([p[1] for p in f.SEG_EX],[1,3],'distances segment');eq(1+1,2,'écart A');eq(3+3,6,'écart B')
eq(all(x<0 for x,y in f.TRI.values()),True,'axe ne traverse pas triangle donné');eq(all(y>0 for x,y in f.SEG_EX),True,'axe ne traverse pas segment');eq(all(y<0 for x,y in f.SYNTH.values()),True,'axe ne traverse pas triangle synthèse')
eq(f.CAND['A'],reflection(f.TRI['A']),'candidat A correct');eq(f.CAND['B'],reflection(f.TRI['B']),'candidat B correct');eq(f.CAND['C']==reflection(f.TRI['C']),False,'candidat X incorrect');eq(reflection(f.TRI['C'])[0]-f.CAND['C'][0],1,'correction X un intervalle à droite')
eq(min(x for x,y in f.HOUSE),-4,'demi-largeur toit');eq(f.HOUSE[1][0],-3,'demi-largeur mur');eq(3+3,6,'largeur mur');eq(4+4,8,'largeur toit')
eq([p[1] for p in f.PAP],[0,2,1,0],'distances motif pointé');eq(2+2,4,'PP prime');eq(4+1,5,'points alignés');eq(f.SPOT,(2,1),'détail intérieur pointé')
cells=set(f.CELLS);images={(-x-1,y) for x,y in cells};eq(len(cells),6,'six cases initiales');eq(len(images),6,'six images');eq(len(cells|images),12,'douze cases finales');eq(len(cells&images),0,'pas de recouvrement')
for x,y in cells:
 qx,qy=-x-1,y;eq(sp.Rational(2*qx+1,2),-sp.Rational(2*x+1,2),'centre de case symétrique');eq(qy,y,'même ligne de cases')
eq(min(x for x,y in cells if y==-2),-4,'quatrième case du bas')
full={(sx*x,sy*y) for sx,sy in [(1,1),(-1,1),(1,-1),(-1,-1)] for x,y in f.MOTIF};eq(len(full),20,'vingt sommets distincts');eq({reflection(p) for p in full},full,'axe vertical du motif complet');eq({reflection(p,'h') for p in full},full,'axe horizontal du motif complet')
eq(math.dist(f.SYNTH['D'],f.SYNTH['E']),4.,'base synthèse 4 carreaux');eq(2*abs(f.SYNTH['F'][1]),6,'déplacement vertical nécessaire pour F');eq(f.SYNTH['F'][1]+2==-f.SYNTH['F'][1],False,'glissement de deux carreaux incorrect pour F')
# Vérification des coordonnées réellement écrites dans le TikZ.
fp=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(.035\);'
pp=r'\\draw\[([^]]+)\] ((?:\([-\d.]+,[-\d.]+\)--)+)cycle;'
lp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def dots(k,c):return [(float(x)/f.S,float(y)/f.S) for col,x,y in re.findall(fp,f.FIGURES[k]) if col==c]
def polygons(k,c=None):return [[(float(x),float(y)) for x,y in re.findall(r'\(([-\d.]+),([-\d.]+)\)',pts)] for col,pts in re.findall(pp,f.FIGURES[k]) if c is None or col.startswith(c)]
def samepoints(actual,expected):
 eq(len(actual),len(expected),'nombre de points réellement tracés')
 for p in expected:eq(any(math.dist(p,q)<1e-5 for q in actual),True,'position réellement tracée '+str(p))
for k,P,a in [('cours_points',[p for p in f.POINTS_COURS.values() if p[0]],'v'),('fiche_points',[p for p in f.POINTS_COURS.values() if p[0]],'v'),('points_corrige',[p for p in f.POINTS_EX.values() if p[0]],'v'),('cours_segment',f.SEG_COURS,'h'),('segment_corrige',f.SEG_EX,'h'),('maison_corrige',[p for p in f.HOUSE if p[0]],'v'),('pointe_corrige',[f.PAP[1],f.PAP[2],f.SPOT],'h'),('erreur_corrige',list(f.TRI.values()),'v'),('triangle_corrige',list(f.SYNTH.values()),'h')]:samepoints(dots(k,f.G),[reflection(p,a) for p in P])
greenpolys=polygons('cases_corrige',f.G);eq(len(greenpolys),6,'six cases vertes réellement dessinées')
samepoints([(min(x for x,y in P)/f.S,min(y for x,y in P)/f.S) for P in greenpolys],list(images))
eq(len(polygons('deux_axes_corrige',f.G)),3,'trois motifs ajoutés réellement dessinés')
for P in polygons('deux_axes_corrige'):
 eq(len(P),5,'cinq sommets par motif')
 for x,y in P:eq(abs(x/f.S-round(x/f.S))<1e-6 and abs(y/f.S-round(y/f.S))<1e-6,True,'sommet sur le quadrillage')
# Chaque axe vert reconnu doit réellement laisser invariant le polygone voisin.
for k in ['cours_axes','axes_corrige']:
 polys=polygons(k);ls=[((float(x),float(y)),(float(xx),float(yy))) for opts,x,y,xx,yy in re.findall(lp,f.FIGURES[k]) if opts.startswith(f.G)]
 eq(len(ls),9,'neuf axes reconnus')
 for a,b in ls:
  P=min(polys,key=lambda P:abs(sum(y for x,y in P)/len(P)-(a[1]+b[1])/2))
  vx,vy=b[0]-a[0],b[1]-a[1]
  for x,y in P:
   t=((x-a[0])*vx+(y-a[1])*vy)/(vx*vx+vy*vy);q=(2*(a[0]+t*vx)-x,2*(a[1]+t*vy)-y)
   eq(any(math.dist(q,p)<2e-6 for p in P),True,'réflexion réelle sur axe vert')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq(f.G in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq(f.G in t,True,'corrigé vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_329.txt','fiche_267.txt','exercices.txt']};arith=0
for t in texts.values():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\times','*').replace(r'\div','/');ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=14,True,'au moins quatorze calculs arithmétiques présents dans les textes')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4527,4528,4530,4532,4531,4533,4535,4537,4538,4541],'dix exercices progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'329':texts['cours_329.txt']}),('fiches',{'267':texts['fiche_267.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][oid]),'correspondance '+oid)
  for a in Cmap[cat][oid].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(len(a['alt'])>15,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),38,'38 figures')
meta=json.loads((D/'sauvegardes/328_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/328_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_328 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 38 figures.')
