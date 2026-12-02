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
def combo(marks,notes,title='Du moins probable au plus probable',bagspec=None):
 L=[]
 y0=0
 if bagspec:
  counts,cols,labs,legend=bagspec;rows=(sum(counts)-1)//5+1
  L += bag_draw(counts,cols,labs,(.8,2.35),title=None)+[n(2.5,2.35+rows*.85,title),n(2.5,1.5,legend)]
 else:L.append(n(2.5,2.4,title))
 L += axis(marks=marks)
 for j,tx in enumerate(notes):L.append(n(2.5,-1.7-j*.7,tx,G))
 return pic(L)
def wheel_half():
 L=[n(0,3,'Roue partagée en deux moitiés'),rf'\draw[{B},fill={O}!25] (0,0)--(1.8,0) arc[start angle=0,end angle=180,radius=1.8]--cycle;',rf'\draw[{B},fill={B}!12] (0,0)--(-1.8,0) arc[start angle=180,end angle=360,radius=1.8]--cycle;']
 L += [n(0,.9,'O'),n(0,-.9,'B'),line((0,2.5),(0,1.95),B,'->'),n(0,-2.5,'O : orange ; B : bleu'),n(0,-3.3,'Deux zones égales : une chance sur deux',G)]
 return pic(L)
def tombola_half():
 L=[n(3,3,'500 billets, dont 250 gagnants'),rect(0,1,3,.65,fill=O+'!30'),rect(3,1,3,.65,fill=B+'!10'),n(1.5,.4,'250 gagnants',G),n(4.5,.4,'250 perdants',G),n(3,-.6,'Autant de gagnants que de perdants : une chance sur deux',G)]
 return pic(L)

FIGURES={'cours_cartes':letters(),'cours_sac':bag(course=True),'cours_segment':chances(),'cours_roue':wheel(unequal=True,course=True),'fiche_segment':chances()}
for corr in [False,True]:
 suf='_corrige' if corr else '_enonce'
 for stem,fun in [('de',dice),('cartes',cards),('sac',bag),('roue',wheel),('tombola',tombola),('construire',build),('certitudes',certainties),('synthese',synthesis)]:FIGURES[stem+suf]=fun(corr)
 FIGURES['classer'+suf]=chances(corr,True)
 FIGURES['inegale'+suf]=wheel(corr,True)
FIGURES['332_cours_evenements']=combo([('Z',0),('A',.25),('T',1)],['Z : impossible ; A : possible, pas certain','T (A, B, C ou D) : certain'],'Trois évènements pour les cartes A, B, C, D')
FIGURES['332_cours_moitie']=combo([('B',.5)],['4 blancs et 4 non-blancs : une chance sur deux'],'Huit jetons mélangés',([4,4],['white','gray!35'],['B','N'],'B : blanc ; N : noir'))
FIGURES['332_cours_complement']=combo([('J',1/3),('V',2/3)],['Jaune : 2 contre 4, peu probable','Violet : 4 contre 2, probable'],'Deux jaunes et quatre violets',([2,4],['yellow!45','violet!25'],['J','V'],'J : jaune ; V : violet'))
FIGURES['332_q4_4587']=combo([('Pair',.5)],['Pairs : 2, 4, 6 ; impairs : 1, 3, 5','3 contre 3 : une chance sur deux'],'Obtenir un nombre pair')
FIGURES['332_q4_4589']=combo([('Pique',.25)],['8 piques contre 24 autres cartes','Moins d’une chance sur deux : peu probable'],'Tirer un pique')
FIGURES['332_q4_4588']=combo([('R',1/3)],['2 rouges contre 4 non-rouges','Moins d’une chance sur deux'],'Deux jetons de chaque couleur',([2,2,2],['red!25','blue!20','green!35'],['R','B','V'],'R : rouge ; B : bleu ; V : vert'))
FIGURES['332_q4_4590']=combo([('Gagner',.75)],['6 secteurs gagnants contre 2 perdants','Plus d’une chance sur deux : probable'],'Roue : 2 P, 3 B, 3 L')
FIGURES['332_q4_4591']=tombola_half()
FIGURES['332_q4_4592']=combo([('B',1/6),('E',1/3),('C',.5)],['E : 5 ou 6, soit 2 faces contre 4','E entre B et C'],'Obtenir plus que 4')
FIGURES['332_q4_4593']=combo([('V',1)],['6 verts : tirer vert est certain'],'Six jetons verts',([6],['green!35'],['V'],'V : vert'))
FIGURES['332_q4_4595']=wheel_half()
FIGURES['332_q4_4594']=combo([('Pile',.5),('P ou F',1)],['Pile : une chance sur deux','Pile ou face : certain'],'Pièce équilibrée')
FIGURES['332_q4_4601']=combo([('N',5/12)],['5 noirs contre 7 non-noirs','Moins d’une chance sur deux'],'Après ajout de 2 rouges',([4,3,5],['red!25','green!35',B+'!12'],['R','V','N'],'R : rouge ; V : vert ; N : noir'))

