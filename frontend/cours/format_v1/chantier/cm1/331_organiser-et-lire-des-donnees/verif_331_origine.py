from pathlib import Path
import importlib.util,json,re,hashlib,math
from collections import Counter
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig331',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
raw='pied vélo pied bus vélo pied bus pied vélo pied'.split();eq(Counter(raw),Counter(pied=5,vélo=3,bus=2),'comptage indépendant des dix réponses')
for a,b,m in [(3+1+4,8,'enquête cours'),(12+9,21,'dessin cours'),(12+6,18,'groupe A'),(11-3,8,'croissance cours'),(8-6,2,'écart pousses'),(17+8,25,'CM1'),(14+12,26,'CM2'),(25+26,51,'total lignes'),(17+14,31,'menu A'),(8+12,20,'menu B'),(31+20,51,'total colonnes'),(31-20,11,'avance A'),(sum([6,10,4,12]),32,'prêts'),(12-6,6,'écart prêts'),(7+9+5+4,25,'fruits'),(9-7,2,'écart fruits'),(9*2,18,'double fruit'),(9*2<25,True,'non majoritaire'),(6-2,4,'masse gain'),(8+12+6,26,'tickets corrects'),(8+10+6,24,'tickets faux'),(26-24,2,'sous estimation'),(6-4,2,'plante delta1'),(8-6,2,'plante delta2'),(10-8,2,'plante delta3'),(14-10,4,'plante delta4'),(24>18,True,'été'),(8>4,True,'hiver'),(18-8,10,'écart Rive'),(24-4,20,'écart Mont'),(22-11,11,'CM1C'),(18+20+22,60,'élèves sortie'),(60*4,240,'billets'),(60-60,0,'places restantes'),(15+25+10+20,70,'collectés'),(70-7,63,'bon état'),(63//10,6,'cartons'),(63%10,3,'reste'),(6*10+3,63,'contrôle cartons')]:eq(a,b,m)
eq(f.SPECS['prets']['vals'],[6,10,4,12],'valeurs graphique prêts');eq(f.SPECS['fruits']['vals'],[7,9,5,4],'fruits');eq(f.SPECS['chiot']['vals'],[2,3,5,6],'chiot');eq(f.SPECS['chiot']['cats'],['2','4','6','8'],'âges chiot');eq(f.SPECS['plante']['vals'],[4,6,8,10,14],'hauteurs plante');eq([i+1 for i,v in enumerate(f.SPECS['plante']['vals']) if v>10],[5],'première mesure au-dessus de dix');eq([b-a for a,b in zip(f.SPECS['plante']['vals'],f.SPECS['plante']['vals'][1:])],[2,2,2,4],'évolutions successives')
eq(f.DUAL['villes']['a'],[8,12,18,12],'Rive');eq(f.DUAL['villes']['b'],[4,14,24,12],'Mont');eq([i for i,(a,b) in enumerate(zip(f.DUAL['villes']['a'],f.DUAL['villes']['b'])) if b>a],[1,2],'saisons Mont au-dessus');eq([i for i,(a,b) in enumerate(zip(f.DUAL['villes']['a'],f.DUAL['villes']['b'])) if a==b],[3],'égalité automne');eq(f.DUAL['cours_deux']['a'],[4,8,10],'pousses A');eq(f.DUAL['cours_deux']['b'],[6,6,10],'pousses B')
eq(f.SPECS['classes']['vals'],[18,20,22],'classes');eq(f.SPECS['collecte']['vals'],[15,25,10,20],'collecte');eq([i for i,v in enumerate(f.SPECS['collecte']['vals']) if v>=20],[1,3],'jours au moins vingt')
# Extraire les rectangles effectivement écrits dans les TikZ des diagrammes.
rp=r'\\draw\[([^]]*fill=[^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def bars(k):return [(c,*map(float,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rp,f.FIGURES[k])]
for stem,spec in f.SPECS.items():
 NEW={'cours_echelle':'331_cours_echelle','q_enquete':'331_q4_4576','q_prets':'331_q4_4574','q_fruits':'331_q4_4572','q_tickets':'331_q4_4579','q_printemps':'331_q4_4584','q_paye':'331_q4_4583','q_collecte':'331_q4_4586'}
 keys=[NEW[stem]] if stem in NEW else [stem] if stem.startswith('cours_') or stem.startswith('fiche_') else [stem+'_enonce',stem+'_corrige']
 for k in keys:
  if stem in ['cours_points','chiot','plante','q_chiot','q_plante']:continue
  rs=bars(k);blank=k in ['enquete_enonce','fruits_enonce'];eq(len(rs),0 if blank else len(spec['vals']),'nombre de barres '+k)
  for i,(col,x,y,xx,yy) in enumerate(rs):
   v=10 if k=='tickets_enonce' and i==1 else spec['vals'][i]
   eq(abs((x+xx)/2-f.xpos(i,len(spec['vals'])))<1e-6,True,'catégorie réellement tracée')
   eq(y,0,'base à zéro');eq(abs((xx-x)-.54)<1e-6,True,'largeur constante');eq(abs(yy-f.ypos(v,spec['top']))<1e-6,True,'hauteur réellement dessinée')
  eq(spec['top']%spec['step'],0,'graduations régulières')
# Les points sont extraits des tracés, pas seulement des données de la fonction.
dp=r'\\fill\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(.09\);'
for stem in ['cours_points','chiot','plante']:
 spec=f.SPECS[stem]
 for k in ([stem] if stem=='cours_points' else [stem+'_enonce',stem+'_corrige']):
  ps=[(float(x),float(y)) for c,x,y in re.findall(dp,f.FIGURES[k])];blank=k=='chiot_enonce';eq(len(ps),0 if blank else len(spec['vals']),'nombre de points '+k)
  for i,p in enumerate(ps):eq(math.dist(p,(f.xpos(i,len(ps)),f.ypos(spec['vals'][i],spec['top'])))<1e-6,True,'point au bon couple')
  if stem=='chiot':eq('circle (.09);\n\\draw' in f.FIGURES[k],False,'pas de courbe ajoutée au chiot')
for k in ['cours_deux','villes_enonce','villes_corrige']:
 eq('otOrange,line width=.9pt' in f.FIGURES[k],True,'carrés de légende');eq('fill=otOrange' in f.FIGURES[k],False,'carrés ouverts laissent voir les ronds aux égalités')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq(f.G in t,False,'énoncé sans ajout vert')
 if k.endswith('_corrige'):eq(f.G in t,True,'corrigé vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_332.txt','fiche_270.txt','exercices.txt']};arith=0
for t in texts.values():
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\times','*').replace(r'\div','/');ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=25,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4576,4573,4574,4572,4575,4579,4580,4584,4583,4586],'dix exercices progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'332':texts['cours_332.txt']}),('fiches',{'270':texts['fiche_270.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat].get(oid,{})),'correspondance '+oid)
  for a in Cmap[cat].get(oid,{}).values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(a['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),36,'36 figures')
meta=json.loads((D/'sauvegardes/331_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/331_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_331 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 36 figures.')
