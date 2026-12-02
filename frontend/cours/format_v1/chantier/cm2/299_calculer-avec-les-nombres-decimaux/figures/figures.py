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
  L.append(n(x+1,-.85,'$'+q.replace(',','{,}')+'$','otGreenDark'))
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

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'
DIVISIONS['q4023'] = ('9,5', 5, '1,9', [('5', 0), ('45', 0), ('45', 0), ('0', 2)])
DIVISIONS['q4029'] = ('64,8', 8, '8,1', [('64', 0), ('08', 1), ('8', 3), ('0', 3)])


def dec(v):
    s = ('%.3f' % v).rstrip('0').rstrip('.')
    return s.replace('.', '{,}')


def chaine(vals, ops, titre):
    L = []
    w = 2.2
    for k, v in enumerate(vals):
        c = 'otGreenDark' if k == len(vals) - 1 else 'otInk'
        L.append(rf'\node[draw=otNavy,line width=.7pt,rounded corners=3pt,fill=otSky,minimum width=1.35cm,minimum height=.62cm,text={c}] (m{k}) at ({k * w:.2f},0) {{{v}}};')
        if k:
            L.append(rf'\draw[otGreenDark,line width=.8pt,-{{Stealth[length=1.8mm]}}] (m{k - 1}.north east) to[out=40,in=140] (m{k}.north west);')
            L.append(rf'\node[anchor=south,text=otGreenDark] at ({(k - .5) * w:.2f},.62) {{{ops[k - 1]}}};')
    L.append(rf'\node[anchor=north,text=otNavy] at ({(len(vals) - 1) * w / 2:.2f},-.55) {{{titre}}};')
    return tikz(L)


def table_rangs(heads, lignes, notes, fleches=()):
    """lignes : (étiquette, liste de chiffres alignés sur heads, couleur)."""
    L = []
    cw = .8
    for j, h in enumerate(heads):
        L.append(rf'\fill[otSky] ({j * cw:.2f},.35) rectangle ({(j + 1) * cw:.2f},.95);')
        L.append(rf'\node[text=otNavy,font=\small] at ({(j + .5) * cw:.2f},.65) {{{h}}};')
    iu = heads.index('u')
    for i, (et, ch, c) in enumerate(lignes):
        y = -i * .75
        for j, v in enumerate(ch):
            L.append(rf'\draw[otRule,line width=.5pt] ({j * cw:.2f},{y - .35:.2f}) rectangle ({(j + 1) * cw:.2f},{y + .35:.2f});')
            if v.strip():
                L.append(n(f'{(j + .5) * cw:.2f}', f'{y:.2f}', '$' + v + '$', c))
        L.append(rf'\node[anchor=east,text={c}] at (-.15,{y:.2f}) {{{et}}};')
    L.append(rf'\draw[otOrange,line width=1pt] ({(iu + 1) * cw:.2f},{-(len(lignes) - 1) * .75 - .4:.2f})--({(iu + 1) * cw:.2f},1.0);')
    for i0, i1, t in fleches:
        L.append(rf'\node[anchor=west,text=otGreenDark] at ({len(heads) * cw + .2:.2f},{-(i0 + i1) * .375:.2f}) {{{t}}};')
    for k, s in enumerate(notes):
        L.append(rf'\node[anchor=north,text=otGreenDark] at ({len(heads) * cw / 2:.2f},{-(len(lignes) - 1) * .75 - .55 - .55 * k:.2f}) {{{s}}};')
    return tikz(L)


