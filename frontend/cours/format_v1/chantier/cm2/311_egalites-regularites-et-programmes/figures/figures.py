# -*- coding: utf-8 -*-
"""Figures de raisonnement et quadrillages, coordonnées explicites et contrôlables."""
from pathlib import Path
import json
FIGURES={};BLUE='otNavy';GREEN='otGreenDark'
def node(x,y,t,c=BLUE):return rf'\node[text={c}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=BLUE,opt=''):return rf'\draw[{c},line width=1pt{","+opt if opt else ""}] ({a[0]:.7f},{a[1]:.7f})--({b[0]:.7f},{b[1]:.7f});'
def rect(x,y,w,h,c=BLUE,fill=None):return rf'\draw[{c},fill={fill or c+"!5"},line width=.9pt] ({x:.7f},{y:.7f}) rectangle ({x+w:.7f},{y+h:.7f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def stack(*s):return r'\shortstack{'+r'\\'.join(s)+'}'
def flow(title,values,ops,corr=False,footer=()):
 L=[node(.3,1.1,title)]
 for k,v in enumerate(values):
  y=-1.5*k;L += [rect(-.8,y-.325,1.6,.65,GREEN if corr else BLUE),node(0,y,str(v),GREEN if corr else BLUE)]
  if k<len(ops):L += [line((0,y-.45),(0,y-1.05),GREEN if corr else BLUE,'->'),node(1.3,y-.75,ops[k])]
 for k,t in enumerate(footer):L.append(node(.3,-1.5*(len(values)-1)-1.1-k*.65,t,GREEN if corr else BLUE))
 return pic(L)
def symbols():
 def tri(x,y,c):return rf'\draw[{c},line width=1pt] ({x-.22},{y-.17})--({x+.22},{y-.17})--({x},{y+.24})--cycle;'
 def circ(x,y,c):return rf'\draw[{c},line width=1pt] ({x},{y}) circle (.19);'
 L=[node(2.1,1.1,'Un même symbole, une même valeur')]
 for y,right,n in [(0,'triangle','18'),(-1,'rond','14')]:
  L += [tri(.6,y,BLUE),node(1.3,y,'+'),tri(2,y,BLUE) if right=='triangle' else circ(2,y,BLUE),node(2.8,y,'='),node(3.5,y,n)]
 L += [tri(.1,-2.2,GREEN),node(.65,-2.2,'=' ,GREEN),node(1.15,-2.2,'9',GREEN),circ(2.6,-2.2,GREEN),node(3.15,-2.2,'=',GREEN),node(3.65,-2.2,'5',GREEN)]
 return pic(L)
def weights(corr=False):
 L=[node(2.2,1.2,'Deux pesées fictives')]
 for j,(items,total) in enumerate([(['S','S','C'],50),(['S','C'],30)]):
  y=-j*1.4
  for k,s in enumerate(items):L += [rect(k*1.15,y-.35,.9,.7),node(k*1.15+.45,y,s)]
  L.append(node(4.1,y,f'{total} g'))
 L += [node(2.2,-2.8,'S : ciseaux ; C : crayon'),node(2.2,-3.5,'Cases d’objets, pas une échelle de masses')]
 if corr:L += [node(2.2,-4.4,'S : 50 − 30 = 20 g',GREEN),node(2.2,-5.1,'C : 30 − 20 = 10 g',GREEN)]
 return pic(L)
def two_parts():
 L=[node(2.1,1.2,'Total : 34 billes')]
 for k in range(2):
  y=-k*1.25;L += [rect(0,y,2.8,.65,GREEN),node(1.4,y+.325,'14',GREEN)]
  if k:L += [rect(2.8,y,1.2,.65,GREEN),node(3.4,y+.325,'6',GREEN),node(4.6,y+.325,'20',GREEN)]
 L.append(node(2.1,-2.2,'Deux parts égales et 6 en plus'))
 return pic(L)
