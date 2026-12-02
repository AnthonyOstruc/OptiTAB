# -*- coding: utf-8 -*-
"""298 : partages, regroupements et potences françaises alignées."""
from pathlib import Path
import json
from fractions import Fraction
FIGURES={}
POTENCES={}
def tikz(lines):return '\\begin{tikzpicture}\n'+'\n'.join(lines)+'\n\\end{tikzpicture}'
def node(x,y,t,col='otNavy',opt=''):
    return rf'\node[text={col},font=\large,inner sep=1pt{opt}] at ({x:.3f},{y:.3f}) {{{t}}};'
def algorithme(a,b,dec=0):
    digits=str(a)+'0'*dec;n=len(str(a));start=1
    while start<n and int(digits[:start])<b:start+=1
    partial=int(digits[:start]);stages=[];q=''
    for pos in range(start-1,len(digits)):
        if pos>start-1:partial=stages[-1][3]*10+int(digits[pos])
        qi,r=divmod(partial,b);q+=str(qi);stages.append((pos,partial,b*qi,r,qi))
    if dec:q=q[:-dec]+','+q[-dec:]
    return digits,q,stages
def potence(a,b,dec=0,complete=True,mask=()):
    digits,q,stages=algorithme(a,b,dec);n=len(str(a));gap=.50
    # Un pas identique pour toutes les colonnes ; la virgule est entre elles.
    def xx(k):return k*gap
    sep=xx(len(digits)-1)+.56;qx=sep+.46;col='otGreenDark'
    L=[]
    for k,ch in enumerate(digits):L.append(node(xx(k),0,'$'+ch+'$'))
    if dec:L.append(node(xx(n-1)+gap/2,0,'$,$'))
    L+=[rf'\draw[otNavy,line width=.8pt] ({sep},.42)--({sep},-1.7);',rf'\draw[otNavy,line width=.8pt] ({sep},-.46)--({qx+(len(q.replace(",",""))-1)*gap+.34},-.46);',node(qx,0,'$'+str(b)+'$')]
    for k,ch in enumerate(q):
        if complete:t='$'+ch+'$';c=col
        elif mask and k not in mask:t='$'+ch+'$';c='otNavy'
        else:t='$?$';c='otMuted'
        before=q[:k].count(',')
        x=qx+(k-before)*gap-(gap/2 if ch==',' else 0)
        L.append(node(x,-.96,t,c))
    if complete:
        for j,(pos,partial,product,rest,qi) in enumerate(stages):
            y=-j*1.55
            if j:
                for k,ch in enumerate(str(partial)):
                    L.append(node(xx(pos-len(str(partial))+1+k),y,'$'+ch+'$',col))
            # Les soustractions sont alignées sur le rang traité.
            for k,ch in enumerate(str(product)):
                L.append(node(xx(pos-len(str(product))+1+k),y-.57,'$'+ch+'$',col))
            left=xx(pos-max(len(str(product)),len(str(partial)))+1)-.26
            L+=[node(left-.25,y-.57,'$-$',col),rf'\draw[otGreenDark,line width=.6pt] ({left},{y-.91})--({xx(pos)+.22},{y-.91});']
        pos=stages[-1][0];y=-(len(stages)-1)*1.55-1.30
        for k,ch in enumerate(str(stages[-1][3])):L.append(node(xx(pos-len(str(stages[-1][3]))+1+k),y,'$'+ch+'$',col))
    POTENCES[(a,b,dec)]=(digits,q,stages)
    return L
