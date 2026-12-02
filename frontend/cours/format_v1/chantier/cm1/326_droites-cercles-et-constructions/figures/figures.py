from pathlib import Path
from math import sin,cos,radians,sqrt,hypot
import json
B='otNavy';G='otGreenDark';FIGURES={}
def node(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opts=''):return rf'\draw[{c},line width=.85pt{","+opts if opts else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def dot(x,y,name,c=B,dx=.22,dy=.3):return [rf'\fill[{c}] ({x:.6f},{y:.6f}) circle (.04);',node(x+dx,y+dy,name,c)]
def poly(points,c=B,fill=True):return rf'\draw[{c}{",fill="+c+"!8" if fill else ""},line width=.85pt] '+'--'.join(f'({x:.6f},{y:.6f})' for x,y in points)+'--cycle;'
def circle(x,y,r,c=B,fill=False):return rf'\draw[{c}{",fill="+c+"!8" if fill else ""},line width=.9pt] ({x:.6f},{y:.6f}) circle ({r:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def unit(v):
 n=hypot(*v);return v[0]/n,v[1]/n
def shift(p,v,t=1):return p[0]+v[0]*t,p[1]+v[1]*t
def through(p,v,lo,hi,c=B,opts='<->'):return line(*shift(p,v,lo),*shift(p,v,hi),c,opts)
def right(p,v,w,c=B):
 v=unit(v);w=unit(w);a=shift(p,v,.24);b=shift(a,w,.24);d=shift(p,w,.24)
 return [line(*a,*b,c),line(*b,*d,c)]
def hatch(p,v,n=1,c=B):
 u=unit(v);w=(-u[1],u[0]);L=[]
 for j in range(n):
  q=shift(p,u,(j-(n-1)/2)*.09);L.append(line(*shift(q,w,-.12),*shift(q,w,.12),c))
 return L
def objects(corr=False,course=False):
 L=[]
 for j,(y,name) in enumerate([(8,'Objet 1'),(5.6,'Objet 2'),(3.2,'Objet 3')]):L.append(node(1.5,y+.8,name))
 L += [line(0,8,3,8)]+dot(0,8,'A',dx=0,dy=-.35)+dot(3,8,'B',dx=0,dy=-.35)
 L += [line(-.5,5.6,3.5,5.6,opts='<->')]+dot(.4,5.6,'C',dx=0,dy=-.35)+dot(2.6,5.6,'D',dx=0,dy=-.35)
 L += [line(0,3.2,3.5,3.2,opts='->')]+dot(0,3.2,'E',dx=0,dy=-.35)+dot(2,3.2,'F',dx=0,dy=-.35)
 if not course:
  R,S,T=(0,-.2),(2,-.2),(0,1.8);L += [node(1.6,2.35,'Codes'),poly([R,S,T],fill=False)]+dot(*R,'R',dx=-.25,dy=-.25)+dot(*S,'S',dx=.25,dy=-.15)+dot(*T,'T',dx=-.25,dy=.15)
  L += right(R,(1,0),(0,1))+hatch((1,-.2),(1,0))+hatch((0,.8),(0,1))
  if corr:L += [node(1.7,-1.2,'RS = RT ; angle droit en R',G)]
 if corr:
  for y,t in [(8,'[AB]'),(5.6,'(CD)'),(3.2,'[EF)')]:L.append(node(4.5,y,t,G))
 return pic(L)
def middle(corr=False,course=False):
 length,s=(8,.7) if course else (6.4,.8);w=length*s;L=[node(w/2,1.3 if course else 3.8,'AB = '+str(length).replace('.',',')+' cm'),line(0,0,w,0)]+dot(0,0,'A',dx=-.2,dy=-.3)+dot(w,0,'B',dx=.2,dy=-.3)
 if not course:
  P=(3.2*s,2.4*s);L += [line(0,0,*P,opts='dashed'),line(w,0,*P,opts='dashed')]+dot(*P,'P',dx=0,dy=.35)+[node(w/2,2.9,'AP = BP = 4 cm')]
 if corr:
  L += dot(w/2,0,'M',G,dx=0,dy=-.45)+hatch((w/4,0),(1,0),1,G)+hatch((3*w/4,0),(1,0),1,G)+[node(w/2,-1.4,'AM = MB = '+('4' if course else '3,2')+' cm',G)]
 return pic(L)
