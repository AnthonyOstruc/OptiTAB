from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=14):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def column(nums,corr=False,title='Addition en colonnes',wrong=False):
 w=max(len(str(sum(nums))),max(len(str(v)) for v in nums));mid=(w-1)/2
 L=[n(mid,2.8,title,B,12)]
 labels=['DM','M','C','D','U'][-w:]
 for j,lab in enumerate(labels):L += [n(j,1.8,lab,B,12)]
 rows=[str(v).rjust(w) for v in nums]
 if wrong:rows[1]=str(nums[1]).ljust(w)
 for i,row in enumerate(rows):
  y=-i*.9
  if i:L += [n(-.75,y,'+',B,18)]
  for j,v in enumerate(row):
   if v!=' ':L += [n(j,y,v,B,18)]
 bottom=-(len(nums)-1)*.9-.5
 L += [line(-.4,bottom,w-.6,bottom)]
 for j in range(w-1):L += [line(j+.5,2.05,j+.5,bottom-1,B+'!20','line width=.35pt')]
 if corr:
  incoming=[0]*w;carry=0
  for j in range(w-1,-1,-1):
   incoming[j]=carry
   carry=(sum(int(str(v).rjust(w,'0')[j]) for v in nums)+carry)//10
  for j,v in enumerate(incoming):
   if v:L += [n(j,.85,str(v),G,12)]
  for j,v in enumerate(str(sum(nums)).rjust(w)):L += [n(j,bottom-.65,v,G,18)]
 else:
  for j in range(w):L += [n(j,bottom-.65,'?',B,18)]
 L += [n(mid,bottom-1.55,'M : milliers ; C : centaines',B,10),n(mid,bottom-2.15,'D : dizaines ; U : unités',B,10)]
 if w==5:L += [n(mid,bottom-2.8,'DM : dizaines de milliers',B,10)]
 return pic(L)
