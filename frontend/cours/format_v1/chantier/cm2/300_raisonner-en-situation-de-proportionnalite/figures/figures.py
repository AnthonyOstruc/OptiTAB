# -*- coding: utf-8 -*-
"""Lots, bandes de grandeurs, piles et chronologie ; aucun tableau."""
from pathlib import Path
import json
FIGURES={}
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def node(x,y,t,c='otNavy',size='large'):
    return rf'\node[text={c},font=\{size},inner sep=1pt] at ({x:.4f},{y:.4f}) {{{t}}};'
def cadre(x,y,w,h,c='otNavy',fill='otSky'):
    return rf'\draw[{c},line width=.75pt,fill={fill},rounded corners=2pt] ({x:.4f},{y:.4f}) rectangle ({x+w:.4f},{y+h:.4f});'
def livres(n,x,y,c='otNavy',pas=.42,colonnes=5):
    L=[]
    for k in range(n):
        xx=x+(k%colonnes)*pas;yy=y-(k//colonnes)*.8
        L +=[cadre(xx,yy,.30,.52,c),rf'\draw[{c},line width=.5pt] ({xx+.07},{yy+.06})--({xx+.07},{yy+.45});']
    return L
def cours_lots():
    L=[node(3,1,'Même prix pour chaque cahier')]
    for r,n in enumerate([3,6]):
        y=-r*1.6
        if n==3:L+=livres(3,.6,y)
        else:L+=livres(3,.25,y)+livres(3,2,y)
        L.append(node(4.5,y+.22,rf'${6 if n==3 else 12}$ euros','otGreenDark'))
    L.append(node(3,-2.6,'Deux lots identiques : deux fois le prix','otGreenDark'))
    return L
def recette(corr=False):
    L=[];c='otGreenDark' if corr else 'otNavy'
    for row,(n,m) in enumerate([(4,180),(8,360),(12,540),(2,90)]):
        y=-row*1.75;w=n*.45
        L.append(node(2.8,y+.7,rf'${n}$ personnes : '+(rf'${m}$ g' if row==0 or corr else 'masse à trouver'), 'otNavy' if row==0 else c))
        for k in range(n):L.append(cadre((6-w)/2+k*.45,y-.25,.45,.45,c))
    return L
def corde(corr=False,cours=False):
    L=[];c='otGreenDark' if corr else 'otNavy'
    rows=[([4],8),([3],6),([4,4,3],22)] if cours else [([3],6),([5],10),([3,5],16),([5,5,3],26)]
    if not corr and not cours:rows=rows[:2]
    fac=.5 if not cours else .55
    for r,(parts,prix) in enumerate(rows):
        y=-r*2.3;x=0
        label=rf'${sum(parts)}$ m : ${prix}$ euros'
        L.append(node(3.25,y+.75,label,'otNavy' if r<2 else c))
        for p in parts:
            L.append(cadre(x,y-.25,p*fac,.55,'otNavy' if r<2 else c))
            L.append(node(x+p*fac/2,y+.025,rf'${p}$ m','otNavy' if r<2 else c));x+=p*fac
        if r>=2:L.append(node(3.25,y-.8,' + '.join(rf'${p*2}$' for p in parts)+rf' $={prix}$ euros',c))
    return L
def plaques(corr=False):
    L=[];c='otGreenDark' if corr else 'otNavy'
    rows=[(3,21),(1,7),(5,35)] if corr else [(3,21),(5,None)]
    for i,(n,mm) in enumerate(rows):
        x=i*(2.4 if corr else 3.3)
        for k in range(n):L.append(cadre(x,-k*.38,1.6,.35,'otNavy' if i==0 else c))
        L.append(node(x+.8,1,rf'${n}$ plaque'+('s' if n>1 else '')))
        L.append(node(x+.8,-2.4,rf'${mm}$ mm' if mm is not None else 'Épaisseur ?','otNavy' if i==0 else c))
    return L
def pile(corr=False):
    L=[];c='otGreenDark' if corr else 'otNavy'
    for i,(n,h,lab) in enumerate([(160,1.6,'$24$ mm'),(200,2,'$30$ mm' if corr else 'Épaisseur ?')]):
        x=i*3.7
        L.append(cadre(x,0,2,h,'otNavy' if i==0 else c))
        # Traits fins pour suggérer des feuilles, sans transformer le dessin en tableau.
        for k in range(1,int(h*10)):L.append(rf'\draw[otRule,line width=.35pt] ({x+.06},{k*.1})--({x+1.94},{k*.1});')
        L +=[node(x+1,h+.65,rf'${n}$ feuilles'),node(x+1,-.6,lab,'otNavy' if i==0 else c)]
    if corr:
        L +=[node(2.85,-1.6,'Petit lot : $40$ feuilles, $6$ mm',c),node(2.85,-2.4,'Cinq petits lots : $6\\times5=30$ mm',c),node(2.85,-3.1,'Grande pile et petit lot : $24+6=30$ mm',c)]
    return L
def achat(corr=False):
    L=[node(2.9,1.2,'Une seule commande ; budget $30$ euros')]
    n=10 if corr else 6;c='otGreenDark' if corr else 'otNavy'
    L+=livres(n,.3,0,c,pas=.44,colonnes=5 if corr else 3)
    L.append(node(1.45,-1.3,rf'${n}$ carnets : '+('$25$ euros' if corr else '$15$ euros'),c))
    L.append(cadre(3.85,-.25,1.65,.9))
    L.append(node(4.67,.2,'$4$ euros'))
    L.append(node(4.67,-.85,'Livraison'))
    if corr:L.append(node(2.8,-2.3,'Total : $29$ euros ; reste : $1$ euro',c))
    return L
def riz(corr=False):
    L=[node(3,1.35,'Stock : $840$ g ; portions identiques')]
    if corr:
        cut=6*600/840
        for x,w,lab in [(0,cut,'$600$ g'),(cut,6-cut,'$240$ g')]:
            L +=[cadre(x,0,w,.65,'otGreenDark'),node(x+w/2,.325,lab,'otGreenDark')]
        L+=[node(cut/2,-.6,'$15$ personnes','otGreenDark'),node(cut+(6-cut)/2,-.6,'$6$ de plus','otGreenDark'),node(3,-1.5,'$21$ personnes ; tout le stock utilisé','otGreenDark')]
    else:
        L +=[cadre(0,0,6,.65),node(3,.325,'Riz disponible'),cadre(0,-2,6*240/840,.65),node(4.3,-1.65,'$240$ g pour $6$ personnes')]
    return L
DUREES=[6,2,1.5]
def pause(corr=False):
    L=[node(3,2.5,'Même débit pendant les deux ouvertures')];x=0
    for i,(t,lab) in enumerate(zip(DUREES,['Ouvert','Fermé','Ouvert'])):
        w=t*.65;c='otGreenDark' if corr and i!=1 else 'otNavy';fill='otRule!30' if i==1 else 'otSky'
        L +=[cadre(x,0,w,.6,c,fill),node(x+w/2,1.55 if i==1 else 1,lab),node(x+w/2,-1.1 if i==1 else -.5,'$'+str(t).replace('.','{,}')+'$ min')]
        if corr:L.append(node(x+w/2,.3,['$24$ L','$0$ L','$6$ L'][i],'otGreenDark'))
        x+=w
    L.append(node(3,-2,'Robinet fermé : aucun écoulement','otMuted'))
    if corr:L +=[node(3,-2.85,'Ouverture : $7{,}5$ min ; volume : $30$ L','otGreenDark'),node(3,-3.6,'Temps écoulé : $9{,}5$ min','otGreenDark')]
    else:L.append(node(3,-2.85,'Référence : $12$ L en $3$ min d’ouverture'))
    return L
def bouteille(x,y,c='otNavy',filled=True):
    return [rf'\draw[{c},fill='+('otSky' if filled else 'white')+rf',line width=.6pt] ({x},{y})--({x+.26},{y})--({x+.26},{y+.52})--({x+.18},{y+.65})--({x+.18},{y+.78})--({x+.08},{y+.78})--({x+.08},{y+.65})--({x},{y+.52})--cycle;']
def sortie(corr=False):
    L=[node(3,2.8,'$35$ enfants ; $2$ bouteilles pour $5$')]
    nb=3 if corr else 1
    for k in range(nb):
        x=k*2.15;c='otGreenDark' if corr else 'otNavy'
        L.append(cadre(x-.15,-.2,1.9,2.1,c))
        for j in range(6):L+=bouteille(x+(j%3)*.55,(j//3)*.95,c)
        L.append(node(x+.8,-.7,'$9$ euros',c))
    if corr:
        L +=[node(3,-1.7,'Achat : $18$ bouteilles ; besoin : $14$','otGreenDark'),node(3,-2.4,'Reste : $4$ bouteilles','otGreenDark'),node(3,-3.1,'Dépense : $27$ euros ; reste : $3$ euros','otGreenDark')]
    else:
        L +=[node(4.3,.9,'Un paquet'),node(4.3,.2,'de $6$ bouteilles'),node(3,-1.7,'Combien de paquets acheter ?')]
    return L
FIGURES['300_cours_lots']=tikz(cours_lots())
FIGURES['300_cours_corde']=tikz(corde(True,True))
FABRIQUES={'recette':recette,'corde':corde,'plaques':plaques,'pile':pile,'achat':achat,'riz':riz,'pause':pause,'sortie':sortie}
for nom,f in FABRIQUES.items():
    for corr in [False,True]:FIGURES['300_'+nom+('_corrige' if corr else '_enonce')]=tikz(f(corr))

# ---- ajouts de la refonte du 16/11/2026 : schémas de transformations (sans tableau de proportionnalité)
def chaine(niveaux,ops,x0=0,col='otGreenDark',y0=0):
    """niveaux : (texte gauche, texte droite, couleur) ; ops : étiquette de la transformation entre deux niveaux."""
    L=[];wg,wd,h,dy=2.5,2.1,.62,1.45
    for k,(g,d,c) in enumerate(niveaux):
        y=y0-k*dy
        L.append(rf'\filldraw[fill=otSky,draw={c},line width=.7pt,rounded corners=3pt] ({x0},{y}) rectangle ({x0+wg},{y+h});')
        L.append(rf'\node[text={c}] at ({x0+wg/2},{y+h/2}) {{{g}}};')
        L.append(rf'\filldraw[fill=otSky,draw={c},line width=.7pt,rounded corners=3pt] ({x0+wg+.3},{y}) rectangle ({x0+wg+.3+wd},{y+h});')
        L.append(rf'\node[text={c}] at ({x0+wg+.3+wd/2},{y+h/2}) {{{d}}};')
        if k:
            t=ops[k-1]
            for xa in (x0+wg/2,x0+wg+.3+wd/2):
                L.append(rf'\draw[{col},line width=.8pt,-{{Stealth[length=1.8mm]}}] ({xa},{y+dy-.06}) -- ({xa},{y+h+.06});')
            L.append(rf'\node[anchor=east,text={col}] at ({x0+wg/2-.12},{y+dy/2+.3}) {{{t}}};')
            L.append(rf'\node[anchor=west,text={col}] at ({x0+wg+.3+wd/2+.12},{y+dy/2+.3}) {{{t}}};')
    return L
FIGURES['300_cours_tableau']=tikz(chaine([('$4$ personnes','$180$ g','otNavy'),('$8$ personnes','$360$ g','otGreenDark')],[r'$\times2$'])
    +chaine([('$4$ personnes','$180$ g','otNavy'),('$2$ personnes','$90$ g','otGreenDark')],[r'$\div2$'],y0=-3.2))
FIGURES['300_cours_unite']=tikz(chaine([('$3$ plaques','$21$ mm','otNavy'),('$1$ plaque','$7$ mm','otGreenDark'),('$5$ plaques','$35$ mm','otGreenDark')],[r'$\div3$',r'$\times5$']))
FIGURES['300_cahiers_corrige']=tikz(chaine([('$3$ cahiers','$6$ €','otNavy'),('$9$ cahiers','$18$ €','otGreenDark')],[r'$\times3$'])+[
    r'\node[anchor=west,text=otOrange!85!black] at (5.15,-1.14) {affiché : $17$ €};',
    r'\node[anchor=north,text=otOrange!85!black] at (2.45,-1.65) {le prix affiché ne suit pas la règle};'])

# ------------------------------------------------------------------ reprise des schémas (16/11 soir)

OR = 'otOrange!85!black'


def avec_notes(L, notes, y, x=2.45):
    for k, (s, c) in enumerate(notes):
        L.append(rf'\node[anchor=north,text={c}] at ({x},{y - .55 * k:.2f}) {{{s}}};')
    return L


def q4_4048():
    u = .22
    L = [r'\node[anchor=south,text=otNavy] at (3.3,.75) {Budget : $30$ €};']
    L.append(rf'\filldraw[fill=otOrange!25,draw={OR},line width=.7pt] (0,0) rectangle ({4 * u:.2f},.6);')
    L.append(rf'\node[text={OR},font=\small] at ({2 * u:.2f},.3) {{$4$ €}};')
    for k in range(10):
        x0 = 4 * u + k * 2.5 * u
        L.append(rf'\filldraw[fill=otGreen!20,draw=otGreenDark,line width=.6pt] ({x0:.3f},0) rectangle ({x0 + 2.5 * u:.3f},.6);')
    L.append(rf'\draw[otNavy,line width=.7pt,dash pattern=on 2pt off 1.5pt] ({29 * u:.2f},0) rectangle ({30 * u:.2f},.6);')
    L.append(rf'\draw[otGreenDark,line width=.7pt,decorate,decoration={{brace,amplitude=4pt,mirror}}] ({4 * u:.2f},-.12)--({29 * u:.2f},-.12);')
    L.append(rf'\node[anchor=north,text=otGreenDark] at ({16.5 * u:.2f},-.3) {{$10$ carnets à $2{{,}}50$ € : $25$ €}};')
    L.append(rf'\node[anchor=north,text={OR}] at ({2 * u:.2f},-.3) {{livraison}};')
    L.append(rf'\node[anchor=south,text=otNavy,font=\small] at ({29.5 * u:.2f},.65) {{$1$ €}};')
    L.append(rf'\node[anchor=north,text={OR}] at (3.3,-.95) {{$11$ carnets : $27{{,}}50$ € $>26$ € : trop cher}};')
    return tikz(L)


FIGURES['300_cours_besoin'] = tikz(avec_notes(chaine([('$4$ enfants', '$2$ bouteilles', 'otNavy'), ('$20$ enfants', '$10$ bouteilles', 'otGreenDark')], [r'$\times5$']),
                                              [(r'achat par paquets de $6$ : $2$ paquets, $12$ bouteilles', OR), (r'il restera $2$ bouteilles', OR)], -1.75))
FIGURES['300_q4_4032'] = tikz(chaine([('$1$ place', '$8$ €', 'otNavy'), ('$5$ places', '$40$ €', 'otGreenDark'), ('$10$ places', '$80$ €', 'otGreenDark')], [r'$\times5$', r'$\times2$']))
FIGURES['300_q4_4033'] = tikz(chaine([('$4$ personnes', '$180$ g', 'otNavy'), ('$1$ personne', '$45$ g', 'otGreenDark'), ('$10$ personnes', '$450$ g', 'otGreenDark')], [r'$\div4$', r'$\times10$']))
FIGURES['300_q4_4035'] = tikz(chaine([('$5$ m', '$10$ €', 'otNavy'), ('$15$ m', '$30$ €', 'otGreenDark')], [r'$\times3$']))
FIGURES['300_q4_4036'] = tikz(chaine([('$1$ plaque', '$7$ mm', 'otNavy'), ('$8$ plaques', '$56$ mm', 'otGreenDark')], [r'$\times8$']))
FIGURES['300_q4_4042'] = tikz(chaine([('$40$ feuilles', '$6$ mm', 'otNavy'), ('$20$ feuilles', '$3$ mm', 'otGreenDark')], [r'$\div2$']))
FIGURES['300_q4_4048'] = q4_4048()
FIGURES['300_q4_4045'] = tikz(avec_notes(chaine([('$6$ personnes', '$240$ g', 'otNavy'), ('$30$ personnes', r'$1\,200$ g', 'otGreenDark')], [r'$\times5$']),
                                         [(r'stock : $840$ g ; il manque $360$ g', OR)], -1.75))
FIGURES['300_q4_4051'] = tikz(chaine([('$3$ min', '$12$ L', 'otNavy'), ('$1$ min', '$4$ L', 'otGreenDark'), (r'$12{,}5$ min', '$50$ L', 'otGreenDark')], [r'$\div3$', r'$\times12{,}5$']))
FIGURES['300_q4_4052'] = tikz(avec_notes(chaine([('$5$ enfants', '$2$ bouteilles', 'otNavy'), ('$10$ enfants', '$4$ bouteilles', 'otGreenDark')], [r'$\times2$']),
                                         [(r'besoin doublé, mais un seul paquet de $6$ dans les deux cas', OR), (r'le nombre de paquets ne double pas', OR)], -1.75))


def item(n,a):return {'fichier':'300_'+n+'.png','alt':a}
CORRESPONDANCE={'cours':{'301':{'1':item('cours_lots','Deux lots de trois cahiers identiques pour relier six cahiers au double du prix de trois cahiers'),'2':item('cours_corde','Morceaux de corde de quatre et trois mètres assemblés en onze mètres, prix additionnés en vert'),'3':item('cours_tableau','Quatre personnes 180 g : fois deux, huit personnes 360 g ; divisé par deux, deux personnes 90 g'),'4':item('cours_unite','Trois plaques 21 mm, divisé par trois : une plaque 7 mm, fois cinq : cinq plaques 35 mm')}},'fiches':{'239':{'1':item('cours_tableau','Même transformation sur les deux grandeurs'),'2':item('cours_unite','Passage par une plaque')}},'exercices':{}}
PAIRES={4033:('recette','Bandes de portions pour quatre, huit, douze et deux personnes, seule la masse pour quatre est donnée','Portions complétées en vert : 360 grammes pour huit, 540 pour douze, 90 pour deux'),4035:('corde','Deux morceaux de corde connus, trois mètres à six euros et cinq mètres à dix euros','Assemblages de cordes complétés en vert pour huit mètres à seize euros et treize mètres à vingt-six euros'),4036:('plaques','Pile de trois plaques, épaisseur totale de vingt et un millimètres, et cinq plaques dont l’épaisseur reste à déterminer','Pile de trois plaques de vingt et un millimètres au total, une plaque de sept millimètres et cinq plaques de trente-cinq millimètres au total, en vert'),4042:('pile','Pile de cent soixante feuilles de vingt-quatre millimètres, et pile de deux cents feuilles à étudier','Piles complétées en vert à trente millimètres, avec deux procédures par petit lot de quarante feuilles'),4048:('achat','Lot connu de six carnets coûtant quinze euros et livraison de quatre euros, budget trente euros','Dix carnets à vingt-cinq euros en vert, frais de quatre euros, total vingt-neuf euros et un euro restant'),4045:('riz','Stock de huit cent quarante grammes et portion connue de deux cent quarante grammes pour six personnes','Stock partagé en vert entre six cents grammes pour quinze personnes et deux cent quarante pour six personnes de plus'),4051:('pause','Chronologie de six minutes d’ouverture, deux minutes de fermeture sans eau et une minute et demie d’ouverture','Chronologie complétée en vert : vingt-quatre litres, zéro pendant la pause puis six litres, pour trente litres au total'),4052:('sortie','Un paquet de six bouteilles identiques à neuf euros, pour rechercher l’achat nécessaire à trente-cinq enfants','Trois paquets de six bouteilles en vert, besoin de quatorze, quatre bouteilles et trois euros restants')}
for eid,(nom,a,b) in PAIRES.items():CORRESPONDANCE['exercices'][str(eid)]={'1':item(nom+'_enonce',a),'2':item(nom+'_corrige',b)}
CORRESPONDANCE['exercices']['4039']={'1':item('cahiers_corrige','Trois cahiers 6 € ; fois trois : neuf cahiers devraient coûter 18 €, le prix affiché est 17 €')}
CORRESPONDANCE['cours']['301']['5'] = item('cours_besoin', 'Quatre enfants deux bouteilles, fois cinq : vingt enfants dix bouteilles ; achat de deux paquets de six')
for eid, alt in {4032: 'Une place 8 €, fois cinq : cinq places 40 €, fois deux : dix places 80 €',
                 4033: 'Quatre personnes 180 g, divisé par quatre : une personne 45 g, fois dix : 450 g',
                 4035: 'Cinq mètres 10 €, fois trois : quinze mètres 30 €',
                 4036: 'Une plaque 7 mm, fois huit : huit plaques 56 mm',
                 4042: 'Quarante feuilles 6 mm, divisé par deux : vingt feuilles 3 mm',
                 4048: 'Budget de 30 € : livraison 4 €, dix carnets à 2,50 €, 1 € restant',
                 4045: 'Six personnes 240 g, fois cinq : trente personnes 1 200 g ; le stock de 840 g ne suffit pas',
                 4051: 'Trois minutes 12 L, une minute 4 L, 12,5 minutes 50 L',
                 4052: 'Cinq enfants deux bouteilles, dix enfants quatre bouteilles ; un seul paquet dans les deux cas'}.items():
    _l = CORRESPONDANCE['exercices'].setdefault(str(eid), {})
    _l[str(len(_l) + 1)] = item('q4_%d' % eid, alt)

if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(CORRESPONDANCE,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(FIGURES)} figures, correspondances écrites.')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
