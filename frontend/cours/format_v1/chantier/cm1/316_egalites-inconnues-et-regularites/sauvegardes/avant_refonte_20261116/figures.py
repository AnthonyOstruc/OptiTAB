# -*- coding: utf-8 -*-
from pathlib import Path
import json
FIGURES={};B='otNavy';G='otGreenDark'
def num(n):return f'{n:,}'.replace(',','~')
def node(x,y,t,c=B,small=False):return rf'\node[text={c}{",font=\\footnotesize" if small else ""}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=B,opt=''):return rf'\draw[{c},line width=1pt{","+opt if opt else ""}] ({a[0]:.7f},{a[1]:.7f})--({b[0]:.7f},{b[1]:.7f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!4,line width=.9pt] ({x:.7f},{y:.7f}) rectangle ({x+w:.7f},{y+h:.7f});'
def circle(x,y,r,c=B):return rf'\draw[{c},fill={c}!4,line width=.9pt] ({x:.7f},{y:.7f}) circle ({r});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def equality(course=False,corr=False):
 left,right,value=('12 + 8','17 + 3',20) if course else ('13 + 9','17 + 5',22)
 L=[node(2.7,1.6,'Deux expressions à comparer'),node(1.,.6,left),node(4.4,.6,right),node(2.7,.6,'$=$' if corr else r'$\stackrel{?}{=}$',G if corr else B)]
 for x in [1.,4.4]:L += [rect(x-.75,-1.2,1.5,.8,G if corr else B),node(x,-.8,str(value) if corr else '?',G if corr else B)]
 return pic(L)
def bar(total,known,corr=False):
 w=5.6*known/total;L=[node(2.8,1.6,'Total : '+str(total)),line((0,1.05),(5.6,1.05)),line((0,.93),(0,1.17)),line((5.6,.93),(5.6,1.17)),rect(0,-.35,w,.7),rect(w,-.35,5.6-w,.7,G if corr else B),node(w/2,0,str(known)),node((w+5.6)/2,0,str(total-known) if corr else '?',G if corr else B)]
 return pic(L)
def balls():
 L=[node(2.7,1.3,'Trois boules identiques : 21 g')]
 for x in [.5,1.9,3.3]:L += [circle(x,0,.36,G),node(x,0,'7',G)]
 L.append(node(2.7,-1.2,'Une boule : 7 g',G));return pic(L)
def program(course=False,corr=False):
 starts=[4] if course else [7,12];L=[node(2.7,1.4,'Deux étapes, dans cet ordre')]
 for j,a in enumerate(starts):
  vals=[a,a+3,(a+3)*5] if course else [a,a*3,a*3-5];ops=[r'$+3$',r'$\times5$'] if course else [r'$\times3$',r'$-5$'];y=-j*2.1
  for k,v in enumerate(vals):
   x=k*2.2;c=G if corr and k else B;L += [rect(x,y-.35,1.1,.7,c),node(x+.55,y,str(v) if corr or k==0 else '?',c)]
   if k<2:L += [line((x+1.2,y),(x+2.1,y),B,'->'),node(x+1.65,y+.6,ops[k])]
 return pic(L)
def sequences(course=False,corr=False,alternating=False):
 rows=[('A',[6,11,16,21],[26,31,36]),('B',[3,6,12,24],[48,96,192])] if course else [('A',[8,13,18,23],[28,33,38]),('B',[2,6,18,54],[162,486,1458])]
 if alternating:rows=[('Suite',[60,67,64,71,68,75,72],[79,76,83])]
 L=[]
 for j,(label,known,nexts) in enumerate(rows):
  y=-j*2.4;L.append(node(2.7,y+1.,label+' : '+' ; '.join(map(str,known))))
  for k,v in enumerate(nexts):x=k*1.9;L += [rect(x,y-.35,1.6,.7,G if corr else B),node(x+.8,y,num(v) if corr else '?',G if corr else B)]
 if alternating and corr:L.append(node(2.7,-1.4,'Ajouter 7, puis retirer 3',G))
 return pic(L)
def symbols(corr=False):
 L=[node(2.3,1.6,'Un même symbole, une même valeur')]
 for y,count,total in [(0,2,22),(-1.8,1,15)]:
  for j in range(count):
   x=.5+j*1.2;c=G if corr else B;L.append(rf'\draw[{c},fill={c}!4,line width=.9pt] ({x-.42:.7f},{y-.28:.7f})--({x+.42:.7f},{y-.28:.7f})--({x:.7f},{y+.45:.7f})--cycle;');L.append(node(x,y,'9' if corr else '?',c))
  L.append(node(1.1,y,'+'))
  if count==2:L += [node(2.3,y,'+'),node(2.9,y,'4'),node(3.65,y,'='),node(4.35,y,str(total))]
  else:L += [circle(1.7,y,.34,G if corr else B),node(1.7,y,'6' if corr else '?',G if corr else B),node(2.5,y,'='),node(3.2,y,str(total))]
 return pic(L)
def price(corr=False):
 L=[node(2.7,1.3,'Boîtes et forfait de livraison'),rect(0,-.5,5.4,1.),node(2.7,0,'N boîtes à 9 euros chacune'),node(2.7,-1.3,'Livraison : 5 euros, une seule fois'),rect(.1,-3.,5.2,.9,G if corr else B),node(2.7,-2.55,r'$(N\times9)+5$ euros' if corr else 'Prix livré : ?',G if corr else B)]
 return pic(L)
def weighing(corr=False):
 L=[node(2.6,1.5,'B : une boîte ; S : le sac')]
 for j,(n,total) in enumerate([(2,38),(1,24)]):
  y=-j*1.9
  for x in ([0,1.35] if n==2 else [1.35]):L += [rect(x,y-.35,.9,.7,G if corr else B),node(x+.45,y,'14' if corr else 'B',G if corr else B),node(x+1.12,y,'+')]
  x=3.1;L += [circle(x,y,.35,G if corr else B),node(x,y,'10' if corr else 'S',G if corr else B),node(x+.75,y,'='),node(x+1.5,y,str(total)+' g')]
 if corr:L.append(node(2.6,-3.4,'Trois boîtes et le sac : 52 g',G))
 return pic(L)
def matches(corr=False):
 L=[node(2.2,1.3,'Des carrés avec un côté commun')]
 for row,n in enumerate([4,5,6] if corr else [1,2,3]):
  y=-row*1.6;L.append(node(-1.25,y+.325,f'Étape {n}',B,True))
  for j in range(n):
   c=G if corr and j>=3 else B;L += [line((j*.65,y),((j+1)*.65,y),c),line((j*.65,y+.65),((j+1)*.65,y+.65),c)]
  for j in range(n+1):L.append(line((j*.65,y),(j*.65,y+.65),G if corr and j>3 else B))
  if corr:L.append(node(n*.65+.75,y+.325,str(3*n+1),G))
 return pic(L)
def tiles():
 L=[node(2.7,1.3,'Ajouter une colonne de deux carreaux')]
 for j,n in enumerate([1,2,3]):
  center=[.5,2.5,4.9][j];L.append(node(center,.65,f'Étape {n}',B,True))
  for a in range(n):
   for b in range(2):L.append(rect(center-n*.25+a*.5,-b*.5-.45,.45,.45,G if a==n-1 else B))
  L.append(node(center,-1.5,str(n*2),G))
 return pic(L)
def points(course=False,corr=False):
 stages=[1,2,3] if course or not corr else [4,5,6];L=[node(2.8,1.3,'Une nouvelle ligne à chaque étape')]
 for j,n in enumerate(stages):
  cx=[.5,2.6,5.1][j];L.append(node(cx,.65,f'Étape {n}',B,True));count=0
  for row in range(n):
   m=row+2 if course else row+1
   for k in range(m):
    x=cx+(k-(m-1)/2)*.3;y=-row*.3;c=G if corr and row>=3 else B;L.append(rf'\fill[{c}] ({x:.7f},{y:.7f}) circle (2pt);');count+=1
  if corr:L.append(node(cx,-2.2 if not course else -1.4,str(count),G))
 return pic(L)
C={'cours':{'317':{}},'exercices':{}}
def put(cat,eid,pos,key,t,alt):FIGURES[key]=t;C[cat].setdefault(str(eid),{})[str(pos)]={'fichier':key+'.png','alt':alt}
for j,(name,t,alt) in enumerate([
 ('egalite',equality(True,True),'Douze plus huit et dix-sept plus trois, deux côtés valant vingt en vert'),
 ('inconnue',bar(22,5,True),'Tout vingt-deux partagé en cinq connus et dix-sept inconnus trouvés en vert'),
 ('symboles',balls(),'Trois boules identiques de masse totale vingt et un grammes, sept grammes chacune en vert'),
 ('programme',program(True,True),'Programme ajouter trois puis multiplier par cinq, départ quatre intermédiaire sept résultat trente-cinq en vert'),
 ('suites',sequences(True,True),'Suites six onze seize vingt et un et trois six douze vingt-quatre, trois termes suivants complétés en vert'),
 ('carreaux',tiles(),'Deux rangées, une deux puis trois colonnes, deux quatre et six carreaux, nouvelle colonne et totaux verts'),
 ('points',points(True,True),'Lignes de deux puis trois puis quatre points, totaux deux cinq et neuf en vert')],1):put('cours',317,j,'316_cours_'+name,t,alt)
for eid,name,en,co,alt in [
 (4347,'egalite',equality(),equality(corr=True),'Deux expressions treize plus neuf et dix-sept plus cinq à comparer'),
 (4348,'inconnue',bar(350,128),bar(350,128,True),'Tout trois cent cinquante partagé en cent vingt-huit connus et une partie manquante'),
 (4350,'programme',program(),program(corr=True),'Programme multiplier par trois puis retirer cinq, départs sept et douze'),
 (4351,'suites',sequences(),sequences(corr=True),'Suite huit treize dix-huit vingt-trois et suite deux six dix-huit cinquante-quatre, trois termes à ajouter'),
 (4354,'alternance',sequences(alternating=True),sequences(corr=True,alternating=True),'Suite soixante soixante-sept soixante-quatre soixante et onze soixante-huit soixante-quinze soixante-douze'),
 (4355,'symboles',symbols(),symbols(True),'Deux triangles et quatre donnent vingt-deux, un triangle et un cercle donnent quinze'),
 (4357,'prix',price(),price(True),'N boîtes de neuf euros et cinq euros de livraison fixe, prix livré à représenter'),
 (4358,'pesees',weighing(),weighing(True),'Deux boîtes et un sac pèsent trente-huit grammes, une boîte et le même sac vingt-quatre'),
 (4359,'allumettes',matches(),matches(True),'Carrés d’allumettes accolés partageant un côté, trois premières étapes et trois étapes suivantes'),
 (4360,'points',points(),points(corr=True),'Motifs triangulaires de points, une ligne supplémentaire plus longue d’un point à chaque étape')]:
 put('exercices',eid,1,'316_'+name+'_enonce',en,alt+', sans réponse ajoutée')
 put('exercices',eid,2,'316_'+name+'_corrige',co,alt+', complété en vert')
(Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
