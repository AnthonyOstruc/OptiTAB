# -*- coding: utf-8 -*-
"""Figures cotées et lectures de mesures, CM2 301."""
from pathlib import Path
import math,json
FIGURES={}
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def node(x,y,s,c='otInk',style=''):
 return rf'\node[text={c}{","+style if style else ""}] at ({x},{y}) {{{s}}};'
def ruler(a,b,corr=False):
 L=[];step=.077
 L.append(r'\draw[otNavy,line width=.7pt] (0,0)--(5.775,0);')
 for i in range(76):
  h=.35 if i%10==0 else .23 if i%5==0 else .14
  L.append(rf'\draw[otNavy,line width=.4pt] ({i*step},0)--({i*step},{-h});')
  if i%10==0:L.append(node(i*step,-.65,f'${i}$',style=r'font=\small'))
 L.append(node(5.8,-1.16,'mm','otMuted'))
 col='otGreenDark' if corr else 'otNavy'
 L.append(rf'\draw[{col},line width=1.7pt] ({a*step},1)--({b*step},1);')
 for v,name in [(a,'A'),(b,'B')]:
  L.append(rf'\draw[otMuted,dashed,line width=.5pt] ({v*step},.05)--({v*step},.9);')
  L.append(rf'\fill[{col}] ({v*step},1) circle (1.6pt);')
  L.append(node(v*step,1.48,f'${v}$ mm' if corr else f'${name}$',col))
 if corr:L.append(node(2.9,2.18,f'${b}-{a}={b-a}$ mm','otGreenDark'))
 return tikz(L)
LCOURSE=[(0,0),(7,0),(7,2),(3,2),(3,5),(0,5)]
LEX=[(0,0),(8,0),(8,3),(3,3),(3,6),(0,6)]
def polygon(points,lengths,scale=.6,corr=False,interior=None,title='',result=''):
 L=[];col='otGreenDark' if corr else 'otNavy';p=[(x*scale,y*scale) for x,y in points]
 path='--'.join(f'({x},{y})' for x,y in p)
 L.append(rf'\draw[{col},line width=1.2pt,fill={col}!5] {path}--cycle;')
 # Cotation dans l'espace extérieur, à distance du milieu de chaque côté.
 for (x1,y1),(x2,y2),length in zip(p,p[1:]+p[:1],lengths):
  dx=x2-x1;dy=y2-y1;norm=math.hypot(dx,dy);off=.45
  # Côté vertical dont l'étiquette tomberait dans l'alignement du trait intérieur : cote fléchée, étiquette écartée.
  if interior and abs(dx)<1e-9 and abs((y1+y2)/2-interior[0][1]*scale)<.45:
   ox=.3*dy/norm
   L.append(rf'\draw[{col},line width=.5pt,<->] ({round(x1+ox,4)},{round(y1,4)})--({round(x2+ox,4)},{round(y2,4)});')
   off=1.0
  x=(x1+x2)/2+off*dy/norm;y=(y1+y2)/2-off*dx/norm
  L.append(node(round(x,4),round(y,4),f'${length}$ cm',col))
 if interior:
  u,v=interior
  L.append(rf'\draw[otMuted,dashed,line width=.65pt] ({u[0]*scale},{u[1]*scale})--({v[0]*scale},{v[1]*scale});')
  L.append(node((u[0]+v[0])*scale/2+.2,u[1]*scale-.45,'trait intérieur','otMuted',r'font=\small'))
 maxy=max(y for x,y in p);maxx=max(x for x,y in p)
 if title:L.append(node(maxx/2,maxy+.85,title))
 if corr and result:L.append(node(maxx/2,-1.2,result,'otGreenDark'))
 return L
def contours(corr=False):
 # Triangle 4-5-6 : coordonnées exactes, triangle fermé.
 p=[(0,0),(6,0),(2.25,math.sqrt(16-2.25**2))]
 L=polygon(p,[6,5,4],.68,corr,title='Triangle',result=r'$4+5+6=15$ cm')
 L.append(r'\begin{scope}[shift={(0,-6.8)}]')
 L+=polygon(LEX,[8,3,5,3,3,6],.6,corr,((0,3),(3,3)),title='Figure en L',result=r'Périmètre : $28$ cm')
 L.append(r'\end{scope}')
 return tikz(L)
