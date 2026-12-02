from pathlib import Path
import importlib.util,json,re,hashlib,math
from collections import Counter
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig332',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
R=sp.Rational
die=set(range(1,7));events=[set(),{6},{2,4,6},die]
eq(sorted(die),[1,2,3,4,5,6],'issues dé');eq([v for v in [1,2,3,3,4,5,6,7] if v not in die],[7],'numéro impossible');eq(Counter([1,2,3,3,4,5,6,7])[3],2,'doublon');eq(7 in die,False,'impossible');eq(4 in die,True,'possible');eq([len(e) for e in events],[0,1,3,6],'quatre groupes du dé')
eq([R(len(e),6) for e in events],[0,R(1,6),R(1,2),1],'ordre segment dé')
for a,b,m in [(8*4,32,'cartes'),(8+8,16,'rouges'),(8+8,16,'noires'),(R(16,32),R(1,2),'rouge moitié'),(R(8,32)<R(16,32),True,'cœur moins probable'),(1+3,4,'sac initial'),(R(1,4)<R(1,2),True,'rouge peu probable'),(3-1,2,'rouges à ajouter'),(3+3,6,'nouveau sac'),(R(3,6),R(1,2),'nouveau sac moitié'),(2+4,6,'sac cours'),(4>2,True,'violet plus probable'),(4+4,8,'exemple moitié cours'),(3+1,4,'gagnants roue'),(R(4,8),R(1,2),'lot moitié'),(3>1,True,'bonbon plus probable'),(500-10,490,'billets perdants'),(R(10,500)<R(1,2),True,'gagner peu probable'),(490>10,True,'perdre probable'),(6//2,3,'sac construit'),(3-1,2,'nouveaux verts'),(3+1,4,'nouveaux rouges'),(2<4,True,'moins vert que non vert'),(2+3+5,10,'synthèse total'),(2+3,5,'non noirs'),(R(5,10),R(1,2),'noir moitié'),(2<3<5<10,True,'ordre synthèse')]:eq(a,b,m)
eq(Counter(f.WHEEL),Counter(P=4,B=3,L=1),'inscriptions roue')
# Secteurs réellement dessinés : angles disjoints recouvrant exactement le disque.
ap=r'arc\[start angle=([0-9.]+),end angle=([0-9.]+),radius=1.8\]'
for k in ['roue_enonce','roue_corrige','inegale_enonce','inegale_corrige','cours_roue']:
 arcs=[tuple(map(sp.Rational,p)) for p in re.findall(ap,f.FIGURES[k])]
 eq(sum(b-a for a,b in arcs),360,'roue complète '+k);eq(arcs[0][0],0,'premier bord');eq(arcs[-1][1],360,'dernier bord')
 for (a,b),(aa,bb) in zip(arcs,arcs[1:]):eq(b,aa,'secteurs sans lacune ni chevauchement')
 if k.startswith('roue_'):eq([b-a for a,b in arcs],[45]*8,'huit secteurs égaux')
 else:eq(arcs[0][1]-arcs[0][0],45 if k=='cours_roue' else 90,'petit secteur');eq(arcs[1][1]-arcs[1][0]>180,True,'bleu plus de moitié')
# Compter les objets effectivement dessinés et les lettres dans chaque jeton.
circle=r'\\draw\[otNavy,fill=([^]]+),line width=.85pt\] \(([-\d.]+),([-\d.]+)\) circle \(.29\);'
for k,expected in [('cours_sac',{'yellow!45':2,'violet!25':4}),('sac_enonce',{'red!25':1,'blue!20':3}),('sac_corrige',{'red!25':3,'blue!20':3}),('construire_enonce',{'white':6}),('construire_corrige',{'green!35':3,'red!25':3}),('synthese_enonce',{'red!25':2,'green!35':3,'otNavy!12':5}),('synthese_corrige',{'red!25':2,'green!35':3,'otNavy!12':5})]:
 cs=re.findall(circle,f.FIGURES[k]);eq(Counter(c for c,x,y in cs),Counter(expected),'couleurs et nombres réels '+k)
 for i,(_,x,y) in enumerate(cs):
  for _,xx,yy in cs[i+1:]:eq(math.dist((float(x),float(y)),(float(xx),float(yy)))>.58,True,'jetons sans chevauchement')
dp=r'\\fill\[otNavy\] \(([-\d.]+),([-\d.]+)\) circle \(.055\);'
for k in ['de_enonce','de_corrige']:
 points=[tuple(map(float,p)) for p in re.findall(dp,f.FIGURES[k])];eq(len(points),21,'total des points du dé')
 for i in range(6):
  x=(i%3)*1.7;y=2.2-(i//3)*2.2
  eq(sum(abs(a-x)<.45 and abs(b-y)<.45 for a,b in points),i+1,'points de la face '+str(i+1))
# Positions des lettres réellement tracées sur le segment, arrondies à six décimales.
for k,expected in [('classer_corrige',[('A',0),('B',R(1,6)),('C',R(1,2)),('D',1)]),('synthese_corrige',[('A',R(2,10)),('B',R(3,10)),('C',R(5,10)),('D',1)])]:
 for label,q in expected:
  p=re.search(r'\\node\[text=otGreenDark\] at \(([-\d.]+),0.700000\) \{'+label+r'\};',f.FIGURES[k]);eq(p is not None,True,'lettre tracée '+label);eq(abs(float(p[1])-float(5*q))<1e-6,True,'position exacte '+label)
eq(f.FIGURES['tombola_enonce'].count('rectangle'),2,'deux groupes tombola');eq(R('0.12')/6,R(10,500),'largeur proportionnelle gagnants');eq(R('5.88')/6,R(490,500),'largeur proportionnelle perdants')
for k,ls in {'cartes_corrige':['16 rouges','16 noires','une chance sur deux'],'sac_corrige':['2 rouges','3 contre 3'],'roue_corrige':['4 secteurs gagnants','4 perdants'],'tombola_corrige':['490','peu probable'],'construire_corrige':['3 verts et 3 rouges'],'inegale_corrige':['plus d’une chance sur deux'],'certitudes_corrige':['Égalité des chances inconnue','Face plus probable','aucune certitude'],'synthese_corrige':['A : 2 ; B : 3 ; C : 5 ; D : 10','5 noirs et 5 non-noirs']}.items():
 for lab in ls:eq(lab in f.FIGURES[k],True,'valeur dessinée '+lab)
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq(f.G in t,False,'énoncé sans réponse verte ajoutée')
 if k.endswith('_corrige'):eq(f.G in t,True,'corrigé vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_333.txt','fiche_271.txt','exercices.txt']};arith=0
for t in texts.values():
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\times','*').replace(r'\div','/');ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=8,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4587,4589,4588,4590,4591,4592,4593,4595,4594,4601],'dix exercices progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'333':texts['cours_333.txt']}),('fiches',{'271':texts['fiche_271.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat].get(oid,{})),'correspondance '+oid)
  for a in Cmap[cat].get(oid,{}).values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(a['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),38,'38 figures')
meta=json.loads((D/'sauvegardes/332_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/332_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_332 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 38 figures.')
