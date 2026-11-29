"""Numération CE1 : unités de même taille, plaques quadrillées et rangs lisibles."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark';CURRENT='';SPECS={}
def n(x,y,t,c=B,size=18):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def fmt(v):return '1 000' if v==1000 else str(v)
def rec(kind,**kw):SPECS.setdefault(CURRENT,[]).append(dict(kind=kind,**kw))
def plaque(x,y,u=.14,c=B):
 L=[rect(x,y,10*u,10*u,c)]
 for j in range(1,10):
  L += [line(x+j*u,y,x+j*u,y+10*u,c),line(x,y+j*u,x+10*u,y+j*u,c)]
 rec('piece',value=100,x=x,y=y,w=10*u,h=10*u,unit=u,color=c)
 return L
def barre(x,y,u=.14,c=B):
 L=[rect(x,y,u,10*u,c)]
 for j in range(1,10):L += [line(x,y+j*u,x+u,y+j*u,c)]
 rec('piece',value=10,x=x,y=y,w=u,h=10*u,unit=u,color=c)
 return L
def cube(x,y,u=.14,c=B):
 rec('piece',value=1,x=x,y=y,w=u,h=u,unit=u,color=c)
 return [rect(x,y,u,u,c)]
def material(value,c=False,top=0,heading=None):
 C=value//100;D=value//10%10;U=value%10;assert 0<=value<1000
 L=[]
 if heading:L += [n(3.5,top+3.2,heading,B,20)]
 # Les pièces gardent la même unité graphique de 0,14 cm.
 for row,(word,count,kind) in enumerate([('Centaines',C,100),('Dizaines',D,10),('Unités',U,1)]):
  yy=top-row*5
  L += [n(3.5,yy+2,'Plaques de cent' if kind==100 else 'Barres de dix' if kind==10 else 'Cubes isolés',B,18)]
  for j in range(count):
   if kind==100:L+=plaque(.5+1.75*(j%4),yy-2.1*(j//4))
   elif kind==10:L+=barre(.8+.6*j,yy)
   else:L+=cube(1.1+.55*j,yy+.5)
  if c:
   # Pour les nombres à neuf centaines, la rangée basse reste dégagée.
   footer=yy-2.6 if kind==100 and count>4 else yy-1
   label=f'{count} '+('centaines' if kind==100 else 'dizaines' if kind==10 else 'unités')
   L += [n(3.5,footer,label,G,19)]
  elif count==0:
   # Ne pas annoncer un rang vide demandé : la collection est simplement vide.
   pass
 if c:L += [n(3.5,top-13,'Nombre : '+fmt(value),G,22)]
 rec('material',value=value,C=C,D=D,U=U,corr=c,top=top)
 return L
def table(value,c=False,title=None,y=0,known=False):
 L=[]
 if title:L += [n(3.6,y+3,title,B,18)]
 for j,word in enumerate(['Centaines','Dizaines','Unités']):
  x=j*2.4
  L += [n(x+1.2,y+1.65,word,B,16),rect(x,y-.65,2.4,1.3)]
  number='?' if not c and not known else str([value//100,value//10%10,value%10][j])
  L += [n(x+1.2,y,number,G if c else B,22)]
 rec('table',value=value,corr=c,known=known,y=y)
 return L
def singlematerial(value,c=False,heading=None):
 return pic(material(value,c,heading=heading))
def exchange():
 L=[n(3.5,3.1,'La même quantité',B,20)]+plaque(.2,0)
 for j in range(10):L+=barre(3+.32*j,0)
 L += [n(2.25,.7,'=',G,24),n(.9,-1.3,'1 centaine',G,18),n(4.55,-1.3,'10 dizaines',G,18),n(3.5,-3.1,'100 unités de chaque côté',G,18)]
 rec('exchange',hundreds=1,tens=10,total=100)
 return pic(L)
def zeros(c=True):
 L=[]
 for j,(value,title) in enumerate([(304,'Trois-cent-quatre'),(430,'Quatre-cent-trente')]):
  y=-8*j;L+=table(value,c,title,y)
  if c:L += [n(3.6,y-2.4,'Nombre : '+str(value),G,21)]
 return pic(L)
WORDS={73:'soixante-treize',81:'quatre-vingt-un',95:'quatre-vingt-quinze',
180:'cent-quatre-vingts',508:'cinq-cent-huit',790:'sept-cent-quatre-vingt-dix',1000:'mille',
215:'deux-cent-quinze',381:'trois-cent-quatre-vingt-un',600:'six-cents'}
def cards(values,c=False,letters=True):
 L=[]
 for j,v in enumerate(values):
  y=-5*j;L += [n(3.5,y+1.5,chr(65+j),B,18),n(3.5,y,fmt(v),B,23)]
  if c:L += [n(3.5,y-1.65,WORDS[v] if letters else str(v),G,17)]
 rec('cards',values=values,corr=c,letters=letters)
 return pic(L)
def thousand(c=False):
 L=[n(3.5,3,'Une plaque vaut 100 unités',B,18)]
 for j in range(10):L += plaque(.3+1.36*(j%5),-2*(j//5),.11)
 if c:L += [n(3.5,-3.7,'10 centaines',G,21),n(3.5,-5.5,'1 000 unités : mille',G,22)]
 rec('thousand',count=10,corr=c)
 return pic(L)
def band(values,known,y=0,c=False,title=None,step=1):
 L=[]
 if title:L += [n(3.5,y+2,title,B,18)]
 s=1.3
 for j,v in enumerate(values):
  x=.25+j*s
  L += [rect(x,y-.6,s,1.2),n(x+s/2,y,fmt(v) if c or j in known else '?',G if c and j not in known else B,17)]
 rec('band',values=values,known=known,y=y,corr=c,step=step)
 return L
def successor(c=False):
 L=band([397,398,399,400,401],[0,1,4],0,c,'Bande A')
 L+=band([598,599,600,601,602],[0,2,4],-5,c,'Bande B')
 for j,(a,b,mask) in enumerate([(799,800,1),(999,1000,0)]):
  yy=-10-4*j
  L += [n(1.7,yy,fmt(a) if c or mask!=0 else '?',G if c and mask==0 else B,22),
        n(3.5,yy,r'$\longrightarrow$',B,22),
        n(5.3,yy,fmt(b) if c or mask!=1 else '?',G if c and mask==1 else B,22)]
 rec('successor',corr=c,pairs=[(799,800),(999,1000)])
 return pic(L)
def byhundred(c=False):
 L=band([250,350,450,550,650],[0,1],0,c,'Ajouter une centaine',100)
 L+=band([125,225,325,425,525],[0],-5,c,'Départ : 125',100)
 if c:
  L += [n(3.5,-9,'De 0 à 1 000, de 100 en 100',G,17)]
  for j,v in enumerate(range(0,1100,100)):
   xx=.2+(j%6)*1.15;yy=-11-2*(j//6)
   L += [n(xx+.55,yy,fmt(v),G,16)]
 rec('byhundred',corr=c)
 return pic(L)
def dictation(c=False):
 L=[]
 for j,(v,title) in enumerate([(107,'Cent-sept'),(460,'Quatre-cent-soixante'),(902,'Neuf-cent-deux')]):
  y=-7*j;L+=table(v,c,title,y)
  if c:L += [n(3.6,y-2.3,'Nombre : '+str(v),G,21)]
 return pic(L)
def stocks(c=False):
 L=material(427,c,0,'Stock A')+material(472,c,-18,'Stock B')
 return pic(L)
def mistake(c=False):
 if c:return pic(material(405,True,heading='Quatre-cent-cinq'))
 L=[n(3.6,5,'Quatre-cent-cinq',B,20),n(3.6,3.2,'Noé écrit : 45',B,21)]
 L+=table(0,False,y=0)
 L += [n(3.6,-2.4,'Compléter les trois rangs',B,18)]
 rec('mistake',corr=False,wrong=45,target=405)
 return pic(L)

# Mise en page CE1 : police courante et espaces calculés entre groupes.
def n(x,y,t,c=B,size=10):
 return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.6f},{y:.6f}) {{{t}}};'
def material(value,c=False,top=0,heading=None):
 C=value//100;D=value//10%10;U=value%10
 assert 0<=value<1000
 L=[];unit=.10
 if heading:L+=[n(3.3,top+1.5,heading)]
 y=top
 for word,count,kind in [('Plaques de cent',C,100),('Barres de dix',D,10),('Cubes isolés',U,1)]:
  L+=[n(3.3,y+.65,word)]
  rows=max(1,(count+3)//4) if kind==100 else 1
  for j in range(count):
   if kind==100:L+=plaque(.55+1.45*(j%4),y-1.35*(j//4)-1,unit)
   elif kind==10:L+=barre(1.0+.52*j,y-1,unit)
   else:L+=cube(1.0+.52*j,y-.5,unit)
  bottom=y-1.35*(rows-1)-1
  if c:L+=[n(3.3,bottom-.45,f'{count} '+('centaines' if kind==100 else 'dizaines' if kind==10 else 'unités'),G)]
  y=bottom-1.5
 if c:L+=[n(3.3,y+.1,'Nombre : '+fmt(value),G,11)]
 rec('material',value=value,C=C,D=D,U=U,corr=c,top=top)
 return L
def table(value,c=False,title=None,y=0,known=False):
 L=[]
 if title:L+=[n(3.3,y+1.55,title)]
 for j,word in enumerate(['Centaines','Dizaines','Unités']):
  x=j*2.2
  L+=[n(x+1.1,y+.85,word),rect(x,y-.42,2.2,.84)]
  number='?' if not c and not known else str([value//100,value//10%10,value%10][j])
  L+=[n(x+1.1,y,number,G if c else B,12)]
 rec('table',value=value,corr=c,known=known,y=y)
 return L
def exchange():
 L=[n(3.2,1.8,'La même quantité')]+plaque(.2,0,.10)
 for j in range(10):L+=barre(3+.28*j,0,.10)
 L += [n(2.1,.5,'=',G,14),n(.7,-.6,'1 centaine',G),n(4.3,-.6,'10 dizaines',G),n(3.2,-1.5,'100 unités de chaque côté',G)]
 rec('exchange',hundreds=1,tens=10,total=100)
 return pic(L)
def zeros(c=True):
 L=[]
 for j,(value,title) in enumerate([(304,'Trois-cent-quatre'),(430,'Quatre-cent-trente')]):
  y=-3.8*j;L+=table(value,c,title,y)
  if c:L+=[n(3.3,y-1.1,'Nombre : '+str(value),G,11)]
 return pic(L)
def cards(values,c=False,letters=True):
 L=[]
 for j,v in enumerate(values):
  y=-2.1*j
  L += [n(.3,y,chr(65+j)),n(1.5,y,fmt(v),B,12)]
  if c:L += [n(3.3,y-.8,WORDS[v] if letters else str(v),G)]
 rec('cards',values=values,corr=c,letters=letters)
 return pic(L)
def thousand(c=False):
 L=[n(3.2,1.9,'Une plaque vaut 100 unités')]
 for j in range(10):L+=plaque(.3+1.3*(j%5),-1.65*(j//5),.10)
 if c:L += [n(3.2,-2.4,'10 centaines',G,11),n(3.2,-3.2,'1 000 unités : mille',G,11)]
 rec('thousand',count=10,corr=c)
 return pic(L)
def band(values,known,y=0,c=False,title=None,step=1):
 L=[]
 if title:L += [n(3.3,y+1.1,title)]
 s=1.3
 for j,v in enumerate(values):
  x=.05+j*s
  L += [rect(x,y-.4,s,.8),n(x+s/2,y,fmt(v) if c or j in known else '?',G if c and j not in known else B,10)]
 rec('band',values=values,known=known,y=y,corr=c,step=step)
 return L
def successor(c=False):
 L=band([397,398,399,400,401],[0,1,4],0,c,'Bande A')
 L+=band([598,599,600,601,602],[0,2,4],-2.8,c,'Bande B')
 for j,(a,b,mask) in enumerate([(799,800,1),(999,1000,0)]):
  yy=-5.2-1.6*j
  L += [n(1.3,yy,fmt(a) if c or mask!=0 else '?',G if c and mask==0 else B,12),n(3.3,yy,r'$\longrightarrow$',B,12),n(5.3,yy,fmt(b) if c or mask!=1 else '?',G if c and mask==1 else B,12)]
 rec('successor',corr=c,pairs=[(799,800),(999,1000)])
 return pic(L)
def byhundred(c=False):
 L=band([250,350,450,550,650],[0,1],0,c,'Ajouter une centaine',100)
 L+=band([125,225,325,425,525],[0],-2.8,c,'Départ : 125',100)
 if c:
  L+=[n(3.3,-4.4,'De 0 à 1 000, de 100 en 100',G)]
  for j,v in enumerate(range(0,1100,100)):
   L+=[n(.3+(j%6)*1.1,-5.4-(j//6),fmt(v),G)]
 rec('byhundred',corr=c)
 return pic(L)
def dictation(c=False):
 L=[]
 for j,(v,title) in enumerate([(107,'Cent-sept'),(460,'Quatre-cent-soixante'),(902,'Neuf-cent-deux')]):
  y=-3.5*j;L+=table(v,c,title,y)
  if c:L += [n(3.3,y-1.1,'Nombre : '+str(v),G,11)]
 return pic(L)
def stocks(c=False):
 return pic(material(427,c,0,'Stock A')+material(472,c,-11,'Stock B'))
def mistake(c=False):
 if c:return pic(material(405,True,heading='Quatre-cent-cinq'))
 L=[n(3.3,3.2,'Quatre-cent-cinq'),n(3.3,2.3,'Noé écrit : 45',B,12)]
 L+=table(0,False,y=0)
 L += [n(3.3,-1.2,'Compléter les trois rangs')]
 rec('mistake',corr=False,wrong=45,target=405)
 return pic(L)
INDICES={'A':(6,1,4),'B':(6,0,4)}
def indices(c=False):
 L=[]
 for j,(name,values) in enumerate(INDICES.items()):
  y=-3.4*j
  L+=[n(3.3,y+2.2,'Carte '+name)]
  for k,(count,word) in enumerate(zip(values,['centaines','dizaine','unités'])):
   label=f'{count}'+r'\\'+word if count else r'aucune\\dizaine'
   L+=[n(1.1+2.2*k,y+1.0,label)]
  value=100*values[0]+10*values[1]+values[2]
  for k,digit in enumerate([value//100,value//10%10,value%10]):
   L+=[rect(k*2.2,y-.72,2.2,.84),n(1.1+2.2*k,y-.3,str(digit) if c else '?',G if c else B,12)]
  rec('table',value=value,corr=c,known=False,y=y-.3)
 if c:L+=[n(3.3,-5.4,'Une unité ajoutée à A : 615',G,11)]
 rec('indices',values=INDICES,corr=c)
 return pic(L)

FIGURES={}
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('cours_materiel',lambda:singlematerial(368,True))
add('cours_echange',exchange)
add('cours_zeros',zeros)
add('cours_lecture',lambda:cards([73,81,95],True))
add('cours_mille',lambda:thousand(True))
add('cours_suite',lambda:pic(band([498,499,500,501],[0,1,2,3],0,True,'Une unité de plus à chaque pas')))
add('fiche_rangs',lambda:pic(table(368,True,'Trois-cent-soixante-huit')))
CASES={4957:lambda c:singlematerial(325,c),4958:dictation,4959:lambda c:cards([180,508,790,1000],c),
4960:lambda c:cards([215,381,600],c),4961:successor,4962:byhundred,4963:stocks,4964:thousand,4965:mistake}
for i,fn in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:add(f'ex{i}_{suffix}',lambda fn=fn,c=c:fn(c))
for c in (False,True):add('en10_indices' if not c else 'ex10_cor',lambda c=c:indices(c))
add('ex4957_ajouter_dizaine',lambda:singlematerial(335,True,'Une barre de plus'))
add('ex4963_stock_302',lambda:singlematerial(302,True,'Construire trois-cent-deux'))
M={'cours':{'371':{}},'fiches':{'309':{}},'exercices':{}}
alts=['Trois plaques de cent, six barres de dix et huit cubes isolés : 368, comptages complétés en vert.',
'Une plaque de cent équivaut à dix barres de dix : cent unités de chaque côté.',
'Tableaux de rangs pour 304 et 430, avec zéros placés dans deux colonnes différentes.',
'Cartes 73, 81 et 95 avec écritures en lettres complétées en vert.',
'Dix plaques de cent, comptées en deux rangées, réunissent mille unités.',
'Bande des nombres 498, 499, 500 et 501, une unité par intervalle.']
for j,name in enumerate(list(FIGURES)[:6],1):M['cours']['371'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['309']['1']={'fichier':'fiche_rangs.png','alt':'Tableau des centaines, dizaines et unités avec les chiffres 3, 6 et 8 placés en vert.'}
initials=['Collection de plaques de cent, de barres de dix et de cubes isolés à dénombrer.',
'Trois tableaux de rangs vides pour les nombres dictés, sans chiffres de réponse.',
'Cartes A à D : 180, 508, 790 et mille écrit en chiffres, à lire.',
'Trois cartes : 215, 381 et 600, à écrire en lettres.',
'Deux bandes de nombres de un en un, puis deux passages, avec cases à compléter.',
'Deux bandes de nombres de cent en cent avec valeurs manquantes.',
'Stocks A et B, organisés en plaques de cent, barres de dix et cubes isolés.',
'Plaques de cent disposées en deux rangées, sans total ni nombre de plaques affiché.',
'Nombre erroné 45 écrit par Noé et tableau des trois rangs à compléter.']
for i,alt in zip(CASES,initials):
 for pos,suffix in [(1,'enonce'),(2,'corrige')]:
  M['exercices'].setdefault(str(i),{})[str(pos)]={'fichier':f'ex{i}_{suffix}.png','alt':alt if pos==1 else 'Corrigé : '+alt+' Réponses ou comptages complétés en vert.'}
M['exercices']['4957']['3']={'fichier':'ex4957_ajouter_dizaine.png','alt':'Collection après ajout d’une barre : trois centaines, trois dizaines et cinq unités, soit 335.'}
M['exercices']['4963']['3']={'fichier':'ex4963_stock_302.png','alt':'Stock de 302 cubes : trois plaques de cent, aucune barre de dix et deux cubes isolés.'}
