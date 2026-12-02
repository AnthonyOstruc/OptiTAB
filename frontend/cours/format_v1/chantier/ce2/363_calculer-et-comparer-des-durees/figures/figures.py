"""Frises verticales proportionnelles : même échelle, instants et bonds séparés."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark';TRACKS={};SCALE=.2
def n(x,y,t,c=B,size=20):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.9pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def clock(t):return f'{t//60} h {t%60:02d}'
def short(t):
 parts=t.split()
 if len(parts)>=4:return r'\shortstack{'+parts[0]+' '+parts[1]+r'\\'+' '.join(parts[2:])+'}'
 return t
def timeline(name,values,corr,title,known=None,given=None,reverse=False,y0=0,footer=None):
 known=set(range(len(values))) if known is None else set(known);given=given or {}
 ys=[y0-(t-values[0])*SCALE for t in values];H=(values[-1]-values[0])*SCALE
 L=[n(2.8,y0+2.4,title,B,17),line(2.3,y0+.65,2.3,y0-H-.65,B,'->')]
 for j,(t,y) in enumerate(zip(values,ys)):
  c=G if corr and j not in known else B
  text=clock(t) if corr or j in known else '? h ?'
  L += [line(2.1,y,2.5,y,c),n(4.8,y,text,c,22)]
 for j,(a,b) in enumerate(zip(values,values[1:])):
  ya,yb=ys[j],ys[j+1];color=G if corr else B
  if reverse:L += [line(1.1,yb+.1,1.1,ya-.1,color,'->')]
  else:L += [line(1.1,ya-.1,1.1,yb+.1,color,'->')]
  text=given[j] if j in given else str(b-a)+' min' if corr else '?'
  if reverse:text='− '+text
  L += [n(-.35,(ya+yb)/2,short(text),B if j in given else color,18)]
 if footer:L += [n(2.8,y0-H-2.2,footer,G if corr else B,20)]
 TRACKS.setdefault(name,[]).append(dict(values=values,corr=corr,known=sorted(known),given=given,reverse=reverse,y0=y0,ys=ys,footer=footer))
 return L
def exchanges(c):
 L=[n(3.7,2.8,'Échanger heures et minutes',B,18)]
 for j,(known,answer,unit) in enumerate([('2 h 15 min','135 min','? min'),('95 min','1 h 35 min','? h ? min')]):
  y=-3.2*j
  L += [rect(0,y-.7,3.4,1.4),n(1.7,y,known,B,18),line(3.65,y,4.05,y,G if c else B,'->'),rect(4.3,y-.7,3.4,1.4,G if c else B),n(6,y,answer if c else unit,G if c else B,18)]
 return pic(L)
def unit_course():
 L=[n(3.7,3,'Deux heures et vingt minutes',B,17)]
 for j,text in enumerate(['60 min','60 min','20 min']):
  y=.3-2.2*j;L += [rect(1.8,y-.6,3.8,1.2,G),n(3.7,y,text,G,22)]
  if j:L += [n(1,y,'+',G,23)]
 L += [n(1,-6.5,'=',G,23),n(3.7,-6.5,'140 min',G,23)]
 return pic(L)
def bars():
 L=[n(3.7,10.2,'Comparer dans la même unité',B,17)]
 for x,total,title in [(1.2,80,'1 h 20 min'),(5.1,75,'75 min')]:
  L += [rect(x,0,1.3,total*.1,G),n(x+.65,9,title,B,19),n(x+.65,-1.2,str(total)+' min',G,21)]
 L += [n(3.7,-3,'80 min est plus long que 75 min.',G,17)]
 return pic(L)
def compare(name,c):
 L=[n(3.7,2.6,'Deux comparaisons de durées',B,17)]
 for j,(a,b,sign,converted) in enumerate([('2 h','130 min','<','120 min'),('1 h 45 min','100 min','>','105 min')]):
  y=-3*j
  L += [n(1.6,y,converted if c else a,G if c else B,19),n(5.9,y,b,B,19),n(3.7,y,'$'+sign+'$' if c else '?',G if c else B,23)]
 L += timeline(name,[510,530],c,'Intervalle A',y0=-9.4,footer='Durée : 20 min' if c else 'Durée A à chercher')
 L += timeline(name,[940,960,965],c,'Intervalle B',y0=-20.4,footer='Durée : 25 min' if c else 'Durée B à chercher')
 if c:L += [n(2.8,-30.4,'B dure cinq minutes de plus que A.',G,17)]
 return pic(L)
FIGURES={}
FIGURES['cours_unites']=unit_course()
FIGURES['cours_duree_depart']=pic(timeline('cours_duree_depart',[525,540,600,610],False,'Chercher la durée',footer='Durée à chercher'))
FIGURES['cours_duree_corrige']=pic(timeline('cours_duree_corrige',[525,540,600,610],True,'Réunir les trois bonds',footer='85 min, soit 1 h 25 min'))
FIGURES['cours_arrivee']=pic(timeline('cours_arrivee',[875,900,925],True,'Avancer de cinquante minutes',known=[0],footer='Arrivée : 15 h 25'))
FIGURES['cours_depart']=pic(timeline('cours_depart',[585,610,670],True,'Revenir au départ',known=[2],given={0:'25 min',1:'1 h'},reverse=True,footer='Départ : 9 h 45'))
FIGURES['cours_comparer']=bars()
FIGURES['fiche_frise']=pic(timeline('fiche_frise',[560,600,605],True,'Passer par dix heures',footer='Durée : 45 min'))
for c,suffix in [(False,'enonce'),(True,'corrige')]:
 FIGURES['ex4878_'+suffix]=exchanges(c)
 FIGURES['ex4879_'+suffix]=compare('ex4879_'+suffix,c)
 FIGURES['ex4880_'+suffix]=pic(timeline('ex4880_'+suffix,[560,600,605],c,'Passer par dix heures',footer='Durée : 45 min' if c else 'Durée à chercher'))
 FIGURES['ex4881_'+suffix]=pic(timeline('ex4881_'+suffix,[828,840,900,912],c,'Les trois bonds de la séance',footer='84 min, soit 1 h 24 min' if c else 'Durée à chercher'))
 FIGURES['ex4882_'+suffix]=pic(timeline('ex4882_'+suffix,[875,935,975],c,'Avancer jusqu’à la fin du film',known=[0],given={0:'1 h',1:'40 min'},footer='Fin : 16 h 15' if c else 'Fin à chercher'))
 FIGURES['ex4883_'+suffix]=pic(timeline('ex4883_'+suffix,[585,610,670],c,'Retrouver le départ',known=[2],given={0:'25 min',1:'1 h'},reverse=True,footer='Départ : 9 h 45' if c else 'Départ à chercher'))
 FIGURES['ex4884_'+suffix]=pic(timeline('ex4884_'+suffix,[438,528,570],c,'Deux trajets sans pause',known=[0],given={0:'1 h 30 min',1:'42 min'},footer='Arrivée : 9 h 30' if c else 'Arrivée à chercher'))
 FIGURES['ex4885_'+suffix]=pic(timeline('ex4885_'+suffix,[620,665,690],c,'Une visite puis une marche',known=[0],given={0:'45 min',1:'25 min'},footer='70 min ; fin à 11 h 30' if c else 'Durée totale et fin à chercher'))
 FIGURES['ex4886_'+suffix]=pic(timeline('ex4886_'+suffix,[530,540,550],c,'Vérifier le temps écoulé',footer='Durée : 20 min' if c else 'Durée à chercher'))
M={'cours':{'364':{}},'fiches':{'302':{}},'exercices':{}}
alts=['Deux groupes de soixante minutes puis vingt minutes donnent cent quarante minutes.','Frise orientée du départ à l’arrivée, de huit heures quarante-cinq à dix heures dix ; durée à chercher.','Trois bonds de quinze, soixante et dix minutes donnent une heure vingt-cinq.','Depuis quatorze heures trente-cinq, avancer de vingt-cinq minutes puis de vingt-cinq minutes ; arrivée en vert.','Remonter les bonds depuis onze heures dix pour retrouver le départ à neuf heures quarante-cinq.','Deux bandes de même échelle montrent quatre-vingts minutes et soixante-quinze minutes.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['364'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['302']['1']={'fichier':'fiche_frise.png','alt':'Frise de neuf heures vingt à dix heures cinq, deux bonds de quarante et cinq minutes, complétés en vert.'}
titles=['Échanger les unités','Comparer des durées','Chercher une durée','Réunir trois bonds','Chercher une arrivée','Retrouver un départ','Suivre deux trajets','Réunir deux activités','Vérifier l’affirmation de Noé']
for i,title in zip(range(4878,4887),titles):
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : instants et durées connus ; valeurs ou résultats à chercher.' if j==1 else ' : instants, bonds, durées ou résultats complétés en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def exch2(data,title):
 L=[n(3.7,2.8,title,B,18)]
 for j,(known,answer) in enumerate(data):
  y=-3.2*j
  L += [rect(0,y-.7,3.4,1.4),n(1.7,y,known,B,18),line(3.65,y,4.05,y,G,'->'),rect(4.3,y-.7,3.4,1.4,G),n(6,y,answer,G,18)]
 return pic(L)
FIGURES['ex4878_q4_corrige']=exch2([('3 h 10 min','190 min'),('125 min','2 h 5 min')],'Deux autres échanges')
FIGURES['cours_bonds2']=pic(timeline('cours_bonds2',[640, 660, 675],True,title='De 10 h 40 à 11 h 15',footer='Durée : 35 min'))
FIGURES['cours_long2']=pic(timeline('cours_long2',[890, 900, 960, 980],True,title='De 14 h 50 à 16 h 20',footer='90 min, soit 1 h 30 min'))
FIGURES['cours_arrivee2']=pic(timeline('cours_arrivee2',[575, 600, 620],True,title='Avancer de quarante-cinq minutes',known=[0],given={0: '25 min', 1: '20 min'},footer='Arrivée : 10 h 20'))
FIGURES['cours_depart2']=pic(timeline('cours_depart2',[990, 1020, 1030],True,title='Reculer de quarante minutes',known=[2],given={0: '30 min', 1: '10 min'},reverse=True,footer='Départ : 16 h 30'))
FIGURES['cours_reunir']=pic(timeline('cours_reunir',[600, 645, 670],True,title='Deux activités à la suite',known=[0],given={0: '45 min', 1: '25 min'},footer='70 min ; fin à 11 h 10'))
FIGURES['fiche_arrivee']=pic(timeline('fiche_arrivee',[800, 840, 860],True,title='Avancer pour trouver l’arrivée',known=[0],given={0: '40 min', 1: '20 min'},footer='Arrivée : 14 h 20'))
FIGURES['fiche_depart']=pic(timeline('fiche_depart',[480, 500, 560],True,title='Reculer pour trouver le départ',known=[2],given={0: '20 min', 1: '1 h'},reverse=True,footer='Départ : 8 h 00'))
FIGURES['fiche_midi']=pic(timeline('fiche_midi',[705, 720, 735],True,title='Passer par midi',footer='Durée : 30 min'))
FIGURES['ex4879_q4_corrige']=pic(timeline('ex4879_q4_corrige',[645, 660, 680],True,title='Intervalle C',footer='Durée : 35 min'))
FIGURES['ex4880_q4_corrige']=pic(timeline('ex4880_q4_corrige',[695, 720, 735],True,title='Passer par midi',footer='Durée : 40 min'))
FIGURES['ex4881_q4_corrige']=pic(timeline('ex4881_q4_corrige',[997, 1020, 1080, 1085],True,title='Une autre séance',footer='88 min, soit 1 h 28 min'))
FIGURES['ex4882_q4_corrige']=pic(timeline('ex4882_q4_corrige',[1250, 1310, 1335],True,title='Un film du soir',known=[0],given={0: '1 h', 1: '25 min'},footer='Fin : 22 h 15'))
FIGURES['ex4883_q4_corrige']=pic(timeline('ex4883_q4_corrige',[865, 985, 1000],True,title='Une autre sortie',known=[2],given={0: '2 h', 1: '15 min'},reverse=True,footer='Départ : 14 h 25'))
FIGURES['ex4884_q4_corrige']=pic(timeline('ex4884_q4_corrige',[825, 875, 950],True,title='Un bus en deux trajets',known=[0],given={0: '50 min', 1: '1 h 15 min'},footer='Arrivée : 15 h 50'))
FIGURES['ex4885_q4_corrige']=pic(timeline('ex4885_q4_corrige',[930, 965, 1005],True,title='Une lecture puis un jeu',known=[0],given={0: '35 min', 1: '40 min'},footer='75 min ; fin à 16 h 45'))
FIGURES['ex4886_q4_corrige']=pic(timeline('ex4886_q4_corrige',[655, 660, 665],True,title='De 10 h 55 à 11 h 05',footer='Durée : 10 min'))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
