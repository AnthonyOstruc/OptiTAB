from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig345',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
lp=r'\\draw\[(.*?)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def nodes(k):return [(c,int(z),float(x),float(y),v) for c,z,x,y,v in re.findall(np,f.FIGURES[k])]
def rects(k):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES[k])]
def lines(k):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(lp,f.FIGURES[k])]
texts={p:(D/p).read_text(encoding='utf-8') for p in ['cours_346.txt','fiche_284.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace('×','*').replace(r'\times','*'))
DATA={4716:(23,12,46,230,276),4717:(46,23,138,920,1058),4718:(125,14,500,1250,1750),4719:(308,25,1540,6160,7700),4720:(548,16,3288,5480,8768),4721:(217,30,0,6510,6510),4722:(32,24,128,640,768),4723:(245,18,1960,2450,4410),4724:(34,12,68,340,408)}
eq(f.DATA,{i:(a,b) for i,(a,b,u,t,r) in DATA.items()},'facteurs des exercices')
cases={'cours_234_16':(234,16,1404,2340,3744,True),'cours_125_24':(125,24,500,2500,3000,True),'fiche_234_16':(234,16,1404,2340,3744,True)}
for oid,(a,b,u,t,r) in DATA.items():
 cases[f'ex{oid}_corrige']=(a,b,u,t,r,True)
 if oid not in (4722,4723):cases[f'ex{oid}_enonce']=(a,b,u,t,r,False)
def row(ns,y):return sorted([(x,c,z,v) for c,z,x,yy,v in ns if yy==y and x>=0],key=lambda t:t[0])
for key,(a,b,u,t,r,corr) in cases.items():
 ns=nodes(key);eq(a*(b%10),u,'produit unités indépendant');eq(a*(b//10)*10,t,'produit dizaines indépendant');eq(u+t,r,'somme des lignes');eq(a*b,r,'produit entier indépendant');eq(10<=a<=999 and 10<=b<=99 and r<10000,True,'champ CE2')
 eq(''.join(v for x,c,z,v in row(ns,0)),str(a),'facteur du haut');eq(''.join(v for x,c,z,v in row(ns,-1.1)),str(b),'facteur du bas')
 for yy,num in [(0,a),(-1.1,b)]:
  for j,(x,c,z,v) in enumerate(reversed(row(ns,yy))):eq(x,4.5-1.5*j,'alignement des chiffres');eq((c,z),(f.B,22),'donnée bleue et lisible')
 eq([(x,v) for c,z,x,y,v in ns if y==1.8],[(0.,'M'),(1.5,'C'),(3.,'D'),(4.5,'U')],'rangs dans l’ordre')
 for yy,value in [(-2.6,u),(-3.8,t),(-5.25,r)]:
  rr=row(ns,yy)
  if corr:
   eq(''.join(v for x,c,z,v in rr),str(value),'produit ou somme réellement écrit '+key)
   for j,(x,c,z,v) in enumerate(reversed(rr)):eq(x,4.5-1.5*j,'rang de chaque chiffre réponse');eq((c,z),(f.G,22),'réponse verte et lisible')
  else:eq(rr,[],'ligne de réponse vide')
 eq(len(rects(key)),0 if corr else 12,'douze cases initiales, aucune réponse préremplie')
 if not corr:eq(f.G in f.FIGURES[key],False,'aucune correction dans l’énoncé')
 for yy in [-1.8,-4.5]:eq(sum(y==yy==yyy for c,x,y,xx,yyy in lines(key)),1,'trait de calcul physique')
 if corr:eq([(x,v) for c,z,x,y,v in ns if x==-2.8], [(-2.8,f'$\\times {b%10}$'),(-2.8,f'$\\times {b//10*10}$')],'sens des deux lignes indiqué')

for key,a,b,factor,result,cs in [('cours_unites',234,6,6,1404,[(3.,2),(1.5,2)]),('cours_dizaines',234,1,10,2340,[]),('ex4717_unites',46,3,3,138,[(3.,1)]),('ex4718_dizaines',125,1,10,1250,[]),('ex4720_unites',548,6,6,3288,[(3.,4),(1.5,2)])]:
 ns=nodes(key);eq(a*factor,result,'produit de l’étape isolée');eq(''.join(v for x,c,z,v in row(ns,-2.6)),str(result),'produit isolé écrit');eq(''.join(v for x,c,z,v in row(ns,-1.1)),str(factor),'facteur de l’étape isolée')
 eq([(x,int(v)) for c,z,x,y,v in ns if y==.8],cs,'retenues propres à cette multiplication')
 for x,value in cs:
  j=round((4.5-x)/1.5);eq((a%10**j)*b//10**j,value,'retenue vérifiée par le bloc inférieur');eq([(c,z) for c,z,xx,y,v in ns if xx==x and y==.8],[(f.G,13)],'petite retenue verte')
 for j,(x,c,z,v) in enumerate(reversed(row(ns,-2.6))):eq(x,4.5-1.5*j,'rang du produit isolé');eq(c,f.G,'produit isolé vert')

for key,count,value,left,corr in [('cours_groupes',16,234,10,True),('ex4722_enonce',24,32,20,False)]:
 rs=rects(key);eq(len(rs),2,'deux parties de groupes');a,b=rs;eq(a[1:3],(0.,0.),'origine de bande');eq(a[3],b[1],'bandes contiguës');eq(b[3],8.,'largeur totale');eq(abs(a[3]/8-left/count)<1e-6,True,'largeur proportionnelle aux groupes')
 dividers=[l for l in lines(key) if l[1]==l[3] and l[2]==0 and l[4]==1.6]
 eq(len(dividers),count-2,'chaque groupe réellement délimité')
 for j in range(1,count):
  if j==left:continue
  eq(sum(abs(x-8*j/count)<1e-6 for c,x,y,xx,yy in dividers),1,'séparations aux positions exactes')
 if corr:
  eq(left*value+(count-left)*value,count*value,'réunion des groupes');eq(any(v.replace(chr(92)+',','')==f'{left*value} + {(count-left)*value} = {count*value}' and c==f.G for c,z,x,y,v in nodes(key)),True,'somme verte réellement dessinée')
 else:eq(r'\times' in f.FIGURES[key],False,'opération du problème non dévoilée');eq(f.G in f.FIGURES[key],False,'aucun résultat de problème dévoilé')
rs=rects('ex4723_enonce');eq(len(rs),18,'dix-huit cartons réels');eq(sum(x<4 for c,x,y,xx,yy in rs),10,'dix cartons dans le premier groupe');eq(sum(x>4 for c,x,y,xx,yy in rs),8,'huit cartons dans le second groupe')
for i,(_,x,y,xx,yy) in enumerate(rs):
 for _,u,v,uu,vv in rs[i+1:]:eq(xx<u or uu<x or yy<v or vv<y,True,'cartons sans chevauchement')
eq(f.G in f.FIGURES['ex4723_enonce'] or r'\times' in f.FIGURES['ex4723_enonce'],False,'total et opération des cartons non révélés')

# Contrôle par décomposition et résultat global, indépendant du tracé et des retenues.
for a,b,u,t,r in list(DATA.values())+[(234,16,1404,2340,3744),(125,24,500,2500,3000)]:
 eq(sum(int(c)*10**j*(b%10) for j,c in enumerate(str(a)[::-1])),u,'produit des unités par rangs');eq(sum(int(c)*10**j*(b//10)*10 for j,c in enumerate(str(a)[::-1])),t,'produit des dizaines par rangs')
for a,b in [(500*16,8000),(600*16,9600),(140*30,4200),(217*3,651),(651*10,6510),(800-768,32),(768+32,800),(4410+90,4500),(68+34,102),(34*10,340),(34*20,680)]:eq(a,b,'réponse annexe')
eq(8000<8768<9600,True,'encadrement exercice 4720');eq(2340<3744<4680,True,'encadrement cours');eq(340<408<680,True,'encadrement synthèse');eq(102==34*12,False,'erreur de Lina')
arith=0;atom=r'(?:\d+|…|\([0-9\s+*−…-]+\))';expr=atom+r'(?:\s*[+*−-]\s*'+atom+r')*'
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])('+expr+r')\s*=\s*('+expr+r')',plain(t)):
  if '…' in a+b:continue
  a=a.replace('−','-');b=b.replace('−','-');av=sp.sympify(a);bv=sp.sympify(b);eq(av,bv,'égalité extraite '+a+'='+b);eq(0<=av<=10000,True,'champ numérique CE2');arith+=1
eq(arith>=100,True,'égalités extraites')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4716,4725)),'neuf identifiants conservés')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions détaillées');eq(b.count('::: methode'),4,'quatre méthodes');eq(b.count('::: resultat'),4,'quatre résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois champs v1')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for cat,docs in [('cours',{'346':texts['cours_346.txt']}),('fiches',{'284':texts['fiche_284.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat][oid]),'images appelées '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(15<len(v['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),47,'47 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'));eq({e['id'] for e in meta['exercices']},set(ids),'identifiants d’origine');eq((D/'exercices_retires.txt').read_text(encoding='utf-8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/345_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_345 : {N} contrôles réussis, {arith} égalités extraites ; neuf exercices, 36 questions, 47 figures ; lignes de produits, rangs, sommes et retenues isolées contrôlés.')