def secants(corr=False):
 L=[node(0,5.9,'Paire 1'),line(-1.5,3.8,1.5,3.8,opts='<->'),line(0,2.3,0,5.3,opts='<->'),node(0,1.2,'Paire 2'),line(-1.5,-1,1.5,-1,opts='<->'),line(-1.5,-1.9,1.5,-.1,opts='<->')]
 L += right((0,3.8),(1,0),(0,1),G if corr else B)
 if corr:
  for v,w in [((-1,0),(0,1)),((-1,0),(0,-1)),((1,0),(0,-1))]:L+=right((0,3.8),v,w,G)
  L += [node(0,-3,'Paire 1 : perpendiculaires',G),node(0,-3.7,'Paire 2 : sécantes seulement',G)]
 return pic(L)
V=(1,.25);W=(-.25,1)
def projection(P):return shift((0,0),V,(P[0]*V[0]+P[1]*V[1])/(V[0]**2+V[1]**2))
def perpendicular(corr=False,course=False):
 A=(1.6,2.7) if course else (2,2.5);H=projection(A);L=[node(2,4.5,'Construire à l’équerre')]
 if corr and course:
  L += [poly([H,shift(H,unit(V),1.5),shift(H,unit(W),2.35)],'gray',True)]
 L += [through((0,0),V,-1,5),node(5.4,1.35,'(d)')]+dot(*A,'C' if course else 'A',dx=.3,dy=.2)
 if not course:L += dot(0,0,'B',dx=-.25,dy=-.3)
 if corr:
  L += [through(H,unit(W),-.8,3,G)]+right(H,V,W,G)
  if not course:L += [through((0,0),unit(W),-.8,3,G)]+right((0,0),V,W,G)
  L += [node(2,-1.7,'Passer par le point et coder l’angle droit',G)]
 return pic(L)
def parallel(corr=False,course=False):
 P=(1.7,2.8) if course else (2,2.5);L=[node(2,4.5,'Deux perpendiculaires pour une parallèle'),through((0,0),V,-1,5),node(5.4,1.35,'(d)')]+dot(*P,'P',dx=.25,dy=.3)
 if corr:
  a=(P[0]*W[0]+P[1]*W[1])/(W[0]**2+W[1]**2);F=shift((0,0),W,a)
  L += [through((0,0),W,-.7,3.6,G,opts='<->,dashed'),through(P,V,-2.7,2.8,G),node(-1.2,3.6,'(f)',G)]+right((0,0),V,W,G)+right(F,V,W,G)+[node(2,-1.65,'Même auxiliaire, donc parallèles',G)]
 return pic(L)
def common(corr=False,course=False):
 dy=0 if course else 5;L=[node(1,3.5+dy,'Une même perpendiculaire' if course else 'Croquis 1')]
 for y,label in [(dy,'(d)'),(dy+2,'(e)')]:L += [line(-1.2,y,3.2,y,opts='<->'),node(3.65,y,label)]+right((0,y),(1,0),(0,1))
 L += [line(0,dy-.6,0,dy+2.6,opts='<->'),node(0,dy+3,'(f)')]
 if corr:L += [node(1,dy-1.3,'(d) et (e) : parallèles',G)]
 if not course:
  L += [node(1,2.5,'Croquis 2'),poly([(0,-.65),(3.5,-.65),(3.5,1.65),(0,1.65)],'gray',False),line(0,0,3.5,0),line(0,.5,3.5,1.375),line(-2,0,0,0,opts='dashed'),line(-2,0,0,.5,opts='dashed'),node(4,0,'(h)'),node(4,1.5,'(k)'),node(1.75,-1.2,'Cadre de la feuille')]+dot(-2,0,'S',G if corr else B,dx=-.25,dy=-.25)
  if corr:L += [node(1,-2,'(h) et (k) : sécantes en S',G)]
 return pic(L)