def rectangle():
 L=polygon([(0,0),(6,0),(6,4),(0,4)],[6,4,6,4],.72,True,result=r'$6+4+6+4=20$ cm')
 for x,y,sx,sy in [(0,0,1,1),(4.32,0,-1,1),(4.32,2.88,-1,-1),(0,2.88,1,-1)]:
  L.append(rf'\draw[otMuted] ({x+sx*.18},{y})--({x+sx*.18},{y+sy*.18})--({x},{y+sy*.18});')
 return tikz(L)
def jug(corr=False):
 L=[];col='otGreenDark' if corr else 'otNavy'
 L.append(r'\fill[otSky] (0,0) rectangle (1.9,2.4);')
 L.append(r'\draw[otNavy,line width=1pt] (0,3.3)--(0,0)--(1.9,0)--(1.9,3.3);')
 L.append(r'\draw[otNavy,line width=.8pt] (1.9,.8)--(2.4,.8)--(2.4,2.6)--(1.9,2.6);')
 for i in range(11):
  L.append(rf'\draw[otMuted] (.1,{i*.3})--(.42,{i*.3});')
  if i%5==0:L.append(node(-.5,i*.3,f'${i}$','otInk'))
 L.append(node(-.5,3.55,'dL','otMuted'))
 L.append(rf'\draw[{col},line width=1.3pt] (.02,2.4)--(1.88,2.4);')
 if corr:
  L.append(node(3.05,2.4,'$8$ dL','otGreenDark'))
  L.append(node(1,-.65,r'$8$ dL $=0{,}8$ L $=800$ mL','otGreenDark'))
 return tikz(L)
def ribbon(corr=False):
 L=[];col='otGreenDark' if corr else 'otNavy';edge=1.25;last=6
 L.append(r'\draw[otNavy,line width=.8pt] (0,0) rectangle (6,.65);')
 L.append(r'\fill[otOrange!18] (.01,.01) rectangle (1.24,.64);')
 L.append(r'\fill[otSky] (1.26,.01) rectangle (5.99,.64);')
 for x in [edge+i*.95 for i in range(5)]:L.append(rf'\draw[otNavy,line width=.8pt] ({x},0)--({x},.65);')
 L.append(node(.625,1.12,'$75$ cm'))
 L.append(node(3,1.9,r'Ruban initial : $3{,}6$ m'))
 L.append(node(3.625,-.55,'$5$ morceaux égaux',col))
 if corr:
  L.append(node(3,-1.3,r'Reste : $285$ cm ; chacun : $57$ cm','otGreenDark'))
 else:L.append(node(3.625,.325,'$?$ cm'))
 return tikz(L)
def boxes(lines,corr=False):
 col='otGreenDark' if corr else 'otNavy';L=[]
 for i,t in enumerate(lines):
  y=-i*1.5
  L.append(rf'\node[draw={col},rounded corners=3pt,fill={col}!5,minimum width=5.8cm,minimum height=.85cm,text={col}] (b{i}) at (2.9,{y}) {{{t}}};')
  if i:L.append(rf'\draw[otMuted,-{{Stealth}}] (b{i-1}.south)--(b{i}.north);')
 return tikz(L)
def drinks(corr=False):
 L=[];col='otGreenDark' if corr else 'otNavy'
 for i in range(4):
  x=i*1.4
  L.append(rf'\draw[otNavy,fill=otSky,line width=.7pt] ({x},0)--({x},1.2)--({x+.24},1.5)--({x+.24},1.85)--({x+.66},1.85)--({x+.66},1.5)--({x+.9},1.2)--({x+.9},0)--cycle;')
  L.append(node(x+.45,-.4,r'$1{,}5$ L'))
 L.append(node(2.55,2.45,r'Total : $6$ L $=600$ cL' if corr else '$4$ bouteilles',col))
 for x,t in [(1.2,r'Adultes : $80$ cL'),(4.1,r'Enfants : $520$ cL' if corr else r'Enfants : $?$')]:
  L.append(node(x,-1.3,t,col))
 if corr:L.append(node(2.55,-2.05,r'$25$ verres servis ; reste $20$ cL','otGreenDark'))
 return tikz(L)
