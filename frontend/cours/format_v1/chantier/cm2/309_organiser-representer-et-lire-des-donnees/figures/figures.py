# -*- coding: utf-8 -*-
"""Graphiques originaux, échelles calculées et légendes aussi lisibles sans couleur."""
from pathlib import Path
import math,json
FIGURES={};BLUE='otNavy';GREEN='otGreenDark'
def node(x,y,t,c=BLUE,opts=''):
 return rf'\node[text={c}{","+opts if opts else ""}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=BLUE,opts=''):
 return rf'\draw[{c},line width=.9pt{","+opts if opts else ""}] ({a[0]:.7f},{a[1]:.7f})--({b[0]:.7f},{b[1]:.7f});'
def rect(x,y,w,h,c=BLUE):
 return rf'\draw[{c},fill={c}!7,line width=1pt] ({x:.7f},{y:.7f}) rectangle ({x+w:.7f},{y+h:.7f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def stack(*a):return r'\shortstack{'+r'\\'.join(a)+'}'

def table(title,headers,rows,widths,green=()):
 w=sum(widths);L=[node(w/2,1.15,title)]
 xs=[];x=0
 for z in widths:xs.append(x+z/2);x+=z
 for k,row in enumerate([headers]+rows):
  y=-k*.85
  if k==0:L.append(line((0,-.43),(w,-.43)))
  elif k==len(rows):L.append(line((0,y-.43),(w,y-.43),'otRule'))
  for j,t in enumerate(row):L.append(node(xs[j],y,str(t),GREEN if (k,j) in green else BLUE))
 return pic(L)

def bars(title,cats,values,maxval,step,unit,corr=False,blank=False,origin=0):
 # Vertical : 3,2 cm entre l'origine et le maximum ; catégories à pas constant.
 h=3.2;W=5.2;L=[node(W/2,h+1.25,title),node(W/2,h+.65,unit)]
 def yy(v):return (v-origin)/(maxval-origin)*h
 for v in range(origin,maxval+1,step):
  y=yy(v);L += [line((0,y),(W,y),'otRule','line width=.35pt'),node(-.4,y,str(v))]
 L += [line((0,0),(0,h+.15)),line((0,0),(W+.1,0))]
 for k,(cat,v) in enumerate(zip(cats,values)):
  x=(k+.5)*W/len(cats)
  L.append(node(x,-.52,cat))
  if not blank:
   L.append(rect(x-.32,0,.64,yy(v),GREEN if corr else BLUE))
   if corr:L.append(node(x,yy(v)+.25,str(v),GREEN))
 if origin:
  L += [node(W/2,-1.25,stack('Attention : origine à 50,','dessin à vérifier'),BLUE)]
 else:L.append(node(W/2,-1.25,'Catégories : '+('jours' if 'Lun.' in cats else ('mois' if 'Mai' in cats else 'stands' if cats==['A','B'] else 'animaux' if 'Chat' in cats else 'livres'))))
 return pic(L)

PLANT_A=[6,10,12,18];PLANT_B=[8,8,14,16]
def curve(title,labels,series,maxval,step,unit,corr=False,blank=False):
 W=5.2;h=3.4;L=[node(W/2,h+1.25,title),node(W/2,h+.65,unit)]
 def pt(k,v):return (.5+k*(W-1)/(len(labels)-1),v/maxval*h)
 for v in range(0,maxval+1,step):
  y=v/maxval*h;L += [line((0,y),(W,y),'otRule','line width=.35pt'),node(-.4,y,str(v))]
 for k,t in enumerate(labels):
  x,y=pt(k,0);L += [line((x,0),(x,h),'otRule','line width=.35pt'),node(x,-.5,str(t))]
 L += [line((0,0),(W+.1,0)),line((0,0),(0,h+.15))]
 if not blank:
  for j,(name,values) in enumerate(series):
   c=GREEN if corr else (BLUE if j==0 else 'otOrange')
   pts=[pt(k,v) for k,v in enumerate(values)]
   for a,b in zip(pts,pts[1:]):L.append(line(a,b,c,'dashed' if j else ''))
   for k,(x,y) in enumerate(pts):
    L.append(rf'\fill[{c}] ({x:.7f},{y:.7f}) circle (2.2pt);' if j==0 else rf'\draw[{c},fill=white,line width=1.1pt] ({x-.06:.7f},{y-.06:.7f}) rectangle ({x+.06:.7f},{y+.06:.7f});')
    if corr and len(series)==1:L.append(node(x,y+.27,str(values[k]),GREEN))
 # La légende est séparée de l'axe et des graduations.
 L.append(node(W/2,-1.2,'Semaines' if labels==[1,2,3,4] else 'Mois'))
 if len(series)==2:
  for j,(name,_) in enumerate(series):
   x=.45+j*2.6;c=GREEN if corr and not blank else BLUE if j==0 else 'otOrange'
   L.append(node(x+.8,-1.95,('Ronds : ' if j==0 else 'Carrés : ')+name,c))
  if not blank:
   L.append(node(W/2,-2.7,'Relier une même plante dans le temps',GREEN if corr else BLUE))
 return pic(L)