def exchange():
 L=[n(3,3.2,'La retenue vient d’un échange',B,12)]
 for k in range(10):L += [rect((k%5)*.38,1.5+(k//5)*.45,.24,.24)]
 L += [rect(-.12,1.38,1.99,.96,G)]
 for k in range(3):L += [rect(k*.38,.6,.24,.24)]
 L += [line(2.15,1.65,3.15,1.65,B,'->'),rect(3.7,1.05,.22,1.2,G)]
 for k in range(1,10):L += [line(3.7,1.05+k*.12,3.92,1.05+k*.12,G,'line width=.35pt')]
 for k in range(3):L += [rect(4.5+k*.4,1.5,.24,.24,G)]
 L += [n(.9,-.2,'13 unités',B,12),n(4.7,-.2,'1 dizaine et 3 unités',G,12),n(2.8,-1.1,'13 U = 1 D + 3 U',G,16)]
 return pic(L)
def library():
 a=6*1785/(1785+2468)
 return pic([n(3,2,'Réunir les deux bibliothèques',B,12),rect(0,0,a,.75),rect(a,0,6-a,.75),n(a/2,.375,'1 785',B,14),n((a+6)/2,.375,'2 468',B,14),n(3,-.8,'Total avant le don : ?',B,14),n(3,-1.6,'Puis ajouter 747 livres',B,12)])
FIGURES={'cours_alignement':column([2368,47],title='Aligner les unités'),
 'cours_echange':exchange(),
 'cours_retenues':column([2786,1457],True,'Retenues et somme'),
 'cours_trois':column([1328,456,1816],True,'Une retenue de deux dizaines'),
 'cours_controle':column([1685,2247],True,'Contrôler le résultat exact'),
 'fiche_retenues':column([2786,1457],True,'Chaque retenue est ajoutée une fois')}
DATA={4635:[2134,1425],4636:[3678,2547],4637:[4006,875],4638:[1485,276,2039],4639:[6579,2421],4640:[3256,1847],4641:[1785,2468],4642:[2768,1957,875],4643:[3486,57]}
for oid,nums in DATA.items():
 FIGURES[f'ex{oid}_enonce']=library() if oid==4641 else column(nums,title='Le brouillon de Noé' if oid==4643 else 'Un support pour calculer',wrong=oid==4643)
 FIGURES[f'ex{oid}_corrige']=column(nums,True,'Pose corrigée' if oid==4643 else 'Retenues et somme')
FIGURES['ex4639_dixmille']=column([9000,1000],True,'Dix milliers : un nouveau rang')
FIGURES['ex4641_don']=column([4253,747],True,'Vérifier le total après le don')
M={'cours':{'337':{}},'fiches':{'275':{}},'exercices':{}}
alts={'cours_alignement':'Alignement des unités et dizaines pour 2 368 plus 47, résultat à chercher.','cours_echange':'Treize carrés unités, dix regroupés puis échangés contre une dizaine ; restent trois unités.','cours_retenues':'Addition 2 786 plus 1 457, retenues de un et somme 4 243 en vert.','cours_trois':'Addition de 1 328, 456 et 1 816 : retenue de deux dizaines, somme 3 600.','cours_controle':'Addition 1 685 plus 2 247, résultat exact 3 932 avec retenues.','fiche_retenues':'Addition 2 786 plus 1 457 : les retenues sont comptées une fois, somme 4 243.'}
for j,name in enumerate(['cours_alignement','cours_echange','cours_retenues','cours_trois','cours_controle'],1):M['cours']['337'][str(j)]={'fichier':name+'.png','alt':alts[name]}
M['fiches']['275']['1']={'fichier':'fiche_retenues.png','alt':alts['fiche_retenues']}
for oid,nums in DATA.items():
 M['exercices'][str(oid)]={str(j):{'fichier':f'ex{oid}_{suf}.png','alt':('Brouillon erroné de Noé, aligné à gauche.' if oid==4643 and j==1 else 'Données et résultat à chercher.' if j==1 else 'Pose complète avec retenues et somme en vert.')+' Addition de '+', '.join(str(v) for v in nums)+'.'} for j,suf in [(1,'enonce'),(2,'corrige')]}
M['exercices']['4639']['3']={'fichier':'ex4639_dixmille.png','alt':'9 000 plus 1 000 font 10 000 ; apparition du rang des dizaines de milliers.'}
M['exercices']['4641']['3']={'fichier':'ex4641_don.png','alt':'4 253 livres plus un don de 747 livres font 5 000 livres ; retenues et résultat en vert.'}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ordre_termes():
    a = 6 * 1685 / 3932
    L = [n(3, 2.1, 'Changer l’ordre ne change pas la somme', B, 12)]
    for row, (g, d, wg) in enumerate([('1 685', '2 247', a), ('2 247', '1 685', 6 - a)]):
        y = -row * 1.4
        L += [rect(0, y, wg, .75), rect(wg, y, 6 - wg, .75), n(wg / 2, y + .375, g, B, 13), n((wg + 6) / 2, y + .375, d, B, 13)]
    L += [line(0, -1.95, 6, -1.95, G, '<->'), n(3, -2.5, 'même total : 3 932', G, 14)]
    return pic(L)


FIGURES['cours_zeros_resultat'] = column([3507, 2695], True, 'Des zéros dans le résultat')
FIGURES['cours_ordre'] = ordre_termes()
FIGURES['fiche_dixmille'] = column([3456, 6544], True, 'Quatre retenues : 10 000')
FIGURES['ex4635_q4_corrige'] = column([2134, 1427], True, 'Une première retenue')
FIGURES['ex4636_q4_corrige'] = column([4589, 3476], True, 'Trois retenues')
FIGURES['ex4637_q4_corrige'] = column([3008, 94], True, 'Garder les rangs')
FIGURES['ex4638_q4_corrige'] = column([2345, 1678, 999], True, 'Trois retenues de deux')
FIGURES['ex4639_q4_corrige'] = column([3456, 6544], True, 'Atteindre dix-mille')
FIGURES['ex4640_q4_corrige'] = column([2678, 1395], True, 'Poser quand c’est utile')
FIGURES['ex4641_q4_corrige'] = column([5000, 1250], True, 'Une troisième école')
FIGURES['ex4642_q4_corrige'] = column([5600, 386], True, 'Ajouter la collecte de jeudi')
FIGURES['ex4643_q4_corrige'] = column([2709, 85], True, 'Pose correcte')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
