from pathlib import Path
from math import sin,cos,radians,atan2,degrees
import json
B='otNavy';G='otGreenDark';FIGURES={}
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def box(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!10,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def poly(points,c=B):return rf'\draw[{c},fill={c}!10,line width=.85pt] '+'--'.join(f'({x:.6f},{y:.6f})' for x,y in points)+'--cycle;'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def grid(x,y,w,h,s):
 L=[]
 for j in range(w+1):L.append(line(x+j*s,y,x+j*s,y+h*s,opts='opacity=.5'))
 for j in range(h+1):L.append(line(x,y+j*s,x+w*s,y+j*s,opts='opacity=.5'))
 return L
def moved(corr=False,course=False):
 s=.8;L=[]
 if course:
  L=[node(1.4,7.1,'Découper puis déplacer'),node(1.2,6.2,'Avant'),box(0,3.8,2*s,2*s),node(1.2,2.7,'Après'),poly([(0,0),(3*s,0),(3*s,s),(s,s),(s,2*s),(0,2*s)])]
  L += [box(s,3.8+s,s,s,G),box(2*s,0,s,s,G),node(1.4,-.8,'Même aire, autre forme',G)]
 else:
  L=[node(1.6,10.5,'Comparer des surfaces'),node(1.2,9.8,'R'),box(0,7.6,3*s,2*s),node(1.6,6.2,'L'),poly([(0,3.8),(4*s,3.8),(4*s,3.8+s),(2*s,3.8+s),(2*s,3.8+2*s),(0,3.8+2*s)]),node(1.6,2.4,'S'),box(0,0,4*s,2*s)]
  if corr:L += [box(2*s,7.6,s,2*s,G),box(2*s,3.8,2*s,s,G),node(1.6,6.95,'Même morceau déplacé',G),node(1.6,-.9,'Aire de R = aire de L',G),node(1.6,-1.6,'Aire de S plus grande',G)]
  else:L.append(line(2*s,7.6,2*s,7.6+2*s,opts='dashed'))
 return pic(L)
L_CELLS=[(x,y) for y in range(3) for x in range(5) if not(y==2 and x>=3)]
HALF_POLY=[(0,0),(3,0),(3,2),(2,3),(2,2),(1,3),(1,2),(0,3)]
COURSE_POLY=[(0,0),(3,0),(3,1),(2,2),(1,2),(0,3)]
def paving(corr=False,course=False,kind='L'):
 s=.9;L=[node(2,3.8,'Un carreau représente 1 cm$^2$')]
 if kind=='L':
  for x,y in L_CELLS:L.append(box(x*s,y*s,s,s))
  L+=grid(0,0,5,3,s)
  if corr:
   for y,n in enumerate([5,5,3]):L.append(node(5*s+.55,(y+.5)*s,str(n),G))
   L += [node(2.25,-.9,'5 + 5 + 3 = 13 cm$^2$',G)]
 else:
  points=COURSE_POLY if course else HALF_POLY;L += [poly([(x*s,y*s) for x,y in points])]
  halves=[(2,1),(0,2)] if course else [(j,2) for j in range(3)]
  if corr:
   for x,y in halves:L.append(poly([(x*s,y*s),((x+1)*s,y*s),(x*s,(y+1)*s)],G))
  L += grid(0,0,3,3,s)
  if corr:L += [node(1.35,-.8,'5 entiers et 2 moitiés' if course else '6 entiers et 3 moitiés',G),node(1.35,-1.55,'Aire : 6 cm$^2$' if course else 'Aire : 7,5 cm$^2$',G)]
 return pic(L)
def disk_sets(n,r):
 center=n/2;inside=[];touch=[]
 for x in range(n):
  for y in range(n):
   far=max(abs(x-center),abs(x+1-center))**2+max(abs(y-center),abs(y+1-center))**2
   near=max(x-center,center-x-1,0)**2+max(y-center,center-y-1,0)**2
   if far<=r*r:inside.append((x,y))
   if near<r*r:touch.append((x,y))
 return inside,touch
def disk(corr=False,course=False):
 n,r=(4,1.8) if course else (6,2.5);s=.75;inside,touch=disk_sets(n,r);L=[node(n*s/2,n*s+1,'Encadrer une aire sur quadrillage')]
 L += [rf'\fill[{B}!10] ({n*s/2:.6f},{n*s/2:.6f}) circle ({r*s:.6f});']
 if corr:
  for x,y in touch:L.append(box(x*s,y*s,s,s,G if (x,y) in inside else B))
 L += grid(0,0,n,n,s)
 L += [rf'\draw[{B},line width=1pt] ({n*s/2:.6f},{n*s/2:.6f}) circle ({r*s:.6f});']
 if corr:L += [node(n*s/2,-.8,str(len(inside))+' carreaux entièrement dedans',G),node(n*s/2,-1.55,str(len(touch))+' carreaux pour recouvrir',G)]
 return pic(L)
def pt(x,y,a,length):return x+length*cos(radians(a)),y+length*sin(radians(a))
def arc(x,y,a,b,r=.55,c=B):
 xx,yy=pt(x,y,a,r)
 return rf'\draw[{c},line width=.85pt] ({xx:.6f},{yy:.6f}) arc[start angle={a:.6f},end angle={b:.6f},radius={r:.6f}];'
def angle(x,y,phi,opening,l1,l2,label='',ends=None,c=B):
 a=pt(x,y,phi,l1);b=pt(x,y,phi+opening,l2)
 L=[line(x,y,*a,opts='->'),line(x,y,*b,opts='->'),arc(x,y,phi,phi+opening,c=c)]
 if label:L.append(node(*pt(x,y,phi+opening/2,.95),label,c))
 if ends:
  one,vertex,two=ends;aa=pt(x,y,phi,l1);bb=pt(x,y,phi+opening,l2)
  L += [node(aa[0]+.35*sin(radians(phi)),aa[1]-.35*cos(radians(phi)),one),node(x-.25,y-.25,vertex),node(bb[0]-.35*sin(radians(phi+opening)),bb[1]+.35*cos(radians(phi+opening)),two)]
 return L
def naming(corr=False,course=False):
 phi,opening=(10,65) if course else (0,55);ends=('D','E','F') if course else ('A','B','C');label=r'$\widehat{u}$' if course else r'$\widehat{a}$';L=[node(1.6,3.5,'Sommet, côtés et ouverture')]
 L += angle(0,0,phi,opening,3,2.5,label,ends)
 if corr:
  if not course:L += [line(*pt(0,0,phi,3),*pt(0,0,phi,4),G,opts='dashed')]
  L += [node(1.7,-1,r'$\widehat{DEF}=\widehat{FED}$' if course else r'$\widehat{ABC}=\widehat{CBA}$',G),node(1.7,-1.75,r'$\widehat{E}=\widehat{u}$' if course else r'$\widehat{B}=\widehat{a}$',G)]
 return pic(L)
COMPARE=[(10,36,2.7,2.1,'x'),(30,100,2.4,2.8,'y'),(85,70,2.1,2.6,'z')]
def compare(corr=False,course=False):
 L=[node(2.5,3.65,'Comparer les ouvertures')]
 vals=[(0,40,2.5,2.3,'p'),(0,90,2.5,2.3,'q'),(0,125,2.5,2.3,'r')] if course else COMPARE
 for j,(phi,op,l1,l2,name) in enumerate(vals):
  y=-j*4.2;L += angle(2.5,y,phi,op,l1,l2,'$\\widehat{'+name+'}$',c=G if corr else B)
  if corr:L.append(node(2.5,y-.9,('Droit' if op==90 else 'Aigu' if op<90 else 'Obtus'),G))
 if corr and not course:L += [node(2.5,-10.2,r'$\widehat{x}<\widehat{z}<\widehat{y}$',G)]
 return pic(L)
def template():
 L=[node(2.4,3.6,'Tourner et superposer un gabarit')]
 L+=angle(1,0,0,60,3,2.2)
 L+=angle(2,-4,65,60,2.2,3)
 L += [arc(1,0,0,60,.75,G),arc(2,-4,65,125,.75,G),node(2,-5,'Même ouverture : angles égaux',G)]
 return pic(L)
PANEL=[(0,0),(4,0),(2.5,2.5),(0,2.5)]
def panel(corr=False):
 L=[node(2,3.7,'Les angles du panneau'),poly(PANEL)]
 for (x,y),label,dx,dy in zip(PANEL,'ABCD',[-.3,.3,.2,-.3],[-.25,-.25,.3,.25]):L.append(node(x+dx,y+dy,label))
 if corr:
  L += [line(.3,0,.3,.3,G),line(.3,.3,0,.3,G),line(.3,2.5,.3,2.2,G),line(.3,2.2,0,2.2,G),arc(4,0,degrees(atan2(2.5,-1.5)),180,.45,G),arc(2.5,2.5,180,360+degrees(atan2(-2.5,1.5)),.45,G),node(2,-1,'A et D : droits',G),node(2,-1.75,'B : aigu ; C : obtus',G)]
 return pic(L)
def contours(corr=False):
 s=.7;L=[node(2.1,7,'Chaque carreau vaut 1 cm$^2$'),node(2.1,6.2,'R'),box(0,4.5,6*s,s),node(1.05,2.5,'T'),box(0,0,3*s,2*s)]
 L += grid(0,4.5,6,1,s)+grid(0,0,3,2,s)
 if corr:L += [node(2.1,3.8,'6 cm$^2$',G),node(2.1,3.2,'Contour : 14 cm',G),node(1.05,-.8,'6 cm$^2$',G),node(1.05,-1.5,'Contour : 10 cm',G)]
 return pic(L)
def double(corr=False):
 s=.75;L=[node(1.5,7.5,'Même unité : un carreau'),node(.75,6.8,'Petit carré'),box(0,4.6,2*s,2*s),node(1.5,3.5,'Grand carré'),box(0,0,4*s,4*s)]
 L += grid(0,4.6,2,2,s)+grid(0,0,4,4,s)
 if corr:L += [line(2*s,0,2*s,4*s,G),line(0,2*s,4*s,2*s,G),node(.75,4,'4 carreaux',G),node(1.5,-.8,'4 copies du petit carré',G),node(1.5,-1.5,'16 carreaux',G)]
 return pic(L)
def synthesis(corr=False):
 s=.9;L=[node(1.4,8,'Chaque carreau vaut 1 cm$^2$'),node(1.35,7.25,'Pièce P'),box(0,4.8,3*s,2*s),node(1.35,3.4,'Pièce Q'),poly([(0,0),(3*s,0),(0,3*s)])]
 L += grid(0,4.8,3,2,s)+grid(0,0,3,3,s)
 L += [(rf'\draw[{G},line width=.85pt] (0,5.15)--(.35,5.15)--(.35,4.8);' if corr else arc(0,4.8,0,90,.4,B)),arc(3*s,0,135,180,.4,G if corr else B)]
 if corr:L += [node(1.35,4.1,'6 cm$^2$ ; angle droit',G),node(1.35,-.8,'4,5 cm$^2$ ; angle aigu',G),node(1.35,-1.55,'Choisir Q',G)]
 return pic(L)
def rows_fig(rows,title,res):
 s=.8;w=max(rows);L=[node(w*s/2,len(rows)*s+.8,title)]
 for y,n in enumerate(rows):
  for x in range(n):L.append(box(x*s,y*s,s,s))
  L.append(node(w*s+.5,(y+.5)*s,str(n),G))
 L += grid(0,0,w,len(rows),s)+[node(w*s/2,-.8,res,G)]
 return pic(L)
def two_rects(a,b,title,ra,rb):
 s=.6;L=[node(3.2,max(a[1],b[1])*s+1.0,title)]
 for (w,h),x0,res in [(a,0,ra),(b,a[0]*s+1.2,rb)]:
  L += [box(x0,0,w*s,h*s)]+grid(x0,0,w,h,s)+[node(x0+w*s/2,-.6,res[0],G),node(x0+w*s/2,-1.25,res[1],G)]
 return pic(L)
def prolong_fig():
 L=[node(1.9,3.3,'Prolonger ne change pas l’ouverture')]
 L += angle(0,0,0,50,2.2,1.9)
 L += [line(*pt(0,0,0,2.2),*pt(0,0,0,3.6),G,'dashed'),line(*pt(0,0,50,1.9),*pt(0,0,50,3.0),G,'dashed'),arc(0,0,0,50,.8,G),node(1.9,-.8,'Même sommet, mêmes directions',G)]
 return pic(L)
def cut_fig():
 s=.8;L=[node(2.0,3.0,'Découper puis mettre bout à bout'),box(0,0,2*s,2*s),box(s,0,s,2*s,G)]+grid(0,0,2,2,s)
 L += [line(2*s+.3,s,2*s+1.0,s,opts='->'),box(2*s+1.3,.5*s,2*s,s),box(4*s+1.3,.5*s,2*s,s,G)]+grid(2*s+1.3,.5*s,4,1,s)
 L.append(node(2.6,-.8,'4 carreaux avant, 4 carreaux après : même aire',G))
 return pic(L)
def naming2():
 L=[node(1.6,3.4,'Nommer un nouvel angle')]+angle(0,0,15,70,2.8,2.4,'',('M','O','N'))
 L += [node(1.6,-1,r'$\widehat{MON}=\widehat{NOM}=\widehat{O}$',G)]
 return pic(L)
def halves_fig(n):
 s=.85;pts=[(0,0),(n,0),(n,1)]
 for j in range(n,0,-1):pts += [(j-1,2),(j-1,1)] if j>1 else [(0,2)]
 L=[node(n*s/2,2*s+.9,'Un carreau représente 1 cm$^2$'),poly([(x*s,y*s) for x,y in pts])]
 for j in range(n):L.append(poly([(j*s,s),((j+1)*s,s),(j*s,2*s)],G))
 L += grid(0,0,n,2,s)+[node(n*s/2,-.8,f'{n} entiers et {n} moitiés',G),node(n*s/2,-1.55,'Aire : '+str(n+n//2)+' cm$^2$',G)]
 return pic(L)
def disk2(n,r):
 s=.75;inside,touch=disk_sets(n,r);L=[node(n*s/2,n*s+1,'Encadrer une aire sur quadrillage')]
 L += [rf'\fill[{B}!10] ({n*s/2:.6f},{n*s/2:.6f}) circle ({r*s:.6f});']
 for x,y in touch:L.append(box(x*s,y*s,s,s,G if (x,y) in inside else B))
 L += grid(0,0,n,n,s)+[rf'\draw[{B},line width=1pt] ({n*s/2:.6f},{n*s/2:.6f}) circle ({r*s:.6f});']
 L += [node(n*s/2,-.8,str(len(inside))+' carreaux dedans ; '+str(len(touch))+' pour recouvrir',G)]
 return pic(L)
def right_fig():
 L=[node(1.6,3.2,'Un coin d’équerre exact')]+angle(0,0,0,90,2.6,2.4,r'$\widehat{w}$',c=G)
 L += [line(.35,0,.35,.35,G),line(.35,.35,0,.35,G),node(1.6,-.8,r'$\widehat{w}$ droit : $\widehat{x}<\widehat{z}<\widehat{w}<\widehat{y}$',G)]
 return pic(L)
def rect_angles():
 P=[(0,0),(4,0),(4,2.4),(0,2.4)];L=[node(2,3.4,'Panneau rectangulaire EFGH'),poly(P)]
 for (x,y),lab,dx,dy in zip(P,'EFGH',[-.3,.3,.3,-.3],[-.25,-.25,.25,.25]):L.append(node(x+dx,y+dy,lab))
 for (x,y),sx,sy in zip(P,[1,-1,-1,1],[1,1,-1,-1]):L += [line(x+.3*sx,y,x+.3*sx,y+.3*sy,G),line(x+.3*sx,y+.3*sy,x,y+.3*sy,G)]
 L.append(node(2,-.8,'Quatre angles droits',G))
 return pic(L)
def triple_fig():
 s=.7;L=[node(2.0,3*s+1.0,'Tripler le côté'),box(0,0,s,s)]+grid(0,0,1,1,s)
 L += [node(s/2,-.6,'1 carreau'),box(1.6,0,3*s,3*s,G)]+grid(1.6,0,3,3,s)+[node(1.6+1.5*s,-.6,'9 carreaux',G),node(2.0,-1.3,'L’aire est multipliée par 9',G)]
 return pic(L)
def piece_u():
 s=.9;L=[node(s,2*s+.9,'Pièce U'),poly([(0,0),(2*s,0),(0,2*s)])]
 L += [poly([(s,0),(2*s,0),(s,s)],G),poly([(0,s),(s,s),(0,2*s)],G)]+grid(0,0,2,2,s)+[arc(2*s,0,135,180,.4,G)]
 L += [node(s,-.8,'1 entier et 2 moitiés : 2 cm$^2$',G),node(s,-1.5,'Angle marqué aigu : U convient',G)]
 return pic(L)

FIGURES={'cours_decouper':moved(True,True),'cours_paver':paving(True,True,'half'),'cours_encadrer':disk(True,True),'cours_nommer':naming(True,True),'cours_classes':compare(True,True),'cours_gabarit':template(),'fiche_classes':compare(True,True)}
for stem,fun in [('decouper',moved),('paver',paving),('nommer',naming),('moities',lambda corr=False:paving(corr,False,'half')),('encadrer',disk),('comparer',compare),('panneau',panel),('contours',contours),('doubler',double),('choisir',synthesis)]:
 for corr in [False,True]:FIGURES[stem+('_corrige' if corr else '_enonce')]=fun(corr)
FIGURES['324_cours_rangees']=rows_fig([4,4,4],'Compter par rangées','4 + 4 + 4 = 12 carreaux')
FIGURES['324_cours_aire_perimetre']=two_rects((4,2),(3,3),'Même contour, aires différentes',('8 cm$^2$','Contour : 12 cm'),('9 cm$^2$','Contour : 12 cm'))
FIGURES['324_cours_prolonger']=prolong_fig()
FIGURES['324_q4_4467']=cut_fig()
FIGURES['324_q4_4468']=rows_fig([4,4,2],'Un carreau représente 1 cm$^2$','4 + 4 + 2 = 10 cm$^2$')
FIGURES['324_q4_4470']=naming2()
FIGURES['324_q4_4472']=halves_fig(4)
FIGURES['324_q4_4473']=disk2(5,2.0)
FIGURES['324_q4_4475']=right_fig()
FIGURES['324_q4_4480']=rect_angles()
FIGURES['324_q4_4476']=two_rects((3,3),(9,1),'Même aire, contours différents',('9 cm$^2$','Contour : 12 cm'),('9 cm$^2$','Contour : 20 cm'))
FIGURES['324_q4_4479']=triple_fig()
FIGURES['324_q4_4481']=piece_u()

if __name__=='__main__':
 C={'cours':{'325':{}},'fiches':{'263':{}},'exercices':{}}
 courses={'cours_decouper':'Découpage d’un carré et déplacement d’un morceau vert pour obtenir une autre forme de même aire.','cours_paver':'Pavage de cinq carreaux entiers et deux demi-carreaux, soit six centimètres carrés, complété en vert.','cours_encadrer':'Surface courbe sur quadrillage : quatre carreaux entièrement à l’intérieur et seize pour la recouvrir.','cours_nommer':'Angle de sommet E et côtés ED et EF, nommé DEF, FED, E et u, avec les notations en vert.','cours_classes':'Trois angles : aigu, droit et obtus, noms ajoutés en vert sous les ouvertures.','cours_gabarit':'Deux angles égaux orientés différemment ; les arcs verts indiquent leur même ouverture.'}
 for j,(k,alt) in enumerate(courses.items(),1):C['cours']['325'][str(j)]={'fichier':k+'.png','alt':alt}
 C['fiches']['263']['1']={'fichier':'fiche_classes.png','alt':courses['cours_classes']}
 ds={'decouper':'Trois surfaces R, L et S à la même échelle, à comparer par découpage et superposition, sans mesure donnée.','paver':'Surface en L pavée de carrés unités de 1 cm de côté, avec trois rangées de carreaux à compter.','nommer':'Angle de sommet B passant par A et C, marqué par un arc et la lettre minuscule a.','moities':'Deux rangées de trois carreaux et trois pointes triangulaires occupant chacune un demi-carreau.','encadrer':'Disque sur un quadrillage de six rangées et six colonnes, pour chercher un encadrement de son aire.','comparer':'Trois angles x, y et z de différentes orientations et de longueurs de traits différentes, à comparer.','panneau':'Quadrilatère ABCD à décalquer pour comparer les ouvertures au coin droit de l’équerre.','contours':'Rectangle R d’une rangée de six carreaux et rectangle T de deux rangées de trois carreaux, à la même échelle.','doubler':'Petit carré de deux carreaux de côté et grand carré de quatre carreaux de côté, à la même échelle.','choisir':'Pièce rectangulaire P et pièce triangulaire Q, quadrillées avec la même unité d’un centimètre carré, angles marqués.'}
 rs={'decouper':'Morceau déplacé complété en vert : R et L ont la même aire, plus petite que celle de S.','paver':'Comptage ajouté en vert : rangées de 5, 5 et 3 carreaux, total 13 centimètres carrés.','nommer':'Notations de l’angle en vert : ABC, CBA, B et a ; un côté est prolongé sans modifier l’ouverture.','moities':'Les trois demi-carreaux sont verts ; six carreaux entiers et trois moitiés donnent 7,5 centimètres carrés.','encadrer':'Douze carreaux intérieurs sont verts et trente-deux carreaux recouvrent le disque ; encadrement de l’aire.','comparer':'Classements verts : x et z aigus, y obtus ; ordre croissant des ouvertures x, z, y.','panneau':'Angles complétés en vert : A et D droits, B aigu, C obtus.','contours':'Les deux aires valent 6 cm² ; périmètres ajoutés en vert : R 14 cm et T 10 cm.','doubler':'Quatre petits carrés repérés dans le grand ; aires de quatre et seize carreaux, complétées en vert.','choisir':'Résultats verts : P 6 cm² et angle droit ; Q 4,5 cm² et angle aigu ; choisir Q.'}
 for id,stem in {4467:'decouper',4468:'paver',4470:'nommer',4472:'moities',4473:'encadrer',4475:'comparer',4480:'panneau',4476:'contours',4479:'doubler',4481:'choisir'}.items():C['exercices'][str(id)]={str(j):{'fichier':stem+suf+'.png','alt':ds[stem] if j==1 else rs[stem]} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
 for k,(n,a) in {'7':('324_cours_rangees','Rectangle de trois rangées de quatre carreaux : douze carreaux'),'8':('324_cours_aire_perimetre','Rectangle de quatre sur deux et carré de trois sur trois : même contour de douze centimètres, aires de huit et neuf centimètres carrés'),'9':('324_cours_prolonger','Angle dont les deux côtés sont prolongés en pointillés verts : même ouverture')}.items():C['cours']['325'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4467:'Carré de quatre carreaux coupé en deux bandes remises bout à bout : bande de quatre carreaux, même aire',4468:'Surface de trois rangées de quatre, quatre et deux carreaux : dix centimètres carrés',4470:'Angle de sommet O passant par M et N, nommé MON, NOM ou O',4472:'Quatre carreaux entiers et quatre pointes vertes d’un demi-carreau : six centimètres carrés',4473:'Disque sur un quadrillage de cinq sur cinq : cinq carreaux verts entièrement dedans, vingt et un carreaux pour le recouvrir',4475:'Angle w droit marqué en vert, placé entre z et y',4480:'Rectangle EFGH avec ses quatre angles droits marqués en vert',4476:'Carré de trois sur trois et bande de neuf carreaux : même aire de neuf centimètres carrés, contours de douze et vingt centimètres',4479:'Carré d’un carreau et carré vert de trois carreaux de côté : neuf carreaux',4481:'Pièce U triangulaire : un carreau entier et deux moitiés vertes, deux centimètres carrés, angle marqué aigu'}.items():C['exercices'][str(k)]['3']={'fichier':f'324_q4_{k}.png','alt':a}
 C['fiches']['263']['2']={'fichier':'324_cours_aire_perimetre.png','alt':'Même contour de douze centimètres, aires de huit et neuf centimètres carrés'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