PIE_PARTS=[(180,'Marche'),(90,'Vélo'),(45,'Bus'),(45,'Voiture')]
def pie(corr=False):
 r=1.65;L=[node(0,2.4,'Transport de 40 élèves')];start=90
 colors=['otNavy!8','otNavy!18','otOrange!18','otGreen!14']
 for k,(angle,label) in enumerate(PIE_PARTS):
  finish=start+angle
  L.append(rf'\path[draw=otNavy,fill={colors[k]},line width=1pt] (0,0)--({start}:{r}) arc ({start}:{finish}:{r})--cycle;')
  mid=math.radians((start+finish)/2);x=.98*math.cos(mid);y=.98*math.sin(mid)
  L.append(node(x,y,chr(65+k)))
  start=finish
 for k,(_,label) in enumerate(PIE_PARTS):
  suffix=['20 élèves','10 élèves','5 élèves','5 élèves'][k] if corr else ''
  L.append(node(0,-2.3-k*.63,chr(65+k)+' : '+label+(' — '+suffix if suffix else ''),GREEN if corr else BLUE))
 return pic(L)

SURVEY=['pied','vélo','bus','pied','vélo','pied','bus','vélo','pied','bus','pied','vélo']
BAR_VALUES=[15,25,20,35];ANIMALS=[8,6,4,2]
CLIMATE_TEMP=[16,20,24,22];CLIMATE_RAIN=[50,30,20,40]
STOCK=[12,18,10];BORROWED=[8,10,6];REMAIN=[4,8,4]
def double_lecture():
 widths=[2,1.5,1.5];w=sum(widths);L=[node(w/2,1.15,'Lire une case')]
 L.append(r'\fill[otOrange!16] (0,-2.12) rectangle (5,-1.28);')
 L.append(r'\fill[otNavy!9] (3.5,-2.12) rectangle (5,0.42);')
 xs=[];x=0
 for z in widths:xs.append(x+z/2);x+=z
 rows=[['Classe','Musée','Forêt'],['CM2 A',14,10],['CM2 B',9,15]]
 for k,row in enumerate(rows):
  y=-k*.85
  if k==0:L.append(line((0,-.43),(w,-.43)))
  elif k==len(rows)-1:L.append(line((0,y-.43),(w,y-.43),'otRule'))
  for j,tt in enumerate(row):L.append(node(xs[j],y,str(tt),GREEN if (k,j)==(2,2) else BLUE))
 L.append(rf'\draw[{GREEN},line width=1.1pt] ({xs[2]:.3f},-1.7) circle (.3);')
 L.append(node(w/2,-2.6,'Ligne CM2 B et colonne Forêt : 15 élèves',GREEN))
 return pic(L)

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

def avec(t, lignes):
    """Ajoute des lignes TikZ à une figure déjà produite."""
    return t.replace('\n\\end{tikzpicture}', '\n' + '\n'.join(lignes) + '\n\\end{tikzpicture}')


def notes(x, y0, textes, c=GREEN):
    return [node(x, y0 - .6 * k, t, c) for k, t in enumerate(textes)]


def pie80():
    r = 1.65
    L = [node(0, 2.4, 'Même disque, total : 80 élèves')]
    start = 90
    colors = ['otNavy!8', 'otNavy!18', 'otOrange!18', 'otGreen!14']
    for k, (angle, label) in enumerate(PIE_PARTS):
        finish = start + angle
        L.append(rf'\path[draw=otNavy,fill={colors[k]},line width=1pt] (0,0)--({start}:{r}) arc ({start}:{finish}:{r})--cycle;')
        mid = math.radians((start + finish) / 2)
        L.append(node(.98 * math.cos(mid), .98 * math.sin(mid), chr(65 + k)))
        start = finish
    for k, (txt) in enumerate(['A : marche, la moitié — 80 ÷ 2 = 40 élèves', 'B : vélo, le quart — 80 ÷ 4 = 20 élèves']):
        L.append(node(0, -2.3 - k * .63, txt, GREEN))
    return pic(L)


