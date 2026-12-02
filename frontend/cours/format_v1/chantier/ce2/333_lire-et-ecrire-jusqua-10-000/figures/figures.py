from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,xx,yy,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({xx:.6f},{yy:.6f});'
def rect(x,y,w,h,c=B,fill=None):return rf'\draw[{c},line width=.8pt{",fill="+fill if fill else ""}] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def piece(x,y,rank,c=B):
 if rank==0:
  L=[rect(x-.22,y-.22,.44,.44,c,c+'!10'),line(x-.22,y+.22,x-.08,y+.36,c),line(x+.22,y+.22,x+.36,y+.36,c),line(x-.08,y+.36,x+.36,y+.36,c),line(x+.36,y+.36,x+.36,y-.08,c),line(x+.22,y-.22,x+.36,y-.08,c)]
 elif rank==1:
  L=[rect(x-.22,y-.22,.44,.44,c,c+'!10')]
  for j in range(1,10):L += [line(x-.22+j*.044,y-.22,x-.22+j*.044,y+.22,c,'line width=.3pt'),line(x-.22,y-.22+j*.044,x+.22,y-.22+j*.044,c,'line width=.3pt')]
 elif rank==2:
  L=[rect(x-.055,y-.25,.11,.5,c,c+'!10')]
  for j in range(1,10):L += [line(x-.055,y-.25+j*.05,x+.055,y-.25+j*.05,c,'line width=.3pt')]
 else:L=[rect(x-.075,y-.075,.15,.15,c,c+'!10')]
 return L
def material(counts,corr=False,answer=None,title='Matériel de numération'):
 h=max(counts)*.7;L=[n(2.55,h+1.8,title)]
 for j,count in enumerate(counts):
  x=j*1.7;L += [n(x,h+.9,'MCDU'[j])]
  for i in range(count):L+=piece(x,i*.7,j,G if corr else B)
 L += [n(2.55,-1,'M : milliers ; C : centaines'),n(2.55,-1.65,'D : dizaines ; U : unités')]
 if answer:L += [n(2.55,-2.5,answer,G)]
 return pic(L)
def reference():
 L=[n(2.55,4,'La valeur de chaque pièce')]
 for j,lab in enumerate(['1 000','100','10','1']):L+=piece(j*1.7,2,j)+[n(j*1.7,.9,lab),n(j*1.7,.2,['Millier','Centaine','Dizaine','Unité'][j])]
 return pic(L)
def abacus(counts=None,answer=None,title='Un chiffre à chaque rang',five=False):
 labels=['DM','M','C','D','U'] if five else list('MCDU');L=[n((len(labels)-1)*.75,4.5,title)]
 for j,lab in enumerate(labels):
  x=j*1.5;L += [line(x,0,x,3.3),n(x,-.5,lab)]
  if counts is None:L += [n(x,3.8,'?')]
  else:
   for k in range(counts[j]):L += [rf'\filldraw[draw={G if answer else B},fill={G if answer else B}!20] ({x:.6f},{.25+k*.32:.6f}) circle (.11);']
 if answer:L += [n((len(labels)-1)*.75,-1.4,answer,G)]
 L += [n((len(labels)-1)*.75,-2.25,'M : milliers ; C : centaines'),n((len(labels)-1)*.75,-2.9,'D : dizaines ; U : unités')]
 if five:L += [n(3,-3.55,'DM : dizaines de milliers')]
 return pic(L)
def dual_abacus(a,b,corr=False,labels=None):
 L=[]
 for counts,y,label in [(a,6.5 if b is not None else 0,labels[0] if labels else 'Avant'),(b,0,labels[1] if labels else 'Après')]:
  if counts is None:continue
  L += [n(2.25,y+4.3,label)]
  for j,count in enumerate(counts):
   x=j*1.5;L += [line(x,y,x,y+3.1),n(x,y-.5,'MCDU'[j])]
   for k in range(count):L += [rf'\filldraw[draw={G if corr else B},fill={G if corr else B}!20] ({x:.6f},{y+.25+k*.3:.6f}) circle (.1);']
 L += [n(2.25,-1.4,'M : milliers ; C : centaines'),n(2.25,-2.05,'D : dizaines ; U : unités')]
 return pic(L)
def counters(corr=False,course=False):
 L=[]
 sets=[(['1 998','1 999','2 000','2 001'],'Une unité de plus à chaque pas')] if course else [(['3 998','3 999','4 000','4 001','4 002'],'Une unité de plus'),(['9 998','9 999','10 000'],'Dernier passage à compléter')]
 for row,(vals,title) in enumerate(sets):
  y=-row*3;L += [n(2.6,y+1.2,title)]
  for j,val in enumerate(vals):
   x=j*1.4;known=course or j<2;c=G if corr and not known else B
   L += [rect(x,y-.3,1.15,.6,c),n(x+.575,y,val if known or corr else '?',c)]
 if corr and not course:L += [n(2.6,-4.2,'10 000 : dix milliers',G)]
 return pic(L)