def cross_cells(rank):return {(0,0)}|{(i,0) for i in range(-rank,rank+1)}|{(0,i) for i in range(-rank,rank+1)}
def motifs(corr=False,course=False):
 L=[node(2.2,1.8,'Un centre et quatre branches')]
 if corr and not course:
  for x,y in sorted(cross_cells(4)):L.append(rect(2+x*.3-.15,y*.3-.15,.3,.3,GREEN))
  L += [node(2,-1.95,'Étape 4 : 17 carreaux',GREEN),node(2,-2.7,'Étape 10 : 41 ; étape 100 : 401',GREEN),node(2,-3.4,'33 carreaux : étape 8',GREEN)]
 else:
  for rank,cx in [(1,0),(2,1.8),(3,4.2)]:
   for x,y in sorted(cross_cells(rank)):L.append(rect(cx+x*.3-.15,y*.3-.15,.3,.3,GREEN if course else BLUE))
   L.append(node(cx,-1.5,f'Étape {rank}'))
   if course:L.append(node(cx,-2.2,str(4*rank+1),GREEN))
 return pic(L)
def rank100():
 return pic([node(2,1.2,'Du rang 1 au rang 100'),node(2,.6,'99 ajouts de 3'),line((0,0),(4,0),GREEN,'->'),node(0,-.55,'5'),node(4,-.55,'302',GREEN),node(2,-1.3,'5 + 99 × 3 = 302',GREEN)])
def sequences(corr=False,advanced=False):
 data=[('A',[50,59,56,65,62,71],['68','77','74']),('B',[7,15,31,63],['127','255','511'])] if advanced else [('A',[5,8,11,14],['17','20','23']),('B',[4,12,36,108],['324','972','2916'])]
 L=[node(2.5,1,'Débuts de suites')]
 for k,(name,vals,nxt) in enumerate(data):
  y=-k*2.3;L.append(node(2.5,y,name+' : '+' ; '.join(map(str,vals))))
  if corr:L.append(node(2.5,y-.8,'Puis : '+' ; '.join(nxt),GREEN))
 if corr and advanced:L.append(node(2.5,-4.3,'B : ajouts suivants 64, 128, 256',GREEN))
 elif corr:L.append(node(2.5,-4.3,stack('2 ; 4 : puis 6 ; 8 si on ajoute 2,','ou 8 ; 16 si on double'),GREEN))
 return pic(L)
def machine(corr=False):
 L=[node(1.5,1,'Même programme à chaque ligne'),node(.2,.1,'Entrée'),node(2.8,.1,'Sortie'),line((-.5,-.35),(3.5,-.35))]
 for k,(a,b) in enumerate([(3,17),(5,27),(8,42),(20,102 if corr else '?')]):
  y=-1-k*.8;L += [node(.2,y,str(a)),node(2.8,y,str(b),GREEN if corr and k==3 else BLUE)]
 if corr:L.append(node(1.5,-4.5,'Multiplier par 5, puis ajouter 2',GREEN))
 return pic(L)
def three_parts(corr=False):
 L=[node(2.0,1.3,'Total : 161 billes')];unit=.9
 for k,(name,count,extra) in enumerate([('Rouges',4,False),('Vertes',1,False),('Bleues',1,True)]):
  y=-k*1.4;L.append(node(-.9,y+.3,name))
  for i in range(count):L += [rect(i*unit,y,unit,.6,GREEN if corr else BLUE),node((i+.5)*unit,y+.3,'25' if corr else '?',GREEN if corr else BLUE)]
  if extra:L += [rect(unit,y,.85,.6,GREEN if corr else BLUE),node(unit+.425,y+.3,'11',GREEN if corr else BLUE)]
  if corr:L.append(node(4.3,y+.3,['100','25','36'][k],GREEN))
 L.append(node(2,-4,'Parts égales ; schéma non à l’échelle'))
 if corr:L.append(node(2,-4.75,'161 − 11 = 150 ; 150 ÷ 6 = 25',GREEN))
 return pic(L)
