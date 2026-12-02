from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig330',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
R=sp.Rational
for a,b,m in [(4*3,12,'livres'),(6*3,18,'masse'),(10//2,5,'étiquettes'),(8//2,4,'prix moitié'),(5+2*3,11,'club deux'),(5+4*3,17,'club quatre'),(11*2,22,'double non réalisé'),(2*100,200,'mètres cm'),(50*4,200,'lien longueurs'),(5*4,20,'baguettes'),(2*3,6,'pommes masse'),(R('3.60')*3,R('10.80'),'prix pommes'),(R('3.60')+4,R('7.60'),'erreur additive'),(4*3,12,'personnes'),(150*3,450,'farine'),(2*3,6,'œufs'),(25*3,75,'lait'),(25*2,50,'erreur lait'),(600//2,300,'cerises masse'),(9*100,900,'centimes'),(900//2,450,'moitié centimes'),(R(450,100),R('4.50'),'euros'),(R('4.50')*2,9,'contrôle cerises'),(3*3,9,'temps train'),(18*3,54,'distance'),(9-3,6,'temps réel'),(3*2,6,'facteur réel'),(18*2,36,'distance pause'),(3*2,6,'entrées trois'),(6+6,12,'total trois'),(6*2,12,'entrées six'),(6+12,18,'total six'),(12*2,24,'contre exemple'),(24*3,72,'volume'),(6*3,18,'durée pompe'),(80-72,8,'marge'),(6*2,12,'pains quantité'),(9*2,18,'pains prix'),(18-R('17.40'),R('.60'),'économie'),(2+2+2+2,8,'petit contour'),(4+4+4+4,16,'grand contour'),(2*2,4,'petite surface'),(4*4,16,'grande surface'),(R(16,4),4,'facteur surface'),(R(16,8),2,'facteur périmètre'),(8*100,800,'ruban unités'),(80*10,800,'ruban facteur'),(20*10,200,'éléments')]:eq(a,b,m)
eq(5+4*3==2*(5+2*3),False,'club non proportionnel');eq(6+6*2==2*(6+3*2),False,'piscine non proportionnelle')
# Valeurs réellement écrites dans chaque figure, y compris les figures du cours.
labels={'cours_livres':['4 livres','6 kg','12 livres','18 kg'],'cours_moitie':['10 étiquettes','8 euros','5 étiquettes','4 euros'],'cours_frais':['5 euros','3 euros','2 séances','4 séances','11 euros','17 euros'],'cours_baguettes':['5 baguettes','50 cm','2 m = 200 cm','20 baguettes'],'fiche_moitie':['4 euros'],'pommes_corrige':['3,60 euros','10,80 euros','6 kg'],'recette_corrige':['150 g','450 g','6 œufs','75 cL'],'cerises_corrige':['600 g','300 g','4,50 euros','450 centimes'],'train_corrige':['3 min','18 m','9 min','54 m','6 min','36 m'],'inscription_corrige':['6 euros','2 euros','12 euros','18 euros'],'pompe_corrige':['24 L','6 min','72 L','18 min','8 L'],'offres_corrige':['12 pains','18 euros','17,40 euros','0,60 euro'],'carres_corrige':['Contour : 8','Contour : 16','Surface : 4','Surface : 16'],'ruban_corrige':['20 éléments','80 cm','8 m','200 éléments','800 cm']}
for k,ls in labels.items():
 for l in ls:eq(l in f.FIGURES[k],True,'valeur dessinée '+k+' '+l)
for k,fixed,unit,counts in [('cours_frais',5,3,[2,4]),('inscription_enonce',6,2,[3,6]),('inscription_corrige',6,2,[3,6])]:
 rs=re.findall(r'\\draw\[[^]]+\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);',f.FIGURES[k])
 eq(len(rs),4,'quatre portions réellement tracées')
 for i,(a,b,c,d) in enumerate(rs):
  width=float(c)-float(a);expected=(fixed if i%2==0 else unit*counts[i//2])*.23
  eq(abs(width-expected)<1e-8,True,'largeur proportionnelle des segments')
# Les carrés sont des grilles de deux et quatre intervalles de même unité .8.
for corr in [False,True]:
 t=f.FIGURES['carres'+('_corrige' if corr else '_enonce')]
 ls=re.findall(r'\\draw\[otNavy,line width=.8pt\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);',t)
 eq(len(ls),16,'seize traits des deux grilles')
 for side,y in [(2,6),(4,0)]:
  h=[(float(a),float(b),float(c),float(d)) for a,b,c,d in ls if float(b)==float(d) and y<=float(b)<=y+side*.8]
  eq(len(h),side+1,'rangées grille')
  for a,b,c,d in h:eq(abs(c-a-side*.8)<1e-8,True,'longueur ligne quadrillage')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq(f.G in t,False,'pas de réponse verte')
 if k.endswith('_corrige'):eq(f.G in t,True,'corrigé vert')
for k,answer in [('pommes','10,80'),('recette','450 g'),('cerises','4,50'),('train','54 m'),('pompe','18 min'),('ruban','200 éléments'),('carres','Surface :')]:eq(answer in f.FIGURES[k+'_enonce'],False,'réponse absente du dessin initial')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_331.txt','fiche_269.txt','exercices.txt']};arith=0
for t in texts.values():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\times','*').replace(r'\div','/');ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=30,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4557,4558,4559,4562,4564,4566,4567,4569,4571,4570],'dix exercices progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'331':texts['cours_331.txt']}),('fiches',{'269':texts['fiche_269.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat][oid]),'correspondance '+oid)
  for a in Cmap[cat][oid].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(a['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),38,'38 figures')
meta=json.loads((D/'sauvegardes/330_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/330_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_330 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 38 figures.')
