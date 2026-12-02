from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig339',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_340.txt','fiche_278.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace(r'\times','*').replace('×','*'))
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
def nodes(key):return [(c,int(size),float(x),float(y),v) for c,size,x,y,v in re.findall(np,f.FIGURES[key])]
dp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(\.100000\);'
def dots(key):return [(col.split(',')[0],float(x),float(y)) for col,x,y in re.findall(dp,f.FIGURES[key])]
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def rects(key):return [(col.split(',')[0],*map(float,[x,y,a,b])) for col,x,y,a,b in re.findall(rp,f.FIGURES[key])]
for key,count,green in [('cours_rectangle',24,24),('cours_appui',35,10),('fiche_rectangle',24,24),('ex4662_enonce',28,0),('ex4662_corrige',28,28),('ex4663_enonce',60,0),('ex4663_corrige',60,54),('ex4665_enonce',18,0),('ex4665_corrige',18,0),('ex4668_enonce',63,0),('ex4668_corrige',63,18),('ex4669_enonce',54,0),('ex4669_corrige',54,0),('ex4669_impair',55,1),('cours_paires',27,1),('ex4670_enonce',50,0),('ex4670_corrige',56,7)]:
 ds=dots(key);eq(len(ds),count,'nombre exact d’objets dessinés '+key);eq(sum(col==f.G for col,x,y in ds),green,'objets verts '+key)
 for i,(col,x,y) in enumerate(ds):
  for cc,xx,yy in ds[i+1:]:eq((x-xx)**2+(y-yy)**2>=.089,True,'objets distincts sans chevauchement')
for key,rows,cols in [('cours_rectangle',3,8),('cours_appui',5,7),('fiche_rectangle',3,8),('ex4662_enonce',4,7),('ex4662_corrige',4,7),('ex4663_enonce',6,10),('ex4663_corrige',6,10),('ex4669_enonce',6,9),('ex4670_corrige',7,8)]:
 ds=dots(key);eq(len({x for col,x,y in ds}),cols,'colonnes dessinées');eq(len({y for col,x,y in ds}),rows,'rangées dessinées')
 for y in {y for col,x,y in ds}:eq(sum(yy==y for col,x,yy in ds),cols,'chaque rangée complète')
eq(7*7+1,50,'proposition de Lina');eq(7*7+7,56,'groupe entier de sept');eq(56+7,63,'groupe suivant')
for key,expected,size in [('ex4664_enonce',6,0),('ex4664_corrige',6,7),('ex4665_enonce',3,6),('ex4665_corrige',3,6),('ex4668_enonce',7,9),('ex4668_corrige',7,9),('ex4669_corrige',27,2),('ex4669_impair',27,2),('cours_paires',13,2)]:
 rs=rects(key);ds=dots(key);eq(len(rs),expected,'nombre de groupes '+key)
 for col,x,y,a,b in rs:
  inside=[(xx,yy) for cc,xx,yy in ds if x<xx<a and y<yy<b]
  if key.startswith('ex4664'):
   value=[v for cc,ss,xx,yy,v in nodes(key) if x<xx<a and y<yy<b]
   eq(value,[str(size) if size else '?'],'contenu des paquets connu ou cherché')
  else:eq(len(inside),size,'contenu exact de chaque groupe')
 # Les boutons seuls sont hors des cadres de paires.
 if key in ['ex4669_impair','cours_paires']:eq(len(ds)-sum(sum(x<xx<a and y<yy<b for cc,xx,yy in ds) for col,x,y,a,b in rs),1,'un objet seul réel')
for key,corr in [('ex4666_enonce',False),('ex4666_corrige',True)]:
 ns=nodes(key)
 for x in [1.,3.5]:eq(rf'({x:.6f},0.000000)--({x:.6f},-3.600000)' in f.FIGURES[key],True,'séparateurs arrêtés sous les en-têtes')
 for i,(a,b,result) in enumerate([(1,47,47),(0,83,0),(10,9,90),(5,10,50)]):
  y=-.65-i*.85
  for x,v,col in [(0,str(a),f.B),(2.25,str(b),f.B),(4.5,str(result) if corr else '?',f.G if corr else f.B)]:
   eq([(c,t) for c,size,xx,yy,t in ns if xx==x and abs(yy-y)<1e-6],[(col,v)],'tableau des groupes effectivement dessiné')
  eq(a*b,result,'produits zéro un dix')
