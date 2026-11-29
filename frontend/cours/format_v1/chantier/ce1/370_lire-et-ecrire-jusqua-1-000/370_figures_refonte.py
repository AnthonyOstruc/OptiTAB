"""Prépare la source TikZ compacte et le plan de la chaîne, sans compilation implicite."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
p=D/'figures/figures.py'
t=p.read_text(encoding='utf-8')
# Garder le générateur d'origine en sauvegarde ; les fonctions compactes suivent.
cut=t.index('FIGURES={}\ndef add')
base=t[:cut]
override=r'''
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
'''
# Remplacer une seule fois, pour une réexécution reproductible depuis la sauvegarde.
original=D/'370_sauvegarde_avant_refonte_20261120/figures/figures.py'
t=original.read_text(encoding='utf-8')
cut=t.index('FIGURES={}\ndef add')
tail=t[cut:]
tail=tail[:tail.index("(Path(__file__).parent/'correspondance.json')")]
tail=tail.replace("add('ex4957_ajouter_dizaine'", "for c in (False,True):add('en10_indices' if not c else 'ex10_cor',lambda c=c:indices(c))\nadd('ex4957_ajouter_dizaine'")
p.write_text(t[:cut]+override+'\n'+tail,encoding='utf-8')
import importlib.util
spec=importlib.util.spec_from_file_location('fig370',p)
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
plan={'cours':{},'fiches':{},'exercices':{},'alt':{}}
for category in ['cours','fiches','exercices']:
 for ident,mapping in f.M[category].items():
  plan[category][ident]=[]
  for pos,entry in mapping.items():
   name=entry['fichier'][:-4]
   plan[category][ident].append(name)
   plan['alt'][name]=entry['alt']
plan['exercices']['nouveau-1']=['en10_indices','ex10_cor']
plan['alt']['en10_indices']='Cartes A et B donnant des indices par rang, avec tableaux à compléter sans réponse.'
plan['alt']['ex10_cor']='Cartes A et B complétées : 614 et 604 ; ajout d’une unité à A donnant 615, en vert.'
(D/'figures/plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(f.FIGURES),'figures et plan préparés sans publication.')
