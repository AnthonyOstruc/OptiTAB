"""Fractions d’une même unité : partages, regroupements et graduations."""
from pathlib import Path
from fractions import Fraction
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=17):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B,filled=False):return rf'\draw[{c},fill={c+"!15" if filled else "white"},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def fr(a,d):return rf'$\dfrac{{{a}}}{{{d}}}$'
def bracket(a,b,y):return [line(a,y,b,y),line(a,y-.12,a,y+.12),line(b,y-.12,b,y+.12)]
def bands(rows,corr,title,footers=(),widths=None,unit=True):
 # role given : écriture connue ; read : coloriage donné à lire ; seek : coloriage à faire.
 L=[n(3.6,3.55 if unit else 2.1,title,B,16)]
 if unit:L += bracket(0,7.2,1.65)+[n(3.6,2.4,'1 unité entière',B,16)]
 for j,(a,d,role) in enumerate(rows):
  y=-2.8*j;w=7.2 if widths is None else widths[j]
  known=role in ('given','read');show=known or corr;col=G if corr and role=='seek' else B
  L += [n(-.45,y+.4,chr(65+j),B,14)]
  for k in range(d):L += [rect(k*w/d,y,w/d,.8,col,show and k<a)]
  if role=='given':label=fr(a,d);tc=B
  elif corr:label=fr(a,d);tc=G
  else:label=fr('?',d) if role=='seek' else '?';tc=B
  L += [n(8.1,y+.4,label,tc,21)]
 if corr:
  y=-2.8*(len(rows)-1)-1.25
  for j,text in enumerate(footers):L += [n(3.6,y-j*1.35,text,G,17)]
 return pic(L)
def selection(corr):
 rows=[(1,2),(2,4),(2,6),(3,6),(4,8),(5,12)]
 L=[n(3.6,2.55,'Retrouver les moitiés',B,16)]
 for j,(a,d) in enumerate(rows):
  y=-2.8*j
  for k in range(d):L += [rect(k*7.2/d,y,7.2/d,.8,B,k<a)]
  L += [n(8.1,y+.4,fr(a,d),B,21)]
  if j==0:L += [n(3.6,y-.8,'Référence : une moitié',B,15)]
  elif corr:L += [n(3.6,y-.8,'Même quantité : une moitié' if Fraction(a,d)==Fraction(1,2) else 'Ce n’est pas une moitié',G,16)]
 return pic(L)
def graduation(a,d,b,e,corr,title):
 assert Fraction(a,d)==Fraction(b,e)
 L=[n(3.6,3,title,B,16)]
 for j,den in enumerate((d,e)):
  y=-3*j
  L += [n(1.1,y-.8,'Quarts' if den==4 else 'Huitièmes' if den==8 else 'Moitiés',B,13),line(0,y,7.2,y),n(0,y+.8,'0',B,16),n(7.2,y+.8,'1',B,16)]
  for k in range(den+1):L += [line(k*7.2/den,y-.14,k*7.2/den,y+.14)]
 if corr:
  x=7.2*a/d
  L += [line(x,-.20,x,-2.8,G,'dashed')]
  for y in (0,-3):L += [rf'\fill[{G}] ({x:.6f},{y:.6f}) circle (.065);']
  L += [n(x,1.25,'A : '+fr(a,d),G,19),n(x,-4.2,'B : '+fr(b,e),G,19),n(3.6,-5.7,fr(a,d)+' = '+fr(b,e),G,21)]
 return pic(L)
def whole(corr,denoms=(5,9,12),title='Prendre toute la bande'):
 rows=[(d,d,'read') for d in denoms]
 return bands(rows,corr,title,[fr(d,d)+' = 1' for d in denoms])
def different(corr):
 return bands([(1,2,'read'),(1,2,'read')],corr,'Deux bandes de tailles différentes',['Même fraction : une moitié','Longueurs coloriées différentes'],[7.2,4.68],False)

FIGURES={
 'cours_recouper_enonce':bands([(2,3,'given'),(4,6,'seek')],False,'Même quantité, nouveau partage'),
 'cours_recouper_corrige':bands([(2,3,'given'),(4,6,'seek')],True,'Même quantité, nouveau partage',[fr(2,3)+' = '+fr(4,6)]),
 'cours_unite':whole(True,(6,),'Toute l’unité est prise'),
 'cours_graduation':graduation(1,2,2,4,True,'Une même position'),
 'fiche_egalite':bands([(2,3,'given'),(4,6,'seek')],True,'Recouper sans changer la quantité',[fr(2,3)+' = '+fr(4,6)]),
}
CASES={
4779:([(1,2,'read'),(5,10,'read')],'Deux bandes identiques',[fr(1,2)+' = '+fr(5,10)]),
4780:([(1,2,'seek'),(2,4,'seek'),(4,8,'seek')],'Une moitié après les pliages',[fr(1,2)+' = '+fr(2,4)+' = '+fr(4,8)]),
4781:([(1,4,'given'),(3,12,'seek'),(2,3,'given'),(6,9,'seek')],'Recompter les nouvelles parts',[fr(1,4)+' = '+fr(3,12),fr(2,3)+' = '+fr(6,9)]),
4783:([(2,5,'given'),(4,10,'seek')],'Coloriage et partie blanche',[fr(2,5)+' = '+fr(4,10),fr(3,5)+' = '+fr(6,10)+' (parties blanches)']),
4784:([(8,12,'given'),(2,3,'seek'),(4,6,'seek')],'Regrouper les douzièmes',[fr(8,12)+' = '+fr(2,3)+' = '+fr(4,6)]),
}
for i in range(4779,4788):
 for suffix,c in [('enonce',False),('corrige',True)]:
  if i in CASES:
   rows,title,foot=CASES[i];tex=bands(rows,c,title,foot)
  elif i==4782:tex=selection(c)
  elif i==4785:tex=different(c)
  elif i==4786:tex=whole(c)
  else:tex=graduation(3,4,6,8,c,'Une unité, deux graduations')
  FIGURES[f'ex{i}_{suffix}']=tex
