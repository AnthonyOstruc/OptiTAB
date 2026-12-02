# -*- coding: utf-8 -*-
"""Cadrans précis, frises orientées et bandes de durées, figures originales."""
from pathlib import Path
import math,json
FIGURES={};BLUE='otNavy';GREEN='otGreenDark'
def xy(p):return f'({p[0]:.7f},{p[1]:.7f})'
def node(x,y,t,c=BLUE):return rf'\node[text={c}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=BLUE,style=''):return rf'\draw[{c},line width=1pt{","+style if style else ""}] {xy(a)}--{xy(b)};'
def rect(x,y,w,h,c=BLUE,fill=None):return rf'\draw[draw={c},fill={fill or c+"!7"},line width=1pt] ({x},{y}) rectangle ({x+w},{y+h});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def stack(*s):return r'\shortstack{' + r'\\'.join(s)+'}'
def hand_angles(h,m,s):return {'h':30*(h%12)+m/2+s/120,'m':6*m+s/10,'s':6*s}
def end(angle,r):a=math.radians(90-angle);return (r*math.cos(a),r*math.sin(a))
READ_TIME=(8,20,15);PLACE_TIME=(13,15,30);COURSE_TIME=(10,10,30)
def clock(t=READ_TIME,corr=False,blank=False):
 L=[rf'\draw[{BLUE},line width=1.2pt] (0,0) circle (1.65);']
 for k in range(60):L.append(line(end(k*6,1.54 if k%5 else 1.46),end(k*6,1.62),'otMuted' if k%5 else BLUE,'line width=.5pt'))
 for k in range(1,13):x,y=end(k*30,1.27);L.append(node(x,y,str(k)))
 if not blank:
  angles=hand_angles(*t)
  for key,r,weight in [('h',.78,'2.3pt'),('m',1.0,'1.5pt'),('s',1.1,'.7pt')]:
   col=GREEN if corr else ('otOrange' if key=='s' else BLUE)
   L.append(line((0,0),end(angles[key],r),col,'line width='+weight))
 L.append(r'\fill[otNavy] (0,0) circle (2pt);')
 L += [node(0,-2.2,'Petite : heures ; grande : minutes'),node(0,-2.85,'Trotteuse fine : secondes')]
 if corr:L.append(node(0,-3.55,f'{t[0]} h {t[1]:02d} min {t[2]:02d} s',GREEN))
 return pic(L)

def units(corr=False):
 L=[]
 for k,name in enumerate(['Jour','Heure','Minute','Seconde']):
  y=-k*1.65;L += [rect(-1,y-.3,2,.6),node(0,y,name)]
  if k<3:
   L.append(line((0,y-.45),(0,y-1.2),GREEN if corr else BLUE,'->'))
   L.append(node(1.1,y-.825,rf'$\times {([24,60,60][k] if corr else "?")}$',GREEN if corr else BLUE))
 if corr:L.append(node(0,-5.8,'1 h = 3 600 s',GREEN))
 return pic(L)
def decimal(corr=False):
 L=[rect(0,0,2,.65),rect(2,0,1,.65),rect(3,0,1,.65,'otMuted','white'),node(2,1.3,'Durée annoncée : 1,5 h'),node(1,-.5,'1 h'),node(2.5,-.5,'0,5 h')]
 if corr:
  L += [node(1,-1.2,'60 min',GREEN),node(2.5,-1.2,'30 min',GREEN),node(2,-2,'1,5 h = 1 h 30 min',GREEN),rect(0,-3.2,2,.65,GREEN),rect(2,-3.2,5/3,.65,GREEN),node(1,-3.7,'1 h',GREEN),node(2.83,-3.7,'50 min',GREEN),node(2,-4.5,'1 h 50 min : 20 min de plus',GREEN)]
 return pic(L)

def stamp(h,m=0,s=None):
 main=f'{h}~h~{m:02d}~min'
 return main if s is None else stack(main,f'{s:02d}~s')