Q309 = {}
Q309['309_cours_deux_etapes'] = avec(bars('Prêts de livres', ['Lun.', 'Mar.', 'Mer.', 'Jeu.'], BAR_VALUES, 40, 5, 'Nombre de prêts', True),
                                     notes(2.6, -1.95, ['lundi et mardi : 15 + 25 = 40', 'mercredi et jeudi : 20 + 35 = 55', '55 − 40 = 15 prêts de plus']))
Q309['309_q4_4226'] = table('Avec les 3 nouvelles réponses (bus)', ['Moyen', 'Effectif'], [['Pied', 5], ['Vélo', 4], ['Bus', 6], ['Total', 15]], [2.6, 2], [(3, 1), (4, 1)])
Q309['309_q4_4222'] = avec(table('Forêt et moitié de la classe', ['Classe', 'Forêt', 'Moitié'], [['CM2 A', 10, 12], ['CM2 B', 15, 12]], [2, 1.5, 1.5], [(2, 1)]),
                           notes(2.5, -2.7, ['CM2 A : 10 < 12 ; CM2 B : 15 > 12']))
Q309['309_q4_4223'] = avec(bars('Prêts de livres', ['Lun.', 'Mar.', 'Mer.', 'Jeu.', 'Ven.'], BAR_VALUES + [30], 40, 5, 'Nombre de prêts', True),
                           notes(2.6, -1.95, ['vendredi : 6 graduations de 5, soit 30', 'total : 95 + 30 = 125 prêts']))
Q309['309_q4_4230'] = avec(bars('Animal préféré', ['Chat', 'Chien', 'Lapin', 'Oiseau'], ANIMALS, 10, 2, "Nombre d'élèves", True),
                           notes(2.6, -1.95, ['chat 8, oiseau 2 : 8 − 2 = 6 de plus', '8 = 4 × 2 : quatre fois plus']))
Q309['309_q4_4231'] = avec(curve('Hauteur de deux plantes', [1, 2, 3, 4], [('A', PLANT_A), ('B', PLANT_B)], 20, 2, 'Hauteur en cm', True),
                           notes(2.6, -3.35, ['A au-dessus de B en semaines 2 et 4']))
Q309['309_q4_4232'] = pie80()
Q309['309_q4_4236'] = avec(table('Total de chaque jour', ['Produit', 'Lundi', 'Mardi'], [['Pains', 145, 168], ['Goûters', 88, 96], ['Total', 233, 264]], [1.9, 1.4, 1.4], [(3, 1), (3, 2)]),
                           notes(2.35, -3.55, ['264 − 233 = 31 : mardi, 31 produits de plus']))
Q309['309_q4_4238'] = avec(bars('Relevés fictifs de pluie', ['Mai', 'Juin', 'Juil.', 'Août'], CLIMATE_RAIN, 60, 10, 'Hauteur de pluie en mm', True),
                           notes(2.6, -1.95, ['50 + 30 + 20 + 40 = 140 mm']))
Q309['309_q4_4241'] = avec(bars('Objets vendus par stand', ['A', 'B'], [60, 70], 80, 10, "Nombre d'objets", True),
                           notes(2.6, -1.95, ['A : 60 ÷ 10 = 6e graduation', 'B : 70 ÷ 10 = 7e graduation']))
Q309['309_q4_4240'] = avec(table('Contrôle des totaux', ['Catégorie', 'Départ', 'Empruntés', 'Restent'], [['BD', 12, 8, 4], ['Romans', 18, 10, 8], ['Documents', 10, 6, 4], ['Total', 40, 24, 16]], [2.1, 1.6, 2.0, 1.7], [(4, 1), (4, 2), (4, 3)]),
                           notes(3.7, -4.4, ['8 + 10 + 6 = 24 et 40 − 16 = 24']))


