# -*- coding: utf-8 -*-
from pathlib import Path
import json
FIGURES={};B='otNavy';G='otGreenDark'
def num(n):return f'{n:,}'.replace(',','~')
def node(x,y,t,c=B,small=False):return rf'\node[text={c}{",font=\\footnotesize" if small else ""}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=B,opt=''):return rf'\draw[{c},line width=1pt{","+opt if opt else ""}] ({a[0]:.7f},{a[1]:.7f})--({b[0]:.7f},{b[1]:.7f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!4,line width=.9pt] ({x:.7f},{y:.7f}) rectangle ({x+w:.7f},{y+h:.7f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def product(a,b,corr=False):
 n=len(str(a*b));xs=[j*.75 for j in range(n)];center=xs[-1]/2;L=[node(center,3.0,f'{num(a)} $\\times$ {num(b)}'),node(center,2.3,('Retenues reportées' if b<10 else 'Produits partiels') if corr else 'À compléter')]
 for x,h in zip(xs,['CM','DM','M','C','D','U'][-n:]):L.append(node(x,1.6,h))
 def digits(v,y,c):
  for j,d in enumerate(str(v)):L.append(node(xs[n-len(str(v))+j],y,d,c))
 if b<10 and corr:
  A=list(map(int,str(a).zfill(n)));carry=0;incoming=[0]*n
  for j in range(n-1,-1,-1):
   carry=(A[j]*b+carry)//10
   if j:incoming[j-1]=carry
  for j,v in enumerate(incoming):
   if v:L.append(node(xs[j],1.,str(v),G,True))
 digits(a,.3,B);digits(b,-.5,B);L += [node(-.6,-.5,r'$\times$'),line((-.5,-1.05),(xs[-1]+.45,-1.05))]
 if not corr:L.append(node(center,-1.75,'?'));return pic(L)
 if b<10:digits(a*b,-1.75,G);return pic(L)
 for j,d in enumerate(reversed(str(b))):
  factor=int(d)*10**j;y=-1.7-j*.8;digits(a*factor,y,G);L.append(node(-1.3,y,rf'$\times {num(factor)}$',B,True))
 bottom=-1.7-(len(str(b))-1)*.8
 L += [node(-.55,bottom,'+'),line((-.5,bottom-.5),(xs[-1]+.45,bottom-.5))];digits(a*b,bottom-1.1,G)
 return pic(L)
def groups(count,value,corr=False):
 L=[node(2.6,1.3,f'{count} groupes égaux')]
 for j in range(count):
  x=(j%3)*1.8;y=-(j//3)*1.2;L += [rect(x,y-.35,1.4,.7),node(x+.7,y,str(value))]
 if corr:L.append(node(2.6,-((count-1)//3)*1.2-1.3,'Total : '+num(count*value),G))
 return pic(L)
def place(a,power,corr=False):
 n=len(str(a*10**power));L=[node((n-1)*.45,2.6,f'{a} $\\times$ {num(10**power)}')]
 for j,h in enumerate(['CM','DM','M','C','D','U'][-n:]):L.append(node(j*.9,1.8,h))
 for j,d in enumerate(str(a)):
  x=(n-len(str(a))+j)*.9;L.append(node(x,.9,d));L.append(line((x,.55),(x-power*.9,-.5),B,'->'))
 for j,d in enumerate(str(a*10**power)):L.append(node(j*.9,-.9,d if corr else '?',G if corr else B))
 return pic(L)
def doubles(a,corr=False):
 L=[node(3.,1.3,'Trois doubles successifs')]
 for j in range(4):
  x=j*1.7;c=G if corr and j else B;L += [rect(x,-.35,1.0,.7,c),node(x+.5,0,str(a*2**j) if corr or j==0 else '?',c)]
  if j<3:L += [line((x+1.1,0),(x+1.6,0),B,'->'),node(x+1.35,.65,r'$\times2$',B,True)]
 return pic(L)
def split(corr=False):
 L=[node(2.6,1.4,'Treize lots de vingt-huit')]
 for j,(count,value) in enumerate([(10,280),(3,84)]):
  y=-j*1.8;L += [rect(0,y-.4,5.2,.8),node(1.6,y,f'{count} lots de 28'),node(4.4,y,str(value) if corr else '?',G if corr else B)]
 if corr:L.append(node(2.6,-3.2,'Total : 364',G))
 return pic(L)
def compare(value,count,corr=False,names=('Noé','Lina')):
 w=5.6/count;L=[node(2.8,1.3,names[0]+' : un groupe'),rect(0,-.35,w,.7),node(w/2,0,str(value)),node(2.8,-1.3,names[1]+f' : {count} groupes')]
 for j in range(count):L += [rect(j*w,-2.8,w,.7),node((j+.5)*w,-2.45,str(value))]
 if corr:L += [node(2.8,-3.9,names[1]+' : '+num(value*count),G),node(2.8,-4.6,'Ensemble : '+num(value*(count+1)),G)]
 return pic(L)
def matrix(corr=False,course=False):
 rows=['Tee-shirt A','Tee-shirt B'] if course else ['Eau','Jus','Lait','Thé'];cols=['Pantalon 1','Pantalon 2','Pantalon 3'] if course else ['Fromage','Œuf','Poulet'];L=[node(1.8,2.0,'Chaque ligne rencontre chaque colonne')]
 for j,c in enumerate(cols):L.append(node(j*1.8,1.1,c,B,True))
 for i,r in enumerate(rows):
  y=-i*.8;L.append(node(-1.9,y,r,B,True))
  for j,c in enumerate(cols):
   L.append(rect(j*1.8-.8,y-.35,1.6,.7))
   if corr:L.append(node(j*1.8,y,str(i*3+j+1),G))
 if corr:
  y=-(len(rows)-1)*.8-1.2;L.append(node(1.8,y,f'{len(rows)*3} couples différents',G))
  if not course:L.append(node(1.8,y-.7,'Avec un fruit : 24 formules',G))
 return pic(L)
def order(corr=False):
 L=[node(2.6,1.3,'Deux catégories de boîtes')]
 for j,(text,value) in enumerate([('18 boîtes de 125 feutres',2250),('24 boîtes de 36 crayons',864)]):
  y=-j*1.9;L += [node(2.6,y+.3,text),rect(1.4,y-1.,2.4,.7,G if corr else B),node(2.6,y-.65,num(value) if corr else '?',G if corr else B)]
 if corr:L += [node(2.6,-4.1,'Total : 3~114 objets',G),node(2.6,-4.8,'Au-delà de 3~000 : 114 objets',G)]
 return pic(L)
def constant(corr=False):
 L=[node(2.6,1.3,'Deux transformations des facteurs')]
 for j,t in enumerate([r'$24\times35$',r'$12\times70$']):
  y=-j*1.4;L += [node(1.2,y,t),node(2.7,y,'='),rect(3.2,y-.35,1.6,.7,G if corr else B),node(4,y,'840' if corr else '?',G if corr else B)]
 if corr:L.append(node(2.6,-2.9,r'$48\times70=3\,360$',G))
 return pic(L)
C={'cours':{'315':{}},'exercices':{}}
def put(cat,eid,pos,name,t,alt):FIGURES[name]=t;C[cat].setdefault(str(eid),{})[str(pos)]={'fichier':name+'.png','alt':alt}
for j,(name,t,alt) in enumerate([
 ('groupes',groups(4,32,True),'Quatre groupes de trente-deux craies, total cent vingt-huit en vert'),
 ('rangs',place(34,2,True),'Multiplication de trente-quatre par cent, les dizaines deviennent milliers et les unités deviennent centaines, trois mille quatre cents en vert'),
 ('doubles',doubles(26,True),'Trois doubles de vingt-six, cinquante-deux puis cent quatre puis deux cent huit en vert'),
 ('simple',product(376,4,True),'Multiplication posée trois cent soixante-seize par quatre, retenues et résultat mille cinq cent quatre en vert'),
 ('double',product(326,24,True),'Multiplication posée trois cent vingt-six par vingt-quatre, produits partiels mille trois cent quatre et six mille cinq cent vingt, total sept mille huit cent vingt-quatre'),
 ('zero',product(512,203,True),'Multiplication posée cinq cent douze par deux cent trois, produits partiels par trois par zéro et par deux cents, résultat cent trois mille neuf cent trente-six en vert'),
 ('comparaison',compare(124,4,True,('Rayon A','Rayon B')),'Un rayon de cent vingt-quatre livres et un autre de quatre groupes égaux, quatre cent quatre-vingt-seize pour le second en vert'),
 ('choix',matrix(True,True),'Tableau des deux tee-shirts et trois pantalons, six couples repérés en vert')],1):put('cours',315,j,'314_cours_'+name,t,alt)
for eid,name,en,co,alt in [
 (4318,'groupes',groups(6,24),groups(6,24,True),'Six sachets égaux de vingt-quatre perles'),
 (4319,'rangs',place(13,1),place(13,1,True),'Tableau des rangs pour treize multiplié par dix'),
 (4321,'doubles',doubles(23),doubles(23,True),'Trois doubles successifs de vingt-trois'),
 (4320,'simple',product(548,6),product(548,6,True),'Multiplication en colonnes de cinq cent quarante-huit par six'),
 (4323,'distribution',split(),split(True),'Treize lots de vingt-huit séparés en dix lots et trois lots'),
 (4326,'comparaison',compare(146,3),compare(146,3,True),'Noé cent quarante-six cartes et Lina trois groupes de même taille'),
 (4329,'choix',matrix(),matrix(True),'Tableau de quatre boissons croisées avec trois sandwiches'),
 (4327,'commande',order(),order(True),'Deux catégories, dix-huit boîtes de cent vingt-cinq feutres et vingt-quatre boîtes de trente-six crayons'),
 (4331,'conserver',constant(),constant(True),'Produits vingt-quatre fois trente-cinq et douze fois soixante-dix à comparer')]:
 put('exercices',eid,1,'314_'+name+'_enonce',en,alt+', sans valeur réponse ajoutée')
 put('exercices',eid,2,'314_'+name+'_corrige',co,alt+', réponses complétées en vert')
for j,(a,b) in enumerate([(427,36),(684,207)],1):
 for corr in [False,True]:put('exercices',4322,j+2 if corr else j,f'314_pose_{j}_'+('corrige' if corr else 'enonce'),product(a,b,corr),f'Multiplication {a} par {b}, '+('produits partiels et résultat verts' if corr else 'opérandes seuls et résultat à chercher'))
(Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