def duration(h=0,m=0,s=0):
 a=[]
 if h:a.append(f'{h}~h')
 if m:a.append(f'{m}~min')
 if s and a:return stack('~'.join(a),f'{s}~s')
 return '~'.join(a+([f'{s}~s'] if s else []))
def timeline(states,labels,corr=False,title='Étapes non à l’échelle',footer=None):
 L=[];col=GREEN if corr else BLUE;chunks=[];k=0
 while k<len(states)-1:
  stop=min(k+3,len(states));chunks.append((k,states[k:stop]));k=stop-1
 for row,(start,part) in enumerate(chunks):
  y=-row*3.45
  if row==0:L.append(node((min(3,len(states))-1)*1.2,y+1.8,title,'otInk'))
  if len(chunks)>1:L.append(node(-1.05,y+.5,str(row+1)+'.','otInk'))
  for j,label in enumerate(part):
   x=2.4*j;L += [line((x,y-.1),(x,y+.1),col),node(x,y-.65,label,col)]
   if j<len(part)-1:
    L.append(line((x,y),(x+2.4,y),col,'->'))
    if labels[start+j]:L.append(node(x+1.2,y+.65,labels[start+j],col))
 if footer:L.append(node(2.4,-(len(chunks)-1)*3.45-1.65,footer,GREEN))
 return pic(L)

COMPARE=[('A','70 min',4200),('B','1 h 12 min',4320),('C','1 h 5 min 30 s',3930),('D','4 200 s',4200)]
def comparison(corr=False):
 L=[]
 for k,(n,t,sec) in enumerate(COMPARE):
  y=-k*1.9;L += [rect(0,y,4.8,1.3 if corr else .8),node(2.4,y+(.9 if corr else .4),n+' : '+t)]
  if corr:L.append(node(2.4,y+.3,f'{sec:,} s'.replace(',',' '),GREEN))
 if corr:L.append(node(2.4,-6.5,'C < A = D < B',GREEN))
 return pic(L)

ELAPSED=[(8,47,36),(8,48,0),(9,0,0),(11,0,0),(11,22,15)]
ELAPSED_JUMPS=[24,720,7200,1335]
def elapsed(corr=False):
 if not corr:return timeline([stamp(*ELAPSED[0]),stamp(*ELAPSED[-1])],['Durée ?'])
 return timeline([stamp(*t) for t in ELAPSED],[duration(s=24),duration(m=12),duration(h=2),duration(m=22,s=15)],True,footer='Total : 2 h 34 min 39 s')
BACKWARD=[(15,3,55),(15,24,35),(15,34,35),(17,10,20)]
def departure(corr=False):
 states=[stamp(*t) for t in BACKWARD] if corr else ['Départ ?', 'Arrivée ?', 'Début ?',stamp(17,10,20)]
 return timeline(states,[duration(m=20,s=40),duration(m=10),duration(h=1,m=35,s=45)],corr,footer='Départ au plus tard : 15 h 03 min 55 s' if corr else None)
def midnight(corr=False,course=False):
 if course:
  states=[stamp(23,40),stack('Minuit','0~h~00'),stamp(0,15)];labs=[duration(m=20),duration(m=15)];foot='Durée : 35 min'
 else:
  states=[stack('Lundi','23~h~35'),stack('Mardi' if corr else 'Minuit','0~h~00'),stack('Mardi' if corr else 'Arrivée','0~h~50')];labs=[duration(m=25),duration(m=50)] if corr else ['?','?'];foot='Durée : 1 h 15 min'
 return timeline(states,labs,corr or course,title=stack('Franchir minuit','Étapes non à l’échelle'),footer=foot if corr or course else None)
