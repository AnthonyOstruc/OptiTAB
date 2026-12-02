# -*- coding: utf-8 -*-
"""Numération en six rangs, paquets et droites lisibles, sans réponse en énoncé."""
from pathlib import Path
import json
FIGURES={};BLUE='otNavy';GREEN='otGreenDark'
def num(n):return f'{n:,}'.replace(',','~')
def node(x,y,t,c=BLUE):return rf'\node[text={c}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=BLUE,opt=''):return rf'\draw[{c},line width=1pt{","+opt if opt else ""}] ({a[0]:.7f},{a[1]:.7f})--({b[0]:.7f},{b[1]:.7f});'
def rect(x,y,w,h,c=BLUE):return rf'\draw[{c},fill={c}!5,line width=.9pt] ({x:.7f},{y:.7f}) rectangle ({x+w:.7f},{y+h:.7f});'
def stack(*s):return r'\shortstack{'+r'\\'.join(s)+'}'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def ranks(n,corr=False,footer=()):
 L=[node(2.4,2.1,'Deux classes, six rangs'),node(1.2,1.3,'Mille'),node(3.6,1.3,'Unités simples')]
 for k in range(7):L.append(line((k*.8,.85),(k*.8,-.8),'otRule'))
 L += [line((0,.1),(4.8,.1)),line((0,-.8),(4.8,-.8),'otRule')]
 for k,(h,v) in enumerate(zip(['CM','DM','UM','c','d','u'],str(n).zfill(6))):L += [node((k+.5)*.8,.5,h),node((k+.5)*.8,-.35,v,GREEN if corr else BLUE)]
 for k,t in enumerate(footer):L.append(node(2.4,-1.55-k*.7,t,GREEN if corr else BLUE))
 return pic(L)
def groups(vals,corr=False,footer=()):
 L=[node(1.8,1,'Organisation des paquets')]
 for k,(name,v) in enumerate(zip(['Milliers','Centaines','Dizaines','Unités'],vals)):
  y=-k*.9;L += [node(.4,y,name),rect(2,y-.3,1.2,.6,GREEN if corr else BLUE),node(2.6,y,str(v),GREEN if corr else BLUE)]
 for k,t in enumerate(footer):L.append(node(1.8,-3.8-k*.7,t,GREEN if corr else BLUE))
 return pic(L)
def packets(n,corr=False):
 if not corr:return ranks(n)
 q,r=divmod(n,10);c,s=divmod(n,100)
 return pic([node(2,1,'Compter tous les paquets'),node(2,0,num(n)),node(2,-1,'Dizaines : '+num(q),GREEN),node(2,-1.7,'Unités restantes : '+num(r),GREEN),node(2,-2.7,'Centaines : '+num(c),GREEN),node(2,-3.4,'Unités restantes : '+num(s),GREEN)])
ORDER_VALUES=[86400,9980,86040,100000,85999]
def cards(values,title,corr=False):
 L=[node(2,1,title)]
 for k,v in enumerate(values):y=-k*1.0;L += [rect(.65,y-.32,2.7,.64,GREEN if corr else BLUE),node(2,y,num(v),GREEN if corr else BLUE)]
 return pic(L)
def compare():return pic([node(2.2,1,'Le premier rang différent décide'),node(2.2,0,stack('62~409','62~490')),node(2.2,-1.4,'Aux dizaines : 0 est inférieur à 9',GREEN),node(2.2,-2.1,'62~409 < 62~490',GREEN)])
def decompose(corr=False):
 if not corr:return ranks(307052)
 return pic([node(2.2,1,'Plusieurs écritures, même quantité'),node(2.2,0,'307~052'),node(2.2,-1,'307 milliers et 52 unités',GREEN),node(2.2,-1.9,'306 milliers et 1~052 unités',GREEN),node(2.2,-2.8,'Un millier échangé en 1~000 unités',GREEN)])
