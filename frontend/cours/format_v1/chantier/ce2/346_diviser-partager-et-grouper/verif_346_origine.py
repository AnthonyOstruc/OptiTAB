from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig346',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
dp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(\.080000\);'
def nodes(k):return [(c,int(z),float(x),float(y),v) for c,z,x,y,v in re.findall(np,f.FIGURES[k])]
def rects(k):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES[k])]
def dots(k):return [(c.split(',')[0],float(x),float(y)) for c,x,y in re.findall(dp,f.FIGURES[k])]
texts={p:(D/p).read_text(encoding='utf-8') for p in ['cours_347.txt','fiche_285.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace('×','*').replace('÷','/').replace(r'\times','*'))
for key,total,parts,q,r in [('cours_partage',24,4,6,0),('cours_zero',0,6,0,0),('fiche_partage',24,4,6,0),('ex4725_corrige',48,6,8,0),('ex4727_corrige',60,4,15,0),('ex4729_corrige',29,4,7,1),('ex4729_completer',32,4,8,0)]:
 ds=dots(key);rs=rects(key);eq(total,parts*q+r,'conservation du partage');eq(divmod(total,parts),(q,r),'part et reste indépendants');eq(len(ds),total,'objets réellement dessinés');eq(len(rs),parts,'nombre réel de parts')
 for c,x,y,xx,yy in rs:
  inside=[d for d in ds if x<d[1]<xx and y<d[2]<yy];eq(len(inside),q,'même quantité dans chaque part');eq(c.split(',')[0],f.G,'cadre complété en vert')
 outside=[d for d in ds if not any(x<d[1]<xx and y<d[2]<yy for c,x,y,xx,yy in rs)];eq(len(outside),r,'reste réel hors des parts')
 eq(sum(v==str(q) and c==f.G for c,z,x,y,v in nodes(key)),parts,'quantités de chaque part en vert')
 ns=nodes(key)
 for c,z,x,y,v in ns:
  if v==str(q) and c==f.G:
   below=[yy for cc,zz,xx,yy,t in ns if xx==x and yy<y and t.startswith('Part ')]
   if below:eq(y-max(below)>.7,True,'valeur séparée du titre de la part suivante')
 eq(r<parts,True,'reste plus petit que le nombre de parts')
for key,total,size,q,r,proposal in [('cours_groupes',24,6,4,0,False),('cours_reste',38,6,6,2,False),('ex4725_groupes',48,6,8,0,False),('ex4726_corrige',35,5,7,0,False),('ex4728_corrige',42,6,7,0,False),('ex4733_enonce',37,5,6,7,True),('ex4733_corrige',37,5,7,2,False)]:
 ds=dots(key);rs=rects(key);eq(len(ds),total,'quantité réelle groupée');eq(len(rs),q,'nombre réel de groupes');eq(q*size+r,total,'conservation des objets')
 for c,x,y,xx,yy in rs:eq(sum(x<u<xx and y<v<yy for cc,u,v in ds),size,'contenu réel de chaque groupe')
 eq(sum(not any(x<u<xx and y<v<yy for c,x,y,xx,yy in rs) for cc,u,v in ds),r,'objets réels à côté')
 eq(r>=size if proposal else r<size,True,'proposition à poursuivre ou groupement terminé')
 eq(f.G in f.FIGURES[key],not proposal,'proposition donnée bleue, correction verte')
for key,total,parts in [('ex4725_enonce',48,0),('ex4726_enonce',35,0),('ex4727_enonce',60,4),('ex4728_enonce',42,0),('ex4729_enonce',29,4),('ex4730_enonce',35,0),('ex4731_enonce',53,0)]:
 ds=dots(key);rs=rects(key);eq(len(ds),total,'total initial réel');eq(len(rs),parts,'parts vierges données ou collection seule');eq(f.G in f.FIGURES[key],False,'énoncé sans correction')
 for c,x,y,xx,yy in rs:eq(sum(x<u<xx and y<v<yy for cc,u,v in ds),0,'cadres vides avant partage')
# Les objets et cadres d’une même figure ne se recouvrent pas.
for key in f.FIGURES:
 ds=dots(key)
 for i,(c,x,y) in enumerate(ds):
  for cc,u,v in ds[i+1:]:eq((x-u)**2+(y-v)**2>.026,True,'objets distincts et espacés '+key)
 rs=rects(key)
 if key!='ex4730_corrige':
  for i,(c,x,y,xx,yy) in enumerate(rs):
   for cc,u,v,uu,vv in rs[i+1:]:eq(xx<u or uu<x or yy<v or vv<y,True,'cadres de groupes distincts')

key='ex4731_corrige';ds=dots(key)
eq(len(ds),53,'cinquante-trois perles réelles')
cp=r'\\draw\[otGreenDark,line width=\.7pt\] \(([-\d.]+),([-\d.]+)\) circle \(\.430000\);'
centers=[tuple(map(float,p)) for p in re.findall(cp,f.FIGURES[key])];eq(len(centers),8,'huit bracelets réels')
for x,y in centers:eq(sum(abs((u-x)**2+(v-y)**2-.43**2)<1e-5 for c,u,v in ds),6,'six perles sur chaque bracelet')
eq(sum(not any(abs((u-x)**2+(v-y)**2-.43**2)<1e-5 for x,y in centers) for c,u,v in ds),5,'cinq perles hors des bracelets')

key='ex4730_corrige';ns=nodes(key);rs=rects(key)
large=[r for r in rs if abs(r[3]-r[1]-2.55)<1e-6];slots=[r for r in rs if abs(r[3]-r[1]-.36)<1e-6]
eq(len(large),5,'cinq pages réelles');eq(len(slots),40,'quarante emplacements réels');eq(sum(v=='•' for c,z,x,y,v in ns),35,'trente-cinq photos placées')
for j,(c,x,y,xx,yy) in enumerate(large):
 inside=[r for r in slots if x<r[1]<r[3]<xx and y<r[2]<r[4]<yy];eq(len(inside),8,'huit emplacements par page');eq(sum(x<u<xx and y<v<yy and t=='•' for cc,z,u,v,t in ns),8 if j<4 else 3,'photos réelles de chaque page')
eq(sum(c.split(',')[0]==f.B+'!35' for c,x,y,xx,yy in slots),5,'cinq cases réellement vides')
# Valeurs des pièces, en centimes entiers : pas de division décimale.
for key,corr in [('ex4732_enonce',False),('ex4732_corrige',True)]:
 ns=nodes(key);money=[(x,y,100 if v=='1 €' else 20) for c,z,x,y,v in ns if v in ('1 €','20 c')]
 eq(len(money),12,'douze pièces de monnaie réelles');eq(sum(v for x,y,v in money),960,'valeur totale exacte en centimes');eq(sum(v==100 for x,y,v in money),9,'neuf pièces de un euro');eq(sum(v==20 for x,y,v in money),3,'trois pièces de vingt centimes')
 circles=re.findall(r'circle \(\.460000\)',f.FIGURES[key]);eq(len(circles),12,'douze disques de pièces de diamètre suffisant')
 eq([z for c,z,x,y,v in ns if v=='20 c'],[12]*3,'valeur vingt centimes contenue dans le disque')
 if corr:
  rs=rects(key);eq(len(rs),3,'trois porte-monnaie');eq(sum(v=='3,20 €' and c==f.G for c,z,x,y,v in ns),3,'part monétaire verte par enfant')
  for c,x,y,xx,yy in rs:
   eq(sum(value for u,v,value in money if x<u<xx and y<v<yy),320,'320 centimes réels dans chaque part')
   for u,v,value in money:
    if x<u<xx and y<v<yy:eq(x<u-.46 and u+.46<xx and y<v-.46 and v+.46<yy,True,'pièce contenue entièrement dans son cadre')
 else:eq(f.G in f.FIGURES[key],False,'part monétaire non révélée')
 for i,(x,y,value) in enumerate(money):
  for u,v,vv in money[i+1:]:eq((x-u)**2+(y-v)**2>.92**2,True,'pièces séparées')
for total,size,q,r in [(38,6,6,2),(29,4,7,1),(35,8,4,3),(53,6,8,5),(37,5,7,2)]:eq(divmod(total,size),(q,r),'groupement indépendant');eq(q*size+r,total,'vérification indépendante')
for a,b in [(48//6,8),(48//8,6),(35//5,7),(63//7,9),(72//9,8),(0//5,0),(35//1,35),(60//4,15),(12+16+16+16,60),(42//6,7),(42//7,6),(29+3,32),(32//4,8),(4+1,5),(8-3,5),(9*6,54),(53+1,54),(960//3,320),(3*320,960),(6*5+7,37),(7-5,2)]:eq(a,b,'réponse secondaire')
eq(len({12,16,16,16})==1,False,'partage non équitable malgré le bon total');eq(38/6==6,False,'division avec reste non exacte')
arith=0;atom=r'(?:\d+|…|\([0-9\s+*/−…-]+\))';expr=atom+r'(?:\s*[+*/−-]\s*'+atom+r')*'
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])('+expr+r')\s*=\s*('+expr+r')',plain(t)):
  if '…' in a+b:continue
  a=a.replace('−','-');b=b.replace('−','-');av=sp.sympify(a);bv=sp.sympify(b);eq(av,bv,'égalité extraite '+a+'='+b);eq(0<=av<=10000,True,'champ numérique CE2');arith+=1
eq(arith>=80,True,'égalités de calcul extraites')
eq(bool(re.search(r'\d €',texts['exercices.txt'])),False,'symbole euro lié au montant par une espace insécable')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4725,4734)),'neuf identifiants progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'quatre méthodes');eq(b.count('::: resultat'),4,'quatre résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois champs v1')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for cat,docs in [('cours',{'347':texts['cours_347.txt']}),('fiches',{'285':texts['fiche_285.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat][oid]),'correspondance '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(v['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),45,'45 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'));eq({e['id'] for e in meta['exercices']},set(ids),'identifiants d’origine');eq((D/'exercices_retires.txt').read_text(encoding='utf-8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/346_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_346 : {N} contrôles réussis, {arith} égalités extraites ; neuf exercices, 36 questions, 45 figures ; objets, parts, groupes, restes, pages, bracelets et pièces vérifiés.')
