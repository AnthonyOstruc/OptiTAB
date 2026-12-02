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
def balance_fig(title,left,right,caption,tilt=0.0):
 L=[node(2.5,2.45,title)]
 L.append(r'\filldraw[otNavy,fill=otNavy!12,line width=.9pt] (2.5,1.35)--(2.2,0.2)--(2.8,0.2)--cycle;')
 yl,yr=1.35+tilt,1.35-tilt
 L.append(line((0,yl),(5,yr),B))
 for x,y,txt in [(.5,yl,left),(4.5,yr,right)]:
  L.append(line((x,y),(x,y-.4),B))
  L.append(rf'\draw[otNavy,fill=otNavy!6,line width=.9pt] ({x-.85:.2f},{y-.4:.2f}) rectangle ({x+.85:.2f},{y-1.0:.2f});')
  L.append(node(x,y-.7,txt))
 L.append(node(2.5,-.45,caption,G))
 return pic(L)
def flow_h(title,values,ops,caption='',colors=None):
 L=[node(1.6*(len(values)-1)/2+.45,1.25,title)]
 for j,v in enumerate(values):
  x=j*1.9;c=(colors[j] if colors else (G if j else B))
  L += [rect(x,-.35,1.0,.7,c),node(x+.5,0,v,c)]
  if j<len(values)-1:L += [line((x+1.1,0),(x+1.8,0),B,'->'),node(x+1.45,.55,ops[j],B,True)]
 if caption:L.append(node(1.9*(len(values)-1)/2+.5,-1.0,caption,G))
 return pic(L)
def table_fig(title,head,rows,caption=''):
 n=len(head);L=[node((n-1)*.75,1.0,title)]
 for j,h in enumerate(head):L.append(node(j*1.5,.35,h,B,True))
 L.append(line((-.6,.05),((n-1)*1.5+.6,.05)))
 for i,r in enumerate(rows):
  for j,v in enumerate(r):L.append(node(j*1.5,-.4-i*.6,v,G if j else B))
 if caption:L.append(node((n-1)*.75,-.6-len(rows)*.6,caption,G))
 return pic(L)
def sauts316(title,vals,jumps,caption):
 xs=[k*1.5 for k in range(len(vals))];W=xs[-1];L=[node(W/2,1.75,title)]
 L.append(line((-.3,0),(W+.4,0),B,'->'))
 for x,v in zip(xs,vals):L.append(line((x,-.1),(x,.1),B));L.append(node(x,-.4,v,B,True))
 for k in range(len(vals)-1):
  a,b=xs[k],xs[k+1]
  L.append(rf'\draw[{G},line width=.9pt,->] ({a+.06:.3f},.15) .. controls ({a+.3:.3f},.75) and ({b-.3:.3f},.75) .. ({b-.06:.3f},.15);')
  L.append(node((a+b)/2,.9,jumps[k],G,True))
 L.append(node(W/2,-1.0,caption,G))
 return pic(L)
def rang_fig(title,a_txt,b_txt,arrow_txt,caption):
 L=[node(2.6,1.35,title),line((0,0),(5.2,0),G,'->'),node(0,-.4,a_txt,B),node(5.2,-.4,b_txt,G),node(2.6,.4,arrow_txt,G)]
 L.append(node(2.6,-1.0,caption,G))
 return pic(L)
def objets_fig(title,groups,caption):
 L=[node(2.6,1.3,title)];x=0
 for kind,val,count in groups:
  for k in range(count):
   if kind=='B':L += [rect(x,-.35,.8,.7,G),node(x+.4,0,str(val),G)]
   else:L.append(rf'\draw[{G},fill={G}!4,line width=.9pt] ({x+.4:.3f},0) circle (.36);');L.append(node(x+.4,0,str(val),G))
   x+=1.0
 L.append(node(2.6,-1.0,caption,G))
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
for pos,name,fig,alt in [
 (8,'balance_penche',balance_fig(r'Deux côtés différents : la balance penche',r'$8\times4$',r'$40-7$','32 et 33 : on ne peut pas écrire le signe égal',.35),'Balance qui penche : huit fois quatre vaut trente-deux à gauche, quarante moins sept vaut trente-trois à droite'),
 (9,'tableau_lettre',table_fig(r'Prix livré : $(N\times9)+5$',['N boîtes','1','2','3','4'],[['Prix (€)','14','23','32','41']]),'Tableau du prix livré pour une, deux, trois et quatre boîtes : quatorze, vingt-trois, trente-deux, quarante et un euros'),
 (10,'sauts_suite',sauts316('Suite A : ajouter 5',['6','11','16','21','26'],['+ 5','+ 5','+ 5','+ 5'],'Chaque saut ajoute 5'),'Ligne de six à vingt-six avec des sauts de cinq'),
 (11,'remonter',flow_h('Remonter : opérations contraires',['35','7','4'],[r'$\div5$',r'$-3$'],'Le départ était 4',[B,G,G]),'Remonter le programme : trente-cinq divisé par cinq donne sept, moins trois donne quatre')]:put('cours',317,pos,'316_cours_'+name,fig,alt)
