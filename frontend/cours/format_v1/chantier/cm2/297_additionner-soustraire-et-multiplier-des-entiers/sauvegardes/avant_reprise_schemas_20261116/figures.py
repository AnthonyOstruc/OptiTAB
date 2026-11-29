# -*- coding: utf-8 -*-
"""Opérations et schémas CM2 ; chiffres alignés par rang, corrections vertes."""
from pathlib import Path
import json,re
FIGURES={}
def tikz(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def node(x,y,t,col='otInk',anchor='center',style=''):
    return rf'\node[anchor={anchor},text={col}{","+style if style else ""}] at ({x},{y}) {{{t}}};'
def fmt(n):return r'\,'.join(f'{n:,}'.split(','))
def digits(n,size):return list(str(n).rjust(size))
def row(L,values,y,col='otInk',step=.72):
    for i,v in enumerate(values):
        if str(v).strip():L.append(node(i*step,y,f'${v}$',col,style=r'font=\large'))
def rangs(L,size,y):
    for i,t in enumerate(['dm','m','c','d','u'][-size:]):L.append(node(i*.72,y,t,'otMuted',style=r'font=\small'))
ADDITIONS={'cours':(1548,276,1824,{1:1,2:1}),'affiches':(38476,7859,46335,{1:1,2:1,3:1,4:1})}
SOUSTRACTIONS={'cours':(6402,1785,4617,[5,13,9,12]),'etiquettes':(70200,2460,67740,[6,9,11,10,0])}
def addition(cle,corrige=False):
    a,b,total,carries=ADDITIONS[cle];size=len(str(total));L=[];right=(size-1)*.72
    rangs(L,size,1.5)
    row(L,digits(a,size),0);row(L,digits(b,size),-.68)
    L.append(node(-.65,-.68,'$+$','otNavy'))
    L.append(rf'\draw[otNavy,line width=.8pt] (-.4,-1.02)--({right+.4},-1.02);')
    if corrige:
        row(L,digits(total,size),-1.48,'otGreenDark')
        for power,v in carries.items():L.append(node((size-1-power)*.72,.72,f'${v}$','otGreenDark',style=r'font=\small'))
        L.append(node(right/2,-2.18,'Retenues en vert dans leur rang','otGreenDark'))
    else:L.append(node(right/2,-1.48,r'$\ldots\quad\ldots\quad\ldots$','otMuted'))
    return tikz(L)
def soustraction(cle,corrige=False):
    a,b,diff,exchange=SOUSTRACTIONS[cle];size=len(str(a));L=[];right=(size-1)*.72
    rangs(L,size,.72)
    if corrige:
        row(L,exchange,0,'otGreenDark')
        L.append(node(right/2,1.5,f'${fmt(a)}$ après échanges'))
    else:row(L,digits(a,size),0)
    row(L,digits(b,size),-.68)
    L.append(node(-.65,-.68,'$-$','otNavy'))
    L.append(rf'\draw[otNavy,line width=.8pt] (-.4,-1.02)--({right+.4},-1.02);')
    if corrige:row(L,digits(diff,size),-1.48,'otGreenDark')
    else:L.append(node(right/2,-1.48,r'$\ldots\quad\ldots\quad\ldots$','otMuted'))
    if corrige:L.append(node(right/2,-2.15,'dm : dizaines de mille ; m : milliers','otMuted',style=r'font=\small') if size==5 else node(right/2,-2.15,'m : milliers ; c : centaines','otMuted',style=r'font=\small'))
    return tikz(L)
PRODUITS={'cours':(286,34,1144,8580,9724),'etiquettes':(407,26,2442,8140,10582)}
def produit(cle,corrige=False):
    a,b,p1,p2,total=PRODUITS[cle];size=len(str(total));right=(size-1)*.72;L=[]
    row(L,digits(a,size),0);row(L,digits(b,size),-.68)
    L.append(node(-.65,-.68,r'$\times$','otNavy'))
    L.append(rf'\draw[otNavy,line width=.8pt] (-.4,-1.02)--({right+.4},-1.02);')
    for y,v in [(-1.48,p1),(-2.16,p2),(-2.96,total)]:
        if corrige:row(L,digits(v,size),y,'otGreenDark')
        else:L.append(node(right/2,y,r'$\ldots\quad\ldots\quad\ldots$','otMuted'))
    L.append(node(-.65,-2.16,'$+$','otNavy'))
    L.append(rf'\draw[otNavy,line width=.8pt] (-.4,-2.52)--({right+.4},-2.52);')
    if corrige:L.append(node(right/2,-3.68,rf'Lignes : $\times {b%10}$ puis $\times {b//10*10}$','otGreenDark'))
    return tikz(L)
def petits_produits():
    L=[]
    for shift,b,total,carry in [(0,6,2442,4),(-3.6,2,814,1)]:
        L.append(rf'\begin{{scope}}[shift={{(0,{shift})}}]')
        row(L,digits(407,4),0);row(L,digits(b,4),-.68)
        L.append(node(-.65,-.68,r'$\times$','otNavy'))
        L.append(r'\draw[otNavy,line width=.8pt] (-.4,-1.02)--(2.56,-1.02);')
        row(L,digits(total,4),-1.48,'otGreenDark')
        L.append(node(1.44,.72,f'${carry}$','otGreenDark',style=r'font=\small'))
        L.append(node(1.08,1.42,rf'Calcul par ${b}$'))
        L.append(r'\end{scope}')
    L.append(node(1.08,-5.92,r'Puis $814\times10=8\,140$','otGreenDark'))
    return tikz(L)
FIGURES['297_cours_addition']=addition('cours',True)
FIGURES['297_cours_soustraction']=soustraction('cours',True)
FIGURES['297_cours_produit']=produit('cours',True)
for c,fun in [('affiches',lambda v:addition('affiches',v)),('soustraction',lambda v:soustraction('etiquettes',v)),('produit',lambda v:produit('etiquettes',v))]:
    FIGURES[f'297_{c}_enonce']=fun(False);FIGURES[f'297_{c}_corrige']=fun(True)
FIGURES['297_produits_chiffres']=petits_produits()

def boites(texts,arrows=None,corrige=False):
    L=[];n=len(texts)
    for j,t in enumerate(texts):
        y=-j*1.85;col='otGreenDark' if corrige else 'otNavy'
        L.append(rf'\node[draw={col},line width=.7pt,rounded corners=3pt,minimum width=5.7cm,minimum height=.7cm,fill={col}!5,text={col}] (b{j}) at (2.85,{y}) {{{t}}};')
        if j:
            L.append(rf'\draw[otMuted,line width=.7pt,-{{Stealth[length=1.8mm]}}] (b{j-1}.south)--(b{j}.north);')
            if arrows:L.append(node(3.08,y+.93,arrows[j-1],'otMuted','west'))
    return tikz(L)
def decomp(corrige=False):
    col='otGreenDark' if corrige else 'otNavy';L=[]
    for x in [0,2.9]:L.append(rf'\draw[otNavy,line width=.8pt,rounded corners=3pt,fill=otSky] ({x},0) rectangle ({x+2.5},1.2);')
    L.append(node(2.7,1.75,r'$102$ répétitions de $18$'))
    L.append(node(1.25,.6,r'$100\times18$'))
    L.append(node(4.15,.6,r'$2\times18$'))
    L.append(node(1.25,-.6,r'$1\,800$' if corrige else '$?$',col))
    L.append(node(4.15,-.6,'$36$' if corrige else '$?$',col))
    if corrige:L.append(node(2.65,-1.4,r'$1\,800+36=1\,836$','otGreenDark'))
    return tikz(L)
FIGURES['297_decomp_enonce']=decomp()
FIGURES['297_decomp_corrige']=decomp(True)
def arbre(corrige=False):
    # Opérations en cercles et résultats dans des cases distinctes ; connexions entre bords.
    L=[];col='otGreenDark' if corrige else 'otNavy'
    for name,x,y,t in [('a',0,3.6,'$50$'),('b',1.7,1.8,'$3$'),('c',3.4,0,'$12$'),('d',5.4,0,'$5$')]:
        L.append(rf'\node[draw=otNavy,fill=otSky,rounded corners=2pt,minimum width=.72cm,minimum height=.55cm] ({name}) at ({x},{y}) {{{t}}};')
    for name,x,y,op,res in [('e',4.4,1.05,'-',7),('f',3.05,2.85,r'\times',21),('g',1.5,4.65,'-',29)]:
        L.append(rf'\node[circle,draw=otNavy,minimum size=.45cm,inner sep=0pt] ({name}o) at ({x},{y}) {{${op}$}};')
        val=f'${res}$' if corrige else '$?$'
        L.append(rf'\node[draw={col},fill={col}!5,minimum width=.8cm,minimum height=.55cm,rounded corners=2pt,text={col}] ({name}) at ({x},{y+.68}) {{{val}}};')
        L.append(rf'\draw[otNavy,line width=.65pt] ({name}o.north)--({name}.south);')
    for child,parent in [('c','eo'),('d','eo'),('b','fo'),('e','fo'),('a','go'),('f','go')]:L.append(rf'\draw[otNavy,line width=.65pt] ({child}.north)--({parent}.south);')
    return tikz(L)
FIGURES['297_arbre_enonce']=arbre()
FIGURES['297_arbre_corrige']=arbre(True)
FIGURES['297_bibliotheque_enonce']=boites([r'Stock initial : $?$ livres',r'Après livraison : $?$ livres',r'Stock final : $2\,840$ livres'],[r'$+1\,250$ livres',r'$-875$ livres'])
FIGURES['297_bibliotheque_corrige']=boites([r'Stock initial : $2\,465$ livres',r'Après livraison : $3\,715$ livres',r'Stock final : $2\,840$ livres'],[r'$+1\,250$ livres',r'$-875$ livres'],True)
def photos(corrige=False):
    L=[]
    for y,n,name in [(0,1,'Sam'),(-1.65,3,'Léa')]:
        for k in range(n):
            x=k*1.8;col='otGreenDark' if corrige else 'otNavy'
            L.append(rf'\draw[otNavy,line width=.7pt,fill={col}!10] ({x},{y}) rectangle ({x+1.8},{y+.6});')
            if corrige or name=='Sam':L.append(node(x+.9,y+.3,'$128$',col))
        L.append(node(0,y+1.04,name,'otInk','west'))
    if corrige:
        L.append(node(2.7,-2.2,r'Léa : $3\times128=384$','otGreenDark'))
        L.append(node(2.7,-2.9,r'Ensemble : $128+384=512$','otGreenDark'))
    return tikz(L)
FIGURES['297_photos_enonce']=photos()
FIGURES['297_photos_corrige']=photos(True)
FIGURES['297_sortie_enonce']=boites([r'$3$ classes de $24$ élèves ; $6$ adultes',r'Activités : $4+3$ euros par élève',r'Transport : $420$ euros pour le groupe',r'Budget disponible : $1\,000$ euros'])
FIGURES['297_sortie_corrige']=boites([r'$72$ élèves ; $78$ personnes',r'Activités : $72\times7=504$ euros',r'Total : $420+504=924$ euros',r'Reste : $1\,000-924=76$ euros'],corrige=True)


# ---- ajouts de la refonte du 16/11/2026 : sauts sur une droite pour le calcul mental
def sauts(points,sauts_txt,titre,unite,x0,col='otGreenDark',pos=None):
    """points : valeurs successives ; sauts_txt : étiquettes des sauts ; unite : cm par unité."""
    L=[];xs=pos or [(v-x0)*unite for v in points]
    xmin,xmax=min(xs),max(xs)
    L.append(rf'\draw[otNavy,line width=.8pt,-{{Stealth[length=2mm]}}] ({xmin-.4:.2f},0)--({xmax+.6:.2f},0);')
    for v,x in zip(points,xs):
        L.append(rf'\draw[otNavy,line width=.7pt] ({x:.2f},-.1)--({x:.2f},.1);')
        L.append(rf'\node[anchor=north,text=otInk] at ({x:.2f},-.2) {{${fmt(v)}$}};')
    for k in range(1,len(points)):
        a,b=xs[k-1],xs[k];h=.3+.32*abs(b-a)
        L.append(rf'\draw[{col},line width=.8pt,-{{Stealth[length=1.8mm]}}] ({a:.2f},.15) to[out=70,in=110] ({b:.2f},.15);')
        L.append(rf'\node[anchor=south,text={col}] at ({(a+b)/2:.2f},{h:.2f}) {{{sauts_txt[k-1]}}};')
    L.append(rf'\node[anchor=north,text=otNavy] at ({(xmin+xmax)/2:.2f},-.85) {{{titre}}};')
    return tikz(L)
FIGURES['297_cours_sauts']=sauts([457,460,465],[r'$+3$',r'$+5$'],r'$457+8$ : on complète à $460$, puis on ajoute le reste',.55,455)
FIGURES['297_cours_compense']=sauts([623,523,524],[r'$-100$',r'$+1$'],r'$623-99$ : on retire $100$, puis on rend $1$ (schéma non à l’échelle)',.045,520,pos=[5.2,0,1.4])
FIGURES['297_mental_corrige']=sauts([457,460,476],[r'$+3$',r'$+16$'],r'$457+19$ : $457+3=460$, puis $460+16=476$',.3,455)

def item(n,a):return {'fichier':n+'.png','alt':re.sub(r'(?<=[^\W\d_])(?=\d)|(?<=\d)(?=[^\W\d_])',' ',a)}
C={'cours':{'298':{}},'fiches':{'236':{}},'exercices':{}}
for i,(n,a) in enumerate([
 ('297_cours_addition','Addition en colonnes de 1548 et 276 avec deux retenues et résultat1824'),
 ('297_cours_soustraction','Soustraction de1785 à6402 après échanges en milliers centaines dizaines unités, résultat4617'),
 ('297_cours_produit','Multiplication posée286 par34, produits partiels1144 et8580, résultat9724'),
 ('297_cours_sauts','Droite : de 457 à 460 par un saut de 3, puis à 465 par un saut de 5'),
 ('297_cours_compense','Droite : de 623 on recule de 100 jusqu’à 523, puis on avance de 1 jusqu’à 524')],1):C['cours']['298'][str(i)]=item(n,a)
for eid,noms,alts in [
 (3969,['affiches_enonce','affiches_corrige'],['Addition en colonnes de38476 et7859 à compléter, sans résultat','Addition complétée46335, quatre retenues alignées par rang']),
 (3970,['soustraction_enonce','soustraction_corrige'],['Soustraction70200 moins2460 à compléter, sans échange ni résultat révélé','Soustraction après échanges, rangs6,9,11,10,0, puis résultat67740']),
 (3971,['produit_enonce','produits_chiffres','produit_corrige'],['Multiplication407 par26, lignes des produits partiels et du total à compléter','Produits407 fois6 et407 fois2 avec retenues4 et1, résultats2442 et814','Produit407 fois26, lignes2442 et8140 puis total10582']),
 (3978,['decomp_enonce','decomp_corrige'],['Cent deux répétitions de18 séparées en100 répétitions et2 répétitions, valeurs cherchées inconnues','Décomposition complétée1800 plus36 égale1836']),
 (3980,['arbre_enonce','arbre_corrige'],['Arbre du calcul50 moins trois fois la différence12 moins5, cases des résultats inconnues','Arbre complété avec les résultats7 puis21 puis29']),
 (3983,['bibliotheque_enonce','bibliotheque_corrige'],['Stock initial et intermédiaire inconnus, livraison1250, prêts875, stock final2840 livres','Stocks successifs2465 puis3715 puis2840 livres']),
 (3984,['photos_enonce','photos_corrige'],['Une barre pour Sam128 photos et trois barres égales pour Léa, sans total calculé','Trois groupes de128 donnent384 photos pour Léa et512 pour les deux collections']),
 (3989,['sortie_enonce','sortie_corrige'],['Données de la sortie, trois classes de24 élèves, six adultes, prix des activités et du transport, budget1000 euros','Sortie calculée72 élèves et78 personnes, activités504 euros, total924 euros et reste76 euros'])]:
    C['exercices'][str(eid)]={str(i):item('297_'+n,a) for i,(n,a) in enumerate(zip(noms,alts),1)}
C['exercices']['3979']={'1':item('297_mental_corrige','Droite : 457 plus 3 donne 460, puis plus 16 donne 476')}
C['fiches']['236']={'1':item('297_cours_addition','Addition posée de 1548 et 276 avec retenues'),'2':item('297_cours_produit','Multiplication posée de 286 par 34')}
if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
    print(f'{len(FIGURES)} figures originales, correspondance écrite.')
