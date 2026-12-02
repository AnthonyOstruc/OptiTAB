# -*- coding: utf-8 -*-
"""Numération décimale : tableaux, pavages et zooms originaux style livre."""
from pathlib import Path
from fractions import Fraction as F
import json
FIGURES={}
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def nombre(v,places=None):
    # Les valeurs manipulées sont des millièmes entiers ; aucun flottant de calcul.
    n=round(F(v)*1000);a,b=divmod(n,1000)
    s=f'{a}'+('{,}'+f'{b:03d}' if b else '')
    if places is not None:s=f'{a}'+'{,}'+f'{b:03d}'[:places]
    elif b:s=s.rstrip('0')
    return s
def zoom_parts():
    L=[]
    for i,(titre,frac) in enumerate([
        ('Une unité partagée en dix',r'\frac1{10}'),
        ('Zoom sur un dixième partagé en dix',r'\frac1{100}'),
        ('Zoom sur un centième partagé en dix',r'\frac1{1\,000}')]):
        y=-i*2.6
        L.append(rf'\node[text=otNavy,anchor=south] at (3,{y+.92}) {{{titre}}};')
        for k in range(10):
            fill='otGreen!35' if k==0 else 'white'
            L.append(rf'\draw[otNavy,line width=.55pt,fill={fill}] ({k*.6},{y}) rectangle ({(k+1)*.6},{y+.55});')
        L.append(rf'\node[text=otGreenDark,anchor=north] at (3,{y-.24}) {{une case vaut ${frac}$ de l’unité}};')
    return tikz(L)
def tableau(n=None):
    L=[];vals=None if n is None else list(f'{int(F(n)*1000):05d}')
    for i,t in enumerate(['D','U','d','c','m']):
        x=i*1.05+(.3 if i>=2 else 0)
        L +=[rf'\draw[otRule,fill=otSky,rounded corners=2pt,line width=.7pt] ({x},-.24) rectangle ({x+1.05},1.05);',rf'\node[text=otNavy] at ({x+.525},.76) {{{t}}};']
        if vals is not None and not(i==0 and vals[i]=='0'):
            L.append(rf'\node[text=otGreenDark,font=\large] at ({x+.525},.13) {{${vals[i]}$}};')
    L.append(r'\node[text=otNavy,font=\Large] at (2.25,.13) {$,$};')
    for i,t in enumerate(['D : dizaines ; U : unités','d : dixièmes ; c : centièmes','m : millièmes']):
        L.append(rf'\node[text=otMuted,anchor=north] at (2.77,{-0.55-i*.48}) {{{t}}};')
    return tikz(L)