# Cellules : x = colonne − 0,5 ; y = ligne − 0,5.
def cell(s):return (ord(s[0])-ord('A')+.5,int(s[1:])-.5)
COURSE_ROUTE=['B2','C2','D2','D3'];GO_ROUTE=['B2','C2','C3','C4','D4','E4'];BACK_ROUTE=list(reversed(GO_ROUTE));OBSTACLES=['D2','D3']
def grid(corr=False,course=False,backwards=False):
 L=[node(2.5,6,'Positions et orientations')]
 for k in range(6):L += [line((k,0),(k,5),'otRule','line width=.5pt'),line((0,k),(5,k),'otRule','line width=.5pt')]
 for k in range(5):L += [node(k+.5,5.45,chr(65+k)),node(-.4,k+.5,str(k+1))]
 if not course:
  for s in OBSTACLES:
   x,y=cell(s);L += [rect(x-.42,y-.42,.84,.84,'otMuted','otMuted!10'),node(x,y,'×','otMuted')]
 if backwards:
  a=cell('E4');b=cell('E3');L += [line(a,b,GREEN,'dashed,->'),rf'\fill[otGreenDark] ({b[0]},{b[1]}) circle (2.3pt);',line((b[0]+.24,b[1]),(b[0]+.24,b[1]+.4),BLUE,'->'),node(2.5,-.65,'Recul : E4 vers E3',GREEN),node(2.5,-1.35,'Regard maintenu vers le haut')]
 else:
  start=cell('B2');L += [rf'\fill[otNavy] ({start[0]},{start[1]}) circle (2.3pt);',line(start,(start[0]+.35,start[1]),BLUE,'->')]
  if not course:
   x,y=cell('C4');L.append(rf'\draw[otNavy,line width=1pt] ({x},{y}) circle (.17);')
  if corr or course:
   route=COURSE_ROUTE if course else GO_ROUTE
   # Tronçons sans texte placé sur le trait ; les positions se lisent sur les bords.
   corners=['B2','D2','D3'] if course else ['B2','C2','C4','E4']
   for a,b in zip(corners,corners[1:]):L.append(line(cell(a),cell(b),GREEN,'->'))
   x,y=cell(route[-1]);L.append(line((x+.2,y),(x+.2,y+.4),BLUE,'->') if course else line((x,y+.2),(x+.35,y+.2),BLUE,'->'))
  L += [node(2.5,-.65,'Départ B2, regard vers la droite')]
  if course:L.append(node(2.5,-1.35,'Arrivée D3, regard vers le haut',GREEN))
  elif corr:L.append(node(2.5,-1.35,'Arrivée E4, regard vers la droite',GREEN))
  else:L.append(node(2.5,-1.35,'Passage C4 ; D2 et D3 interdits'))
 return pic(L)
def balance():
 L=[node(2.5,2.25,'Le signe égal : la même valeur des deux côtés')]
 L.append(r'\filldraw[otNavy,fill=otNavy!12,line width=.9pt] (2.5,1.35)--(2.2,0.2)--(2.8,0.2)--cycle;')
 L.append(line((0,1.35),(5,1.35),BLUE))
 for x,txt in [(.5,'$7+5$'),(4.5,'$?+4$')]:
  L.append(line((x,1.35),(x,.95),BLUE))
  L.append(rf'\draw[otNavy,fill=otNavy!6,line width=.9pt] ({x-.8:.2f},.95) rectangle ({x+.8:.2f},.35);')
  L.append(node(x,.65,txt))
 L.append(node(2.5,-.25,'À gauche : 12. À droite aussi : 12.',GREEN))
 L.append(node(2.5,-.8,'Le nombre caché vaut 8, car 8 + 4 = 12.',GREEN))
 return pic(L)
# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def c311_ecarts():
    vals = [1, 2, 4, 7, 11, 16]
    L = [node(3.0, 1.55, 'Des écarts qui augmentent de 1')]
    for k, v in enumerate(vals):
        c = GREEN if k == 5 else BLUE
        L += [rect(k * 1.2 - .35, -.3, .7, .6, c), node(k * 1.2, 0, str(v), c)]
        if k:
            L.append(rf'\draw[{GREEN},line width=.8pt,-{{Stealth[length=1.6mm]}}] ({(k - 1) * 1.2 + .2:.2f},.35) to[out=60,in=120] ({k * 1.2 - .2:.2f},.35);')
            L.append(node((k - .5) * 1.2, .95, f'+{k}', GREEN))
    L.append(node(3.0, -.85, '11 + 5 = 16', GREEN))
    return pic(L)