M={'cours':{'353':{}},'fiches':{'291':{}},'exercices':{}}
alts=['Deux tiers donnés sur une bande et sixièmes à compléter sur une bande identique.','Deux tiers et quatre sixièmes recouvrent la même longueur de la même unité.','Six sixièmes recouvrent toute la bande et représentent une unité.','Une moitié et deux quarts repèrent la même position entre zéro et un.']
for j,name in enumerate(list(FIGURES)[:4],1):M['cours']['353'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['291']['1']={'fichier':'fiche_egalite.png','alt':'Deux tiers correspondent à quatre sixièmes après recoupage de chaque tiers en deux.'}
desc={4779:'Deux bandes identiques partagées en deux et dix parts, coloriages à lire.',4780:'La même bande partagée par pliages en deux, quatre et huit parts égales.',4781:'Quarts à représenter en douzièmes et tiers à représenter en neuvièmes.',4782:'Une moitié de référence et cinq coloriages à classer selon leur égalité à la moitié.',4783:'Deux cinquièmes à représenter en dixièmes et parties blanches correspondantes.',4784:'Huit douzièmes à regrouper en tiers puis en sixièmes sur la même unité.',4785:'Deux bandes de longueurs différentes dont chacune a une moitié coloriée.',4786:'Bandes entièrement coloriées avec cinq, neuf et douze parts égales.',4787:'Deux règles de même unité, l’une en quarts et l’autre en huitièmes.'}
for i in range(4779,4788):M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{suffix}.png','alt':desc[i]+(' Résultats à chercher.' if j==1 else ' Réponses complétées en vert.')} for j,suffix in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_lire'] = bands([(2,3,'read')],True,'Lire une fraction',['Deux parts prises sur trois parts égales'])
FIGURES['cours_quart_huitiemes'] = bands([(1,4,'given'),(2,8,'seek')],True,'Couper chaque quart en deux',[fr(1,4)+' = '+fr(2,8)])
FIGURES['cours_regrouper'] = bands([(4,6,'given'),(2,3,'seek')],True,'Regrouper les sixièmes par deux',[fr(4,6)+' = '+fr(2,3)])
FIGURES['cours_moities'] = bands([(1,2,'given'),(2,4,'seek'),(3,6,'seek'),(4,8,'seek')],True,'Plusieurs écritures de la moitié',[fr(1,2)+' = '+fr(2,4)+' = '+fr(3,6)+' = '+fr(4,8)])
FIGURES['cours_pieges'] = different(True)
FIGURES['fiche_regrouper'] = bands([(8,12,'given'),(2,3,'seek')],True,'Regrouper les douzièmes par quatre',[fr(8,12)+' = '+fr(2,3)])
FIGURES['fiche_graduation'] = graduation(3,4,6,8,True,'Une même graduation')
FIGURES['fiche_moities'] = bands([(1,2,'given'),(3,6,'seek'),(5,10,'seek')],True,'Toujours la moitié',[fr(1,2)+' = '+fr(3,6)+' = '+fr(5,10)])
FIGURES['ex4779_q4_corrige'] = bands([(1,2,'given'),(4,8,'seek')],True,'Une moitié en huitièmes',[fr(1,2)+' = '+fr(4,8)])
FIGURES['ex4780_q4_corrige'] = bands([(3,4,'given'),(6,8,'seek')],True,'Trois quarts en huitièmes',[fr(3,4)+' = '+fr(6,8)])
FIGURES['ex4781_q4_corrige'] = bands([(3,4,'given'),(9,12,'seek')],True,'Trois quarts en douzièmes',[fr(3,4)+' = '+fr(9,12)])
FIGURES['ex4782_q2_corrige'] = bands([(1,2,'given'),(2,6,'read'),(3,6,'seek')],True,'Il manque une part',['Il manque un sixième'])
FIGURES['ex4782_q4_corrige'] = bands([(1,3,'given'),(2,6,'seek'),(3,9,'seek'),(4,12,'seek')],True,'Plusieurs écritures du tiers',[fr(1,3)+' = '+fr(2,6)+' = '+fr(3,9)+' = '+fr(4,12)])
FIGURES['ex4783_q3_corrige'] = bands([(2,5,'given'),(2,10,'read'),(4,10,'seek')],True,'Deux dixièmes ne suffisent pas',['Il faut quatre dixièmes'])
FIGURES['ex4783_q4_corrige'] = bands([(4,5,'given'),(8,10,'seek')],True,'Quatre cinquièmes en dixièmes',[fr(4,5)+' = '+fr(8,10),fr(1,5)+' = '+fr(2,10)+' (partie blanche)'])
FIGURES['ex4784_q4_corrige'] = bands([(9,12,'given'),(3,4,'seek')],True,'Regrouper les douzièmes par trois',[fr(9,12)+' = '+fr(3,4)])
FIGURES['ex4785_q4_corrige'] = bands([(1,2,'read'),(2,4,'read')],True,'Deux bandes identiques',[fr(1,2)+' = '+fr(2,4),'Même longueur coloriée'])
FIGURES['ex4786_q4_corrige'] = bands([(10,10,'read'),(5,10,'seek')],True,'Une bande en dixièmes',[fr(10,10)+' = 1',fr(5,10)+' = '+fr(1,2)])
FIGURES['ex4787_q4_corrige'] = graduation(2,4,4,8,True,'Deux quarts et quatre huitièmes')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