def polar(a,r):return r*cos(radians(a)),r*sin(radians(a))
def vocabulary(corr=False,course=False):
 r,s=(2,.8) if course else (2.5,.8);rr=r*s;names=('K','R','S','T','U','V') if course else ('O','A','B','C','D','E');o,a,b,c,d,e=names
 A=polar(-40,rr);D=polar(60,rr);E=polar(120,rr)
 L=[node(0,rr+1.3,'Vocabulaire du cercle'),circle(0,0,rr),line(0,0,*A),line(-rr,0,rr,0),line(*D,*E),rf'\draw[{B},line width=1.8pt] ({D[0]:.6f},{D[1]:.6f}) arc[start angle=60,end angle=120,radius={rr:.6f}];']
 for p,label,dx,dy in [((0,0),o,.22,.3),(A,a,.25,-.2),((-rr,0),b,-.3,0),((rr,0),c,.3,0),(D,d,.1,.35),(E,e,-.1,.35)]:L+=dot(*p,label,dx=dx,dy=dy)
 L += [node(0,-rr-.8,a+o+' = '+str(r).replace('.',',')+' cm')]
 if corr:L += [node(0,-rr-1.6,'Rayon ['+o+a+'] ; diamètre ['+b+c+']',G),node(0,-rr-2.3,'Corde ['+d+e+'] ; petit arc '+d+e,G)]
 return pic(L)
def disk(corr=False):
 s=.62;P=polar(120,2.5*s);Q=polar(0,3*s);R=polar(240,4*s);L=[node(0,3,'Une distance limite : 3 cm')]
 if corr:L += [circle(0,0,3*s,G,True)]
 for p,label,dx,dy in [((0,0),'O',.25,.3),(P,'P',.2,-.3),(Q,'Q',.3,0),(R,'R',-.15,-.3)]:L+=dot(*p,label,dx=dx,dy=dy)
 L += [node(0,-3.2,'OP = 2,5 cm ; OQ = 3 cm'),node(0,-3.9,'OR = 4 cm')]
 if corr:L += [node(0,-4.7,'Zone : disque, bord compris',G)]
 return pic(L)
def intersections(corr=False):
 s=.65;A=(0,0);Bpt=(4*s,0);L=[node(2*s,2.9 if corr else 1.2,'Deux centres distants de 4 cm')]
 if corr:
  L += [circle(*A,3*s,G),circle(*Bpt,3*s,G)]
  for p,label,dy in [((2*s,sqrt(5)*s),'C',.35),((2*s,-sqrt(5)*s),'D',-.35)]:L+=dot(*p,label,G,dx=0,dy=dy)
 L += [line(*A,*Bpt)]+dot(*A,'A',dx=-.25,dy=-.3)+dot(*Bpt,'B',dx=.25,dy=-.3)
 if corr:L += [node(2*s,-2.7,'Rayons : 3 cm',G),node(2*s,-3.4,'AC = BC = AD = BD = 3 cm',G)]
 else:L += [node(2*s,-1.2,'Cercles à construire : rayon 3 cm')]
 return pic(L)
def programme(corr=False,course=False):
 length,height,s=(5,3,.55) if course else (6,4,.55);w,h=length*s,height*s;L=[node(w/2,h+1.5,'Un programme de construction'),node(w/2,h+.85,f'AB = {length} cm ; BC = {height} cm'),poly([(0,0),(w,0),(w,h),(0,h)],fill=False)]
 if corr:L += [circle(0,0,w/2,G)]
 for p,label,dx,dy in [((0,0),'A',-.25,-.25),((w,0),'B',.25,-.25),((w,h),'C',.25,.25),((0,h),'D',-.25,.25)]:L+=dot(*p,label,dx=dx,dy=dy)
 if corr:
  for p,v,u in [((0,0),(1,0),(0,1)),((w,0),(-1,0),(0,1)),((w,h),(-1,0),(0,-1)),((0,h),(1,0),(0,-1))]:L+=right(p,v,u,G)
  for p,v,n in [((0,h*.5),(0,1),2),((w,h*.5),(0,1),2),((w/4,0),(1,0),3),((3*w/4,0),(1,0),3)]:L+=hatch(p,v,n,G)
  L += dot(w/2,0,'M',G,dx=.4,dy=-.3)+[node(w/2,-w/2-.8,'AM = MB = '+('2,5' if course else '3')+' cm',G),node(w/2,-w/2-1.5,'Rayon : '+('2,5' if course else '3')+' cm',G)]
 return pic(L)
