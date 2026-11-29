# -*- coding: utf-8 -*-
"""Figures CM2 : poses par rangs, potences et schémas de problèmes."""
from pathlib import Path
import json
FIGURES={}
def n(x,y,t,c='otInk',style=''):
 return rf'\node[text={c},font=\large{","+style if style else ""}] at ({x},{y}) {{{t}}};'
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def row(L,s,y,c='otInk'):
 for i,v in enumerate(s):
  if v!=' ':L.append(n(i*.64,y,'$'+v+'$',c))
def pose(a,b,result,op='+',corr=False,exchange=None,carries=None,parts=None):
 size=max(len(a),len(b),len(result));a=a.rjust(size);b=b.rjust(size);r=(size-1)*.64;L=[]
 row(L,a,0);row(L,b,-.75);L.append(n(-.7,-.75,'$'+op+'$','otNavy'))
 L.append(rf'\draw[otNavy] (-.4,-1.14)--({r+.4},-1.14);')
 if exchange:
  for i,v in enumerate(exchange):
   if v is not None:L.append(n(i*.64,.85,f'${v}$','otGreenDark',r'font=\small'))
 if carries:
  for i,v in carries.items():L.append(n(i*.64,.72,f'${v}$','otGreenDark',r'font=\small'))
 y=-1.65
 if parts:
  for p in parts:
   row(L,p.rjust(size),y,'otGreenDark' if corr else 'otMuted') if corr else L.append(n(r/2,y,'$?$', 'otMuted'))
   if corr and y < -1.7:L.append(n(-.7,y,'$+$','otGreenDark'))
   y-=.75
  L.append(rf'\draw[otNavy] (-.4,{y+.32})--({r+.4},{y+.32});')
 if corr:row(L,result.rjust(size),y,'otGreenDark')
 else:L.append(n(r/2,y,'$?$', 'otMuted'))
 return tikz(L)
DIVISIONS={'cours':('18,60',4,'4,65',[('16',0),('26',1),('24',1),('20',3),('20',3),('0',4)]),'a':('14,82',6,'2,47',[('12',0),('28',1),('24',1),('42',3),('42',3),('0',4)]),'b':('8,70',6,'1,45',[('6',0),('27',0),('24',0),('30',2),('30',2),('0',3)]),'c':('0,84',7,'0,12',[('0',0),('8',2),('7',2),('14',2),('14',2),('0',3)]),'rouleau':('64,8',6,'10,8',[('6',0),('4',1),('0',1),('48',1),('48',1),('0',3)])}
def division(key,corr=True):
 a,b,q,steps=DIVISIONS[key];L=[];digits=a.replace(',','');comma=a.index(',')
 row(L,digits,0);L.append(n((comma-.5)*.64,0,'$,$'));x=len(digits)*.64+.35
 L.append(rf'\draw[otNavy] ({x},.4)--({x},-1.1);');L.append(rf'\draw[otNavy] ({x},-.4)--({x+1.95},-.4);')
 L.append(n(x+.6,0,f'${b}$'))
 if corr:
  L.append(n(x+1,-.85,'$'+q+'$','otGreenDark'))
  for j,(s,start) in enumerate(steps):
   y=-.8-j*.73
   first=len(a[:start].replace(',',''));positions=list(range(first,first+len(s)))
   for k,v in zip(positions,s):L.append(n(k*.64,y,'$'+v+'$','otGreenDark'))
   if j%2==0:
    L.append(n(first*.64-.52,y,'$-$','otGreenDark'))
    L.append(rf'\draw[otGreenDark] ({first*.64-.28},{y-.32})--({positions[-1]*.64+.28},{y-.32});')
 else:L.append(n(x+1,-.85,'$?$','otMuted'))
 return tikz(L)
def boxes(lines,corr=False):
 L=[];col='otGreenDark' if corr else 'otNavy'
 for i,t in enumerate(lines):
  L.append(rf'\node[draw={col},rounded corners=3pt,fill={col}!5,minimum width=5.8cm,minimum height=.9cm,text={col}] (b{i}) at (2.9,{-i*1.5}) {{{t}}};')
  if i:L.append(rf'\draw[otMuted,-{{Stealth}}] (b{i-1}.south)--(b{i}.north);')
 return tikz(L)
def ranks(corr=False,course=False):
 heads=['c','d','u','dix.','cent.','mill.'];L=[]
 rows=[['','','3','0','4',''],['3','0','4','','','']] if course else [['','','0','4','0','7'],['4','0','7','','','']]
 for j,h in enumerate(heads):L.append(n(j*.85,1,h,'otMuted',r'font=\small'))
 for i,rowdata in enumerate(rows):
  for j,v in enumerate(rowdata):
   if v and (i==0 or corr):L.append(n(j*.85,-i*1.1,'$'+v+'$','otGreenDark' if i else 'otInk'))
 L.append(r'\draw[otOrange,line width=1pt] (2.125,-1.55)--(2.125,1.4);')
 L.append(n(2.1,-2.05,r'$\times100$' if course else r'$\times1\,000$','otGreenDark' if corr else 'otNavy'))
 if not corr:L.append(n(2.95,-1.1,'$?$','otMuted'))
 return tikz(L)
