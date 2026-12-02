from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig337',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_338.txt','fiche_276.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace(r'\times','*'))
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
def nodes(key):return [(c,int(size),float(x),float(y),v) for c,size,x,y,v in re.findall(np,f.FIGURES[key])]
cases={
 'cours_sans_echange':(2764,1321,1443,[2,7,6,4]),
 'cours_difference':(5003,2768,2235,[4,9,9,13]),
 'fiche_difference':(5003,2768,2235,[4,9,9,13]),
 'ex4644_corrige':(5867,2345,3522,[5,8,6,7]),
 'ex4645_corrige':(4325,1786,2539,[3,12,11,15]),
 'ex4646_corrige':(6004,2758,3246,[5,9,9,14]),
 'ex4647_corrige':(8000,3486,4514,[7,9,9,10]),
 'ex4648_corrige':(7041,876,6165,[6,9,13,11]),
 'ex4649_corrige':(7305,2487,4818,[6,12,9,15]),
 'ex4650_corrige':(3204,1875,1329,[2,11,9,14]),
 'ex4651_corrige':(2450,1675,775,[1,13,14,10]),
 'ex4652_corrige':(4002,1678,2324,[3,9,9,12]),
}
for key,(a,b,result,av) in cases.items():
 eq(a-b,result,'différence exacte '+key);eq(0<=b<=a<=10000,True,'champ CE2')
 eq(f.borrow(a,b),av,'échanges attendus '+key)
 eq(sum(v*10**(3-j) for j,v in enumerate(av)),a,'quantité conservée')
 ns=nodes(key);orig=list(map(int,str(a)))
 eq({round(x):int(v) for c,size,x,y,v in ns if y==0 and v.isdigit()},dict(enumerate(av)),'groupes réellement dessinés')
 eq({round(x):v for c,size,x,y,v in ns if y==-1 and v.isdigit()},{j:v for j,v in enumerate(str(b).rjust(4)) if v!=' '},'second terme aligné')
 eq({round(x):v for c,size,x,y,v in ns if y==-2.25 and v.isdigit()},{j:v for j,v in enumerate(str(result).rjust(4)) if v!=' '},'différence dessinée sans zéro initial')
 for j,v in enumerate(av):
  digit=int(str(b).rjust(4,'0')[j]);eq(0<=v-digit<=9,True,'colonne prête à retirer');eq(v-digit,int(str(result).rjust(4,'0')[j]),'calcul colonne')
 for c,size,x,y,v in ns:
  if y==0 and v.isdigit():eq(c,f.G if av[round(x)]!=orig[round(x)] else f.B,'groupes modifiés verts');eq(size,18,'groupes lisibles')
  if y==-2.25 and v.isdigit():eq(c,f.G,'différence verte');eq(size,18,'chiffres lisibles')
 for i,(c,size,x,y,v) in enumerate(ns):
  if not v.isdigit():continue
  for cc,ss,xx,yy,vv in ns[i+1:]:
   if vv.isdigit() and yy==y:eq(abs(x-xx)>=1,True,'chiffres séparés')
for key,nums,total in [('cours_verification',[2235,2768],5003),('ex4650_livraison',[1329,171],1500),('ex4652_controle',[3324,1678],5002)]:
 ns=nodes(key);eq(sum(nums),total,'addition de contrôle')
 for i,value in enumerate(nums):eq({round(x):v for c,size,x,y,v in ns if abs(y+i*.9)<1e-6 and v.isdigit()},{j:v for j,v in enumerate(str(value).rjust(4)) if v!=' '},'termes addition dessinés')
 incoming=[0]*4;carry=0
 for j in range(3,-1,-1):incoming[j]=carry;carry=(sum(int(str(v).rjust(4,'0')[j]) for v in nums)+carry)//10
 eq({round(x):int(v) for c,size,x,y,v in ns if y==.85 and v.isdigit()},{j:v for j,v in enumerate(incoming) if v},'retenues réelles')
 eq({round(x):v for c,size,x,y,v in ns if abs(y+2.05)<1e-6 and v.isdigit()},dict(enumerate(str(total))),'somme réelle')
 for c,size,x,y,v in ns:
  if y==.85 or abs(y+2.05)<1e-6:eq(c,f.G,'addition complétée en vert')
for key,a,rows in [('cours_cascade',5003,[[5,0,0,3],[4,10,0,3],[4,9,10,3],[4,9,9,13]]),('ex4646_echanges',6004,[[6,0,0,4],[5,10,0,4],[5,9,10,4],[5,9,9,14]])]:
 ns=nodes(key)
 for row,vals in enumerate(rows):
  y=-row*2.1;actual=[int(v) for c,size,x,yy,v in sorted(ns,key=lambda z:z[2]) if abs(y-yy)<1e-6 and v.isdigit()]
  eq(actual,vals,'cascade dessinée');eq(sum(v*10**(3-j) for j,v in enumerate(actual)),a,'chaque ligne conserve le total')
  for c,size,x,yy,v in ns:
   if abs(y-yy)<1e-6 and v.isdigit():eq(c,f.B if row==0 else f.G,'cascade verte après échange')
