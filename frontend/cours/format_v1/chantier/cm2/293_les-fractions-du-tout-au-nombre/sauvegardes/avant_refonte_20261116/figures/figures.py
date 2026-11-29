# -*- coding: utf-8 -*-
"""Fractions CM2 : bandes, mosaïques, reports et demi-droites style livre."""
from pathlib import Path
import json
from fractions import Fraction as F
FIGURES={}
DONNEES={}
def tikz(lines):return '\\begin{tikzpicture}\n'+'\n'.join(lines)+'\n\\end{tikzpicture}'
def node(x,y,s,col='otInk',anchor='center'):
    return rf'\node[anchor={anchor},text={col}] at ({x},{y}) {{{s}}};'
def band(L,n,k,y=0,width=5.8,vert=False,label=None):
    col='otGreenDark' if vert else 'otNavy'
    for i in range(k):L.append(rf'\fill[{col}!25] ({i*width/n},{y}) rectangle ({(i+1)*width/n},{y+.54});')
    L.append(rf'\draw[otNavy,line width=.7pt] (0,{y}) rectangle ({width},{y+.54});')
    for i in range(1,n):L.append(rf'\draw[otNavy,line width=.55pt] ({i*width/n},{y})--({i*width/n},{y+.54});')
    if label:L.append(node(width/2,y+.96,label,col))
