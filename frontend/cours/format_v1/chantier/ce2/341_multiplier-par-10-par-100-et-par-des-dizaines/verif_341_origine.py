from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig341',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_342.txt','fiche_280.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace(r'\times','*').replace('×','*'))
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
def nodes(key):return [(c,int(size),float(x),float(y),v) for c,size,x,y,v in re.findall(np,f.FIGURES[key])]
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
lp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def rects(key):return [(c.split(',')[0],*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES[key])]
def lines(key):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(lp,f.FIGURES[key])]
cases={'cours_dix':(724,10,7240),'cours_cent':(34,100,3400),'fiche_dix':(724,10,7240),'ex4680_corrige':(427,10,4270),'ex4681_corrige':(406,10,4060),'ex4682_corrige':(23,100,2300),'ex4684_corrige':(608,10,6080),'ex4688_corrige':(305,10,3050),'ex4682_dix_mille':(100,100,10000)}
for key,(a,m,result) in cases.items():
 eq(a*m,result,'produit indépendant');eq(0<=a<=10000 and 0<=result<=10000,True,'champ CE2')
 ns=nodes(key);shift=1 if m==10 else 2
 for y,value,c in [(0,a,f.B),(-2.8,result,f.G)]:
  expected={j:q for j,q in enumerate(str(value).rjust(5)) if q!=' '}
  actual={round(x/1.15):v for col,size,x,yy,v in ns if yy==y and v.isdigit()}
  eq(actual,expected,'chiffres effectivement placés au bon rang')
  eq(sum(int(v)*10**(4-j) for j,v in actual.items()),value,'valeur des chiffres dessinés')
  for col,size,x,yy,v in ns:
   if yy==y and v.isdigit():eq(col,c,'couleur de la ligne');eq(size,18,'chiffres lisibles')
 arrows=[(x,y,xx,yy) for col,x,y,xx,yy in lines(key) if col.startswith(f.G) and '->' in col]
 eq(len(arrows),len(str(a)),'une flèche par chiffre, zéros inclus')
 for x,y,xx,yy in arrows:eq(abs(x-xx-1.15*shift)<1e-6,True,'déplacement réel de un ou deux rangs');eq((y,yy),(-.4,-2.3),'flèches hors des chiffres')
for oid,a in [(4680,427),(4681,406),(4682,23)]:
 ns=nodes(f'ex{oid}_enonce');eq(sum(v=='?' and y==-2.8 for c,size,x,y,v in ns),5,'ligne de résultat à remplir')
 eq({round(x/1.15):v for c,size,x,y,v in ns if y==0 and v.isdigit()},{j:v for j,v in enumerate(str(a).rjust(5)) if v!=' '},'données de départ seules')
ns=nodes('ex4684_enonce');eq(sum(v=='?' and y==0 for c,size,x,y,v in ns),5,'facteur de départ non révélé');eq({round(x/1.15):v for c,size,x,y,v in ns if y==-2.8 and v.isdigit()},{1:'6',2:'0',3:'8',4:'0'},'cible 6080 donnée')
ns=nodes('ex4688_enonce');eq({round(x/1.15):v for c,size,x,y,v in ns if y==-2.8 and v.isdigit()},{1:'3',2:'0',3:'0',4:'5'},'brouillon de Noé réellement erroné');eq(305*10==3005,False,'erreur de rang vérifiée')
# Matériel de numération : les petites cases gardent la même aire dans chaque image.
rs=rects('cours_unites_dizaines');eq(len(rs),6,'trois unités et trois barres')
small=[r for r in rs if r[0]==f.B];rods=[r for r in rs if r[0]==f.G]
eq(len(small),3,'trois unités');eq(len(rods),3,'trois dizaines')
for c,x,y,a,b in small:eq(abs((a-x)*(b-y)-.04)<1e-6,True,'aire unité')
for c,x,y,a,b in rods:eq(abs((a-x)*(b-y)-10*.04)<1e-6,True,'barre dix fois l’unité')
eq(sum(c.startswith(f.G) and abs(a-x-.2)<1e-6 and y==b for c,x,y,a,b in lines('cours_unites_dizaines')),27,'neuf séparations dans chacune des trois barres')
rs=rects('cours_unite_centaine');eq(len(rs),2,'unité et plaque');eq(abs((rs[1][3]-rs[1][1])*(rs[1][4]-rs[1][2])/((rs[0][3]-rs[0][1])*(rs[0][4]-rs[0][2]))-100)<1e-6,True,'plaque cent fois l’unité')
ls=[r for r in lines('cours_unite_centaine') if r[0].startswith(f.G)]
eq(sum(abs(a-x)<1e-6 for c,x,y,a,b in ls),9,'dix colonnes de la plaque');eq(sum(abs(b-y)<1e-6 for c,x,y,a,b in ls),9,'dix lignes de la plaque');eq(10*10,100,'cent petites cases')
for key,groups,answer,corr in [('cours_dizaines',4,120,True),('ex4683_enonce',6,180,False),('ex4683_corrige',6,180,True)]:
 rs=rects(key);bars=[r for r in rs if abs(r[3]-r[1]-.18)<1e-6 and abs(r[4]-r[2]-1.8)<1e-6];frames=[r for r in rs if abs(r[3]-r[1]-1.14)<1e-6]
 eq(len(bars),groups*3,'trois barres par groupe');eq(len(frames),groups,'nombre de groupes')
 for c,x,y,a,b in frames:eq(sum(x<xx and aa<a and y<yy and bb<b for cc,xx,yy,aa,bb in bars),3,'barres effectivement dans le groupe')
 eq(sum(y==b and abs(a-x-.18)<1e-6 for c,x,y,a,b in lines(key)),groups*3*9,'dix cases dans chaque barre')
 eq(len(bars)*10,answer,'quantité représentée par les barres');eq(any(v==f'{groups*3} dizaines = {answer} unités' and c==f.G for c,size,x,y,v in nodes(key)),corr,'conversion révélée seulement au corrigé')
 for i,(c,x,y,a,b) in enumerate(bars):
  for cc,xx,yy,aa,bb in bars[i+1:]:eq(a<=xx or aa<=x or b<=yy or bb<=y,True,'barres disjointes')
