"""Règles et manipulations : unité explicite, réponses en vert."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark';W=7.2
def n(x,y,t,c=B,size=17):
 return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):
 return rf'\draw[{c},line width=.9pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B,filled=False):
 return rf'\draw[{c},fill={c+"!15" if filled else "white"},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def f(a,d):return rf'\dfrac{{{a}}}{{{d}}}'
def fr(a,d):return '$'+f(a,d)+'$'
def length(whole,a,d):
 return '$'+(str(whole)+r'u+' if whole else '')+f(a,d)+'u$'
def bracket(a,b,y,c=B):
 return [line(a,y,b,y,c),line(a,y-.12,a,y+.12,c),line(b,y-.12,b,y+.12,c)]
def segment(a,b,y,c):
 return [line(a,y,b,y,c,'line width=1.8pt'),line(a,y-.16,a,y+.16,c),line(b,y-.16,b,y+.16,c)]
def axis(den,units,y=0):
 L=[line(0,y,W,y)]
 for k in range(den*units+1):
  x=W*k/(den*units);h=.22 if k%den==0 else .12
  L+=[line(x,y-h,x,y+h)]
 for j in range(units+1):L+=[n(W*j/units,y-.8,str(j),B,17)]
 return L
def measure(den,units,end,corr,title,answer,draw=False):
 unit=W/units
 L=[n(W/2,5,title,B,16),n(unit/2,4.1,'1 unité',B,16)]+bracket(0,unit,3.4)+axis(den,units)
 if not draw or corr:
  x=W*end/units;c=G if corr else B
  L+=segment(0,x,1.7,c)+[line(0,.3,0,1.4,c,'dashed'),line(x,.3,x,1.4,c,'dashed')]
 if corr:L += [n(W/2,-2.3,answer,G,21)]
 return pic(L)
def fold(corr,title='Une bande à plier',trace=False):
 L=[n(W/2,4.5,title,B,16),n(W/2,3.4,'1 unité',B,17)]+bracket(0,W,2.7)
 if not corr:
  L += [rect(0,0,W,.7)]
 else:
  for j,d in enumerate([1,2,4]):
   y=-2.7*j
   for k in range(d):L += [rect(W*k/d,y,W/d,.7,B if j==0 else G)]
   if j<2:L+=[n(W/2,y-.8,'Plier en deux',G,16)]
  for k in range(5):
   label='0' if k==0 else ('1 unité' if k==4 else fr(k,4))
   L += [n(W*k/4,-6.6,label,G,20 if 0<k<4 else 16)]
  if trace:L+=segment(0,W*.75,-8.3,G)+[n(W/2,-9.6,length(0,3,4)+' : 3 cm sur la feuille',G,19)]
 return pic(L)
def grid_tenths(corr,title,both=True):
 L=[n(W/2,5,title,B,16),n(W/2,4.1,'1 unité : dix carreaux',B,16)]+bracket(0,W,3.5)
 for k in range(10):L+=[rect(W*k/10,2,W/10,.7)]
 L+=axis(10,1,0)
 if corr:
  L+=segment(0,W/2,1.1,G)+[n(W/2,-2,'$'+f(1,2)+'='+f(5,10)+'$',G,21)]
 if both:
  L+=axis(10,1,-5)
  if corr:L+=segment(0,W/5,-3.9,G)+[n(W/2,-7,'$'+f(1,5)+'='+f(2,10)+'$',G,21)]
 return pic(L)
def eighths(corr):
 L=[n(W/2,4.2,'La même unité, deux graduations',B,16),n(W/2,3.2,'1 unité',B,17)]+bracket(0,W,2.5)
 for j,d in enumerate([4,8]):
  y=-5.5*j;L+=axis(d,1,y)
  if corr:
   L+=segment(0,W*.75,y+1.2,G)+[n(W/2,y-2.1,length(0,3 if j==0 else 6,d),G,21)]
 if corr:L+=[n(W/2,-9.4,'$'+f(3,4)+'='+f(6,8)+'$',G,21)]
 return pic(L)
def bound(end,lo,corr,title):
 L=[n(W/2,4.4,title,B,16),n(W/2,3.5,'1 unité',B,17)]+bracket(0,W,2.8)+axis(10,1)
 L+=segment(0,W*end,1.4,B)+[line(W*end,.3,W*end,1.1,B,'dashed')]
 if corr:
  for a,y in [(lo,-1.9),(lo+1,-3.6)]:
   x=W*a/10
   L+=[line(x,-.2,x,y+.7,G),n(x,y,fr(a,10),G,20)]
  L += [n(W/2,-5.7,'$'+f(lo,10)+r'u<\text{longueur}<'+f(lo+1,10)+'u$',G,20)]
 return pic(L)
def rebuild(corr):
 L=[n(W/2,3.5,'Une petite bande pour retrouver le tout',B,16),n(.9,2.3,fr(1,4)+' de l’unité',B,17),rect(0,.7,W/4,.7,B,True),n(.9,-.1,'2 cm',B,17)]
 if corr:
  for k in range(4):L += [rect(k*W/4,-2.5,W/4,.7,G,True)]
  L+=bracket(0,W,-3.1,G)+[n(W/2,-4,'1 unité : 8 cm',G,19)]
  for k in range(2):L += [rect(k*W/4,-5.9,W/4,.7,G,True)]
  L+=[n(W/4,-7,'Une demi-unité : 4 cm',G,19)]
 else:
  L += [n(W/2,-2,'À reconstruire sur ta feuille',B,16)]
 return pic(L)
def zero(corr):
 L=[n(W/2,5,'Commencer au zéro',B,17),n(W/2,3.9,'Essai de Noé',B,16)]
 L+=segment(-.8,W*.75,2.5,B)
 L+=[line(-.8,.9,-.8,2.2,B,'dashed'),line(W*.75,.9,W*.75,2.2,B,'dashed'),rect(-.8,0,W+1.1,.6)]
 for k in range(5):L += [line(W*k/4,0,W*k/4,.6),n(W*k/4,-.8,'0' if k==0 else ('1 unité' if k==4 else fr(k,4)),B,18)]
 L+=[n(-.6,-1.8,'Bord',B,14)]
 if corr:
  L+=segment(0,W*.75,-3,G)+[n(W/2,-4.3,length(0,3,4),G,21),n(W/2,-5.6,'Bon tracé : 3 cm sur la feuille',G,17)]
 return pic(L)

FIGURES={
 'cours_ruban_enonce':measure(4,2,1.5,False,'Mesurer un ruban',''),
 'cours_pliages':fold(True,'Plier pour former des quarts'),
 'cours_ruban_corrige':measure(4,2,1.5,True,'Lire les unités et les quarts',length(1,2,4)),
 'cours_dixiemes':grid_tenths(True,'Construire une règle en dixièmes',False),
 'cours_tracer':measure(10,3,2.2,True,'Tracer avec des dixièmes',length(2,2,10),True),
 'cours_encadrer':bound(.44,4,True,'Lire entre deux graduations'),
 'fiche_quarts':measure(4,2,1.75,True,'Une unité puis trois quarts',length(1,3,4)),
}
CASES={
4797:('Lire les unités puis les quarts',lambda c:measure(4,2,1.75,c,'Lire les unités puis les quarts',length(1,3,4))),
4798:('Fabriquer une règle par pliage',lambda c:fold(c,trace=c)),
4799:('Tracer après deux unités',lambda c:measure(4,3,2.25,c,'Tracer après deux unités',length(2,1,4),True)),
4800:('Dixièmes, moitié et cinquième',lambda c:grid_tenths(c,'Dixièmes, moitié et cinquième')),
4801:('Une unité et trois cinquièmes',lambda c:measure(10,2,1.6,c,'Une unité et trois cinquièmes',length(1,6,10),True)),
4802:('Des quarts aux huitièmes',eighths),
4803:('Encadrer la longueur d’une bande',lambda c:bound(.74,7,c,'Encadrer la longueur d’une bande')),
4804:('Reconstituer une unité entière',rebuild),
4805:('Corriger le départ avant zéro',zero),
}
for i,(title,fn) in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(c)
M={'cours':{'355':{}},'fiches':{'293':{}},'exercices':{}}
alts=[
 'Une unité de référence et un ruban dépassant une unité, sur une règle en quarts.',
 'Une bande unité, ses moitiés puis ses quatre quarts après deux pliages, en vert.',
 'Un ruban mesure une unité et deux quarts ; lecture complétée en vert.',
 'Dix carreaux pour une unité ; une demi-unité correspond à cinq dixièmes, en vert.',
 'Tracé en vert de deux unités et deux dixièmes, équivalant à deux unités et un cinquième.',
 'Une bande se termine entre quatre et cinq dixièmes ; encadrement en vert.',
]
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['355'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['293']['1']={'fichier':'fiche_quarts.png','alt':'Lecture en vert d’une unité entière puis de trois quarts de l’unité suivante.'}
for i,(title,fn) in CASES.items():
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : guide de travail, réponse à chercher.' if j==1 else ' : graduations, tracés ou mesures complétés en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def rebuild_half(corr):
 L=[n(W/2,3.5,'Une demi-unité pour retrouver le tout',B,16),n(1.8,2.3,fr(1,2)+' de l’unité',B,17),rect(0,.7,W/2,.7,B,True),n(1.8,-.1,'3 cm',B,17)]
 if corr:
  for k in range(2):L += [rect(k*W/2,-2.5,W/2,.7,G,True)]
  L+=bracket(0,W,-3.1,G)+[n(W/2,-4,'1 unité : 6 cm',G,19)]
 return pic(L)
FIGURES['cours_trois_quarts'] = measure(4,1,.75,True,'Trois quarts d’unité',length(0,3,4))
FIGURES['cours_deux_unites'] = measure(4,3,2.5,True,'Deux unités et deux quarts',length(2,2,4))
FIGURES['cours_unite_dixiemes'] = measure(10,2,1.3,True,'Une unité et trois dixièmes',length(1,3,10))
FIGURES['cours_huitiemes'] = measure(8,2,1.375,True,'Une unité et trois huitièmes',length(1,3,8))
FIGURES['cours_encadrer2'] = bound(.56,5,True,'Entre cinq et six dixièmes')
FIGURES['fiche_dixiemes'] = grid_tenths(True,'Moitié et cinquième en dixièmes')
FIGURES['fiche_tracer'] = measure(4,3,2.25,True,'Tracer deux unités et un quart',length(2,1,4),True)
FIGURES['fiche_encadrer'] = bound(.34,3,True,'Encadrer entre deux traits')
FIGURES['ex4797_q4_corrige'] = measure(4,2,1.25,True,'Une unité et un quart',length(1,1,4))
FIGURES['ex4798_q4_corrige'] = measure(4,1,.25,True,'Un quart d’unité : 1 cm sur la feuille',length(0,1,4),True)
FIGURES['ex4799_q4_corrige'] = measure(4,3,1.75,True,'Une unité et trois quarts',length(1,3,4),True)
FIGURES['ex4800_q4_corrige'] = measure(10,1,.4,True,'Deux cinquièmes en dixièmes','$'+f(2,5)+'u='+f(4,10)+'u$',True)
FIGURES['ex4801_q4_corrige'] = measure(10,2,1.5,True,'Une unité et demie en dixièmes',length(1,5,10),True)
FIGURES['ex4802_q4_corrige'] = measure(8,1,.25,True,'Un quart en huitièmes','$'+f(1,4)+'u='+f(2,8)+'u$',True)
FIGURES['ex4803_q4_corrige'] = bound(.36,3,True,'Une autre bande à encadrer')
FIGURES['ex4804_q4_corrige'] = rebuild_half(True)
FIGURES['ex4805_q4_corrige'] = measure(4,1,.5,True,'Une demi-unité depuis zéro','$'+f(2,4)+'u='+f(1,2)+'u$',True)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