def names_fig():
 L=[node(1.6,1.0,'Trois nouveaux objets')]
 L += [line(0,0,3.2,0,opts='<->')]+dot(.6,0,'G',dx=0,dy=-.35)+dot(2.4,0,'H',dx=0,dy=-.35)+[node(4.0,0,'(GH)',G)]
 L += [line(0,-1.3,3.2,-1.3)]+dot(0,-1.3,'K',dx=0,dy=-.35)+dot(3.2,-1.3,'L',dx=0,dy=-.35)+[node(4.0,-1.3,'[KL]',G)]
 L += [line(0,-2.6,3.2,-2.6,opts='->')]+dot(0,-2.6,'M',dx=0,dy=-.35)+dot(1.6,-2.6,'N',dx=0,dy=-.35)+[node(4.0,-2.6,'[MN)',G)]
 return pic(L)
def mid_fig(n1,n2,m,total,half):
 w=5.6;L=[node(w/2,.9,f'{n1}{n2} = {total} cm'),line(0,0,w,0)]+dot(0,0,n1,dx=-.2,dy=-.3)+dot(w,0,n2,dx=.2,dy=-.3)+dot(w/2,0,m,G,dx=0,dy=-.35)
 L += hatch((w/4,0),(1,0),1,G)+hatch((3*w/4,0),(1,0),1,G)+[node(w/2,-1.1,f'{n1}{m} = {m}{n2} = {half} cm',G)]
 return pic(L)
def diam_fig():
 r=1.5;L=[node(0,2.3,'Un diamètre de 6 cm'),circle(0,0,r),line(-r,0,r,0)]+dot(0,0,'O',dx=0,dy=.3)+dot(-r,0,'B',dx=-.25,dy=0)+dot(r,0,'C',dx=.25,dy=0)
 L += [line(0,0,r,0,G),node(r/2,-.35,'3 cm',G),node(0,-2.2,'Rayon : 6 ÷ 2 = 3 cm',G)]
 return pic(L)
def para_fig():
 L=[node(1.9,2.6,'Paire 3'),line(0,1.4,3.8,1.9,opts='<->'),line(0,.2,3.8,.7,opts='<->'),node(1.9,-.6,'Elles ne se coupent jamais : parallèles',G)]
 return pic(L)
def two_perp():
 L=[node(2.2,3.1,'Deux perpendiculaires à (d)'),line(-.3,0,4.6,0,opts='<->'),node(4.95,0,'(d)')]
 for x,nm,dy in [(1,'B',-.35),(3.2,'A',None)]:
  L += [line(x,-.6,x,2.4,G,'<->')]+right((x,0),(1,0),(0,1),G)
 L += dot(1,0,'B',dx=-.25,dy=-.3)+dot(3.2,1.6,'A',dx=.28,dy=0)+[node(2.2,-1.1,'Les deux perpendiculaires sont parallèles',G)]
 return pic(L)
def three_par():
 v=unit((4,1));L=[node(2,3.85,'Deux parallèles à (d)'),through((0,1),v,-.3,4.3),node(4.6,2.35,'(d)')]
 L += [through((0,2.2),v,-.3,4.3,G),through((0,-.2),v,-.3,4.3,G)]+dot(1.9,2.67,'P',G,dx=0,dy=.3)+dot(2.4,.38,'Q',G,dx=0,dy=-.35)
 L.append(node(2,-1.3,'Par P et par Q : deux parallèles à (d)',G))
 return pic(L)