def garden(corr=False):
 L=[];col='otGreenDark' if corr else 'otNavy';s=.42;w=12.5*s;h=8*s;a=5*s;b=7.5*s
 L.append(rf'\draw[{col},line width=1.3pt] ({a},0)--(0,0)--(0,{h})--({w},{h})--({w},0)--({b},0);')
 L.append(rf'\draw[otOrange,dashed,line width=1pt] ({a},0)--({b},0);')
 L.append(node(w/2,h+.55,r'$12{,}5$ m'))
 L.append(node(-.65,h/2,'$8$ m'))
 L.append(node((a+b)/2,-.6,r'Portail : $2{,}5$ m' if corr else r'Portail : $250$ cm',col))
 if corr:L.append(node(w/2,-1.4,r'Clôture : $41-2{,}5=38{,}5$ m','otGreenDark'))
 return tikz(L)
def crates(corr=False):
 L=[];col='otGreenDark' if corr else 'otNavy'
 def crate(x,y,full):
  # Les fruits émergent au-dessus d'une caisse à trois planches.
  if full:
   for dx,dy in [(.32,1.1),(.8,1.17),(1.28,1.1),(1.7,1.17)]:
    L.append(rf'\filldraw[draw=otNavy,fill=otOrange!40,line width=.5pt] ({x+dx},{y+dy}) circle (.22);')
    L.append(rf'\draw[otGreenDark,line width=.7pt] ({x+dx},{y+dy+.19})--({x+dx+.06},{y+dy+.32});' if corr else rf'\draw[otNavy,line width=.6pt] ({x+dx},{y+dy+.19})--({x+dx+.06},{y+dy+.32});')
  else:
   L.append(rf'\draw[otNavy,fill=white,line width=.7pt] ({x}, {y+.95})--({x+.18},{y+1.2})--({x+2.18},{y+1.2})--({x+2},{y+.95})--cycle;')
  L.append(rf'\draw[otNavy,fill=otSky,line width=.9pt] ({x},{y}) rectangle ({x+2},{y+.95});')
  for dy in [.32,.64]:L.append(rf'\draw[otNavy,line width=.45pt] ({x},{y+dy})--({x+2},{y+dy});')
  for dx in [.2,1.8]:L.append(rf'\draw[otNavy,line width=.6pt] ({x+dx},{y+.03})--({x+dx},{y+.92});')
 crate(0,0,True);crate(3.5,0,False)
 L.append(node(1,2.05,r'Pleine : $4{,}8$ kg'))
 L.append(node(4.5,2.05,r'Vide : $650$ g'))
 L.append(node(2.75,-.55,r'Fruits seuls : $4{,}15$ kg' if corr else r'Fruits seuls : $?$ g',col))
 L.append(node(2.75,-1.4,r'Chariot : limite $9$ kg'))
 crate(.3,-3.6,True);crate(2.9,-3.6,True)
 L.append(r'\draw[otNavy,line width=1.4pt] (0,-3.8)--(5.5,-3.8)--(5.5,-2.3)--(5.9,-2.3);')
 for x in [1,4.5]:L.append(rf'\draw[otNavy,fill=white,line width=1pt] ({x},-4.08) circle (.22);')
 if corr:
  L.append(node(2.75,-4.85,r'Pleines : $9{,}6$ kg ; trop lourd','otGreenDark'))
  L.append(node(2.75,-5.55,r'Après retrait : $8{,}8$ kg','otGreenDark'))
  L.append(node(2.75,-6.25,r'Marge : $200$ g','otGreenDark'))
 return tikz(L)
