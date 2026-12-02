from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig338',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_339.txt','fiche_277.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace(r'\times','*'))
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
def nodes(key):return [(c,int(size),float(x),float(y),v) for c,size,x,y,v in re.findall(np,f.FIGURES[key])]
cases={
 'cours_ajout_neuf':(1326,20,-1,1345),'fiche_retrait':(1506,-30,1,1477),
 'ex4653_corrige':(37,20,-2,55),'ex4654_corrige':(1475,10,-2,1483),
 'ex4655_corrige':(2368,10,-1,2377),'ex4656_corrige':(1504,-10,1,1495),
 'ex4657_corrige':(4100,-40,1,4061),'ex4658_corrige':(2871,30,-1,2900),
 'ex4658_retrait':(6400,-30,1,6371),'ex4659_corrige':(3487,40,-2,3525),
 'ex4660_corrige':(2604,-20,1,2585),'ex4661_corrige':(1450,-30,1,1421)}
for key,(a,d,c,result) in cases.items():
 eq(a+d+c,result,'calcul de compensation');eq(0<=a<=10000 and 0<=a+d<=10000 and 0<=result<=10000,True,'champ CE2 et étapes')
 eq(d*c<0,True,'correction dans le sens opposé')
 ns=nodes(key)
 for j,(y,v) in enumerate(zip([5.8,3.2,.6],[a,a+d,result])):
  matched=[(col,size) for col,size,x,yy,t in ns if x==2 and yy==y and t==f.fmt(v)]
  eq(matched,[(f.B if j==0 else f.G,18)],'valeurs réellement dessinées en vert')
 for y,v in [(4.9,d),(2.3,c)]:eq([(col,size,t) for col,size,x,yy,t in ns if x==3.15 and abs(y-yy)<1e-6],[(f.G,16,f.sign(v))],'actions dessinées')
for oid in range(4653,4662):
 key=f'ex{oid}_enonce';ns=nodes(key)
 eq(any(c==f.G for c,size,x,y,v in ns),False,'énoncé sans réponse verte')
 if oid not in [4653,4659,4660]:
  eq([(x,y) for c,size,x,y,v in ns if v=='?' and y in [3.2,.6]],[(2.,3.2),(2.,.6)],'résultats à produire')
 if oid in [4654,4655,4656,4657]:eq(sum(v=='?' for c,size,x,y,v in ns),4,'détours et réponses à choisir')
eq([(y,v) for c,size,x,y,v in nodes('ex4661_enonce') if x==3.15],[(4.9,'$-$30'),(2.3,'$-$1')],'proposition erronée non corrigée dans l’énoncé')
for key,a,d,c in [('cours_ajout_huit',248,30,-2),('cours_retrait',1506,-30,1)]:
 vals=[a,a+d,a+d+c];lo=min(vals);hi=max(vals);ns=nodes(key)
 for j,v in enumerate(vals):
  pts=[(col,x) for col,size,x,y,t in ns if t==f.fmt(v)]
  eq(len(pts),1,'une étiquette par point');eq(abs(pts[0][1]-9*(v-lo)/(hi-lo))<1e-6,True,'position proportionnelle réelle');eq(pts[0][0],f.B if j==0 else f.G,'calculs verts')
 # La petite correction et le grand saut n’ont pas la même longueur.
 eq(abs(d)>abs(c),True,'petite correction')
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def rs(key):return [(col.split(',')[0],*map(float,[x,y,a,b])) for col,x,y,a,b in re.findall(rp,f.FIGURES[key])]
for key,wanted,corr,retrait in [('cours_jetons',18,True,False),('ex4653_enonce',18,False,False),('ex4653_jetons',18,True,False),('ex4660_enonce',19,False,True),('ex4660_feuille',19,True,True)]:
 rects=rs(key);eq(len(rects),20,'vingt objets matérialisés')
 eq(sum(col==f.G for col,x,y,a,b in rects),20-wanted if corr else 0,'surplus vert')
 eq(len(re.findall(r'\\draw\[',f.FIGURES[key])),20+2*((wanted if retrait else 20-wanted) if corr else 0),'objets barrés correctement')
 for col,x,y,a,b in rects:eq(abs(a-x-.42)<1e-6 and abs(b-y-.42)<1e-6,True,'cases égales')
 for i,r in enumerate(rects):
  for rr in rects[i+1:]:
   if r[2]==rr[2]:eq(abs(r[1]-rr[1])>=.59,True,'objets espacés')
for key,corr in [('ex4659_enonce',False),('ex4659_livres',True)]:
 rects=rs(key);eq(len(rects),2,'stock et livraison')
 eq(abs(rects[0][3]/6-3487/3525)<1e-6,True,'proportion stock')
 eq(abs((rects[1][3]-rects[1][1])/6-38/3525)<1e-6,True,'proportion livraison')
 eq('Total : 3 525' in f.FIGURES[key],corr,'total révélé seulement dans la correction')
 # Le repère de 38 pointe réellement dans la petite partie.
 pos=(6*3487/3525+6)/2
 eq(rf'({pos:.6f},0.900000)--({pos:.6f},1.400000)' in f.FIGURES[key],True,'repère de livraison correctement situé')
families={8:(10,-2),18:(20,-2),28:(30,-2),38:(40,-2),9:(10,-1),19:(20,-1),29:(30,-1),39:(40,-1)}
for add,(d,c) in families.items():eq(d+c,add,'huit ajouts officiels')
for sub in [9,19,29,39]:eq(-(sub+1)+1,-sub,'quatre retraits officiels')
for a,d,c,result in [(1475,10,-2,1483),(3206,30,-2,3234),(4582,40,-2,4620),(2368,10,-1,2377),(5407,20,-1,5426),(2478,30,-1,2507),(6291,40,-1,6330),(9960,40,-1,9999),(1504,-10,1,1495),(3207,-20,1,3188),(6432,-30,1,6403),(4001,-40,1,3962),(2798,20,-2,2816)]:
 eq(a+d+c,result,'réponses indépendantes des séries');eq(0<=a+d<=10000,True,'étape dans le champ CE2')
for value,expected in [(37+19,56),(3236+2,3238),(3238-3234,4),(3400+20,3420),(2871+29,2900),(6400-29,6371),(3487+30+8,3525),(2604-20,2584),(1450-30-1,1419),(1421-1419,2),(1421+29,1450)]:eq(value,expected,'autres réponses indépendantes')
arith=0
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])((?:\d+\s*[+*×−-]\s*)+\d+)\s*=\s*(\d+(?:\s*[+*×−-]\s*\d+)*)',plain(t)):
  a=a.replace('×','*').replace('−','-');b=b.replace('×','*').replace('−','-');eq(sp.sympify(a),sp.sympify(b),'calcul extrait '+a+'='+b);arith+=1
eq(arith>=80,True,'calculs des phrases et formules extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4653,4662)),'neuf identifiants progressifs')
for h in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+h+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubriques importables')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'format')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'339':texts['cours_339.txt']}),('fiches',{'277':texts['fiche_277.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat].get(oid,{})),'correspondance '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(15<len(v['alt'])<=255,True,'alternative')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'énoncé sans correction')
 if key.endswith('_corrige'):eq(f.G in t,True,'correction verte')
eq(len(f.FIGURES)-len(f.NOUVELLES),38,'38 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/338_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_338 : {N} contrôles réussis, {arith} calculs extraits ; 9 exercices, 36 questions et 38 figures.')
