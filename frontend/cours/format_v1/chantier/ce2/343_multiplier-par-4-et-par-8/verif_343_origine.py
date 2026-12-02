from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig343',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={p:(D/p).read_text(encoding='utf-8') for p in ['cours_344.txt','fiche_282.txt','exercices.txt']}
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
lp=r'\\draw\[(.*?)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def nodes(k):return [(c,int(z),float(x),float(y),v) for c,z,x,y,v in re.findall(np,f.FIGURES[k])]
def rects(k):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES[k])]
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace('×','*').replace(r'\times','*'))

chains={'cours_45_4':(45,2,True),'cours_27_8':(27,3,True),'fiche_27_8':(27,3,True)}
groups={}
expected={4698:('groupes',18,2),4699:('chaine',16,2),4700:('chaine',13,3),4701:('chaine',37,2),4702:('chaine',125,3),4703:('chaine',26,2),4704:('groupes',28,2),4705:('groupes',75,3),4706:('chaine',23,2)}
eq(f.SPECS,expected,'quantités prévues et étapes de chaque exercice')
for oid,(kind,a,steps) in expected.items():
 for corr,tag in [(False,'enonce'),(True,'corrige')]:
  (chains if kind=='chaine' else groups)[f'ex{oid}_{tag}']=(a,steps,corr)
for k,a,steps in [('ex4699_centaines',75,2),('ex4700_quatre_huit',25,3),('ex4701_prolongement',37,3),('ex4706_prolongement',23,3)]:chains[k]=(a,steps,True)
for key,(a,steps,corr) in chains.items():
 ns=nodes(key);rs=rects(key);eq(len(rs),steps+1,'une case par étape')
 for j in range(steps+1):
  y=-2.1*j;c=f.G if corr and j>0 else f.B;v=f.fmt(a*2**j) if j==0 or corr else '?'
  eq([(co,z,t) for co,z,x,yy,t in ns if x==0 and abs(yy-y)<1e-6],[(c,20,v)],'valeur et couleur réellement dessinées '+key)
  label=('Départ' if j==0 else f'Double {j}') if key=='ex4701_enonce' else f'{2**j} fois'
  eq([(co,t) for co,z,x,yy,t in ns if x==-2.7 and abs(yy-y)<1e-6],[(f.B,label)],'repère réellement indiqué')
  rr=rs[j];eq(rr[0].split(',')[0],c,'couleur de case');eq(abs(rr[1]+1)<1e-6 and abs(rr[3]-1)<1e-6,True,'largeur de case');eq(abs(rr[2]-(y-.45))<1e-6 and abs(rr[4]-(y+.45))<1e-6,True,'position et hauteur de case')
  if j>0:eq(a*2**j,2*(a*2**(j-1)),'chaque étape double la précédente')
 ls=[(co,*map(float,[x,y,xx,yy])) for co,x,y,xx,yy in re.findall(lp,f.FIGURES[key])]
 eq(len(ls),steps,'deux ou trois flèches physiques')
 for j,(co,x,y,xx,yy) in enumerate(ls):
  eq(x==xx==0,True,'flèche dans son couloir central');eq(abs(y-(-2.1*j-.62))<1e-6 and abs(yy-(-2.1*j-1.48))<1e-6,True,'flèche hors des cases');eq('Stealth' in co,True,'sens visible')
  eq([(co,t) for co,z,nx,ny,t in ns if nx==1.05 and abs(ny-(-2.1*j-1.05))<1e-6],[(f.B,r'$\times 2$')],'opération de chaque flèche')
 eq(a*2**steps<=10000,True,'champ CE2')
 if not corr:eq(sum(t=='?' for co,z,x,y,t in ns),steps,'tous les doubles à chercher');eq(f.G in f.FIGURES[key],False,'aucune correction dans l’énoncé')
 if key=='ex4701_enonce':eq('4 fois' in f.FIGURES[key] or r'$\times$ 4' in f.FIGURES[key],False,'facteur à inférer non révélé')