def egalite(y, gauche, droite, rep):
    return [rect(0, y - .32, 2.6, .64), node(1.3, y, gauche), node(3.0, y, '='), rect(3.4, y - .32, 2.6, .64), node(4.7, y, droite), node(3.0, y - .75, rep, GREEN)]


def q4_4263():
    L = [node(3.0, 1.0, 'Calculer d’abord le côté connu')]
    L += egalite(0, '50 + ?', '25 × 3 = 75', '75 − 50 = 25')
    L += egalite(-1.9, '? × 4', '100 − 36 = 64', '64 ÷ 4 = 16')
    return pic(L)


def q4_4264():
    L = [node(2.6, 1.0, 'Trois ciseaux et deux crayons')]
    for k in range(3):
        L += [rect(k * 1.0, -.35, .85, .7, GREEN), node(k * 1.0 + .425, 0, 'S', GREEN), node(k * 1.0 + .425, -.65, '20 g', GREEN)]
    for k in range(2):
        L += [rect(3.4 + k * 1.0, -.35, .85, .7), node(3.4 + k * 1.0 + .425, 0, 'C'), node(3.4 + k * 1.0 + .425, -.65, '10 g')]
    L.append(node(2.6, -1.4, '60 g + 20 g = 80 g', GREEN))
    return pic(L)


def q4_4265():
    return pic([node(2, 1.2, 'Du rang 1 au rang 10'), node(2, .6, '9 ajouts de 3'), line((0, 0), (4, 0), GREEN, '->'),
                node(0, -.55, '5'), node(4, -.55, '32', GREEN), node(2, -1.3, '5 + 9 × 3 = 32', GREEN)])


def q4_4273():
    L = [node(2.0, 2.3, 'Un centre et quatre branches égales')]
    for x, y in sorted(cross_cells(3)):
        c = OR if (x, y) == (0, 0) else GREEN
        L.append(rect(2 + x * .3 - .15, y * .3 - .15, .3, .3, c))
    L += [node(2, -1.4, '50 − 1 = 49 carreaux pour 4 branches', GREEN), node(2, -2.1, '4 × 12 = 48 ; 4 × 13 = 52 : impossible', GREEN)]
    return pic(L)


def q4_4278():
    L = [node(2.0, 1.3, 'Total : 167 billes')]
    unit = .9
    for k, (name, count, extra) in enumerate([('Rouges', 4, False), ('Vertes', 1, False), ('Bleues', 1, True)]):
        y = -k * 1.4
        L.append(node(-.9, y + .3, name))
        for i in range(count):
            L += [rect(i * unit, y, unit, .6, GREEN), node((i + .5) * unit, y + .3, '26', GREEN)]
        if extra:
            L += [rect(unit, y, .85, .6, GREEN), node(unit + .425, y + .3, '11', GREEN)]
        L.append(node(4.3, y + .3, ['104', '26', '37'][k], GREEN))
    L.append(node(2, -4.0, 'Parts égales ; schéma non à l’échelle'))
    L.append(node(2, -4.75, '167 − 11 = 156 ; 156 ÷ 6 = 26', GREEN))
    return pic(L)


def q4_4283():
    L = [node(2.0, 5.05, 'Quart de tour à droite, puis avancer de 1')]
    for k in range(5):
        L += [line((k, 0), (k, 4), 'otRule', 'line width=.5pt')]
    for k in range(5):
        L += [line((0, k), (4, k), 'otRule', 'line width=.5pt')]
    for k in range(4):
        L += [node(k + .5, 4.45, chr(65 + k)), node(-.4, k + .5, str(k + 1))]
    b2, b1 = cell('B2'), cell('B1')
    L += [rf'\fill[otNavy] ({b2[0]},{b2[1]}) circle (2.3pt);', line(b2, (b2[0] + .38, b2[1]), BLUE, '->')]
    L += [line((b2[0] - .25, b2[1] - .05), (b2[0] - .25, b2[1] - .42), GREEN, '->')]
    L += [line(b2, b1, GREEN, 'dashed,->'), rf'\fill[otGreenDark] ({b1[0]},{b1[1]}) circle (2.3pt);']
    L += [node(2.5, -.6, 'B2, regard vers la droite ; puis vers le bas', BLUE), node(2.5, -1.3, 'arrivée en B1', GREEN)]
    return pic(L)


