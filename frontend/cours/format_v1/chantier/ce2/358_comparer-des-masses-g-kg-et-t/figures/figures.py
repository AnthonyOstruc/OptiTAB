"""Masses : balances de Roberval, masses marquées, échanges et objets."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def fmt(a):return f'{a:,}'.replace(',',r'\,') if isinstance(a,int) else str(a)
def q(a,u):return fmt(a)+r'\,\text{'+u+'}'
def val(a,u):return '$'+q(a,u)+'$'
def calc(t):return '$'+t+'$'
def n(x,y,t,c=B,size=17):
 return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):
 return rf'\draw[{c},line width=.9pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B,fill='white'):
 return rf'\draw[{c},fill={fill},line width=.9pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def balance_body(title,tilt=0,left='A',right='B',weights=None,left_mass=None,right_mass=None,result=None,y0=0,left_new=False):
 # Un plateau plus bas porte la masse la plus grande ; plateaux horizontaux.
 yl=2.2-tilt+y0;yr=2.2+tilt+y0;pl=yl+.55;pr=yr+.55
 L=[n(3.65,y0+6.4,title,B,16)]
 L += [line(1.3,yl,6,yr),line(1.3,yl,1.3,pl),line(6,yr,6,pr),line(-.15,pl,2.75,pl),line(4.55,pr,7.45,pr)]
 L += [line(3.25,y0+.2,4.05,y0+.2),line(4.05,y0+.2,3.65,y0+2.2),line(3.65,y0+2.2,3.25,y0+.2),line(2.7,y0+.05,4.6,y0+.05)]
 L += [rect(.6,pl+.02,1.4,1.35,B,B+'!10'),n(1.3,pl+.7,left,B,14)]
 if left_mass is not None:L += [n(1.3,pl+2,left_mass,G if left_new else B,18)]
 if weights:
  for x,m in zip([5,6,7],weights):
   L += [rect(x-.4,pr+.02,.8,1.5,B,B+'!10'),n(x,pr+1.05,calc(str(m)),B,14),n(x,pr+.4,'g',B,14)]
  L += [n(6,pr+2.2,'Masses marquées',B,15)]
 else:
  L += [rect(5.3,pr+.02,1.4,1.35,B,B+'!10'),n(6,pr+.7,right,B,14)]
  if right_mass is not None:L += [n(6,pr+2,right_mass,B,18)]
 if result is not None:L += [n(3.65,y0-1.2,result,G,20)]
 return L
def weighing(corr,weights,title,complement=None):
 total=sum(weights)
 L=balance_body(title,weights=weights,left='Objet',left_mass=val(total,'g') if corr else None,left_new=corr,result=calc('+'.join(map(str,weights))+'='+str(total))+' g' if corr else None)
 if corr and complement is not None:L += [n(3.65,-3,'Pour 1 kg, ajouter '+val(complement,'g'),G,18)]
 return pic(L)
def kg_discovery(corr):
 L=[n(3.7,5.2,'Remplacer une masse de 1 kg',B,17),rect(.4,1.1,1.8,2,B,B+'!10'),n(1.3,2.1,val(1,'kg'),B,20),line(2.6,2.1,3.4,2.1,G if corr else B,'->'),n(5.6,3.9,'Chaque petite masse : 100 g',B,16)]
 if corr:
  for j in range(2):
   for k in range(5):
    x=4+.65*k;y=1.1+1*j
    L += [rect(x,y,.5,.65,G,G+'!12'),line(x+.15,y+.65,x+.15,y+.8,G),line(x+.15,y+.8,x+.35,y+.8,G),line(x+.35,y+.8,x+.35,y+.65,G)]
  L += [n(5.5,-.3,'10 masses',G,20),n(3.7,-2,calc('10\\times100=1\\,000')+' g',G,20)]
 else:
  L += [rect(3.8,1,3.4,2.3,B),n(5.5,2.1,'Combien ?',B,20)]
 return pic(L)
def exchanges(data,corr,title):
 L=[n(3.8,2.3,title,B,16)]
 for j,(a,u,b,v) in enumerate(data):
  y=-2.8*j
  L += [rect(0,y-.6,3.2,1.2),n(1.6,y,val(a,u),B,19),line(3.55,y,4.15,y,G if corr else B,'->'),rect(4.5,y-.6,3.2,1.2,G if corr else B),n(6.1,y,val(b,v) if corr else '? '+v,G if corr else B,19)]
 return pic(L)
def decompositions(corr):
 L=[n(3.7,2.6,'Regrouper sans oublier le reste',B,17)]
 for j,(a,u,out) in enumerate([(6450,'g','6 kg et 450 g'),(3080,'kg','3 t et 80 kg')]):
  y=-3.2*j;L += [n(1.3,y,val(a,u),B,21),line(2.9,y,3.7,y,G if corr else B,'->'),n(5.7,y,out if corr else ('? kg et ? g' if j==0 else '? t et ? kg'),G if corr else B,20)]
 return pic(L)
def compare_inputs(data,title):
 L=[n(3.8,2.4,title,B,16)]
 for j,(left,right) in enumerate(data):
  y=-3*j
  L += [rect(0,y-.7,3.2,1.4),n(1.6,y,left,B,18),n(3.8,y,'?',B,21),rect(4.4,y-.7,3.2,1.4),n(6,y,right,B,18)]
 return pic(L)
def comparisons(corr):
 if not corr:return compare_inputs([(calc(q(2,'kg')+'+'+q(75,'g')),val(2750,'g')),(val(4,'t'),val(3980,'kg'))],'Comparer les masses données')
 L=balance_body('Comparer en grammes',tilt=-.45,left_mass=val(2075,'g'),right_mass=val(2750,'g'),left_new=True,result=calc(q(2075,'g')+'<'+q(2750,'g')))
 L+=balance_body('Comparer en kilogrammes',tilt=.45,left_mass=val(4000,'kg'),right_mass=val(3980,'kg'),left_new=True,result=calc(q(4000,'kg')+'>'+q(3980,'kg')),y0=-11)
 L += [n(3.65,-14,'Écart des chargements : 20 kg',G,18)]
 return pic(L)
def boxes(corr):
 L=[n(3.3,5,'Comparer les masses des boîtes',B,17)]
 data=[('A',0,1.1,1.2,.9,val(1250,'g'),val(1250,'g')),
       ('B',4.8,1.1,1.6,1.3,val(2,'kg'),val(2000,'g')),
       ('C',0,-3,2.8,1.9,val(950,'g'),val(950,'g')),
       ('D',4.8,-3,1.3,1.1,calc(q(1,'kg')+'+'+q(50,'g')),val(1050,'g'))]
 for letter,x,y,w,h,known,converted in data:
  L += [rect(x,y,w,h,B,B+'!10'),n(x+w/2,y+h/2,letter,B,18),n(x+w/2,y-.95,converted if corr else known,G if corr and letter in ('B','D') else B,18)]
 if corr:
  L += [n(3.3,-5.2,'Du plus léger au plus lourd',G,16)]
  for j,(letter,a) in enumerate([('C',950),('D',1050),('A',1250),('B',2000)]):L += [n(3.3,-6.5-1.8*j,letter+' : '+val(a,'g'),G,20)]
 return pic(L)
def bag(x,y,c=B,label=None):
 L=[rf'\draw[{c},fill={c}!10,line width=.9pt] ({x+.35:.6f},{y:.6f}) -- ({x+1.65:.6f},{y:.6f}) .. controls ({x+2:.6f},{y+1.1:.6f}) and ({x+1.6:.6f},{y+1.4:.6f}) .. ({x+1.2:.6f},{y+1.9:.6f}) -- ({x+1.4:.6f},{y+2.2:.6f}) -- ({x+.6:.6f},{y+2.2:.6f}) -- ({x+.8:.6f},{y+1.9:.6f}) .. controls ({x+.4:.6f},{y+1.4:.6f}) and ({x:.6f},{y+1.1:.6f}) .. cycle;',line(x+.7,y+1.9,x+1.3,y+1.9,c)]
 if label:L += [n(x+1,y+.8,label,c,18)]
 return L
def references(corr=False,exercise=False):
 L=[n(3.7,5,'Des objets pour choisir et estimer',B,16)]
 L += [rect(.4,1.5,1.2,1.8),line(.65,2.8,1.35,2.8),line(.65,2.4,1.35,2.4),n(1,0.7,'Feuille',B,15)]
 L+=bag(2.65,1.1,B,val(1,'kg'))+[n(3.65,.3,'Référence',B,15)]
 if exercise:
  L += [rect(5.5,1.5,1.5,1.9,B,B+'!8'),line(5.75,1.5,5.75,3.4),n(6.25,.7,'Dictionnaire',B,14)]
  L += [n(1,-.35,'g' if corr else '? unité',G if corr else B,18)]
  if corr:L += [n(6.25,-.4,'Exemple',B,15),n(6.25,-1.45,'Environ 1 kg',G,18)]
  else:L += [n(6.25,-.35,'À estimer',B,17)]
  L += [n(3.7,-3.2,'Vérifier ensuite avec une balance.',B,16)]
 else:
  L += [rect(5.2,1.6,1.5,1.5),rect(6.7,1.6,.8,1.0),rect(6.85,2.1,.45,.35)]
  for x in [5.6,7.1]:L += [rf'\draw[{B},fill=white,line width=.9pt] ({x},1.45) circle (.22);']
  L += [n(6.35,.7,'Camion',B,15),n(1,-.35,'g',G,18),n(6.35,-.35,'t',G,18),n(3.7,-2.2,'Le paquet est marqué 1 kg.',B,16)]
 return pic(L)
def rice(corr):
 L=[n(3.8,5.4,'Le riz au départ et la masse retirée',B,16),n(1.2,3.7,'Au départ : 2 kg',B,17)]
 L+=bag(.2,.7,B,'Riz')
 L += [line(2.9,1.7,4.4,1.7,B,'->'),rect(5.1,1.0,2,.8,B,B+'!10'),n(6.1,2.9,'Retiré : 650 g',B,17)]
 if corr:
  L+=bag(2.8,-4.6,G)
  L += [n(3.8,-1.4,'Reste de riz',G,18),n(3.8,-5.7,val(1350,'g'),G,21),n(3.8,-7.4,'1 kg et 350 g',G,20),n(3.8,-9.2,calc('2\\,000-650=1\\,350')+' g',G,19)]
 return pic(L)
def cartons(corr):
 L=[n(3.7,4.4,'Trois cartons de même masse',B,17)]
 for j,x in enumerate([.1,2.9,5.7]):
  L += [rect(x,1,1.4,1.5,B,B+'!10'),line(x,2.1,x+.7,2.5),line(x+.7,2.5,x+1.4,2.1),n(x+.7,1.6,chr(65+j),B,16),n(x+.7,-.1,val(750,'g'),B,18)]
 if corr:
  L += [line(0,-1.4,7.2,-1.4,G),line(0,-1.55,0,-1.25,G),line(7.2,-1.55,7.2,-1.25,G),n(3.6,-2.7,val(2250,'g'),G,22),n(3.6,-4.3,'2 kg et 250 g',G,21)]
 return pic(L)
def zeros(corr):
 if not corr:
  L=[n(3.8,2.5,'Deux écritures à distinguer',B,17)]
  for j,a in enumerate([8,800]):
   y=-3*j;L += [n(1.5,y,calc(q(1,'kg')+'+'+q(a,'g')),B,18),line(3.7,y,4.3,y,B,'->'),n(6,y,'? g',B,21)]
  return pic(L)
 L=[n(3.8,2.5,'Garder la valeur des grammes',B,17)]
 for j,(a,result) in enumerate([(8,1008),(800,1800)]):
  y=-3*j
  L += [n(1.5,y,calc(q(1,'kg')+'+'+q(a,'g')),B,18),line(3.7,y,4.3,y,G,'->'),n(6,y,val(result,'g'),G,21)]
 L += [n(3.8,-5.4,calc(q(1008,'g')+'<'+q(1800,'g')),G,21),n(3.8,-7.2,'Écart : 792 g',G,20)]
 return pic(L)
FIGURES={
 'cours_balance_comparer':pic(balance_body('Lire une balance',tilt=.45,result='A est plus lourd que B.')),
 'cours_balance_peser':weighing(True,[500,100,50],'Déterminer une masse à l’équilibre'),
 'cours_unites':exchanges([(1,'kg',1000,'g'),(1,'t',1000,'kg')],True,'Échanger sans changer la masse'),
 'cours_comparer':pic(balance_body('Comparer en grammes',tilt=.45,left_mass=val(2350,'g'),right_mass=val(2305,'g'),left_new=True,result=calc(q(2350,'g')+'>'+q(2305,'g')))),
 'cours_references':references(),
 'fiche_balance':weighing(True,[500,100,50],'Même masse des deux côtés'),
}
CASES={
4833:('Échanger un kilogramme',kg_discovery),
4834:('Décomposer des masses',decompositions),
4835:('Comparer deux chargements',comparisons),
4836:('Ranger quatre masses',boxes),
4837:('Choisir et estimer',lambda c:references(c,True)),
4838:('Peser avec une balance',lambda c:weighing(c,[500,200,50],'La balance est en équilibre',250)),
4839:('Retirer une masse de riz',rice),
4840:('Réunir trois cartons',cartons),
4841:('Comprendre les zéros',zeros),
}
for i,(title,fn) in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(c)
M={'cours':{'359':{}},'fiches':{'297':{}},'exercices':{}}
alts=['Le plateau portant A est plus bas ; A a une masse supérieure à celle de B.','Une balance en équilibre avec 500 g, 100 g et 50 g ; l’objet vaut 650 g, en vert.','Un kilogramme vaut mille grammes ; une tonne vaut mille kilogrammes.','Deux mille trois cent cinquante grammes sont plus lourds que deux mille trois cent cinq grammes.','Feuille en grammes, paquet de référence marqué un kilogramme et camion en tonnes.']
for j,name in enumerate(list(FIGURES)[:5],1):M['cours']['359'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['297']['1']={'fichier':'fiche_balance.png','alt':'Une balance en équilibre : l’objet a la masse des trois masses marquées réunies, soit 650 g.'}
for i,(title,fn) in CASES.items():
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : données connues, masse ou résultat à chercher.' if j==1 else ' : valeurs, classement, estimation ou résultat complétés en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def total_n(m,k,title,kg=None):
 w=1.3;gap=.35;tw=k*w+(k-1)*gap;x0=(7.2-tw)/2
 L=[n(3.6,3.9,title,B,17)]
 for j in range(k):
  x=x0+j*(w+gap)
  L += [rect(x,1,w,1.4,B,B+'!10'),line(x,2,x+w/2,2.4),line(x+w/2,2.4,x+w,2),n(x+w/2,1.5,chr(65+j),B,15),n(x+w/2,.2,val(m,'g'),B,16)]
 L += [line(x0,-.8,x0+tw,-.8,G),line(x0,-.95,x0,-.65,G),line(x0+tw,-.95,x0+tw,-.65,G),n(3.6,-2,'Total : '+val(m*k,'g'),G,21)]
 if kg:L += [n(3.6,-3.5,kg,G,20)]
 return pic(L)
def retirer(total,removed,title):
 rest=total-removed;W=7.2;wr=W*rest/total
 L=[n(3.6,4.1,title,B,17),n(3.6,2.8,'Au départ : '+val(total,'g'),B,17)]
 L += [rect(0,0,wr,.8,G,G+'!15'),rect(wr,0,W-wr,.8,B,B+'!15'),n(wr/2,-1.1,'Reste : '+val(rest,'g'),G,17),n(min(wr+(W-wr)/2,5.9),1.4,'Retiré : '+val(removed,'g'),B,16)]
 L += [n(3.6,-2.8,calc(fmt(total)+'-'+fmt(removed)+'='+fmt(rest))+' g',G,20)]
 return pic(L)
def decomp1(a,u,out,title):
 return pic([n(3.7,2.2,title,B,17),n(1.3,0,val(a,u),B,21),line(2.9,0,3.7,0,G,'->'),n(5.7,0,out,G,20)])
def ranking(items,title,sub):
 L=[n(3.6,2.6,title,B,17),n(3.6,1.3,sub,G,16)]
 for j,(letter,a,new) in enumerate(items):L += [n(3.6,-.3-1.6*j,letter+' : '+val(a,'g'),G if new else B,20)]
 return pic(L)
FIGURES['cours_equilibre'] = pic(balance_body('Une balance en équilibre',left_mass=val(1,'kg'),right_mass=val(1000,'g'),result='Même masse des deux côtés.'))
FIGURES['cours_peser_livre'] = weighing(True,[200,100,50],'Peser un livre')
FIGURES['cours_echanges'] = exchanges([(2,'kg',2000,'g'),(3,'t',3000,'kg'),(4,'kg',4000,'g')],True,'D’autres échanges')
FIGURES['cours_comparer_kg'] = pic(balance_body('Comparer 1 kg et 950 g',tilt=.45,left_mass=val(1000,'g'),right_mass=val(950,'g'),left_new=True,result=calc(q(1000,'g')+'>'+q(950,'g'))))
FIGURES['cours_paquets'] = total_n(250,4,'Quatre paquets de beurre','soit 1 kg')
FIGURES['fiche_unites'] = exchanges([(1,'kg',1000,'g'),(1,'t',1000,'kg')],True,'Les échanges à connaître')
FIGURES['fiche_comparer'] = pic(balance_body('Comparer 2 kg et 1 950 g',tilt=.45,left_mass=val(2000,'g'),right_mass=val(1950,'g'),left_new=True,result=calc(q(2000,'g')+'>'+q(1950,'g'))))
FIGURES['fiche_reste'] = retirer(1000,300,'Retirer une masse')
FIGURES['ex4833_q4_corrige'] = total_n(500,4,'Quatre masses de 500 g','soit 2 kg')
FIGURES['ex4834_q4_corrige'] = decomp1(2305,'g','2 kg et 305 g','Regrouper 2 305 g')
FIGURES['ex4835_q4_corrige'] = pic(balance_body('Comparer en grammes',tilt=-.45,left_mass=val(3005,'g'),right_mass=val(3050,'g'),left_new=True,result=calc(q(3005,'g')+'<'+q(3050,'g'))))
FIGURES['ex4836_q4_corrige'] = ranking([('C',950,False),('D',1050,False),('E',1200,True),('A',1250,False),('B',2000,False)],'Placer la boîte E','Du plus léger au plus lourd')
FIGURES['ex4837_q4_corrige'] = weighing(True,[100,50],'Peser une pomme')
FIGURES['ex4838_q4_corrige'] = weighing(True,[500,200,100],'Une autre pesée',200)
FIGURES['ex4839_q4_corrige'] = retirer(1350,350,'Retirer encore du riz')
FIGURES['ex4840_q4_corrige'] = total_n(750,4,'Quatre cartons de 750 g','soit 3 kg')
FIGURES['ex4841_q4_corrige'] = pic(balance_body('Comparer en grammes',tilt=-.45,left_mass=val(2050,'g'),right_mass=val(2500,'g'),left_new=True,result=calc(q(2050,'g')+'<'+q(2500,'g'))))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