def sum_durations(course=False,corr=False):
 L=[];col=GREEN if corr or course else BLUE
 if course:
  vals=[225,150];den=60;labels=[stack('3~min','45~s'),stack('2~min','30~s')];budget=sum(vals)/den
 else:
  vals=[1540,1115];den=600;labels=[stack('25~min','40~s'),stack('18~min','35~s')];budget=5
 x=0
 for k,(s,t) in enumerate(zip(vals,labels)):
  w=s/den;L += [rect(x,0,w,.85,col,col+('!6' if k==0 else '!12')),node(x+w/2,.425,t,col)];x+=w
 if not course:
  L += [rect(x,0,budget-x,.85,GREEN if corr else 'otMuted','white'),node(2.5,1.6,'Temps disponible : 50 min')]
 if corr or course:
  L.append(node(budget/2,-.85,'6 min 15 s' if course else 'Activités : 44 min 15 s',GREEN))
  if not course:L.append(node(2.5,-1.55,'Reste : 5 min 45 s',GREEN))
 return pic(L)

TRIP=[(8,45),(10,20),(11,40),(12,20),(12,35),(14,10)]
TRIP_JUMPS=[5700,4800,2400,900,5700]
def trip(corr=False):
 states=[stamp(*t) for t in TRIP] if corr else [stack('Départ','8~h~45'),'Arrivée ?','Fin visite ?','Fin repas ?',stack('Retour : départ','12~h~35'),'Arrivée finale ?']
 labels=[duration(h=1,m=35),duration(h=1,m=20),duration(m=40),duration(m=15) if corr else 'Attente ?',duration(h=1,m=35)]
 return timeline(states,labels,corr,footer='Retour : 14 h 10 ; total : 5 h 25 min' if corr else None)
def course_elapsed():return timeline([stamp(8,35),stamp(9),stamp(10),stamp(10,5)],[duration(m=25),duration(h=1),duration(m=5)],True,footer='Durée : 1 h 30 min')
def course_end_start():
 L=[]
 for y,states,dur,title in [(0,[stamp(9,50),stamp(10,15)],'25 min','Trouver la fin : avancer'),(-3.7,[stamp(13,35),stamp(14,10)],'35 min','Trouver le début : reculer')]:
  L += [node(1.6,y+1.2,title),line((0,y),(3.2,y),GREEN,'->' if y==0 else '<-'),node(0,y-.6,states[0],GREEN),node(3.2,y-.6,states[1],GREEN),node(1.6,y+.5,dur,GREEN)]
 return pic(L)

def journee():
 u=.36;L=[]
 for k,(nom,fill) in enumerate([('nuit','otNavy!14'),('matin','otOrange!14'),('après-midi','otGreenDark!12'),('soir','otNavy!8')]):
  L.append(rf'\draw[draw=otNavy,fill={fill},line width=.8pt] ({6*k*u:.4f},0) rectangle ({6*(k+1)*u:.4f},.6);')
  L.append(node((6*k+3)*u,.3,r'\small '+nom))
 for h in range(0,25,2):
  L.append(line((h*u,0),(h*u,-.12),BLUE))
 for h in [0,6,12,18,24]:
  L.append(node(h*u,-.42,r'\small '+f'{h} h'))
 L += [node(0,-.82,r'\small minuit',BLUE),node(12*u,-.82,r'\small midi',BLUE),node(24*u,-.82,r'\small minuit',BLUE)]
 L += [rf'\draw[{GREEN},line width=1.2pt,->] ({20*u:.4f},1.25)--({20*u:.4f},.65);',node(20*u,1.5,r'\small 20 h : 8 h du soir',GREEN)]
 L += [rf'\draw[{GREEN},line width=1.2pt,->] ({8*u:.4f},1.25)--({8*u:.4f},.65);',node(8*u,1.5,r'\small 8 h du matin',GREEN)]
 return pic(L)

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def barres(segs, u, titre, notes, cadre=None):
    """segs : (valeur, texte, couleur, remplissage) bout à bout ; cadre : (valeur totale, texte) en pointillés."""
    L = [node(sum(s[0] for s in segs) * u / 2 if not cadre else cadre[0] * u / 2, 1.35, titre, 'otInk')]
    if cadre:
        L.append(rf'\draw[otMuted,dashed,line width=.8pt] (0,0) rectangle ({cadre[0] * u:.3f},.85);')
    x = 0
    for v, t, c, f in segs:
        L.append(rf'\draw[draw={c},fill={f},line width=1pt] ({x:.3f},0) rectangle ({x + v * u:.3f},.85);')
        L.append(node(x + v * u / 2, .425, t, c))
        x += v * u
    for k, (s, c) in enumerate(notes):
        L.append(node((cadre[0] if cadre else x) * u / 2 if cadre else x / 2, -.55 - .6 * k, s, c))
    return pic(L)