eq(sum(v=='?' for c,size,x,y,v in nodes('ex4646_enonce')),12,'cascade élève sans réponses')
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def rectangles(key):return [(c.split(',')[0],*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES[key])]
rs=rectangles('cours_echange');eq(len(rs),11,'une barre et dix unités concrètes')
eq(sum(c==f.G and abs(a-x-.25)<1e-6 and abs(b-y-.25)<1e-6 for c,x,y,a,b in rs),10,'dix unités après ouverture')
eq(len(re.findall(r'\\draw\[',f.FIGURES['cours_echange'])),21,'barre divisée en dix cases, flèche et dix unités')
eq(40+6,30+16,'échange conserve 46')
for oid,a,b,unit in [(4647,8000,3486,''),(4650,3204,1875,''),(4651,2450,1675,' m')]:
 for suffix,corr in [('enonce',False),('barre' if oid==4647 else 'stock' if oid==4650 else 'trajet',True)]:
  key=f'ex{oid}_{suffix}';rs=rectangles(key);bars=[r for r in rs if r[2]==0]
  eq(len(bars),2,'deux parties de la quantité')
  eq(abs(bars[0][3]-8*b/a)<1e-6,True,'partie retirée proportionnelle')
  eq(abs(bars[1][1]-bars[0][3])<1e-6,True,'barres contiguës');eq(bars[1][3],8.,'total constant')
  eq(bars[1][0],f.G if corr else f.B,'partie restante verte dans le corrigé')
  label= f.fmt(a-b)+unit if corr else '?'
  eq(any(v==label and c==(f.G if corr else f.B) for c,size,x,y,v in nodes(key)),True,'reste affiché ou à trouver')
  if not corr:eq(f.fmt(a-b) in f.FIGURES[key],False,'réponse non révélée')
  if oid==4647:eq(sum(abs(r[3]-r[1]-1)<1e-6 for r in rs),8,'huit milliers concrets')
for oid in range(4644,4653):
 ns=nodes(f'ex{oid}_enonce');eq(any(c==f.G for c,size,x,y,v in ns),False,'aucune réponse verte dans l’énoncé')
eq({round(x):v for c,size,x,y,v in nodes('ex4648_enonce') if y==-1 and x>=0},{0:'?',1:'?',2:'?',3:'?'},'élève doit aligner le second terme')
for value,result in [(5867-2344,3523),(4300-1800,2500),(8000-3000,5000),(8000-4000,4000),(8000-0,8000),(8000-8000,0),(10000-1,9999),(9998-8,9990),(775-100,675),(1675+100,1775),(1775+675,2450),(3324-2324,1000),(6000-3,5997),(5050-50,5000),(5000-2800,2200)]:eq(value,result,'réponse annexe indépendante')
eq(4000<4514<5000,True,'encadrement strict');eq(3324+1678!=4002,True,'proposition de Lina fausse')
arith=0;wrong=0
for name,t in texts.items():
 z=plain(t)
 for a,b in re.findall(r'(?<![\w\d])((?:\d+\s*[+*×−-]\s*)+\d+)\s*=\s*(\d+(?:\s*[+*×−-]\s*\d+)*)',z):
  a=a.replace('×','*').replace('−','-');b=b.replace('×','*').replace('−','-')
  if name=='exercices.txt' and a.replace(' ','')=='4002-1678' and b=='3324':wrong+=1;continue
  eq(sp.sympify(a),sp.sympify(b),'calcul extrait '+a+'='+b);arith+=1
eq(wrong,1,'unique proposition fausse volontaire et explicitement corrigée');eq(arith>=65,True,'calculs extraits des phrases et formules')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4644,4653)),'neuf exercices progressifs')
for h in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+h+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubrique importable '+h)
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'338':texts['cours_338.txt']}),('fiches',{'276':texts['fiche_276.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat].get(oid,{})),'correspondance '+oid)
  for a in Cmap[cat].get(oid,{}).values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(a['alt'])<=255,True,'alternative')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'énoncé sans réponse verte')
 if key.endswith('_corrige'):eq(f.G in t,True,'correction en vert')
eq(len(f.FIGURES)-len(f.NOUVELLES),41,'41 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/337_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_337 : {N} contrôles réussis, {arith} calculs extraits ; 9 exercices, 36 questions et 41 figures.')
