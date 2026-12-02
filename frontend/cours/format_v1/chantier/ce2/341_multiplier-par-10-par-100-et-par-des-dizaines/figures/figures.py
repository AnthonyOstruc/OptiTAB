from pathlib import Path
import json,math
B='otNavy';G='otGreenDark'
def fmt(v):return f'{v:,}'.replace(',',' ')
def n(x,y,t,c=B,size=14):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def shift(a,m,corr=False,inverse=False,wrong=None):
 assert m in [10,100] and 0<=a*m<=10000
 k=1 if m==10 else 2;L=[n(2.3,2.15,'Brouillon de Noé' if wrong is not None else 'Retrouver le nombre de départ' if inverse and not corr else f'{fmt(a)} $\\times$ {m}',B,14)]
 for j,lab in enumerate(['DM','M','C','D','U']):L += [n(j*1.15,1.05,lab,B,12)]
 for j in range(4):L += [line((j+.5)*1.15,1.35,(j+.5)*1.15,-3.25,B+'!20','line width=.35pt')]
 L += [n(-1.45,0,'Avant',B,12),n(-1.45,-2.8,'Après',B,12),n(-1.45,-1.4,f'$\\times$ {m}',B,16)]
 for j,v in enumerate(str(a).rjust(5)):
  if inverse and not corr:L += [n(j*1.15,0,'?',B,18)]
  elif v!=' ':L += [n(j*1.15,0,v,B,18)]
 output=wrong if wrong is not None else a*m
 for j,v in enumerate(str(output).rjust(5)):
  if not corr and not inverse and wrong is None:L += [n(j*1.15,-2.8,'?',B,18)]
  elif v!=' ':L += [n(j*1.15,-2.8,v,G if corr else B,18)]
 if corr:
  for j,v in enumerate(str(a).rjust(5)):
   if v!=' ':L += [line(j*1.15,-.4,(j-k)*1.15,-2.3,G,'->')]
 L += [n(2.3,-3.95,'DM : dizaines de milliers',B,11),n(2.3,-4.55,'M : milliers ; C : centaines',B,11),n(2.3,-5.15,'D : dizaines ; U : unités',B,11)]
 return pic(L)
def material10():
 L=[n(1.8,2.05,'Chaque unité devient une dizaine',B,14)]
 for j in range(3):L += [rect(j*.4,0,.2,.2)]
 L += [line(1.3,.1,2.0,.1,B,'->'),n(1.65,.7,'$\\times$ 10',B,13)]
 for j in range(3):
  x=2.4+j*.5;L += [rect(x,-.9,.2,2.,G)]
  for row in range(1,10):L += [line(x,-.9+row*.2,x+.2,-.9+row*.2,G,'line width=.35pt')]
 L += [n(.5,-1.6,'3 unités',B,13),n(3.0,-1.6,'3 dizaines',G,13),n(1.8,-2.5,'3 $\\times$ 10 = 30',G,16)]
 return pic(L)
def material100():
 L=[n(1.9,2.9,'Une unité devient une centaine',B,14),rect(0,.8,.2,.2),line(.7,.9,1.5,.9,B,'->'),n(1.1,1.5,'$\\times$ 100',B,13),rect(2,0,2,2,G)]
 for j in range(1,10):L += [line(2+j*.2,0,2+j*.2,2,G,'line width=.35pt'),line(2,j*.2,4,j*.2,G,'line width=.35pt')]
 L += [n(.1,-.6,'1 unité',B,13),n(3,-.6,'1 centaine',G,13),n(1.9,-1.5,'1 $\\times$ 100 = 100',G,16)]
 return pic(L)
