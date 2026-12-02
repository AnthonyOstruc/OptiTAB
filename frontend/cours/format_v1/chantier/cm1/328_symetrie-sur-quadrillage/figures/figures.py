from pathlib import Path
from math import sqrt
import json
B='otNavy';G='otGreenDark';S=.55;FIGURES={}
def node(x,y,t,c=B,mask=False):return rf'\node[text={c}{",fill=white,inner sep=1pt" if mask else ""}] at ({x*S:.6f},{y*S:.6f}) {{{t}}};'
def line(p,q,c=B,opt=''):return rf'\draw[{c},line width=.85pt{","+opt if opt else ""}] ({p[0]*S:.6f},{p[1]*S:.6f})--({q[0]*S:.6f},{q[1]*S:.6f});'
def path(P,c=B,closed=False,opt=''):
 return rf'\draw[{c},line width=.85pt{","+opt if opt else ""}] '+'--'.join(f'({x*S:.6f},{y*S:.6f})' for x,y in P)+('--cycle;' if closed else ';')
def dot(p,name='',c=B,dx=.25,dy=.35):
 L=[rf'\fill[{c}] ({p[0]*S:.6f},{p[1]*S:.6f}) circle (.035);']
 if name:L.append(node(p[0]+dx,p[1]+dy,name,c,True))
 return L
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def refl(p,axis='v'):return (-p[0],p[1]) if axis=='v' else (p[0],-p[1])
def network(x0=-5,x1=5,y0=-4,y1=4,axis='v',pointed=False):
 L=[]
 if pointed:
  for x in range(x0,x1+1):
   for y in range(y0,y1+1):L.append(rf'\fill[gray!55] ({x*S:.6f},{y*S:.6f}) circle (.02);')
 else:
  for x in range(x0,x1+1):L.append(line((x,y0),(x,y1),'gray!35','line width=.25pt'))
  for y in range(y0,y1+1):L.append(line((x0,y),(x1,y),'gray!35','line width=.25pt'))
 if 'v' in axis:L += [line((0,y0-.15),(0,y1+.15),B,'dashed,line width=1.1pt'),node(.65,y1+.65,'axe')]
 if 'h' in axis:L += [line((x0-.15,0),(x1+.15,0),B,'dashed,line width=1.1pt'),node(x1+.1,.65,'axe')]
 return L
def fold(corr=False):
 L=[]
 for j,y in enumerate([12,6,0],1):
  P=[(-2,y),(2,y),(2,y+3),(-2,y+3)];ax=-1 if j==2 else 0
  L += [node(0,y+4,'Dessin '+str(j)),path(P,closed=True),line((ax,y-.2),(ax,y+3.2),opt='dashed')]
  if j==3:L+=dot((-1,y+1))
  if corr:
   L.append(node(0,y-.9,['Oui : tout coïncide','Non : pli décalé','Non : détail manquant'][j-1],G))
   if j==3:L += [rf'\draw[{G},line width=.8pt] ({S:.6f},{S:.6f}) circle (.07);']
 return pic(L)
def extended(a,b,c=G):
 d=(b[0]-a[0],b[1]-a[1]);return line((a[0]-.12*d[0],a[1]-.12*d[1]),(b[0]+.12*d[0],b[1]+.12*d[1]),c,'dashed')
def axes(corr=False):
 L=[]
 shapes=[('Carré',[(-1.5,14),(1.5,14),(1.5,17),(-1.5,17)],15.5),('Rectangle non carré',[(-2.5,7),(2.5,7),(2.5,10),(-2.5,10)],8.5),('Triangle équilatéral',[(-2,0),(2,0),(0,2*sqrt(3))],1.4)]
 for j,(name,P,yc) in enumerate(shapes):
  L += [node(0,max(p[1] for p in P)+1.2,name),path(P,closed=True)]
  if corr:
   if j<2:
    midbot=((P[0][0]+P[1][0])/2,P[0][1]);midtop=(midbot[0],P[2][1]);midleft=(P[0][0],yc);midright=(P[1][0],yc)
    L += [extended(midbot,midtop),extended(midleft,midright)]
    if j==0:L += [extended(P[0],P[2]),extended(P[1],P[3])]
   else:
    for i,p in enumerate(P):q=P[(i+1)%3];r=P[(i+2)%3];L.append(extended(p,((q[0]+r[0])/2,(q[1]+r[1])/2)))
   L.append(node(0,min(p[1] for p in P)-1,[r'4 axes',r'2 axes',r'3 axes'][j],G))
 return pic(L)
