# -*- coding: utf-8 -*-
"""Issues, sacs, roues, arbres et tableaux ; réponses ajoutées en vert."""
from pathlib import Path
import json,math
FIGURES={};BLUE='otNavy';GREEN='otGreenDark'
def node(x,y,t,c=BLUE):return rf'\node[text={c}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=BLUE,opt=''):return rf'\draw[{c},line width=1pt{","+opt if opt else ""}] ({a[0]:.7f},{a[1]:.7f})--({b[0]:.7f},{b[1]:.7f});'
def rect(x,y,w,h,c=BLUE):return rf'\draw[{c},fill={c}!5,line width=.9pt] ({x:.7f},{y:.7f}) rectangle ({x+w:.7f},{y+h:.7f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def stack(*s):return r'\shortstack{'+r'\\'.join(s)+'}'
def dice(corr=False):
 L=[node(1.5,1,'Six faces équiprobables')]
 for i in range(6):x=(i%3)*1.5;y=-(i//3)*1.3;L += [rect(x-.5,y-.4,1,.8),node(x,y,str(i+1))]
 if corr:
  for k,t in enumerate(['Pairs : 2, 4, 6 — 3 sur 6','Multiples de 3 : 3, 6 — 2 sur 6','Diviseurs de 10 : 1, 2, 5 — 3 sur 6']):L.append(node(1.5,-2.5-k*.7,t,GREEN))
 return pic(L)
def tokens(values,title,corr=False,footer=()):
 ncol=4 if len(values)==8 else min(5,len(values));W=(ncol-1)*1.05;rows=math.ceil(len(values)/ncol)
 L=[node(W/2,1,title)]
 for i,t in enumerate(values):
  x=(i%ncol)*1.05;y=-(i//ncol)*1.05;c={'R':'otRed','V':'otGreenDark','B':BLUE,'?':'otMuted'}.get(t,BLUE)
  L += [rf'\draw[{GREEN if corr else c},fill={c}!7,line width=1pt] ({x:.7f},{y:.7f}) circle (.34);',node(x,y,t,c)]
 for k,t in enumerate(footer):L.append(node(W/2,-rows*1.05-.05-k*.7,t,GREEN if corr else BLUE))
 return pic(L)
def bag(corr=False):return tokens(['R']*2+['V']*3+['B']*5,'Jetons du sac',corr,['R : rouge ; V : vert ; B : bleu']+(['R : 2 sur 10 ; V : 3 sur 10','B : 5 sur 10 ; pas B : 5 sur 10'] if corr else []))
def wheel_part(angles,labels,cy=0,split=False):
 L=[];start=90;r=1.25
 for k,(a,t) in enumerate(zip(angles,labels)):
  end=start+a;L.append(rf'\path[draw=otNavy,fill=otNavy!{6+5*k},line width=1pt] (0,{cy})--++({start}:{r}) arc ({start}:{end}:{r})--cycle;')
  if not(split and k==0):
   m=math.radians((start+end)/2);L.append(node(.74*math.cos(m),cy+.74*math.sin(m),str(t)))
  start=end
 if split:
  L += [line((0,cy),(-r,cy),GREEN,'dashed'),node(-.5,cy+.5,'1',GREEN),node(-.5,cy-.5,'1',GREEN)]
 return L
def wheel(corr=False):
 L=wheel_part([90]*4,[1,2,3,4]);L.insert(0,node(0,2,'Quatre secteurs égaux'))
 if corr:L += [node(0,-2,'Chaque numéro : 1 sur 4',GREEN),node(0,-2.7,'Pairs 2 ou 4 : 2 sur 4',GREEN)]
 return pic(L)
def wheels(corr=False):
 L=[node(0,2,'Roue A : quatre secteurs égaux')]+wheel_part([90]*4,[1,2,3,4])
 L += [node(0,-2,'Roue B : une moitié, deux quarts')]+wheel_part([180,90,90],[1,2,3],-4,split=corr)
 if corr:L += [node(0,-6,'A : chaque numéro, 1 sur 4',GREEN),node(0,-6.7,'B : numéro 1, 2 sur 4',GREEN),node(0,-7.4,'B : numéros 2 et 3, 1 sur 4 chacun',GREEN)]
 return pic(L)
def cards(corr=False):
 L=[node(2.3,1,'Jeu de 52 cartes sans joker')]
 rows=[('Cœur','rouge'),('Carreau','rouge'),('Pique','noir'),('Trèfle','noir')]
 for k,(fam,col) in enumerate(rows):
  y=-k*.85;L += [node(.8,y,fam),node(2.5,y,col,'otRed' if col=='rouge' else BLUE),node(4,y,'13 cartes')]
 if corr:
  for k,t in enumerate(['Rois : 4 ; figures : 12','As rouges : 2 ; neuf de trèfle : 1','Piques : 13 ; as : 4']):L.append(node(2.3,-3.9-k*.7,t,GREEN))
 return pic(L)
def comparison(corr=False):
 L=[node(2,1,'Deux sacs, même type de jetons')]
 for j,(name,total,red) in enumerate([('A',6,3),('B',10,4)]):
  cy=-j*3.3;L.append(node(-.8,cy-.5,name))
  for i in range(total):
   cols=3 if total==6 else 5
   x=(i%cols)*(1.4 if total==6 else 1.0)+(.6 if total==6 else 0);y=cy-(i//cols)*1.0;t='R' if i<red else 'B';c='otRed' if t=='R' else BLUE
   L += [rf'\draw[{c},fill={c}!7] ({x},{y}) circle (.3);',node(x,y,t,c)]
  if corr:L.append(node(2,cy-2.2,('A : 3 sur 6 = 15 sur 30' if name=='A' else 'B : 4 sur 10 = 12 sur 30'),GREEN))
 L.append(node(2,-6.2,'R : rouge ; B : bleu'))
 if corr:L.append(node(2,-6.9,stack('A offre davantage','de chances de rouge'),GREEN))
 return pic(L)
def memory(corr=False):
 L=[node(1.8,1,'Trois lancers déjà réalisés')]
 for k in range(3):L += [rect(k*1.8-.5,-.4,1,.8),node(k*1.8,0,'P'),node(k*1.8,-.95,f'Lancer {k+1}')]
 L += [node(1.8,-2,'Lancer suivant : indépendant'),rect(1.1,-3.1,1.4,.8),node(1.8,-2.7,'?')]
 if corr:L += [node(1.8,-4,'P : 1 sur 2 ; F : 1 sur 2',GREEN),node(1.8,-4.7,'Le prochain résultat reste inconnu',GREEN)]
 return pic(L)
def tree(corr=False):
 L=[node(1.2,2.65,'1er lancer'),node(3.2,2.65,'2e lancer'),node(5.0,2.65,'Couple')]
 L.append(r'\fill[otNavy] (0,0) circle (2pt);')
 for j,first in enumerate(['P','F']):
  y=1.2 if j==0 else -1.2;L += [line((0,0),(.9,y)),node(1.2,y,first)]
  for k,second in enumerate(['P','F']):
   yy=y+(.6 if k==0 else -.6);L += [line((1.5,y),(2.9,yy)),node(3.2,yy,second if corr else '?',GREEN if corr else BLUE),node(5.0,yy,f'({first} ; {second})' if corr else '(? ; ?)',GREEN if corr else BLUE)]
 if corr:L.append(node(2.5,-2.8,stack('Exactement un P :','(P ; F) ou (F ; P)'),GREEN))
 return pic(L)
def couples(corr=False,highlight=False):
 w=1.1;h=.78;W=5*w
 L=[node(W/2,1.35,'Deux tours de roue : couples ordonnés')]
 for j in range(6):L.append(line((j*w,.4),(j*w,.4-5*h),'otRule','line width=.5pt'))
 for i in range(6):L.append(line((0,.4-i*h),(W,.4-i*h),'otRule','line width=.5pt'))
 L.append(node(w/2,.4-h/2,stack('1er','/ 2e')))
 for k in range(1,5):L += [node((k+.5)*w,.4-h/2,str(k)),node(w/2,.4-(k+.5)*h,str(k))]
 for a in range(1,5):
  for b in range(1,5):
   x=(b+.5)*w;y=.4-(a+.5)*h
   if corr and highlight and (a+b==5 or (a,b) in [(1,1),(4,4)]):
    L.append(rect(b*w+.07,.4-(a+1)*h+.08,w-.14,h-.16,GREEN))
   L.append(node(x,y,f'({a};{b})' if corr else '?',GREEN if corr else BLUE))
 L += [node(W/2,-4.35,'Ligne : 1er ; colonne : 2e')]
 if corr:L.append(node(W/2,-5.05,'6 couples gagnants sur 16' if highlight else '16 couples ; chacun : 1 sur 16',GREEN))
 return pic(L)
def construct(corr=False):return tokens((['V']*3+['B']*5) if corr else ['?']*8,'Huit jetons à colorier',corr,['V : vert ; B : bleu']+(['3 verts : 3 chances sur 8','Pour une chance sur deux : 4 verts'] if corr else []))
def echelle():
 L=[node(4.5,2.35,'Situer des chances : dé à six faces et pièce')]
 L.append(r'\draw[otNavy,line width=1.4pt] (0,0)--(9,0);')
 haut=[('obtenir 7','avec le dé'),('obtenir 6','avec le dé'),('pile','avec la pièce'),('ne pas','obtenir 6'),('obtenir','moins de 7')]
 bas=[('impossible',),('peu de','chances'),('une chance','sur deux'),('beaucoup','de chances'),('certain',)]
 for k in range(5):
  x=2.25*k
  L.append(rf'\fill[{GREEN}] ({x:.3f},0) circle (2.6pt);')
  L.append(node(x,1.05,r'\small '+stack(*haut[k]),GREEN))
  L.append(rf'\draw[otMuted,line width=.5pt] ({x:.3f},.5)--({x:.3f},.12);')
  L.append(node(x,-.65,r'\small '+stack(*bas[k]),BLUE))
 return pic(L)
# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

def avec(t, lignes):
    return t.replace('\n\\end{tikzpicture}', '\n' + '\n'.join(lignes) + '\n\\end{tikzpicture}')


def q4_4242():
    L = [node(1.5, 1, 'Dé à six faces')]
    for i in range(6):
        x, y = (i % 3) * 1.5, -(i // 3) * 1.3
        c = GREEN if i >= 4 else BLUE
        L += [rf'\draw[{c},fill={c}!{12 if i >= 4 else 5},line width=1pt] ({x - .5:.2f},{y - .4:.2f}) rectangle ({x + .5:.2f},{y + .4:.2f});', node(x, y, str(i + 1), c)]
    L += [node(1.5, -2.4, 'supérieur à 4 (vert) : 5 et 6, 2 sur 6', GREEN), node(1.5, -3.1, 'pas supérieur à 4 : 4 sur 6 ; 2 + 4 = 6', BLUE)]
    return pic(L)


def q4_4246():
    L = [node(0, 2, 'Roue en quatre quarts égaux')] + wheel_part([90] * 4, [1, 1, 2, 3])
    L += [node(0, -2, '« 2 ou 3 » : 2 quarts, 2 sur 4', GREEN), node(0, -2.7, '« 1 » : 2 quarts, 2 sur 4 aussi', GREEN)]
    return pic(L)


def q4_4249():
    L = [node(2.3, 1, 'Jeu de 52 cartes')]
    for k, (fam, col) in enumerate([('Cœur', 'rouge'), ('Carreau', 'rouge'), ('Pique', 'noir'), ('Trèfle', 'noir')]):
        y = -k * .85
        c = GREEN if col == 'rouge' else BLUE
        L += [node(.8, y, fam, c), node(2.5, y, col, c), node(4, y, '13 cartes', c)]
    L += [node(2.3, -3.9, 'rouges : 13 + 13 = 26 sur 52', GREEN), node(2.3, -4.6, 'la moitié de 52 : une chance sur deux', GREEN)]
    return pic(L)


def q4_4251():
    L = [node(3.6, 1, 'Quatre lancers déjà faits, puis le 5e')]
    for k, t in enumerate(['P', 'P', 'P', 'F']):
        L += [rect(k * 1.5 - .45, -.4, .9, .8), node(k * 1.5, 0, t)]
    L += [rf'\draw[{GREEN},fill={GREEN}!8,line width=1pt] (5.55,-.4) rectangle (6.45,.4);', node(6.0, 0, '?', GREEN)]
    L += [node(3.6, -1.1, '5e lancer : pile 1 sur 2, face 1 sur 2', GREEN), node(3.6, -1.8, 'les lancers précédents ne comptent pas', GREEN)]
    return pic(L)


def q4_4254():
    w = 1.1
    h = .78
    W = 5 * w
    L = [node(W / 2, 1.35, 'Les doubles : la diagonale')]
    for j in range(6):
        L.append(line((j * w, .4), (j * w, .4 - 5 * h), 'otRule', 'line width=.5pt'))
    for i in range(6):
        L.append(line((0, .4 - i * h), (W, .4 - i * h), 'otRule', 'line width=.5pt'))
    L.append(node(w / 2, .4 - h / 2, stack('1er', '/ 2e')))
    for k in range(1, 5):
        L += [node((k + .5) * w, .4 - h / 2, str(k)), node(w / 2, .4 - (k + .5) * h, str(k))]
    for a in range(1, 5):
        for b in range(1, 5):
            if a == b:
                L.append(rect(b * w + .07, .4 - (a + 1) * h + .08, w - .14, h - .16, GREEN))
            L.append(node((b + .5) * w, .4 - (a + .5) * h, f'({a};{b})', GREEN if a == b else 'otMuted'))
    L.append(node(W / 2, -4.35, '4 doubles sur 16 couples : 4 chances sur 16', GREEN))
    return pic(L)


FIGURES['310_q4_4242'] = q4_4242()
FIGURES['310_q4_4243'] = tokens(['R'] * 4 + ['V'] * 3 + ['B'] * 5, 'Sac modifié : 12 jetons', True, ['R : rouge ; V : vert ; B : bleu', 'rouge : 4 sur 12 ; bleu : 5 sur 12', 'la moitié de 12 est 6 : bleu, moins d’une chance sur deux'])
FIGURES['310_q4_4246'] = q4_4246()
FIGURES['310_q4_4249'] = q4_4249()
FIGURES['310_q4_4255'] = tokens(['R'] * 6 + ['B'] * 6, 'Sac B avec 2 rouges de plus', True, ['R : rouge ; B : bleu', '6 rouges et 6 bleus : 6 chances sur 12', 'une chance sur deux'])
FIGURES['310_q4_4251'] = q4_4251()
FIGURES['310_q4_4252'] = avec(tree(True), [node(2.5, -3.9, stack('Aucun pile : seulement (F ; F)', '1 chance sur 4 ; au moins un pile : 3 sur 4'), GREEN)])
FIGURES['310_q4_4254'] = q4_4254()
FIGURES['310_q4_4257'] = tokens(['V'] * 6 + ['B'] * 2, 'Huit jetons : 3 chances sur 4 de vert', True, ['V : vert ; B : bleu', 'deux sacs de 4 (3 verts) : 6 verts sur 8'])
FIGURES['310_q4_4262'] = tokens(['V'] * 5 + ['B'] * 5, 'Jeu A avec 2 verts de plus', True, ['V : vert ; B : bleu', '5 verts et 5 bleus : 5 chances sur 10'])


C={'cours':{'311':{}},'exercices':{}}
def declare(cat,eid,pos,key,t,alt):
 FIGURES[key]=t;C[cat].setdefault(str(eid),{})[str(pos)]={'fichier':key+'.png','alt':alt}
for pos,name,t,alt in [
 (1,'roue',wheel(True),'Roue à quatre secteurs superposables et numéros un à quatre, chaque numéro une chance sur quatre'),
 (2,'arbre',tree(True),'Arbre des quatre couples ordonnés de deux lancers, distinction pile face et face pile'),
 (3,'de',dice(),'Six numéros du dé classique équilibré, tous les résultats possibles'),
 (4,'sac',bag(True),'Dix jetons et comptes de chances par couleur, deux rouges trois verts cinq bleus'),
 (5,'memoire',memory(True),'Trois piles passés puis un résultat inconnu, pile et face gardent une chance sur deux'),
 (6,'tableau',couples(True),'Seize couples ordonnés de deux tours d’une roue à quatre secteurs égaux'),
 (7,'echelle',echelle(),'Ligne des chances de impossible à certain : obtenir 7, obtenir 6, pile, ne pas obtenir 6, obtenir moins de 7')]:declare('cours',311,pos,'310_cours_'+name,t,alt)
for eid,name,en,co,a,b in [
 (4242,'de',dice(),dice(True),'Six faces numérotées du dé sans liste des évènements demandés','Listes favorables complétées en vert pour pairs multiples de trois et diviseurs de dix'),
 (4243,'sac',bag(),bag(True),'Dix jetons identifiés par R V B, sans compte de chances réponse','Comptes de chances ajoutés en vert pour les trois couleurs et le contraire de bleu'),
 (4246,'roues',wheels(),wheels(True),'Deux roues, quatre secteurs égaux sur A et moitié plus deux quarts sur B, sans chance réponse','Grand secteur de B partagé en deux quarts, comptes corrects ajoutés en vert'),
 (4249,'cartes',cards(),cards(True),'Quatre familles de treize cartes et leurs couleurs, sans liste favorable réponse','Comptes des rois figures as rouges neuf de trèfle piques et as complétés en vert'),
 (4255,'comparaison',comparison(),comparison(True),'Deux sacs, trois rouges parmi six jetons et quatre rouges parmi dix, sans conclusion','Comptes comparés sur trente en vert, quinze pour A contre douze pour B'),
 (4251,'independance',memory(),memory(True),'Trois piles déjà obtenus et prochain lancer inconnu, aucune prédiction de résultat','Pile et face gardent une chance sur deux, résultat suivant toujours inconnu'),
 (4252,'arbre',tree(),tree(True),'Arbre à compléter au second lancer et pour les couples finaux, sans réponse','Quatre couples en vert, pile face et face pile distincts, exactement un pile indiqué'),
 (4254,'tableau',couples(),couples(True),'Tableau quatre par quatre à compléter avec couples ordonnés des deux tours','Seize couples ordonnés complétés en vert, une chance sur seize par couple'),
 (4257,'construction',construct(),construct(True),'Huit jetons non coloriés à compléter, sans répartition réponse','Une solution de trois verts et cinq bleus, puis besoin de quatre verts expliqué en vert'),
 (4262,'synthese',couples(),couples(True,True),'Tableau sans couple gagnant désigné pour comparer les deux jeux et inventer une règle','Six cases gagnantes en vert, quatre couples de somme cinq et deux couples ajoutés')]:
 declare('exercices',eid,1,f'310_{name}_enonce',en,a);declare('exercices',eid,2,f'310_{name}_corrige',co,b)
C['fiches']={'249':{'1':{'fichier':'310_cours_echelle.png','alt':'Ligne des chances de impossible à certain, une chance sur deux au milieu'},'2':{'fichier':'310_cours_arbre.png','alt':'Arbre des quatre couples de deux lancers de pièce'}}}
for eid, alt in {4242: 'Dé : 5 et 6 en vert, supérieurs à 4, 2 sur 6 ; les quatre autres faces, 4 sur 6',
                 4243: 'Douze jetons : 4 rouges, 3 verts, 5 bleus',
                 4246: 'Roue en quatre quarts : le 1 occupe deux quarts, le 2 et le 3 un quart chacun',
                 4249: 'Quatre familles de 13 cartes : cœur et carreau rouges, 26 sur 52',
                 4255: 'Sac B avec 6 rouges et 6 bleus : une chance sur deux',
                 4251: 'Quatre lancers P, P, P, F puis un cinquième lancer inconnu : 1 sur 2',
                 4252: 'Arbre des deux lancers : aucun pile seulement pour (F ; F), 1 sur 4',
                 4254: 'Tableau des 16 couples : les 4 doubles sur la diagonale',
                 4257: 'Huit jetons : 6 verts et 2 bleus, 3 chances sur 4',
                 4262: 'Dix jetons : 5 verts et 5 bleus, une chance sur deux'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    declare('exercices', eid, len(_l) + 1, '310_q4_%d' % eid, FIGURES['310_q4_%d' % eid], alt)

if __name__ == '__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