def jetons(a,n,partage=False,complete=False):
    L=[];q,r=divmod(a,n)
    if not complete:
        L.append(node(2.8,.8,rf'${a}$ jetons indivisibles'))
        for i in range(a):
            x=(i%10)*.54;y=-(i//10)*.52
            L.append(rf'\draw[otNavy,fill=otSky,line width=.6pt] ({x},{y}) circle (.14);')
        L.append(node(2.8,-((a-1)//10)*.52-.8,rf'Partager entre ${n}$ ou faire des paquets de ${n}$'))
        return L
    groups=n if partage else q;size=q if partage else n
    for g in range(groups):
        row=g//3;col=g%3;x=col*2.15;y=-row*1.65
        L.append(rf'\draw[otGreenDark,rounded corners=3pt,line width=.7pt] ({x-.25},{y-.5}) rectangle ({x+1.50},{y+.52});')
        for k in range(size):
            xx=x+(k%4)*.36;yy=y+.27-(k//4)*.43
            L.append(rf'\fill[otGreenDark] ({xx},{yy}) circle (.10);')
    y=-((groups-1)//3)*1.65-1.2
    label=rf'${groups}$ parts de ${size}$' if partage else rf'${groups}$ paquets de ${size}$'
    L.append(node(2.8,y,label,'otGreenDark'))
    for k in range(r):L.append(rf'\fill[otOrange] ({2.45+k*.4},{y-.7}) circle (.11);')
    L.append(node(2.8,y-1.3,rf'${r}$ jetons restent à part','otGreenDark'))
    return L
def bande(a,n,unit,answer=None,y=0):
    L=[node(3,y+.7,rf'Total : ${a}$ {unit}')]
    for k in range(n):
        x=k*6/n;c='otGreenDark' if answer else 'otNavy'
        L.append(rf'\draw[{c},fill=otSky,line width=.75pt] ({x},{y-.4}) rectangle ({x+6/n},{y+.25});')
        L.append(node(x+3/n,y-.075,'$'+(answer or '?')+'$',c))
    L.append(node(3,y-.95,rf'${n}$ parts égales ; mesures en {unit}', 'otMuted'))
    return L
def bande_potence(a,b,dec,unit,complete):
    q=algorithme(a,b,dec)[1].replace(',','{,}')
    L=bande(a,b,unit,q if complete else None)
    if complete:L +=[r'\begin{scope}[yshift=-2.3cm]']+potence(a,b,dec)+[r'\end{scope}']
    return L
def cartons(complete):
    L=[node(3,1.2,r'$1\,350$ bouteilles ; $8$ par carton')]
    for k in [0,1,3]:
        x=k*1.6
        c='otGreenDark' if complete else 'otNavy'
        L.append(rf'\draw[{c},rounded corners=3pt,fill=otSky] ({x-.5},-.5) rectangle ({x+.5},.5);')
        t=('6' if complete else '?') if k==3 else '8'
        L.append(node(x,0,'$'+t+'$',c))
    L.append(node(3.2,0,r'$\ldots$'))
    L.append(node(2.7,-1.15,'$168$ cartons pleins et $1$ incomplet' if complete else 'Combien de cartons pour tout transporter ?','otGreenDark' if complete else 'otMuted'))
    return L
def tickets(complete):
    L=[]
    for row,(title,value) in enumerate([('Tickets indivisibles','18'),('Euros partageables','18{,}75')]):
        y=-row*2.9;L.append(node(3,y+.8,title+' : total $75$'))
        for k in range(4):
            x=k*1.6;c='otGreenDark' if complete else 'otNavy'
            L.append(rf'\draw[{c},fill=otSky,rounded corners=3pt] ({x-.56},{y-.35}) rectangle ({x+.72},{y+.35});')
            L.append(node(x+.08,y,'$'+(value if complete else '?')+'$',c))
        if complete:L.append(node(2.6,y-1,'$3$ tickets à part' if row==0 else 'Tout est partagé ; reste nul','otGreenDark'))
    return L
def stage(complete):
    L=[node(3,1.2,'$83$ participants : équipes de $6$')];c='otGreenDark' if complete else 'otNavy'
    # Une équipe représentée concrètement, puis son nombre et le reste à part.
    L.append(rf'\draw[{c},rounded corners=3pt,fill=otSky] (.2,-.6) rectangle (2.2,.6);')
    for k in range(6):
        x=.65+(k%3)*.5;y=.25-(k//3)*.5
        L.append(rf'\fill[{c}] ({x},{y}) circle (.10);')
    L +=[node(4.3,.28,'$13$ équipes' if complete else 'Équipes ?' ,c),node(4.3,-.32,'$5$ à part' if complete else 'Reste ?',c)]
    L.append(node(3,-1.65,'$83$ participants : tables de $8$'))
    # Plateau et huit sièges distincts, sans donner le nombre de tables.
    L.append(rf'\draw[{c},fill=otSky,rounded corners=3pt] (.5,-3.05) rectangle (1.9,-2.45);')
    for k in range(8):
        x=.65+(k%4)*.36;y=-2.15 if k<4 else -3.35
        L.append(rf'\draw[{c},fill=white] ({x},{y}) circle (.11);')
    L.append(node(4.3,-2.75,'$11$ tables' if complete else 'Tables ?',c))
    L.append(node(3,-4.45,'$57$ L dans $4$ distributeurs de $15$ L'))
    # Le niveau vert reste sous la capacité maximale du distributeur.
    for k in range(4):
        x=.7+k*1.45
        if complete:L.append(rf'\fill[otGreen!35] ({x-.35},-6.7) rectangle ({x+.35},-5.275);')
        L.append(rf'\draw[{c},line width=.8pt] ({x-.35},-5.2)--({x-.35},-6.7)--({x+.35},-6.7)--({x+.35},-5.2);')
        L.append(node(x,-7.15,'$14{,}25$' if complete else '$?$',c))
    L.append(node(3,-7.9,'Litres par distributeur','otMuted'))
    return L

FIGURES['298_cours_partage']=tikz(jetons(37,5,True,True))
FIGURES['298_cours_potence']=tikz(potence(1258,6))
FIGURES['298_cours_decimale']=tikz(potence(23,4,2))
for nom,a,b,dec,mask in [('zero',3618,9,0,()),('estimer',59437,6,0,()),('reconstituer',12345,4,2,(1,3,5))]:
    for corr in [False,True]:FIGURES[f'298_{nom}_'+('corrige' if corr else 'enonce')]=tikz(potence(a,b,dec,corr,mask))
for corr in [False,True]:
    suffix='corrige' if corr else 'enonce'
    FIGURES['298_jetons_'+suffix]=tikz(jetons(23,4,False,corr))
    FIGURES['298_ruban_'+suffix]=tikz(bande_potence(27,4,2,'m',corr))
    FIGURES['298_spectacle_'+suffix]=tikz(bande_potence(47,5,1,'m',corr))
    FIGURES['298_cartons_'+suffix]=tikz(cartons(corr))
    FIGURES['298_tickets_'+suffix]=tikz(tickets(corr))
    FIGURES['298_stage_'+suffix]=tikz(stage(corr))


# ---- ajouts de la refonte du 16/11/2026 : multiples consécutifs et reste
def multiples(n,b,qs,titre,w=8.0):
    """Droite des multiples b*q pour q dans qs ; le nombre n placé entre deux multiples."""
    lo,hi=b*qs[0],b*qs[-1];u=w/(hi-lo)
    L=[rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.3,0)--({w+.5},0);']
    for q in qs:
        x=(b*q-lo)*u
        L.append(rf'\draw[otNavy,line width=.8pt] ({x:.2f},-.12)--({x:.2f},.12);')
        L.append(rf'\node[anchor=north,text=otInk] at ({x:.2f},-.2) {{${b*q}$}};')
        L.append(rf'\node[anchor=north,text=otMuted,font=\small] at ({x:.2f},-.7) {{${b}\times{q}$}};')
    q0=n//b;x0=(b*q0-lo)*u;xn=(n-lo)*u
    L.append(rf'\fill[otOrange!85!black] ({xn:.2f},0) circle (2.4pt);')
    L.append(rf'\node[anchor=south,text=otOrange!85!black] at ({xn:.2f},.75) {{${n}$}};')
    L.append(rf'\draw[otGreenDark,line width=1.4pt] ({x0:.2f},.3)--({xn:.2f},.3);')
    L.append(rf'\node[anchor=south,text=otGreenDark] at ({(x0+xn)/2:.2f},.32) {{reste ${n-b*q0}$}};')
    L.append(rf'\node[anchor=north,text=otNavy] at ({w/2:.2f},-1.3) {{{titre}}};')
    return L
FIGURES['298_cours_multiples']=tikz(multiples(23,4,[4,5,6],r'$23$ est entre $4\times5=20$ et $4\times6=24$ : quotient $5$, reste $3$'))
FIGURES['298_multiples_corrige']=tikz(multiples(507,8,[62,63,64],r'$507$ est entre $8\times63=504$ et $8\times64=512$ : quotient $63$, reste $3$'))

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'
PETIT = r',font=\normalsize'


def boite(L, x, y, w, h, t, c='otGreenDark', fill=None, opt=PETIT):
    L.append(rf'\filldraw[draw={c},line width=.7pt,rounded corners=2pt,fill={fill or c + "!8"}] ({x:.3f},{y:.3f}) rectangle ({x + w:.3f},{y + h:.3f});')
    if t:
        L.append(node(x + w / 2, y + h / 2, t, c, opt))


def c298_minibus():
    L = [node(3.3, 1.35, r'$45$ élèves, minibus de $8$ places', 'otNavy', PETIT)]
    for b in range(6):
        x = b * 1.15
        plein = b < 5
        c = 'otGreenDark' if plein else OR
        boite(L, x, 0, 1.0, .9, None, c)
        for k in range(8 if plein else 5):
            L.append(rf'\fill[{c}] ({x + .2 + (k % 4) * .2:.2f},{.65 - (k // 4) * .4:.2f}) circle (.07);')
    L.append(node(2.9, -.45, r'$5$ minibus pleins : $40$ élèves', 'otGreenDark', PETIT))
    L.append(node(6.33, -.45, r'$5$ élèves', OR, PETIT))
    L.append(node(3.3, -1.1, r'$45=8\times5+5$ : il faut $6$ minibus', 'otGreenDark', PETIT))
    return tikz(L)


def saut_multiple(a, b, d, titre, notes):
    """Droite de a à b (multiples de d) ; saut vert de a à b."""
    w = 5.6
    L = [rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.4,0)--({w + .6},0);']
    for v, x in [(a, 0), (b, w)]:
        L.append(rf'\draw[otNavy,line width=.8pt] ({x},-.12)--({x},.12);')
        L.append(node(x, -.45, f'${v:,}$'.replace(',', r'\,'), 'otInk', PETIT))
        L.append(node(x, -.95, rf'${d}\times{v // d}$', 'otMuted', r',font=\small'))
    L.append(rf'\draw[otGreenDark,line width=.8pt,-{{Stealth[length=2mm]}}] (.05,.15) to[out=50,in=130] ({w - .05},.15);')
    L.append(node(w / 2, 1.05, titre, 'otGreenDark', PETIT))
    for j, s in enumerate(notes):
        L.append(node(w / 2, -1.55 - .55 * j, s, 'otGreenDark', PETIT))
    return tikz(L)


def q4_4002():
    w = 6.4
    u = w / 8
    L = [rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] (-.3,0)--({w + .5},0);']
    for v in range(504, 513):
        x = (v - 504) * u
        big = v in (504, 512)
        L.append(rf'\draw[otNavy,line width={".8" if big else ".5"}pt] ({x:.2f},{-.12 if big else -.07})--({x:.2f},{.12 if big else .07});')
    for v, c in [(504, 'otInk'), (507, OR), (512, 'otInk')]:
        L.append(node((v - 504) * u, -.45, f'${v}$', c, PETIT))
    L.append(rf'\fill[{OR}] ({3 * u:.2f},0) circle (2.4pt);')
    L.append(rf'\draw[otNavy,line width=1.3pt] (0,.3)--({3 * u:.2f},.3);')
    L.append(node(1.5 * u, .6, r'reste $3$', 'otNavy', PETIT))
    L.append(rf'\draw[otGreenDark,line width=1.3pt] ({3 * u:.2f},.3)--({w:.2f},.3);')
    L.append(node(5.5 * u, .6, r'il manque $5$', 'otGreenDark', PETIT))
    L.append(node(w / 2, -1.05, r'$507+5=512=8\times64$ ; $3+5=8$', 'otGreenDark', PETIT))
    return tikz(L)


def q4_3993():
    L = [node(3.2, 1.45, r'$27$ m en $8$ morceaux égaux', 'otNavy', PETIT)]
    for k in range(8):
        boite(L, (k % 4) * 1.6, -(k // 4) * .75 + .55, 1.5, .55, r'$3{,}375$ m', 'otGreenDark', opt=r',font=\small')
    L.append(node(3.2, -.55, r'$27\div8=3{,}375$ ; $3{,}375\times8=27$', 'otGreenDark', PETIT))
    return tikz(L)


def q4_3997():
    L = [node(3.0, .95, r'$59\,437$ objets sur $3$ rayons', 'otNavy', PETIT)]
    for k in range(3):
        boite(L, k * 2.0, 0, 1.8, .6, r'$19\,812$')
    L.append(rf'\fill[{OR}] (6.25,.3) circle (.11);')
    L.append(node(6.25, -.25, r'$1$ à part', OR, r',font=\small'))
    L.append(node(3.0, -.8, r'$3\times19\,812+1=59\,437$ ; $1<3$', 'otGreenDark', PETIT))
    return tikz(L)


def q4_4006():
    h = .9
    L = [node(3.2, 1.85, r'$168\times6$ : $168$ packs à $6$ €', 'otNavy', PETIT)]
    x = 0
    for n, val, w in [(100, 600, 3.4), (60, 360, 2.2), (8, 48, .9)]:
        boite(L, x, 0, w, h, f'${val}$', 'otGreenDark', opt=r',font=\small')
        L.append(node(x + w / 2, h + .3, f'${n}$', 'otNavy', r',font=\small'))
        x += w + .08
    L.append(node(-.3, h / 2, '$6$', 'otNavy', PETIT))
    L.append(node(3.2, -.5, r'$600+360+48=1\,008$ €', 'otGreenDark', PETIT))
    return tikz(L)


def q4_4007():
    u = .14
    L = [node(3.3, .95, r'Ruban de $47$ m, morceaux de $6$ m', 'otNavy', PETIT)]
    for k in range(7):
        boite(L, k * 6 * u, 0, 6 * u, .5, '$6$', 'otGreenDark', opt=r',font=\small')
    boite(L, 42 * u, 0, 5 * u, .5, '$5$', OR, fill='otOrange!15', opt=r',font=\small')
    L.append(node(3.3, -.45, r'$47=6\times7+5$ : $7$ morceaux, chute de $5$ m', 'otGreenDark', PETIT))
    return tikz(L)


def q4_4010():
    L = [node(3.0, .95, r'$78$ € partagés en $4$ groupes', 'otNavy', PETIT)]
    for k in range(4):
        boite(L, k * 1.55, 0, 1.4, .6, r'$19{,}50$ €')
    L.append(node(3.0, -.5, r'$78=4\times19+2$ ; $2$ € $=20$ dixièmes $=4\times5$', 'otGreenDark', PETIT))
    L.append(node(3.0, -1.05, r'chacun : $19{,}5$ € ; $19{,}5\times4=78$', 'otGreenDark', PETIT))
    return tikz(L)


def q4_4004():
    L = [node(3.0, 1.0, r'$4$ distributeurs de $15$ L, $57$ L versés', 'otNavy', PETIT)]
    H, base = 1.5, -1.6
    for k in range(4):
        x = .7 + k * 1.45
        L.append(rf'\fill[otGreen!35] ({x - .35:.2f},{base}) rectangle ({x + .35:.2f},{base + H * 14.25 / 15:.3f});')
        L.append(rf'\fill[otOrange!30] ({x - .35:.2f},{base + H * 14.25 / 15:.3f}) rectangle ({x + .35:.2f},{base + H:.2f});')
        L.append(rf'\draw[otNavy,line width=.8pt] ({x - .35:.2f},{base + H + .05:.2f})--({x - .35:.2f},{base})--({x + .35:.2f},{base})--({x + .35:.2f},{base + H + .05:.2f});')
        L.append(node(x, base + .6, r'$14{,}25$', 'otGreenDark', r',font=\scriptsize'))
    L.append(node(6.3, base + H - .05, r'libre : $0{,}75$ L', OR, r',font=\small,anchor=west'))
    L.append(node(3.0, base - .45, r'$4\times15=60$ L ; $60-57=3$ L libres', 'otGreenDark', PETIT))
    return tikz(L)


FIGURES['298_cours_minibus'] = c298_minibus()
FIGURES['298_q4_3990'] = tikz(jetons(23, 5, False, True))
FIGURES['298_q4_3991'] = saut_multiple(3618, 3627, 9, r'$+9$', [r'$3\,618=9\times402$ ; multiple suivant : $3\,627$'])
FIGURES['298_q4_3993'] = q4_3993()
FIGURES['298_q4_3997'] = q4_3997()
FIGURES['298_q4_4002'] = q4_4002()
FIGURES['298_q4_4000'] = tikz(potence(12345, 4))
FIGURES['298_q4_4006'] = q4_4006()
FIGURES['298_q4_4007'] = q4_4007()
FIGURES['298_q4_4010'] = q4_4010()
FIGURES['298_q4_4004'] = q4_4004()


def item(name,alt):return {'fichier':'298_'+name+'.png','alt':alt}
CORRESPONDANCE={'cours':{'299':{
 '1':item('cours_partage','Cinq parts de sept jetons et deux jetons laissés à part, pour le partage de trente-sept jetons'),
 '3':item('cours_potence','Division française de 1258 par 6 complétée en vert : quotient 209 et reste 4'),
 '4':item('cours_decimale','Division française de 23 par 4 poursuivie jusqu’aux centièmes : quotient exact 5,75'),
 '2':item('cours_multiples','Droite des multiples de 4 : 23 entre 20 et 24, reste 3')}},'fiches':{'237':{'1':item('cours_partage','Partage de trente-sept jetons en cinq parts de sept, deux à part'),'2':item('cours_potence','Division posée de 1258 par 6')}},'exercices':{}}
PAIRES={3990:('jetons','Collection de vingt-trois jetons sans regroupement indiqué','Cinq paquets de quatre jetons en vert et trois jetons orange restant à part'),3991:('zero','Potence vierge pour diviser 3618 par 9, sans résultat ni calcul intermédiaire','Potence complétée en vert pour 3618 divisé par 9, avec zéro des dizaines et quotient 402'),3993:('ruban','Bande de vingt-sept mètres en quatre parts égales, dont les longueurs sont inconnues','Bande complétée en vert à 6,75 mètres par morceau et division française détaillée'),3997:('estimer','Potence vierge de 59437 divisé par 6, pour estimer puis calculer le quotient entier','Potence française complétée en vert : quotient 9906, zéro aux dizaines et reste une unité'),4000:('reconstituer','Potence de 12345 par 4 à compléter, quotient partiellement visible sans calcul intermédiaire','Potence complétée en vert pour 12345 par 4 : quotient exact 3086,25 et tous les calculs'),4006:('cartons','Cartons de huit bouteilles et dernier carton au contenu inconnu, pour transporter 1350 bouteilles','Cent soixante-huit cartons pleins de huit bouteilles et un carton de six, réponses en vert'),4007:('spectacle','Ruban de quarante-sept mètres en cinq parts égales, longueurs encore inconnues','Cinq morceaux de 9,4 mètres complétés en vert et division française arrêtée au dixième'),4010:('tickets','Deux partages de soixante-quinze en quatre : tickets indivisibles et euros partageables, sans réponses','Partages complétés en vert : dix-huit tickets par groupe avec trois restants, et 18,75 euros sans reste'),4004:('stage','Données du stage sportif pour les équipes, les places et la boisson, sans aucun résultat','Organisation complétée en vert : treize équipes et cinq participants, onze tables, 14,25 litres par distributeur')}
for eid,(nom,alt1,alt2) in PAIRES.items():CORRESPONDANCE['exercices'][str(eid)]={'1':item(nom+'_enonce',alt1),'2':item(nom+'_corrige',alt2)}
CORRESPONDANCE['exercices']['4002']={'1':item('multiples_corrige','Droite des multiples de 8 : 507 entre 504 et 512, reste 3')}
CORRESPONDANCE['cours']['299']['5'] = item('cours_minibus', 'Six minibus de huit places : cinq pleins et un sixième avec cinq élèves')
for eid, alt in {3990: 'Vingt-trois jetons : quatre paquets de cinq et trois jetons à part',
                 3991: 'Droite : de 3 618 à 3 627, le multiple de 9 suivant, en ajoutant 9',
                 3993: 'Huit morceaux de 3,375 m pour 27 m',
                 3997: 'Trois rayons de 19 812 objets et un objet à part',
                 4002: 'Droite de 504 à 512 : 507 a un reste de 3, il manque 5 pour atteindre 512',
                 4000: 'Division posée de 12 345 par 4 arrêtée aux unités : quotient 3 086, reste 1',
                 4006: 'Rectangle 168 sur 6 découpé en 100, 60 et 8 : 600, 360 et 48, total 1 008 €',
                 4007: 'Ruban de 47 m : sept morceaux de 6 m et une chute de 5 m',
                 4010: 'Quatre groupes de 19,50 € pour 78 €',
                 4004: 'Quatre distributeurs de 15 L remplis à 14,25 L : 3 L de place libre en tout'}.items():
    _l = CORRESPONDANCE['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = item('q4_%d' % eid, alt)

if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(CORRESPONDANCE,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(FIGURES)} figures ; correspondances écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