POINTS_EX={'A':(-3,2),'B':(-1,-1),'C':(0,3)}
POINTS_COURS={'A':(-2,1),'B':(-4,-2),'C':(0,3)}
def points(corr=False,course=False):
 P=POINTS_COURS if course else POINTS_EX;L=network()
 for n,p in P.items():
  L+=dot(p,r"$C=C'$" if n=='C' and corr else n,dx=1.4 if n=='C' and corr else -.3,dy=.35)
  if corr and p[0]:
   q=refl(p);L+=[line(p,q,G,'dotted')]+dot(q,'$'+n+"'$",G,dx=.35,dy=.35)
 return pic(L)
SEG_EX=[(-2,1),(1,3)];SEG_COURS=[(-2,2),(2,4)]
def segment(corr=False,course=False):
 P=SEG_COURS if course else SEG_EX;L=network(-4,4,-5,5,'h');L.append(path(P))
 for n,p in zip('AB',P):L+=dot(p,n,dx=-.6,dy=.4)
 if corr:
  Q=[refl(p,'h') for p in P];L.append(path(Q,G))
  for n,p,q in zip('AB',P,Q):L += [line(p,q,G,'dotted')]+dot(q,'$'+n+"'$",G,dx=-.6 if n=='A' else .6,dy=-.4)
 return pic(L)
HOUSE=[(0,-3),(-3,-3),(-3,1),(-4,1),(0,4)]
WINDOW=[(-2,-1),(-1,-1),(-1,0),(-2,0)]
def house(corr=False):
 L=network(-5,5,-4,5);L += [path(HOUSE),path(WINDOW,closed=True)]
 for p in HOUSE:L+=dot(p)
 if corr:
  L += [path([refl(p) for p in HOUSE],G),path([refl(p) for p in WINDOW],G,True)]
  for p in HOUSE:
   if p[0]:L+=dot(refl(p),c=G)
 return pic(L)
PAP=[(0,0),(1,2),(3,1),(4,0)];SPOT=(2,1)
def pointed(corr=False,course=False):
 if course:
  P=[(0,0),(-2,0),(-2,1),(-1,1),(-1,3),(0,3)];L=network(-3,3,-1,4,'v',True)+[path(P)]
  if corr:L.append(path([refl(p) for p in P],G))
  return pic(L)
 L=network(-1,5,-3,3,'h',True)+[path(PAP)]+dot(SPOT)
 for n,p in zip('SPQT',PAP):L+=dot(p,n,dx=-.3 if n=='S' else .3,dy=.35)
 if corr:
  Q=[refl(p,'h') for p in PAP];L += [path(Q,G)]+dot(refl(SPOT,'h'),c=G)
  for n,p in zip('PQ',Q[1:3]):L+=dot(p,'$'+n+"'$",G,dx=.3,dy=-.35)
 return pic(L)
TRI={'A':(-4,1),'B':(-1,1),'C':(-2,3)};CAND={'A':(4,1),'B':(1,1),'C':(1,3)}
def error(corr=False):
 L=network(-5,5,-1,4);L.append(path(list(TRI.values()),closed=True))
 for n,p in TRI.items():L+=dot(p,n,dx=-.55 if n=='A' else .55 if n=='B' else 0,dy=.45 if n=='C' else -.35)
 L.append(path(list(CAND.values()),'gray' if corr else B,True,'dashed'))
 for n,p in CAND.items():L+=dot(p,'X' if n=='C' else '$'+n+"'$",'gray' if corr else B,dx=.55 if n=='A' else -.55,dy=.4 if n=='C' else -.4)
 if corr:
  Q=[refl(p) for p in TRI.values()];L.append(path(Q,G,True))
  for n,p in zip('ABC',Q):L+=dot(p,'$'+n+"'$" if n=='C' else '',G,dx=.3,dy=.35)
 return pic(L)
CELLS=[(-1,2),(-3,2),(-2,0),(-1,-2),(-2,-2),(-4,-2)]
def cell(x,y,c=B):return path([(x,y),(x+1,y),(x+1,y+1),(x,y+1)],c,True,'fill='+c+'!20')
def tiles(corr=False):
 L=network(-5,5,-3,4)
 for x,y in CELLS:L.append(cell(x,y))
 if corr:
  for x,y in CELLS:L.append(cell(-x-1,y,G))
 return pic(L)