C={'cours':{'310':{}},'exercices':{}}
def add(key,t):FIGURES[key]=t;return key+'.png'
def declare(cat,eid,pos,key,t,alt):
 C[cat].setdefault(str(eid),{})[str(pos)]={'fichier':add(key,t),'alt':alt}
declare('cours',310,1,'309_cours_barres',bars('Prêts de livres',['Lun.','Mar.','Mer.','Jeu.'],BAR_VALUES,40,5,'Nombre de prêts',True),'Diagramme gradué de cinq en cinq, quinze vingt-cinq vingt trente-cinq prêts sur quatre jours')
declare('cours',310,2,'309_cours_courbes',curve('Hauteur de deux plantes',[1,2,3,4],[('A',PLANT_A),('B',PLANT_B)],20,2,'Hauteur en cm',True),'Deux séries de mesures, ronds pour A et carrés pour B, semaines et hauteurs en centimètres')
declare('cours',310,3,'309_cours_disque',pie(True),'Disque de quarante élèves, moitié marche vingt, quart vélo dix, bus et voiture cinq chacun')
declare('cours',310,4,'309_cours_tableau',table('Une enquête fictive',['Moyen','Effectif'],[['À pied',6],['À vélo',4],['Bus',2],['Voiture',4],['Total',16]],[2.6,2],[(i,1) for i in range(1,6)]),'Tableau de seize réponses, six à pied quatre à vélo deux en bus quatre en voiture')
declare('cours',310,5,'309_cours_double_lecture',double_lecture(),'Tableau à double entrée : ligne CM2 B et colonne Forêt surlignées, case quinze entourée en vert à leur croisement')
C['fiches']={'248':{'1':{'fichier':'309_cours_double_lecture.png','alt':'Lire la case au croisement de la ligne CM2 B et de la colonne Forêt'},'2':{'fichier':'309_cours_barres.png','alt':'Diagramme en barres des prêts de livres gradué de cinq en cinq'}}}
pairs=[
 (4226,'enquete',table('Dépouiller 12 réponses',['Moyen','Effectif'],[['Pied','?'],['Vélo','?'],['Bus','?'],['Total','?']],[2.6,2]),table('Les effectifs vérifiés',['Moyen','Effectif'],[['Pied',5],['Vélo',4],['Bus',3],['Total',12]],[2.6,2],[(i,1) for i in range(1,5)]),'Tableau à compléter avec trois moyens de transport et le total','Effectifs complétés en vert cinq quatre trois et total douze'),
 (4222,'double',table('Choix de sortie',['Classe','Musée','Forêt'],[['CM2 A',14,10],['CM2 B',9,15]],[2,1.5,1.5]),table('Cases et totaux',['Classe','Musée','Forêt','Total'],[['CM2 A',14,10,24],['CM2 B',9,15,24],['Total',23,25,48]],[1.8,1.3,1.3,1.3],[(2,2),(1,3),(2,3),(3,1),(3,2),(3,3)]),'Tableau à double entrée de deux classes et deux sorties','Case CM2 B forêt et totaux de lignes et colonnes complétés en vert'),
 (4223,'lecture_barres',bars('Prêts de livres',['Lun.','Mar.','Mer.','Jeu.'],BAR_VALUES,40,5,'Nombre de prêts'),bars('Prêts de livres',['Lun.','Mar.','Mer.','Jeu.'],BAR_VALUES,40,5,'Nombre de prêts',True),'Barres sur quatre jours, axe du nombre de prêts gradué de cinq en cinq sans valeurs ajoutées aux sommets','Quatre hauteurs lues quinze vingt-cinq vingt trente-cinq et indiquées en vert'),
 (4230,'construction_barres',bars('Animal préféré',['Chat','Chien','Lapin','Oiseau'],ANIMALS,10,2,"Nombre d'élèves",blank=True),bars('Animal préféré',['Chat','Chien','Lapin','Oiseau'],ANIMALS,10,2,"Nombre d'élèves",True),'Repère sans barres avec quatre catégories animales et graduation verticale de deux en deux','Quatre barres construites en vert, huit six quatre deux élèves'),
 (4231,'points',curve('Hauteur de deux plantes',[1,2,3,4],[('A',PLANT_A),('B',PLANT_B)],20,2,'Hauteur en cm',blank=True),curve('Hauteur de deux plantes',[1,2,3,4],[('A',PLANT_A),('B',PLANT_B)],20,2,'Hauteur en cm',True),'Repère à compléter de semaines une à quatre et hauteur graduée de deux en deux, sans point réponse','Deux séries de quatre points construits en vert, ronds A et carrés B avec légende'),
 (4232,'disque',pie(),pie(True),'Quatre secteurs identifiés par lettres et légende de transports, total quarante élèves','Effectifs complétés en vert dans la légende du disque, vingt dix cinq cinq'),
 (4236,'vente',table('Produits vendus',['Produit','Lundi','Mardi','Total'],[['Pains',145,'?',313],['Goûters','?',96,184]],[1.9,1.3,1.3,1.3]),table('Ventes complétées',['Produit','Lundi','Mardi','Total'],[['Pains',145,168,313],['Goûters',88,96,184]],[1.9,1.3,1.3,1.3],[(1,2),(2,1)]),'Tableau des produits vendus sur deux jours avec deux valeurs inconnues et totaux de ligne','Cases complétées en vert cent soixante-huit pains mardi et quatre-vingt-huit goûters lundi'),
 (4241,'origine',bars('Objets vendus par stand',['A','B'],[60,70],75,5,"Nombre d'objets",origin=50),bars('Objets vendus par stand',['A','B'],[60,70],80,10,"Nombre d'objets",True),'Dessin à vérifier, origine de l’axe à cinquante et deux barres atteignant soixante et soixante-dix','Diagramme corrigé depuis zéro et gradué de dix en dix, barres vertes soixante et soixante-dix'),
 (4240,'synthese',bars('Livres disponibles',['BD','Romans','Documents'],REMAIN,10,2,'Nombre de livres',blank=True),bars('Livres disponibles',['BD','Romans','Documents'],REMAIN,10,2,'Nombre de livres',True),'Repère sans barres pour représenter les livres disponibles après emprunt, pas de deux livres','Trois barres complétées en vert, quatre BD huit romans quatre documents'),
]
for eid,name,en,co,a,b in pairs:
 declare('exercices',eid,1,f'309_{name}_enonce',en,a)
 declare('exercices',eid,2,f'309_{name}_corrige',co,b)