FIGURES['311_cours_ecarts'] = c311_ecarts()
FIGURES['311_q4_4263'] = q4_4263()
FIGURES['311_q4_4264'] = q4_4264()
FIGURES['311_q4_4265'] = q4_4265()
FIGURES['311_q4_4267'] = flow('Remonter : opérations contraires', [13, 16, 4, 2], ['+ 3', '÷ 4', '− 2'], True, ['Vérification : 2 + 2 = 4 ; 4 × 4 = 16 ; 16 − 3 = 13'])
FIGURES['311_q4_4273'] = q4_4273()
FIGURES['311_q4_4275'] = flow('Remonter le programme', [77, 75, 15], ['− 2', '÷ 5'], True, ['Vérification : 15 × 5 + 2 = 77'])
FIGURES['311_q4_4278'] = q4_4278()
FIGURES['311_q4_4279'] = flow('Doubler puis ajouter 1', [511, 1022, 1023], ['× 2', '+ 1'], True, ['1 023 est le premier terme au-delà de 1 000'])
FIGURES['311_q4_4283'] = q4_4283()
FIGURES['311_q4_4282'] = flow('Programme du prix', [30, 60, 65], ['× 2', '+ 5'], True, ['30 lots : 65 €', '10 € de plus : 10 ÷ 2 = 5 lots'])


C={'cours':{'312':{}},'exercices':{}}
def declare(cat,eid,pos,key,t,alt):
 FIGURES[key]=t;C[cat].setdefault(str(eid),{})[str(pos)]={'fichier':key+'.png','alt':alt}
for pos,name,t,alt in [
 (1,'motifs',motifs(course=True),'Trois croix de cinq neuf treize carreaux, quatre branches qui grandissent et un seul centre'),
 (2,'quadrillage',grid(course=True),'Trajet de B2 vers D2 puis D3, regard initial à droite et final vers le haut'),
 (3,'egalite',flow('Remonter une égalité',[8,24,20],['×3','−4'],True),'Chaîne huit multiplié par trois donne vingt-quatre puis retrait de quatre donne vingt'),
 (4,'symboles',symbols(),'Deux triangles valent dix-huit, triangle et rond quatorze, valeurs neuf et cinq en vert'),
 (5,'rang',rank100(),'Du premier au centième rang par quatre-vingt-dix-neuf ajouts de trois, de cinq à trois cent deux'),
 (6,'programme',flow('Trois instructions',[6,8,32,29],['+2','×4','−3'],True),'Programme avec entrée six puis huit trente-deux vingt-neuf, étapes en vert'),
 (7,'parts',two_parts(),'Deux parts de quatorze et supplément de six, total trente-quatre billes et quantités quatorze et vingt'),
 (8,'balance',balance(),'Balance en équilibre : sept plus cinq à gauche, un nombre caché plus quatre à droite ; douze de chaque côté, le nombre caché vaut huit')]:declare('cours',312,pos,'311_cours_'+name,t,alt)