MOTIF=[(1,1),(3,1),(3,2),(2,3),(1,2)]
def double(corr=False):
 L=network(-4,4,-4,4,'vh')+[path(MOTIF,closed=True,opt='fill='+B+'!8')]
 if corr:
  for sx,sy in [(-1,1),(1,-1),(-1,-1)]:L.append(path([(sx*x,sy*y) for x,y in MOTIF],G,True,'fill='+G+'!8'))
 return pic(L)
SYNTH={'D':(-3,-1),'E':(1,-1),'F':(-1,-3)}
def triangle(corr=False):
 L=network(-4,4,-4,4,'h')+[path(list(SYNTH.values()),closed=True)]
 for n,p in SYNTH.items():L+=dot(p,n,dx=-.55 if n=='D' else .55 if n=='E' else 0,dy=-.45)
 if corr:
  Q=[refl(p,'h') for p in SYNTH.values()];L.append(path(Q,G,True))
  for n,p,q in zip('DEF',SYNTH.values(),Q):L += [line(p,q,G,'dotted')]+dot(q,'$'+n+"'$",G,dx=-.6 if n=='D' else .6 if n=='E' else 0,dy=.45)
 return pic(L)
def tri_image(P,names,axis='v',x0=-5,x1=5,y0=-4,y1=4,caption=''):
 L=network(x0,x1,y0,y1,axis)+[path(P,closed=True)]
 Q=[refl(p,axis) for p in P];L.append(path(Q,G,True))
 for n,p,q in zip(names,P,Q):
  cp=(sum(x for x,y in P)/3,sum(y for x,y in P)/3);cq=refl(cp,axis);sg=lambda v:(v>1e-9)-(v<-1e-9)
  L += [line(p,q,G,'dotted')]+dot(p,n,dx=.5*sg(p[0]-cp[0]),dy=.45*(sg(p[1]-cp[1]) or 1))+dot(q,'$'+n+"'$",G,dx=.5*sg(q[0]-cq[0]),dy=.45*(sg(q[1]-cq[1]) or 1))
 if caption:L.append(node((x0+x1)/2,y0-1.0,caption,G))
 return pic(L)
def slide_vs_mirror():
 P=[(-4,0),(-1,0),(-1,3)];L=network(-5,10,-1,4)+[path(P,closed=True),path([refl(p) for p in P],G,True),path([(x+10,y) for x,y in P],'gray!70',True,'dashed')]
 L += [node(-2.5,-1.6,'Figure'),node(2.5,-1.6,'Symétrique',G),node(7.5,-1.6,'Glissé : faux','gray!80!black'),node(2.5,-2.7,'Le symétrique est retourné ; une copie glissée ne l’est pas',G)]
 return pic(L)
def flag2():
 F=[(1,1),(1,3),(2,3),(2,2),(3,2)];L=network(-4,4,-4,4,'vh')+[path(F,closed=True,opt='fill='+B+'!8')]
 for sx,sy in [(-1,1),(1,-1),(-1,-1)]:L.append(path([(sx*x,sy*y) for x,y in F],G,True,'fill='+G+'!8'))
 L.append(node(0,-5.0,'1 motif, puis 2, puis 4 : les deux pliages fonctionnent',G))
 return pic(L)
def rect_points():
 L=[path([(-3,-2),(3,-2),(3,2),(-3,2)],closed=True),line((0,-2.6),(0,2.6),B,'dashed,line width=1.1pt')]+dot((-1.5,.5))+dot((1.5,.5),c=G)
 L += [node(0,3.2,'Dessin 4'),node(0,-3.3,'Oui : les deux points se correspondent',G)]
 return pic(L)
def rhombus_axes():
 P=[(0,-2.4),(1.6,0),(0,2.4),(-1.6,0)];L=[node(0,3.2,'Losange non carré'),path(P,closed=True),line((0,-3),(0,3),G,'dashed'),line((-2.2,0),(2.2,0),G,'dashed'),node(0,-3.6,'2 axes : ses deux diagonales',G)]
 return pic(L)
