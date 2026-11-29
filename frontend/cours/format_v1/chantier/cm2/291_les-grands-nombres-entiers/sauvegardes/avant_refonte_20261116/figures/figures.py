# -*- coding: utf-8 -*-
"""Figures 291 : TikZ style livre ; réponses uniquement en vert foncé."""
import json
from pathlib import Path

FIGURES = {}
PREAMBULE_EXTRA = r"""
\tikzset{case291/.style={draw=otNavy,line width=.7pt,rounded corners=2pt,
  minimum width=6.1cm,minimum height=.78cm,align=center,text=otInk},
  lab291/.style={font=\otRegular\fontsize{9}{11}\selectfont,text=otNavy},
  rep291/.style={text=otGreenDark},
  fleche291/.style={otMuted,line width=.7pt,-{Stealth[length=1.7mm]}}}
"""

def nombre(n):
    return r'\,'.join(f'{n:,}'.split(','))

def tikz(lines):
    return '\\begin{tikzpicture}\n'+'\n'.join(lines)+'\n\\end{tikzpicture}'

def tableau(n=None,vert=False):
    L=[]
    for i,nom in enumerate(['Millions','Milliers','Unités simples']):
        x=i*2.1
        L += [rf'\fill[otSky] ({x},.5) rectangle ({x+2.1},1.05);',
              rf'\draw[otNavy,line width=.65pt] ({x},-.22) rectangle ({x+2.1},1.05);',
              rf'\node[lab291] at ({x+1.05},1.42) {{{nom}}};']
        for j,t in enumerate(['c','d','u']):
            xx=x+(j+.5)*.7
            if j:
                L.append(rf'\draw[otRule,line width=.5pt] ({x+j*.7},-.22)--({x+j*.7},1.05);')
            L.append(rf'\node[lab291] at ({xx},.77) {{{t}}};')
            if n is not None:
                c=str(n).zfill(9)[i*3+j]
                couleur='otGreenDark' if vert else 'otInk'
                L.append(rf'\node[text={couleur},font=\large] at ({xx},.14) {{${c}$}};')
    L.append(r'\node[lab291,anchor=north] at (3.15,-.48) {c : centaines ; d : dizaines ; u : unités};')
    return tikz(L)

def boites(lignes,vert=False):
    L=[]
    for k,txt in enumerate(lignes):
        y=-k*1.42
        style='case291,draw=otGreenDark,text=otGreenDark,fill=otGreen!7' if vert and k else 'case291,fill=otSky'
        L.append(rf'\node[{style}] (b{k}) at (0,{y}) {{{txt}}};')
        if k:
            L.append(rf'\draw[fleche291] (b{k-1}.south)--(b{k}.north);')
    return tikz(L)

# Les données de chaque graduation sont importées par verif_291.py.
LIGNES = {
    'cours_droite':(2_000_000,200_000,5,{'A':2},{'A':2,'B':4}),
    'unites':(350,1,6,{'A':4},{'A':4}),
    'milliers':(120_000,1_000,6,{}, {'B':5}),
    'millions':(3_000_000,200_000,5,{'C':3},{'C':3,'D':4}),
    'musee':(42_500_000,100_000,5,{'P':3},{'P':3,'Q':5})
}

def droite(cle,correction=False):
    debut,pas,n,donnes,reponses=LIGNES[cle]
    largeur=5.8
    L=[rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.22,0)--({largeur+.4},0);']
    for k in range(n+1):
        x=k*largeur/n
        L.append(rf'\draw[otNavy,line width=.65pt] ({x},-.09)--({x},.09);')
    for k in [0,n]:
        L.append(rf'\node[anchor=north,text=otInk] at ({k*largeur/n},-.22) {{${nombre(debut+k*pas)}$}};')
    points=reponses if correction else donnes
    for lettre,k in points.items():
        x=k*largeur/n
        col='otGreenDark' if correction else 'otNavy'
        L += [rf'\fill[{col}] ({x},0) circle (2.3pt);',
              rf'\node[anchor=south,text={col}] at ({x},.24) {{${lettre}$}};']
    if correction:
        L.append(rf'\node[text=otGreenDark] at (2.9,-.94) {{un pas : ${nombre(pas)}$}};')
        for j,(lettre,k) in enumerate(reponses.items()):
            L.append(rf'\node[text=otGreenDark] at (2.9,{-1.5-j*.55}) {{${lettre}$ repère ${nombre(debut+k*pas)}$}};')
    return tikz(L)

FIGURES['291_cours_classes']=tableau(24_306_081)
FIGURES['291_cours_echanges']=boites([
    r'$10$ centaines de mille',r'$1$ million',r'$1\,000$ milliers'])