def disk2():
 s=.6;r=3*s;L=[node(0,r+.8,'Disque de centre O, rayon 3 cm'),circle(0,0,r,G,True)]+dot(0,0,'O',dx=0,dy=.3)
 L += dot(1.5*s,0,'S',G,dx=0,dy=.3)+dot(-2.72*s,-2.2*s,'T',dx=-.2,dy=-.3)
 L += [node(0,-r-.6,'OS = 1,5 cm : S dans le disque',G),node(0,-r-1.25,'OT = 3,5 cm : T hors du disque',G)]
 return pic(L)
def apart():
 s=.6;L=[node(1.5,1.9,'Rayons 2 cm, centres à 5 cm'),circle(0,0,2*s,G),circle(5*s,0,2*s,G),line(0,0,5*s,0,opts='dashed')]+dot(0,0,'A',dx=0,dy=-.35)+dot(5*s,0,'B',dx=0,dy=-.35)
 L += [node(1.5,-1.8,'2 + 2 = 4 < 5 : aucun point commun',G)]
 return pic(L)
def oblique_common():
 v=unit((3,1));w=(-v[1],v[0]);P0=(0,0);L=[node(2,4.0,'Deux perpendiculaires à (n)'),through(P0,v,-.4,4.4),node(*shift(P0,v,4.8),'(n)')]
 for tt,nm in [(1.0,'(m)'),(3.0,'(p)')]:
  q=shift(P0,v,tt);L += [through(q,w,-1.0,2.0,G)]+right(q,v,w,G)+[node(*shift(shift(q,w,2.45),v,-.35),nm,G)]
 L.append(node(2,-1.5,'(m) et (p) sont parallèles',G))
 return pic(L)
def square_prog():
 s=.55;w=4*s;L=[node(w/2,w+1.0,'Carré EFGH de 4 cm'),poly([(0,0),(w,0),(w,w),(0,w)],fill=False),circle(w/2,0,w/2,G)]
 for pp,lab,dx,dy in [((0,0),'E',-.25,-.25),((w,0),'F',.25,-.25),((w,w),'G',.25,.25),((0,w),'H',-.25,.25)]:L+=dot(*pp,lab,dx=dx,dy=dy)
 L += dot(w/2,0,'I',G,dx=0,dy=.3)+hatch((w/4,0),(1,0),1,G)+hatch((3*w/4,0),(1,0),1,G)
 L += [node(w/2,-w/2-.6,'IE = IF = 2 cm : rayon 2 cm',G),node(w/2,-w/2-1.25,'Le cercle passe par E et par F',G)]
 return pic(L)
def codes_fig():
 L=[node(2.0,2.6,'Lire les codes'),line(0,1.5,1.6,1.5),line(2.4,1.5,4.0,1.5)]+hatch((.8,1.5),(1,0),1)+hatch((3.2,1.5),(1,0),1)
 L += [node(2.0,.95,'Même code : même longueur',G),line(.6,-.9,.6,.4),line(.6,-.9,2.4,-.9)]+right((.6,-.9),(0,1),(1,0))+[node(2.6,-.25,'Petit carré : angle droit',G)]
 return pic(L)
def disk_vs_circle():
 r=1.1;L=[node(0,r+.7,'Le cercle'),circle(0,0,r,G),node(3.2,r+.7,'Le disque'),circle(3.2,0,r,G,True)]+dot(0,0,'K',dx=0,dy=.3)+dot(3.2,0,'K',dx=0,dy=.3)
 L += [node(0,-r-.5,'Seulement le bord',G),node(3.2,-r-.5,'Le bord et l’intérieur',G)]
 return pic(L)
