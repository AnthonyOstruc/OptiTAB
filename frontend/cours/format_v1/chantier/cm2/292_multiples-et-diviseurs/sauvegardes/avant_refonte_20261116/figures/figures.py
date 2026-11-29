# -*- coding: utf-8 -*-
"""Schémas originaux 292 : données seules puis réponses en vert."""
from pathlib import Path
import json
FIGURES={}
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def groupes(n,k,corrige=False,vierge=False):
    L=[]; col='otGreenDark' if corrige else 'otNavy'
    q=1 if vierge else n//k
    for g in range(q):
        x=(g%2)*3.2;y=-(g//2)*1.65
        L.append(rf'\draw[{col},rounded corners=3pt,line width=.8pt,fill=otSky] ({x}, {y}) rectangle ({x+2.55},{y+1.12});')
        if not vierge:
            for j in range(k):
                xx=x+.35+(j%3)*.9; yy=y+.3+(j//3)*.5
                L.append(rf'\fill[{col}] ({xx},{yy}) circle (3.6pt);')
        else:
            L.append(rf'\node[text=otInk] at ({x+1.275},{y+.56}) {{$6$ places}};')
    titre=rf'${q}$ groupes de ${k}$ : ${n}$ jetons' if corrige or not vierge else rf'Stock : ${n}$ jetons à répartir'
    L.append(rf'\node[text={col},anchor=south] at ({1.275 if vierge else 2.85},1.45) {{{titre}}};')
    return tikz(L)
def rectangles(n,paires,corrige=False):
    L=[];col='otGreenDark' if corrige else 'otNavy'
    for i,(a,b) in enumerate(paires):
        y=-i*2.25;pas=min(.37,5.8/b)
        for r in range(a):
            for c in range(b):
                L.append(rf'\draw[{col},line width=.5pt,fill=otSky] ({c*pas},{y+r*pas}) rectangle ({(c+1)*pas},{y+(r+1)*pas});')
        L.append(rf'\node[text={col},anchor=north] at ({b*pas/2},{y-.22}) {{${a}\times{b}={n}$}};')
    return tikz(L)
def stock18():
    L=[r'\node[text=otInk,anchor=south] at (2.6,1.45) {$18$ carrés à réorganiser en rectangles};']
    for j in range(18):
        x=(j%9)*.62;y=(j//9)*.62
        L.append(rf'\draw[otNavy,fill=otSky,line width=.7pt] ({x},{y}) rectangle ({x+.42},{y+.42});')
    return tikz(L)
def listes(a,b,la,lb,commun=None):
    L=[]
    for row,(n,vals) in enumerate([(a,la),(b,lb)]):
        y=-row*1.8
        L.append(rf'\node[anchor=west,text=otNavy] at (-.4,{y+.7}) {{Diviseurs de ${n}$}};')
        if not vals:
            L.append(rf'\node[text=otMuted] at (2.7,{y}) {{Chercher les paires de facteurs}};')
        for j,v in enumerate(vals):
            x=j*.73;col='otGreenDark' if commun and v in commun else 'otInk'
            L.append(rf'\node[text={col}] at ({x},{y}) {{${v}$}};')
            if commun and v in commun:
                L.append(rf'\draw[otGreenDark,line width=.8pt] ({x},{y}) circle (.27);')
    if commun:
        s=' ; '.join(map(str,commun))
        L.append(rf'\node[text=otGreenDark] at (2.7,-2.75) {{Communs : ${s}$}};')
    return tikz(L)
def bandes(a,b,total=None):
    L=[]
    for j,n in enumerate([a,b]):
        y=-j*1.7;rep=total//n if total else 1;col='otGreenDark' if total else 'otNavy'
        unite=5.6/(total if total else max(a,b))
        for k in range(rep):
            x=k*n*unite
            L.append(rf'\draw[{col},line width=.9pt,fill=otSky] ({x},{y}) rectangle ({x+n*unite},{y+.58});')
            L.append(rf'\node[text={col}] at ({x+n*unite/2},{y+.29}) {{${n}$}};')
        s=rf'${rep}$ baguettes : ${total}$ cm' if total else rf'Une baguette de ${n}$ cm'
        L.append(rf'\node[anchor=north,text={col}] at (2.8,{y-.2}) {{{s}}};')
    return tikz(L)
def sachets(corrige=False):
    L=[]
    if not corrige:
        L=[r'\node[text=otNavy,anchor=south] at (2.6,1.8) {$18$ ronds à répartir};',r'\node[text=otNavy,anchor=south] at (2.6,-1.0) {$24$ carrés à répartir};']
        for j in range(18):
            x=(j%6)*.9+.35;y=(j//6)*.55
            L.append(rf'\fill[otNavy] ({x},{y}) circle (3.5pt);')
        for j in range(24):
            x=(j%6)*.9+.25;y=-3.5+(j//6)*.55
            L.append(rf'\fill[otNavy] ({x},{y}) rectangle ({x+.2},{y+.2});')
        return tikz(L)
    for g in range(6):
        x=(g%2)*3.1;y=-(g//2)*1.55
        L.append(rf'\draw[otGreenDark,rounded corners=3pt,fill=otSky,line width=.8pt] ({x},{y}) rectangle ({x+2.55},{y+1.12});')
        for j in range(3):L.append(rf'\fill[otGreenDark] ({x+.55+j*.7},{y+.8}) circle (3.2pt);')
        for j in range(4):
            xx=x+.36+j*.6
            L.append(rf'\fill[otGreenDark] ({xx},{y+.25}) rectangle ({xx+.16},{y+.41});')
    L.append(r'\node[text=otGreenDark,anchor=south] at (2.8,1.4) {$6$ sachets : $3$ ronds et $4$ carrés chacun};')
    return tikz(L)

FIGURES['292_cours_groupes']=groupes(20,5)
FIGURES['292_cours_rectangles']=rectangles(12,[(1,12),(2,6),(3,4)])
FIGURES['292_cours_communs']=listes(16,24,[1,2,4,8,16],[1,2,3,4,6,8,12,24],[1,2,4,8])
FIGURES['292_cours_bandes']=bandes(3,4,12)
FIGURES['292_jetons_enonce']=groupes(24,6,vierge=True)
FIGURES['292_jetons_corrige']=groupes(24,6,True)
FIGURES['292_rectangles_enonce']=stock18()
FIGURES['292_rectangles_corrige']=rectangles(18,[(1,18),(2,9),(3,6)],True)
FIGURES['292_listes_enonce']=listes(20,30,[],[])
FIGURES['292_listes_corrige']=listes(20,30,[1,2,4,5,10,20],[1,2,3,5,6,10,15,30],[1,2,5,10])
FIGURES['292_sachets_enonce']=sachets()
FIGURES['292_sachets_corrige']=sachets(True)
FIGURES['292_bandes_enonce']=bandes(6,8)
FIGURES['292_bandes_corrige']=bandes(6,8,24)
def item(n,a):return {'fichier':n+'.png','alt':a}
CORRESPONDANCE={'cours':{'293':{}},'fiches':{},'exercices':{}}
for i,(n,a) in enumerate([
('292_cours_groupes','Vingt jetons répartis en quatre sachets de cinq jetons sans reste'),
('292_cours_rectangles','Les trois rectangles de douze carrés montrent les paires un et douze, deux et six, trois et quatre'),
('292_cours_communs','Diviseurs de seize et vingt-quatre, nombres communs entourés en vert'),
('292_cours_bandes','Deux bandes de douze centimètres constituées de quatre segments de trois ou trois segments de quatre')],1):CORRESPONDANCE['cours']['293'][str(i)]=item(n,a)
for eid,noms,alt in [
(3864,['292_jetons_enonce','292_jetons_corrige'],'Sachets de six places pour ranger vingt-quatre jetons'),
(3866,['292_rectangles_enonce','292_rectangles_corrige'],'Dix-huit carrés à réorganiser en rectangles pleins'),
(3874,['292_listes_enonce','292_listes_corrige'],'Recherche des diviseurs communs de vingt et trente'),
(3881,['292_sachets_enonce','292_sachets_corrige'],'Répartition de dix-huit ronds et vingt-quatre carrés en sachets identiques'),
(3882,['292_bandes_enonce','292_bandes_corrige'],'Baguettes de six et huit centimètres pour construire deux chemins de même longueur')]:
    CORRESPONDANCE['exercices'][str(eid)]={str(i):item(n,alt+(' ; réponse complétée en vert' if i==2 else ' ; données de la recherche')) for i,n in enumerate(noms,1)}
if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(CORRESPONDANCE,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(FIGURES)} figures et correspondances.')