def c308_classer():
    L = [node(2.5, 1.0, 'Trois durées en secondes', 'otInk')]
    for k, (t, s) in enumerate([('1 min 30 s', 90), ('100 s', 100), ('2 min', 120)]):
        y = -k * .8
        L.append(rect(0, y, s * .04, .55, GREEN, GREEN + '!10'))
        L.append(node(-.15, y + .275, t, BLUE).replace('at (', '[anchor=east] at (', 1) if False else rf'\node[anchor=east,text=otNavy] at (-.15,{y + .275:.3f}) {{{t}}};')
        L.append(rf'\node[anchor=west,text=otGreenDark] at ({s * .04 + .15:.3f},{y + .275:.3f}) {{{s} s}};')
    L.append(node(2.5, -2.3, '1 min 30 s < 100 s < 2 min', GREEN))
    return pic(L)


def q4_4200():
    L = []
    for k, name in enumerate(['1 jour', '24 h', r'24 $\times$ 60 min', r'86~400 s']):
        y = -k * 1.4
        L += [rect(-1.3, y - .3, 2.6, .6, GREEN, GREEN + '!7'), node(0, y, name, GREEN)]
        if k < 3:
            L.append(line((0, y - .4), (0, y - 1.0), GREEN, '->'))
            L.append(rf'\node[anchor=west,text=otGreenDark] at (.15,{y - .7:.2f}) {{{[r"$\times24$", r"$\times60$", r"$\times60$"][k]}}};')
    L.append(node(0, -4.9, '1 h = 3 600 s ; 24 × 3 600 = 86 400 s', GREEN))
    return pic(L)


FIGURES['308_cours_classer'] = c308_classer()
FIGURES['308_q4_4201'] = timeline([stamp(8, 20, 15), stamp(8, 21, 0), stamp(8, 30)], [duration(s=45), duration(m=9)], True, footer='Il sera 8 h 30 dans 9 min 45 s')
FIGURES['308_q4_4200'] = q4_4200()
FIGURES['308_q4_4206'] = barres([(60, '1 h', GREEN, GREEN + '!8'), (60, '1 h', GREEN, GREEN + '!8'), (30, '0,5 h', GREEN, GREEN + '!18')], .04, '2,5 h en minutes', [('60 + 60 + 30 = 150 min = 2 h 30 min', GREEN), ('un quart d’heure : 60 ÷ 4 = 15 min = 0,25 h', GREEN)])
FIGURES['308_q4_4208'] = clock((13, 16, 15), True)
FIGURES['308_q4_4207'] = barres([(60, '1 h = 60 min', GREEN, GREEN + '!8'), (22, '5 min', GREEN, GREEN + '!18'), (20, '30 s', GREEN, GREEN + '!30')], .05, 'C = 1 h 5 min 30 s (non à l’échelle)', [('60 + 5 = 65 min ; C = 65 min 30 s', GREEN)])
FIGURES['308_q4_4209'] = timeline([stamp(8, 47, 36), stamp(10, 47, 36), stamp(11, 21, 36), stamp(11, 22, 15)], [duration(h=2), duration(m=34), duration(s=39)], True, footer='On retrouve 11 h 22 min 15 s')
FIGURES['308_q4_4219'] = timeline([stamp(14, 58, 55), stamp(15, 3, 55)], [duration(m=5)], True, title='5 min plus tôt', footer='Départ au plus tard : 14 h 58 min 55 s')
FIGURES['308_q4_4217'] = timeline([stack('Mardi', '22~h~50'), stack('Minuit', '0~h~00'), stack('Mercredi', '1~h~20')], [duration(h=1, m=10), duration(h=1, m=20)], True, title=stack('Franchir minuit', 'Étapes non à l’échelle'), footer='Durée : 2 h 30 min')
FIGURES['308_q4_4214'] = barres([(44.25, '44 min 15 s', GREEN, GREEN + '!8'), (3.5, '', OR, 'otOrange!25')], .1, 'Temps disponible : 50 min', [('pause de 3 min 30 s (orange) : 47 min 45 s', GREEN), ('il reste 2 min 15 s', GREEN)], cadre=(50, ''))
FIGURES['308_q4_4218'] = barres([(95, '1 h 35 min', GREEN, GREEN + '!8'), (95, '1 h 35 min', GREEN, GREEN + '!16')], .03, 'Aller et retour', [('2 h + 70 min = 3 h 10 min', GREEN)])