for eid,name,en,co,a,b in [
 (4263,'egalite',flow('Deux opérations',['?','?',23],['×2','−5']),flow('Deux opérations',[14,28,23],['×2','−5'],True),'Deux cases inconnues avant une sortie vingt-trois, multiplier par deux puis retirer cinq','Chaîne complétée en vert quatorze vingt-huit vingt-trois'),
 (4264,'pesees',weights(),weights(True),'Deux collections de ciseaux et crayons et masses totales cinquante et trente grammes sans masse individuelle','Masses individuelles complétées en vert ciseaux vingt grammes crayon dix grammes'),
 (4265,'suites',sequences(),sequences(True),'Débuts de deux suites sans termes suivants, ajout de trois et multiplication par trois à vérifier','Termes suivants en vert dix-sept vingt vingt-trois et trois cent vingt-quatre neuf cent soixante-douze deux mille neuf cent seize'),
 (4267,'programme',flow('Programme P, entrée 6',[6,'?','?','?'],['+2','×4','−3']),flow('Programme P, entrée 6',[6,8,32,29],['+2','×4','−3'],True),'Programme à trois instructions avec entrée six et résultats intermédiaires inconnus','Trois résultats intermédiaires en vert huit trente-deux vingt-neuf'),
 (4273,'motifs',motifs(),motifs(True),'Trois étapes de croix croissantes, sans étape quatre ni nombre réponse','Étape quatre construite en vert dix-sept carreaux, étapes dix cent et rang inverse indiqués'),
 (4275,'machine',machine(),machine(True),'Trois couples entrée sortie connus et sortie pour vingt à compléter, règle non donnée','Sortie cent deux et programme multiplier par cinq puis ajouter deux complétés en vert'),
 (4278,'parts',three_parts(),three_parts(True),'Quatre parts rouges une verte une bleue avec supplément onze, parts inconnues et total cent soixante et une','Six parts de vingt-cinq et supplément onze, résultats cent rouges vingt-cinq vertes trente-six bleues en vert'),
 (4279,'regles',sequences(advanced=True),sequences(True,True),'Débuts de suites alternées et double plus un, sans continuation réponse','Trois termes suivants de chaque suite et ajouts doubles complétés en vert'),
 (4283,'chemin',grid(),grid(True),'Quadrillage A à E et un à cinq, robot B2 orienté à droite, passage C4 et obstacles D2 D3, sans chemin réponse','Chemin vert de B2 par C2 C4 vers E4, obstacles évités et orientation finale à droite'),
 (4282,'commande',flow('Prix d’une commande',[12,'?','?'],['?','?']),flow('Prix d’une commande',[12,24,29],['×2','+5'],True,['12 lots : 29 euros']),'Programme de prix à proposer pour douze lots, deux instructions et résultats à compléter sans réponse fournie','Calcul de commande complété en vert douze lots vingt-quatre euros plus cinq donne vingt-neuf euros')]:
 declare('exercices',eid,1,f'311_{name}_enonce',en,a);declare('exercices',eid,2,f'311_{name}_corrige',co,b)
declare('exercices',4283,3,'311_recul_corrige',grid(True,backwards=True),'Recul de E4 vers E3 en tirets verts, regard maintenu vers le haut représenté par une flèche séparée')
C['fiches']={'250':{'1':{'fichier':'311_cours_balance.png','alt':'Balance en équilibre illustrant le signe égal : sept plus cinq égale huit plus quatre'},'2':{'fichier':'311_cours_programme.png','alt':'Programme de calcul à trois instructions : six, huit, trente-deux, vingt-neuf'}}}
declare('cours', 312, 9, '311_cours_ecarts', FIGURES['311_cours_ecarts'], 'Suite 1, 2, 4, 7, 11, 16 : écarts plus 1, plus 2, plus 3, plus 4, plus 5')
for eid, alt in {4263: 'Deux égalités : 50 plus ? égale 75, donc 25 ; ? fois 4 égale 64, donc 16',
                 4264: 'Trois ciseaux de 20 g et deux crayons de 10 g : 80 g',
                 4265: 'Du rang 1 au rang 10 : 9 ajouts de 3, de 5 à 32',
                 4267: 'Programme remonté : 13, 16, 4, 2',
                 4273: 'Motif en croix : le centre et quatre branches égales ; 49 ne se partage pas en 4',
                 4275: 'Programme remonté : 77, 75, 15',
                 4278: 'Six parts égales de 26 et 11 en plus pour un total de 167',
                 4279: 'Suite : 511, 1 022, 1 023, premier terme au-delà de 1 000',
                 4283: 'Quadrillage : en B2 le robot tourne vers le bas et avance jusqu’en B1',
                 4282: 'Programme du prix : 30, 60, 65 euros ; 10 euros de plus donnent 5 lots'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    declare('exercices', eid, len(_l) + 1, '311_q4_%d' % eid, FIGURES['311_q4_%d' % eid], alt)

if __name__ == '__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
