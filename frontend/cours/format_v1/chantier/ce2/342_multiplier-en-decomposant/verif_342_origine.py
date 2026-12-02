from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig342',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_343.txt','fiche_281.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace(r'\times','*').replace('×','*'))
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
def nodes(key):return [(c,int(size),float(x),float(y),v) for c,size,x,y,v in re.findall(np,f.FIGURES[key])]
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
lp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def rects(key):return [(c.split(',')[0],*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES[key])]
def lines(key):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(lp,f.FIGURES[key])]
cases={
 'cours_24_6':(24,6,20,4,120,24,144),'cours_unites':(21,4,20,1,80,4,84),'cours_choix':(28,5,20,8,100,40,140),'fiche_24_6':(24,6,20,4,120,24,144),
 'ex4689_corrige':(34,7,30,4,210,28,238),'ex4690_corrige':(23,5,20,3,100,15,115),'ex4691_corrige':(36,7,30,6,210,42,252),'ex4692_corrige':(53,6,50,3,300,18,318),'ex4693_corrige':(89,4,80,9,320,36,356),'ex4694_corrige':(27,5,20,7,100,35,135),'ex4695_corrige':(38,7,30,8,210,56,266),'ex4696_corrige':(47,8,40,7,320,56,376),'ex4697_corrige':(32,4,30,2,120,8,128),'ex4691_soixante_quinze':(75,8,70,5,560,40,600)}
for key,(a,b,t,u,p,q,result) in cases.items():
 eq(11<=a<=99 and 1<=b<10,True,'champ des facteurs de la procédure CE2');eq(t+u,a,'décomposition exacte');eq(t*b,p,'premier produit');eq(u*b,q,'second produit');eq(p+q,result,'somme des produits');eq(a*b,result,'produit entier indépendant')
 rs=rects(key);eq(len(rs),2,'deux parties du rectangle')
 first,second=rs;eq(first[1:3],(0.,0.),'origine du rectangle');eq(second[1],first[3],'parties contiguës');eq(second[3],8.,'largeur totale');eq(first[4],2.4,'hauteur première partie');eq(second[4],2.4,'hauteur seconde partie')
 eq(abs(first[3]/8-t/a)<1e-6,True,'largeur proportionnelle à la première quantité');eq(abs((8-second[1])/8-u/a)<1e-6,True,'largeur proportionnelle à la seconde quantité')
 cell_area=8*2.4/(a*b)
 eq(abs(first[3]*first[4]/cell_area-p)<.001,True,'quantité représentée par la première partie');eq(abs((second[3]-second[1])*second[4]/cell_area-q)<.001,True,'quantité de la seconde partie')
 eq(first[0],f.G,'première partie verte');eq(second[0],f.G,'seconde partie verte')
 rows=[r for r in lines(key) if r[1]==0 and r[3]==8 and 0<r[2]<2.4 and r[2]==r[4]]
 eq(len(rows),b-1,'rangées effectivement tracées')
 for j,row in enumerate(rows,1):eq(abs(row[2]-2.4*j/b)<1e-6,True,'rangées également espacées')
 ns=nodes(key)
 eq([(c,v) for c,size,x,y,v in ns if x==-.65 and y==1.2],[(f.B,str(b))],'nombre de rangées donné')
 labels=sorted([(x,c,v) for c,size,x,y,v in ns if y==3.25],key=lambda z:z[0]);eq([v for x,c,v in labels],[str(t),str(u)],'parties du facteur dessinées')
 values=sorted([(x,c,size,v) for c,size,x,y,v in ns if y==-.95],key=lambda z:z[0]);eq([v for x,c,size,v in values],[str(p),str(q)],'produits effectivement dessinés')
 for x,c,size,v in values:eq(c,f.G,'produit vert');eq(size,20,'produit lisible')
 eq([(c,v) for c,size,x,y,v in ns if x==4 and y==-2.15],[(f.G,f'{p} + {q} = {result}')],'somme effectivement dessinée')
