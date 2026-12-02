from pathlib import Path
import importlib.util,json,re,hashlib,itertools,math
from collections import Counter
import sympy as sp
D=Path(__file__).resolve().parent;s=importlib.util.spec_from_file_location('fig333',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f);N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def number(a):return sum(v*w for v,w in zip(a,[1000,100,10,1]))
def words(v):
 small=['zéro','un','deux','trois','quatre','cinq','six','sept','huit','neuf','dix','onze','douze','treize','quatorze','quinze','seize']
 if v<17:return small[v]
 if v<20:return 'dix-'+small[v-10]
 if v<70:
  a,b=divmod(v,10);t=['','','vingt','trente','quarante','cinquante','soixante'][a];return t+('-et-un' if b==1 else '-'+small[b] if b else '')
 if v<80:return 'soixante-'+('et-' if v==71 else '')+words(v-60)
 if v==80:return 'quatre-vingts'
 if v<100:return 'quatre-vingt-'+words(v-80)
 if v<1000:
  a,b=divmod(v,100);return (small[a]+'-' if a>1 else '')+'cent'+('s' if a>1 and not b else '')+('-'+words(b) if b else '')
 a,b=divmod(v,1000);return (words(a)+'-' if a>1 else '')+'mille'+('-'+words(b) if b else '')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_334.txt','fiche_272.txt','exercices.txt']};full='\n'.join(texts.values())
for v,w in [(3527,'trois-mille-cinq-cent-vingt-sept'),(4076,'quatre-mille-soixante-seize'),(4706,'quatre-mille-sept-cent-six'),(5009,'cinq-mille-neuf'),(6240,'six-mille-deux-cent-quarante'),(6200,'six-mille-deux-cents'),(7080,'sept-mille-quatre-vingts'),(7081,'sept-mille-quatre-vingt-un'),(71,'soixante-et-onze'),(80,'quatre-vingts'),(81,'quatre-vingt-un'),(90,'quatre-vingt-dix'),(10000,'dix-mille'),(4205,'quatre-mille-deux-cent-cinq'),(1060,'mille-soixante'),(7008,'sept-mille-huit'),(9120,'neuf-mille-cent-vingt'),(2480,'deux-mille-quatre-cent-quatre-vingts'),(6003,'six-mille-trois'),(6030,'six-mille-trente'),(2408,'deux-mille-quatre-cent-huit'),(8049,'huit-mille-quarante-neuf'),(4002,'quatre-mille-deux'),(1208,'mille-deux-cent-huit'),(1218,'mille-deux-cent-dix-huit'),(2058,'deux-mille-cinquante-huit'),(6034,'six-mille-trente-quatre'),(6304,'six-mille-trois-cent-quatre'),(6340,'six-mille-trois-cent-quarante')]:
 eq(words(v),w,'écriture française '+str(v));eq(w in full,True,'nom présent '+w)
for digits,result in [([3,5,2,7],3527),([4,0,7,6],4076),([4,7,0,6],4706),([4,2,0,5],4205),([7,0,0,8],7008),([1,0,6,0],1060),([9,1,2,0],9120),([6,0,0,3],6003),([2,4,0,8],2408),([5,7,2,6],5726),([5,2,7,6],5276),([5,8,2,6],5826),([8,0,4,9],8049),([8,4,0,9],8409),([1,2,0,8],1208),([1,2,1,8],1218),([6,0,3,4],6034),([6,3,0,4],6304),([6,3,4,0],6340)]:eq(number(digits),result,'valeurs de rang')
eq(5726+100,5826,'centaine ajoutée');eq(1208+10,1218,'dizaine ajoutée');eq(3999+1,4000,'passage millier');eq(9999+1,10000,'passage dix-mille');eq(10*1000,10000,'dix milliers');eq(3998-1,3997,'précédent');eq(list(range(3998,4003)),[3998,3999,4000,4001,4002],'suite')
poss=sorted(int(''.join(p)) for p in itertools.permutations('0258') if p[0]!='0');eq(min(poss),2058,'minimum de tous les arrangements autorisés');eq(max(poss),8520,'maximum de tous les arrangements');eq(2085 in poss,True,'autre réponse');eq(len(poss),18,'tous les nombres de quatre chiffres');eq(Counter('2058'),Counter('0258'),'cartes une fois')
# Rectangles réellement dessinés : une pièce principale par cube, plaque, barre ou unité.
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def rectangles(k):return [(c,*map(float,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rp,f.FIGURES[k])]
for k,counts in [('cours_collection',[3,5,2,7]),('lire_enonce',[4,2,0,5]),('lire_corrige',[4,2,0,5]),('construire_corrige',[8,0,4,9]),('livres_enonce',[1,2,0,8]),('livres_corrige',[1,2,1,8])]:
 rs=rectangles(k);eq(len(rs),sum(counts),'nombre de pièces '+k)
 for j,wanted in enumerate(counts):eq(sum(abs((x+xx)/2-j*1.7)<1e-6 for c,x,y,xx,yy in rs),wanted,'pièces au bon rang')
 for c,x,y,xx,yy in rs:eq(xx>x and yy>y,True,'pièce non dégénérée')
bp=r'\\filldraw\[draw=([^,]+),fill=[^]]+\] \(([-\d.]+),([-\d.]+)\) circle \(.11\);'
for k,counts in [('fiche_collection',[3,5,2,7]),('mots_corrige',[7,0,0,8]),('lettres_enonce',[6,0,0,3]),('lettres_corrige',[2,4,0,8]),('corriger_enonce',[6,3,0,4]),('corriger_corrige',[6,0,3,4]),('cours_dixmille',[1,0,0,0,0])]:
 ps=[(c,float(x),float(y)) for c,x,y in re.findall(bp,f.FIGURES[k])];eq(len(ps),sum(counts),'nombre de billes '+k)
 for j,wanted in enumerate(counts):eq(sum(abs(x-j*1.5)<1e-6 for c,x,y in ps),wanted,'billes au bon rang')
 for i,(_,x,y) in enumerate(ps):
  for _,xx,yy in ps[i+1:]:eq(math.dist((x,y),(xx,yy))>.22,True,'billes séparées')
for k in ['mots_enonce','construire_enonce']:eq(len(re.findall(bp,f.FIGURES[k])),0,'support vierge avant réponse')
for k,labels in {'suite_corrige':['4 000','4 001','4 002','10 000'],'cartes_corrige':['Le plus petit nombre','Le plus grand nombre'],'cours_dixmille':['10 000 : dix-mille'],'corriger_corrige':['6 034 : le 3 vaut 30']}.items():
 for lab in labels:eq(lab in f.FIGURES[k],True,'étiquette dessinée '+lab)
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq(f.G in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq(f.G in t,True,'corrigé vert')
arith=0
for t in texts.values():
 for m in re.findall(r'\$+([^$]+)\$+',t):
  z=m.strip().replace(r'\,','').replace(r'\times','*');ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=10,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4608,4617)),'neuf exercices progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'334':texts['cours_334.txt']}),('fiches',{'272':texts['fiche_272.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat].get(oid,{})),'correspondance '+oid)
  for a in Cmap[cat].get(oid,{}).values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(a['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),37,'37 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'tous les identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/333_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_333 : {N} contrôles réussis, {arith} calculs extraits ; 9 exercices, 36 questions et 37 figures.')
