"""Comparer des fractions d’une même unité, avec recoupages et graduations."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark';W=7.2
def n(x,y,t,c=B,size=17):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B,filled=False):return rf'\draw[{c},fill={c+"!15" if filled else "white"},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def frac(a,d):return rf'\dfrac{{{a}}}{{{d}}}'
def fr(a,d):return '$'+frac(a,d)+'$'
def chain(values,signs):
 t=frac(*values[0])
 for sign,value in zip(signs,values[1:]):t+=sign+frac(*value)
 return '$'+t+'$'
def bracket(a,b,y):return [line(a,y,b,y),line(a,y-.12,a,y+.12),line(b,y-.12,b,y+.12)]
def bars(rows,corr,title,conclusions=()):
 L=[n(3.6,3.55,title,B,16)]+bracket(0,W,1.65)+[n(3.6,2.4,'1 unité entière',B,16)]
 for j,(a,d,role) in enumerate(rows):
  y=-2.8*j;show=role=='given' or corr;col=G if corr and role=='rewrite' else B
  L += [n(-.45,y+.4,chr(65+j),B,14)]
  for k in range(d):L += [rect(k*W/d,y,W/d,.8,col,show and k<a)]
  label=fr(a,d) if role=='given' or corr else fr('?',d)
  L += [n(8.1,y+.4,label,col,21)]
 if corr:
  y=-2.8*(len(rows)-1)-1.4
  for j,t in enumerate(conclusions):L += [n(3.6,y-1.6*j,t,G,19)]
 return pic(L)
def grad(den,points,corr,title,conclusions=(),stagger=False):
 L=[n(3.6,3.5 if stagger else 2.4,title,B,16),line(0,0,W,0),n(0,.8,'0',B,16),n(W,.8,'1',B,16)]
 for k in range(den+1):L += [line(k*W/den,-.14,k*W/den,.14)]
 if corr:
  for j,(a,d) in enumerate(points):
   x=W*a/d
   L += [rf'\fill[{G}] ({x:.6f},0) circle (.065);']
   if stagger:
    above=j!=1;y=1.75 if above else -1.75
    L += [line(x,.2 if above else -.2,x,.95 if above else -.95,G),n(x,y,fr(a,d),G,20)]
   else:L += [n(x,-1.3,fr(a,d),G,20)]
  y=-3.5 if stagger else -3
  for j,t in enumerate(conclusions):L += [n(3.6,y-1.6*j,t,G,21)]
 return pic(L)

FIGURES={
 'cours_memes_parts_enonce':bars([(2,7,'given'),(5,7,'given')],False,'Deux parts et cinq parts de même taille'),
 'cours_memes_parts_corrige':bars([(2,7,'given'),(5,7,'given')],True,'Comparer des septièmes',[chain([(2,7),(5,7)],['<'])]),
 'cours_meme_nombre':bars([(3,5,'given'),(3,10,'given')],True,'Trois parts de tailles différentes',[chain([(3,10),(3,5)],['<'])]),
 'cours_recouper':bars([(1,3,'given'),(2,6,'rewrite'),(5,6,'given')],True,'Recouper pour comparer',[chain([(1,3),(2,6),(5,6)],['=','<'])]),
 'cours_graduation':grad(7,[(2,7),(5,7)],True,'Vérifier l’ordre sur une graduation',[chain([(2,7),(5,7)],['<'])]),
 'fiche_comparaison':bars([(2,7,'given'),(5,7,'given')],True,'Des parts de même taille',[chain([(2,7),(5,7)],['<'])]),
}
CASES={
4788:([(3,8,'given'),(3,4,'given'),(6,8,'rewrite')],'Trois parts, deux tailles',[chain([(3,8),(6,8),(3,4)],['<','='])]),
4789:([(5,12,'given'),(8,12,'given'),(7,10,'given'),(3,10,'given')],'Comparer des parts identiques',[chain([(5,12),(8,12)],['<']),chain([(7,10),(3,10)],['>'])]),
4790:([(2,3,'given'),(2,9,'given'),(5,8,'given'),(5,12,'given'),(6,9,'rewrite')],'Même nombre, autres parts',[chain([(2,3),(6,9),(2,9)],['=','>']),chain([(5,8),(5,12)],['>'])]),
4791:([(2,5,'given'),(4,10,'rewrite'),(5,10,'given')],'Passer aux dixièmes',[chain([(2,5),(4,10),(5,10)],['=','<']),chain([(5,10),(1,2)],['='])]),
4794:([(2,6,'given'),(1,3,'given'),(2,6,'rewrite')],'Deux portions à comparer',[chain([(2,6),(1,3)],['='])]),
4795:([(3,5,'given'),(6,10,'rewrite'),(7,10,'given')],'Comparer les coloriages',[chain([(3,5),(6,10),(7,10)],['=','<']),'Parties blanches :',chain([(4,10),(3,10)],['>'])]),
4796:([(4,12,'given'),(4,6,'given'),(8,12,'rewrite')],'Vérifier la taille des parts',[chain([(4,12),(8,12),(4,6)],['<','='])]),
}
for i in range(4788,4797):
 for suffix,c in [('enonce',False),('corrige',True)]:
  if i in CASES:
   rows,title,conclusions=CASES[i];tex=bars(rows,c,title,conclusions)
  elif i==4792:tex=grad(12,[(1,2),(7,12),(2,3)],c,'Une fraction entre deux autres',[chain([(6,12),(7,12),(8,12)],['<','<']),chain([(1,2),(7,12),(2,3)],['<','<'])],True)
  else:tex=grad(4,[(1,4),(2,4),(3,4),(4,4)],c,'Ranger les quarts',[chain([(1,4),(2,4),(3,4),(4,4)],['<','<','<'])])
  FIGURES[f'ex{i}_{suffix}']=tex
M={'cours':{'354':{}},'fiches':{'292':{}},'exercices':{}}
alts=['Deux bandes de même unité, deux septièmes et cinq septièmes à comparer.','Deux septièmes sont plus petits que cinq septièmes, réponse écrite en vert.','Trois dixièmes représentent moins que trois cinquièmes de la même unité.','Un tiers devient deux sixièmes, inférieurs aux cinq sixièmes de la troisième bande.','Deux septièmes se placent avant cinq septièmes sur la même graduation.']
for j,name in enumerate(list(FIGURES)[:5],1):M['cours']['354'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['292']['1']={'fichier':'fiche_comparaison.png','alt':'Deux septièmes et cinq septièmes de la même unité ; comparaison en vert.'}
desc={4788:'Trois huitièmes, trois quarts et recoupage des quarts en huitièmes.',4789:'Cinq et huit douzièmes, puis sept et trois dixièmes, sur des unités identiques.',4790:'Deux tiers et deux neuvièmes, cinq huitièmes et cinq douzièmes, puis recoupage en neuvièmes.',4791:'Deux cinquièmes à réécrire en dixièmes pour les comparer à cinq dixièmes.',4792:'Une graduation en douzièmes pour placer une moitié, sept douzièmes et deux tiers.',4793:'Une graduation en quarts pour ranger quatre fractions et repérer l’unité.',4794:'Deux sixièmes et un tiers de gâteaux identiques, puis même partage en sixièmes.',4795:'Trois cinquièmes et sept dixièmes, avec recoupage et comparaison des parties blanches.',4796:'Quatre douzièmes et quatre sixièmes, avec vérification par recoupage en douzièmes.'}
for i in range(4788,4797):M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{suffix}.png','alt':desc[i]+(' Comparaison ou placement à chercher.' if j==1 else ' Réponses et placements complétés en vert.')} for j,suffix in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_meme_numerateur'] = bars([(2,3,'given'),(2,4,'given'),(2,6,'given')],True,'Deux parts de plus en plus petites',[chain([(2,6),(2,4),(2,3)],['<','<'])])
FIGURES['cours_quarts_huitiemes'] = bars([(3,4,'given'),(6,8,'rewrite'),(5,8,'given')],True,'Recouper les quarts',[chain([(5,8),(6,8),(3,4)],['<','='])])
FIGURES['cours_ranger'] = grad(8,[(1,8),(3,8),(6,8)],True,'Ranger des huitièmes',[chain([(1,8),(3,8),(6,8)],['<','<'])])
FIGURES['cours_moitie'] = bars([(1,2,'given'),(3,8,'given'),(4,6,'given')],True,'Comparer à la moitié',[chain([(3,8),(1,2),(4,6)],['<','<'])])
FIGURES['cours_unite'] = bars([(5,5,'given'),(4,5,'given')],True,'Comparer à l’unité',[chain([(4,5),(5,5)],['<'])])
FIGURES['fiche_meme_numerateur'] = bars([(3,4,'given'),(3,8,'given')],True,'Même numérateur',[chain([(3,8),(3,4)],['<'])])
FIGURES['fiche_recouper'] = bars([(1,2,'given'),(4,8,'rewrite'),(3,8,'given')],True,'Recouper la moitié',[chain([(3,8),(4,8),(1,2)],['<','='])])
FIGURES['fiche_graduation'] = grad(6,[(2,6),(5,6)],True,'Sur une graduation',[chain([(2,6),(5,6)],['<'])])
FIGURES['ex4788_q4_corrige'] = bars([(5,8,'given'),(3,4,'given'),(6,8,'rewrite')],True,'Cinq huitièmes et trois quarts',[chain([(5,8),(6,8),(3,4)],['<','='])])
FIGURES['ex4789_q3_corrige'] = grad(12,[(5,12),(6,12),(8,12)],True,'Une fraction entre les deux',[chain([(5,12),(6,12),(8,12)],['<','<'])],True)
FIGURES['ex4789_q4_corrige'] = bars([(4,9,'given'),(7,9,'given'),(2,9,'given')],True,'Ranger des neuvièmes',[chain([(2,9),(4,9),(7,9)],['<','<'])])
FIGURES['ex4790_q4_corrige'] = bars([(4,5,'given'),(4,10,'given'),(4,8,'given')],True,'Quatre parts de tailles différentes',[chain([(4,10),(4,8),(4,5)],['<','<'])])
FIGURES['ex4791_q4_corrige'] = bars([(4,5,'given'),(8,10,'rewrite'),(7,10,'given')],True,'Quatre cinquièmes en dixièmes',[chain([(4,5),(8,10),(7,10)],['=','>'])])
FIGURES['ex4792_q4_corrige'] = grad(12,[(2,3),(3,4)],True,'Deux tiers et trois quarts',[chain([(8,12),(9,12)],['<']),chain([(2,3),(3,4)],['<'])],True)
FIGURES['ex4793_q4_corrige'] = grad(6,[(1,6),(3,6),(5,6),(6,6)],True,'Ranger des sixièmes',[chain([(1,6),(3,6),(5,6),(6,6)],['<','<','<'])])
FIGURES['ex4794_q4_corrige'] = bars([(1,3,'given'),(2,6,'rewrite'),(3,6,'given')],True,'La part de Zoé',[chain([(1,3),(2,6),(3,6)],['=','<'])])
FIGURES['ex4795_q4_corrige'] = bars([(1,2,'given'),(5,10,'rewrite'),(6,10,'given'),(7,10,'given')],True,'Trois coloriages à ranger',[chain([(5,10),(6,10),(7,10)],['<','<']),chain([(1,2),(3,5),(7,10)],['<','<'])])
FIGURES['ex4796_q1_corrige'] = bars([(1,12,'given'),(1,6,'given')],True,'Une seule part de chaque',[chain([(1,12),(1,6)],['<'])])
FIGURES['ex4796_q4_corrige'] = bars([(3,12,'given'),(1,3,'given'),(4,12,'rewrite')],True,'Un tiers en douzièmes',[chain([(3,12),(4,12),(1,3)],['<','='])])


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
