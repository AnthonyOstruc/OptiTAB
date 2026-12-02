"""Réunir, retirer, compléter : portions connues bleues, compléments verts."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark';W=7.2
def n(x,y,t,c=B,size=17):
 return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B):
 return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c,fill):
 return rf'\draw[{c},fill={fill},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def f(a,d):return rf'\dfrac{{{a}}}{{{d}}}'
def fr(a,d):return '$'+f(a,d)+'$'
def calc(*args):
 return '$'+''.join(f(*x) if isinstance(x,tuple) else str(x) for x in args)+'$'
# caption, numerator, denominator, first colored index, known/new, gray prefix
def row(caption,a,d,kind='known',start=0,prefix=False):return (caption,a,d,start,kind,prefix)
def bars(inputs,extras,corr,title,answers=()):
 rows=inputs+(extras if corr else [])
 L=[n(W/2,5,title,B,16),n(W/2,4.1,'1 unité entière',B,16),line(0,3.4,W,3.4),line(0,3.28,0,3.52),line(W,3.28,W,3.52)]
 for j,(caption,a,d,start,kind,prefix) in enumerate(rows):
  y=-3.3*j;col=B if kind=='known' else G
  L += [n(W/2,y+1.35,caption,col,16)]
  for k in range(d):
   fill=col+'!15' if start<=k<start+a else (B+'!15' if prefix and k<start else 'white')
   L += [rect(k*W/d,y,W/d,.7,col,fill)]
  L += [n(8.15,y+.35,fr(a,d),col,21)]
 if corr:
  y=-3.3*(len(rows)-1)-1.65
  for j,t in enumerate(answers):L += [n(W/2,y-1.9*j,t,G,20)]
 return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'

PAIR=[row('Une moitié',1,2),row('Un quart',1,4)]
ADD=[row('Premier morceau',5,8),row('Second morceau',2,8)]
SUB=[row('Au départ',7,10),row('À retirer',2,10)]
FIGURES={
 'cours_reunir_enonce':bars(PAIR,[],False,'Deux portions à réunir'),
 'cours_reunir_corrige':bars(PAIR,[row('La moitié en quarts',2,4,'new'),row('Total réuni',3,4,'new')],True,'Recouper puis réunir',[calc((1,2),'+',(1,4),'=',(3,4))]),
 'cours_addition':bars(ADD,[row('Total réuni',7,8,'new')],True,'Réunir des huitièmes',[calc((5,8),'+',(2,8),'=',(7,8))]),
 'cours_soustraction':bars(SUB,[row('Reste',5,10,'new')],True,'Retirer des dixièmes',[calc((7,10),'-',(2,10),'=',(5,10))]),
 'cours_recouper':bars([row('Au départ',3,4),row('À retirer',1,2)],[row('La moitié en quarts',2,4,'new'),row('Reste',1,4,'new')],True,'Retirer après recoupage',[calc((3,4),'-',(2,4),'=',(1,4))]),
 'cours_complement':bars([row('Déjà pris',5,6)],[row('Il manque, en vert',1,6,'new',5,True)],True,'Compléter l’unité entière',[calc((5,6),'+',(1,6),'=1')]),
 'fiche_addition':bars(ADD,[row('Total réuni',7,8,'new')],True,'Compter les mêmes petites parts',[calc((5,8),'+',(2,8),'=',(7,8))]),
}
CASES={
4806:('Réunir les douzièmes',[row('Premier morceau',3,12),row('Second morceau',5,12)],[row('Total réuni',8,12,'new')],[calc((3,12),'+',(5,12),'=',(8,12)),calc((8,12),'=',(2,3))]),
4807:('Couper puis vérifier',[row('Au départ',9,10),row('Morceau coupé',4,10)],[row('Reste',5,10,'new')],[calc((9,10),'-',(4,10),'=',(5,10)),calc((5,10),'+',(4,10),'=',(9,10))]),
4808:('Des tiers aux sixièmes',[row('Un tiers',1,3),row('Un sixième',1,6),row('Cinq sixièmes',5,6)],[row('Le tiers recoupé',2,6,'new'),row('Les deux résultats',3,6,'new')],[calc((2,6),'+',(1,6),'=',(3,6)),calc((5,6),'-',(2,6),'=',(3,6)),calc((3,6),'=',(1,2))]),
4809:('Chercher un morceau manquant',[row('Une moitié',1,2),row('La quantité visée',5,8),row('Trois quarts',3,4)],[row('La moitié recoupée',4,8,'new'),row('Les quarts recoupés',6,8,'new')],[calc((4,8),'+',(1,8),'=',(5,8)),calc((6,8),'-',(1,8),'=',(5,8))]),
4810:('Réunir trois portions',[row('Première portion',1,12),row('Deuxième portion',1,3),row('Troisième portion',1,4)],[row('Le tiers recoupé',4,12,'new'),row('Le quart recoupé',3,12,'new'),row('Total des trois portions',8,12,'new')],[calc((1,12),'+',(4,12),'+',(3,12),'=',(8,12)),calc((8,12),'=',(2,3))]),
4811:('Compléter en deux couleurs',[row('Partie bleue',3,4)],[row('Partie verte en quarts',1,4,'new',3,True),row('Partie verte en douzièmes',3,12,'new',9,True)],[calc((3,4),'+',(1,4),'=1'),calc((9,12),'+',(3,12),'=1')]),
4812:('Les portions du même gâteau',[row('Portion de Lina',1,4),row('Portion de Sami',3,8)],[row('Le quart recoupé',2,8,'new'),row('Total mangé',5,8,'new'),row('Reste en vert',3,8,'new',5,True)],[calc((2,8),'+',(3,8),'=',(5,8)),calc((8,8),'-',(5,8),'=',(3,8))]),
4813:('Les deux coupes du ruban',[row('Ruban entier',1,1),row('Première coupe',1,3),row('Seconde coupe',1,6)],[row('Après la première coupe',4,6,'new'),row('Après la seconde coupe',3,6,'new')],[calc((6,6),'-',(2,6),'=',(4,6)),calc((4,6),'-',(1,6),'=',(3,6)),calc((3,6),'=',(1,2))]),
4814:('Vérifier une réunion de parts',PAIR,[row('La moitié en quarts',2,4,'new'),row('Total réuni',3,4,'new')],[calc((1,2),'+',(1,4),'=',(3,4)),calc((1,2),'<',(3,4),'<1')]),
}
for i,(title,inputs,extras,answers) in CASES.items():
 for suffix,corr in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=bars(inputs,extras,corr,title,answers)
M={'cours':{'356':{}},'fiches':{'294':{}},'exercices':{}}
alts=['Une moitié et un quart de bandes de même unité, à réunir.','La moitié recoupée en deux quarts, puis trois quarts réunis, en vert.','Cinq huitièmes et deux huitièmes donnent sept huitièmes, en vert.','Sept dixièmes moins deux dixièmes laissent cinq dixièmes, en vert.','Trois quarts moins une moitié recoupée en deux quarts laissent un quart, en vert.','Aux cinq sixièmes connus, le sixième manquant est ajouté en vert.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['356'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['294']['1']={'fichier':'fiche_addition.png','alt':'Deux portions en huitièmes, puis le total de sept huitièmes et le calcul, en vert.'}
for i,(title,inputs,extras,answers) in CASES.items():
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : seules les portions connues sont représentées, résultat à chercher.' if j==1 else ' : recoupages, total ou reste et calculs complétés en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_quart_huitiemes'] = bars([row('Un quart',1,4),row('Trois huitièmes',3,8)],[row('Le quart en huitièmes',2,8,'new'),row('Total réuni',5,8,'new')],True,'Recouper puis réunir',[calc((1,4),'+',(3,8),'=',(5,8))])
FIGURES['cours_trois_morceaux'] = bars([row('Premier morceau',2,10),row('Deuxième morceau',3,10),row('Troisième morceau',1,10)],[row('Total réuni',6,10,'new')],True,'Réunir trois morceaux',[calc((2,10),'+',(3,10),'+',(1,10),'=',(6,10))])
FIGURES['cours_retirer_sixiemes'] = bars([row('Au départ',5,6),row('À retirer',3,6)],[row('Reste',2,6,'new')],True,'Retirer des sixièmes',[calc((5,6),'-',(3,6),'=',(2,6))])
FIGURES['cours_complement_huitiemes'] = bars([row('Déjà pris',3,8)],[row('Il manque, en vert',5,8,'new',3,True)],True,'Compléter avec des huitièmes',[calc((3,8),'+',(5,8),'=1')])
FIGURES['cours_probleme'] = bars([row('Part de Lina',1,3),row('Part de Noé',1,6)],[row('Le tiers en sixièmes',2,6,'new'),row('Mangé à deux',3,6,'new'),row('Reste en vert',3,6,'new',3,True)],True,'Un problème de gâteau',[calc((2,6),'+',(1,6),'=',(3,6)),calc((6,6),'-',(3,6),'=',(3,6))])
FIGURES['fiche_soustraction'] = bars([row('Au départ',7,10),row('À retirer',2,10)],[row('Reste',5,10,'new')],True,'Retirer des dixièmes',[calc((7,10),'-',(2,10),'=',(5,10))])
FIGURES['fiche_recouper'] = bars([row('Au départ',3,4),row('À retirer',1,2)],[row('La moitié en quarts',2,4,'new'),row('Reste',1,4,'new')],True,'Recouper puis retirer',[calc((3,4),'-',(2,4),'=',(1,4))])
FIGURES['fiche_complement'] = bars([row('Déjà pris',7,10)],[row('Il manque, en vert',3,10,'new',7,True)],True,'Compléter l’unité',[calc((7,10),'+',(3,10),'=1')])
FIGURES['ex4806_q4_corrige'] = bars([row('Longueur réunie',8,12),row('Troisième morceau',2,12)],[row('Nouveau total',10,12,'new')],True,'Un troisième morceau',[calc((8,12),'+',(2,12),'=',(10,12)),calc((10,12),'=',(5,6))])
FIGURES['ex4807_q4_corrige'] = bars([row('Reste',5,10),row('Nouvelle coupe',3,10)],[row('Nouveau reste',2,10,'new')],True,'Une deuxième coupe',[calc((5,10),'-',(3,10),'=',(2,10)),calc((2,10),'=',(1,5))])
FIGURES['ex4808_q4_corrige'] = bars([row('Deux tiers',2,3),row('Un sixième',1,6)],[row('Les tiers en sixièmes',4,6,'new'),row('Total réuni',5,6,'new')],True,'Deux tiers et un sixième',[calc((2,3),'+',(1,6),'=',(5,6))])
FIGURES['ex4809_q4_corrige'] = bars([row('Un quart',1,4),row('Quantité visée',7,8)],[row('Le quart en huitièmes',2,8,'new'),row('À ajouter, en vert',5,8,'new',2,True)],True,'Ce qu’il faut ajouter',[calc((2,8),'+',(5,8),'=',(7,8))])
FIGURES['ex4810_q4_corrige'] = bars([row('Un sixième',1,6),row('Un douzième',1,12),row('Un quart',1,4)],[row('Le sixième recoupé',2,12,'new'),row('Le quart recoupé',3,12,'new'),row('Total des trois',6,12,'new')],True,'Trois autres portions',[calc((2,12),'+',(1,12),'+',(3,12),'=',(6,12)),calc((6,12),'=',(1,2))])
FIGURES['ex4811_q4_corrige'] = bars([row('Partie bleue',2,3)],[row('Partie verte en tiers',1,3,'new',2,True),row('Partie verte en sixièmes',2,6,'new',4,True)],True,'Deux tiers en bleu',[calc((2,3),'+',(1,3),'=1'),calc((4,6),'+',(2,6),'=1')])
FIGURES['ex4812_q4_corrige'] = bars([row('Reste du gâteau',3,8),row('Part de Noé',1,8)],[row('Nouveau reste',2,8,'new')],True,'Le lendemain',[calc((3,8),'-',(1,8),'=',(2,8)),calc((2,8),'=',(1,4))])
FIGURES['ex4813_q4_corrige'] = bars([row('Ruban entier',1,1),row('Première coupe',1,4),row('Seconde coupe',1,2)],[row('La moitié en quarts',2,4,'new'),row('Reste, en vert',1,4,'new',3,True)],True,'Un autre ruban',[calc((4,4),'-',(1,4),'-',(2,4),'=',(1,4))])
FIGURES['ex4814_q4_corrige'] = bars([row('Un tiers',1,3),row('Un sixième',1,6)],[row('Le tiers en sixièmes',2,6,'new'),row('Total réuni',3,6,'new')],True,'Corriger une autre réunion',[calc((1,3),'+',(1,6),'=',(3,6)),calc((3,6),'=',(1,2))])


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
