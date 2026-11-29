# -*- coding: utf-8 -*-
"""Fractions d'une même unité : bandes originales, réponses en vert."""
from pathlib import Path
import json
def tex(n,d):return rf'$\frac{{{n}}}{{{d}}}$'
# (nombre d'unités dans la fenêtre, lignes (numérateur ou None, dénominateur, titre), correction)
SPECS={
 '294_cours_egalite':(1,[(2,3,'Deux tiers'),(4,6,'Quatre sixièmes')],True),
 '294_cours_numerateur':(1,[(3,4,'Trois quarts'),(3,6,'Trois sixièmes')],True),
 '294_cours_commun':(1,[(8,12,r'$\frac23=\frac8{12}$'),(9,12,r'$\frac34=\frac9{12}$')],True),
 '294_cours_somme':(1,[(2,8,r'Un quart : $2$ huitièmes'),(3,8,r'Trois huitièmes'),(5,8,r'Ensemble : $5$ huitièmes')],True),
 '294_egalite_enonce':(1,[(3,4,'Trois quarts donnés'),(None,8,'Même longueur à colorier')],False),
 '294_egalite_corrige':(1,[(3,4,'Trois quarts'),(6,8,'Six huitièmes : même longueur')],True),
 '294_huitiemes_enonce':(1,[(None,8,'Première bande à colorier'),(None,8,'Seconde bande à colorier')],False),
 '294_huitiemes_corrige':(1,[(3,8,'Trois huitièmes'),(5,8,'Cinq huitièmes')],True),
 '294_numerateur_enonce':(1,[(None,5,'Trois cinquièmes à colorier'),(None,8,'Trois huitièmes à colorier')],False),
 '294_numerateur_corrige':(1,[(3,5,'Trois cinquièmes'),(3,8,'Trois huitièmes')],True),
 '294_quarts_enonce':(1,[(None,4,'Une unité partagée en quarts')],False),
 '294_quarts_corrige':(1,[(2,4,r'$\frac14+\frac14=\frac24=\frac12$')],True),
 '294_depasse_enonce':(3,[(None,8,'Support en huitièmes à compléter')],False),
 '294_depasse_corrige':(3,[(19,8,r'$19$ huitièmes : $2$ unités et $3$ huitièmes')],True),
 '294_ruban_enonce':(1,[(7,8,'Ruban disponible : sept huitièmes')],False),
 '294_ruban_corrige':(1,[(7,8,'Avant la coupe : sept huitièmes'),(2,8,'Morceau coupé : deux huitièmes'),(5,8,'Reste : cinq huitièmes')],True),
 '294_gourde_enonce':(2,[(None,12,'Bouteille A : support en douzièmes'),(None,6,'Bouteille B : support en sixièmes')],False),
 '294_gourde_corrige':(2,[(11,12,'A : onze douzièmes de litre'),(7,6,'B : sept sixièmes de litre')],True),
 '294_lecture_enonce':(1,[(None,5,'Ana : support en cinquièmes'),(None,10,'Bilal : support en dixièmes'),(None,4,'Chloé : support en quarts')],False),
 '294_lecture_corrige':(1,[(12,20,'Ana : douze vingtièmes'),(14,20,'Bilal : quatorze vingtièmes'),(15,20,'Chloé : quinze vingtièmes')],True),
 '294_promenade_enonce':(2,[(None,8,'Support en huitièmes de kilomètre')],False),
 '294_promenade_corrige':(2,[(10,8,'Promenade : dix huitièmes de km'),(7,8,'Parcouru : sept huitièmes de km'),(3,8,'Reste : trois huitièmes de km')],True),
}
from fractions import Fraction as Fr
OR='otOrange!85!black'
REPERES={
 '294_cours_numerateur':[(Fr(3,6),'',OR),(Fr(3,4),'',OR)],
 '294_egalite_corrige':[(Fr(3,4),'',OR)],
 '294_huitiemes_corrige':[(Fr(3,8),'',OR),(Fr(5,8),'',OR)],
 '294_numerateur_corrige':[(Fr(3,8),'',OR),(Fr(3,5),'',OR)],
 '294_lecture_corrige':[(Fr(2,3),r'seuil $\frac23$',OR)],
 '294_gourde_corrige':[(Fr(1),'',OR)],
}
def bande(unites,lignes,corrige=False,cle=''):
    L=[];w=6.3;h=.58
    reps=REPERES.get(cle,[])
    for r,(num,den,titre) in enumerate(lignes):
        y=-r*2.15;col='otGreenDark' if corrige else 'otNavy';pas=w/(unites*den)
        L.append(rf'\node[text={col},anchor=south] at ({w/2},{y+.95}) {{{titre}}};')
        for k in range(unites*den):
            x=k*pas;fill='otGreen!35' if corrige and num is not None and k<num else ('otNavy!22' if num is not None and k<num else 'white')
            L.append(rf'\fill[{fill}] ({x},{y}) rectangle ({x+pas},{y+h});')
        L.append(rf'\draw[otNavy,line width=.8pt] (0,{y}) rectangle ({w},{y+h});')
        for k in range(1,unites*den):
            x=k*pas;large='1pt' if k%den==0 else '.4pt'
            L.append(rf'\draw[otNavy,line width={large}] ({x},{y})--({x},{y+h});')
        for j in range(unites+1):
            x=j*w/unites
            L.append(rf'\node[anchor=north,text=otMuted] at ({x},{y-.2}) {{${j}$}};')
        if r==len(lignes)-1:
            legende='unité : $1$ litre' if 'gourde' in cle else ('unité : $1$ kilomètre' if 'promenade' in cle else 'même unité de référence')
            dec=.55 if any(t for _,t,_ in reps) else 0
            for v,t,c in reps:
                x=float(v)*w/unites
                for rr in range(len(lignes)):
                    yr=-rr*2.15
                    L.append(rf'\draw[{c},line width=.9pt,dash pattern=on 3pt off 2pt] ({x:.3f},{yr-.12})--({x:.3f},{yr+h+.12});')
                if t:L.append(rf'\node[anchor=north,text={c}] at ({x:.3f},{y-.2}) {{{t}}};')
            L.append(rf'\node[anchor=north,text=otMuted] at ({w/2},{y-.77-dec}) {{{legende}}};')
    return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
