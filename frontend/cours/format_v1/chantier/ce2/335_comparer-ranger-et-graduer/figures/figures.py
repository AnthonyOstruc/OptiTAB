from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def fmt(v):return f'{v:,}'.replace(',',' ')
def n(x,y,t,c=B,size=None):
 opt=rf',font=\fontsize{{{size}}}{{{size+3}}}\selectfont' if size else ''
 return rf'\node[text={c}{opt}] at ({x:.6f},{y:.6f}) {{{t}}};'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def axis(start,step,count,known,missing=(),points=(),corr=False,title='Portion de demi-droite',wrong=None):
 # Les étiquettes alternent sur deux lignes, sans croiser les traits.
 L=[n(count*.39,1.9,title),rf'\draw[->,{B},line width=.8pt] (0,0)--({count*.78+.5:.6f},0);']
 for i in range(count+1):
  x=i*.78;L += [rf'\draw[{B},line width=.8pt] ({x:.6f},-.13)--({x:.6f},.13);']
  if i in known or i in missing or (wrong and i in wrong):
   v=fmt(start+i*step);c=B
   if wrong and i in wrong and not corr:v=fmt(wrong[i])
   if i in missing:v=fmt(start+i*step) if corr else '?';c=G if corr else B
   if wrong and i in wrong and corr:c=G
   L += [n(x,-.65 if i%2==0 else -1.3,v,c,16)]
 for idx,lab,only_corr in points:
  if only_corr and not corr:continue
  c=G if corr else B;x=idx*.78
  L += [rf'\fill[{c}] ({x:.6f},0) circle (.07);',n(x,.65,lab,c,14)]
 return pic(L)

def stack_axes(specs):
 L=[]
 for j,spec in enumerate(specs):L += [rf'\begin{{scope}}[yshift={-j*4.4}cm]',axis(**spec).replace(r'\begin{tikzpicture}','').replace(r'\end{tikzpicture}',''),r'\end{scope}']
 return pic(L)

def comparisons(corr=False,course=False):
 rows=[('4 250','4 280','<'),('4 280','4 250','>'),('4 250','4 000 + 250','=')] if course else [('4 098','4 108','<'),('7 060','7 006','>'),('10 000','9 999','>'),('4 000 + 98','4 098','=')]
 L=[n(2.6,1.3,'Comparer les deux écritures')]
 for j,(a,b,op) in enumerate(rows):
  y=-j*1.25;L += [n(.6,y,a),n(2.7,y,op if corr or course else '?',G if corr or course else B),n(4.7,y,b)]
 return pic(L)

def cards(corr=False,course=False):
 vals=[5218,5182,4999,5210,5201] if course else [6243,6234,6300,5999,6239]
 if corr or course:vals.sort()
 L=[n(1.6,1.3,'Ordre croissant' if corr or course else 'Cinq cartes à ranger')]
 # Présentation verticale : chaque carte conserve une lecture large sur téléphone.
 for j,v in enumerate(vals):
  y=-j*1.05;c=G if corr or course else B
  L += [rect(.6,y-.3,2,.6,c),n(1.6,y,fmt(v),c)]
 return pic(L)

def bands(corr=False):
 L=[]
 for row,(vals,title) in enumerate([([4970,4980,4990,5000,5010],'Bande A'),([4998,4999,5000,5001,5002],'Bande B')]):
  y=-row*2.3;L += [n(3,y+1.1,title)]
  for j,v in enumerate(vals):
   x=j*1.4;c=G if corr and j>=2 else B;txt=fmt(v) if corr or j<2 else '?'
   L += [rect(x,y-.35,1.25,.7,c),n(x+.625,y,txt,c)]
 return pic(L)