def grilles(corrige=False):
    L=[]
    for g,n in enumerate([100,43]):
        x0=g*3.25;y0=0;pas=.27
        L.append(rf'\node[text=otNavy,anchor=south] at ({x0+1.35},3.05) {{Une unité : $100$ cases}};')
        for j in range(100):
            x=x0+(j%10)*pas;y=2.43-(j//10)*pas
            fill='otGreen!35' if corrige and j<n else 'white'
            L.append(rf'\draw[otNavy,line width=.4pt,fill={fill}] ({x},{y}) rectangle ({x+pas},{y+pas});')
        if corrige:L.append(rf'\node[text=otGreenDark,anchor=north] at ({x0+1.35},-.25) {{${n}$ centièmes}};')
    return tikz(L)

# Début, pas, nombre d'intervalles, points donnés, points du corrigé.
DROITES={
 'cours':[(4230,1,10,{'A':5},{'A':5})],
 'trois':[(600,100,4,{'A':2},{'A':2}),(2300,10,10,{'B':7},{'B':7}),(4230,1,10,{'C':4},{'C':4,'D':8})],
 'etiquettes':[(1990,1,10,{}, {'A':2,'B':4,'C':6,'D':8})],
 'parcours':[(33000,100,10,{},{}),(33900,10,10,{},{}),(33910,1,10,{'P':6},{'P':6,'R':8})]
}
def droite(cle,corrige=False):
    L=[];w=6.2
    for r,(debut,pas,n,donnes,reponses) in enumerate(DROITES[cle]):
        y=-r*2.75
        if cle=='parcours':
            titres=['Vue de $33$ à $34$ km',r'Agrandissement du segment orange : de $33{,}9$ à $34$',r'Agrandissement du segment orange : de $33{,}91$ à $33{,}92$']
            L.append(rf'\node[text={"otNavy" if r==0 else "otOrange!85!black"},anchor=south] at (3.1,{y+.9}) {{'+titres[r]+'};')
            zk={0:(9,10),1:(1,2)}.get(r)
            if zk:L.append(rf'\draw[otOrange!85!black,line width=4pt,opacity=.8] ({zk[0]*w/n},{y})--({zk[1]*w/n},{y});')
        L.append(rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.1,{y})--({w+.32},{y});')
        for k in range(n+1):
            x=k*w/n
            L.append(rf'\draw[otNavy,line width=.65pt] ({x},{y-.09})--({x},{y+.09});')
        for k in [0,n]:
            val=nombre(F(debut+k*pas,1000))
            L.append(rf'\node[text=otMuted,anchor=north] at ({k*w/n},{y-.25}) {{${val}$}};')
        points=reponses if corrige else donnes
        for lettre,k in points.items():
            x=k*w/n;col='otGreenDark' if corrige else 'otNavy'
            L +=[rf'\fill[{col}] ({x},{y}) circle (2.3pt);',rf'\node[text={col},anchor=south] at ({x},{y+.21}) {{${lettre}$}};']
        if corrige:
            vals=' ; '.join(rf'${p}={nombre(F(debut+k*pas,1000))}$' for p,k in reponses.items())
            if vals:L.append(rf'\node[text=otGreenDark,anchor=north] at (3.1,{y-.93}) {{{vals}}};')
    return tikz(L)
def arrondi(debut,corrige=False,cours=False):
    L=[];w=6
    L.append(r'\draw[otNavy,line width=.8pt,-{Stealth[length=2mm]}] (-.1,0)--(6.32,0);')
    for k in range(11):
        x=k*.6
        L.append(rf'\draw[otNavy,line width=.65pt] ({x},-.09)--({x},.09);')
    for k in [0,5,10]:
        val=nombre(F(debut*1000+k*100,1000))
        L.append(rf'\node[anchor=north,text=otMuted] at ({k*.6},-.25) {{${val}$}};')
    if cours:
        L+=[r'\fill[otGreenDark] (4.8,0) circle (2.3pt);',r'\node[text=otGreenDark,anchor=south] at (4.8,.25) {$3{,}8$};',r'\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (4.8,.95)--(6,.95);',r'\node[text=otGreenDark,anchor=north] at (3,-.92) {Partie entière : $3$ ; arrondi : $4$};']
    elif corrige:
        L +=[r'\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (2.7,.8)--(.1,.8);',r'\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (3.3,.8)--(5.9,.8);',r'\node[text=otGreenDark,anchor=south] at (1.4,1.05) {vers $9$};',r'\node[text=otGreenDark,anchor=south] at (4.6,1.05) {vers $10$};',r'\node[text=otGreenDark,anchor=north] at (3,-.9) {$9{,}499$ : arrondi $9$};',r'\node[text=otGreenDark,anchor=north] at (3,-1.5) {$9{,}500$ et $9{,}501$ : arrondi $10$};']
    else:L.append(r'\node[text=otNavy,anchor=south] at (3,.7) {Le milieu sépare les deux entiers};')
    return tikz(L)

FIGURES['296_cours_parts']=zoom_parts()
FIGURES['296_cours_tableau']=tableau(F(3047,1000))
FIGURES['296_cours_droite']=droite('cours',True)
FIGURES['296_cours_arrondi']=arrondi(3,True,True)
FIGURES['296_grille_enonce']=grilles()
FIGURES['296_grille_corrige']=grilles(True)
FIGURES['296_tableau_enonce']=tableau()
FIGURES['296_ecriture_corrige']=tableau(F(6045,1000))
FIGURES['296_rangs_corrige']=tableau(F(12305,1000))
for cle,nom in [('trois','graduations'),('etiquettes','etiquettes'),('parcours','parcours')]:
    for corr in [False,True]:FIGURES['296_'+nom+('_corrige' if corr else '_enonce')]=droite(cle,corr)
FIGURES['296_arrondi_enonce']=arrondi(9)
FIGURES['296_arrondi_corrige']=arrondi(9,True)


# ---- ajouts de la refonte du 16/11/2026
def aligne(lignes,surligne=None,titre=None):
    """lignes : (étiquette, nombre en millièmes) ; tableau U , d c m aligné, colonnes surlignées."""
    surligne=surligne or {}
    L=[];w=.75;h=.62
    cols=['U','d','c','m']
    for j,c in enumerate(cols):
        x=j*w+(.3 if j else 0)
        L.append(rf'\fill[otSky] ({x},0) rectangle ({x+w},.55);')
        L.append(rf'\node[text=otNavy] at ({x+w/2},.28) {{{c}}};')
    for r,(et,v) in enumerate(lignes):
        y=-(r+1)*h
        u,rest=divmod(v,1000);ch=[str(u)]+list(f'{rest:03d}')
        for j,c in enumerate(ch):
            x=j*w+(.3 if j else 0)
            if j in surligne.get(r,[]):L.append(rf'\fill[otOrange!30] ({x},{y}) rectangle ({x+w},{y+h});')
            L.append(rf'\draw[otRule,line width=.5pt] ({x},{y}) rectangle ({x+w},{y+h});')
            L.append(rf'\node[text=otGreenDark,font=\large] at ({x+w/2},{y+h/2}) {{${c}$}};')
        L.append(rf'\node[text=otGreenDark,font=\large] at ({w+.15},{y+.12}) {{$,$}};')
        L.append(rf'\node[anchor=east,text=otNavy] at (-.12,{y+h/2}) {{{et}}};')
    if titre:L.append(rf'\node[text=otGreenDark,anchor=north] at ({2*w+.15},{-(len(lignes)+1)*h+.45}) {{{titre}}};')
    return tikz(L)

def suite_corrige():
    L=[];w=7.2;n=6;pas=w/n
    L.append(rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.1,0)--({w+.32},0);')
    for k in range(n+1):
        v=970+k*10
        L.append(rf'\draw[otNavy,line width=.65pt] ({k*pas},-.09)--({k*pas},.09);')
        col='otOrange!85!black' if v==1000 else ('otGreenDark' if v>990 else 'otMuted')
        L.append(rf'\node[text={col},anchor=north] at ({k*pas},-.25) {{${nombre(F(v,1000),2)}$}};')
        if k:L.append(rf'\draw[otGreenDark,line width=.6pt,-{{Stealth[length=1.5mm]}}] ({(k-1)*pas+.06},.12) to[out=60,in=120] ({k*pas-.06},.12);')
    L.append(rf'\node[text=otOrange!85!black,anchor=north] at ({3*pas},-.8) {{dix centièmes font un dixième, dix dixièmes une unité}};')
    L.append(rf'\node[text=otOrange!85!black,anchor=north] at ({3*pas},-1.35) {{$0{{,}}99+0{{,}}01=1{{,}}00$}};')
    return tikz(L)

FIGURES['296_cours_comparer']=aligne([('A',4350),('B',4305)],{0:[2],1:[2]},r'premier rang différent : les centièmes, $5>0$')
FIGURES['296_ranger_corrige']=aligne([('$4{,}03$',4030),(r'$\frac{43}{10}$',4300),('$4{,}305$',4305),(r'$\frac{4\,309}{1\,000}$',4309),('$4{,}35$',4350)],{2:[3],3:[3],4:[2]},'ordre croissant, de haut en bas')
FIGURES['296_podium_corrige']=aligne([('Lou',3250),('Mia',3209),('Aya',3205)],{0:[2],1:[3],2:[3]},'du meilleur au troisième')
FIGURES['296_suite_corrige']=suite_corrige()

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def ligne_m(debut, pas, n, points, etiquettes, notes=(), w=6.6, titre=None, zone=None, places=None):
    """Graduation en millièmes entiers : debut + k*pas ; points (k, texte, couleur, dessus) ; etiquettes = rangs k écrits."""
    L = []
    if titre:
        L.append(rf'\node[text=otNavy,anchor=south] at ({w / 2},1.0) {{{titre}}};')
    if zone:
        k0, k1 = zone
        L.append(rf'\fill[otGreen!30] ({k0 * w / n:.3f},-.07) rectangle ({k1 * w / n:.3f},.07);')
    L.append(rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.1,0)--({w + .32},0);')
    for k in range(n + 1):
        L.append(rf'\draw[otNavy,line width=.65pt] ({k * w / n:.3f},-.09)--({k * w / n:.3f},.09);')
    for k in etiquettes:
        L.append(rf'\node[text=otMuted,anchor=north] at ({k * w / n:.3f},-.25) {{${nombre(F(debut + k * pas, 1000), places)}$}};')
    for k, txt, col, dessus in points:
        x = k * w / n
        L.append(rf'\fill[{col}] ({x:.3f},0) circle (2.3pt);')
        if dessus:
            L.append(rf'\node[text={col},anchor=south] at ({x:.3f},.2) {{{txt}}};')
        else:
            L.append(rf'\node[text={col},anchor=north] at ({x:.3f},-.25) {{{txt}}};')
    for j, s in enumerate(notes):
        L.append(rf'\node[text=otGreenDark,anchor=north] at ({w / 2},{-.95 - .55 * j}) {{{s}}};')
    return L


def grilles2(vals, titres, notes):
    L = []
    for g, n in enumerate(vals):
        x0 = g * 3.25
        pas = .27
        L.append(rf'\node[text=otNavy,anchor=south] at ({x0 + 1.35},2.75) {{{titres[g]}}};')
        for j in range(100):
            x = x0 + (j % 10) * pas
            y = 2.43 - (j // 10) * pas
            fill = 'otGreen!35' if j < n else 'white'
            L.append(rf'\draw[otNavy,line width=.4pt,fill={fill}] ({x:.2f},{y:.2f}) rectangle ({x + pas:.2f},{y + pas:.2f});')
        L.append(rf'\node[text=otGreenDark,anchor=north] at ({x0 + 1.35},-.2) {{{notes[g]}}};')
    L.append(r'\node[text=otGreenDark,anchor=north] at (2.97,-.8) {$70>7$ : $0{,}7>0{,}07$};')
    return tikz(L)


def q4_3954():
    L = ligne_m(1997, 1, 5, [], range(6), w=7.0, places=3)
    w = 7.0
    for k in (4, 3, 2):
        L.append(rf'\draw[otGreenDark,line width=.7pt,-{{Stealth[length=1.6mm]}}] ({(k + 1) * w / 5 - .06:.3f},.14) to[out=120,in=60] ({k * w / 5 + .06:.3f},.14);')
        L.append(rf'\node[text=otGreenDark,anchor=south,font=\small] at ({(k + .5) * w / 5:.3f},.45) {{$-0{{,}}001$}};')
    L.append(rf'\fill[otNavy] ({4 * w / 5:.3f},0) circle (2.3pt);')
    L.append(rf'\node[text=otGreenDark,anchor=north] at (3.5,-.95) {{$2{{,}}001$ ; $2{{,}}000$ ; $1{{,}}999$ ; $1{{,}}998$}};')
    L.append(rf'\node[text={OR},anchor=north] at (3.5,-1.5) {{sous $2$ : une unité échangée contre $1\,000$ millièmes}};')
    return tikz(L)


def q4_3960():
    w = 6.6
    L = ligne_m(4230, 1, 10, [(5, '$M$', 'otGreenDark', True)], [0, 10])
    L += [rf'\draw[otGreenDark,line width=.7pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] (0,-.85)--({w / 2 - .05:.2f},-.85);',
          rf'\draw[otGreenDark,line width=.7pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] ({w / 2 + .05:.2f},-.85)--({w:.2f},-.85);',
          rf'\node[text=otGreenDark,anchor=north] at ({w / 4:.2f},-1.05) {{$5$ pas}};',
          rf'\node[text=otGreenDark,anchor=north] at ({3 * w / 4:.2f},-1.05) {{$5$ pas}};',
          rf'\node[text=otGreenDark,anchor=north] at ({w / 2:.2f},-1.6) {{$M=4{{,}}235$}};']
    return tikz(L)


def q4_3958():
    pts = [(0, r'$4{,}300$', OR, True), (5, r'$4{,}305$', 'otGreenDark', True), (9, r'$4{,}309$', 'otNavy', True)]
    L = ligne_m(4300, 1, 10, pts, [0, 10], notes=[r'juste au-dessus de $4{,}300$ : $4{,}305$'])
    return tikz(L)


def q4_3966():
    L = ligne_m(1000, 100, 10, [(9.96, r'$1{,}996$', 'otGreenDark', True)], [0, 5, 10],
                notes=[r'partie entière : $1$ ; dixièmes $9\geq5$ : arrondi $2$'])
    return tikz(L)


def q4_3968():
    L = ligne_m(6000, 100, 10, [(8, r'$6{,}8$', 'otGreenDark', True)], [0, 5, 10], zone=(5, 10),
                notes=[r'de $6{,}5$ à $6{,}999$ : partie entière $6$, arrondi $7$'])
    return tikz(L)


def q4_3967():
    pts = [(6, '$P$', 'otNavy', True), (8, '$R$', 'otGreenDark', True), (10, r'$33{,}92$', OR, True)]
    L = ligne_m(33910, 1, 10, pts, [0, 6, 8], notes=[r'$33{,}916<33{,}918<33{,}920$ : $P<R<33{,}92$'])
    return tikz(L)


FIGURES['296_cours_zeros'] = aligne([(r'$5{,}4$', 5400), (r'$5{,}40$', 5400), (r'$5{,}04$', 5040)], {2: [1, 2]}, r'$5{,}4=5{,}40=5{,}400$ ; mais $5{,}04\neq5{,}4$')
FIGURES['296_q4_3948'] = grilles2([7, 70], [r'$0{,}07$', r'$0{,}7$'], [r'$7$ centièmes', r'$70$ centièmes'])
FIGURES['296_q4_3949'] = tableau(F(5308, 1000))
FIGURES['296_q4_3950'] = tableau(F(7029, 1000))
FIGURES['296_q4_3958'] = q4_3958()
FIGURES['296_q4_3954'] = q4_3954()
FIGURES['296_q4_3960'] = q4_3960()
FIGURES['296_q4_3965'] = aligne([('Aya', 3205), ('4e athlète', 3200)], {0: [3], 1: [3]}, r'$3{,}200<3{,}205$ : quatrième')
FIGURES['296_q4_3966'] = q4_3966()
FIGURES['296_q4_3968'] = q4_3968()
FIGURES['296_q4_3967'] = q4_3967()


def item(n,a):return {'fichier':n+'.png','alt':a}
CORRESPONDANCE={'cours':{'297':{}},'fiches':{},'exercices':{}}
for i,(n,a) in enumerate([
('296_cours_parts','Une unité puis un dixième puis un centième partagés en dix, avec agrandissements successifs'),
('296_cours_tableau','Tableau des rangs du nombre 3,047 avec zéro au rang des dixièmes'),
('296_cours_comparer','Les nombres 4,35 et 4,305 alignés par rangs ; les centièmes décident'),
('296_cours_droite','Portion de demi-droite de 4,23 à 4,24 en dix intervalles, A à 4,235 en vert'),
('296_cours_arrondi','Nombre 3,8 entre 3 et 4 ; partie entière trois et arrondi à quatre')],1):CORRESPONDANCE['cours']['297'][str(i)]=item(n,a)
paires={
3948:('296_grille_enonce','296_grille_corrige','Deux carrés représentant chacun une unité partagée en cent cases égales','Cent quarante-trois centièmes coloriés en vert, une unité entière et quarante-trois centièmes'),
3949:('296_tableau_enonce','296_ecriture_corrige','Tableau de numération vide avec dizaines, unités, dixièmes, centièmes et millièmes','Tableau de numération complété pour six unités et quarante-cinq millièmes'),
3950:('296_tableau_enonce','296_rangs_corrige','Tableau de numération vide pour placer les chiffres du nombre donné','Tableau complété en vert pour le nombre 12,305, avec zéro aux centièmes'),
3960:('296_graduations_enonce','296_graduations_corrige','Trois portions de demi-droites : de 0,6 à 1 avec A, de 2,30 à 2,40 avec B, de 4,230 à 4,240 avec C','Trois graduations complétées en vert : A à 0,8, B à 2,37, C à 4,234 et D à 4,238'),
3966:('296_etiquettes_enonce','296_etiquettes_corrige','Portion de demi-droite de 1,99 à 2 en dix intervalles égaux, sans réponse marquée','Les quatre positions admissibles 1,992, 1,994, 1,996 et 1,998 marquées en vert'),
3968:('296_arrondi_enonce','296_arrondi_corrige','Graduation de neuf à dix avec milieu neuf virgule cinq, sans résultats d’arrondi','Résultats d’arrondi en vert autour du milieu neuf virgule cinq'),
3967:('296_parcours_enonce','296_parcours_corrige','Trois vues agrandies du parcours : de 33 à 34, de 33,9 à 34, et de 33,91 à 33,92 avec la borne P à lire','Zooms du parcours complétés en vert : P à 33,916 kilomètres et R à 33,918 kilomètres')}
for eid,(a,b,alt1,alt2) in paires.items():CORRESPONDANCE['exercices'][str(eid)]={'1':item(a,alt1),'2':item(b,alt2)}
CORRESPONDANCE['exercices']['3958']={'1':item('296_ranger_corrige','Les cinq étiquettes écrites avec trois décimales et alignées par rangs, dans l’ordre croissant')}
CORRESPONDANCE['exercices']['3965']={'1':item('296_podium_corrige','Les trois sauts alignés par rangs : 3,250 ; 3,209 ; 3,205')}
CORRESPONDANCE['exercices']['3954']={'1':item('296_suite_corrige','Suite de 0,97 à 1,03 de centième en centième : passage par 1,00')}
CORRESPONDANCE['fiches']={'235':{'1':item('296_cours_tableau','Tableau des rangs du nombre 3,047'),'2':item('296_cours_droite','Portion de demi-droite de 4,23 à 4,24 en millièmes')}}
CORRESPONDANCE['cours']['297']['6'] = item('296_cours_zeros', 'Tableau aligné : 5,4 et 5,40 s’écrivent 5,400 ; 5,04 a ses chiffres à d’autres rangs')
for eid, alt in {3948: 'Deux grilles de cent cases : 7 centièmes et 70 centièmes',
                 3949: 'Tableau des rangs : 5,308',
                 3950: 'Tableau des rangs : 7,029',
                 3958: 'Graduation de 4,300 à 4,310 : 4,305 juste au-dessus de 4,3',
                 3954: 'Graduation de 1,997 à 2,002 : on recule d’un millième jusqu’à 1,998',
                 3960: 'Graduation de 4,230 à 4,240 : le milieu M au cinquième pas, 4,235',
                 3965: 'Tableau aligné : Aya 3,205 et la quatrième athlète 3,200',
                 3966: 'Graduation de 1 à 2 : 1,996 tout près de 2',
                 3968: 'Graduation de 6 à 7 : zone de 6,5 à 7 en vert, 6,8 choisi',
                 3967: 'Graduation de 33,910 à 33,920 : P, R puis 33,92'}.items():
    _l = CORRESPONDANCE['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = item('296_q4_%d' % eid, alt)

if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(CORRESPONDANCE,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(FIGURES)} figures, correspondances écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