def bandes(n,total,vert=False,titre=None):
    L=[];rows=max(1,(total+n-1)//n)
    for j in range(rows):
        y=-j*1.32
        band(L,n,min(n,max(0,total-j*n)),y,vert=vert,label='une unité')
    if titre:L.append(node(2.9,-rows*1.32+.22,titre,'otGreenDark' if vert else 'otInk'))
    return tikz(L)
FIGURES['293_cours_bande']=bandes(8,5,titre=r'$\dfrac58$ : cinq huitièmes')
FIGURES['293_cours_treize']=bandes(5,13,True,r'$\dfrac{13}{5}=2+\dfrac35$')
FIGURES['293_lecture_enonce']=tikz([]) # remplacée ci-dessous
L=[];band(L,8,5,0,label='Bande A : une unité');band(L,6,0,-1.7,label='Bande B : une unité')
FIGURES['293_lecture_enonce']=tikz(L)
FIGURES['293_lecture_corrige']=bandes(8,5,True,r'$5$ parts sur $8$ : $\dfrac58$')
FIGURES['293_sixiemes_corrige']=bandes(6,5,True,r'$\dfrac56$ : cinq cases sur six')
FIGURES['293_onze_enonce']=bandes(4,11)
FIGURES['293_onze_corrige']=bandes(4,11,True,r'$\dfrac{11}{4}=2+\dfrac34$')
FIGURES['293_sept_corrige']=bandes(4,7,True,r'$\dfrac74=1+\dfrac34$')
FIGURES['293_synthese_bandes']=bandes(6,23,True,r'$\dfrac{23}{6}=3+\dfrac56$')

# (entier de départ, dénominateur, nombre de pas, points donnés, points corrigés)
DROITES={
 'cours':(0,6,15,{}, {'A':8,'B':13}),
 'decalee':(4,4,4,{}, {'C':3}),
 'fiche':(2,5,5,{}, {'P':3}),
 'quarts':(0,4,12,{'A':5},{'A':5,'B':9,'C':11}),
 'promenade':(2,8,8,{'P':3},{'P':3,'F':7}),
 'synthese':(3,6,8,{}, {'L':5,'M':7})}
def droite(cle,corrige=False):
    debut,d,n,given,answers=DROITES[cle];w=5.8
    L=[rf'\draw[otNavy,line width=.75pt,-{{Stealth[length=1.8mm]}}] (-.15,0)--({w+.34},0);']
    for k in range(n+1):
        x=k*w/n;h=.12 if k%d==0 else .075
        L.append(rf'\draw[otNavy,line width=.65pt] ({x},{-h})--({x},{h});')
        if k%d==0:L.append(node(x,-.35,f'${debut+k//d}$',anchor='north'))
    for let,k in (answers if corrige else given).items():
        x=k*w/n;col='otGreenDark' if corrige else 'otNavy'
        L += [rf'\fill[{col}] ({x},0) circle (2.2pt);',node(x,.25,f'${let}$',col,'south')]
    if corrige:
        for j,(let,k) in enumerate(answers.items()):
            num=debut*d+k;q,r=divmod(num,d)
            frac=rf'\dfrac{{{num}}}{{{d}}}'
            mix=rf'{q}+\dfrac{{{r}}}{{{d}}}' if r else str(q)
            L.append(node(w/2,-1.12-j*.7,rf'${let}$ : ${frac}={mix}$','otGreenDark'))
    return tikz(L)
for c in DROITES:
    if c in ['cours','decalee','fiche']:
        FIGURES['293_'+c+'_droite']=droite(c,True)
    else:
        FIGURES['293_'+c+'_enonce']=droite(c)
        FIGURES['293_'+c+'_corrige']=droite(c,True)

def choix_unite(corrige=False,unite=False):
    L=[]
    if not unite:
        # Cinq morceaux de largeurs 0,5 ; 0,5 ; 0,5 ; 2 ; 2,3 (total 5,8).
        edges=[0,.5,1,1.5,3.5,5.8]
        L.append(r'\fill[otNavy!25] (0,0) rectangle (1.5,.54);')
        L.append(r'\draw[otNavy,line width=.7pt] (0,0) rectangle (5.8,.54);')
        for x in edges[1:-1]:L.append(rf'\draw[otNavy,line width=.55pt] ({x},0)--({x},.54);')
        L.append(node(2.9,.98,'Bande A : une unité'))
        band(L,12,7,-1.6,vert=corrige,label='Bande B : une unité')
        if corrige:L.append(node(2.9,-2.15,r'B : $\dfrac7{12}$','otGreenDark'))
        offset=-3.4
    else:offset=0
    # u = 2,9 cm ; v = 5,8 cm ; le morceau vaut u/2 = v/4.
    for y,w,n,label in [(offset,2.9,2,r'unité $u$'),(offset-1.55,5.8,4,r'unité $v$')]:
        band(L,n,1,y,width=w,vert=corrige,label=label)
    if corrige:
        L.append(node(2.9,offset-2.18,r'Une même longueur : $\dfrac12\,u=\dfrac14\,v$','otGreenDark'))
    return tikz(L)
FIGURES['293_unite_enonce']=choix_unite()
FIGURES['293_unite_corrige']=choix_unite(True)
FIGURES['293_unites_corrige']=choix_unite(True,True)

MESURES={'cours':(4,[('AB',7)]),'rubans':(6,[('AB',8),('CD',13)])}
def mesure(cle,solution=None):
    d,segments=MESURES[cle];step=.41 if cle=='rubans' else .72
    L=[]
    def segment(n,y,a,b,group=False):
        L.append(rf'\draw[otNavy,line width=.9pt] (0,{y})--({n*step},{y});')
        for k in range(n+1):L.append(rf'\draw[otNavy,line width=.55pt] ({k*step},{y-.08})--({k*step},{y+.08});')
        if a:L.append(node(-.18,y,f'${a}$',anchor='east'))
        if b:L.append(node(n*step+.17,y,f'${b}$',anchor='west'))
        if group:
            for j in range((n+d-1)//d):
                end=min(n,(j+1)*d);x0=j*d*step;x1=end*step
                L.append(rf'\draw[otGreenDark,line width=2.2pt] ({x0+.025},{y+.18})--({x1-.025},{y+.18});')
                lab='$u$' if end-j*d==d else rf'$\dfrac{{{end-j*d}}}{{{d}}}\,u$'
                L.append(node((x0+x1)/2,y+.55,lab,'otGreenDark'))
    segment(d,0,None,None)
    L.append(node(d*step/2,.55,r'Unité de longueur $u$'))
    for j,(name,n) in enumerate(segments):
        y=-1.6-j*1.8
        segment(n,y,name[0],name[1],solution==name)
        if solution==name:
            q,r=divmod(n,d)
            L.append(node(2.5,y-.65,rf'${name}=\dfrac{{{n}}}{{{d}}}\,u=\left({q}+\dfrac{{{r}}}{{{d}}}\right)u$','otGreenDark'))
    return tikz(L)
FIGURES['293_cours_mesure']=mesure('cours','AB')
FIGURES['293_rubans_enonce']=mesure('rubans')
FIGURES['293_rubans_AB']=mesure('rubans','AB')
FIGURES['293_rubans_CD']=mesure('rubans','CD')

def mosaique(total=0,vert=False):
    L=[];nb=max(1,(total+23)//24)
    for b in range(nb):
        y=-b*3.1;k=max(0,min(24,total-b*24));col='otGreenDark' if vert else 'otNavy'
        L.append(node(2.4,y+.58,'Une mosaïque : une unité'))
        for j in range(4):
            for i in range(6):
                if j*6+i<k:L.append(rf'\fill[{col}!25] ({i*.8},{y-j*.48}) rectangle ({(i+1)*.8},{y-(j+1)*.48});')
        for i in range(7):L.append(rf'\draw[otNavy,line width=.65pt] ({i*.8},{y})--({i*.8},{y-1.92});')
        for j in range(5):L.append(rf'\draw[otNavy,line width=.65pt] (0,{y-j*.48})--(4.8,{y-j*.48});')
    if vert:L.append(node(2.4,-nb*3.1+.45,rf'${total}$ vingt-quatrièmes','otGreenDark'))
    return tikz(L)
FIGURES['293_mosaique_enonce']=mosaique()
FIGURES['293_mosaique17_corrige']=mosaique(17,True)
FIGURES['293_mosaique25_corrige']=mosaique(25,True)

def item(n,alt):return {'fichier':n+'.png','alt':alt}
CORRESPONDANCE={'cours':{'294':{}},'fiches':{'232':{}},'exercices':{}}
for i,(n,a) in enumerate([
 ('293_cours_bande','Une unité partagée en huit parts égales, cinq sont colorées'),
 ('293_cours_treize','Treize cinquièmes regroupés en deux unités et trois cinquièmes'),
 ('293_cours_droite','Demi-droite graduée en sixièmes, points huit sixièmes et treize sixièmes'),
 ('293_decalee_droite','Portion de quatre à cinq graduée en quarts, C au troisième pas après quatre'),
 ('293_cours_mesure','Segment AB mesuré avec une unité de longueur partagée en quarts')],1):CORRESPONDANCE['cours']['294'][str(i)]=item(n,a)
CORRESPONDANCE['fiches']['232']['1']=item('293_fiche_droite','Portion de deux à trois en cinquièmes, P au troisième pas après deux')
for eid,noms in {
 3885:['lecture_enonce','lecture_corrige','sixiemes_corrige'],
 3886:['onze_enonce','onze_corrige','sept_corrige'],
 3889:['quarts_enonce','quarts_corrige'],
 3892:['unite_enonce','unite_corrige','unites_corrige'],
 3891:['rubans_enonce','rubans_AB','rubans_CD'],
 3899:['mosaique_enonce','mosaique17_corrige','mosaique25_corrige'],
 3903:['promenade_enonce','promenade_corrige'],
 3901:['synthese_enonce','synthese_bandes','synthese_corrige']}.items():
    CORRESPONDANCE['exercices'][str(eid)]={str(i):item('293_'+n,'Représentation de fractions : '+n.replace('_',' ')+' ; données en bleu et réponses complétées en vert') for i,n in enumerate(noms,1)}
if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(CORRESPONDANCE,ensure_ascii=False,indent=2),encoding='utf8')
    print(f'{len(FIGURES)} figures originales ; correspondance enregistrée.')