C={'cours':{'309':{}},'fiches':{'247':{'1':{'fichier':'308_cours_horloge.png','alt':'Horloge à trois aiguilles indiquant dix heures dix minutes trente secondes'},'2':{'fichier':'308_cours_duree.png','alt':'Frise par étapes de huit heures trente-cinq à dix heures cinq, durée une heure trente'}}},'exercices':{}}
for k,(key,value,alt) in enumerate([('horloge',clock(COURSE_TIME,True),'Horloge indiquant dix heures dix minutes trente secondes, petite aiguille avancée avec les minutes'),('unites',units(True),'Chaîne jour heure minute seconde et facteurs vingt-quatre soixante soixante, une heure vaut trois mille six cents secondes'),('virgule',decimal(True),'Une heure et une demi-heure forment une heure trente, comparaison à une heure cinquante'),('duree',course_elapsed(),'Frise orientée par étapes de huit heures trente-cinq à dix heures cinq, durée une heure trente'),('fin_debut',course_end_start(),'Deux frises : avancer de neuf heures cinquante à dix heures quinze, et retrouver treize heures trente-cinq avant quatorze heures dix'),('minuit',midnight(True,True),'Frise de vingt-trois heures quarante à zéro heure quinze le lendemain en passant par minuit, trente-cinq minutes'),('addition',sum_durations(True,True),'Deux bandes proportionnelles de trois minutes quarante-cinq et deux minutes trente, total six minutes quinze'),('journee',journee(),'Frise d’une journée de zéro à vingt-quatre heures : nuit, matin, après-midi et soir ; midi et minuit ; huit heures du matin et vingt heures repérées')],1):
 name='308_cours_'+key;FIGURES[name]=value;C['cours']['309'][str(k)]={'fichier':name+'.png','alt':alt}