for eid,name,fig,alt in [
 (4347,'4347_q4',balance_fig('Une balance en équilibre',r'$25+17$',r'? + 20','42 de chaque côté : le nombre caché vaut 22'),'Balance équilibrée : vingt-cinq plus dix-sept à gauche, un nombre caché plus vingt à droite, le nombre vaut vingt-deux'),
 (4348,'4348_q4',bar(600,245,True),'Tout six cents partagé en deux cent quarante-cinq connus et trois cent cinquante-cinq trouvés en vert'),
 (4350,'4350_q4',flow_h('Remonter le programme',['70','75','25'],[r'$+5$',r'$\div3$'],'Le départ était 25',[B,G,G]),'Remonter : soixante-dix plus cinq donne soixante-quinze, divisé par trois donne vingt-cinq'),
 (4351,'4351_q4',rang_fig('Du rang 1 au rang 10','rang 1 : 8','rang 10 : 53',r'9 ajouts de 5 : $9\times5=45$',r'$8+45=53$'),'Flèche du premier rang, huit, au dixième rang, cinquante-trois, avec neuf ajouts de cinq'),
 (4354,'4354_q4',flow_h('Continuer l’alternance',['72','79','76','83','80'],['+ 7','− 3','+ 7','− 3'],'Le 11e terme est 80',[B,G,G,G,G]),'Suite soixante-douze, soixante-dix-neuf, soixante-seize, quatre-vingt-trois, quatre-vingts, en alternant plus sept et moins trois'),
 (4355,'4355_q4',objets_fig('Trois carrés identiques : 27',[('B',9,3)],'Un carré vaut 9 ; le losange vaut 13 − 9 = 4'),'Trois carrés de valeur neuf font vingt-sept ; le losange vaut quatre'),
 (4357,'4357_q4',table_fig(r'Prix livré : $(N\times9)+5$',['N','5','6','8','10'],[['Prix (€)','50','59','77','95']],'95 € pour 10 boîtes'),'Tableau du prix livré pour cinq, six, huit et dix boîtes : cinquante, cinquante-neuf, soixante-dix-sept et quatre-vingt-quinze euros'),
 (4358,'4358_q4',objets_fig('Cinq boîtes et deux sacs',[('B',14,5),('S',10,2)],r'$5\times14+2\times10=90$ g'),'Cinq boîtes de quatorze grammes et deux sacs de dix grammes, total quatre-vingt-dix grammes'),
 (4359,'4359_q4',rang_fig('Combien de carrés avec 46 allumettes ?','1 carré : 4','? carrés : 46',r'$46-4=42$ ; $42\div3=14$ ajouts','15 carrés accolés'),'Flèche de quatre allumettes pour un carré à quarante-six allumettes : quatorze ajouts de trois, quinze carrés'),
 (4360,'4360_q4',flow_h('Étapes 6, 7 et 8',['21','28','36'],['+ 7','+ 8'],'36 points à l’étape 8',[B,G,G]),'Vingt et un points à l’étape six, plus sept, vingt-huit, plus huit, trente-six')]:put('exercices',eid,3,'316_'+name,fig,alt)
C['fiches']={'255':{'1':{'fichier':'316_cours_balance_penche.png','alt':'Balance qui penche quand les deux côtés ne sont pas égaux'},'2':{'fichier':'316_cours_programme.png','alt':'Programme ajouter trois puis multiplier par cinq'}}}
if __name__ == '__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