def frames(corr=False,course=False):
 val=6473 if course else 3786
 labels=[('Dizaines',val//10*10,(val//10+1)*10),('Centaines',val//100*100,(val//100+1)*100),('Milliers',val//1000*1000,(val//1000+1)*1000)]
 L=[n(3.1,1.2,'Encadrer '+fmt(val))]
 for j,(lab,a,b) in enumerate(labels):
  y=-j*1.7;L += [n(3.1,y,lab),n(3.1,y-.65,(fmt(a)+' < '+fmt(val)+' < '+fmt(b)) if corr or course else '? < '+fmt(val)+' < ?',G if corr or course else B)]
 return pic(L)

FIGURES={
 'cours_comparer':comparisons(course=True),
 'cours_ranger':cards(course=True),
 'cours_encadrer':frames(course=True),
 'cours_pas':stack_axes([{'start':2430,'step':10,'count':5,'known':[0,5],'missing':[2],'corr':True,'title':'Première graduation : pas de 10'},{'start':2430,'step':1,'count':5,'known':[0,5],'missing':[2],'corr':True,'title':'Seconde graduation : pas de 1'}]),
 'cours_origine':axis(0,1000,8,[0,1,2,4,6,8],points=[(6,'C',False),(2,'D',False)],corr=True,title='Depuis l’origine : pas de 1 000'),
 'fiche_pas':axis(2430,10,5,[0,5],missing=[2],corr=True,title='Cinq intervalles, pas de 10'),
}
for corr in [False,True]:
 suf='_corrige' if corr else '_enonce'
 FIGURES['cent'+suf]=axis(3000,100,8,[0,1,3,4,6,8],missing=[2,5,7],corr=corr,title='Compléter les étiquettes')
 FIGURES['signes'+suf]=comparisons(corr)
 FIGURES['cartes'+suf]=cards(corr)
 FIGURES['bornes'+suf]=axis(3780,1,10,[0,10],missing=[6],points=[(6,'3 786',True)],corr=corr,title='Une unité entre deux traits')
 FIGURES['bandes'+suf]=bands(corr)
 FIGURES['point'+suf]=axis(6000,100,10,[0,10],missing=[5,7] if corr else [],points=[(5,'A',False),(7,'B',True)],corr=corr,title='Lire A ; placer B à 6 700')
 FIGURES['jeu'+suf]=axis(2405,1,5,[0,5],missing=[1,2,3,4],corr=corr,title='Les bornes sont exclues')
 FIGURES['origine'+suf]=axis(0,1000,10,[0,1,10],missing=[3,7] if corr else [],points=[(7,'A',False),(3,'B',True)],corr=corr,title='Chaque intervalle vaut 1 000')
 FIGURES['lina'+suf]=axis(4000,100,5,[0,5],wrong={2:4300},corr=corr,title='Vérifier l’étiquette du troisième trait')

M={'cours':{'336':{}},'fiches':{'274':{}},'exercices':{}}
for j,name in enumerate(['cours_comparer','cours_ranger','cours_encadrer','cours_pas','cours_origine'],1):M['cours']['336'][str(j)]={'fichier':name+'.png','alt':{'cours_comparer':'Comparaisons de 4 250 et 4 280 : inférieur, supérieur et égalité de deux écritures.','cours_ranger':'Cinq cartes rangées dans l’ordre croissant : 4 999, 5 182, 5 201, 5 210, 5 218.','cours_encadrer':'Encadrements de 6 473 entre deux dizaines, deux centaines et deux milliers consécutifs.','cours_pas':'Deux graduations avec des pas différents : deux pas après 2 430 donnent 2 450 ou 2 432.','cours_origine':'Depuis l’origine zéro, D est repéré par 2 000 et C par 6 000 ; un intervalle représente mille unités.'}[name]}
M['fiches']['274']['1']={'fichier':'fiche_pas.png','alt':'Cinq intervalles entre 2 430 et 2 480 : pas de dix ; 2 450 est deux pas après 2 430.'}
for i,name in zip(range(4626,4635),['cent','signes','cartes','bornes','bandes','point','jeu','origine','lina']):
 M['exercices'][str(i)]={str(j):{'fichier':name+suf+'.png','alt':('Données et cases à compléter sans les réponses.' if j==1 else 'Réponses et placements complétés en vert.')+' '+{'cent':'Graduation de 3 000 à 3 800.','signes':'Quatre comparaisons dont une égalité.','cartes':'Cinq cartes à ranger.','bornes':'Dix intervalles entre 3 780 et 3 790.','bandes':'Deux suites avec des pas différents.','point':'Point A à lire entre 6 000 et 7 000 ; point B à placer.','jeu':'Entiers strictement entre 2 405 et 2 410.','origine':'Demi-droite d’origine zéro, intervalles de mille ; lire A et placer B.','lina':'Étiquette de Lina au troisième trait à contrôler.'}[name]} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def signes_lignes(rows, title):
    L = [n(2.6, 1.3, title)]
    for j, (a, b, op) in enumerate(rows):
        y = -j * 1.25
        L += [n(.6, y, a), n(2.7, y, op, G), n(4.7, y, b)]
    return pic(L)


def bande_ligne(vals, nconnus, title):
    L = [n(3, 1.1, title)]
    for j, v in enumerate(vals):
        x = j * 1.4
        c = B if j < nconnus else G
        L += [rect(x, -.35, 1.25, .7, c), n(x + .625, 0, fmt(v), c)]
    return pic(L)


def cartes_rangees(vals, title):
    L = [n(1.6, 1.3, title, G)]
    for j, v in enumerate(vals):
        y = -j * 1.05
        L += [rect(.6, y - .3, 2, .6, G), n(1.6, y, fmt(v), G)]
    return pic(L)


FIGURES['cours_droite_comparer'] = axis(4200, 10, 10, [0, 5, 8, 10], points=[(5, 'A', False), (8, 'B', False)], corr=True, title='Le plus grand nombre est le plus à droite')
FIGURES['cours_strictement'] = axis(6470, 1, 4, [0, 4], missing=[1, 2, 3], corr=True, title='Strictement entre 6 470 et 6 474')
FIGURES['fiche_droite'] = axis(4200, 10, 10, [0, 5, 8, 10], points=[(5, 'A', False), (8, 'B', False)], corr=True, title='4 250 < 4 280 : B est à droite de A')
FIGURES['centaine_q4_corrige'] = axis(3700, 100, 5, [0], missing=[1, 2, 3, 4, 5], corr=True, title='De cent en cent après 3 700')
FIGURES['signes_q4_corrige'] = signes_lignes([('6 909', '6 990', '<'), ('8 001', '7 999', '>')], 'Comparer en commençant à gauche')
FIGURES['cartes_q4_corrige'] = axis(6234, 1, 5, [0, 5], missing=[1, 2, 3, 4], corr=True, title='Entre 6 234 et 6 239')
FIGURES['encadrer_q4_corrige'] = axis(9900, 10, 10, [0, 10], points=[(5, '9 950', True)], corr=True, title='9 950 entre 9 900 et 10 000')
FIGURES['bandes_q4_corrige'] = bande_ligne([7400, 7500, 7600, 7700, 7800], 2, 'Bande C : pas de 100')
FIGURES['portion_q4_corrige'] = axis(6000, 100, 10, [0, 9, 10], points=[(9.5, 'C', True)], corr=True, title='C à 6 950 : au milieu de 6 900 et 7 000')
FIGURES['numeros_q4_corrige'] = axis(2398, 1, 5, [0, 5], missing=[1, 2, 3, 4], corr=True, title='Strictement entre 2 398 et 2 403')
FIGURES['origine_q4_corrige'] = axis(0, 1000, 8, [0, 5, 6], points=[(5.5, 'C', True)], corr=True, title='C à 5 500 unités de l’origine')
FIGURES['erreurs_q4_corrige'] = cartes_rangees([4078, 4087, 4700, 4807], 'Ordre croissant')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
