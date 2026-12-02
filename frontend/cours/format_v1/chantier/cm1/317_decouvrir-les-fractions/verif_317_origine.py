from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig317',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
R=sp.Rational
for a,b,whole,rest in [(13,5,2,3),(17,6,2,5),(11,4,2,3),(7,5,1,2),(9,4,2,1),(17,5,3,2),(23,6,3,5),(16,3,5,1),(7,4,1,3),(23,4,5,3)]:
 eq(divmod(a,b),(whole,rest),'paquets et reste');eq(R(a,b),whole+R(rest,b),'décomposition exacte');eq(whole<R(a,b)<whole+1,True,'encadrement');eq(R(a,b),a*R(1,b),'fraction multiple de part unitaire')
for a,b,v in [(12,4,3),(15,5,3),(0,5,0),(12,12,1),(10,5,2),(8,4,2)]:eq(R(a,b),v,'fraction entière')
eq(3<R(12,4)<4,False,'proposition fausse d’Inès');eq(3<=R(12,4)<4,True,'encadrement avec égalité');eq(3+R(2,5)==R(5,5),False,'erreur de recomposition signalée')
eq(8-3,5,'reste disque');eq(5-2,3,'reste cinquièmes');eq(4+4+1,9,'neuf quarts');eq(7-4,3,'galettes restantes');eq(3*4,12,'quarts restants');eq(12//4,3,'quarts par enfant');eq(4*7,7*4,'partage total');eq(20//4,5,'frise quart');eq(20-5,15,'frise blanche');eq(R(15,20),R(3,4),'même zone');eq(2//2,1,'demi A');eq(12//4,3,'quart B');eq(12//2,6,'demi B');eq(1<3,True,'comparaison aires');eq(6>3,True,'comparaison même unité');eq(5*4+3,23,'ruban');eq(R(8,4),2,'erreur de Noé')
for a,b,sgn in [(9,8,1),(5,6,-1),(12,12,0),(20,19,1),(2,5,-1),(5,5,0),(8,5,1)]:eq(sp.sign(R(a,b)-1),sgn,'comparaison à un')

# Contrôle des surfaces réellement colorées dans le TikZ final.
rect=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def colored(k):return [(c,*map(float,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rect,f.FIGURES[k])]
for k,count,total in [('cours_sixiemes',5,R(5,6)),('cours_treize',13,R(13,5)),('cours_decomposer',17,R(17,6)),('fiche_cinquiemes',3,R(3,5)),('depasser_enonce',9,R(9,4)),('depasser_corrige',9,R(9,4)),('recomposer_corrige',17,R(17,5)),('encadrer_corrige',11,R(11,4))]:
 rr=colored(k);eq(len(rr),count,'parts réellement colorées '+k)
 area=sum((xx-x)*(yy-y) for c,x,y,xx,yy in rr);eq(abs(area/(5.2*.65)-float(total))<2e-6,True,'aire exacte '+k)
 eq(len({(x,y) for c,x,y,xx,yy in rr}),len(rr),'aucune part dupliquée')
for k,n in [('lire_enonce',3),('lire_corrige',3)]:
 arcs=re.findall(r'\\fill\[([^]]+)\] \(0,0\)--\((\d+):1.25\) arc \((\d+):(\d+):1.25\)--cycle;',f.FIGURES[k]);eq(len(arcs),n,'secteurs colorés')
 for c,a,b,z in arcs:eq(int(a),int(b),'origine arc');eq(int(z)-int(a),45,'angle secteur')
 eq(len(re.findall(r'\\draw\[otNavy,line width=.8pt\] \(0,0\)--',f.FIGURES[k])),8,'huit rayons')
for k in ['unites_enonce','unites_corrige']:
 boxes=re.findall(r'\\draw\[otNavy,line width=.75pt\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);',f.FIGURES[k]);eq(len(boxes),14,'deux plus douze carreaux')
 for a,b,c,d in boxes:eq(abs(float(c)-float(a)-.65)<1e-6,True,'même largeur');eq(abs(float(d)-float(b)-.65)<1e-6,True,'même hauteur')
eq(len(colored('unites_corrige')),4,'un plus trois carreaux colorés')
eq(len(colored('frise_corrige')),5,'cinq carreaux peints')
eq(len(colored('colorier_corrige')),4,'deux fois deux cases')
eq(len(colored('construire_corrige')),23,'vingt-trois reports de quart')
eq(R(18,10)*R(12,10),R(36,10)*R(12,10)/2,'aires égales rectangle et triangles cours')
for k,t in f.FIGURES.items():
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé vert')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')

texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_318.txt','fiche_256.txt','exercices.txt']};arith=0
for n,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte sans caractère corrompu')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  if m in [r'3<\frac{12}{4}<4',r'3+\frac{2}{5}=\frac{5}{5}']:continue # propositions explicitement fausses, contrôlées ci-dessus
  z=m.replace(r'\times','*').replace(r'\div','/').replace(r'\leq','≤')
  for _ in range(4):z=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
  ps=re.split(r'(=|<|>|≤)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y,'≤':x<=y}[op]),True,'formule extraite '+m);arith+=1
eq(arith>=75,True,'calculs extraits du contenu')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4362,4363,4365,4366,4368,4369,4370,4373,4376,4374],'progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
eq(len(blocks),10,'dix exercices')
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques v1')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'318':texts['cours_318.txt']}),('fiches',{'256':texts['fiche_256.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),41,'quarante et une figures')
meta=json.loads((D/'sauvegardes/317_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/317_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_317 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 41 figures.')
