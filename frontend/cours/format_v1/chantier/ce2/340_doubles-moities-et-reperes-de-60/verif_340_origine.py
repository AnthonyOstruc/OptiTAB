from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig340',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_341.txt','fiche_279.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace(r'\times','*').replace('×','*'))
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
def nodes(key):return [(c,int(size),float(x),float(y),v) for c,size,x,y,v in re.findall(np,f.FIGURES[key])]
dp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(\.090000\);'
def dots(key):return [(col.split(',')[0],float(x),float(y)) for col,x,y in re.findall(dp,f.FIGURES[key])]
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def rects(key):return [(col.split(',')[0],*map(float,[x,y,a,b])) for col,x,y,a,b in re.findall(rp,f.FIGURES[key])]
for key,total,green,groups,per_group in [('cours_double',24,12,2,12),('ex4671_enonce',36,0,2,18),('ex4671_corrige',36,18,2,18),('ex4672_enonce',36,0,2,18),('ex4672_corrige',36,18,2,18),('ex4675_corrige',60,60,4,15)]:
 ds=dots(key);rs=rects(key);eq(len(ds),total,'objets réellement dessinés');eq(sum(c==f.G for c,x,y in ds),green,'objets complétés en vert');eq(len(rs),groups,'collections')
 for c,x,y,a,b in rs:eq(sum(x<xx<a and y<yy<b for cc,xx,yy in ds),per_group,'objets dans chaque collection')
 for i,(c,x,y) in enumerate(ds):
  for cc,xx,yy in ds[i+1:]:eq((x-xx)**2+(y-yy)**2>.09,True,'objets espacés sans chevauchement')