def slide_fig():
 L=[node(2.2,3.6,'Glisser l’équerre contre une règle'),line(-.6,0,4.4,0,opts='<->'),node(4.75,0,'(d)'),rf'\draw[{B},line width=.8pt] (-.45,-.6) rectangle (0,3.0);',node(-1.05,1.5,'règle')]
 L += [poly([(0,0),(1.8,0),(0,1.1)],fill=False),rf'\draw[{B},dashed,line width=.8pt] (0,1.9)--(1.8,1.9)--(0,3.0)--cycle;',line(-.6,1.9,4.4,1.9,G,'<->')]+dot(2.7,1.9,'P',G,dx=0,dy=.3)
 L.append(node(2,-1.15,'Le bord garde sa direction : parallèle',G))
 return pic(L)

FIGURES={'cours_objets':objects(True,True),'cours_milieu':middle(True,True),'cours_droites':common(True,True),'cours_perpendiculaire':perpendicular(True,True),'cours_parallele':parallel(True,True),'cours_cercle':vocabulary(True,True),'cours_programme':programme(True,True),'fiche_cercle':vocabulary(True,True)}
for stem,fun in [('notations',objects),('milieu',middle),('cercle',vocabulary),('secantes',secants),('perpendiculaires',perpendicular),('parallele',parallel),('disque',disk),('croises',intersections),('justifier',common),('programme',programme)]:
 for corr in [False,True]:FIGURES[stem+('_corrige' if corr else '_enonce')]=fun(corr)
FIGURES['326_cours_codes']=codes_fig()
FIGURES['326_cours_glisser']=slide_fig()
FIGURES['326_cours_disque']=disk_vs_circle()
FIGURES['326_q4_4497']=names_fig()
FIGURES['326_q4_4498']=mid_fig('C','D','N','7','3,5')
FIGURES['326_q4_4501']=diam_fig()
FIGURES['326_q4_4499']=para_fig()
FIGURES['326_q4_4502']=two_perp()
FIGURES['326_q4_4503']=three_par()
FIGURES['326_q4_4506']=disk2()
FIGURES['326_q4_4508']=apart()
FIGURES['326_q4_4500']=oblique_common()
FIGURES['326_q4_4507']=square_prog()