def rods(groups,per,corr=False):
 cols=2 if groups==4 else 3;rows=math.ceil(groups/cols);mid=((cols-1)*1.65+.74)/2
 L=[n(mid,3.1,f'{groups} groupes de {per} dizaines',B,14)]
 for i in range(groups):
  x=(i%cols)*1.65;y=-(i//cols)*2.8;c=G if corr else B;L += [rect(x-.2,y-.2,1.14,2.2,c)]
  for j in range(per):
   xx=x+j*.28;L += [rect(xx,y,.18,1.8,c)]
   for row in range(1,10):L += [line(xx,y+row*.18,xx+.18,y+row*.18,c,'line width=.35pt')]
 low=-(rows-1)*2.8
 L += [n(mid,low-1.1,'Chaque barre vaut 10 unités.',B,12),n(mid,low-2.0,f'{groups*per} dizaines = {groups*per*10} unités' if corr else 'Total : ?',G if corr else B,14)]
 return pic(L)
def packages(count,value,corr=False):
 cols=4 if count==24 else 3;rows=math.ceil(count/cols);width=1.2;step=1.55;mid=((cols-1)*step+width)/2
 L=[n(mid,1.3,f'{count} '+('boîtes' if count==24 else 'paquets')+f' de {value}',B,14)]
 for j in range(count):
  x=(j%cols)*step;y=-(j//cols)*.95;L += [rect(x,y-.3,width,.6,G if corr else B),n(x+width/2,y,str(value),B,12)]
 L += [n(mid,-rows*.95-.6,'Total : '+(fmt(count*value) if corr else '?'),G if corr else B,16)]
 return pic(L)
def units(corr=False):
 L=[n(1.5,1.5,'En unités, combien ?',B,14)]
 for j,(label,value) in enumerate([('56 unités',56),('56 dizaines',560),('56 centaines',5600)]):L += [n(0,-j*1.1,label,B,13),n(3.5,-j*1.1,fmt(value) if corr else '?',G if corr else B,18)]
 L += [line(1.8,.5,1.8,-2.65,B+'!20')]
 return pic(L)
FIGURES={'cours_unites_dizaines':material10(),'cours_dix':shift(724,10,True),'cours_unite_centaine':material100(),'cours_cent':shift(34,100,True),'cours_dizaines':rods(4,3,True),'fiche_dix':shift(724,10,True)}
for oid in range(4680,4689):
 if oid==4680:a,b=shift(427,10),shift(427,10,True)
 elif oid==4681:a,b=shift(406,10),shift(406,10,True)
 elif oid==4682:a,b=shift(23,100),shift(23,100,True)
 elif oid==4683:a,b=rods(6,3),rods(6,3,True)
 elif oid==4684:a,b=shift(608,10,inverse=True),shift(608,10,True)
 elif oid==4685:a,b=units(),units(True)
 elif oid==4686:a,b=packages(24,100),packages(24,100,True)
 elif oid==4687:a,b=packages(9,50),packages(9,50,True)
 else:a,b=shift(305,10,wrong=3005),shift(305,10,True)
 FIGURES[f'ex{oid}_enonce']=a;FIGURES[f'ex{oid}_corrige']=b
FIGURES['ex4682_dix_mille']=shift(100,100,True)
M={'cours':{'342':{}},'fiches':{'280':{}},'exercices':{}}
alts={'cours_unites_dizaines':'Trois unités deviennent trois barres de dix unités : 3 fois 10 égale 30. Barres et réponse vertes, unités de même taille.','cours_dix':'Tableau DM M C D U : 724 devient 7 240 après multiplication par 10, flèches d’un rang et résultat verts.','cours_unite_centaine':'Une unité devient une plaque de dix lignes et dix colonnes, cent unités de même taille ; 1 fois 100 égale 100 en vert.','cours_cent':'Tableau de numération : 34 devient 3 400, flèches de deux rangs et résultat verts.','cours_dizaines':'Quatre cadres, chacun avec trois barres de dix cases : douze dizaines, soit 120 unités ; réponse verte.'}
for j,key in enumerate(['cours_unites_dizaines','cours_dix','cours_unite_centaine','cours_cent','cours_dizaines'],1):M['cours']['342'][str(j)]={'fichier':key+'.png','alt':alts[key]}
M['fiches']['280']['1']={'fichier':'fiche_dix.png','alt':alts['cours_dix']}
details={4680:('Tableau DM M C D U, départ 427 et multiplication par 10 ; deuxième ligne à compléter.','427 devient 4 270 : trois chiffres prennent un rang vers la gauche, zéro final ; flèches et résultat verts.'),4681:('Tableau de numération, départ 406, produit par 10 à chercher ; aucun résultat donné.','406 devient 4 060, ancien zéro conservé et nouveau zéro des unités ; flèches et résultat verts.'),4682:('Tableau de numération, départ 23, produit par 100 à chercher.','23 devient 2 300 après deux rangs vers la gauche ; flèches et résultat verts.'),4683:('Six groupes de trois barres, chaque barre divisée en dix cases ; total à chercher.','Six groupes de trois barres de dix : dix-huit dizaines, soit 180 unités ; résultat vert.'),4684:('Tableau : nombre de départ inconnu, résultat donné 6 080 après multiplication par 10.','608 devient 6 080 ; facteur de départ retrouvé et changement de rang vérifié, flèches et résultat verts.'),4685:('Tableau : 56 unités, 56 dizaines et 56 centaines ; trois écritures en unités à compléter.','Tableau complété en vert : 56 unités valent 56 ; 56 dizaines valent 560 ; 56 centaines valent 5 600.'),4686:('Vingt-quatre cadres portant chacun 100 représentent les boîtes de trombones ; total inconnu.','Vingt-quatre boîtes de cent trombones, total 2 400 en vert.'),4687:('Neuf paquets portant chacun 50 représentent les feuilles pour neuf groupes ; total inconnu.','Neuf paquets de cinquante feuilles : total 450 en vert.'),4688:('Brouillon de Noé : 305 avant multiplication par 10, résultat proposé 3 005, à vérifier ; aucun corrigé donné.','Correction : 305 devient 3 050, le 5 arrive dans les dizaines et les deux zéros occupent leurs rangs ; flèches et résultat verts.')}
for oid in range(4680,4689):M['exercices'][str(oid)]={str(j):{'fichier':f'ex{oid}_{suffix}.png','alt':details[oid][j-1]} for j,suffix in [(1,'enonce'),(2,'corrige')]}
M['exercices']['4682']['3']={'fichier':'ex4682_dix_mille.png','alt':'100 multiplié par 100 devient 10 000 : le 1 des centaines arrive aux dizaines de milliers ; flèches et résultat verts.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def compare_x10(a):
    """Dix fois a (barres vertes) et a + 10 (barres bleues), à la même échelle."""
    u = 7.0 / (a * 10)
    L = [n(3.5, 1.45, f'{a} $\\times$ 10 et {a} + 10 : même échelle', B, 13)]
    for j in range(10):
        L += [rect(j * a * u, 0, a * u - .05, .6, G), n(j * a * u + (a * u - .05) / 2, .3, str(a), G, 10)]
    L += [n(3.5, -.45, f'dix fois {a} : {fmt(a * 10)}', G, 13)]
    L += [rect(0, -1.75, a * u - .05, .6, B), n((a * u - .05) / 2, -1.45, str(a), B, 10),
          rect(a * u, -1.75, 10 * u - .05, .6, B), n(a * u + (10 * u - .05) / 2, -1.45, '10', B, 9)]
    L += [n(3.5, -2.25, f'{a} plus 10 : {a + 10}', B, 13)]
    return pic(L)


def chaine_diz(g, d, corr=True):
    """g fois d dizaines : la table donne des dizaines, puis on convertit en unités."""
    c = G if corr else B
    L = [n(2, 1.0, f'{g} $\\times$ {d * 10}', B, 15),
         rect(0, -.3, 4, .8, B), n(2, .1, f'{g} fois {d} dizaines', B, 13),
         line(2, -.4, 2, -1.2, c, '->'), n(3.6, -.8, f'table : {g} $\\times$ {d} = {g * d}', c, 11),
         rect(0, -2.1, 4, .8, c), n(2, -1.7, f'{g * d} dizaines', c, 14),
         line(2, -2.2, 2, -3.0, c, '->'), n(3.6, -2.6, 'une dizaine = 10', c, 11),
         rect(0, -3.9, 4, .8, c), n(2, -3.5, f'{fmt(g * d * 10)} unités', c, 14)]
    return pic(L)


def paquets_mot(count, value, mot, corr=True):
    cols = 3; rows = math.ceil(count / cols); width = 1.2; step = 1.55; mid = ((cols - 1) * step + width) / 2
    L = [n(mid, 1.3, f'{count} {mot} de {value}', B, 14)]
    for j in range(count):
        x = (j % cols) * step; y = -(j // cols) * .95
        L += [rect(x, y - .3, width, .6, G if corr else B), n(x + width / 2, y, str(value), B, 12)]
    L += [n(mid, -rows * .95 - .6, 'Total : ' + (fmt(count * value) if corr else '?'), G if corr else B, 16)]
    return pic(L)


def reste_lot(total, pris, quoi):
    u = 6.0 / total
    L = [n(3, 1.2, f'Lot de {total} {quoi}', B, 14),
         rect(0, 0, pris * u, .7, B), n(pris * u / 2, .35, f'{pris} distribuées', B, 12),
         rect(pris * u, 0, (total - pris) * u, .7, G), n(pris * u + (total - pris) * u / 2, .35, str(total - pris), G, 12),
         n(3, -.6, f'il reste {total - pris} {quoi}', G, 14)]
    return pic(L)


def unites_gen(v, corr=True):
    L = [n(1.5, 1.5, 'En unités, combien ?', B, 14)]
    for j, (label, value) in enumerate([(f'{v} unités', v), (f'{v} dizaines', v * 10), (f'{v} centaines', v * 100)]):
        L += [n(0, -j * 1.1, label, B, 13), n(3.5, -j * 1.1, fmt(value) if corr else '?', G if corr else B, 18)]
    L += [line(1.8, .5, 1.8, -2.65, B + '!20')]
    return pic(L)


FIGURES['cours_ajouter_ou_multiplier'] = compare_x10(14)
FIGURES['cours_chaine_dizaines'] = chaine_diz(4, 3)
FIGURES['cours_probleme_paquets'] = paquets_mot(8, 20, 'paquets')
FIGURES['fiche_cent'] = shift(34, 100, True)
FIGURES['fiche_dizaines'] = chaine_diz(4, 3)
FIGURES['ex4680_q4_corrige'] = shift(58, 100, True)
FIGURES['ex4681_q3_corrige'] = compare_x10(18)
FIGURES['ex4681_q4_corrige'] = shift(805, 10, True)
FIGURES['ex4682_q3_corrige'] = shift(70, 100, True)
FIGURES['ex4682_q4_corrige'] = shift(45, 100, True)
FIGURES['ex4683_q3_corrige'] = chaine_diz(6, 3)
FIGURES['ex4683_q4_corrige'] = chaine_diz(5, 6)
FIGURES['ex4684_q3_corrige'] = shift(90, 100, True)
FIGURES['ex4684_q4_corrige'] = shift(60, 100, True)
FIGURES['ex4685_q1_corrige'] = chaine_diz(7, 8)
FIGURES['ex4685_q4_corrige'] = unites_gen(54)
FIGURES['ex4686_q4_corrige'] = paquets_mot(6, 100, 'boîtes')
FIGURES['ex4687_q3_corrige'] = reste_lot(500, 450, 'feuilles')
FIGURES['ex4687_q4_corrige'] = paquets_mot(9, 20, 'paquets')
FIGURES['ex4688_q3_corrige'] = shift(306, 10, True)
FIGURES['ex4688_q4_corrige'] = shift(403, 10, True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_zero_interieur'] = shift(406, 10, True)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
