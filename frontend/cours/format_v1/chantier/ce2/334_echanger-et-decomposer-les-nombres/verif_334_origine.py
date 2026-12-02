from pathlib import Path
import importlib.util,json,re,hashlib,math
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig334',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
def number(a):return sum(x*w for x,w in zip(a,[1000,100,10,1]))
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_335.txt','fiche_273.txt','exercices.txt']}
# Valeurs indépendantes de la génération des figures et du texte.
cases=[(3447,[[2,14,3,17],[2,14,4,7],[3,4,4,7],[0,34,0,47],[0,0,344,7]]),
 (4256,[[3,12,4,16],[3,12,5,6],[4,2,5,6],[0,0,425,6]]),
 (6082,[[6,0,8,2],[0,60,8,2],[0,60,0,82],[0,0,608,2]]),
 (4700,[[4,7,0,0],[0,47,0,0],[0,0,470,0]]),
 (2350,[[0,0,235,0],[0,23,0,50],[0,23,5,0]]),
 (7462,[[7,4,6,2],[0,74,0,62],[0,0,746,2]]),
 (5018,[[5,0,1,8],[4,10,1,8],[5,0,0,18],[0,0,501,8]]),
 (8000,[[8,0,0,0],[7,10,0,0],[7,9,10,0],[0,80,0,0],[0,0,800,0]]),
 (7990,[[7,9,9,0]]),(2648,[[0,26,0,48],[2,6,4,8],[1,16,4,8]]),
 (2848,[[0,28,0,48]]),(3405,[[3,4,0,5],[0,34,0,5],[0,33,0,105],[0,33,10,5],[0,0,340,5]]),
 (4735,[[4,7,3,5],[0,47,0,35],[0,0,473,5]])]
for total,rows in cases:
 for row in rows:
  eq(number(row),total,'conservation de la quantité')
  for v in row:eq(v>=0,True,'pas de groupe négatif')
for value in [3447,4256,6082,4700,2350,7462,5018,8000,7990,2648,2848,3405,4735,10000]:
 for size in [10,100,1000]:
  q,r=divmod(value,size);eq(q*size+r,value,'recomposition');eq(0<=r<size,True,'reste trop petit pour un groupe')
eq(8000-10,7990,'retrait dizaine');eq(2648+200,2848,'réserve');eq(7462//100%10,4,'chiffre centaines');eq(7462//100,74,'nombre centaines');eq(4735//100%10,7,'chiffre cours');eq(4735//100,47,'groupes cours');eq(3405-3300,105,'reste non canonique')
for need,qty,missing,left in [(1260,13,60,40),(1465,15,65,35),(1300,13,0,0),(1400,14,0,0)]:
 eq(math.ceil(need/100),qty,'minimum de lots')
 eq(qty*100-need,left,'reste après usage')
 eq(need%100,missing,'partie à couvrir')
 eq(all(k*100<need for k in range(qty)),True,'aucun achat plus petit ne suffit')
# Relecture des valeurs dessinées dans les tableaux : nœuds numériques aux centres des cellules.
def rows_drawn(key):
 coords=re.findall(r'\\node\[text=[^]]+\] at \(([-\d.]+),([-\d.]+)\) \{(\d+)\};',f.FIGURES[key]);out={}
 for x,y,v in coords:
  x,y=float(x),float(y)
  if any(abs(x-j*1.55)<1e-6 for j in range(4)) and abs(y/2.3-round(y/2.3))<1e-6:
   out.setdefault(y,{})[round(x/1.55)]=int(v)
 return [[row[j] for j in range(4)] for _,row in sorted(out.items(),reverse=True) if len(row)==4]
for key,expected,total in [
 ('cours_echanges',[[2,14,3,17],[2,14,4,7],[3,4,4,7]],3447),
 ('fiche_echanges',[[2,14,3,17],[3,4,4,7]],3447),
 ('zero_corrige',[[6,0,8,2]],6082),('ouvrir_corrige',[[5,0,1,8],[4,10,1,8]],5018),
 ('reserve_corrige',[[0,26,0,48],[2,6,4,8]],2648)]:
 eq(rows_drawn(key),expected,'valeurs réellement dessinées '+key)
 for row in rows_drawn(key):eq(number(row),total,'quantité de la figure')
eq(rows_drawn('retirer_corrige'),[[8,0,0,0],[7,9,10,0],[7,9,9,0]],'étapes du retrait réellement dessinées')
for row,want in zip(rows_drawn('retirer_corrige'),[8000,8000,7990]):eq(number(row),want,'quantités successives du retrait')
# Collection : chaque carré représente effectivement un groupe de la colonne.
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
for key in ['collection_enonce','collection_corrige']:
 rs=[(c,*map(float,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rp,f.FIGURES[key])]
 eq(len(rs),35,'groupes dessinés')
 for j,want in enumerate([3,12,4,16]):eq(sum(abs((x+xx)/2-j*1.75)<.3 for c,x,y,xx,yy in rs),want,'groupes du bon rang')
 for i,(c,x,y,xx,yy) in enumerate(rs):
  eq(xx>x and yy>y,True,'carré non dégénéré')
  for cc,a,b,aa,bb in rs[i+1:]:eq(min(xx,aa)<=max(x,a) or min(yy,bb)<=max(y,b),True,'carrés sans chevauchement')
eq(len(re.findall(rp,f.FIGURES['cours_relations'])),33,'trois groupes de dix remplacés par un groupe')
eq('1 200' in f.FIGURES['lots_enonce'],False,'le premier calcul reste à chercher dans l’énoncé')
eq('12 lots : ? feuilles' in f.FIGURES['lots_enonce'],True,'case de recherche du premier calcul')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq(f.G in t,False,'réponse verte absente de l’énoncé')
 if k.endswith('_corrige'):eq(f.G in t,True,'correction verte')
for k,values in {'cours_decompositions':['3 M + 4 C + 4 D + 7 U','34 C + 47 U','344 D + 7 U'],'cours_groupes':['47 centaines et 35 unités','473 dizaines et 5 unités'],'taille_corrige':['47 centaines = 470 dizaines','235 dizaines = 23 C + 50 U'],'chiffre_corrige':['74 C + 62 U','746 D + 2 U'],'lots_corrige':['13 lots ; 40 feuilles restantes'],'noe_corrige':['34 C + 5 U','33 C + 105 U','33 C + 10 D + 5 U']}.items():
 for v in values:eq(v in f.FIGURES[k],True,'libellé exact '+k)
arith=0
for t in texts.values():
 for m in re.findall(r'\$+([^$]+)\$+',t):
  z=m.strip().replace(r'\,','').replace(r'\times','*');ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=15,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4617,4626)),'neuf exercices progressifs')
for header in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+header+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubrique importable '+header)
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'335':texts['cours_335.txt']}),('fiches',{'273':texts['fiche_273.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat].get(oid,{})),'correspondance '+oid)
  for a in Cmap[cat].get(oid,{}).values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(a['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),37,'37 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/334_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_334 : {N} contrôles réussis, {arith} calculs extraits ; 9 exercices, 36 questions et 37 figures.')