for key,(a,steps,corr) in groups.items():
 ns=nodes(key);rs=rects(key);eq(len(rs),sum(2**j for j in range(steps+1)),'nombre réel de groupes')
 eq([y for c,z,x,y,t in ns if t.startswith('Chaque groupe')],[2.25],'titre au-dessus des colonnes')
 eq([y for c,z,x,y,t in ns if t=='Total'],[1.15],'total sur une ligne distincte du titre')
 for j in range(steps+1):
  count=2**j;y=-2.2*j;rows=2 if count==8 else 1;cy=y-.47*(rows-1)
  vals=[(co,z,t) for co,z,x,yy,t in ns if x==6.05 and abs(yy-cy)<1e-6]
  eq(vals,[(f.G if corr and j>0 else f.B,20,str(a*count) if j==0 or corr else '?')],'total de chaque étage')
  actual=[(co,z,x,yy,t) for co,z,x,yy,t in ns if 0<x<5.2 and (abs(yy-y)<1e-6 or (rows==2 and abs(yy-(y-.94))<1e-6))]
  eq(len(actual),count,'contenu répété dans chaque groupe')
  eq([t for co,z,x,yy,t in actual],[str(a)]*count,'même quantité connue dans chaque groupe')
  for p,(co,z,x,yy,t) in enumerate(actual):
   eq(abs(x-((p%4)*1.35+.54))<1e-6 and abs(yy-(y-(p//4)*.94))<1e-6,True,'carte à sa place')
   eq(z,16,'contenu de groupe lisible')
  eq(sum(int(t) for co,z,x,yy,t in actual),a*count,'quantité totale représentée')
 # Les rectangles sont séparés horizontalement ou verticalement.
 for j,(_,x,y,xx,yy) in enumerate(rs):
  eq(abs(xx-x-1.08)<1e-6 and abs(yy-y-.7)<1e-6,True,'taille de groupe')
  for _,u,v,uu,vv in rs[j+1:]:eq(xx<u or uu<x or yy<v or vv<y,True,'groupes sans chevauchement')
 if not corr:eq(f.G in f.FIGURES[key],False,'totaux inconnus sans vert')

# Objets réellement dessinés : 1, 2, 4, 8 sachets de trois, soit 45 jetons sur quatre étages.
dp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(\.070000\);'
ds=[(c.split(',')[0],float(x),float(y)) for c,x,y in re.findall(dp,f.FIGURES['cours_sachets'])]
eq(len(ds),45,'45 jetons présents sur les quatre étages')
for j in range(4):
 y=-2.3*j;k=2**j
 dots=[(c,x,yy) for c,x,yy in ds if abs(yy-y)<1e-6 or(k==8 and abs(yy-(y-1))<1e-6)]
 eq(len(dots),k*3,'jetons de chaque étape');eq(sum(c==f.G for c,x,yy in dots),0 if j==0 else k*3//2,'moitié ajoutée en vert')
for i,(c,x,y) in enumerate(ds):
 for cc,xx,yy in ds[i+1:]:eq((x-xx)**2+(y-yy)**2>.08,True,'jetons concrets séparés')
eq(len(rects('cours_sachets')),15,'quinze sachets réels sur les quatre étages')

# Contrôle indépendant des séries et résultats annexes.
for a,steps,sequence in [(45,2,[45,90,180]),(27,3,[27,54,108,216]),(16,2,[16,32,64]),(35,2,[35,70,140]),(75,2,[75,150,300]),(13,3,[13,26,52,104]),(25,3,[25,50,100,200]),(45,3,[45,90,180,360]),(37,3,[37,74,148,296]),(125,3,[125,250,500,1000]),(250,2,[250,500,1000]),(1200,2,[1200,2400,4800]),(26,2,[26,52,104]),(28,2,[28,56,112]),(75,3,[75,150,300,600]),(23,3,[23,46,92,184])]:
 eq([a*2**j for j in range(steps+1)],sequence,'chaîne indépendante')
for a,b in [(19+19,38),(38+19,57),(38+38,76),(108*2,216),(6*4,24),(8*40,320),(0*4,0),(0*8,0),(4*8,32),(8*30,240),(112//2,56),(600+100,700),(23*2+23,69),(23*4,92),(23*8,184)]:eq(a,b,'réponse annexe')
eq(23*2+23==23*4,False,'erreur de Lina');eq(125*8,250*4,'regroupement par deux');eq(148*2,100*2+48*2,'double décomposé')
arith=0
atom=r'(?:\d+|…|\([0-9\s+*−…-]+\))';expr=atom+r'(?:\s*[+*−-]\s*'+atom+r')*'
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])('+expr+r')\s*=\s*('+expr+r')',plain(t)):
  if '…' in a+b:continue
  a=a.replace('−','-');b=b.replace('−','-');av=sp.sympify(a);bv=sp.sympify(b)
  eq(av,bv,'égalité extraite '+a+'='+b);eq(0<=av<=10000,True,'champ CE2');arith+=1
eq(arith>=100,True,'suffisamment de calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4698,4707)),'neuf identifiants conservés dans l’ordre')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions détaillées');eq(b.count('::: methode'),4,'quatre méthodes');eq(b.count('::: resultat'),4,'quatre résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois champs v1')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for cat,docs in [('cours',{'344':texts['cours_344.txt']}),('fiches',{'282':texts['fiche_282.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat][oid]),'images appelées '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(v['alt'])<=255,True,'alternative')
ns=nodes('ex4702_regroupement');rs=rects('ex4702_regroupement')
eq(sum(v=='125' and c==f.B for c,z,x,y,v in ns),8,'huit quantités 125 données')
eq(sum(v=='250' and c==f.G for c,z,x,y,v in ns),4,'quatre quantités 250 complétées')
blue=[r for r in rs if r[0].split(',')[0]==f.B];green=[r for r in rs if r[0].split(',')[0]==f.G]
eq(len(blue),8,'huit petites cartes');eq(len(green),4,'quatre cadres de paires')
for _,x,y,xx,yy in green:eq(sum(x<u<uu<xx and y<v<vv<yy for _,u,v,uu,vv in blue),2,'deux cartes par cadre')
for j in range(4):
 row=rs[j*3:j*3+3]
 eq([r[0].split(',')[0] for r in row],[f.G,f.B,f.B],'fond de paire avant les deux cartes : objets visibles')
eq(8*125,1000,'total avant regroupement');eq(4*250,1000,'total conservé après regroupement')
eq(len(f.FIGURES)-len(f.NOUVELLES),47,'47 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants d’origine');eq(re.findall(r'^\s*\d+', (D/'exercices_retires.txt').read_text(encoding='utf-8'),re.M),[],'aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/343_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_343 : {N} contrôles réussis, {arith} égalités extraites ; neuf exercices, 36 questions et 47 figures vérifiés.')
