# -*- coding: utf-8 -*-
"""Quantités, parts, grandeurs et répétitions : figures originales style livre."""
from pathlib import Path
import json
FIGURES={}
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def node(x,y,s,col='otInk',anchor='center'):
    return rf'\node[anchor={anchor},text={col}] at ({x},{y}) {{{s}}};'
def parts(L,n,k=0,y=0,w=5.7,h=.58,vert=False):
    col='otGreenDark' if vert else 'otNavy'
    for i in range(k):L.append(rf'\fill[{col}!25] ({i*w/n},{y}) rectangle ({(i+1)*w/n},{y+h});')
    L.append(rf'\draw[otNavy,line width=.7pt] (0,{y}) rectangle ({w},{y+h});')
    for i in range(1,n):L.append(rf'\draw[otNavy,line width=.6pt] ({i*w/n},{y})--({i*w/n},{y+h});')

def collection24(corrige=False):
    L=[]
    if not corrige:
        for j in range(4):
            for i in range(6):L.append(rf'\filldraw[fill=otSky,draw=otNavy,line width=.65pt] ({i*.67},{-j*.6}) circle (.16);')
        L.append(node(1.675,.7,'Tout : $24$ jetons'))
    else:
        for g in range(3):
            x=g*1.95;col='otGreenDark' if g<2 else 'otNavy'
            L.append(rf'\draw[{col},line width=.7pt,rounded corners=3pt] ({x-.25},-.9) rectangle ({x+1.5},.42);')
            for j in range(2):
                for i in range(4):L.append(rf'\filldraw[fill={col}!22,draw={col},line width=.65pt] ({x+i*.4},{-j*.5}) circle (.115);')
            L.append(node(x+.6,-1.28,'$8$ jetons',col))
        L.append(node(2.5,.95,'Deux groupes pris ; un groupe restant','otGreenDark'))
        L.append(node(2.5,-2,r'$16$ pris et $8$ restants : $16+8=24$','otGreenDark'))
    return tikz(L)
FIGURES['295_jetons_enonce']=collection24()
FIGURES['295_jetons_corrige']=collection24(True)

def quantite(n,k,total,unite='jetons',corrige=False,titre=None):
    L=[];part=total//n;col='otGreenDark' if corrige else 'otNavy'
    parts(L,n,k,vert=corrige)
    L.append(node(2.85,1.05,titre or f'Tout : ${total}$ {unite}'))
    if corrige:
        for i in range(n):L.append(node((i+.5)*5.7/n,.29,f'${part}$',col))
        L.append(node(2.85,-.62,rf'${k}$ parts : ${part}\times{k}={part*k}$ {unite}',col))
    return tikz(L)
FIGURES['295_cours_quantite']=quantite(5,3,40,corrige=True)
FIGURES['295_allee_enonce']=quantite(4,0,100,'m',titre='Allée entière : $100$ m')
FIGURES['295_allee_corrige']=quantite(4,3,100,'m',True,titre='Allée entière : $100$ m')

