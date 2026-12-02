from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig318',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
R=sp.Rational
for a,b,c,d in [(7,4,1,R(3,4)),(9,4,2,R(1,4)),(8,3,2,R(2,3)),(57,10,5,R(7,10)),(37,10,3,R(7,10)),(13,4,3,R(1,4)),(11,4,2,R(3,4)),(48,20,2,R(8,20))]:eq(R(a,b),c+d,'écriture entière et fraction')
eq(R(7,4),2-R(1,4),'cours même point');eq(R(9,4),3-R(3,4),'B autre écriture');eq(R(8,3),3-R(1,3),'D autre écriture');eq(R(3,2),R(6,4),'moitiés dans graduations en quarts')
for a,b,c,d in [(3,4,6,8),(7,2,28,8),(3,2,9,6),(3,2,15,10),(3,2,6,4),(5,4,10,8),(7,4,21,12),(5,6,10,12),(11,4,55,20),(48,20,12,5)]:eq(R(a,b),R(c,d),'fractions égales')
eq([R(a,b)==R(3,2) for a,b in [(2,3),(5,4),(9,6),(15,10),(6,4)]],[False,False,True,True,True],'choix de fractions égales')
for a,b,op,c,d in [(3,7,'<',5,7),(5,6,'>',5,8),(5,12,'<',5,8),(7,4,'>',19,12),(5,4,'>',9,8)]:eq(R(a,b)<R(c,d) if op=='<' else R(a,b)>R(c,d),True,'comparaison justifiée')
eq(sorted([R(4,5),R(1,5),R(7,5),R(1)]),[R(1,5),R(4,5),R(1),R(7,5)],'rangement avec unité')
for a,b,c,d,rn,rd,sign in [(4,9,2,9,6,9,1),(7,8,3,8,4,8,-1),(1,2,3,8,7,8,1),(3,8,2,8,5,8,1),(2,5,3,5,1,1,1),(1,4,1,4,1,2,1),(1,2,1,2,1,1,1),(3,2,7,4,13,4,1),(7,10,4,10,3,10,-1),(1,1,2,9,7,9,-1),(5,6,1,12,9,12,-1),(11,4,7,20,48,20,-1),(12,6,7,6,5,6,-1),(5,6,1,3,3,6,-1),(1,2,1,4,3,4,1),(1,1,3,4,1,4,-1)]:
 eq(R(a,b)+sign*R(c,d),R(rn,rd),'opération exacte');eq(b%d==0 or d%b==0,True,'dénominateurs multiples connus')
eq(R(5,9)+R(4,9),1,'complément');eq(R(7,6)+R(2,6)+R(3,6),2,'total tartes');eq(7+2+3,12,'parts tartes');eq(R(9,6)>1,True,'plus de la moitié du stock de deux tartes');eq(12//3,4,'tiers de douze œufs');eq(500//10,50,'dixième farine');eq(10*50,500,'vérification farine');eq(R(10,4),R(5,2),'quart de dix mètres');eq(4*R(5,2),10,'total corde');eq(R(30,5),6,'cours cinquième de trente');eq(24//2,12,'moitié ruban');eq(24//4,6,'quart ruban');eq(24-12-6,6,'reste ruban');eq(12-6,6,'Nadia après don');eq(6+6,12,'Chloé après don');eq(6+6+12,24,'ruban total conservé');eq(R(1,4)+R(1,4)+R(1,2),1,'fractions après don');eq(12-11,1,'quart manquant');eq(11+2,13,'prolongement segment')

nodepat=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
dotpat=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(([^)]+)\);'
def dots(k):return [(c,float(x),float(y),r) for c,x,y,r in re.findall(dotpat,f.FIGURES[k])]
def nodes(k):return [(c,float(x),float(y),t) for c,x,y,t in re.findall(nodepat,f.FIGURES[k])]
# Points réellement placés : abscisses vérifiées avec une origine et une unité indépendantes.
for k,expected in [('lire_enonce',[(R(3,4)*R(56,30),0),(R(9,4)*R(56,30),0)]),('lire_corrige',[(R(3,4)*R(56,30),0),(R(9,4)*R(56,30),0)]),('placer_corrige',[(R(2,3)*R(56,30),0),(R(8,3)*R(56,30),0),(R(7,10)*R(56,10),R(-36,10)),(R(7,10)*R(56,10),R(-72,10))])]:
 actual=dots(k);eq(len(actual),len(expected),'nombre de points '+k)
 for (_,x,y,r),(xx,yy) in zip(actual,expected):eq(abs(x-float(xx))<1e-6 and abs(y-float(yy))<1e-6,True,'position réelle '+k)