FIGURES={k:bande(*v,cle=k) for k,v in SPECS.items()}

def droite(debut,fin,den,points,w=8.0):
    n=(fin-debut)*den;pas=w/n
    L=[rf'\draw[otNavy,line width=.75pt,-{{Stealth[length=1.8mm]}}] (-.15,0)--({w+.4},0);']
    for k in range(n+1):
        h=.13 if k%den==0 else .07
        L.append(rf'\draw[otNavy,line width=.6pt] ({k*pas:.3f},{-h})--({k*pas:.3f},{h});')
        if k%den==0:L.append(rf'\node[anchor=north,text=otInk] at ({k*pas:.3f},-.2) {{${debut+k//den}$}};')
    for j,(v,txt,col) in enumerate(points):
        x=(Fr(v)-debut)*den*pas
        L.append(rf'\fill[{col}] ({float(x):.3f},0) circle (2.2pt);')
        anc='south east' if j%2==0 else 'south west'
        L.append(rf'\node[anchor={anc},text={col}] at ({float(x):.3f},.2) {{{txt}}};')
    return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
FIGURES['294_cours_droite']=droite(0,2,6,[(Fr(5,6),r'$\frac56$','otNavy'),(Fr(7,6),r'$\frac76$','otGreenDark')])
FIGURES['294_partage_corrige']=droite(1,2,20,[(Fr(34,20),r'$\frac{17}{10}=\frac{34}{20}$','otNavy'),(Fr(35,20),r'$\frac74=\frac{35}{20}$','otGreenDark')])
def item(n,a):return {'fichier':n+'.png','alt':a}
CORRESPONDANCE={'cours':{'295':{}},'fiches':{'233':{'1':item('294_cours_egalite','Deux tiers et quatre sixièmes représentent une même longueur sur deux bandes de même unité')}},'exercices':{}}
for i,(n,a) in enumerate([
('294_cours_egalite','Deux tiers et quatre sixièmes : la même longueur malgré le changement de partage'),
('294_cours_numerateur','Trois quarts et trois sixièmes : à nombre de parts égal, les quarts sont plus grands'),
('294_cours_commun','Deux tiers et trois quarts représentés dans un même partage en douzièmes'),
('294_cours_somme','Un quart transformé en deux huitièmes, puis ajouté à trois huitièmes pour obtenir cinq huitièmes'),
('294_cours_droite','Demi-droite graduée en sixièmes : cinq sixièmes avant 1, sept sixièmes après 1')],1):CORRESPONDANCE['cours']['295'][str(i)]=item(n,a)
for eid,base,alt in [
(3909,'egalite','Même longueur à représenter en quarts puis en huitièmes'),
(3906,'huitiemes','Deux bandes de même unité partagées en huitièmes pour comparer trois et cinq parts'),
(3907,'numerateur','Bandes de même unité pour comparer trois cinquièmes et trois huitièmes'),
(3912,'quarts','Bande en quarts pour expliquer la réunion de deux quarts'),
(3919,'depasse','Bande de trois unités graduées en huitièmes pour représenter une somme au-delà de deux'),
(3921,'ruban','Ruban de sept huitièmes de mètre, retrait de deux huitièmes et longueur restante'),
(3922,'gourde','Partages en douzièmes et en sixièmes de litre pour situer les deux quantités par rapport à un litre'),
(3924,'lecture','Trois avancées dans un même livre représentées par des bandes de même unité'),
(3926,'promenade','Distances de la promenade entière, de la partie parcourue et du reste en huitièmes de kilomètre')]:
    CORRESPONDANCE['exercices'][str(eid)]={str(i):item(f'294_{base}_{s}',alt+(' ; support donné sans la réponse' if i==1 else ' ; réponses complétées en vert')) for i,s in [(1,'enonce'),(2,'corrige')]}
CORRESPONDANCE['exercices']['3910']={'1':item('294_partage_corrige','Demi-droite de 1 à 2 en vingtièmes : 34 vingtièmes avant 35 vingtièmes')}
CORRESPONDANCE['fiches']['233']['2']=item('294_cours_commun','Deux tiers et trois quarts dans un même partage en douzièmes')
if __name__=='__main__':
    (Path(__file__).parent/'correspondance.json').write_text(json.dumps(CORRESPONDANCE,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(FIGURES)} figures ; correspondances écrites.')