for oid,(a,b) in f.DATA.items():
 key=f'ex{oid}_enonce';ns=nodes(key)
 eq(any(c==f.G for c,size,x,y,v in ns),False,'aucune réponse verte dans l’énoncé');eq(any(v==str(a*b) for c,size,x,y,v in ns),False,'produit entier non révélé')
 eq([(c,v) for c,size,x,y,v in ns if x==4 and y==-2.15],[(f.B,'Total : ?')],'total à chercher')
 eq(sum(v=='?' for c,size,x,y,v in ns if y==-.95),0 if oid==4691 else 2,'produits à chercher ou données explicites')
 if oid==4691:eq([v for c,size,x,y,v in ns if y==-.95],['210','42'],'produits intermédiaires donnés comme données')
 if oid==4692:eq([v for c,size,x,y,v in ns if y==3.25],['50','?'],'petite partie de 53 non révélée')
eq([(c,v) for c,size,x,y,v in nodes('ex4692_corrige') if y==3.25],[ (f.B,'50'),(f.G,'3')],'petite partie complétée en vert')
dp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(\.090000\);'
ds=[(c.split(',')[0],float(x),float(y)) for c,x,y in re.findall(dp,f.FIGURES['cours_jetons'])]
eq(len(ds),36,'trente-six jetons concrets');eq(sum(c==f.G for c,x,y in ds),6,'six jetons de la seconde partie');eq(sum(c==f.B for c,x,y in ds),30,'trente jetons de la première partie');eq(len({x for c,x,y in ds}),12,'douze colonnes réelles')
for x in {x for c,x,y in ds}:eq(sum(xx==x for c,xx,y in ds),3,'trois jetons par colonne')
for i,(c,x,y) in enumerate(ds):
 for cc,xx,yy in ds[i+1:]:eq((x-xx)**2+(y-yy)**2>.09,True,'jetons séparés')
eq(sum(x<3.325 for c,x,y in ds),30,'la coupure passe après dix colonnes');eq(sum(x>3.325 for c,x,y in ds),6,'deux colonnes après la coupure')
# Résultats non portés par la figure principale de chaque exercice.
for a,b,t,u,answer in [(42,3,40,2,126),(61,4,60,1,244),(99,9,90,9,891),(48,6,40,8,288),(75,8,70,5,600),(97,3,90,7,291),(50,6,50,0,300),(27,5,20,7,135),(38,8,30,8,304),(12,4,10,2,48)]:eq(a,t+u,'décomposition annexe');eq(t*b+u*b,answer,'produits annexes réunis');eq(a*b,answer,'produit annexe indépendant')
for value,answer in [(244-4,240),(40+49,89),(9*8,72),(27*0,0),(27*1,27),(266+38,304),(240+64,304),(400-376,24),(376+24,400),(30*4+2,122),(20*4+12*4,128),(40+8,48),(80+48,128),(24*0,0),(24*1,24),(6*24,144)]:eq(value,answer,'réponse indépendante')
eq(30*4+2==32*4,False,'erreur de Noé');eq(20*4+1==21*4,False,'erreur du cours');eq(120<144<180,True,'encadrement du produit du cours')
eq(53*6,50*6+3*6,'égalité à trou complétée');eq(6*53,6*50+6*3,'facteur à deux chiffres placé à droite');eq(32*4,(20+12)*4,'autre décomposition correcte')
# Les expressions avec parenthèses et les égalités à trou sont lues comme des expressions entières.
arith=0
atom=r'(?:\d+|…|\([0-9\s+*−…-]+\))';expr=atom+r'(?:\s*[+*−-]\s*'+atom+r')*'
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])('+expr+r')\s*=\s*('+expr+r')',plain(t)):
  if '…' in a+b:continue
  a=a.replace('−','-');b=b.replace('−','-');av=sp.sympify(a);bv=sp.sympify(b);eq(av,bv,'égalité extraite '+a+'='+b);eq(0<=av<=10000,True,'champ CE2');arith+=1
eq(arith>=100,True,'égalités des phrases et parenthèses extraites')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4689,4698)),'neuf identifiants progressifs')
for h in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+h+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubriques importables')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'format')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'343':texts['cours_343.txt']}),('fiches',{'281':texts['fiche_281.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat].get(oid,{})),'correspondance '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(15<len(v['alt'])<=255,True,'alternative')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'énoncé sans correction verte')
 if key.endswith('_corrige'):eq(f.G in t,True,'correction verte')
eq(len(f.FIGURES)-len(f.NOUVELLES),46,'46 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/342_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_342 : {N} contrôles réussis, {arith} égalités extraites ; 9 exercices, 36 questions, 46 figures ; deux parties et tous les produits vérifiés.')
