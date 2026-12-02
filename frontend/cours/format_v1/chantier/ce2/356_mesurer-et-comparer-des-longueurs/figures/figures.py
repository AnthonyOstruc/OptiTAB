"""Longueurs : instruments, échanges, objets, décompositions et problèmes."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark';W=7.2
def fmt(a):return f'{a:,}'.replace(',',r'\,') if isinstance(a,int) else str(a)
def q(a,u):return fmt(a)+r'\,\text{'+u+'}'
def math(*args):return '$'+''.join(args)+'$'
def val(a,u):return math(q(a,u))
def n(x,y,t,c=B,size=17):
 return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):
 return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B,fill='white'):
 return rf'\draw[{c},fill={fill},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def segment(a,b,y,c=B):return [line(a,y,b,y,c,'line width=1.8pt'),line(a,y-.13,a,y+.13,c),line(b,y-.13,b,y+.13,c)]
def ruler_axis(maxmm,y):
 L=[line(0,y,W,y)]
 for k in range(maxmm+1):
  x=W*k/maxmm;h=.24 if k%10==0 else .16 if k%5==0 else .09
  L+=[line(x,y-h,x,y+h)]
 for k in range(0,maxmm+1,10):L+=[n(W*k/maxmm,y-.75,str(k//10),B,14)]
 return L
def rulers(data,corr,title,maxmm=90,blank=False,positions=True,footer=None):
 L=[n(W/2,4.2,title,B,16)]
 for j,(name,start,end) in enumerate(data):
  y=-7*j;L+=ruler_axis(maxmm,y)+[n(-.45,y+1.5,name,B,17)]
  if not blank or corr:
   a=W*start/maxmm;b=W*end/maxmm;col=G if corr else B
   L+=segment(a,b,y+1.5,col)+[line(a,y+.3,a,y+1.2,col,'dashed'),line(b,y+.3,b,y+1.2,col,'dashed')]
   if positions or blank:
    pc=G if blank and corr else B
    L += [n(a,y+2.6,val(start,'mm'),pc,16),n(b,y+2.6,val(end,'mm'),pc,16)]
  if corr:L += [n(W/2,y-2.1,name+' : '+val(end-start,'mm'),G,21)]
 y=-7*(len(data)-1)
 L+=[n(W/2,y-3.3,'Nombres de la règle en cm',B,15)]
 if corr and footer:L += [n(W/2,y-4.8,footer,G,20)]
 return pic(L)
def zoom():
 L=[n(W/2,4,'Dix millimètres dans un centimètre',B,16)]+ruler_axis(20,0)
 L += [line(0,2,W/2,2,G),line(0,1.85,0,2.15,G),line(W/2,1.85,W/2,2.15,G),n(W/4,2.8,math(q(1,'cm'),'=',q(10,'mm')),G,18),n(W/2,-2,'Chaque petit intervalle : 1 mm',B,16)]
 return pic(L)
def exchanges(data,corr,title):
 L=[n(W/2,2.4,title,B,16)]
 for j,(a,u,b,v) in enumerate(data):
  y=-2.8*j
  L += [rect(0,y-.6,2.8,1.2),n(1.4,y,val(a,u),B,20),line(3.15,y,4.25,y,G if corr else B,'->'),rect(4.6,y-.6,3,1.2,G if corr else B),n(6.1,y,val(b,v) if corr else '? '+v,G if corr else B,20)]
 return pic(L)
def routes(corr):
 L=[n(W/2,3.7,'Deux distances à comparer',B,17)]
 for j,(a,t,out) in enumerate([(7000,'Premier trajet : 7 km',7000),(3250,'Second : 3 km et 250 m',3250)]):
  y=-4.3*j;L += [n(W/2,y+1.3,t,B,17),rect(0,y,W*a/7000,.6,B,B+'!15')]
  if corr:L += [n(W/2,y-1.2,val(out,'m'),G,21)]
 if corr:L += [n(W/2,-7.1,'Écart : '+val(3750,'m'),G,21)]
 return pic(L)
def decomp(corr):
 L=[n(W/2,6,'Regrouper les petites unités',B,17),n(W/2,4,val(248,'cm'),B,23)]
 L += [line(3.1,3.35,1.65,1.6,G if corr else B),line(4.1,3.35,5.4,1.6,G if corr else B)]
 if corr:
  L += [n(1.5,1,val(2,'m'),G,22),n(5.5,1,val(48,'cm'),G,22),line(5.1,.35,4.35,-1.25,G),line(5.9,.35,6.65,-1.25,G),n(4.2,-2,val(4,'dm'),G,22),n(6.8,-2,val(8,'cm'),G,22),n(W/2,-4.1,math(q(2,'m'),'+',q(48,'cm')),G,21),n(W/2,-6,math(q(2,'m'),'+',q(4,'dm'),'+',q(8,'cm')),G,21)]
 else:L += [n(1.5,1,'? m',B,22),n(5.5,1,'? cm',B,22)]
 return pic(L)
def comparison(data,corr,title):
 L=[n(W/2,3,title,B,17)]
 for j,(a,ta,b,tb,unit) in enumerate(data):
  y=-6.4*j;mx=max(a,b)
  L += [n(W/2,y+1.6,ta,B,18)]+segment(0,W*a/mx,y+.6)
  L += [n(W/2,y-1,tb,B,18)]+segment(0,W*b/mx,y-2)
  if corr:L += [n(W/2,y-3.8,math(q(a,unit),'>' if a>b else '<' if a<b else '=',q(b,unit)),G,21)]
 return pic(L)
COMPARE=[
 (85,math(q(8,'cm'),'+',q(5,'mm')),84,val(84,'mm'),'mm'),
 (200,val(2,'m'),195,val(195,'cm'),'cm'),
 (4000,val(4,'km'),4050,val(4050,'m'),'m')]
def ribbon(corr):
 L=[n(W/2,3.5,'Le ruban et les deux morceaux coupés',B,16)]
 for j,(a,cap) in enumerate([(100,'Ruban entier : 1 m'),(35,'Première coupe : 35 cm'),(28,'Seconde coupe : 28 cm')]):
  y=-3.5*j;L += [n(W/2,y+1.3,cap,B,16),rect(0,y,W*a/100,.7,B,B+'!15')]
 if corr:
  y=-10.5
  L += [n(W/2,y+1.3,'Reste en vert',G,17)]
  for a,b,c in [(0,35,B),(35,63,B),(63,100,G)]:
   L += [rect(W*a/100,y,W*(b-a)/100,.7,c,c+'!15'),n(W*(a+b)/200,y-1.2,val(b-a,'cm'),G if c==G else B,17)]
  L += [n(W/2,-13.7,math('100-35-28=37')+' cm',G,21)]
 return pic(L)
def objects(corr=False,exercise=False):
 L=[n(W/2,5,'Choisir une unité adaptée',B,17)]
 # Pièce vue de côté, cahier et règle (ou trajet).
 L += [rf'\draw[{B},fill={B}!10,line width=.8pt] (1.1,2.5) ellipse (.65 and .18);',line(.45,2.5,.45,2.25),line(1.75,2.5,1.75,2.25),rf'\draw[{B},line width=.8pt] (.45,2.25) arc (180:360:.65 and .18);',n(1.1,1.1,'Épaisseur',B,15)]
 L += [rect(3,1.8,1.6,2.1,B,B+'!8'),line(3.25,1.8,3.25,3.9),line(3.5,3.25,4.35,3.25),line(3.5,2.8,4.35,2.8),n(3.8,1.1,'Cahier',B,15)]
 if exercise:
  L += [rect(5.4,2.1,2,.6)]
  for k in range(11):L += [line(5.4+.2*k,2.1,5.4+.2*k,2.3 if k%5 else 2.5)]
  L += [n(6.4,1.1,'Référence',B,15),n(6.4,.1,val(30,'cm'),B,18)]
 else:
  L += [line(5.6,2.2,6.1,3.1),line(6.1,3.1,6.8,2.5),line(6.8,2.5,7.3,3.5),n(6.4,1.1,'Trajet',B,15),n(6.4,.1,'km',B,18)]
 for x,t in [(1.1,'2 mm' if exercise and corr else '? unité' if exercise else 'mm'),(3.8,'30 cm' if exercise and corr else '? unité' if exercise else 'cm')]:
  L += [n(x,.1,t,G if exercise and corr else B,18)]
 if exercise and corr:L += table(-5)
 return pic(L)
def table(y=0):
 L=[n(W/2,y+2.4,'Exemple pour une table',B,17),rect(0,y+.8,W,.35,B,B+'!8'),line(.6,y+.8,.6,y-1),line(6.6,y+.8,6.6,y-1)]
 for k in range(4):
  L += [rect(k*W/4,y-2.8,W/4,.5),n((k+.5)*W/4,y-3.6,val(30,'cm'),B,15)]
 L += [n(W/2,y-5.1,'Environ 120 cm',G,21)]
 return L
FIGURES={
 'cours_objets':objects(),
 'cours_millimetres':zoom(),
 'cours_regle_enonce':rulers([('A',0,46)],False,'Lire une longueur sur la règle',50,positions=False),
 'cours_regle_corrige':rulers([('A',0,46)],True,'Lire une longueur sur la règle',50,positions=False),
 'cours_relations':exchanges([(1,'m',10,'dm'),(1,'m',100,'cm'),(1,'m',1000,'mm'),(1,'km',1000,'m')],True,'La même longueur, une autre unité'),
 'cours_comparer':comparison([(62,math(q(6,'cm'),'+',q(2,'mm')),65,val(65,'mm'),'mm')],True,'Comparer dans la même unité'),
 'cours_estimer':pic(table()),
 'fiche_unites':exchanges([(1,'cm',10,'mm'),(1,'dm',10,'cm'),(1,'m',100,'cm'),(1,'km',1000,'m')],True,'Les échanges à connaître'),
}
CASES={
4815:('Lire deux règles',lambda c:rulers([('A',10,63),('B',10,82)],c,'Les repères et les longueurs',footer='B dépasse A de '+val(19,'mm'))),
4816:('Échanger des unités',lambda c:exchanges([(6,'cm',60,'mm'),(3,'dm',30,'cm'),(4,'m',400,'cm'),(4,'m',4000,'mm')],c,'Échanger sans changer de longueur')),
4817:('Comparer deux trajets',routes),
4818:('Regrouper 248 centimètres',decomp),
4819:('Comparer trois paires',lambda c:comparison(COMPARE,c,'Choisir une unité commune')),
4820:('Tracer deux segments',lambda c:rulers([('A',0,57),('B',0,68)],c,'Deux tracés sur ta feuille',80,True,False,'B dépasse A de '+val(11,'mm'))),
4821:('Couper un ruban',ribbon),
4822:('Choisir puis estimer',lambda c:objects(c,True)),
4823:('Corriger une confusion d’unités',lambda c:rulers([('A',0,54)],c,'Tracer après avoir échangé les unités',60,True,False)),
}
for i,(title,fn) in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(c)
M={'cours':{'357':{}},'fiches':{'295':{}},'exercices':{}}
alts=['Une pièce, un cahier et un trajet : millimètres, centimètres et kilomètres.','Une règle agrandie montre dix petits intervalles de millimètres dans un centimètre.','Un segment commence au zéro et se termine sur une graduation de millimètre.','Le segment est mesuré à 46 mm ; lecture complétée en vert.','Un mètre échangé en décimètres, centimètres et millimètres ; un kilomètre en mètres.','Six centimètres et deux millimètres sont plus courts que 65 mm ; comparaison en vert.','Exemple d’estimation : une table représente environ quatre règles de 30 cm, soit environ 120 cm.']
for j,name in enumerate(list(FIGURES)[:7],1):M['cours']['357'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['295']['1']={'fichier':'fiche_unites.png','alt':'Échanges connus entre cm et mm, dm et cm, m et cm, km et m, complétés en vert.'}
for i,(title,fn) in CASES.items():
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : données connues ou guide sans résultat ajouté.' if j==1 else ' : mesures, échanges, comparaison ou estimation expliqués en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def strip(parts,total,unit,title,cap,footer):
 L=[n(W/2,3.4,title,B,16),n(W/2,2.1,cap,B,16)]
 x=0
 for a,c in parts:
  w=W*a/total;L += [rect(x,0,w,.7,c,c+'!15'),n(x+w/2,-1.1,val(a,unit),c,17)];x+=w
 L += [n(W/2,-2.9,footer,G,21)]
 return pic(L)
def decomp_n(total,m,rest,d,c,corr=True):
 L=[n(W/2,6,'Regrouper les petites unités',B,17),n(W/2,4,val(total,'cm'),B,23)]
 L += [line(3.1,3.35,1.65,1.6,G),line(4.1,3.35,5.4,1.6,G)]
 L += [n(1.5,1,val(m,'m'),G,22),n(5.5,1,val(rest,'cm'),G,22),line(5.1,.35,4.35,-1.25,G),line(5.9,.35,6.65,-1.25,G),n(4.2,-2,val(d,'dm'),G,22),n(6.8,-2,val(c,'cm'),G,22),n(W/2,-4.1,math(q(m,'m'),'+',q(rest,'cm')),G,21),n(W/2,-6,math(q(m,'m'),'+',q(d,'dm'),'+',q(c,'cm')),G,21)]
 return pic(L)
def door():
 L=[n(W/2,4.4,'La hauteur d’une porte',B,17),rect(2.4,-2,1.8,4.4,B,B+'!8'),rf'\fill[{B}] (3.9,0.2) circle (.08);',line(2.1,-2,5.6,-2)]
 L += [line(5,-2,5,2.4,G,'<->'),n(6.3,.2,val(2,'m'),G,21),n(W/2,-3.2,'Environ deux mètres',G,18)]
 return pic(L)
FIGURES['cours_regle_depart'] = rulers([('A',20,57)],True,'Un départ qui n’est pas au zéro',70)
FIGURES['cours_echanges'] = exchanges([(2,'dm',20,'cm'),(3,'m',300,'cm'),(5,'cm',50,'mm'),(2,'km',2000,'m')],True,'D’autres échanges')
FIGURES['cours_comparer_m'] = comparison([(150,math(q(1,'m'),'+',q(50,'cm')),160,val(160,'cm'),'cm')],True,'Comparer en centimètres')
FIGURES['cours_tracer'] = rulers([('A',0,63)],True,'Tracer 6 cm et 3 mm',70,True,False)
FIGURES['cours_calcul'] = strip([(120,B),(85,B),(95,G)],300,'cm','Une corde de 3 m coupée deux fois','Corde entière : 300 cm',math('300-120-85=95')+' cm')
FIGURES['fiche_regle'] = rulers([('A',0,38)],True,'Lire 3 cm et 8 mm',50,positions=False)
FIGURES['fiche_comparer'] = comparison([(70,val(7,'cm'),68,val(68,'mm'),'mm')],True,'Comparer 7 cm et 68 mm')
FIGURES['fiche_calcul'] = strip([(35,B),(28,B),(37,G)],100,'cm','Calculer un reste','Ruban entier : 100 cm',math('100-35-28=37')+' cm')
FIGURES['ex4815_q4_corrige'] = rulers([('C',25,71)],True,'Un troisième segment',footer='A dépasse C de '+val(7,'mm'))
FIGURES['ex4816_q4_corrige'] = exchanges([(7,'dm',70,'cm'),(7,'dm',700,'mm')],True,'Échanger des décimètres')
FIGURES['ex4817_q4_corrige'] = comparison([(7000,val(7,'km'),5080,math(q(5,'km'),'+',q(80,'m')),'m')],True,'Premier et troisième trajets')
FIGURES['ex4818_q4_corrige'] = decomp_n(315,3,15,1,5)
FIGURES['ex4819_q4_corrige'] = comparison([(300,val(3,'m'),300,val(30,'dm'),'cm'),(1000,val(1,'km'),999,val(999,'m'),'m')],True,'Deux nouvelles paires')
FIGURES['ex4820_q4_corrige'] = rulers([('C',0,49)],True,'Un troisième tracé',80,True,False,'B dépasse C de '+val(19,'mm'))
FIGURES['ex4821_q4_corrige'] = strip([(75,B),(60,B),(65,G)],200,'cm','Un ruban de 2 m','Ruban entier : 200 cm',math('200-75-60=65')+' cm')
FIGURES['ex4822_q4_corrige'] = door()
FIGURES['ex4823_q4_corrige'] = rulers([('A',0,37)],True,'La bonne longueur',50,True,False)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
