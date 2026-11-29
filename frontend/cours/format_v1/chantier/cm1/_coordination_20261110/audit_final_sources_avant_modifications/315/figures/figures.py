# -*- coding: utf-8 -*-
from pathlib import Path
import json
FIGURES={};B='otNavy';G='otGreenDark'
def num(n):return f'{n:,}'.replace(',','~')
def node(x,y,t,c=B,small=False):return rf'\node[text={c}{",font=\\footnotesize" if small else ""}] at ({x:.7f},{y:.7f}) {{{t}}};'
def line(a,b,c=B,opt=''):return rf'\draw[{c},line width=1pt{","+opt if opt else ""}] ({a[0]:.7f},{a[1]:.7f})--({b[0]:.7f},{b[1]:.7f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!4,line width=.9pt] ({x:.7f},{y:.7f}) rectangle ({x+w:.7f},{y+h:.7f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def sharing(total,parts,corr=False):
 q=total//parts;L=[node(2.7,1.5,f'{total} jetons, {parts} parts égales')]
 for j in range(parts):
  x=j*1.15;L += [rect(x,-.35,.95,.7,G if corr else B),node(x+.475,0,str(q) if corr else '?',G if corr else B)]
 L += [node(2.7,-1.4,f'Paquets de {parts} jetons : '+(str(q) if corr else '?'),G if corr else B)]
 if corr and total==30:L.append(node(2.7,-2.2,'Avec 32 : 6 par part et reste 2',G))
 return pic(L)
def division_steps(a,d):
 text=str(a);i=0;p=int(text[0])
 while p<d and i<len(text)-1:i+=1;p=p*10+int(text[i])
 steps=[]
 while True:
  q,r=divmod(p,d);steps.append((p,q,q*d,r,i))
  if i==len(text)-1:break
  i+=1;p=r*10+int(text[i])
 return steps
def division(a,d,corr=False):
 text=str(a);n=len(text);sep=n*.65+.2;q,r=divmod(a,d);L=[node((sep+1)/2,1.4,'Division posée')]
 def digits(s,end,y,c):
  for j,v in enumerate(str(s)):L.append(node((end-len(str(s))+1+j)*.65,y,v,c))
 digits(a,n-1,0,B);L += [line((sep,.5),(sep,-1.6)),line((sep,-.55),(sep+max(1.3,len(str(q))*.5+.45),-.55)),node(sep+.6,0,str(d))]
 if not corr:L += [node(sep+.7,-1.1,'?'),node((sep+1)/2,-2.25,'Quotient et reste à trouver')];return pic(L)
 for j,v in enumerate(str(q)):L.append(node(sep+.45+j*.5,-1.1,v,G))
 steps=division_steps(a,d)
 for j,(p,digit,product,rem,end) in enumerate(steps):
  y=-.8-j*1.55;digits(product,end,y,G)
  start=end-len(str(product))+1;L += [node(start*.65-.45,y,'$-$',G),line(((end-len(str(p))+1)*.65-.25,y-.35),(end*.65+.25,y-.35))]
  if j<len(steps)-1:digits(str(rem)+text[end+1],end+1,y-.8,G)
  else:digits(rem,end,y-.8,G)
 y=-.8-(len(steps)-1)*1.55-1.9
 L += [node((sep+1)/2,y,rf'${num(a)}={d}\times{num(q)}+{r}$',G),node((sep+1)/2,y-.7,rf'$0\leq {r}<{d}$',G)]
 return pic(L)
def multiples(corr=False):
 L=[node(2.4,1.3,'Avancer de neuf en neuf')]
 for j in range(1,6):L += [node(1.,-(j-1)*.8,rf'$9\times{j}$'),node(2.4,-(j-1)*.8,'='),node(3.7,-(j-1)*.8,str(9*j) if corr else '?',G if corr else B)]
 if corr:L.append(node(2.4,-4.5,'63 < 65 < 72',G))
 return pic(L)