def cards(corr=False):
 L=[n(2.4,3,'Quatre cartes, chacune une seule fois')]
 for row,(vals,lab) in enumerate([('0258','Cartes disponibles')] if not corr else [('2058','Le plus petit nombre'),('8520','Le plus grand nombre')]):
  y=-row*2.5;L += [n(2.4,y+1.5,lab,G if corr else B)]
  for j,k in enumerate(vals):L += [rect(j*1.5,y,.9,.8,G if corr else B),n(j*1.5+.45,y+.4,k,G if corr else B)]
 return pic(L)
FIGURES={'cours_materiel':reference(),'cours_collection':material([3,5,2,7],True,'3 527 = 3 000 + 500 + 20 + 7'),'cours_zeros':dual_abacus([4,0,7,6],[4,7,0,6],True,['4 076','4 706']),'cours_suite':counters(course=True),'cours_dixmille':abacus([1,0,0,0,0],'10 000 : dix-mille',five=True),'fiche_collection':abacus([3,5,2,7],'3 527')}
for corr in [False,True]:
 suf='_corrige' if corr else '_enonce'
 FIGURES['lire'+suf]=material([4,2,0,5],corr,'4 205 = 4 000 + 200 + 5' if corr else None)
 FIGURES['mots'+suf]=abacus([7,0,0,8] if corr else None,'7 008 = 7 000 + 8' if corr else None,title='Rangs pour écrire les nombres')
 FIGURES['lettres'+suf]=abacus([2,4,0,8] if corr else [6,0,0,3],'2 408 : 8 unités' if corr else None,title='Relier les chiffres et les mots')
 FIGURES['valeur'+suf]=dual_abacus([5,7,2,6],[5,2,7,6] if corr else None,corr,['5 726','5 276 après échange'])
 FIGURES['construire'+suf]=material([8,0,4,9],True,'8 049 : huit-mille-quarante-neuf') if corr else abacus(title='Construire la collection demandée')
 FIGURES['suite'+suf]=counters(corr)
 FIGURES['livres'+suf]=material([1,2,1 if corr else 0,8],corr,'1 218 livres après ajout de 10' if corr else None,title='Inventaire de livres')
 FIGURES['cartes'+suf]=cards(corr)
 FIGURES['corriger'+suf]=abacus([6,0,3,4] if corr else [6,3,0,4],'6 034 : le 3 vaut 30' if corr else None,title='Écriture corrigée' if corr else 'Écriture proposée par Lina')