def one_point(p,n,axis='v',x0=-4,x1=4,y0=-3,y1=3,pointed=False,caption=''):
 L=network(x0,x1,y0,y1,axis,pointed);q=refl(p,axis)
 L += dot(p,n,dx=0,dy=.45)+[line(p,q,G,'dotted')]+dot(q,'$'+n+"'$",G,dx=0,dy=.45)
 if caption:L.append(node((x0+x1)/2,y0-1.0,caption,G))
 return pic(L)
def seg_below():
 P=[(-2,-2),(2,-1)];Q=[refl(p,'h') for p in P];L=network(-4,4,-4,4,'h')+[path(P),path(Q,G)]
 for n,p,q in zip('CD',P,Q):L += [line(p,q,G,'dotted')]+dot(p,n,dx=-.5,dy=-.45)+dot(q,'$'+n+"'$",G,dx=-.5,dy=.45)
 L.append(node(0,-5.0,'Même colonne, même distance au pli',G))
 return pic(L)
def tree():
 H=[(0,4),(-2,1),(-1,1),(-3,-2),(-1,-2),(-1,-3),(0,-3)];L=network(-4,4,-4,5,'v')+[path(H)]
 L.append(path([refl(p) for p in H],G))
 L.append(node(0,-5.0,'Points du pli fixes ; chaque sommet à même distance',G))
 return pic(L)
def cells_row():
 L=network(-5,5,-1,2)
 for x in [-3,-2,-1]:L.append(cell(x,0))
 for x in [0,1,2]:L.append(cell(x,0,G))
 L.append(node(0,-2.0,'3 cases à gauche, 3 cases à droite contre le pli',G))
 return pic(L)
def four_points():
 M=(2,1);L=network(-4,4,-3,3,'vh')+dot(M,'M',dx=.4,dy=.4)
 for q,nm in [((-2,1),'M1'),((2,-1),'M2'),((-2,-1),'M3')]:L+=dot(q,nm,G,dx=.5,dy=.4)
 L += [line((2,1),(-2,1),G,'dotted'),line((2,1),(2,-1),G,'dotted'),line((-2,1),(-2,-1),G,'dotted'),node(0,-4.0,'Quatre points en tout',G)]
 return pic(L)

FIGURES={'cours_axes':axes(True),'cours_points':points(True,True),'cours_segment':segment(True,True),'cours_pointe':pointed(True,True),'fiche_points':points(True,True)}
FIGURES['328_cours_triangle']=tri_image([(-4,-1),(-1,-1),(-2,2)],'ABC','v',caption='Images des sommets, puis on relie')
FIGURES['328_cours_glisser']=slide_vs_mirror()
FIGURES['328_cours_deux_axes']=flag2()
FIGURES['328_q4_4527']=rect_points()
FIGURES['328_q4_4528']=rhombus_axes()
FIGURES['328_q4_4530']=one_point((2,1),'D',caption='D à 2 carreaux à droite, D′ à 2 carreaux à gauche')
FIGURES['328_q4_4532']=seg_below()
FIGURES['328_q4_4531']=tree()
FIGURES['328_q4_4533']=one_point((-3,1),'R',pointed=True,caption='3 intervalles de chaque côté : 6 en tout')
FIGURES['328_q4_4535']=tri_image([(-4,0),(-1,0),(-1,3)],'GHI','v',caption='Même ligne, même distance pour chaque sommet')
FIGURES['328_q4_4537']=cells_row()
FIGURES['328_q4_4538']=four_points()
FIGURES['328_q4_4541']=tri_image([(-2,2),(2,2),(0,4)],'GHI','h',-4,4,-5,5,caption='G′ et H′ à 2 carreaux sous le pli, I′ à 4')

STEMS={4527:('pliage',fold),4528:('axes',axes),4530:('points',points),4532:('segment',segment),4531:('maison',house),4533:('pointe',pointed),4535:('erreur',error),4537:('cases',tiles),4538:('deux_axes',double),4541:('triangle',triangle)}
for stem,fun in STEMS.values():
 for c in [False,True]:FIGURES[stem+('_corrige' if c else '_enonce')]=fun(c)