def sauts_dec(debut, fin, pas_grad, points, sauts, titre, w=7.0):
    """Droite graduée ; points = valeurs ; sauts = (de, à, texte)."""
    u = w / (fin - debut)
    L = [rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.2,0)--({w + .45:.2f},0);']
    k = 0
    v = debut
    while v <= fin + 1e-9:
        x = (v - debut) * u
        entier = abs(v - round(v)) < 1e-9
        L.append(rf'\draw[otNavy,line width={".75" if entier else ".45"}pt] ({x:.3f},{-.12 if entier else -.06})--({x:.3f},{.12 if entier else .06});')
        if entier:
            L.append(rf'\node[anchor=north,text=otMuted,font=\small] at ({x:.3f},-.2) {{${round(v)}$}};')
        k += 1
        v = debut + k * pas_grad
    for p in points:
        x = (p - debut) * u
        L.append(rf'\fill[otGreenDark] ({x:.3f},0) circle (2.3pt);')
        L.append(rf'\node[anchor=north,text=otGreenDark] at ({x:.3f},-.62) {{${dec(p)}$}};')
    for a, b, t in sauts:
        xa, xb = (a - debut) * u, (b - debut) * u
        L.append(rf'\draw[otGreenDark,line width=.8pt,-{{Stealth[length=1.8mm]}}] ({xa + .04:.3f},.15) to[out=60,in=120] ({xb - .04:.3f},.15);')
        L.append(rf'\node[anchor=south,text=otGreenDark] at ({(xa + xb) / 2:.3f},{.35 + .22 * abs(xb - xa):.2f}) {{{t}}};')
    L.append(rf'\node[anchor=north,text=otNavy] at ({w / 2:.2f},-1.2) {{{titre}}};')
    return tikz(L)


def q4_4026():
    w = 7.0
    lo, hi = 58, 63
    u = w / (hi - lo)
    L = [rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.2,0)--({w + .45:.2f},0);']
    for v in range(lo, hi + 1):
        L.append(rf'\draw[otNavy,line width=.5pt] ({(v - lo) * u:.2f},-.07)--({(v - lo) * u:.2f},.07);')
        L.append(rf'\node[anchor=north,text=otMuted,font=\small] at ({(v - lo) * u:.2f},-.15) {{${v}$}};')
    L.append(rf'\draw[{OR},line width=1.1pt,dash pattern=on 3pt off 2pt] ({2 * u:.2f},-.1)--({2 * u:.2f},1.6);')
    L.append(rf'\node[anchor=south,text={OR}] at ({2 * u:.2f},1.6) {{budget : $60$ €}};')
    for nb, prix, c, h, anc in [(48, 59.52, 'otGreenDark', .35, 'south east'), (49, 60.76, OR, .95, 'south west'), (50, 62.0, OR, .35, 'south west')]:
        x = (prix - lo) * u
        L.append(rf'\fill[{c}] ({x:.3f},0) circle (2.3pt);')
        L.append(rf'\draw[{c},line width=.5pt] ({x:.3f},.06)--({x:.3f},{h:.2f});')
        L.append(rf'\node[anchor={anc},text={c},font=\small] at ({x:.3f},{h:.2f}) {{${nb}$ attaches : ${dec(prix)}$ €}};')
    L.append(rf'\node[anchor=north,text=otGreenDark] at ({w / 2:.2f},-.75) {{au plus $48$ attaches : $59{{,}}52$ € $\leq60$ €}};')
    return tikz(L)