FIGURES['301_cours_regle']=ruler(12,57,True)
FIGURES['301_cours_rectangle']=rectangle()
FIGURES['301_cours_L']=tikz(polygon(LCOURSE,[7,2,4,3,3,5],.7,True,((0,2),(3,2)),result=r'Périmètre : $24$ cm'))
for key,fun in [('regle',lambda c:ruler(17,69,c)),('contours',contours),('recipient',jug),('ruban',ribbon),('boisson',drinks),('jardin',garden),('caisses',crates)]:
 FIGURES['301_'+key+'_enonce']=fun(False)
 FIGURES['301_'+key+'_corrige']=fun(True)
C={'cours':{'302':{}},'fiches':{},'exercices':{}}
def put(cat,eid,names,alts):C[cat][str(eid)]={str(i):{'fichier':name+'.png','alt':alt} for i,(name,alt) in enumerate(zip(names,alts),1)}
put('cours',302,['301_cours_regle','301_cours_rectangle','301_cours_L'],['Règle millimétrée, segment de 12 à 57 mm, longueur 45 mm en vert','Rectangle de 6 cm sur 4 cm, contour vert et périmètre 20 cm','Contour en L de côtés 7, 2, 4, 3, 3 et 5 cm, trait intérieur pointillé exclu, périmètre 24 cm'])
for eid,key,alts in [
 (4054,'regle',['Règle millimétrée de zéro à 75, segment dont les positions des extrémités sont à lire','Positions 17 et 69 millimètres repérées, différence 52 millimètres en vert']),
 (4058,'contours',['Triangle de côtés 4, 5 et 6 cm et figure en L cotée, trait intérieur pointillé, sans périmètres calculés','Contours complétés en vert : triangle 15 cm et L 28 cm, sans compter le trait intérieur']),
 (4064,'recipient',['Récipient gradué en décilitres de zéro à dix, niveau à lire sans réponse écrite','Niveau repéré à huit décilitres, équivalences 0,8 litre et 800 millilitres en vert']),
 (4069,'ruban',['Ruban de 3,6 mètres, découpe de 75 cm puis cinq morceaux égaux sans longueur calculée','Reste de 285 cm partagé en cinq morceaux de 57 cm, réponse en vert']),
 (4070,'caisses',['Masse de la caisse pleine et vide, deux caisses et limite du chariot, sans réponses calculées','Fruits seuls 4,15 kg, deux caisses pleines 9,6 kg puis 8,8 kg allégées et marge 200 g']),
 (4071,'boisson',['Quatre bouteilles de 1,5 litre et réserve de 80 centilitres, quantité destinée aux enfants inconnue','Six litres au total, réserve 80 cL, enfants 520 cL puis reste 20 cL après service']),
 (4073,'jardin',['Jardin rectangulaire de 12,5 mètres sur huit, ouverture du portail de 250 centimètres proportionnée aux côtés','Contour à clôturer en vert, portail 2,5 mètres, clôture 38,5 mètres'])]:put('exercices',eid,['301_'+key+'_enonce','301_'+key+'_corrige'],alts)

# ---- ajouts de la refonte du 16/11/2026
def balance():
    """Balance de Roberval : plateaux posés au-dessus du fléau."""
    L=[r'\draw[otNavy,line width=1.2pt] (-2.6,0)--(2.6,0);',
       r'\draw[otNavy,line width=1.2pt] (0,0)--(0,-1.2);',
       r'\fill[otNavy] (-.9,-1.2) rectangle (.9,-1.38);',
       r'\fill[otNavy] (0,0) circle (2.4pt);']
    for x in (-2.0,2.0):
        L += [rf'\draw[otNavy,line width=1pt] ({x},0)--({x},.3);',
              rf'\draw[otNavy,line width=1.2pt] ({x-1.1},.3)--({x+1.1},.3);']
    L += [r'\filldraw[fill=otOrange!25,draw=otNavy,line width=.7pt] (-2.7,.32) rectangle (-1.3,1.12);',
          r'\node[text=otInk] at (-2.0,.72) {farine};']
    for x,w,h in [(1.0,.65,.75),(1.75,.5,.55),(2.35,.4,.38)]:
        L.append(rf'\filldraw[fill=otSky,draw=otNavy,line width=.7pt] ({x},.32) rectangle ({x+w},{.32+h});')
    L += [r'\node[anchor=south,text=otNavy] at (1.32,1.12) {$500$ g};',
          r'\node[anchor=south,text=otNavy] at (2.0,1.55) {$200$ g};',
          r'\draw[otMuted,line width=.4pt] (2.0,.9)--(2.0,1.55);',
          r'\node[anchor=west,text=otNavy] at (2.85,.5) {$50$ g};',
          r'\node[anchor=north,text=otGreenDark] at (0,-1.55) {équilibre : $500+200+50=750$ g, soit $0{,}75$ kg};']
    return L