# Chaque axe a quatre intervalles et deux valeurs fixes, points aux positions données.
AXES=[(7420,1,'A',3,True),(18500,10,'B',2,False),(34000,100,'C',3,True),(150000,1000,'D',2,False),(200000,10000,'E',3,True),(100000,100000,'F',2,False)]
def axes_pair(pair,corr=False):
 L=[]
 for k,index in enumerate([pair*2,pair*2+1]):
  origin,step,label,pos,given=AXES[index];y=-k*3.2
  L += [node(2.5,y+1.0,f'Axe {index+1}'),line((0,y),(5.35,y),BLUE,'->')]
  for j in range(5):L.append(line((j*1.25,y-.1),(j*1.25,y+.1)))
  L += [node(0,y-.55,num(origin)),node(5,y-.55,num(origin+4*step))]
  if given or corr:
   x=pos*1.25;c=GREEN if corr else BLUE;L += [rf'\fill[{c}] ({x:.7f},{y:.7f}) circle (2.2pt);',node(x,y+.45,label,c)]
  if corr:L.append(node(2.5,y-1.25,f'Pas {num(step)} ; {label} = {num(origin+step*pos)}',GREEN))
 return pic(L)
def course_axis():
 L=[node(2.5,1.25,'Quatre intervalles égaux'),line((0,0),(5.35,0),BLUE,'->')]
 for j in range(5):L.append(line((j*1.25,-.1),(j*1.25,.1)))
 L += [node(0,-.5,'41~000'),node(5,-.5,'43~000'),node(2.5,.55,'Pas : 500',GREEN),rf'\fill[otGreenDark] (3.75,0) circle (2.2pt);',node(3.75,-1.2,'42~500',GREEN)]
 return pic(L)
def bounds(corr=False,course=False):
 if course:
  return pic([node(2.5,1,'Des bornes selon la précision'),node(2.5,0,'27~400 < 27~436 < 27~500',GREEN),node(2.5,-.7,'Centaines consécutives'),node(2.5,-1.8,'27~000 < 27~436 < 28~000',GREEN),node(2.5,-2.5,'Milliers consécutifs')])
 L=[node(2.5,1,'Compteur : 45~678')]
 for k,rank in enumerate(['Dizaines consécutives','Centaines consécutives','Milliers consécutifs']):
  y=-k*1.15;L.append(node(2.5,y,rank))
  L.append(node(2.5,y-.5,[(r'45~670 < 45~678 < 45~680'),(r'45~600 < 45~678 < 45~700'),(r'45~000 < 45~678 < 46~000')][k] if corr else '? < 45~678 < ?',GREEN if corr else BLUE))
 if corr:L += [node(2.5,-4.2,'Recherche : 45~370 à 45~379',GREEN),node(2.5,-4.9,'Dix possibilités',GREEN)]
 return pic(L)
DIGITS=[0,2,4,6,7,9]
def digit_cards(corr=False):
 L=[node(2.5,1.1,'Six cartes, chacune une seule fois')]
 for k,d in enumerate(DIGITS):x=k*.95;L += [rect(x-.33,-.4,.66,.8),node(x,0,str(d))]
 if corr:
  for k,t in enumerate(['Maximum : 976~420','Minimum : 204~679','Maximum sous 500~000 : 497~620']):L.append(node(2.5,-1.3-k*.75,t,GREEN))
 return pic(L)