if __name__=='__main__':
 C={'cours':{'333':{}},'fiches':{'271':{}},'exercices':{}}
 course=[('cours_cartes','Quatre cartes A, B, C et D, identiques au dos et tirées au hasard ; liste des lettres en vert.'),('cours_sac','Deux jetons jaunes et quatre violets ; violet plus probable, légende J et V.'),('cours_segment','Segment d’impossible à certain, milieu une chance sur deux et vocabulaire peu probable/probable.'),('cours_roue','Roue avec petite zone orange et grande zone bleue ; bleu a plus d’une chance sur deux.')]
 for i,(stem,alt) in enumerate(course,1):C['cours']['333'][str(i)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['271']['1']={'fichier':'fiche_segment.png','alt':course[2][1]}
 for oid,stem,desc in [(4587,'de','Six faces du dé, numéros 1 à 6 et points correspondants'),(4589,'cartes','Pièce équilibrée et quatre familles de huit cartes, rouges et noires'),(4588,'sac','Sac de jetons rouges et bleus, un rouge et trois bleus avant modification'),(4590,'roue','Roue de huit secteurs égaux, quatre P, trois B et un L'),(4591,'tombola','500 billets dont dix gagnants, petit groupe gagnant à côté du reste'),(4592,'classer','Segment d’impossible à certain, avec repère du milieu'),(4593,'construire','Six jetons à colorier rouge ou vert ; croix au milieu du segment pour tirer vert'),(4595,'inegale','Roue à grande zone bleue et petite zone orange, rotation sans direction favorisée'),(4594,'certitudes','Trois situations : météo, pièce truquée et pièce équilibrée après trois piles'),(4601,'synthese','Sac avec deux rouges, trois verts et cinq noirs ; segment pour classer quatre évènements')]:
  C['exercices'][str(oid)]={str(i):{'fichier':stem+suf+'.png','alt':desc+(' ; réponses et justifications complétées en vert.' if i==2 else ' ; sans réponse ajoutée aux questions.')} for i,suf in [(1,'_enonce'),(2,'_corrige')]}
 ck=list(C['cours'])[0]
 for k,(nm,a) in {'5':('332_cours_evenements','Segment de l’impossible au certain : Z tout à gauche, A avant le milieu, T tout à droite'),'6':('332_cours_moitie','Huit jetons, quatre blancs et quatre noirs : tirer blanc au milieu du segment'),'7':('332_cours_complement','Deux jaunes et quatre violets : jaune avant le milieu, violet après')}.items():C['cours'][ck][k]={'fichier':nm+'.png','alt':a}
 for k,a in {4587:'Segment : obtenir un nombre pair, au milieu, une chance sur deux',4589:'Segment : tirer un pique, avant le milieu',4588:'Sac de deux rouges, deux bleus, deux verts : tirer rouge avant le milieu',4590:'Segment : gagner un lot avec six secteurs sur huit, après le milieu',4591:'Bande de cinq cents billets, moitié gagnants, moitié perdants',4592:'Segment : B, puis E pour plus que quatre, puis C au milieu',4593:'Six jetons verts : tirer vert est certain, tout à droite',4595:'Roue partagée en deux moitiés égales, orange et bleue',4594:'Segment : pile au milieu, pile ou face tout à droite',4601:'Sac de quatre rouges, trois verts, cinq noirs : tirer noir avant le milieu'}.items():
  E=C['exercices'].setdefault(str(k),{});E[str(len(E)+1)]={'fichier':f'332_q4_{k}.png','alt':a}
 C['fiches'][list(C['fiches'])[0]]['2']={'fichier':'332_cours_evenements.png','alt':'Impossible, possible et certain sur un segment'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