def parcours():
    L=[];u=6.0/1580
    xs=[0,1200,1500,1580];noms=['$1{,}2$ km','$3$ hm','$8$ dam'];vals=['$1\,200$ m','$300$ m','$80$ m']
    cols=['otSky','otGreen!20','otOrange!25']
    for k in range(3):
        a,b=xs[k]*u,xs[k+1]*u
        L.append(rf'\filldraw[fill={cols[k]},draw=otNavy,line width=.7pt] ({a:.3f},0) rectangle ({b:.3f},.55);')
        L.append(rf'\node[anchor=south,text=otNavy] at ({(a+b)/2 if k==0 else (a+b)/2:.3f},{.65+(.45 if k==2 else 0):.2f}) {{{noms[k]}}};')
        L.append(rf'\node[anchor=north,text=otGreenDark] at ({(a+b)/2:.3f},{-.1-(.45 if k==2 else 0):.2f}) {{{vals[k]}}};')
    L.append(r'\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt,mirror}] (0,-1.05)--(6,-1.05);')
    L.append(r'\node[anchor=north,text=otGreenDark] at (3,-1.2) {total : $1\,580$ m $=1{,}58$ km};')
    return L
# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'
COUL = {'v': ('otGreen!20', 'otGreenDark'), 'b': ('otSky', 'otNavy'), 'o': ('otOrange!25', OR)}


def barre(segs, u, titre, notes, h=.6, font=''):
    """segs : (valeur, texte dans la case, code couleur v/b/o) ; u : cm par unité."""
    L = [rf'\node[anchor=south,text=otNavy] at ({sum(s[0] for s in segs) * u / 2:.3f},{h + .15:.2f}) {{{titre}}};']
    x = 0
    for v, t, c in segs:
        f, d = COUL[c]
        L.append(rf'\filldraw[fill={f},draw={d},line width=.7pt] ({x:.3f},0) rectangle ({x + v * u:.3f},{h});')
        if t:
            L.append(rf'\node[text={d}{font}] at ({x + v * u / 2:.3f},{h / 2:.2f}) {{{t}}};')
        x += v * u
    for k, (s, c) in enumerate(notes):
        L.append(rf'\node[anchor=north,text={c}] at ({x / 2:.3f},{-.15 - .55 * k:.2f}) {{{s}}};')
    return tikz(L)


def c301_reperes():
    L = []
    # longueur : règle
    L.append(r'\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (0,0) rectangle (3.0,.45);')
    for i in range(31):
        h = .2 if i % 10 == 0 else (.14 if i % 5 == 0 else .08)
        L.append(rf'\draw[otNavy,line width=.35pt] ({i * .1:.1f},.45)--({i * .1:.1f},{.45 - h:.2f});')
    L.append(node(1.5, -.55, r'longueur\\une règle : $30$ cm', 'otNavy', 'align=center'))
    # masse : paquet de farine
    L.append(r'\filldraw[fill=otOrange!25,draw=otNavy,line width=.7pt] (4.35,0) rectangle (5.25,1.2);')
    L.append(node(4.8, .6, 'farine', 'otInk', r'font=\small'))
    L.append(node(4.8, -.55, r'masse\\un paquet : $1$ kg', 'otNavy', 'align=center'))
    # contenance : bouteille
    x = 7.45
    L.append(rf'\filldraw[fill=otSky,draw=otNavy,line width=.7pt] ({x},0)--({x},1.0)--({x + .2},1.25)--({x + .2},1.5)--({x + .5},1.5)--({x + .5},1.25)--({x + .7},1.0)--({x + .7},0)--cycle;')
    L.append(node(x + .35, -.55, r'contenance\\une bouteille : $1{,}5$ L', 'otNavy', 'align=center'))
    L.append(node(4.2, -1.45, 'trois grandeurs, trois sortes d’unités', 'otGreenDark'))
    return tikz(L)