if __name__=='__main__':
 C={'cours':{'327':{}},'fiches':{'265':{}},'exercices':{}}
 co={'cours_objets':'Trois objets nommés en vert : segment AB, droite CD et demi-droite EF, avec leurs extrémités et prolongements.','cours_milieu':'Segment AB de 8 cm, milieu M complété en vert à 4 cm de chaque extrémité et moitiés codées égales.','cours_droites':'Deux droites d et e perpendiculaires à la même droite f, avec les codes ; conclusion de parallélisme en vert.','cours_perpendiculaire':'Équerre représentée pour construire en vert la perpendiculaire à d passant par C, avec angle droit codé.','cours_parallele':'Construction en vert d’une parallèle à d passant par P, avec une perpendiculaire auxiliaire et deux angles droits.','cours_cercle':'Cercle de centre K et de rayon 2 cm : rayon KR, diamètre ST, corde UV et petit arc UV identifiés en vert.','cours_programme':'Rectangle de 5 cm sur 3 cm, milieu M de AB à 2,5 cm et cercle de centre A passant par M, complétés en vert.'}
 for j,(k,alt) in enumerate(co.items(),1):C['cours']['327'][str(j)]={'fichier':k+'.png','alt':alt}
 C['fiches']['265']['1']={'fichier':'fiche_cercle.png','alt':co['cours_cercle']}
 ds={'notations':'Trois objets géométriques à nommer et un triangle RST avec deux côtés codés égaux et un angle droit en R.','milieu':'Segment AB de 6,4 cm sans milieu indiqué ; P hors du segment, avec AP et BP égaux à 4 cm.','cercle':'Cercle de centre O, rayon OA de 2,5 cm, diamètre BC et corde DE ; petit arc DE renforcé.','secantes':'Deux paires de droites sécantes : un angle droit est codé dans la paire 1, la paire 2 est oblique.','perpendiculaires':'Droite d inclinée, point A extérieur et point B sur d, sans les perpendiculaires demandées.','parallele':'Droite d et point P extérieur, parallèle par P à construire sans réponse dessinée.','disque':'Points O, P, Q et R avec distances OP 2,5 cm, OQ 3 cm et OR 4 cm, sans zone déjà coloriée.','croises':'Segment AB de 4 cm, centres des deux cercles de rayon 3 cm à construire ; aucun cercle ni intersection déjà tracés.','justifier':'Premier croquis avec deux angles droits codés ; second croquis avec deux droites se croisant en S hors du cadre de la feuille.','programme':'Rectangle ABCD de 6 cm sur 4 cm, à compléter par son milieu M et un cercle ; aucune réponse ajoutée.'}
 rs={'notations':'Réponses vertes : segment AB, droite CD, demi-droite EF ; RS égale RT et angle droit en R.','milieu':'Milieu M ajouté en vert sur AB ; AM et MB valent 3,2 cm et sont codés égaux. P reste hors du segment.','cercle':'Vocabulaire complété en vert : rayon OA, diamètre BC, corde DE et petit arc DE.','secantes':'Quatre angles droits repérés en vert pour la paire 1, perpendiculaire ; paire 2 sécante seulement.','perpendiculaires':'Deux perpendiculaires ajoutées en vert par A et par B, avec les deux angles droits codés sur d.','parallele':'Parallèle par P ajoutée en vert et droite auxiliaire perpendiculaire à d et à la parallèle, angles droits codés.','disque':'Disque de centre O et de rayon 3 cm colorié en vert, bord compris ; O, P et Q sont dans la zone, R dehors.','croises':'Deux cercles et intersections C et D ajoutés en vert ; AC, BC, AD et BD valent 3 cm.','justifier':'Conclusions vertes : d et e parallèles ; h et k sécantes en S, même si leur rencontre est hors du cadre.','programme':'Milieu M et cercle de centre A passant par M ajoutés en vert ; AM et MB valent 3 cm ; codes du rectangle complétés.'}
 for id,stem in {4497:'notations',4498:'milieu',4501:'cercle',4499:'secantes',4502:'perpendiculaires',4503:'parallele',4506:'disque',4508:'croises',4500:'justifier',4507:'programme'}.items():C['exercices'][str(id)]={str(j):{'fichier':stem+suf+'.png','alt':ds[stem] if j==1 else rs[stem]} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
 for k,(n,a) in {'8':('326_cours_codes','Deux segments marqués du même trait : même longueur ; un petit carré marque un angle droit'),'9':('326_cours_glisser','Équerre qui glisse contre une règle fixe : le bord reste parallèle à d et passe par P'),'10':('326_cours_disque','Un cercle, seulement le bord ; un disque, le bord et l’intérieur coloriés')}.items():C['cours']['327'][k]={'fichier':n+'.png','alt':a}
 for k,a in {4497:'Droite GH, segment KL et demi-droite MN nommés en vert',4498:'Segment CD de sept centimètres, milieu N vert à trois virgule cinq centimètres de chaque extrémité',4501:'Cercle de diamètre BC de six centimètres et rayon vert de trois centimètres',4499:'Deux droites qui ne se coupent jamais : parallèles',4502:'Deux perpendiculaires vertes à d, par B sur d et par A hors de d : elles sont parallèles',4503:'Deux droites vertes parallèles à d passant par P et par Q',4506:'Disque vert de rayon trois centimètres : S à l’intérieur, T à l’extérieur',4508:'Deux cercles de rayon deux centimètres dont les centres sont à cinq centimètres : aucun point commun',4500:'Deux droites m et p perpendiculaires à la même droite n, en vert : parallèles',4507:'Carré EFGH de quatre centimètres, milieu I de EF et cercle vert de centre I passant par E et F'}.items():C['exercices'][str(k)]['3']={'fichier':f'326_q4_{k}.png','alt':a}
 C['fiches']['265']['2']={'fichier':'326_cours_disque.png','alt':'Le cercle est le bord ; le disque comprend le bord et l’intérieur'}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
