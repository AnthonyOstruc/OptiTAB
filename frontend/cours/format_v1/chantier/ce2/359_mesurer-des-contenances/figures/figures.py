"""Contenances : niveaux proportionnels, étalons et transvasements."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def q(a,u):return str(a)+r'\,\text{'+u+'}'
def val(a,u):return '$'+q(a,u)+'$'
def calc(t):return '$'+t+'$'
def n(x,y,t,c=B,size=17):
 return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):
 return rf'\draw[{c},line width=.9pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B,fill='white'):
 return rf'\draw[{c},fill={fill},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def cup(x,y,w,h,filled=True,color=B):
 L=[]
 if filled:L += [rf'\fill[{color}!12] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});',line(x,y+h,x+w,y+h,color)]
 L += [line(x,y+h,x,y,color),line(x,y,x+w,y,color),line(x+w,y,x+w,y+h,color)]
 return L
def graduated(data,corr,title):
 L=[n(3.8,6.1,title,B,16)]
 for letter,x,amount in data:
  w=2;h=3.6;level=h*amount/120
  L += [rf'\fill[{B}!12] ({x:.6f},0) rectangle ({x+w:.6f},{level:.6f});']
  L += cup(x,0,w,h,False)+[line(x,level,x+w,level,G if corr else B)]
  for a in range(0,121,20):
   y=h*a/120;L += [line(x+w-.18,y,x+w+.2,y),n(x+w+.9,y,str(a),B,14)]
  L += [n(x+w/2,4.65,letter,B,19)]
  if corr:L += [n(x+w/2,-1.15,val(amount,'cL'),G,22)]
 L += [n(3.8,-2.65,'Graduations en cL',B,17)]
 return pic(L)
def exchanges(data,corr,title):
 L=[n(3.8,2.3,title,B,16)]
 for j,(a,u,b,v) in enumerate(data):
  y=-2.8*j
  L += [rect(0,y-.6,3.2,1.2),n(1.6,y,val(a,u),B,20),line(3.55,y,4.15,y,G if corr else B,'->'),rect(4.5,y-.6,3.2,1.2,G if corr else B),n(6.1,y,val(b,v) if corr else '? '+v,G if corr else B,20)]
 return pic(L)
def etalon(cap,count,corr,title,total=100):
 L=[n(3.8,5.3,title,B,16),n(.9,3.7,val(1,'L'),B,21)]
 L += cup(.1,0,1.6,2.7,True,B)
 L += [line(2,1.3,2.7,1.3,G if corr else B,'->'),n(5.1,3.9,'Chaque verre : '+val(cap,'cL'),B,16)]
 if corr:
  cols=5 if count>=5 else count
  for k in range(count):
   row=k//cols;col=k%cols
   L += cup(3.2+.85*col,1.65-1.3*row,.5,.9,True,G)
  L += [n(5.1,-1.15,str(count)+' verres',G,20),n(3.8,-2.9,calc(str(count)+r'\times'+str(cap)+'='+str(total))+' cL',G,20),n(3.8,-4.6,val(total,'cL')+' = '+val(1,'L'),G,20)]
 else:
  L += cup(4.7,.7,.8,1.4,True,B)+[n(5.1,-.7,'Combien de verres ?',B,17)]
 return pic(L)
def decomposition(corr):
 L=[n(3.8,4,'Regrouper des centilitres',B,17),n(1.2,2,val(780,'cL'),B,22),line(2.6,2,3.6,2,G if corr else B,'->'),n(5.8,2,'7 L et 80 cL' if corr else '? L et ? cL',G if corr else B,20)]
 if corr:L += [n(1.2,-1,val(80,'cL'),B,22),line(2.6,-1,3.6,-1,G,'->'),n(5.8,-1,val(8,'dL'),G,22),n(3.8,-3.3,'La même quantité : 7 L et 8 dL',G,19)]
 return pic(L)
COMPARE=[
 (val(1,'L'),val(90,'cL'),100,90),
 (val(3,'dL'),val(35,'cL'),30,35),
 (calc(q(2,'L')+'+'+q(5,'cL')),val(250,'cL'),205,250)]
def comparisons(corr):
 L=[n(3.8,2.6,'Comparer dans une unité commune',B,16)]
 for j,(a,b,x,y) in enumerate(COMPARE):
  yy=-4.8*j
  L += [rect(0,yy-.6,3.2,1.2),n(1.6,yy,a,B,18),rect(4.4,yy-.6,3.2,1.2),n(6,yy,b,B,18),n(3.8,yy,calc('>' if x>y else '<') if corr else '?',G if corr else B,20)]
  if corr:L += [n(3.8,yy-2.2,calc(q(x,'cL')+('>' if x>y else '<')+q(y,'cL')),G,21)]
 return pic(L)
def ranking(corr):
 L=[n(3.8,2.6,'Quatre étiquettes de contenance',B,16)]
 items=[('A',val(75,'cL'),75),('B',val(1,'L'),100),('C',val(8,'dL'),80),('D',val(2,'L'),200)]
 for j,(letter,known,amount) in enumerate(items):
  x=0 if j%2==0 else 4.4;y=-3*(j//2)
  L += [rect(x,y-.7,3.2,1.4),n(x+1.6,y+.05,letter+' : '+(val(amount,'cL') if corr else known),G if corr else B,18)]
 if corr:
  L += [n(3.8,-5.5,'De la plus petite à la plus grande',G,16)]
  for j,(letter,a) in enumerate([('A',75),('C',80),('B',100),('D',200)]):L += [n(3.8,-7-1.8*j,letter+' : '+val(a,'cL'),G,21)]
 return pic(L)
def can(x,y,s=1,c=B):
 L=[rf'\draw[{c},line width=.9pt] ({x:.4f},{y+.3*s:.4f}) ellipse ({.45*s:.4f} and {.65*s:.4f});']
 L += [rect(x,y,2*s,1.5*s,c,c+'!10')]
 L += [rf'\draw[{c},fill={c}!10,line width=.9pt] ({x+2*s:.4f},{y+.5*s:.4f})--({x+3.2*s:.4f},{y+1.9*s:.4f})--({x+2.9*s:.4f},{y+2.1*s:.4f})--({x+2*s:.4f},{y+1*s:.4f});']
 return L

def perceptual(corr=False,example=False):
 L=[n(3.8,4.4,'Des objets de tailles très différentes',B,16)]
 L += cup(.2,0,.65,1,False)+can(4,0,1.1)
 L += [n(.6,-1,'Un verre',B,17),n(5.4,-1,'Un arrosoir',B,17)]
 if corr:
  L += [n(.6,-2.5,val(20,'cL'),G,21),n(5.4,-2.5,val(10,'L'),G,21)]
 if example:
  L += [n(3.8,-4.6,'Exemple : un autre étalon de 25 cL',B,16)]
  for j in range(4):L+=cup(1.5+1.2*j,-7,.6,1.1,True,G)
  L += [n(3.8,-8.5,calc(r'4\times25=100')+' cL',G,21),n(3.8,-10.2,calc(q(100,'cL')+'='+q(1,'L')),G,21)]
 return pic(L)

def water_used(corr):
 L=[n(3.8,4.1,'L’eau présente dans l’arrosoir',B,17)]
 L += can(.3,.2)
 L += [n(1.4,-1.1,val(3,'L'),B,22),line(3.8,1,4.5,1,B,'->'),n(6.2,1.2,'Eau utilisée',B,17),n(6.2,-.1,val(125,'cL'),B,22)]
 if corr:
  L += [n(3.8,-3.4,calc(r'300-125=175')+' cL',G,22),n(3.8,-5.3,'Il reste '+val(175,'cL'),G,21),n(3.8,-7.2,'soit 1 L et 75 cL.',G,21)]
 else:L += [n(3.8,-3.4,'Quelle quantité reste-t-il ?',B,18)]
 return pic(L)

def bottle(x,y,w,h,filled=False,c=B):
 neck=w*.38; shoulder=h*.77
 L=[]
 if filled:
  level=shoulder*.65
  L += [rf'\fill[{G}!14] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+level:.6f});',line(x,y+level,x+w,y+level,G)]
 L += [rf'\draw[{c},line width=.9pt] ({x:.6f},{y:.6f})--({x+w:.6f},{y:.6f})--({x+w:.6f},{y+shoulder:.6f})--({x+(w+neck)/2:.6f},{y+h*.9:.6f})--({x+(w+neck)/2:.6f},{y+h:.6f})--({x+(w-neck)/2:.6f},{y+h:.6f})--({x+(w-neck)/2:.6f},{y+h*.9:.6f})--({x:.6f},{y+shoulder:.6f})--cycle;']
 return L

def transvasement(corr):
 if not corr:
  L=[n(3.8,5.6,'Trois bouteilles à comparer',B,17)]
  for a,x,w,h in [('A',.5,.9,3.6),('B',3,2,2.4),('C',6,1.4,3)]:
   L+=bottle(x,0,w,h)+[n(x+w/2,-1,a,B,21)]
  L += [n(3.8,-2.7,'Les récipients ne sont pas à mesurer.',B,15)]
  return pic(L)
 L=[n(3.8,5.8,'Après avoir vidé A pleine dans C vide',B,15)]
 L += bottle(.7,1,.8,3.2)+bottle(5,1,1.25,2.7,True)
 L += [n(1.1,0,'A vide',B,17),line(2,2.2,4.2,2.2,G,'->'),n(5.7,0,'C non pleine',G,17)]
 L += [n(3.8,-2.2,'Après avoir vidé C pleine dans B vide',B,15)]
 L += bottle(.5,-7.1,1.25,2.7)+bottle(5,-7.1,1.8,2.2,True)
 L += [n(1.1,-8.2,'C vide',B,17),line(2.2,-5.8,4.2,-5.8,G,'->'),n(5.9,-8.2,'B non pleine',G,17)]
 L += [n(3.8,-10.1,'De la plus petite à la plus grande :',G,16),n(3.8,-11.7,'A, puis C, puis B',G,22)]
 return pic(L)

FIGURES={
 'cours_observer':perceptual(),
 'cours_unites':exchanges([(1,'L',10,'dL'),(1,'L',100,'cL'),(1,'dL',10,'cL')],True,'Échanger sans changer la quantité'),
 'cours_graduations':graduated([('A',2.3,80)],False,'Observer une graduation'),
 'cours_lecture':graduated([('A',2.3,80)],True,'Lire au niveau de la surface'),
 'cours_etalon':etalon(20,5,True,'Mesurer avec le même verre'),
 'cours_transvaser':transvasement(True),
 'fiche_graduations':graduated([('A',2.3,80)],True,'Lire la graduation atteinte'),
}
CASES={
4842:('Reconstituer un litre',lambda c:etalon(10,10,c,'Un même verre pour mesurer')),
4843:('Lire les graduations',lambda c:graduated([('A',0,100),('B',4.3,60)],c,'Deux quantités d’eau à lire')),
4844:('Regrouper les centilitres',decomposition),
4845:('Comparer des contenances',comparisons),
4846:('Ranger des contenances',ranking),
4847:('Remplir des verres',lambda c:etalon(25,4,c,'Remplir avec un litre')),
4848:('Arroser les plantes',water_used),
4849:('Choisir et estimer',lambda c:perceptual(c,c)),
4850:('Comparer par transvasement',transvasement),
}
for i,(title,fn) in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(c)
M={'cours':{'360':{}},'fiches':{'298':{}},'exercices':{}}
alts=['Un verre et un grand arrosoir : comparer des tailles manifestement différentes.','Un litre vaut dix décilitres ou cent centilitres ; un décilitre vaut dix centilitres.','Un récipient gradué de vingt en vingt centilitres, à observer.','La surface atteint quatre-vingts centilitres, lecture complétée en vert.','Cinq verres de vingt centilitres donnent un litre.','Deux transvasements montrent les places disponibles dans les récipients receveurs, puis le classement en vert.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['360'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['298']['1']={'fichier':'fiche_graduations.png','alt':'Lecture de quatre-vingts centilitres sur un récipient gradué, complétée en vert.'}
for i,(title,fn) in CASES.items():
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : données et objets à observer, résultat à chercher.' if j==1 else ' : lectures, échanges, comparaison ou résultat complétés en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def cmp_list(data,title):
 L=[n(3.8,2.6,title,B,16)]
 for j,(a,b,x,y) in enumerate(data):
  yy=-4.8*j;s='>' if x>y else '<' if x<y else '='
  L += [rect(0,yy-.6,3.2,1.2),n(1.6,yy,a,B,18),rect(4.4,yy-.6,3.2,1.2),n(6,yy,b,B,18),n(3.8,yy,calc(s),G,20),n(3.8,yy-2.2,calc(q(x,'cL')+s+q(y,'cL')),G,21)]
 return pic(L)
def rank_list(items,title,sub):
 L=[n(3.8,2.6,title,B,17),n(3.8,1.3,sub,G,16)]
 for j,(letter,a,new) in enumerate(items):L += [n(3.8,-.3-1.6*j,letter+' : '+val(a,'cL'),G if new else B,20)]
 return pic(L)
def decomp2(total,l,rest,d,c):
 return pic([n(3.8,4,'Regrouper des centilitres',B,17),n(1.2,2,val(total,'cL'),B,22),line(2.6,2,3.6,2,G,'->'),n(5.8,2,f'{l} L et {rest} cL',G,20),n(1.2,-1,val(rest,'cL'),B,22),line(2.6,-1,3.6,-1,G,'->'),n(5.8,-1,f'{d} dL et {c} cL',G,20),n(3.8,-3.3,f'La même quantité : {l} L, {d} dL et {c} cL',G,18)])
def etalon2(cap,count,liters,title):
 total=liters*100
 L=[n(3.8,5.3,title,B,16),n(.9,3.7,val(liters,'L'),B,21)]
 L += cup(.1,0,1.6,2.7,True,B)
 L += [line(2,1.3,2.7,1.3,G,'->'),n(5.1,3.9,'Chaque verre : '+val(cap,'cL'),B,16)]
 cols=4 if count>5 else count
 for k in range(count):
  row=k//cols;col=k%cols
  L += cup(3.2+.85*col,1.65-1.3*row,.5,.9,True,G)
 L += [n(5.1,-1.6,str(count)+' verres',G,20),n(3.8,-3.3,calc(str(count)+r'\times'+str(cap)+'='+str(total))+' cL',G,20),n(3.8,-5,calc(q(total,'cL')+'='+q(liters,'L')),G,20)]
 return pic(L)
def reste(total,used,title):
 rest=total-used;W=7.2;wr=W*rest/total
 L=[n(3.6,4.1,title,B,17),n(3.6,2.8,'Au départ : '+val(total,'cL'),B,17)]
 L += [rect(0,0,wr,.8,G,G+'!15'),rect(wr,0,W-wr,.8,B,B+'!15'),n(wr/2,-1.1,'Reste : '+val(rest,'cL'),G,17),n(min(wr+(W-wr)/2,5.9),1.4,'Utilisé : '+val(used,'cL'),B,16)]
 L += [n(3.6,-2.8,calc(str(total)+'-'+str(used)+'='+str(rest))+' cL',G,20)]
 return pic(L)
def bouteille_fig():
 L=[n(3.6,5,'Une bouteille d’eau',B,17)]+bottle(2.9,0,1.4,3.8,True)
 L += [n(3.6,-1.2,'Environ '+val(150,'cL'),G,21),n(3.6,-2.8,'soit 1 L et 50 cL',G,20)]
 return pic(L)
def transv2():
 L=[n(3.8,5.8,'Après avoir vidé B pleine dans D vide',B,15)]
 L += bottle(.5,1,1.8,2.2)+bottle(5,1,1.9,3.3,True)
 L += [n(1.4,0,'B vide',B,17),line(2.6,2.2,4.6,2.2,G,'->'),n(5.95,0,'D non pleine',G,17)]
 L += [n(3.8,-1.9,'De la plus petite à la plus grande :',G,16),n(3.8,-3.5,'A, puis C, puis B, puis D',G,21)]
 return pic(L)
FIGURES['cours_echanges'] = exchanges([(2,'L',200,'cL'),(5,'dL',50,'cL'),(3,'L',30,'dL')],True,'D’autres échanges')
FIGURES['cours_lecture2'] = graduated([('A',2.3,60)],True,'Lire 60 cL')
FIGURES['cours_etalon25'] = etalon(25,4,True,'Quatre verres de 25 cL')
FIGURES['cours_comparer'] = cmp_list([(val(1,'L'),val(75,'cL'),100,75)],'Comparer 1 L et 75 cL')
FIGURES['cours_reste'] = reste(200,60,'Vider une partie d’une bouteille')
FIGURES['fiche_unites'] = exchanges([(1,'L',100,'cL'),(1,'L',10,'dL'),(1,'dL',10,'cL')],True,'Les échanges à connaître')
FIGURES['fiche_etalon'] = etalon(20,5,True,'Cinq verres de 20 cL')
FIGURES['fiche_comparer'] = cmp_list([(val(5,'dL'),val(45,'cL'),50,45)],'Comparer 5 dL et 45 cL')
FIGURES['ex4842_q4_corrige'] = etalon(50,2,True,'Des verres de 50 cL')
FIGURES['ex4843_q4_corrige'] = graduated([('C',2.3,40)],True,'Lire le récipient C')
FIGURES['ex4844_q4_corrige'] = decomp2(345,3,45,4,5)
FIGURES['ex4845_q4_corrige'] = cmp_list([(val(4,'dL'),val(45,'cL'),40,45),(val(1,'L'),val(100,'cL'),100,100)],'Deux nouvelles paires')
FIGURES['ex4846_q4_corrige'] = rank_list([('A',75,False),('C',80,False),('E',90,True),('B',100,False),('D',200,False)],'Placer le récipient E','De la plus petite à la plus grande')
FIGURES['ex4847_q4_corrige'] = etalon2(25,8,2,'Avec deux litres')
FIGURES['ex4848_q4_corrige'] = reste(175,75,'Arroser encore')
FIGURES['ex4849_q4_corrige'] = bouteille_fig()
FIGURES['ex4850_q4_corrige'] = transv2()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