for eid,key,initial,final,alts in [
 (4201,'lire_horloge',clock(),clock(corr=True),('Cadran du matin, petite aiguille entre huit et neuf, grande légèrement après quatre, trotteuse sur trois','Heure lue en vert : huit heures vingt minutes quinze secondes')),
 (4200,'unites',units(),units(True),('Chaîne jour heure minute seconde avec trois facteurs à compléter','Facteurs vingt-quatre soixante soixante complétés en vert')),
 (4206,'virgule',decimal(),decimal(True),('Bande d’une heure entière et d’une demi-heure, durée annoncée de 1,5 h','Demi-heure de trente minutes, une heure trente et écart de vingt minutes avec une heure cinquante')),
 (4208,'placer_aiguilles',clock(PLACE_TIME,blank=True),clock(PLACE_TIME,True),('Cadran numéroté et gradué, sans aiguilles, pour placer l’heure demandée','Trois aiguilles placées en vert pour treize heures quinze minutes trente secondes')),
 (4207,'comparer',comparison(),comparison(True),('Quatre cartes A soixante-dix minutes, B une heure douze, C une heure cinq minutes trente secondes, D quatre mille deux cents secondes','Quatre conversions en secondes et classement C inférieur à A égal à D inférieur à B, en vert')),
 (4209,'duree_secondes',elapsed(),elapsed(True),('Instants de départ huit heures quarante-sept minutes trente-six secondes et de fin onze heures vingt-deux minutes quinze secondes, durée inconnue','Quatre sauts vingt-quatre secondes douze minutes deux heures vingt-deux minutes quinze secondes, total deux heures trente-quatre minutes trente-neuf secondes')),
 (4219,'depart_marge',departure(),departure(True),('Frise trajet marge animation, trois instants à trouver et fin fixée à dix-sept heures dix minutes vingt secondes','Départ quinze heures trois minutes cinquante-cinq, arrivée quinze heures vingt-quatre minutes trente-cinq, début quinze heures trente-quatre minutes trente-cinq')),
 (4217,'minuit',midnight(),midnight(True),('Départ lundi vingt-trois heures trente-cinq, passage de minuit, arrivée zéro heure cinquante après le changement de jour','Arrivée mardi, vingt-cinq minutes puis cinquante minutes, durée une heure quinze')),
 (4214,'atelier',sum_durations(),sum_durations(corr=True),('Deux bandes proportionnelles aux activités de vingt-cinq minutes quarante et dix-huit minutes trente-cinq, temps disponible cinquante minutes','Activités quarante-quatre minutes quinze secondes, reste cinq minutes quarante-cinq, compléments verts')),
 (4218,'sortie',trip(),trip(True),('Frise de la sortie avec durées des trajets visite repas, départ huit heures quarante-cinq et retour partant à douze heures trente-cinq, autres instants inconnus','Étapes de la sortie complétées en vert, arrivée dix heures vingt, fin visite onze heures quarante, fin repas douze heures vingt, retour quatorze heures dix'))
 ]:
 C['exercices'][str(eid)]={}
 for j,(value,alt) in enumerate(zip([initial,final],alts),1):
  name='308_'+key+('_enonce' if j==1 else '_corrige');FIGURES[name]=value;C['exercices'][str(eid)][str(j)]={'fichier':name+'.png','alt':alt}
C['cours']['309']['9'] = {'fichier': '308_cours_classer.png', 'alt': 'Trois barres proportionnelles : 90 s, 100 s et 120 s'}
for eid, alt in {4201: 'Frise : 45 s jusqu’à 8 h 21, puis 9 min jusqu’à 8 h 30',
                 4200: 'Chaîne : un jour, 24 heures, fois 60 minutes, 86 400 secondes',
                 4206: 'Barre de 2,5 h : deux heures et une demi-heure, 150 minutes',
                 4208: 'Horloge indiquant 13 h 16 min 15 s, trotteuse sur le 3',
                 4207: 'Barre : une heure de 60 minutes, puis 5 minutes et 30 secondes',
                 4209: 'Frise : plus 2 h, plus 34 min, plus 39 s jusqu’à 11 h 22 min 15 s',
                 4219: 'Frise : 14 h 58 min 55 s, cinq minutes avant 15 h 03 min 55 s',
                 4217: 'Frise : mardi 22 h 50, minuit, mercredi 1 h 20',
                 4214: 'Barre de 50 minutes : 44 min 15 s d’activités, 3 min 30 s de pause, 2 min 15 s de reste',
                 4218: 'Deux trajets de 1 h 35 min : 3 h 10 min'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '308_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures et correspondance écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