FIGURES['299_cours_add']=pose('14,68','5,70','20,38',corr=True,carries={0:1,1:1})
FIGURES['299_cours_sub']=pose('20,00','8,75','11,25',op='-',corr=True,exchange=[1,9,None,9,10])
FIGURES['299_cours_mul']=pose('348','7','2436',op=r'\times',corr=True,carries={1:3,2:5})
FIGURES['299_cours_div']=division('cours')
FIGURES['299_cours_rangs']=ranks(True,True)
FIGURES['299_add_enonce']=pose('12,75','8,60','21,35')
FIGURES['299_add_corrige']=pose('12,75','8,60','21,35',corr=True,carries={0:1,1:1})
FIGURES['299_sub_corrige']=pose('30,00','21,35','8,65',op='-',corr=True,exchange=[2,9,None,9,10])
FIGURES['299_mul_enonce']=pose('126','24','3024',op=r'\times',parts=['504','2520'])
FIGURES['299_mul_corrige']=pose('126','24','3024',op=r'\times',corr=True,parts=['504','2520'])
FIGURES['299_div_enonce']=division('a',False)
for k in ['a','b','c','rouleau']:FIGURES['299_div_'+k]=division(k)
FIGURES['299_rangs_enonce']=ranks()
FIGURES['299_rangs_corrige']=ranks(True)
for key,eno,cor in [
 ('atelier',[r'Fil : $5$ bobines de $6{,}8$ m',r'Besoin : $33$ m ; total : $?$ m',r'$50$ attaches à $1{,}24$ euro',r'Budget : $60$ euros ; prix : $?$'],[r'Fil disponible : $34$ m',r'$1$ m de plus que nécessaire',r'Attaches : $62$ euros',r'Il manque $2$ euros']),
 ('graines',[r'Stock : $3{,}75$ kg',r'Livraison : on ajoute $2{,}6$ kg',r'Semis : on retire $1{,}85$ kg',r'Reste : $?$ ; besoin : $4{,}8$ kg'],[r'Après livraison : $6{,}35$ kg',r'Après semis : $4{,}5$ kg',r'Besoin : $4{,}8$ kg',r'Complément : $0{,}3$ kg']),
 ('rouleau',[r'Rouleau : $64{,}8$ m',r'$6$ morceaux égaux de $?$ m',r'Chute : $1{,}25$ m par morceau'],[r'Chaque morceau : $10{,}8$ m',r'Utile par morceau : $9{,}55$ m',r'Total utile : $57{,}3$ m']),
 ('achats',[r'$6$ gourdes à $3{,}45$ euros',r'$4$ kits à $8{,}75$ euros',r'Paiement : $60$ euros',r'Monnaie : $?$ euros'],[r'Gourdes : $20{,}70$ euros',r'Kits : $35$ euros',r'Total : $55{,}70$ euros',r'Monnaie : $4{,}30$ euros'])]:
 FIGURES['299_'+key+'_enonce']=boxes(eno)
 FIGURES['299_'+key+'_corrige']=boxes(cor,True)

# ---- ajouts de la refonte du 16/11/2026
def moities(depart,etapes,titre,col='otGreenDark'):
    L=[];x=0;w=1.55
    vals=[depart]
    for _ in range(etapes):vals.append(vals[-1]/2)
    def f(v):
        s=('%.2f'%v).rstrip('0').rstrip('.')
        return s.replace('.','{,}')
    for k,v in enumerate(vals):
        L.append(rf'\node[draw=otNavy,line width=.7pt,rounded corners=3pt,fill=otSky,minimum width=1.25cm,minimum height=.62cm,text=otInk] (m{k}) at ({k*w*1.25:.2f},0) {{${f(v)}$}};')
        if k:
            L.append(rf'\draw[{col},line width=.8pt,-{{Stealth[length=1.8mm]}}] (m{k-1}.north east) to[out=40,in=140] (m{k}.north west);')
            L.append(rf'\node[anchor=south,text={col}] at ({(k-.5)*w*1.25:.2f},.62) {{$\div2$}};')
    L.append(rf'\node[anchor=north,text=otNavy] at ({etapes*w*1.25/2:.2f},-.55) {{{titre}}};')
    return tikz(L)