for key,corr in [('ex4667_enonce',False),('ex4667_corrige',True)]:
 for x,label in [(0,'facteur'),(2.2,'facteur'),(4.4,'produit')]:eq([(c,t) for c,size,xx,y,t in nodes(key) if xx==x and y==-1.5],[(f.G if corr else f.B,label if corr else '?')],'étiquettes facteurs produit')
ns=nodes('cours_multiples')
eq([(x,int(v)) for c,size,x,y,v in ns if y==-.55],[(float(j),j*4) for j in range(7)],'graduations et multiples de quatre')
eq(sum(v=='+4' for c,size,x,y,v in ns),6,'six sauts de quatre')
eq(6*9,60-6,'reconstruction 6 fois 9');eq(3*8,8+8+8,'sens des groupes');eq(5*7,25+10,'décomposition du cours')
# Les deux moitiés du tableau contiennent réellement les cent produits de 1 à 10.
rows=[]
for line in texts['cours_340.txt'].splitlines():
 if re.match(r'^\| \d+ \|',line):rows.append([int(v.strip()) for v in line.strip('|').split('|')])
eq(len(rows),20,'vingt lignes de table, deux moitiés')
for index,vals in enumerate(rows):
 a=index%10+1;cols=range(1,6) if index<10 else range(6,11)
 eq(vals[0],a,'facteur de ligne')
 for b,v in zip(cols,vals[1:]):eq(v,a*b,'chacun des cent produits de table')
for a,b,result in [(7,8,56),(6,9,54),(8,8,64),(9,7,63),(6,7,42),(9,8,72),(7,8,56),(6,3,18),(6,5,30),(6,7,42),(6,11,66),(6,0,0),(9,4,36),(4,9,36),(7,9,63),(8,9,72),(2,27,54),(3,3,9),(0,32,0),(1,32,32),(10,6,60)]:eq(a*b,result,'réponse indépendante')
for v,multiple in [(18,True),(25,False),(30,True),(42,True),(49,False),(66,True),(0,True)]:eq(v%6==0,multiple,'classement multiple de six')
for v,pair in [(26,True),(27,False),(54,True),(55,False),(9,False),(8426,True),(8427,False),(10000,True)]:eq(v%2==0,pair,'parité exacte')
eq(25-24,1,'reste de 25');eq(49-48,1,'reste de 49');eq(55-27*2,1,'bouton seul');eq(9-4*2,1,'multiple impair')
timed=[(2,3,6),(4,5,20),(3,7,21),(8,2,16),(5,9,45),(6,4,24),(7,3,21),(9,2,18),(8,5,40),(6,6,36),(4,7,28),(9,9,81)]
eq(len(timed),12,'douze égalités de fluence')
for a,b,v in timed:eq(a*b,v,'défi minute')
expected_answers=[6,5,21,16,9,24,21,2,40,6,28,81]
challenge=texts['exercices.txt'].split('3. Défi,')[1].split('Étapes:')[0]
challenge_rows=[[v.strip() for v in line.strip('|').split('|')] for line in challenge.splitlines() if line.startswith('| ') and '×' in line]
statements=[row[col] for col in [0,1] for row in challenge_rows]
eq(len(statements),12,'douze trous du défi')
for statement,answer in zip(statements,expected_answers):
 left,right=statement.replace('…',str(answer)).replace('×','*').split('=')
 eq(sp.sympify(left.strip()),sp.sympify(right.strip()),'réponse exacte du défi mixte')
eq('3. '+' ; '.join(map(str,expected_answers))+'.' in texts['exercices.txt'],True,'solution courte du défi mixte')
arith=0
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])((?:\d+\s*[+*−-]\s*)+\d+)\s*=\s*(\d+(?:\s*[+*−-]\s*\d+)*)',plain(t)):
  a=a.replace('−','-');b=b.replace('−','-');eq(sp.sympify(a),sp.sympify(b),'calcul extrait '+a+'='+b);arith+=1
eq(arith>=70,True,'calculs des phrases et formules extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4662,4671)),'neuf identifiants progressifs')
for h in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+h+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubriques importables')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'format')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'340':texts['cours_340.txt']}),('fiches',{'278':texts['fiche_278.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat].get(oid,{})),'correspondance '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(15<len(v['alt'])<=255,True,'alternative')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'énoncé sans correction')
 if key.endswith('_corrige'):eq(f.G in t,True,'correction verte')
eq(len(f.FIGURES)-len(f.NOUVELLES),35,'35 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/339_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_339 : {N} contrôles réussis, {arith} calculs extraits ; 9 exercices, 36 questions dont un défi de 12 égalités, 35 figures.')
