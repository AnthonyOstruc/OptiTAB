from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig321',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
R=sp.Rational
for a,b,op,out in [('6.23','3','+','9.23'),('12.45','30','+','42.45'),('6.23','.4','+','6.63'),('.45','.03','+','.48'),('5.34','2','+','7.34'),('7.89','4','-','3.89'),('14.25','30','+','44.25'),('345.67','200','-','145.67'),('5.34','.2','+','5.54'),('.45','.03','-','.42'),('4.8','3.65','+','8.45'),('4.7','2.85','+','7.55'),('12','4.76','-','7.24'),('10','3.48','-','6.52'),('8','2.35','-','5.65'),('4.26','10','*','42.6'),('63.4','10','/','6.34'),('3.7','10','*','37'),('.85','10','*','8.5'),('45.2','10','/','4.52'),('.6','10','/','.06'),('6.24','4','*','24.96'),('46.55','7','*','325.85'),('3.45','6','*','20.7'),('17.3','8','*','138.4'),('.9','2','*','1.8'),('2.75','1.8','-','.95'),('.95','.90','-','.05'),('4.5','1.8','-','2.7'),('4.5','2.7','+','7.2'),('10','7.2','-','2.8'),('5.60','2.14','+','7.74'),('2.45','3','*','7.35'),('10','7.35','-','2.65'),('2.45','4','*','9.80'),('10','9.8','-','.20')]:
 x,y=R(a),R(b);calc={'+':lambda:x+y,'-':lambda:x-y,'*':lambda:x*y,'/':lambda:x/y}[op]();eq(calc,R(out),'opération indépendante');eq((calc*100).q,1,'résultat limité aux centièmes')
for numbers,out in [(['3.7','4.65','.3'],'8.65'),(['56.75','234','.8'],'291.55'),(['2.6','4.85','.4'],'7.85'),(['1.75','3.6','.25'],'5.6'),(['.05','.30','1'],'1.35'),(['.05','.50','2'],'2.55'),(['7.45','2.55'],'10'),(['7.45','3.55'],'11'),(['8.65','1.35'],'10'),(['2.7','.05'],'2.75'),(['4.5','2.7','2.8'],'10')]:eq(sum(map(R,numbers)),R(out),'somme et conservation')
eq(4655*7,32585,'prix en centimes');eq(345*6,2070,'produit entier');eq(173*8,1384,'produit en dixièmes');eq(624*4,2496,'produit cours');eq(6+4+0+1,11,'retenue unités addition triple');eq(5+3+1,9,'dizaines addition triple');eq(7+0+8,15,'retenue dixièmes addition triple')
eq(R(9)+R(9,10)+R(10,100),10,'échanges à travers les zéros');eq(R(11)+R(9,10)+R(10,100),12,'échanges cours');eq(R('6.35')+R('2.35')==8,False,'proposition fausse Noé');eq(R('3.70')==R('3.7')*10,False,'proposition fausse Lila');eq(R('2.70')==R('5.6')+R('2.14'),False,'proposition fausse Tom');eq(R('2.07')<R('3.45'),True,'produit proposé trop petit');eq(R('.95')>=R('.9'),True,'troisième coupe possible');eq(R('9.80')<=10,True,'quatre carnets possibles')
nodepat=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
def nodes(k):return [(c,float(x),float(y),t) for c,x,y,t in re.findall(nodepat,f.FIGURES[k])]
def read_number(k,y,color=None):
 vals=[(x,t.strip('$')) for c,x,yy,t in nodes(k) if abs(yy-y)<1e-6 and re.fullmatch(r'\$\d\$',t) and (color is None or c==color)]
 out={round(x,3):v for x,v in vals};integer=''.join(out.get(round(f.X[c],3),'') for c in ['H','D','U']) or '0';fraction=''.join(out.get(round(f.X[c],3),'0') for c in ['d','c']);return R(integer+'.'+fraction)
for k,a,b,result in [('cours_addition','4.80','3.65','8.45'),('addition_corrige','4.70','2.85','7.55'),('cours_soustraction','12.00','4.76','7.24'),('soustraction_corrige','10.00','3.48','6.52'),('aligner_corrige','5.60','2.14','7.74')]:
 eq(read_number(k,.75),R(a),'premier opérande réellement posé');eq(read_number(k,0),R(b),'second opérande réellement posé');eq(read_number(k,-1,f.G),R(result),'résultat réellement dessiné en vert')