# Répétitions : la fraction indique la longueur de CHAQUE bande.
REPETITIONS={'cours':(3,2,5),'bandes':(3,5,4),'rubans':(7,3,4)}
def repetition(cle,corrige=False):
    nb,num,den=REPETITIONS[cle];L=[]
    if not corrige:
        step=.47 if cle!='rubans' else .43
        # Référence d'un mètre, séparée des bandes à assembler.
        parts(L,den,0,y=.4,w=den*step,h=.38)
        L.append(node(den*step/2,1.25,'Référence : $1$ m'))
        if cle=='rubans':
            for g in range(nb):
                x=(g%3)*1.9;y=-1.2-(g//3)*1.25
                L.append(rf'\begin{{scope}}[shift={{({x},{y})}}]')
                parts(L,num,num,w=num*step,h=.4)
                L.append(node(num*step/2,-.4,rf'${g+1}$ : $\dfrac{{{num}}}{{{den}}}$ m'))
                L.append(r'\end{scope}')
        else:
            for g in range(nb):
                y=-1.2-g*1.3
                parts(L,num,num,y,w=num*step,h=.4)
                L.append(node(num*step+.2,y+.2,rf'$\dfrac{{{num}}}{{{den}}}$ m',anchor='west'))
    else:
        total=nb*num;entier,reste=divmod(total,den)
        maxunits=(total+den-1)//den
        # Un rectangle prolongé jusqu'au mètre entier suivant.
        w=5.7;n=maxunits*den
        parts(L,n,total,w=w,vert=True)
        for k in range(maxunits+1):
            x=k*w/maxunits
            L.append(rf'\draw[otNavy,line width=1pt] ({x},-.08)--({x},.66);')
            L.append(node(x,-.37,f'${k}$',anchor='north'))
        L.append(node(2.85,1.2,'Longueur assemblée ; repères en mètres'))
        L.append(node(2.85,-1.12,rf'${nb}\times\dfrac{{{num}}}{{{den}}}=\dfrac{{{total}}}{{{den}}}$','otGreenDark'))
        L.append(node(2.85,-1.84,rf'Longueur : $\left({entier}+\dfrac{{{reste}}}{{{den}}}\right)$ m','otGreenDark'))
    return tikz(L)
FIGURES['295_cours_repetition']=repetition('cours',True)
FIGURES['295_bandes_enonce']=repetition('bandes')
FIGURES['295_bandes_corrige']=repetition('bandes',True)
FIGURES['295_rubans_enonce']=repetition('rubans')

def demi(n,corrige=False):
    L=[];w=5.7
    parts(L,2*n if corrige else n,n if corrige else 0,w=w,vert=corrige)
    L.append(node(w/2,1.05,f'Longueur entière : ${n}$ m'))
    if corrige:
        # Traits épais aux mètres ; ligne médiane déjà dans les demi-unités.
        for k in range(n+1):
            x=k*w/n
            L.append(rf'\draw[otNavy,line width=.85pt] ({x},0)--({x},.58);')
        q=(n-1)//2
        for x in [w/4,3*w/4]:L.append(node(x,-.64,rf'$\left({q}+\dfrac12\right)$ m','otGreenDark'))
        L.append(node(w/2,-1.4,r'Deux demi-mètres font un mètre','otGreenDark'))
    return tikz(L)
FIGURES['295_cours_demi']=demi(9,True)
FIGURES['295_impair_enonce']=demi(15)
FIGURES['295_impair_corrige']=demi(15,True)

def touts(corrige=False):
    L=[]
    for y,n,k,total,w,nom in [(0,2,1,18,2.85,'Malo'),(-2.45,3,1,36,5.7,'Aya')]:
        parts(L,n,k,y,w=w,vert=corrige)
        L.append(node(w/2,y+1.0,rf'{nom} : tout de ${total}$ cartes'))
        if corrige:
            v=total//n
            for i in range(n):L.append(node((i+.5)*w/n,y+.29,f'${v}$','otGreenDark'))
            L.append(node(w/2,y-.55,f'${v}$ cartes prises','otGreenDark'))
    return tikz(L)
FIGURES['295_touts_enonce']=touts()
FIGURES['295_touts_corrige']=touts(True)

RECONSTITUTIONS={'cours':(7,2,18,'L'),'cartes':(5,3,27,'cartes')}
def retrouver(cle,corrige=False):
    n,k,known,unit=RECONSTITUTIONS[cle];L=[];col='otGreenDark' if corrige else 'otNavy'
    parts(L,n,k,vert=corrige)
    L.append(node(2.85,1.05,f'Tout : ${known//k*n}$ {unit}' if corrige else 'Tout inconnu'))
    # Donnée collective séparée de la valeur individuelle des parts.
    x=k*5.7/n
    L.append(rf'\draw[{col},line width=.7pt] (0,-.12)--(0,-.28)--({x},-.28)--({x},-.12);')
    L.append(node(x/2,-.67,rf'${k}$ parts : ${known}$ {unit}',col))
    if corrige:
        for i in range(n):L.append(node((i+.5)*5.7/n,.29,f'${known//k}$',col))
        L.append(node(2.85,-1.45,rf'Une part : ${known}\div{k}={known//k}$ {unit}',col))
    return tikz(L)
FIGURES['295_cours_retrouver']=retrouver('cours',True)
FIGURES['295_retrouver_enonce']=retrouver('cartes')
FIGURES['295_retrouver_corrige']=retrouver('cartes',True)

def cuve(corrige=False):
    L=[];parts(L,12,7,vert=corrige)
    L.append(node(2.85,1.1,'Capacité entière : $72$ L'))
    if corrige:
        L.append(node(2.85,-.7,r'Présent : $7\times6=42$ L','otGreenDark'))
        L.append(node(2.85,-1.4,r'À ajouter : $5\times6=30$ L','otGreenDark'))
    else:L.append(node(2.85,-.7,r'$7$ parts pleines sur $12$ parts égales'))
    return tikz(L)
FIGURES['295_cuve_enonce']=cuve()
FIGURES['295_cuve_corrige']=cuve(True)

def livraisons(corrige=False):
    L=[]
    texts=[r'Stock initial : $80$ livres',r'Reste à midi : $50$ livres' if corrige else r'Reste à midi : $?$ livres',r'Stock final : $30$ livres' if corrige else r'Stock final : $?$ livres']
    fleches=[r'Matin : $30$ livres livrés' if corrige else r'Matin : $\dfrac38$ du stock initial',r'Après-midi : $20$ livres livrés' if corrige else r'Après-midi : $\dfrac25$ du reste']
    for j,t in enumerate(texts):
        y=-j*2.05;col='otGreenDark' if corrige and j else 'otNavy'
        L.append(rf'\node[draw={col},fill={col}!5,line width=.7pt,rounded corners=3pt,minimum width=5.7cm,minimum height=.68cm,text={col}] (b{j}) at (2.85,{y}) {{{t}}};')
        if j:
            L.append(rf'\draw[otMuted,line width=.7pt,-{{Stealth[length=1.7mm]}}] (b{j-1}.south)--(b{j}.north);')
            L.append(node(3.03,y+1.0,fleches[j-1],'otGreenDark' if corrige else 'otInk','west'))
    return tikz(L)
FIGURES['295_livraisons_enonce']=livraisons()
FIGURES['295_livraisons_corrige']=livraisons(True)

def ficelle():
    L=[];parts(L,24,21,vert=True)
    L.append(node(2.85,1.05,'Ficelle entière : $6$ m'))
    for k in range(7):
        x=k*5.7/6
        L.append(rf'\draw[otNavy,line width=.9pt] ({x},-.08)--({x},.66);')
        L.append(node(x,-.35,f'${k}$',anchor='north'))
    L.append(node(2.85,-1.12,r'$21$ quarts recouverts ; $3$ quarts libres','otGreenDark'))
    L.append(node(2.85,-1.85,r'$\dfrac{21}{4}+\dfrac34=\dfrac{24}{4}=6$','otGreenDark'))
    return tikz(L)
FIGURES['295_rubans_corrige']=ficelle()

def reserve(corrige=False):
    L=[]
    if not corrige:
        parts(L,5,3)
        L.append(node(2.85,1.05,'Stock initial : $120$ feuilles'))
        L.append(node(2.85,-.72,r'$3$ parts réservées sur $5$ parts égales'))
        L.append(node(2.85,-1.42,r'L’atelier utilisera $68$ feuilles de la réserve'))
    else:
        # La réserve reste une donnée de rangement, distincte de la consommation.
        parts(L,5,3,vert=True)
        L.append(node(2.85,1.05,r'$120$ feuilles au départ'))
        L.append(node(2.85,-.7,r'$72$ réservées ; $48$ non réservées','otGreenDark'))
        L.append(node(2.85,-1.5,r'$72-68=4$ réservées non utilisées','otGreenDark'))
        # Deux parties du stock restant, à la même échelle : 48 et 4 feuilles.
        L.append(r'\fill[otGreen!22] (0,-3) rectangle (5.2,-2.42);')
        L.append(r'\draw[otNavy,line width=.7pt] (0,-3) rectangle (5.2,-2.42);')
        L.append(r'\draw[otNavy,line width=.7pt] (4.8,-3)--(4.8,-2.42);')
        L.append(node(2.4,-3.48,r'$48$','otGreenDark'))
        L.append(node(5,-3.48,r'$4$','otGreenDark'))
        L.append(node(2.6,-4.2,r'Stock final : $48+4=52$ feuilles','otGreenDark'))
    return tikz(L)
FIGURES['295_reserve_enonce']=reserve()
FIGURES['295_reserve_corrige']=reserve(True)


# ---- ajouts de la refonte du 16/11/2026
def barre_parts(L,y,n,k,valeur,total_txt,col='otGreenDark',w=5.7):
    parts(L,n,k,y,w=w,vert=True)
    for i in range(n):L.append(node((i+.5)*w/n,y+.29,f'${valeur}$','otGreenDark' if i<k else 'otNavy'))
    L.append(node(w/2,y+1.0,total_txt))

def livraisons_barres():
    L=[]
    barre_parts(L,0,8,3,10,r'Matin : le tout est $80$ livres, $8$ parts de $10$')
    L.append(node(2.85,-.6,r'livrés : $3\times10=30$ ; restent $50$','otGreenDark'))
    barre_parts(L,-2.6,5,2,10,r'Après-midi : le tout est $50$ livres, $5$ parts de $10$',w=3.5625)
    L.append(node(1.78,-3.2,r'livrés : $2\times10=20$ ; restent $30$','otGreenDark'))
    return tikz(L)

def heure(n,k,titre,res):
    L=[];v=60//n
    barre_parts(L,0,n,k,v,titre)
    L.append(node(2.85,-.6,res,'otGreenDark'))
    return tikz(L)

def billes():
    L=[];parts(L,4,1,vert=True)
    for i in range(4):L.append(node((i+.5)*5.7/4,.29,'$7$','otGreenDark' if i==0 else 'otNavy'))
    L.append(node(2.85,1.0,'Tout : $28$ billes'))
    L.append(rf'\draw[otGreenDark,line width=.7pt] (0,-.12)--(0,-.28)--({5.7/4},-.28)--({5.7/4},-.12);')
    L.append(node(5.7/8,-.67,r'un quart : $7$ billes','otGreenDark'))
    L.append(node(2.85,-1.4,r'Le tout : $4\times7=28$ billes','otGreenDark'))
    return tikz(L)

FIGURES['295_livraisons_barres']=livraisons_barres()
FIGURES['295_cours_heure']=heure(4,3,'Une heure : $60$ minutes, $4$ quarts d’heure',r'$\dfrac34$ d’heure : $3\times15=45$ minutes')
FIGURES['295_heure_corrige']=heure(6,1,'Une heure : $60$ minutes, $6$ sixièmes',r'$\dfrac16$ d’heure : $60\div6=10$ minutes')
FIGURES['295_billes_corrige']=billes()

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def barre_r(L, y, n, valeur, titre, verts=(), oranges=(), w=5.7, h=.58):
    """Barre de n parts égales ; parts `verts` en vert, `oranges` en orange ; valeur écrite dans chaque part."""
    for i in range(n):
        c = 'otGreenDark!25' if i in verts else ('otOrange!30' if i in oranges else None)
        if c:
            L.append(rf'\fill[{c}] ({i * w / n:.3f},{y}) rectangle ({(i + 1) * w / n:.3f},{y + h});')
    L.append(rf'\draw[otNavy,line width=.7pt] (0,{y}) rectangle ({w},{y + h});')
    for i in range(1, n):
        L.append(rf'\draw[otNavy,line width=.6pt] ({i * w / n:.3f},{y})--({i * w / n:.3f},{y + h});')
    for i in range(n):
        c = 'otGreenDark' if i in verts else (OR if i in oranges else 'otNavy')
        L.append(node(f'{(i + .5) * w / n:.3f}', y + h / 2, f'${valeur}$', c))
    L.append(node(w / 2, y + 1.0, titre))


def accolade(L, y, x0, x1, texte, col='otGreenDark'):
    L.append(rf'\draw[{col},line width=.7pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] ({x0:.3f},{y})--({x1:.3f},{y});')
    L.append(node(f'{(x0 + x1) / 2:.3f}', y - .4, texte, col, 'north'))


def c295_fermier():
    L = []
    barre_r(L, 0, 3, r'30\text{ kg}', r'Récolte : $90$ kg, $3$ parts de $30$ kg', verts=(0, 1), oranges=(2,))
    accolade(L, -.12, 0, 3.8, r'vendus : $60$ kg')
    accolade(L, -.12, 3.8, 5.7, r'reste : $30$ kg', OR)
    barre_r(L, -3.0, 2, r'15\text{ kg}', r'Le reste : $30$ kg, $2$ moitiés de $15$ kg', verts=(0,), oranges=(1,), w=3.8)
    L.append(node(1.9, -3.55, r'donnés : $15$ kg ; il reste $15$ kg', 'otGreenDark', 'north'))
    return tikz(L)


def q4_3927():
    L = []
    barre_r(L, 0, 4, '6', r'Tout : $24$ jetons, $4$ quarts de $6$', verts=(0, 1, 2))
    accolade(L, -.12, 0, 4.275, r'$\dfrac34$ : $3\times6=18$ jetons')
    barre_r(L, -3.0, 3, '8', r'Même tout, $3$ tiers de $8$', verts=(0, 1), w=5.7)
    accolade(L, -3.12, 0, 3.8, r'$\dfrac23$ : $16$ jetons ; $18>16$', 'otNavy')
    return tikz(L)


def q4_3928():
    L = []
    barre_r(L, 0, 5, r'400', r'Tout : $2$ km $=2\,000$ m, $5$ parts de $400$ m', verts=(0, 1))
    accolade(L, -.12, 0, 2.28, r'montée : $2\times400=800$ m')
    return tikz(L)


def bandes_regle(n_bandes, num, den, total_m, w_m, titre, res):
    """Bandes de num/den m mises bout à bout sur une règle graduée en 1/den de m ; repère orange au total."""
    L = [node(w_m * (total_m + 1) / 2, 1.75, titre)]
    lb = num / den * w_m
    for b in range(n_bandes):
        c = 'otGreenDark!25' if b % 2 == 0 else 'otGreenDark!45'
        L.append(rf'\filldraw[fill={c},draw=otGreenDark,line width=.6pt] ({b * lb:.3f},.15) rectangle ({(b + 1) * lb:.3f},.6);')
    fin = max(total_m, n_bandes * num / den)
    m = int(fin + .999)
    L.append(rf'\draw[otNavy,line width=.75pt,-{{Stealth[length=1.8mm]}}] (0,0)--({m * w_m + .4:.3f},0);')
    for k in range(m * den + 1):
        x = k * w_m / den
        hh = .13 if k % den == 0 else .07
        L.append(rf'\draw[otNavy,line width=.6pt] ({x:.3f},{-hh})--({x:.3f},{hh});')
        if k % den == 0:
            L.append(node(f'{x:.3f}', -.3, f'${k // den}$', anchor='north'))
    L.append(rf'\draw[{OR},line width=1pt,dash pattern=on 3pt off 2pt] ({total_m * w_m:.3f},-.15)--({total_m * w_m:.3f},.85);')
    L.append(node(f'{total_m * w_m:.3f}', .9, f'${total_m}$ m', OR, 'south'))
    L.append(node(w_m * (total_m + 1) / 2, -.85, res, 'otGreenDark', 'north'))
    return tikz(L)


def q4_3937():
    L = []
    barre_r(L, 0, 2, '18', r'Tout : $36$ cartes, $2$ moitiés de $18$', verts=(0,))
    accolade(L, -.12, 0, 2.85, r'$18$ cartes : $\dfrac12$ du tout')
    return tikz(L)


def q4_3935():
    L = []
    barre_r(L, 0, 4, r'2+\frac12', r'Tout : $10$ m', verts=(0,))
    L.append(rf'\draw[otNavy,line width=.7pt,decorate,decoration={{brace,amplitude=4pt}}] (0,.7)--(2.85,.7);')
    L.append(rf'\draw[otNavy,line width=.7pt,decorate,decoration={{brace,amplitude=4pt}}] (2.85,.7)--(5.7,.7);')
    L[-3] = node(2.85, 1.75, r'Tout : $10$ m')
    L += [node(1.425, 1.0, r'moitié : $5$ m', 'otNavy', 'south'), node(4.275, 1.0, r'moitié : $5$ m', 'otNavy', 'south')]
    accolade(L, -.12, 0, 1.425, r'un quart : $\left(2+\dfrac12\right)$ m')
    return tikz(L)


def q4_3939():
    L = []
    barre_r(L, 0, 3, '8', r'La classe : $3$ tiers', verts=(0, 1))
    accolade(L, -.12, 0, 3.8, r'deux tiers : $16$ élèves, un tiers : $8$')
    L.append(node(2.85, -1.35, r'Le tout : $3\times8=24$ élèves', 'otGreenDark', 'north'))
    return tikz(L)


def q4_3942():
    L = []
    barre_r(L, 0, 3, r'24\text{ L}', r'Cuve pleine : $72$ L, $3$ tiers de $24$ L', verts=(1, 2), oranges=(0,))
    accolade(L, -.12, 0, 1.9, r'arrosage : $24$ L', OR)
    accolade(L, -.12, 1.9, 5.7, r'il reste $48$ L')
    return tikz(L)


def q4_3943():
    L = []
    barre_r(L, 0, 5, '10', r'Bon tout : les $50$ livres restants, $5$ parts de $10$', verts=(0, 1))
    accolade(L, -.12, 0, 2.28, r'$\dfrac25$ du reste : $20$ livres')
    barre_r(L, -3.0, 5, '16', r'Calcul de Yanis : $\dfrac25$ de $80$, mauvais tout', oranges=(0, 1))
    accolade(L, -3.12, 0, 2.28, r'$32$ livres : à rejeter', OR)
    return tikz(L)


def q4_3947():
    L = []
    barre_r(L, 0, 4, '15', r'Second stock : $4$ quarts', verts=(0, 1, 2))
    accolade(L, -.12, 0, 4.275, r'trois quarts : $45$ feuilles, un quart : $15$')
    L.append(node(2.85, -1.35, r'Le stock : $4\times15=60$ feuilles', 'otGreenDark', 'north'))
    return tikz(L)


FIGURES['295_cours_fermier'] = c295_fermier()
FIGURES['295_q4_3927'] = q4_3927()
FIGURES['295_q4_3928'] = q4_3928()
FIGURES['295_q4_3931'] = bandes_regle(5, 5, 4, 6, 1.0, r'Bandes de $\dfrac54$ m bout à bout', r'$5$ bandes : $\dfrac{25}{4}$ m $=\left(6+\dfrac14\right)$ m, plus que $6$ m')
FIGURES['295_q4_3937'] = q4_3937()
FIGURES['295_q4_3935'] = q4_3935()
FIGURES['295_q4_3939'] = q4_3939()
FIGURES['295_q4_3942'] = q4_3942()
FIGURES['295_q4_3943'] = q4_3943()
FIGURES['295_q4_3945'] = bandes_regle(8, 3, 4, 6, 1.05, r'Huit rubans de $\dfrac34$ m bout à bout', r'$8\times\dfrac34=\dfrac{24}{4}$ m $=6$ m : exactement la ficelle')
FIGURES['295_q4_3947'] = q4_3947()


def item(n,a):return {'fichier':n+'.png','alt':a}
C={'cours':{'296':{}},'fiches':{'234':{}},'exercices':{}}
for i,(n,a) in enumerate([
 ('295_cours_quantite','Quarante jetons répartis en cinq groupes de huit, trois groupes représentent vingt-quatre jetons'),
 ('295_cours_heure','Une heure partagée en quatre quarts de quinze minutes ; trois quarts font quarante-cinq minutes'),
 ('295_cours_repetition','Trois longueurs de deux cinquièmes de mètre donnent six cinquièmes de mètre'),
 ('295_cours_demi','Neuf mètres partagés en deux longueurs de quatre mètres et un demi-mètre'),
 ('295_cours_retrouver','Deux des sept parts valent dix-huit litres, chaque part vaut neuf litres et le tout soixante-trois litres')],1):C['cours']['296'][str(i)]=item(n,a)
C['fiches']['234']['1']=item('295_cours_quantite','Trois cinquièmes de quarante jetons : cinq parts de huit, trois prises')
C['fiches']['234']['2']=item('295_cours_retrouver','Retrouver le tout : deux parts valent dix-huit litres, sept parts soixante-trois litres')
ALT={
 'jetons_enonce':'Vingt-quatre jetons à partager en trois groupes égaux',
 'jetons_corrige':'Trois groupes de huit jetons : deux pris (seize), un restant (huit)',
 'allee_enonce':'Allée de cent mètres partagée en quatre parts égales',
 'allee_corrige':'Quatre quarts de vingt-cinq mètres ; trois quarts font soixante-quinze mètres',
 'heure_corrige':'Une heure en six sixièmes de dix minutes ; un sixième vaut dix minutes',
 'bandes_enonce':'Un mètre partagé en quarts et trois bandes de cinq quarts de mètre',
 'bandes_corrige':'Trois bandes de cinq quarts mises bout à bout : quinze quarts, trois mètres et trois quarts',
 'touts_enonce':'Lot de dix-huit cartes en deux parts et lot de trente-six cartes en trois parts',
 'touts_corrige':'La moitié de dix-huit est neuf ; le tiers de trente-six est douze',
 'impair_enonce':'Bande de quinze mètres à partager en deux',
 'impair_corrige':'Quinze mètres : deux moitiés de sept mètres et demi',
 'retrouver_enonce':'Trois cinquièmes de la boîte valent vingt-sept cartes ; tout inconnu',
 'retrouver_corrige':'Un cinquième vaut neuf cartes ; le tout vaut quarante-cinq cartes',
 'billes_corrige':'Un quart vaut sept billes ; le tout vaut vingt-huit billes',
 'cuve_enonce':'Cuve de soixante-douze litres remplie aux sept douzièmes',
 'cuve_corrige':'Un douzième vaut six litres : quarante-deux litres présents, trente à ajouter',
 'livraisons_enonce':'Stock de quatre-vingts livres, deux livraisons successives',
 'livraisons_barres':'Matin : trois huitièmes de quatre-vingts ; après-midi : deux cinquièmes de cinquante',
 'livraisons_corrige':'Trente livres le matin, vingt l’après-midi, trente restent',
 'rubans_enonce':'Un mètre en quarts et sept rubans de trois quarts de mètre',
 'rubans_corrige':'Ficelle de six mètres : vingt et un quarts recouverts, trois quarts libres',
 'reserve_enonce':'Cent vingt feuilles, trois cinquièmes réservés',
 'reserve_corrige':'Soixante-douze feuilles réservées, quarante-huit non réservées, quatre réservées non utilisées'}
for eid,noms in {
 3927:['jetons_enonce','jetons_corrige'],3928:['allee_enonce','allee_corrige','heure_corrige'],
 3931:['bandes_enonce','bandes_corrige'],3937:['touts_enonce','touts_corrige'],
 3935:['impair_enonce','impair_corrige'],3939:['retrouver_enonce','retrouver_corrige','billes_corrige'],
 3942:['cuve_enonce','cuve_corrige'],3943:['livraisons_enonce','livraisons_barres','livraisons_corrige'],
 3945:['rubans_enonce','rubans_corrige'],3947:['reserve_enonce','reserve_corrige']}.items():
    C['exercices'][str(eid)]={str(i):item('295_'+n,ALT[n]) for i,n in enumerate(noms,1)}
C['cours']['296']['6'] = item('295_cours_fermier', 'Récolte de 90 kg en trois tiers : 60 kg vendus, 30 kg restants partagés en deux moitiés de 15 kg')
for eid, alt in {3927: 'Vingt-quatre jetons : trois quarts font 18 jetons, deux tiers 16 jetons',
                 3928: 'Deux kilomètres en cinq parts de 400 m : la montée fait 800 m',
                 3931: 'Cinq bandes de cinq quarts de mètre dépassent six mètres d’un quart',
                 3937: 'Trente-six cartes en deux moitiés : 18 cartes font la moitié',
                 3935: 'Dix mètres en quatre quarts de deux mètres et demi',
                 3939: 'Deux tiers valent 16 élèves, un tiers 8 : la classe compte 24 élèves',
                 3942: 'Cuve de 72 L en trois tiers : 24 L pour l’arrosage, 48 L restent',
                 3943: 'Deux cinquièmes du reste de 50 livres : 20 ; le calcul sur 80 est rejeté',
                 3945: 'Huit rubans de trois quarts de mètre couvrent exactement six mètres',
                 3947: 'Trois quarts valent 45 feuilles, un quart 15 : le stock vaut 60 feuilles'}.items():
    _l = C['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = item('295_q4_%d' % eid, alt)

if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
    print(f'{len(FIGURES)} figures originales, correspondances écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