FIGURES['291_cours_droite']=droite('cours_droite',True)
FIGURES['291_tableau_enonce']=tableau()
FIGURES['291_lecture_corrige']=tableau(7_008_030,True)
FIGURES['291_rangs_corrige']=tableau(406_072_018,True)
FIGURES['291_echange_enonce']=boites([
    r'$4$ millions ; $1\,008$ milliers ; $75$ unités',
    r'Échanger $1\,000$ milliers contre $1$ million',
    r'$\ldots$ millions ; $\ldots$ milliers ; $75$ unités'])
FIGURES['291_echange_corrige']=boites([
    r'$4$ millions ; $1\,008$ milliers ; $75$ unités',
    r'$5$ millions ; $8$ milliers ; $75$ unités',
    r'$5\,008\,075$ unités'],True)
for cle in ['unites','milliers','millions','musee']:
    for corrige in [False,True]:
        FIGURES[f'291_{cle}_'+('corrige' if corrige else 'enonce')]=droite(cle,corrige)
FIGURES['291_stock_enonce']=boites([
    r'Stock : $2\,507\,350$ brochures',r'Un carton plein : $1\,000$ brochures',
    r'Cartons pleins : $?$ \quad Brochures à part : $?$'])
FIGURES['291_stock_corrige']=boites([
    r'Stock : $2\,507\,350$ brochures',r'$2\,507$ cartons pleins : $2\,507\,000$ brochures',
    r'$350$ brochures à part : moins d’un millier'],True)
FIGURES['291_compteur_enonce']=boites([
    r'Compteur : $9\,999\,500$ visites',r'$+\,800$ nouvelles visites',r'Nouvel affichage : $?$'])
FIGURES['291_compteur_corrige']=boites([
    r'Départ : $9\,999\,500$',r'$+\,500\ \longrightarrow\ 10\,000\,000$',
    r'$+\,300\ \longrightarrow\ 10\,000\,300$'],True)

def cartes(corrige=False):
    L=[]
    rows=[('Cartes disponibles','508291','otNavy')]
    if corrige:
        rows += [('Plus grand numéro','985210','otGreenDark'),('Plus petit numéro','102589','otGreenDark')]
    for j,(titre,chiffres,col) in enumerate(rows):
        y=-j*1.7
        L.append(rf'\node[anchor=south,text={col}] at (2.5,{y+.65}) {{{titre}}};')
        for i,c in enumerate(chiffres):
            x=i
            L += [rf'\draw[{col},line width=.8pt,rounded corners=2pt,fill=otSky] ({x-.33},{y-.35}) rectangle ({x+.33},{y+.35});',
                  rf'\node[text={col},font=\large] at ({x},{y}) {{${c}$}};']
    return tikz(L)
FIGURES['291_cartes_enonce']=cartes()
FIGURES['291_cartes_corrige']=cartes(True)

def item(nom,alt):
    return {'fichier':nom+'.png','alt':alt}

CORRESPONDANCE={
 'cours':{'292':{
  '1':item('291_cours_classes','Tableau des neuf rangs du nombre 24 306 081, répartis en trois classes'),
  '2':item('291_cours_echanges','Dix centaines de mille, un million et mille milliers représentent la même quantité'),
  '3':item('291_cours_droite','Portion de demi-droite de deux à trois millions, pas de 200 000, A et B repérés en vert')}},
 'fiches':{'230':{'1':item('291_cours_classes','Tableau des classes et des rangs du nombre 24 306 081')}},
 'exercices':{}
}
for eid,noms in {
 3843:['291_tableau_enonce','291_lecture_corrige'],
 3844:['291_tableau_enonce','291_rangs_corrige'],
 3845:['291_echange_enonce','291_echange_corrige'],
 3848:['291_unites_enonce','291_milliers_enonce','291_millions_enonce','291_unites_corrige','291_milliers_corrige','291_millions_corrige'],
 3856:['291_stock_enonce','291_stock_corrige'],
 3861:['291_compteur_enonce','291_compteur_corrige'],
 3857:['291_cartes_enonce','291_cartes_corrige'],
 3860:['291_musee_enonce','291_musee_corrige']
}.items():
    descriptions={
      3843:'Tableau de numération pour sept millions huit mille trente',
      3844:'Tableau de numération pour le nombre 406 072 018',
      3845:'Échange de mille milliers contre un million à quantité totale constante',
      3848:'Portion de demi-droite graduée pour lire un point ou placer un nombre',
      3856:'Regroupement du stock de brochures en cartons de mille et brochures restantes',
      3861:'Compteur de visites et passage du cap des dix millions',
      3857:'Six cartes chiffres utilisées chacune une fois pour composer un numéro',
      3860:'Graduation de 42 500 000 à 43 000 000 pour repérer P et placer Q'
    }
    CORRESPONDANCE['exercices'][str(eid)]={str(i):item(n,descriptions[eid]+(' ; réponses complétées en vert' if 'corrige' in n else ' ; support à compléter')) for i,n in enumerate(noms,1)}

if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(CORRESPONDANCE,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(FIGURES)} figures ; correspondances écrites.')