def c301_enclos():
    L = []
    s = .45
    c = 9 * s
    L.append(rf'\draw[otGreenDark,line width=1.3pt] ({3.5 * s:.3f},0)--(0,0)--(0,{c:.3f})--({c:.3f},{c:.3f})--({c:.3f},0)--({4.5 * s:.3f},0);')
    L.append(rf'\draw[{OR},dashed,line width=1pt] ({3.5 * s:.3f},0)--({4.5 * s:.3f},0);')
    L.append(node(c / 2, c + .4, '$9$ m'))
    L.append(node(-.55, c / 2, '$9$ m'))
    L.append(node(2 * s, -.4, r'porte : $1$ m', OR))
    L.append(node(c + .2, c / 2, r'$4\times9=36$ m', 'otGreenDark', 'anchor=west'))
    L.append(node(c + .2, c / 2 - .55, r'grillage : $36-1=35$ m', 'otGreenDark', 'anchor=west'))
    L.append(node(c + .2, c / 2 - 1.1, r'$4$ rouleaux de $10$ m', 'otGreenDark', 'anchor=west'))
    return tikz(L)


def q4_4053():
    w = 7.0
    lo, hi = 900, 1250
    u = w / (hi - lo)
    L = [rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.2,0)--({w + .4:.2f},0);']
    for v in range(lo, hi + 1, 50):
        L.append(rf'\draw[otNavy,line width=.5pt] ({(v - lo) * u:.3f},-.07)--({(v - lo) * u:.3f},.07);')
    for v, t, b in [(950, r'$95$ cm', r'$950$ mm'), (1050, r'$1\,050$ mm', r'$1\,050$ mm'), (1200, r'$1{,}2$ m', r'$1\,200$ mm')]:
        x = (v - lo) * u
        L.append(rf'\fill[otGreenDark] ({x:.3f},0) circle (2.3pt);')
        L.append(rf'\node[anchor=south,text=otNavy] at ({x:.3f},.2) {{{t}}};')
        L.append(rf'\node[anchor=north,text=otGreenDark,font=\small] at ({x:.3f},-.2) {{{b}}};')
    L.append(node(w / 2, -1.0, r'$95$ cm $<1\,050$ mm $<1{,}2$ m', 'otGreenDark'))
    return tikz(L)