for oid,count,value,total in [(4686,24,100,2400),(4687,9,50,450)]:
 for suffix,corr in [('enonce',False),('corrige',True)]:
  key=f'ex{oid}_{suffix}';rs=rects(key);eq(len(rs),count,'nombre de boîtes ou paquets');summed=0
  for c,x,y,a,b in rs:
   vals=[int(v) for cc,size,xx,yy,v in nodes(key) if x<xx<a and y<yy<b and v.isdigit()]
   eq(vals,[value],'contenu de chaque boîte');summed+=sum(vals)
  eq(summed,total,'total de tous les groupes dessinés');eq(any(v=='Total : '+f.fmt(total) and c==f.G for c,size,x,y,v in nodes(key)),corr,'total à chercher ou vert')
for key,corr in [('ex4685_enonce',False),('ex4685_corrige',True)]:
 for j,value in enumerate([56,560,5600]):eq([(c,v) for c,size,x,y,v in nodes(key) if x==3.5 and abs(y+j*1.1)<1e-6],[(f.G if corr else f.B,f.fmt(value) if corr else '?')],'unités dizaines centaines effectivement converties')
for a,b,result in [(37,10,370),(406,10,4060),(900,10,9000),(0,10,0),(23,100,2300),(70,100,7000),(100,100,10000),(0,100,0),(70,10,700),(6,30,180),(8,70,560),(9,40,360),(608,10,6080),(47,100,4700),(47,10,470),(9,100,900),(90,100,9000),(7,80,560),(70,8,560),(7,800,5600),(24,100,2400),(23,100,2300),(9,50,450),(305,10,3050),(306,10,3060),(1000,10,10000)]:eq(a*b,result,'réponse indépendante');eq(0<=result<=10000,True,'champ numérique')
for value,result in [(18+10,28),(18*10,180),(6+3,9),(180//90,2),(2400-100,2300),(500-450,50),(450+50,500),(3060-3050,10)]:eq(value,result,'réponse annexe')
eq(4*30,30+30+30+30,'groupes du cours');eq(56*10,560,'dizaines');eq(56*100,5600,'centaines')
arith=0
atom=r'(?:\d+|…)';expr=atom+r'(?:\s*[+*−-]\s*'+atom+r')*'
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])('+expr+r')\s*=\s*('+expr+r')',plain(t)):
  if '…' in a+b:continue # Les égalités à trou sont contrôlées par les réponses indépendantes ci-dessus.
  a=a.replace('−','-');b=b.replace('−','-');av=sp.sympify(a);bv=sp.sympify(b);eq(av,bv,'calcul extrait '+a+'='+b);eq(0<=av<=10000,True,'calcul dans le champ CE2');arith+=1
eq(arith>=65,True,'calculs des phrases extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4680,4689)),'neuf identifiants progressifs')
for h in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+h+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubriques importables')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'format')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'342':texts['cours_342.txt']}),('fiches',{'280':texts['fiche_280.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat].get(oid,{})),'correspondance '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(15<len(v['alt'])<=255,True,'alternative')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'énoncé sans correction verte')
 if key.endswith('_corrige'):eq(f.G in t,True,'correction verte')
eq(len(f.FIGURES)-len(f.NOUVELLES),47,'47 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/341_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_341 : {N} contrôles réussis, {arith} calculs extraits ; 9 exercices, 36 questions, 47 figures ; unités, rangs, dizaines et centaines vérifiés.')