ds=dots('cours_soixante');eq(len(ds),60,'soixante objets du cours');eq(len({x for c,x,y in ds}),12,'douze colonnes');eq(len({y for c,x,y in ds}),5,'cinq rangées')
for y in {y for c,x,y in ds}:eq(sum(yy==y for c,x,yy in ds),12,'chaque rangée de douze')
eq(len(dots('ex4675_enonce')),0,'contenus à chercher');eq(sum(v=='?' for c,size,x,y,v in nodes('ex4675_enonce')),4,'quatre contenus inconnus')
for key,total,a,b in [('cours_moitie',70,40,30),('cours_centaines',600,400,200),('fiche_moitie',70,40,30),('ex4672_cent_cinquante',150,100,50),('ex4679_corrige',500,400,100)]:
 eq(a+b,total,'décomposition exacte');eq(a%2==0 and b%2==0,True,'parties partageables');eq(a//2+b//2,total//2,'moitiés réunies')
 ns=nodes(key)
 for x,y,value,c in [(3,4.8,total,f.B),(1,3.,a,f.B),(5,3.,b,f.B),(1,1.,a//2,f.G),(5,1.,b//2,f.G),(3,-.9,total//2,f.G)]:
  eq([(col,v) for col,size,xx,yy,v in ns if xx==x and yy==y],[(c,f.fmt(value))],'nombres de l’arbre effectivement dessinés')
 eq(sum(v==r'$\div$ 2' and c==f.G for c,size,x,y,v in ns),2,'les deux parties sont partagées')
ns=nodes('ex4679_enonce');eq([(c,v) for c,size,x,y,v in ns if x==1 and y==1],[(f.B,'200')],'moitié partielle de Noé donnée');eq(sum(v=='?' for c,size,x,y,v in ns),2,'partie oubliée et moitié totale non révélées')
for oid,value,part in [(4673,250,200),(4677,75,50)]:
 for suffix,corr in [('enonce',False),('corrige',True)]:
  key=f'ex{oid}_{suffix}';rs=rects(key);eq(len(rs),4,'deux quantités chacune décomposée')
  for j in range(2):
   first,second=rs[j*2:j*2+2]
   eq(abs((first[3]-first[1])/5-part/value)<1e-6,True,'longueur proportionnelle de la première partie');eq(second[1],first[3],'parties contiguës');eq(second[3],5.,'barres de même longueur')
  eq(any(v=='Total : '+f.fmt(value*2) and c==f.G for c,size,x,y,v in nodes(key)),corr,'double révélé seulement au corrigé')
for key,corr in [('cours_vingt_cinq',True),('ex4674_enonce',False),('ex4674_corrige',True)]:
 rs=rects(key);eq(len(rs),4,'quatre parts de vingt-cinq')
 for j,(c,x,y,a,b) in enumerate(rs):eq(x,float(j*2),'position des groupes');eq(a-x,2.,'parts égales')
 for j,v in enumerate([25,50,75,100]):eq([(c,t) for c,size,x,y,t in nodes(key) if x==(j+1)*2 and y==-.95],[(f.G if corr else f.B,str(v) if corr or j!=2 else '?')],'cumuls réellement affichés')
for key,corr in [('ex4676_enonce',False),('ex4676_corrige',True)]:
 rs=rects(key);eq(len(rs),21,'un à six groupes, vingt et une cases en tout')
 for count in range(1,7):
  y=-(count-1)*1.35;row=[r for r in rs if abs(r[2]-y)<1e-6];eq(len(row),count,'nombre de groupes de la ligne')
  eq(abs(sum(r[3]-r[1] for r in row)-6)<1e-5,True,'même quantité totale à chaque ligne')
  for c,x,yy,a,b in row:eq(abs(a-x-6/count)<1e-6,True,'groupes égaux')
  texts_row=[v for c,size,x,yy,v in nodes(key) if x>=0 and abs(yy-y-.4)<1e-6]
  eq(texts_row,[str(60//count) if corr else '?']*count,'facteurs à chercher ou complétés')
for key,total,corr in [('ex4678_enonce',800,False),('ex4678_corrige',800,True),('ex4678_nouveau_partage',1200,True)]:
 rs=rects(key);eq(len(rs),2,'deux classes');eq([r[3]-r[1] for r in rs],[3.,3.],'parts de même longueur')
 eq([(c,v) for c,size,x,y,v in nodes(key) if y==.45],[(f.G if corr else f.B,f.fmt(total//2) if corr else '?')]*2,'parts effectivement dessinées')
 eq(2*(total//2),total,'vérification de moitié')
# Couverture exacte de tous les faits officiels, pas seulement de quelques exemples.
official_doubles=set(range(1,21))|{20,25,30,35,40,45,50,60,75,100,150,200,250,300,400,500,600}
official_halves=set(range(2,41,2))|{40,50,60,70,80,90,100,120,150,200,300,400,500,600,800,1000,1200}
pairs=[]
for row in texts['cours_341.txt'].splitlines():
 if re.match(r'^\| \d',row):
  vals=[int(v.replace('\u00a0','').replace(' ','')) for v in row.strip('|').split('|')]
  eq(len(vals),4,'deux paires par ligne de tableau');pairs.extend([(vals[0],vals[1]),(vals[2],vals[3])])
eq({a for a,b in pairs},official_doubles,'tous les doubles officiels');eq({b for a,b in pairs},official_halves,'toutes les moitiés officielles');eq(len(pairs),36,'trente-six faits dans les deux sens')
for a,b in pairs:eq(2*a,b,'double du tableau');eq(sp.Rational(b,2),a,'moitié du tableau')
factors=[(a,60//a) for a in range(1,61) if 60%a==0 and a<=60//a]
eq(factors,[(1,60),(2,30),(3,20),(4,15),(5,12),(6,10)],'six paires complètes de facteurs positifs de 60')
eq(7*8<60<7*9,True,'sept ne convient pas');eq(8*8>60,True,'deux facteurs au moins huit sont trop grands')
for a,b in factors:eq(a*b,60,'repères de soixante')
for i,value in enumerate([25,50,75,100],1):eq(i*25,value,'quatre multiples de vingt-cinq')
for expr,value in [(18+18,36),(35*2,70),(60*2,120),(75*2,150),(36*2,72),(90//2,45),(120//2,60),(150//2,75),(600*2,1200),(250*2,500),(400*2,800),(150*2,300),(1200//2,600),(200*2+50,450),(500-450,50),(200-150,50),(150+50,200),(800+400,1200),(600-400,200),(200+200,400),(200+50,250)]:eq(expr,value,'réponse indépendante')
eq(60+90,150,'deux parts inégales ont le bon total');eq(60==90,False,'mais ne sont pas deux moitiés');eq(200*2==500,False,'erreur de Noé');eq(250*2,500,'bonne moitié de 500')
answers=[32,90,300,35,500,600,75,100,20,12,10,75]
challenge=texts['exercices.txt'].split('3. Après l’apprentissage,')[1].split('Étapes:')[0]
rows=[[v.strip() for v in line.strip('|').split('|')] for line in challenge.splitlines() if line.startswith('| ') and '×' in line]
statements=[row[col] for col in [0,1] for row in rows];eq(len(statements),12,'douze égalités du défi')
for t,answer in zip(statements,answers):
 left,right=plain(t.replace('…',str(answer))).split('=');eq(sp.sympify(left.strip()),sp.sympify(right.strip()),'réponse exacte du défi')
eq('3. '+' ; '.join(map(str,answers))+'.' in texts['exercices.txt'],True,'solution courte du défi')
arith=0
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])(\d+(?:\s*[+*−-]\s*\d+)*)\s*=\s*(\d+(?:\s*[+*−-]\s*\d+)*)(?!\d|\s*[+*−-]\s*…)',plain(t)):
  a=a.replace('−','-');b=b.replace('−','-');eq(sp.sympify(a),sp.sympify(b),'calcul extrait '+a+'='+b);arith+=1
eq(arith>=100,True,'calculs des phrases extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4671,4680)),'neuf identifiants progressifs')
for h in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+h+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubriques importables')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'format')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'341':texts['cours_341.txt']}),('fiches',{'279':texts['fiche_279.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat].get(oid,{})),'correspondance '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(15<len(v['alt'])<=255,True,'alternative')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'énoncé sans correction verte')
 if key.endswith('_corrige'):eq(f.G in t,True,'correction verte')
eq(len(f.FIGURES)-len(f.NOUVELLES),37,'37 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/340_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_340 : {N} contrôles réussis, {arith} calculs extraits ; 36 faits officiels dans les deux sens, 6 paires de 60 ; 9 exercices, 36 questions, 37 figures.')