for k,a,m,result in [('cours_produit','6.24',4,'24.96'),('produit_corrige','3.45',6,'20.70')]:
 eq(read_number(k,.75),R(a),'facteur décimal posé');eq([t for c,x,y,t in nodes(k) if abs(y)<1e-6 and x==f.X['c']],['$'+str(m)+'$'],'facteur entier posé');eq(read_number(k,-1,f.G),R(result),'produit posé vert')
for k in ['addition_enonce','soustraction_enonce','produit_enonce','aligner_enonce']:eq(any(c==f.G for c,x,y,t in nodes(k)),False,'aucun résultat déjà écrit')
# Virgules aux mêmes coordonnées horizontales, juste sous le centre des chiffres.
for k in ['addition_corrige','soustraction_corrige','aligner_corrige']:
 commas=[(x,y) for c,x,y,t in nodes(k) if t=='$,$'];eq([x for x,y in commas],[f.COMMA]*3,'virgules alignées');eq([round(y,2) for x,y in commas],[.63,-.12,-1.12],'virgules au bon niveau')
beadpat=r'\\filldraw\[draw=([^,]+),fill=[^]]+\] \(([-\d.]+),([-\d.]+)\) circle \(.105\);'
for k,counts,green in [('mental_enonce',[5,3,4],0),('mental_corrige',[7,3,4],2),('cours_mental',[9,2,3],3)]:
 beads=[(c,float(x),float(y)) for c,x,y in re.findall(beadpat,f.FIGURES[k])];eq(len(beads),sum(counts),'nombre de billes');eq(sum(c==f.G for c,x,y in beads),green,'unités ajoutées en vert')
 for j,n in enumerate(counts):eq(sum(abs(x-j*1.55)<1e-6 for c,x,y in beads),n,'billes au bon rang')
segpat=r'\\draw\[([^,]+),line width=.85pt([^]]*)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
for k,expected in [('cours_fois_dix',[(1.2,0),(2.4,1.2),(3.6,2.4)]),('cours_diviser_dix',[(0,1.2),(1.2,2.4),(2.4,3.6)]),('dix_corrige',[(2.4,1.2),(3.6,2.4)])]:
 arrows=[(float(x),float(xx)) for c,opt,x,y,xx,yy in re.findall(segpat,f.FIGURES[k]) if '->' in opt];eq(arrows,expected,'flèches réelles des rangs')
for k,labels in [('cours_monnaie',['+0,05','+0,30','+1']),('monnaie_corrige',['+0,05','+0,50','+2'])]:eq([t for c,x,y,t in nodes(k) if c==f.G and abs(y-.75)<1e-6],labels,'montants des paliers')
rectpat=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
for k in ['ruban_enonce','ruban_corrige']:
 rr=[(c,*map(float,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rectpat,f.FIGURES[k])];eq(len(rr),3,'trois parties du ruban')
 eq(abs((rr[0][3]-rr[0][1])/5.6-float(R(9,10)/R(275,100)))<1e-6,True,'premier morceau à l’échelle');eq(abs((rr[2][3]-rr[2][1])/5.6-float(R(95,100)/R(275,100)))<1e-6,True,'reste à l’échelle')
eq(any(t=='0,95 m' and c==f.G for c,x,y,t in nodes('ruban_corrige')),True,'reste vert du ruban')
eq(any(t=='?' for c,x,y,t in nodes('ruban_enonce')),True,'reste inconnu dans énoncé')
for k,t in f.FIGURES.items():
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé complété en vert')
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')

texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_322.txt','fiche_260.txt','exercices.txt']};arith=0
for n,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre');eq(bool(re.search(r'\{,\}\d{3,}',t)),False,'pas de millième')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/').replace(r'\leq','≤')
  for _ in range(4):z=re.sub(r'\\frac\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
  ps=re.split(r'(=|<|>|≤)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y,'≤':x<=y}[op]),True,'calcul exact extrait '+m);arith+=1
eq(arith>=100,True,'calculs réellement extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4424,4422,4423,4425,4428,4427,4431,4435,4433,4436],'progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix exercices')
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'322':texts['cours_322.txt']}),('fiches',{'260':texts['fiche_260.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),41,'quarante et une figures')
meta=json.loads((D/'sauvegardes/321_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/321_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_321 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 41 figures.')
