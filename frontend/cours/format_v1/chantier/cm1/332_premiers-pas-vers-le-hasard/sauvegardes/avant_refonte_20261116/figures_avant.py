from pathlib import Path
from math import sin,cos,pi
import json
B='otNavy';G='otGreenDark';O='otOrange'
def n(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(a,b,c=B,opt=''):return rf'\draw[{c},line width=.85pt{","+opt if opt else ""}] ({a[0]:.6f},{a[1]:.6f})--({b[0]:.6f},{b[1]:.6f});'
def rect(x,y,w,h,c=B,fill='white'):return rf'\draw[{c},fill={fill},line width=.85pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def axis(o=(0,0),marks=(),target=False,regions=False):
 x,y=o;L=[line((x,y),(x+5,y))]
 for xx,lab in [(0,'Impossible'),(2.5,r'\shortstack{Une chance\\sur deux}'),(5,'Certain')]:L += [line((x+xx,y-.12),(x+xx,y+.12)),n(x+xx,y-.75,lab)]
 for name,q in marks:L += [line((x+5*q,y),(x+5*q,y+.25),G),n(x+5*q,y+.7,name,G)]
 if target:L += [line((x+2.38,y-.12),(x+2.62,y+.12)),line((x+2.38,y+.12),(x+2.62,y-.12))]
 if regions:L += [n(x+1.2,y+1.3,'Peu probable',G),n(x+3.8,y+1.3,'Probable',G),n(x+2.5,y+2,'Possible, sans être certain',G)]
 return L
def chances(corr=False,dice=False):
 marks=[('A',0),('B',1/6),('C',.5),('D',1)] if corr and dice else []
 return pic([n(2.5,2.8,'Du moins probable au plus probable')]+axis(marks=marks,regions=not dice))
def bag_draw(counts,colors,labels,o=(0,0),title=None):
 x,y=o;L=[];items=[(col,lab) for count,col,lab in zip(counts,colors,labels) for j in range(count)]
 for i,(col,lab) in enumerate(items):
  xx=x+(i%5)*.85;yy=y+(i//5)*.85
  L += [rf'\draw[{B},fill={col},line width=.85pt] ({xx:.6f},{yy:.6f}) circle (.29);',n(xx,yy,lab)]
 if title:L += [n(x+1.7,y+(len(items)-1)//5*.85+1,title)]
 return L
def bag(corr=False,course=False):
 counts=[2,4] if course else ([3,3] if corr else [1,3]);cols=['yellow!45','violet!25'] if course else ['red!25','blue!20'];labs=['J','V'] if course else ['R','B']
 L=bag_draw(counts,cols,labs,title='Jetons mélangés, tirés sans regarder')
 L += [n(1.7,-.85,'J : jaune ; V : violet' if course else 'R : rouge ; B : bleu')]
 if course:L += [n(1.7,-1.6,'Violet plus probable : 4 contre 2',G)]
 elif corr:L += [n(1.7,-1.6,'Après ajout de 2 rouges : 3 contre 3',G),n(1.7,-2.3,'Chaque couleur : une chance sur deux',G)]
 return pic(L)
def dice(corr=False):
 positions={1:[(0,0)],2:[(-.22,-.22),(.22,.22)],3:[(-.22,-.22),(0,0),(.22,.22)],4:[(-.22,-.22),(-.22,.22),(.22,-.22),(.22,.22)],5:[(-.22,-.22),(-.22,.22),(.22,-.22),(.22,.22),(0,0)],6:[(-.22,-.22),(-.22,0),(-.22,.22),(.22,-.22),(.22,0),(.22,.22)]}
 L=[n(1.7,4,'Les six faces du dé')]
 for i in range(6):
  x=(i%3)*1.7;y=2.2-(i//3)*2.2;L += [rect(x-.5,y-.5,1,1),n(x,y+.9,str(i+1))]
  for dx,dy in positions[i+1]:L += [rf'\fill[{B}] ({x+dx:.6f},{y+dy:.6f}) circle (.055);']
 if corr:
  L += [n(1.7,-1.6,'7 : impossible',G),n(1.7,-2.3,'4 : possible, pas certain',G),n(1.7,-3,'De 1 à 6 : certain',G)]
 return pic(L)
def letters():
 L=[n(2,2.4,'Quatre cartes de même chance')]
 for i,k in enumerate('ABCD'):L += [rect(i*1.2,0,.8,1.3),n(i*1.2+.4,.65,k)]
 L += [n(2,-.9,'Issues : A, B, C et D',G)]
 return pic(L)
def cards(corr=False):
 L=[n(1.7,6,'Pièce équilibrée : pile ou face')]
 for j,(symbol,col,lab) in enumerate([(r'\heartsuit','red!70!black','Cœurs'),(r'\diamondsuit','red!70!black','Carreaux'),(r'\clubsuit',B,'Trèfles'),(r'\spadesuit',B,'Piques')]):
  x=(j%2)*3;y=3.3-(j//2)*3;L += [rect(x-.7,y-.7,1.4,1.4),n(x,y+.2,'$'+symbol+'$',col),n(x,y-.35,'8 cartes'),n(x,y+1.2,lab)]
 if corr:L += [n(1.5,-1.9,'16 rouges ; 16 noires',G),n(1.5,-2.6,'Rouge : une chance sur deux',G),n(1.5,-3.3,'Rouge plus probable que cœur',G)]
 return pic(L)
WHEEL=['P']*4+['B']*3+['L']
def wheel(corr=False,unequal=False,course=False):
 L=[n(0,3,'Roue aux zones inégales' if unequal else 'Huit secteurs de même taille')]
 if unequal:
  angle=45 if course else 90
  L += [rf'\draw[{B},fill={O}!25] (0,0)--(1.8,0) arc[start angle=0,end angle={angle},radius=1.8]--cycle;',rf'\draw[{B},fill={B}!12] (0,0)--({1.8*cos(angle*pi/180):.6f},{1.8*sin(angle*pi/180):.6f}) arc[start angle={angle},end angle=360,radius=1.8]--cycle;']
  for a,lab in [(angle/2,'O'),((angle+360)/2,'B')]:L += [n(1.15*cos(a*pi/180),1.15*sin(a*pi/180),lab)]
  L += [n(0,-2.5,'O : orange ; B : bleu')]
  if corr or course:L += [n(0,-3.3,'Bleu : plus d’une chance sur deux',G),n(0,-4,'Bleu probable, sans être certain',G)]
 else:
  for i,lab in enumerate(WHEEL):
   a=i*45;b=(i+1)*45;col=(G+'!15') if corr and lab!='P' else ('gray!10' if lab=='P' else (O+'!20' if lab=='B' else B+'!12'))
   L += [rf'\draw[{B},fill={col}] (0,0)--({1.8*cos(a*pi/180):.6f},{1.8*sin(a*pi/180):.6f}) arc[start angle={a},end angle={b},radius=1.8]--cycle;',n(1.18*cos((a+b)/2*pi/180),1.18*sin((a+b)/2*pi/180),lab,G if corr and lab!='P' else B)]
  L += [n(0,-2.5,'P : perdu ; B : bonbon ; L : peluche')]
  if corr:L += [n(0,-3.3,'4 secteurs gagnants, 4 perdants',G),n(0,-4,'Gagner : une chance sur deux',G)]
 L += [line((0,2.5),(0,1.95),B,'->')]
 return pic(L)
def tombola(corr=False):
 L=[n(3,3,'500 billets, un seul tiré au hasard'),rect(0,1,.12,.65,fill=O+'!30'),rect(.12,1,5.88,.65,fill=B+'!10'),line((.06,1),(.06,0)),n(1.4,-.5,'10 gagnants'),n(3.8,.4,'Perdants : '+('490' if corr else '?'),G if corr else B)]
 if corr:L += [n(3,-1.4,'Gagner : peu probable, mais possible',G)]
 return pic(L)
def build(corr=False):
 counts=[3,3] if corr else [6];colors=['green!35','red!25'] if corr else ['white'];labs=['V','R'] if corr else ['?']
 L=bag_draw(counts,colors,labs,(.8,3),title='Six jetons à colorier')+[n(2.5,1.7,'V : vert ; R : rouge')]+axis(target=True)
 if corr:L += [n(2.5,-1.7,'3 verts et 3 rouges',G),n(2.5,-2.4,'Même chance pour chaque couleur',G)]
 return pic(L)
def certainties(corr=False):
 L=[]
 for y,title,a,b in [(6,'Demain','Pluie','Pas de pluie'),(3,'Pièce truquée, face favorisée','Pile','Face'),(0,'Pièce équilibrée après trois piles','Pile','Face')]:
  L += [n(2.5,y+1.4,title),rect(0,y,2.3,.65),rect(2.8,y,2.3,.65),n(1.15,y+.325,a),n(3.95,y+.325,b)]
  if corr:L += [n(2.5,y-.7,{6:'Égalité des chances inconnue',3:'Face plus probable ; pile possible',0:'Autant de chances ; aucune certitude'}[y],G)]
 return pic(L)
def synthesis(corr=False):
 L=bag_draw([2,3,5],['red!25','green!35',B+'!12'],['R','V','N'],(.8,3.2),title='Un seul jeton après mélange')+[n(2.5,1.8,'R : rouge ; V : vert ; N : noir')]+axis(marks=[('A',.2),('B',.3),('C',.5),('D',1)] if corr else [])
 if corr:L += [n(2.5,-1.8,'A : 2 ; B : 3 ; C : 5 ; D : 10 jetons',G),n(2.5,-2.5,'5 noirs et 5 non-noirs',G)]
 return pic(L)
FIGURES={'cours_cartes':letters(),'cours_sac':bag(course=True),'cours_segment':chances(),'cours_roue':wheel(unequal=True,course=True),'fiche_segment':chances()}
for corr in [False,True]:
 suf='_corrige' if corr else '_enonce'
 for stem,fun in [('de',dice),('cartes',cards),('sac',bag),('roue',wheel),('tombola',tombola),('construire',build),('certitudes',certainties),('synthese',synthesis)]:FIGURES[stem+suf]=fun(corr)
 FIGURES['classer'+suf]=chances(corr,True)
 FIGURES['inegale'+suf]=wheel(corr,True)
if __name__=='__main__':
 C={'cours':{'333':{}},'fiches':{'271':{}},'exercices':{}}
 course=[('cours_cartes','Quatre cartes A, B, C et D, identiques au dos et tirées au hasard ; liste des lettres en vert.'),('cours_sac','Deux jetons jaunes et quatre violets ; violet plus probable, légende J et V.'),('cours_segment','Segment d’impossible à certain, milieu une chance sur deux et vocabulaire peu probable/probable.'),('cours_roue','Roue avec petite zone orange et grande zone bleue ; bleu a plus d’une chance sur deux.')]
 for i,(stem,alt) in enumerate(course,1):C['cours']['333'][str(i)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['271']['1']={'fichier':'fiche_segment.png','alt':course[2][1]}
 for oid,stem,desc in [(4587,'de','Six faces du dé, numéros 1 à 6 et points correspondants'),(4589,'cartes','Pièce équilibrée et quatre familles de huit cartes, rouges et noires'),(4588,'sac','Sac de jetons rouges et bleus, un rouge et trois bleus avant modification'),(4590,'roue','Roue de huit secteurs égaux, quatre P, trois B et un L'),(4591,'tombola','500 billets dont dix gagnants, petit groupe gagnant à côté du reste'),(4592,'classer','Segment d’impossible à certain, avec repère du milieu'),(4593,'construire','Six jetons à colorier rouge ou vert ; croix au milieu du segment pour tirer vert'),(4595,'inegale','Roue à grande zone bleue et petite zone orange, rotation sans direction favorisée'),(4594,'certitudes','Trois situations : météo, pièce truquée et pièce équilibrée après trois piles'),(4601,'synthese','Sac avec deux rouges, trois verts et cinq noirs ; segment pour classer quatre évènements')]:
  C['exercices'][str(oid)]={str(i):{'fichier':stem+suf+'.png','alt':desc+(' ; réponses et justifications complétées en vert.' if i==2 else ' ; sans réponse ajoutée aux questions.')} for i,suf in [(1,'_enonce'),(2,'_corrige')]}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
