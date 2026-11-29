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
if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures et correspondance écrites.')