for pos,corr in [(1,False),(3,True)]:
 declare('exercices',4238,pos,f'309_climat_temperature_{"corrige" if corr else "enonce"}',curve('Relevés fictifs de température',['Mai','Juin','Juil.','Août'],[('Température',CLIMATE_TEMP)],28,4,'Température en degrés Celsius',corr),'Courbe de températures fictives pour quatre mois, graduations de quatre degrés, lecture par les axes'+(', corrigée en vert' if corr else ''))
for pos,corr in [(2,False),(4,True)]:
 declare('exercices',4238,pos,f'309_climat_pluie_{"corrige" if corr else "enonce"}',bars('Relevés fictifs de pluie',['Mai','Juin','Juil.','Août'],CLIMATE_RAIN,60,10,'Hauteur de pluie en mm',corr),'Barres de hauteurs de pluie fictives de mai à août, axe en millimètres gradué de dix en dix'+(', valeurs complétées en vert' if corr else ''))
declare('cours', 310, 6, '309_cours_deux_etapes', Q309['309_cours_deux_etapes'], 'Barres des prêts : lundi et mardi 40, mercredi et jeudi 55, différence 15')
for eid, alt in {4226: 'Tableau mis à jour : pied 5, vélo 4, bus 6, total 15',
                 4222: 'Tableau : forêt 10 et 15 comparés à la moitié 12 de chaque classe',
                 4223: 'Barres des prêts avec vendredi à 30 : total 125',
                 4230: 'Barres des animaux : chat 8, oiseau 2, six de plus et quatre fois plus',
                 4231: 'Courbes des plantes A et B : A au-dessus en semaines 2 et 4',
                 4232: 'Disque pour 80 élèves : la moitié 40 à pied, le quart 20 à vélo',
                 4236: 'Tableau des totaux : lundi 233, mardi 264, différence 31',
                 4238: 'Barres de pluie : 50, 30, 20 et 40 mm, total 140 mm',
                 4241: 'Barres depuis zéro graduées de 10 en 10 : 6e et 7e graduations',
                 4240: 'Tableau : départ 40, empruntés 24, restent 16'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    declare('exercices', eid, len(_l) + 1, '309_q4_%d' % eid, Q309['309_q4_%d' % eid], alt)

if __name__ == '__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