def divisors(corr=False):
 L=[node(2.1,1.8,'Diviser 96 : chercher un reste nul'),node(.1,.9,'Diviseur'),node(2.1,.9,'Quotient'),node(4.1,.9,'Reste'),line((-.55,.45),(4.65,.45))]
 for j in range(1,11):
  y=-(j-1)*.65;q,r=divmod(96,j);L += [node(.1,y,str(j)),node(2.1,y,str(q) if corr else '?',G if corr else B),node(4.1,y,str(r) if corr else '?',G if corr else B)]
 if corr:L.append(node(2.1,-7.1,'Diviseurs : 1, 2, 3, 4, 6, 8',G))
 return pic(L)
def halves(a,corr=False):
 L=[node(2.7,1.3,'Deux moitiés pour un quart')]
 for j,v in enumerate([a,a//2,a//4]):
  x=j*2.2;c=G if corr and j else B;L += [rect(x,-.35,1.1,.7,c),node(x+.55,0,str(v) if corr or j==0 else '?',c)]
  if j<2:L += [line((x+1.2,0),(x+2.1,0),B,'->'),node(x+1.65,.6,r'$\div2$')]
 return pic(L)
def boxes(a,d,corr=False):
 q,r=divmod(a,d);cols=d//2;L=[node(2.2,1.5,f'{a} objets ; {d} places par boîte'),rect(0,-1.4,4.4,2.)]
 for j in range(d):
  x=.55+(j%cols)*3.3/(cols-1);y=.05-(j//cols)*.9;fill=G if corr and j<r else 'white';c=G if corr and j<r else B
  L.append(rf'\draw[{c},fill={fill},line width=.9pt] ({x:.7f},{y:.7f}) circle (.22);')
 if corr:L += [node(2.2,2.3,f'Dernière boîte : {r} objets',G),node(2.2,-2.4,f'{q} boîtes complètes ; reste {r}',G),node(2.2,-3.2,f'Tout emporter : {q+(r>0)} boîtes',G),node(2.2,-4.,f'Pour compléter : {d-r if r else 0} objets',G)]
 return pic(L)
def kits(corr=False,course=False):
 rows=[('Sachets',7,1),('Rouges',29,4),('Bleus',31,5)] if course else [('Fils',11,1),('Rouges',58,6),('Bleues',47,4),('Vertes',35,3)]
 L=[node(2.3,2.,'Stocks et besoins pour une fabrication')]
 for x,h in [(0,'Ressource'),(1.9,'Stock'),(3.2,'Besoin'),(4.7,'Limite')]:L.append(node(x,1.,h,B,True))
 L.append(line((-.7,.5),(5.3,.5)))
 for j,(name,stock,need) in enumerate(rows):
  y=-j*.9
  for x,v in [(0,name),(1.9,str(stock)),(3.2,str(need))]:L.append(node(x,y,v))
  L.append(node(4.7,y,str(stock//need) if corr else '?',G if corr else B))
 if corr:L.append(node(2.3,-len(rows)*.9-.4,'Maximum : '+str(min(s//b for _,s,b in rows)),G))
 return pic(L)
def comparison(corr=False):
 L=[node(2.8,1.5,'Grande boîte : 384 images')]
 for j in range(4):L += [rect(j*1.4,-.35,1.4,.7),node((j+.5)*1.4,0,'96' if corr else '?',G if corr else B)]
 L += [node(2.8,-1.35,'Petite boîte : une de ces quatre parts'),rect(0,-2.85,1.4,.7),node(.7,-2.5,'96' if corr else '?',G if corr else B)]
 if corr:L += [node(2.8,-4.0,'Réunies : 480 images',G),node(2.8,-4.7,'Six enfants : 80 images chacun',G)]
 return pic(L)
def filters(corr=False):
 data=[('Multiples de 5 entre les bornes','165, 170, 175, 180, 185'),('Ne garder que les pairs','170 et 180'),('Reste 5 dans la division par 7','180 : quotient 25, reste 5')];L=[node(2.7,1.4,'Une condition après l’autre')]
 for j,(title,value) in enumerate(data):
  y=-j*2.;L += [rect(0,y-.55,5.4,1.1),node(2.7,y+.2,title,B,True),node(2.7,y-.25,value if corr else '?',G if corr else B)]
  if j<2:L.append(line((2.7,y-.7),(2.7,y-1.3),B,'->'))
 return pic(L)
C={'cours':{'316':{}},'exercices':{}}
def put(cat,eid,pos,key,t,alt):FIGURES[key]=t;C[cat].setdefault(str(eid),{})[str(pos)]={'fichier':key+'.png','alt':alt}
for j,(name,t,alt) in enumerate([
 ('partages',sharing(28,4,True),'Vingt-huit jetons partagés en quatre parts de sept, ou regroupés en sept paquets de quatre'),
 ('definition',division(77,3,True),'Division de soixante-dix-sept par trois, quotient vingt-cinq reste deux, soustractions et contrôle en vert'),
 ('zero',division(1847,6,True),'Division de mille huit cent quarante-sept par six, quotient trois cent sept reste cinq, zéro des dizaines conservé'),
 ('cinq_chiffres',division(27436,4,True),'Division de vingt-sept mille quatre cent trente-six par quatre, quotient six mille huit cent cinquante-neuf reste nul'),
 ('moities',halves(364,True),'Moitié de trois cent soixante-quatre égale cent quatre-vingt-deux, puis moitié quatre-vingt-onze, quart obtenu en vert'),
 ('boites',boxes(146,8,True),'Cent quarante-six objets par boîtes de huit, dix-huit boîtes pleines et reste deux, dix-neuf pour tout emporter, six objets pour compléter'),
 ('contraintes',kits(True,True),'Stocks de sept sachets vingt-neuf rouges trente et un bleus, besoins un quatre cinq, limites sept sept six, maximum six')],1):put('cours',316,j,'315_cours_'+name,t,alt)
for eid,name,en,co,alt in [
 (4337,'partages',sharing(30,5),sharing(30,5,True),'Trente jetons en cinq parts, ou regroupés en paquets de cinq'),
 (4332,'multiples',multiples(),multiples(True),'Cinq premiers multiples positifs de neuf à compléter'),
 (4336,'diviseurs',divisors(),divisors(True),'Test de tous les diviseurs de un à dix sur quatre-vingt-seize, quotients et restes'),
 (4335,'simple',division(95,4),division(95,4,True),'Division posée de quatre-vingt-quinze par quatre'),
 (4341,'moities',halves(248),halves(248,True),'Deux moitiés successives pour calculer le quart de deux cent quarante-huit'),
 (4342,'boites',boxes(254,6),boxes(254,6,True),'Deux cent cinquante-quatre œufs à ranger dans des boîtes de six places'),
 (4344,'bracelets',kits(),kits(True),'Quatre ressources, stocks et besoins par bracelet, limites à comparer'),
 (4343,'comparaison',comparison(),comparison(True),'Grande boîte de trois cent quatre-vingt-quatre images et petite boîte quatre fois moins remplie'),
 (4345,'filtres',filters(),filters(True),'Trois filtres successifs, multiples de cinq entre les bornes, pairs, puis reste cinq dans la division par sept')]:
 put('exercices',eid,1,'315_'+name+'_enonce',en,alt+', sans réponse ajoutée')
 put('exercices',eid,2,'315_'+name+'_corrige',co,alt+', réponses complétées en vert')
for j,(a,d) in enumerate([(4069,8),(43875,6)],1):
 for corr in [False,True]:put('exercices',4338,j+2 if corr else j,f'315_pose_{j}_'+('corrige' if corr else 'enonce'),division(a,d,corr),f'Division de {a} par {d}, '+('calculs quotient reste et contrôle complétés en vert' if corr else 'dividende et diviseur seuls, quotient et reste inconnus'))
(Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