if __name__=='__main__':
 C={'cours':{'329':{}},'fiches':{'267':{}},'exercices':{}}
 descriptions=['Carré avec quatre axes, rectangle non carré avec deux axes et triangle équilatéral avec trois axes, tracés en vert.','Images A prime et B prime complétées en vert à mêmes distances à droite ; C sur le pli reste fixe.','Segment image complété en vert sous un axe horizontal, dans les mêmes colonnes et à distances égales.','Demi-motif en escalier sur papier pointé, complété en vert de l’autre côté du pli vertical.']
 for j,(stem,alt) in enumerate(zip(list(FIGURES)[:4],descriptions),1):C['cours']['329'][str(j)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['267']['1']={'fichier':'fiche_points.png','alt':descriptions[1]}
 texts={4527:('Trois tests de plis verticaux : rectangle centré, rectangle au pli décalé, rectangle avec point intérieur non apparié.','Diagnostics en vert : oui pour le premier, non pour les autres ; emplacement du détail manquant repéré en vert.'),4528:('Carré, rectangle non carré et triangle équilatéral sans axes dessinés.','Axes complétés en vert : quatre pour le carré, deux pour le rectangle non carré, trois pour l’équilatéral.'),4530:('A trois carreaux à gauche, B un carreau à gauche et C sur l’axe vertical, sans images ajoutées.','A prime à trois carreaux à droite, B prime à un carreau, C fixe, complétés en vert.'),4532:('Segment AB au-dessus d’un axe horizontal : A à un carreau, B à trois, sans segment image.','A prime et B prime sous le pli à un et trois carreaux, segment image vert et correspondances pointillées.'),4531:('Demi-maison à gauche : mur à trois carreaux, toit à quatre et fenêtre intérieure, moitié droite vide.','Maison et fenêtre complétées en vert à droite ; points du pli conservés.'),4533:('Demi-motif S-P-Q-T sur papier pointé au-dessus du pli horizontal, avec point noir intérieur.','Motif et point intérieur complétés en vert au-dessous ; S et T restent sur le pli.'),4535:('Triangle ABC à gauche, candidats A prime et B prime à droite, X trop près de l’axe pour être l’image de C.','Triangle image corrigé en vert ; C prime un carreau à droite du candidat X grisé.'),4537:('Six cases bleues à gauche du pli vertical, aucune case réponse colorée à droite.','Six cases correspondantes ajoutées en vert à droite ; motif final de douze cases.'),4538:('Un motif à cinq sommets dans le quart supérieur droit, trois quarts vides et deux axes tracés.','Trois motifs ajoutés en vert, avec les deux axes de symétrie respectés ; vingt sommets au total.'),4541:('Triangle DEF sous l’axe horizontal : D et E un carreau au-dessous, F trois, sans image.','Triangle D prime E prime F prime au-dessus du pli en vert, avec correspondances dans les mêmes colonnes.')}
 for oid,(stem,_) in STEMS.items():C['exercices'][str(oid)]={str(j):{'fichier':stem+suf+'.png','alt':texts[oid][j-1]} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
 for k,(n,a) in {'5':('328_cours_triangle','Triangle ABC à gauche d’un axe vertical et son symétrique vert à droite, sommets reliés par des pointillés'),'6':('328_cours_glisser','Un triangle, son symétrique vert retourné et une copie grise simplement glissée, qui ne convient pas'),'7':('328_cours_deux_axes','Un motif complété en vert suivant deux axes perpendiculaires : quatre motifs')}.items():C['cours']['329'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4527:'Rectangle avec un pli au milieu et deux points placés à même distance de part et d’autre : axe de symétrie',4528:'Losange non carré avec ses deux diagonales vertes en pointillés : deux axes',4530:'Point D à deux carreaux à droite de l’axe et son image D prime à deux carreaux à gauche, sur la même ligne',4532:'Segment CD sous un axe horizontal et son image verte au-dessus, dans les mêmes colonnes',4531:'Demi-sapin à gauche d’un axe vertical complété en vert à droite',4533:'Point R à trois intervalles à gauche de l’axe sur papier pointé et son image R prime à trois intervalles à droite',4535:'Triangle GHI à gauche d’un axe vertical et son symétrique vert à droite',4537:'Trois cases contre le pli à gauche et leurs trois cases symétriques vertes à droite',4538:'Point M et ses trois images vertes par rapport à deux axes perpendiculaires',4541:'Triangle GHI au-dessus d’un axe horizontal et son image verte au-dessous'}.items():C['exercices'][str(k)]['3']={'fichier':f'328_q4_{k}.png','alt':a}
 C['fiches']['267']['2']={'fichier':'328_cours_triangle.png','alt':'Triangle et son symétrique par rapport à un axe vertical'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