def q4_4063():
    L = [node(3.0, .95, r'$9$ g $=9\,000$ mg', 'otNavy')]
    for k in range(20):
        x, y = (k % 5) * 1.22, -(k // 5) * .55
        L.append(rf'\filldraw[fill=otGreen!20,draw=otGreenDark,line width=.6pt,rounded corners=1.5pt] ({x:.2f},{y:.2f}) rectangle ({x + 1.1:.2f},{y + .45:.2f});')
        L.append(rf'\node[text=otGreenDark,font=\small] at ({x + .55:.3f},{y + .225:.3f}) {{$450$ mg}};')
    L.append(node(3.0, -2.15, r'$20$ sachets de $450$ mg : $20\times450=9\,000$', 'otGreenDark'))
    return tikz(L)


def q4_4070():
    L = []
    for k in range(2):
        x = k * 2.6
        L.append(rf'\draw[otNavy,fill=otSky,line width=.9pt] ({x},0) rectangle ({x + 2},.95);')
        for dy in (.32, .64):
            L.append(rf'\draw[otNavy,line width=.45pt] ({x},{dy})--({x + 2},{dy});')
        L.append(node(x + 1, 1.3, r'vide : $650$ g', 'otNavy'))
    L.append(r'\draw[otGreenDark,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (0,-.15)--(4.6,-.15);')
    L.append(node(2.3, -.65, r'$650\times2=1\,300$ g $=1{,}3$ kg', 'otGreenDark'))
    return tikz(L)


FIGURES['301_cours_reperes'] = c301_reperes()
FIGURES['301_cours_enclos'] = c301_enclos()
FIGURES['301_q4_4053'] = q4_4053()
FIGURES['301_q4_4054'] = ruler(23, 63, True)
FIGURES['301_q4_4058'] = tikz(polygon([(0, 0), (7, 0), (7, 7), (0, 7)], [7, 7, 7, 7], .45, True, result=r'$4\times7=28$ cm'))
FIGURES['301_q4_4060'] = barre([(1580, r'parcouru : $1\,580$ m', 'b'), (420, r'$420$ m', 'v')], .0033, r'$2$ km $=2\,000$ m', [(r'$2\,000-1\,580=420$ m $=0{,}42$ km', 'otGreenDark')])
FIGURES['301_q4_4063'] = q4_4063()
FIGURES['301_q4_4064'] = barre([(20, r'$20$ cL', 'v')] * 4, .08, r'$8$ dL $=80$ cL', [(r'$80\div20=4$ verres, sans reste', 'otGreenDark')])
FIGURES['301_q4_4069'] = barre([(95, r'$95$ cm', 'v')] * 3, .022, r'reste du ruban : $285$ cm', [(r'$285\div3=95$ cm $=0{,}95$ m', 'otGreenDark')])
FIGURES['301_q4_4070'] = q4_4070()
FIGURES['301_q4_4071'] = barre([(20, r'$20$', 'v')] * 7 + [(10, '', 'o')], .045, r'$1{,}5$ L $=150$ cL, verres de $20$ cL', [(r'$7$ verres pleins ; reste $10$ cL (en orange)', 'otGreenDark')], font=r',font=\small')
FIGURES['301_q4_4073'] = barre([(28, r'$28$ €', 'v')] * 4 + [(8, r'$8$', 'o')], .055, r'budget : $120$ €', [(r'$4\times28=112$ € ; il reste $8$ €', 'otGreenDark')])


FIGURES['301_cours_balance']=tikz(balance())
FIGURES['301_parcours_corrige']=tikz(parcours())
C['cours']['302']['4']={'fichier':'301_cours_balance.png','alt':'Balance en équilibre : un paquet de farine et des masses de 500, 200 et 50 grammes, soit 750 grammes'}
C['fiches']={'240':{'1':{'fichier':'301_cours_regle.png','alt':'Règle millimétrée : un segment de 12 à 57 mm mesure 45 mm'},'2':{'fichier':'301_cours_L.png','alt':'Contour en L : on suit tous les côtés extérieurs, pas le trait intérieur'}}}
C['exercices']['4060']={'1':{'fichier':'301_parcours_corrige.png','alt':'Parcours en trois tronçons de 1 200 m, 300 m et 80 m : 1 580 m au total'}}
C['cours']['302']['5'] = {'fichier': '301_cours_reperes.png', 'alt': 'Repères : une règle de 30 cm, un paquet de farine de 1 kg, une bouteille de 1,5 L'}
C['cours']['302']['6'] = {'fichier': '301_cours_enclos.png', 'alt': 'Enclos carré de 9 m de côté avec une porte de 1 m : 35 m de grillage, 4 rouleaux'}
for eid, alt in {4053: 'Trois longueurs placées en millimètres : 950, 1 050 et 1 200',
                 4054: 'Règle : segment de 23 à 63 mm, longueur 40 mm',
                 4058: 'Carré de 7 cm de côté : périmètre 28 cm',
                 4060: 'Barre de 2 000 m : 1 580 m parcourus et 420 m à ajouter',
                 4063: 'Vingt sachets de 450 mg pour 9 000 mg',
                 4064: 'Quatre verres de 20 cL dans 80 cL',
                 4069: 'Reste de 285 cm en trois morceaux de 95 cm',
                 4070: 'Deux caisses vides de 650 g : 1,3 kg',
                 4071: 'Une bouteille de 150 cL : sept verres de 20 cL et 10 cL de reste',
                 4073: 'Budget de 120 € : quatre rouleaux à 28 € et 8 € restants'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = {'fichier': '301_q4_%d.png' % eid, 'alt': alt}

if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(FIGURES),'figures et correspondance écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