if __name__=='__main__':
 C={'cours':{'334':{}},'fiches':{'272':{}},'exercices':{}}
 course=[('cours_materiel','Matériel de numération : gros cube de mille, plaque de cent, barre de dix et petit cube unité, valeurs indiquées.'),('cours_collection','Trois milliers, cinq centaines, deux dizaines et sept unités : collection de 3 527 avec décomposition verte.'),('cours_zeros','Bouliers de 4 076 et 4 706, montrant les rangs vides et la place différente du chiffre 7.'),('cours_suite','Compteur 1 998, 1 999, 2 000, 2 001, une unité ajoutée à chaque pas.'),('cours_dixmille','Boulier à cinq rangs : une dizaine de milliers et zéro aux autres rangs ; 10 000, dix-mille.')]
 for j,(stem,alt) in enumerate(course,1):C['cours']['334'][str(j)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['272']['1']={'fichier':'fiche_collection.png','alt':'Boulier de 3 527 : trois milliers, cinq centaines, deux dizaines et sept unités ; valeur écrite en vert.'}
 descriptions={4608:('lire','Collection à dénombrer : quatre gros cubes, deux plaques, aucune barre et cinq unités'),4609:('mots','Support à quatre rangs pour écrire les nombres annoncés en mots'),4610:('lettres','Rangs de nombres à écrire en lettres, avec attention aux rangs vides'),4611:('valeur','Boulier du nombre 5 726 ; centaines et dizaines à échanger'),4612:('construire','Support de numération pour construire huit milliers, quatre dizaines et neuf unités'),4613:('suite','Compteurs à compléter, passage de 3 999 à 4 000 et de 9 999 à 10 000'),4614:('livres','Inventaire de livres représenté par groupes de mille, cent, dix et unités'),4615:('cartes','Quatre cartes chiffres 0, 2, 5, 8 à employer une fois chacune'),4616:('corriger','Boulier de l’écriture proposée par Lina à confronter aux mots entendus')}
 for oid,(stem,desc) in descriptions.items():C['exercices'][str(oid)]={str(j):{'fichier':stem+suf+'.png','alt':desc+(' ; réponses complétées en vert.' if j==2 else ' ; aucune réponse supplémentaire écrite.')} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def valeurs_2222():
    vals = ['2 000', '200', '20', '2']
    L = [n(2.25, 2.35, 'Le même chiffre, quatre valeurs')]
    for j in range(4):
        x = j * 1.5
        L += [n(x, 1.6, 'MCDU'[j]), rect(x - .35, .5, .7, .7), n(x, .85, '2'),
              line(x, .4, x, -.2, B, '-{Stealth[length=2mm]}'), n(x, -.55, vals[j], G)]
    L += [n(2.25, -1.45, '2 222 = 2 000 + 200 + 20 + 2', G)]
    return pic(L)


def lettres_groupes():
    L = []
    for row, (gauche, droite, mg, md, tout) in enumerate([('6', '240', 'six-mille', 'deux-cent-quarante', 'six-mille-deux-cent-quarante'),
                                                         ('5', '009', 'cinq-mille', 'neuf', 'cinq-mille-neuf')]):
        y = -row * 3.9
        L += [rect(0, y, .8, .8), n(.4, y + .4, gauche), rect(2.2, y, 1.9, .8), n(3.15, y + .4, droite),
              n(.4, y + 1.2, 'milliers'), n(3.15, y + 1.2, 'les trois chiffres de droite'),
              line(.4, y - .1, .4, y - .6, B, '-{Stealth[length=2mm]}'), line(3.15, y - .1, 3.15, y - .6, B, '-{Stealth[length=2mm]}'),
              n(.4, y - .95, mg), n(3.15, y - .95, md), n(2.0, y - 1.7, tout, G)]
    return pic(L)


def frise_milliers(titre='De mille en mille jusqu’à dix-mille'):
    u = .72
    L = [n(5 * u, 1.75, titre), line(0, 0, 10 * u + .3, 0, B, '-{Stealth[length=2mm]}')]
    for k in range(11):
        L += [line(k * u, -.1, k * u, .1)]
        if k % 2 == 0:
            L += [n(k * u, -.45, '%s' % ('{:,}'.format(k * 1000).replace(',', ' ')), G if k == 10 else B)]
        if k < 10:
            L += [rf'\draw[{B},line width=.6pt,-{{Stealth[length=1.6mm]}}] ({k * u + .05:.3f},.15) to[bend left=55] ({(k + 1) * u - .05:.3f},.15);']
    L += [n(.5 * u, .95, '+1 000'), n(10 * u, .95, 'dix-mille', G)]
    return pic(L)


def suite_centaines():
    vals = ['3 800', '3 900', '4 000', '4 100', '4 200']
    L = [n(3.2, 1.55, 'De 100 en 100')]
    for j, v in enumerate(vals):
        x = j * 1.6
        c = B if j < 2 else G
        L += [rect(x, -.3, 1.15, .6, c), n(x + .575, 0, v, c)]
        if j < 4:
            L += [rf'\draw[{G},line width=.7pt,-{{Stealth[length=1.6mm]}}] ({x + .7:.3f},.35) to[bend left=50] ({x + 1.6 + .45:.3f},.35);',
                  n(x + 1.375, .95, '+100', G)]
    L += [n(3.2, -1.05, 'de 3 900 à 4 000 : dix centaines font un millier', G)]
    return pic(L)


def cartes_proche():
    L = [n(2.25, 1.55, 'Le plus près de 5 000', G)]
    for j, k in enumerate('5028'):
        L += [rect(j * 1.5, 0, .9, .8, G), n(j * 1.5 + .45, .4, k, G)]
    L += [n(2.25, -.7, '5 028 : seulement 28 de plus que 5 000', G),
          n(2.25, -1.4, 'avec un 2 en tête, au mieux 2 850 : bien plus loin', B)]
    return pic(L)


FIGURES['cours_valeurs_2222'] = valeurs_2222()
FIGURES['cours_lettres_groupes'] = lettres_groupes()
FIGURES['cours_frise_milliers'] = frise_milliers()
FIGURES['fiche_frise'] = frise_milliers('Les milliers jusqu’à dix-mille')
FIGURES['lire_q4_corrige'] = material([4, 3, 3, 5], True, '4 205 + 100 + 30 = 4 335')
FIGURES['mots_q4_corrige'] = dual_abacus([3, 9, 0, 0], [3, 0, 0, 9], True, ['3 900 : trois-mille-neuf-cents', '3 009 : trois-mille-neuf'])
FIGURES['lettres_q4_corrige'] = dual_abacus([8, 0, 8, 0], [8, 8, 0, 0], True, ['8 080 : huit-mille-quatre-vingts', '8 800 : huit-mille-huit-cents'])
FIGURES['valeur_q4_corrige'] = abacus([5, 7, 1, 6], '5 726 − 10 = 5 716', 'Une dizaine de moins')
FIGURES['construire_q4_corrige'] = material([9, 4, 0, 9], True, '8 409 + 1 000 = 9 409')
FIGURES['suite_q4_corrige'] = suite_centaines()
FIGURES['livres_q4_corrige'] = material([1, 0, 1, 8], True, '1 218 − 200 = 1 018 livres')
FIGURES['cartes_q4_corrige'] = cartes_proche()
FIGURES['corriger_q4_corrige'] = abacus([6, 0, 0, 4], '6 004 : six-mille-quatre', 'Deux rangs vides')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