def cartons(corr=False):
 L=[node(2.1,1.4,'Un carton : dix boîtes'),rect(-.5,-1.55,5.1,2.1)]
 for k in range(10):
  x=(k%5)*.95;y=-(k//5)*.85;L += [rect(x-.35,y-.27,.7,.54),node(x,y,'100')]
 L += [node(2.1,-2.4,'Une boîte : 100 filtres')]
 if corr:
  for k,t in enumerate(['Un carton : 1~000 filtres','278 cartons complets','Reste : 4 boîtes et 60 filtres','Il manque 540 pour le carton suivant']):L.append(node(2.1,-3.2-k*.7,t,GREEN))
 return pic(L)
INVENTORY=[('Alizé',105408),('Bouleau',105480),('Cèdre',99508),('Dune',150048),('Érable',105048)]
def inventory(corr=False):
 vals=sorted(INVENTORY,key=lambda z:z[1],reverse=True) if corr else INVENTORY
 L=[node(2.1,1,'Fiches des centres fictifs'),node(.4,.1,'Centre'),node(3.5,.1,'Fiches'),line((-.4,-.3),(4.5,-.3))]
 for k,(n,v) in enumerate(vals):y=-1-k*.8;L += [node(.4,y,n),node(3.5,y,num(v),GREEN if corr else BLUE)]
 if corr:L.append(node(2.1,-5.25,'Ordre décroissant',GREEN))
 return pic(L)
def materiel():
 s=.17;L=[node(2.6,2.45,'Des paquets de dix')]
 L.append(rf'\draw[otNavy,fill=otNavy!8,line width=.5pt,step={s}] (0,0) grid ({10*s:.2f},{10*s:.2f});')
 L.append(rf'\draw[otNavy,line width=1pt] (0,0) rectangle ({10*s:.2f},{10*s:.2f});')
 L.append(rf'\draw[otNavy,fill=otNavy!8,line width=.5pt,step={s}] (2.9,0) grid ({2.9+s:.2f},{10*s:.2f});')
 L.append(rf'\draw[otNavy,line width=1pt] (2.9,0) rectangle ({2.9+s:.2f},{10*s:.2f});')
 L.append(rf'\draw[otNavy,fill=otNavy!8,line width=1pt] (4.7,0) rectangle ({4.7+s:.2f},{s:.2f});')
 L += [node(.85,-.4,'1 centaine'),node(2.99,-.4,'1 dizaine'),node(4.79,-.4,'1 unité')]
 L += [node(.85,-.9,r'\small = 10 dizaines',GREEN),node(2.99,-.9,r'\small = 10 unités',GREEN)]
 L.append(node(2.6,-2.0,r'\small '+stack('10 centaines = 1 millier','10 milliers = 1 dizaine de mille','10 dizaines de mille = 1 centaine de mille'),GREEN))
 return pic(L)

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def axe4(origin, step, points, titre, notes):
    L = [node(2.5, 1.2, titre), line((0, 0), (5.35, 0), BLUE, '->')]
    for j in range(5):
        L.append(line((j * 1.25, -.1), (j * 1.25, .1)))
    L += [node(0, -.5, num(origin)), node(5, -.5, num(origin + 4 * step))]
    for pos, lab, c in points:
        x = pos * 1.25
        L += [rf'\fill[{c}] ({x:.4f},0) circle (2.2pt);', node(x, .5, lab, c)]
    for k, t in enumerate(notes):
        L.append(node(2.5, -1.2 - .65 * k, t, GREEN))
    return pic(L)


def q4_4296():
    w = 5.4
    lo, hi = 86000, 86450
    u = w / (hi - lo)
    L = [node(2.7, 1.2, 'Intercaler entre 86 040 et 86 400'), line((0, 0), (w + .3, 0), BLUE, '->')]
    for v, lab, c, h in [(86040, '86~040', BLUE, .45), (86250, '86~250', GREEN, .45), (86400, '86~400', BLUE, .45)]:
        x = (v - lo) * u
        L += [rf'\fill[{c}] ({x:.4f},0) circle (2.2pt);', node(x, h, lab, c)]
    L += [node(2.7, -.6, 'centaines : 0 < 2 < 4', GREEN), node(2.7, -1.25, '86~040 < 86~250 < 86~400', GREEN)]
    return pic(L)


def q4_4300():
    L = [node(2.5, 1.1, 'Juste au-dessus de 700~000')]
    for k, d in enumerate([7, 0, 2, 4, 6, 9]):
        x = k * .95
        c = OR if k == 0 else GREEN
        L += [rect(x - .33, -.4, .66, .8, c), node(x, 0, str(d), c)]
    L += [node(2.5, -1.05, '7 en tête, puis les autres dans l’ordre croissant', GREEN), node(2.5, -1.75, '702~469', GREEN)]
    return pic(L)


def q4_4301():
    u = .00004
    L = [node(3.0, 1.3, 'Comparer deux inventaires')]
    L += [rect(0, .2, 150048 * u, .55, GREEN), node(150048 * u / 2, .475, 'Dune : 150~048', GREEN)]
    L += [rect(0, -.6, 99508 * u, .55, BLUE), node(99508 * u / 2, -.325, 'Cèdre : 99~508', BLUE)]
    L += [rf'\draw[{OR},dashed,line width=.9pt] ({99508 * u:.4f},-.6) rectangle ({150048 * u:.4f},-.05);', node((99508 + 150048) / 2 * u, -.325, '50~540', OR)]
    L.append(node(3.0, -1.25, '150~048 − 99~508 = 50~540', GREEN))
    return pic(L)


Q312 = {
    '312_q4_4287': ranks(300009, True, ['trois-cent-mille-neuf : 300~009', 'quatre zéros']),
    '312_q4_4288': ranks(5587, True, ['en cachant le 7 : 558 dizaines', '558 × 10 + 7 = 5~587']).replace(node(.4, -.35, '0', GREEN) + chr(10), '').replace(node(1.2, -.35, '0', GREEN) + chr(10), ''),
    '312_q4_4290': ranks(378514, True, ['368~514 + 10~000 = 378~514', 'seul le chiffre DM change : 6 devient 7']),
    '312_q4_4296': q4_4296(),
    '312_q4_4292': ranks(307052, True, ['en cachant le 2 : 30~705 dizaines', '30~705 × 10 + 2 = 307~052']),
    '312_q4_4294': axe4(150000, 1000, [(1, '151~000', GREEN), (3, '153~000', GREEN)], 'Quatre intervalles, pas de 1~000', ['un pas après 150~000 ; un pas avant 154~000']),
    '312_q4_4295': cards([100000, 999999], 'Six chiffres : le plus petit, le plus grand', True).replace(chr(10) + r'\end{tikzpicture}', chr(10) + node(2, -1.75, 'le suivant, 1~000~000, a sept chiffres', GREEN) + chr(10) + r'\end{tikzpicture}'),
    '312_q4_4300': q4_4300(),
    '312_q4_4298': ranks(300000, True, ['300 milliers : 300 cartons de 1~000', 'aucun filtre ne reste']),
    '312_q4_4301': q4_4301(),
}


C={'cours':{'313':{}},'exercices':{}}
def declare(cat,eid,pos,key,t,alt):
 FIGURES[key]=t;C[cat].setdefault(str(eid),{})[str(pos)]={'fichier':key+'.png','alt':alt}
for pos,name,t,alt in [
 (1,'classes',ranks(236048,True,['236~048']),'Tableau de six rangs pour deux cent trente-six mille quarante-huit, deux classes et zéros conservés'),
 (2,'echanges',groups([4,4,5,9],True,['Après échanges : 4~459']),'Organisation après échanges de deux milliers vingt-trois centaines quatorze dizaines et dix-neuf unités, total quatre mille quatre cent cinquante-neuf'),
 (3,'paquets',packets(7582,True),'Sept mille cinq cent quatre-vingt-deux, sept cent cinquante-huit dizaines reste deux et soixante-quinze centaines reste quatre-vingt-deux'),
 (4,'comparer',compare(),'Comparaison de soixante-deux mille quatre cent neuf et soixante-deux mille quatre cent quatre-vingt-dix, dizaines décisives'),
 (5,'encadrer',bounds(course=True),'Deux encadrements de vingt-sept mille quatre cent trente-six, aux centaines puis aux milliers'),
 (6,'axe',course_axis(),'Portion de demi-droite de quarante et un mille à quarante-trois mille, quatre intervalles de cinq cents et point quarante-deux mille cinq cents'),
 (7,'materiel',materiel(),'Une plaque de cent carreaux pour une centaine, une barre de dix pour une dizaine, un petit cube pour une unité, et les échanges par dix jusqu’à la centaine de mille')]:declare('cours',313,pos,'312_cours_'+name,t,alt)
for eid,name,en,co,a,b in [
 (4287,'classes',ranks(402708),ranks(402708,True,['402~708']),'Six chiffres dans les rangs CM DM UM c d u, sans écriture en lettres réponse','Lecture par classes et nombre quatre cent deux mille sept cent huit complétés en vert'),
 (4288,'collection',groups([3,24,16,27]),groups([5,5,8,7],True,['Total : 5~587']), 'Collection de trois milliers vingt-quatre centaines seize dizaines et vingt-sept unités, sans total réponse','Paquets normalisés en vert cinq milliers cinq centaines huit dizaines sept unités, total cinq mille cinq cent quatre-vingt-sept'),
 (4290,'rangs',packets(368514),packets(368514,True),'Six chiffres de trois cent soixante-huit mille cinq cent quatorze, sans nombre de paquets réponse','Nombre de dizaines et de centaines avec unités restantes complétés en vert'),
 (4296,'ordre',cards(ORDER_VALUES,'Cinq nombres à classer'),cards(sorted(ORDER_VALUES),'Ordre croissant',True),'Cinq nombres donnés dans le désordre sans classement réponse','Cinq nombres rangés en vert du plus petit au plus grand'),
 (4292,'decomposition',decompose(),decompose(True),'Tableau des rangs du nombre trois cent sept mille cinquante-deux sans décomposition réponse','Deux décompositions en milliers et unités complétées en vert'),
 (4295,'bornes',bounds(),bounds(True),'Trois encadrements de quarante-cinq mille six cent soixante-dix-huit avec bornes inconnues','Encadrements et dix nombres possibles entre les bornes complétés en vert'),
 (4300,'cartes',digit_cards(),digit_cards(True),'Six cartes zéro deux quatre six sept neuf sans nombres construits réponses','Maximum minimum et maximum sous cinq cent mille complétés en vert'),
 (4298,'cartons',cartons(),cartons(True),'Un carton de dix boîtes contenant chacune cent filtres sans total ni nombre de cartons réponse','Millier par carton et organisation du stock en cartons boîtes et filtres complétées en vert'),
 (4301,'inventaires',inventory(),inventory(True),'Tableau de cinq centres fictifs et leurs inventaires sans ordre réponse','Inventaires des centres classés en ordre décroissant en vert')]:
 declare('exercices',eid,1,f'312_{name}_enonce',en,a);declare('exercices',eid,2,f'312_{name}_corrige',co,b)
for pair in range(3):
 declare('exercices',4294,pair+1,f'312_axes_{pair+1}_enonce',axes_pair(pair),f'Deux axes numérotés {pair*2+1} et {pair*2+2}, un point à lire et un point à placer, sans valeurs réponses ajoutées')
 declare('exercices',4294,pair+4,f'312_axes_{pair+1}_corrige',axes_pair(pair,True),f'Deux axes numérotés {pair*2+1} et {pair*2+2}, pas calculés et points lus ou placés en vert')
C['fiches']={'251':{'1':{'fichier':'312_cours_classes.png','alt':'Tableau de numération à deux classes et six rangs pour 236 048'},'2':{'fichier':'312_cours_materiel.png','alt':'Centaine, dizaine et unité représentées, échanges par dix'}}}
for eid, alt in {4287: 'Tableau des rangs : 300 009, quatre zéros',
                 4288: 'Tableau des rangs : 5 587, soit 558 dizaines et 7 unités',
                 4290: 'Tableau des rangs : 378 514, seul le chiffre des dizaines de mille a changé',
                 4296: 'Droite : 86 250 entre 86 040 et 86 400',
                 4292: 'Tableau des rangs : 307 052, soit 30 705 dizaines et 2 unités',
                 4294: 'Droite de 150 000 à 154 000 en quatre pas de 1 000 : 151 000 et 153 000',
                 4295: 'Le plus petit nombre de six chiffres 100 000 et le plus grand 999 999',
                 4300: 'Cartes 7, 0, 2, 4, 6, 9 : 702 469',
                 4298: 'Tableau des rangs : 300 000, soit 300 milliers',
                 4301: 'Barres : Dune 150 048 et Cèdre 99 508, écart 50 540'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    declare('exercices', eid, len(_l) + 1, '312_q4_%d' % eid, Q312['312_q4_%d' % eid], alt)

if __name__ == '__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
