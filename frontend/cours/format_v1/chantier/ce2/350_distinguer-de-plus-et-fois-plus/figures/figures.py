"""Comparaisons CE2 : bandes proportionnelles et groupes égaux."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=16):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!4,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def fmt(x):return f'{x:,}'.replace(',',r'\,')
def bracket(a,b,y,c=B):return [line(a,y,b,y,c),line(a,y-.10,a,y+.10,c),line(b,y-.10,b,y+.10,c)]
def marker(x,y,cubes=False,r=.10):
 return rect(x-.09,y-.09,.18,.18) if cubes else rf'\draw[{B},fill={B}!15] ({x:.6f},{y:.6f}) circle ({r:.3f});'
def dots(L,x,y,w,count,cubes=False):
 for j in range(count):L += [marker(x+w*(j+.5)/count,y,cubes)]
def additive(base,delta,corr,title,names=('Réf.','Autre'),reverse=False,objects=False):
 total=base+delta;w=7*base/total;c=G if corr else B
 L=[n(3.2,2.65,title,B,17),rect(0,0,w,.8,c if reverse else B),n(-1.25,.4,names[0],B,13),n(w/2,1.4,fmt(base) if corr or not reverse else '?',c if reverse else B,20)]
 L += [rect(0,-2.5,w,.8),rect(w,-2.5,7-w,.8),n(-1.25,-2.1,names[1],B,13)]
 L += bracket(w,7,-1.2)+[n((w+7)/2,-.55,str(delta),B,18),n(3.5,-3.3,fmt(total) if corr or reverse else '?',B if reverse else c,20)]
 if objects:
  dots(L,0,.4,w,base,objects=='cubes');dots(L,0,-2.1,w,base,objects=='cubes');dots(L,w,-2.1,7-w,delta,objects=='cubes')
 if corr:
  equation=f'{total} − {delta} = {base}' if reverse else f'{base} + {delta} = {total}'
  L += [n(3.5,-4.25,equation,G,18)]
 return L
def multiplicative(base,factor,corr,title,names=('Petite','Grande'),inverse=False,unit='',objects=False,mass=False):
 total=base*factor;w=7/factor;c=G if corr else B
 small=fmt(base)+(' '+unit if unit else '') if corr or not inverse else '?'
 large=fmt(total)+(' '+unit if unit else '') if corr or inverse else '?'
 L=[n(3.1,2.65,title,B,17),rect(0,0,w,.8,c if inverse else B),n(-1.25,.4,names[0],B,13),n(w/2,1.4,small,c if inverse else B,20),n(-1.25,-2.1,names[1],B,13)]
 for j in range(factor):
  L += [rect(j*w,-2.5,w,.8,c if inverse and corr else B)]
  if objects:
   # Deux rangées pour garder des billes bien séparées dans chaque groupe.
   for k in range(base):
    cols=(base+1)//2;x=j*w+w*(k%cols+1)/(cols+1);y=-1.91-.38*(k//cols)
    L += [marker(x,y,objects=='cubes',.075)]
 if objects:
  cols=(base+1)//2
  for k in range(base):
   x=w*(k%cols+1)/(cols+1);y=.59-.38*(k//cols)
   L += [marker(x,y,objects=='cubes',.075)]
 L += [n(3.5,-3.35,large,B if inverse else c,20),n(3.5,-4.15,f'{factor} parts égales',B,15)]
 if corr:
  eq=f'{fmt(total)} ÷ {factor} = {fmt(base)}' if inverse else f'{factor} × {fmt(base)} = {fmt(total)}'
  L += [n(3.5,-5.05,eq,G,18)]
  if mass:L += [n(3.5,-5.95,r'1\,000 g, soit 1 kg',G,18)]
 return L
def paired(base,factor,corr,names=('Lina','Noé','Sami'),objects=False):
 L=additive(base,factor,corr,f'{factor} de plus',names[:2],objects=objects)
 L += [r'\begin{scope}[yshift=-9.3cm]']
 L += multiplicative(base,factor,corr,f'{factor} fois autant',(names[0],names[2]),objects=objects)
 L += [r'\end{scope}']
 return pic(L)
def both_known(corr):
 # Les deux collections sont données ; le facteur et l’écart sont cherchés.
 L=[n(3.2,2.6,'Deux descriptions des mêmes cartes',B,16),rect(0,0,3.5,.8),n(-1.2,.4,'Noé',B,13),n(1.75,1.4,'15',B,20),rect(0,-2.5,7,.8),n(-1.2,-2.1,'Lina',B,13),n(3.5,-3.3,'30',B,20)]
 L += bracket(3.5,7,-1.2,G if corr else B)+[n(5.25,-.55,'15' if corr else '?',G if corr else B,18)]
 if corr:
  L += [line(3.5,-2.5,3.5,-1.7,G),n(1.75,-2.1,'15',G,16),n(5.25,-2.1,'15',G,16)]
 L += [n(3.5,-4.4,'Écart : '+('15 cartes' if corr else '?'),G if corr else B,17),n(3.5,-5.3,'Nombre de groupes : '+('2' if corr else '?'),G if corr else B,17)]
 if corr:L += [n(3.5,-6.3,'30 − 15 = 15',G,18),n(3.5,-7.15,'2 × 15 = 30',G,18)]
 return pic(L)

FIGURES={
 'cours_deux_sens_enonce':paired(6,3,False,objects='cubes'),
 'cours_deux_sens_corrige':paired(6,3,True,objects='cubes'),
 'cours_petite_enonce':pic(multiplicative(12,5,False,'Retrouver une pochette',('Pochette','Boîte'),True,'cartes')),
 'cours_petite_corrige':pic(multiplicative(12,5,True,'Retrouver une pochette',('Pochette','Boîte'),True,'cartes')),
 'cours_ecart_inverse':pic(additive(21,7,True,'Mila a sept billes de plus',('Noé','Mila'),True)),
 'fiche_deux_sens':paired(6,3,True,objects=False),
}
BUILD={
 4761:lambda c:paired(7,3,c,objects=True),
 4762:lambda c:pic(multiplicative(12,4,c,'Quatre prix identiques',('Album','Coffret'),unit='€')),
 4763:lambda c:pic(multiplicative(8,7,c,'La petite collection',('Pochette','Boîte'),True,'cartes')),
 4764:lambda c:pic(additive(12,6,c,'Longueurs en centimètres',('Bleu','Rouge'),True)),
 4765:lambda c:pic(multiplicative(12,3,c,'Trois fois moins d’images',('Sami','Mila'),True,'images')),
 4766:lambda c:pic(multiplicative(250,4,c,'Quatre masses identiques',('Petite','Grande'),unit='g',mass=True)),
 4767:lambda c:pic(multiplicative(8,4,c,'Quatre trajets B pour un trajet A',('B','A'),True,'km')),
 4768:both_known,
 4769:lambda c:paired(8,4,c,('Départ','Noé','Sami')),
}
for i,fn in BUILD.items():
 for suffix,corr in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(corr)
M={'cours':{'351':{}},'fiches':{'289':{}},'exercices':{}}
alts=['Un supplément de trois cubes et trois groupes de six, réponses masquées.','Neuf cubes avec le supplément et dix-huit avec les trois groupes, résultats verts.','Soixante cartes en cinq parts égales, contenu d’une pochette à chercher.','Douze cartes dans une pochette, cinq pochettes donnent soixante cartes.','Vingt-et-une billes pour Noé, sept de plus pour les vingt-huit de Mila.']
for j,name in enumerate(list(FIGURES)[:5],1):M['cours']['351'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['289']['1']={'fichier':'fiche_deux_sens.png','alt':'Un supplément de trois donne neuf ; trois groupes de six donnent dix-huit.'}
desc={4761:'Billes de Lina, supplément de trois pour Noé et trois groupes pour Sami.',4762:'Prix de l’album répété quatre fois pour le prix du coffret.',4763:'Cinquante-six cartes dans la boîte, sept parts égales pour retrouver la pochette.',4764:'Ruban rouge de dix-huit centimètres, écart de six et ruban bleu plus court.',4765:'Trente-six images de Mila représentées par trois collections égales à celle de Sami.',4766:'Une masse de deux cent cinquante grammes et quatre masses identiques pour la grande boîte.',4767:'Trajet A de trente-deux kilomètres correspondant à quatre trajets B identiques.',4768:'Collections de quinze et trente cartes, écart et nombre de groupes à comparer.',4769:'Huit jetons de référence, supplément de quatre ou quatre groupes identiques.'}
for i in BUILD:M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{suffix}.png','alt':desc[i]+(' Quantités cherchées masquées.' if j==1 else ' Réponses complétées en vert.')} for j,suffix in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def deux_descriptions(a, k, noms, objet):
    """Deux collections connues (a et k fois a) : écart et nombre de groupes."""
    b = a * k; w = 7 / k
    L = [n(3.2, 2.6, 'Deux descriptions des mêmes collections', B, 16), rect(0, 0, w, .8), n(-1.2, .4, noms[0], B, 13), n(w / 2, 1.4, str(a), B, 20),
         rect(0, -2.5, 7, .8), n(-1.2, -2.1, noms[1], B, 13), n(3.5, -3.3, str(b), B, 20)]
    L += bracket(w, 7, -1.2, G) + [n((w + 7) / 2, -.55, str(b - a), G, 18)]
    for j in range(1, k):
        L += [line(j * w, -2.5, j * w, -1.7, G)]
    for j in range(k):
        L += [n((j + .5) * w, -2.1, str(a), G, 16)]
    L += [n(3.5, -4.4, f'Écart : {b - a} {objet}', G, 17), n(3.5, -5.3, f'Nombre de groupes : {k}', G, 17),
          n(3.5, -6.3, f'{b} − {a} = {b - a}', G, 18), n(3.5, -7.15, f'{k} × {a} = {b}', G, 18)]
    return pic(L)


FIGURES['cours_coffret'] = pic(multiplicative(9, 4, True, 'Quatre prix identiques', ('Jeu', 'Coffret'), unit='€'))
FIGURES['cours_deux_descriptions'] = deux_descriptions(8, 3, ('Noé', 'Lina'), 'cartes')
FIGURES['cours_masses'] = pic(multiplicative(200, 3, True, 'Trois masses identiques', ('Petit', 'Grand'), unit='g'))
FIGURES['cours_fois_moins'] = pic(multiplicative(6, 4, True, 'Quatre fois moins', ('Petit', 'Grand'), True, 'jetons'))
FIGURES['fiche_petite'] = pic(multiplicative(12, 5, True, 'Retrouver une pochette', ('Pochette', 'Boîte'), True, 'cartes'))
FIGURES['fiche_ecart'] = pic(additive(21, 7, True, 'Mila a sept billes de plus', ('Noé', 'Mila'), True))
FIGURES['ex4761_q4_corrige'] = paired(7, 4, True, ('Lina', 'Zoé', 'Tom'), objects=True)
FIGURES['ex4762_q4_corrige'] = pic(multiplicative(15, 3, True, 'Trois prix identiques', ('Livre', 'Atlas'), unit='€'))
FIGURES['ex4763_q4_corrige'] = pic(multiplicative(9, 6, True, 'La petite collection', ('Pochette', 'Boîte'), True, 'cartes'))
FIGURES['ex4764_q4_corrige'] = pic(additive(17, 8, True, 'Longueurs en centimètres', ('Jaune', 'Vert'), True))
FIGURES['ex4765_q4_corrige'] = pic(multiplicative(10, 4, True, 'Quatre fois moins d’images', ('Tim', 'Lou'), True, 'images'))
FIGURES['ex4766_q4_corrige'] = pic(multiplicative(125, 8, True, 'Huit masses identiques', ('Moyenne', 'Grande'), unit='g', mass=True))
FIGURES['ex4767_q4_corrige'] = pic(multiplicative(9, 5, True, 'Cinq trajets D pour un trajet C', ('D', 'C'), True, 'km'))
FIGURES['ex4768_q4_corrige'] = deux_descriptions(12, 3, ('Zoé', 'Tom'), 'cartes')
FIGURES['ex4769_q4_corrige'] = paired(6, 5, True, ('Départ', 'Noé', 'Sami'))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