def rouleau_barre():
    L=[];w=8.4;d=w/6;ch=d*1.25/10.8
    for k in range(6):
        x=k*d
        L.append(rf'\filldraw[fill=otGreen!22,draw=otNavy,line width=.7pt] ({x:.3f},0) rectangle ({x+d-ch:.3f},.6);')
        L.append(rf'\filldraw[fill=otOrange!45,draw=otNavy,line width=.7pt] ({x+d-ch:.3f},0) rectangle ({x+d:.3f},.6);')
        L.append(rf'\node[text=otGreenDark,font=\small] at ({x+(d-ch)/2:.3f},.3) {{$9{{,}}55$}};')
    L.append(rf'\draw[otMuted,line width=.6pt,decorate,decoration={{brace,amplitude=4pt}}] (0,.75)--({w},.75);')
    L.append(rf'\node[anchor=south,text=otNavy] at ({w/2},.95) {{rouleau : $64{{,}}8$ m, six morceaux de $10{{,}}8$ m}};')
    L.append(rf'\filldraw[fill=otGreen!22,draw=otNavy] (0,-.75) rectangle (.35,-.5);')
    L.append(rf'\node[anchor=west,text=otGreenDark] at (.45,-.62) {{partie utile : $9{{,}}55$ m}};')
    L.append(rf'\filldraw[fill=otOrange!45,draw=otNavy] (4.6,-.75) rectangle (4.95,-.5);')
    L.append(rf'\node[anchor=west,text=otOrange!85!black] at (5.05,-.62) {{chute : $1{{,}}25$ m}};')
    return tikz(L)

FIGURES['299_cours_moities']=moities(140,2,r'$140\div4$ : la moitié de la moitié, $35$')
FIGURES['299_moities_corrige']=moities(260,3,r'$260\div8$ : trois moitiés successives, $32{,}5$')
FIGURES['299_rouleau_barre']=rouleau_barre()

C={'cours':{'300':{}},'fiches':{},'exercices':{}}
def put(cat,eid,names,alts):C[cat][str(eid)]={str(i):{'fichier':name+'.png','alt':alt} for i,(name,alt) in enumerate(zip(names,alts),1)}
put('cours',300,['299_cours_add','299_cours_sub','299_cours_mul','299_cours_div','299_cours_rangs','299_cours_moities'],['Addition de 14,68 et 5,70 complétée avec retenues','Soustraction 20,00 moins 8,75, échanges et résultat en vert','Produit entier 348 par 7, résultat 2436 centimes en vert','Division posée 18,60 par 4, quotient 4,65 et reste nul','Rangs fixes des chiffres de 3,04 puis de 304 après multiplication par cent','Moitiés successives : 140, 70, 35'])
for eid,names,alts in [
 (4011,['add_enonce','add_corrige','sub_corrige'],['Addition de 12,75 et 8,60 à compléter sans résultat','Addition complétée 21,35 et deux retenues vertes','Soustraction 30,00 moins 21,35 après échanges, résultat 8,65']),
 (4012,['mul_enonce','mul_corrige'],['Multiplication entière 126 par 24, lignes à compléter en dixièmes de centimètre','Multiplication 126 par 24, produits partiels 504 et 2520, total 3024']),
 (4023,['div_enonce','div_a','div_b','div_c'],['Potence de 14,82 divisé par 6 sans quotient ni étapes révélés','Division 14,82 par 6, étapes et quotient exact 2,47','Division 8,70 par 6, étapes et quotient exact 1,45','Division 0,84 par 7, étapes et quotient exact 0,12']),
 (4020,['rangs_enonce','rangs_corrige'],['Rangs fixes de 0,407, ligne du produit par mille à compléter','Chiffres déplacés de trois rangs, 0,407 multiplié par mille vaut 407']),
 (4026,['atelier_enonce','atelier_corrige'],['Données des deux contraintes, longueur de fil et budget des attaches, sans résultats','Bilan en vert : 34 mètres de fil, 62 euros, un mètre en plus et deux euros manquants']),
 (4025,['graines_enonce','graines_corrige'],['Étapes du stock de graines, données de livraison et semis, reste inconnu','Stocks calculés de graines, 6,35 puis 4,5 kg et complément de 0,3 kg']),
 (4029,['rouleau_enonce','div_rouleau','rouleau_corrige'],['Rouleau partagé en six morceaux égaux, longueur inconnue et chute par morceau','Division posée de 64,8 par 6 avec zéro des unités au quotient et résultat 10,8','Longueur par morceau puis longueur utile et total utile en vert']),
 (4031,['achats_enonce','achats_corrige'],['Deux groupes d’achats et paiement de soixante euros, monnaie inconnue','Prix des achats, total 55,70 euros et monnaie 4,30 euros en vert'])]:put('exercices',eid,['299_'+x for x in names],alts)
put('exercices',4022,['299_moities_corrige'],['Moitiés successives : 260, 130, 65, 32,5'])
put('fiches',238,['299_cours_add','299_cours_div'],['Addition posée de deux décimaux, virgules alignées','Division posée de 18,60 par 4, quotient 4,65'])
C['exercices']['4029']['4']={'fichier':'299_rouleau_barre.png','alt':'Six morceaux de 10,8 m : 9,55 m utiles et 1,25 m de chute chacun'}
if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures')
