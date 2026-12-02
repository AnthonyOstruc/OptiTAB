"""Figures CE2 : données connues en bleu, résultats cherchés en vert."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=16):
 return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.5f},{y:.5f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):
 return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.5f},{y:.5f})--({a:.5f},{b:.5f});'
def rect(x,y,w,h,c=B):
 return rf'\draw[{c},fill={c}!4,line width=.8pt] ({x:.5f},{y:.5f}) rectangle ({x+w:.5f},{y+h:.5f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def result(L,y,label,value,corr):
 c=G if corr else B
 L += [rect(0,y-1.35,7.6,1.35,c),n(3.8,y-.35,label,B,14),n(3.8,y-.94,str(value) if corr else '?',c,20)]
 return y-1.35
def transition(L,y,words,corr=False):
 L += [line(.45,y-.25,.45,y-1.15,B,'-{Stealth[length=2mm]}'),n(4,y-.7,words,G if corr else B,15)]
 return y-1.5
def groups(L,y,count,each,label,corr=False,seats=False):
 L += [n(3.8,y,label,B,16)]
 cols=min(4,count);w=1.55;gap=.35;start=(7.6-(cols*w+(cols-1)*gap))/2
 for j in range(count):
  x=start+(j%cols)*(w+gap);yy=y-1.35-(j//cols)*1.45
  if seats:
   L += [rect(x+.25,yy+.17,w-.5,.46)]
   pts=[(x+.35,yy+.9),(x+w-.35,yy+.9),(x+.35,yy-.1),(x+w-.35,yy-.1)]
   if each==6:pts += [(x-.03,yy+.4),(x+w+.03,yy+.4)]
   for a,b in pts:L += [rf'\draw[{B},fill={B}!12] ({a:.5f},{b:.5f}) circle (.10);']
  else:
   L += [rect(x,yy,w,.9),n(x+w/2,yy+.45,str(each),B,18)]
 bottom=y-1.35-((count-1)//cols)*1.45
 return result(L,bottom-.8,'Sous-total',count*each,corr)
def equalparts(L,y,total,parts,corr,label='Parts égales',unit=''):
 L += [n(3.8,y,label,B,16)]
 w=7.6/parts;c=G if corr else B
 for j in range(parts):
  L += [rect(j*w,y-1.45,w,.8,c),n((j+.5)*w,y-1.05,str(total//parts) if corr else '?',c,18 if parts<7 else 16)]
 L += [n(3.8,y-2.05,f'{parts} parts égales',B,14)]
 if corr:L += [n(3.8,y-2.8,f'{total} ÷ {parts} = {total//parts}'+(' '+unit if unit else ''),G,18)]
 return y-3.25 if corr else y-2.5
def payment(L,y,total,cost,corr):
 L += [n(3.8,y,'Paiement : '+str(total)+' €',B,16)]
 w=7.6*cost/total;c=G if corr else B
 L += [rect(0,y-1.2,w,.7,c),rect(w,y-1.2,7.6-w,.7,c)]
 # Les valeurs sont hors des rectangles, y compris lorsque la monnaie est petite.
 L += [line(w/2,y-1.2,w/2,y-1.55,c),line(w/2,y-1.55,2.1,y-1.55,c),line((w+7.6)/2,y-1.2,(w+7.6)/2,y-2.4,c),line((w+7.6)/2,y-2.4,5.8,y-2.4,c)]
 L += [n(2.1,y-1.95,'Achats : '+(str(cost)+' €' if corr else '?'),c,17),n(5.8,y-2.8,'Monnaie : '+(str(total-cost)+' €' if corr else '?'),c,17)]
 if corr:L += [n(3.8,y-3.65,f'{cost} + {total-cost} = {total}',G,18)]
 return y-4
def mixed(a,b,c,d,corr,title,seats=False):
 L=[n(3.8,2,title,B,17)]
 y=groups(L,.65,a,b,f'{a} groupes de {b}',corr,seats)
 y=groups(L,y-1.1,c,d,f'{c} groupes de {d}',corr,seats)
 result(L,y-1.2,'Ensemble',a*b+c*d,corr)
 if corr:L += [n(3.8,y-3.35,f'{a*b} + {c*d} = {a*b+c*d}',G,18)]
 return pic(L)
def priced(nitems,price,pay,corr,title,extra=0,extra_name='stylo'):
 L=[n(3.8,2,title,B,17)]
 y=groups(L,.65,nitems,price,f'{nitems} articles à {price} €',corr)
 cost=nitems*price
 if extra:
  y=transition(L,y,('Une' if extra_name in ('gomme', 'règle', 'trousse') else 'Un') + f' {extra_name} : {extra} €')
  y=result(L,y,'Tous les achats',str(cost+extra)+' €',corr);cost+=extra
 y=payment(L,y-1.2,pay,cost,corr)
 return pic(L)
def boxes_share(corr):
 L=[n(3.8,2,'Des boîtes aux groupes d’élèves',B,17)]
 y=groups(L,.65,3,12,'3 boîtes de 12 feutres',corr)
 equalparts(L,y-1.25,36,4,corr,'4 groupes d’élèves','feutres')
 return pic(L)
def packs(corr):
 L=[n(3.8,2,'Paquets et cartes isolées',B,17)]
 y=groups(L,.65,7,25,'7 paquets de 25 cartes',corr)
 y=transition(L,y,'18 cartes hors des paquets')
 y=result(L,y,'Toutes les cartes',193,corr)
 if corr:L += [n(3.8,y-.8,'175 + 18 = 193',G,18)]
 return pic(L)
def apples(corr):
 L=[n(3.8,2,'Des sacs aux paniers',B,17)]
 y=groups(L,.65,4,9,'4 sacs de 9 pommes',corr)
 y=transition(L,y,'12 pommes ajoutées')
 y=result(L,y,'Pommes à répartir',48,corr)
 equalparts(L,y-1.2,48,6,corr,'6 paniers identiques','pommes')
 return pic(L)
def kits(corr,course=False):
 a,b,count=(5,2,4) if course else (6,3,5)
 L=[n(3.8,2,'Construire un kit complet',B,17),n(3.8,.9,f'{a} '+('blanches' if course else 'crayons')+f' et {b} '+('colorées' if course else 'gommes'),B,16)]
 # Objets représentés dans deux espaces distincts, sans chiffre-réponse.
 L += [rect(.2,-.9,7.2,1.2)]
 for j in range(a):
  x=.55+j*.60
  if course:L += [rect(x,-.68,.40,.72)]
  else:L += [line(x,-.65,x,.02),line(x+.12,-.65,x+.12,.02),line(x,-.65,x+.06,-.82),line(x+.12,-.65,x+.06,-.82)]
 for j in range(b):L += [rect(5.25+j*.67,-.58,.42,.44)]
 y=result(L,-1.55,'Objets dans un kit' if not course else 'Feuilles dans un kit',a+b,corr)
 y=transition(L,y,f'{count} kits identiques')
 y=result(L,y,'Objets pour tous les kits' if not course else 'Toutes les feuilles',count*(a+b),corr)
 if corr:L += [n(3.8,y-.8,f'{a} + {b} = {a+b}',G,18),n(3.8,y-1.65,f'{count} × {a+b} = {count*(a+b)}',G,18)]
 return pic(L)
def pockets(corr):
 L=[n(3.8,2,'72 images, puis un ajout par pochette',B,17)]
 y=equalparts(L,.7,72,8,corr,'Au départ : 8 pochettes')
 y=transition(L,y,'3 images ajoutées par pochette')
 y=result(L,y,'Images dans une pochette à la fin',12,corr)
 if corr:L += [n(3.8,y-.8,'9 + 3 = 12',G,18)]
 return pic(L)
def pencils(corr):
 L=[n(3.8,2,'Tous les crayons, puis les parts',B,17)]
 w=7.6*24/42
 L += [rect(0,0,w,.8),rect(w,0,7.6-w,.8),n(w/2,1.25,'24 rouges',B,16),n((w+7.6)/2,1.25,'18 bleus',B,16)]
 y=result(L,-.65,'Tous les crayons',42,corr)
 y=transition(L,y,'6 crayons abîmés écartés')
 y=result(L,y,'Crayons à distribuer',36,corr)
 equalparts(L,y-1.25,36,4,corr,'4 enfants','crayons')
 return pic(L)
def course_share():
 L=[n(3.8,2,'Garder une partie, partager le reste',B,17)]
 y=result(L,.6,'Jetons au départ',45,True)
 # Quantité de départ donnée en bleu.
 L=[s.replace(G,B) for s in L]
 y=transition(L,y,'9 jetons gardés')
 y=result(L,y,'Jetons à partager',36,True)
 equalparts(L,y-1.2,36,6,True,'6 enfants','jetons')
 return pic(L)

FIGURES={
 'cours_groupes_enonce':mixed(2,7,3,5,False,'Deux sortes de boîtes'),
 'cours_groupes_corrige':mixed(2,7,3,5,True,'Deux sortes de boîtes'),
 'cours_kits':kits(True,True),
 'cours_achats':priced(3,4,20,True,'Cahiers, crayon et monnaie',2,'crayon'),
 'cours_partage':course_share(),
 'fiche_groupes':mixed(2,7,3,5,True,'Deux sortes de boîtes'),
}
BUILD={4752:lambda c:mixed(5,6,4,4,c,'Deux sortes de tables',True),4753:lambda c:priced(6,8,50,c,'Albums et monnaie'),4754:boxes_share,4755:packs,4756:apples,4757:kits,4758:lambda c:priced(4,6,30,c,'Carnets, stylo et monnaie',3),4759:pockets,4760:pencils}
for i,fn in BUILD.items():
 for suffix,c in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(c)
M={'cours':{'350':{}},'fiches':{'288':{}},'exercices':{}}
for j,name in enumerate(list(FIGURES)[:5],1):M['cours']['350'][str(j)]={'fichier':name+'.png','alt':{'cours_groupes_enonce':'Deux sortes de boîtes, sous-totaux et total à chercher.','cours_groupes_corrige':'Deux groupes de boîtes donnent 14 et 15 craies, soit 29 en tout.','cours_kits':'Un kit de sept feuilles répété quatre fois donne vingt-huit feuilles.','cours_achats':'Prix des cahiers puis des achats ; six euros de monnaie sur vingt euros.','cours_partage':'Quarante-cinq jetons, neuf gardés et six parts de six jetons.'}[name]}
M['fiches']['288']['1']={'fichier':'fiche_groupes.png','alt':'Deux sortes de boîtes calculées séparément puis réunies en vingt-neuf craies.'}
DESC={4752:'Tables de six et quatre places, deux sous-totaux puis capacité de la salle.',4753:'Six albums à huit euros, prix total et monnaie sur cinquante euros.',4754:'Trois boîtes de douze feutres puis quatre parts égales.',4755:'Sept paquets de vingt-cinq cartes et dix-huit cartes hors des paquets.',4756:'Quatre sacs de neuf pommes, douze ajoutées et six paniers égaux.',4757:'Crayons et gommes d’un kit, puis répétition de cinq kits identiques.',4758:'Quatre carnets à six euros et un stylo à trois euros ; monnaie sur trente euros.',4759:'Soixante-douze images en huit parts puis trois images ajoutées à une pochette.',4760:'Crayons rouges et bleus réunis, six abîmés retirés puis quatre parts égales.'}
for i in BUILD:
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{suffix}.png','alt':DESC[i]+(' Quantités cherchées masquées.' if j==1 else ' Résultats complétés en vert.')} for j,suffix in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ajout_groupes(prev_label, prev, count, each, title):
    L = [n(3.8, 2, title, B, 17)]
    y = result(L, .6, prev_label, prev, True)
    L = [s.replace(G, B) for s in L]
    y = groups(L, y - 1.0, count, each, f'{count} groupes de {each}', True)
    y = result(L, y - 1.1, 'Ensemble', prev + count * each, True)
    L += [n(3.8, y - .8, f'{prev} + {count * each} = {prev + count * each}', G, 18)]
    return pic(L)


def grp_share(count, each, parts, title, unit, label=None):
    L = [n(3.8, 2, title, B, 17)]
    y = groups(L, .65, count, each, label or f'{count} boîtes de {each}', True)
    equalparts(L, y - 1.25, count * each, parts, True, f'{parts} parts égales', unit)
    return pic(L)


def grp_plus(count, each, extra, title, label, extra_label, total_label):
    L = [n(3.8, 2, title, B, 17)]
    y = groups(L, .65, count, each, label, True)
    y = transition(L, y, extra_label)
    y = result(L, y, total_label, count * each + extra, True)
    L += [n(3.8, y - .8, f'{count * each} + {extra} = {count * each + extra}', G, 18)]
    return pic(L)


def grp_plus_share(count, each, extra, parts, title, label, extra_label, unit):
    L = [n(3.8, 2, title, B, 17)]
    y = groups(L, .65, count, each, label, True)
    y = transition(L, y, extra_label)
    y = result(L, y, 'Total à répartir', count * each + extra, True)
    equalparts(L, y - 1.2, count * each + extra, parts, True, f'{parts} parts égales', unit)
    return pic(L)


def kit_repete(a, b, count, title):
    L = [n(3.8, 2, title, B, 17)]
    y = groups(L, .65, count, a + b, f'{count} kits de {a + b} objets', True)
    L += [n(3.8, y - .8, f'{a} + {b} = {a + b}', G, 18), n(3.8, y - 1.65, f'{count} × {a + b} = {count * (a + b)}', G, 18)]
    return pic(L)


def ajout_par_part(total, parts, add, title):
    L = [n(3.8, 2, title, B, 17)]
    y = equalparts(L, .7, total, parts, True, f'Au départ : {parts} pochettes')
    y = transition(L, y, f'{add} images ajoutées par pochette')
    y = result(L, y, 'Images dans une pochette à la fin', total // parts + add, True)
    L += [n(3.8, y - .8, f'{total // parts} + {add} = {total // parts + add}', G, 18)]
    return pic(L)


def couleurs_retrait_partage(a, b, bad, parts, title, la, lb):
    L = [n(3.8, 2, title, B, 17)]
    w = 7.6 * a / (a + b)
    L += [rect(0, 0, w, .8), rect(w, 0, 7.6 - w, .8), n(w / 2, 1.25, la, B, 16), n((w + 7.6) / 2, 1.25, lb, B, 16)]
    y = result(L, -.65, 'Tous les crayons', a + b, True)
    y = transition(L, y, f'{bad} crayons abîmés écartés')
    y = result(L, y, 'Crayons à distribuer', a + b - bad, True)
    equalparts(L, y - 1.25, a + b - bad, parts, True, f'{parts} enfants', 'crayons')
    return pic(L)


FIGURES['cours_oeufs'] = grp_share(4, 6, 3, 'Des boîtes aux familles', 'œufs', '4 boîtes de 6 œufs')
FIGURES['cours_cahiers'] = priced(5, 3, 20, True, 'Cahiers et monnaie')
FIGURES['fiche_achats'] = priced(3, 4, 20, True, 'Cahiers, crayon et monnaie', 2, 'crayon')
FIGURES['fiche_partage'] = grp_share(3, 12, 4, 'Des boîtes aux groupes', 'feutres', '3 boîtes de 12 feutres')
FIGURES['ex4752_q4_corrige'] = ajout_groupes('Places déjà comptées', 46, 3, 8, 'Trois tables de plus')
FIGURES['ex4753_q4_corrige'] = priced(4, 9, 50, True, 'Une autre classe')
FIGURES['ex4754_q4_corrige'] = grp_share(5, 12, 6, 'Cinq boîtes pour six groupes', 'feutres', '5 boîtes de 12 feutres')
FIGURES['ex4755_q4_corrige'] = grp_plus(6, 25, 14, 'Six paquets et des cartes isolées', '6 paquets de 25 cartes', '14 cartes hors des paquets', 'Toutes les cartes')
FIGURES['ex4756_q4_corrige'] = grp_plus_share(5, 8, 2, 7, 'Des sacs aux paniers', '5 sacs de 8 pommes', '2 pommes ajoutées', 'pommes')
FIGURES['ex4757_q4_corrige'] = kit_repete(4, 2, 6, 'Six kits de six objets')
FIGURES['ex4758_q4_corrige'] = priced(3, 7, 30, True, 'Carnets, gomme et monnaie', 2, 'gomme')
FIGURES['ex4759_q4_corrige'] = ajout_par_part(56, 7, 4, '56 images, puis un ajout par pochette')
FIGURES['ex4760_q4_corrige'] = couleurs_retrait_partage(30, 15, 5, 8, 'Tous les crayons, puis les parts', '30 verts', '15 jaunes')


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