eq(len(dots('placer_enonce')),0,'aucun point réponse déjà placé')
for k,vals in [('lire_corrige',[r'$\frac{3}{4}$',r'$\frac{9}{4}$']),('placer_corrige',[r'$\frac{2}{3}$',r'$\frac{8}{3}$',r'$\frac{57}{10}$',r'$\frac{37}{10}$'])]:
 eq([t for c,x,y,t in nodes(k) if c==f.G and t.startswith(r'$\frac')],vals,'abscisses vertes réellement inscrites')
# Intervalles : coordonnées des petits traits effectivement dessinés.
segpat=r'\\draw\[otNavy,line width=.9pt\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
for k,wanted in [('lire_enonce',13),('placer_enonce',32)]:
 segs=[list(map(float,z)) for z in re.findall(segpat,f.FIGURES[k])];ticks=[z for z in segs if z[0]==z[2] and z[1]!=z[3]];eq(len(ticks),wanted,'graduations réellement tracées')
rectpat=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def fills(k):return [(c,*map(float,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rectpat,f.FIGURES[k])]
G=f.G
for k,count,green in [('equivalence_corrige',9,9),('comparer_enonce',10,0),('ajouter_corrige',5,2),('retirer_corrige',10,9),('tartes_corrige',3,3),('ruban_corrige',4,4)]:
 rr=fills(k);eq(len(rr),count,'nombre de parts colorées '+k);eq(sum(c.startswith(G) for c,*_ in rr),green,'parts vertes '+k)
G=f.G
for k in ['equivalence_corrige','cours_equivalence']:
 rr=fills(k);aa=[sum((xx-x)*(yy-y) for c,x,y,xx,yy in rr if abs(y-yy0)<1e-6) for yy0 in [0,-1.6]];eq(abs(aa[0]-aa[1])<1e-6,True,'surfaces équivalentes dessinées')
for k,n,g in [('quantite_enonce',12,0),('quantite_corrige',12,4),('cours_quantite',30,6)]:eq(len(dots(k)),n,'collection dénombrée');eq(sum(c==G for c,x,y,r in dots(k)),g,'groupe sélectionné');eq(len({(x,y) for c,x,y,r in dots(k)}),n,'aucun objet superposé')
for k in ['mesurer_enonce','mesurer_corrige']:
 segs=[list(map(float,z)) for z in re.findall(segpat,f.FIGURES[k])];ticks=sorted(z[0] for z in segs if z[0]==z[2] and abs(z[1]+1.72)<1e-6);eq(len(ticks),12,'onze intervalles AB')
 for a,b in zip(ticks,ticks[1:]):eq(abs(b-a-.46)<1e-6,True,'pas identique d’un quart')
for k,t in f.FIGURES.items():
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé vert')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')

texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_319.txt','fiche_257.txt','exercices.txt']};arith=0
for n,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace(r'\times','*').replace(r'\div','/')
  for _ in range(4):z=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
  ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=100,True,'calculs réellement extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4377,4378,4390,4386,4382,4383,4381,4387,4389,4391],'progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix exercices')
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'319':texts['cours_319.txt']}),('fiches',{'257':texts['fiche_257.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),40,'quarante figures')
meta=json.loads((D/'sauvegardes/318_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/318_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_318 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 40 figures.')