FIGURES['299_cours_dixiemes'] = sauts_dec(3, 9, .1, [3.8, 7.8, 8.5], [(3.8, 7.8, '$+4$'), (7.8, 8.5, r'$+0{,}7$')], r'$3{,}8+4{,}7=8{,}5$ : $38+47=85$ dixièmes')
FIGURES['299_cours_probleme'] = boxes([r'Estimation : $3\times13+5\times5=64$ €', r'Ballons : $3\times12{,}90=38{,}70$ €', r'Cordes : $5\times4{,}60=23$ €', r'Total : $61{,}70$ €, proche de $64$ €'], True)
FIGURES['299_q4_4011'] = pose('21,35', '1,65', '23,00', corr=True, carries={3: 1, 1: 1})
FIGURES['299_q4_4012'] = table_rangs(['m', 'c', 'd', 'u', 'dix.'], [(r'$12{,}6$', [' ', ' ', '1', '2', '6'], 'otInk'), (r'$\times10$', [' ', '1', '2', '6', ' '], 'otGreenDark'), (r'$\times100$', ['1', '2', '6', '0', ' '], 'otGreenDark')], [r'$126$ cm et $1\,260$ cm'])
FIGURES['299_q4_4023'] = division('q4023')
FIGURES['299_q4_4020'] = table_rangs(['c', 'd', 'u', 'dix.', 'cent.'], [(r'$2{,}5$', [' ', ' ', '2', '5', ' '], 'otInk'), (r'$\times100$', ['2', '5', '0', ' ', ' '], 'otGreenDark'), ('$47$', [' ', '4', '7', ' ', ' '], 'otInk'), (r'$\div100$', [' ', ' ', '0', '4', '7'], 'otGreenDark')], [r'deux rangs vers la gauche, puis deux rangs vers la droite'])
FIGURES['299_q4_4018'] = table_rangs(['d', 'u', 'dix.', 'cent.', 'mill.'], [(r'$13{,}625$', ['1', '3', '6', '2', '5'], 'otInk'), ('$+2$', ['1', '5', '6', '2', '5'], 'otGreenDark'), ('$-3$', ['1', '0', '6', '2', '5'], 'otGreenDark')], [r'seules les unités changent : $15{,}625$ et $10{,}625$'])
FIGURES['299_q4_4022'] = chaine([r'$3{,}6$', '$36$', '$18$'], [r'$\times10$', r'$\div2$'], r'$\times5$, c’est $\times10$ puis la moitié : $18$')
FIGURES['299_q4_4026'] = q4_4026()
FIGURES['299_q4_4025'] = chaine([r'$4{,}5$ kg', r'$6$ kg', r'$1{,}2$ kg'], [r'$+1{,}5$', r'$-4{,}8$'], r'Il restera $1{,}2$ kg ; $1{,}2+4{,}8=6$')
FIGURES['299_q4_4029'] = division('q4029')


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
put('cours', 300, ['299_cours_add', '299_cours_sub', '299_cours_mul', '299_cours_div', '299_cours_rangs', '299_cours_moities', '299_cours_dixiemes', '299_cours_probleme'],
    ['Addition de 14,68 et 5,70 complétée avec retenues', 'Soustraction 20,00 moins 8,75, échanges et résultat en vert', 'Produit entier 348 par 7, résultat 2436 centimes en vert', 'Division posée 18,60 par 4, quotient 4,65 et reste nul', 'Rangs fixes des chiffres de 3,04 puis de 304 après multiplication par cent', 'Moitiés successives : 140, 70, 35',
     'Droite graduée en dixièmes : de 3,8 on avance de 4 puis de 0,7 jusqu’à 8,5', 'Étapes du problème : estimation 64 €, ballons 38,70 €, cordes 23 €, total 61,70 €'])
for eid, alt in {4011: 'Addition posée 21,35 plus 1,65 avec deux retenues : 23,00',
                 4012: 'Tableau de rangs : 12,6, puis 126 et 1 260',
                 4023: 'Division posée de 9,5 par 5 : quotient 1,9',
                 4020: 'Tableau de rangs : 2,5 fois 100 égale 250 ; 47 divisé par 100 égale 0,47',
                 4018: 'Tableau de rangs : 13,625, 15,625 et 10,625, seules les unités changent',
                 4022: 'Chaîne : 3,6 fois 10 égale 36, puis la moitié 18',
                 4026: 'Droite de 58 à 63 € : 48 attaches à 59,52 € sous le budget de 60 €, 49 et 50 au-dessus',
                 4025: 'Chaîne : 4,5 kg plus 1,5 kg égale 6 kg, moins 4,8 kg égale 1,2 kg',
                 4029: 'Division posée de 64,8 par 8 : quotient 8,1'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '299_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
