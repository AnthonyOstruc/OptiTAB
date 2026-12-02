from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=16):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.6f},{y:.6f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x:.6f},{y:.6f})--({a:.6f},{b:.6f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!4,line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def fmt(a,money=False):return (f'{a//100},{a%100:02d} €') if money else f'{a:,}'.replace(',',r'\,')
def bracket(x,xx,y,c=B):return [line(x,y,xx,y,c),line(x,y-.1,x,y+.1,c),line(xx,y-.1,xx,y+.1,c)]
def parts(total,first,unknown,corr=False,title='',labels=('Partie 1','Partie 2')):
 assert 0<first<total<=10000 and unknown in ('tout','premiere','seconde')
 second=total-first;cut=8*first/total
 a=G if corr and unknown=='premiere' else B;b=G if corr and unknown=='seconde' else B;c=G if corr and unknown=='tout' else B
 L=[n(4,3.25,title,B,16),rect(0,0,cut,.75,a),rect(cut,0,8-cut,.75,b)]+bracket(0,8,1.35,c)
 L += [n(4,2.1,'?' if unknown=='tout' and not corr else fmt(total),c,18)]
 for x,xx,value,tag,col,label in [(0,cut,first,'premiere',a,labels[0]),(cut,8,second,'seconde',b,labels[1])]:
  L += bracket(x,xx,-.35,col)+[n((x+xx)/2,-.95,'?' if unknown==tag and not corr else fmt(value),col,18),n((x+xx)/2,-1.7,label,B,13)]
 if corr:
  expression=f'{fmt(first)} + {fmt(second)} = {fmt(total)}' if unknown=='tout' else f'{fmt(total)} − {fmt(second if unknown=="premiere" else first)} = {fmt(first if unknown=="premiere" else second)}'
  L += [n(4,-2.85,expression,G,16)]
 return pic(L)
def compare(small,big,unknown,corr=False,title='',names=('A','B'),money=False):
 assert 0<small<big<=10000 and unknown in ('petite','grande','ecart')
 w=7.2;short=w*small/big;gap=big-small
 c=G if corr and unknown=='petite' else B;d=G if corr and unknown=='grande' else B;e=G if corr and unknown=='ecart' else B
 L=[n(3,3.05,title,B,16),rect(0,0,short,.75,c),rect(0,-2,short,.75,d),rect(short,-2,w-short,.75,e if unknown=='ecart' else d),n(-1.1,.35,names[0],B,13),n(-1.1,-1.65,names[1],B,13)]
 L += [n(short/2,1.4,'?' if unknown=='petite' and not corr else fmt(small,money),c,18),n(w/2,-.6,'?' if unknown=='grande' and not corr else fmt(big,money),d,18)]
 L += [line(short,-.12,short,-2.2,B+'!45','dashed')]+bracket(short,w,-2.55,e)
 L += [n((short+w)/2,-3.2,'?' if unknown=='ecart' and not corr else fmt(gap,money),e,18),n((short+w)/2,-3.95,'Écart',B,13)]
 return pic(L)
def phases():
 L=[]
 for j,(head,body) in enumerate([('Comprendre','Histoire et question'),('Représenter','Quantités et inconnu'),('Calculer','Une opération adaptée'),('Répondre','Unité et vérification')]):
  y=-j*2.15;c=G if j==3 else B
  L += [rect(-2.8,y-.65,5.6,1.3,c),n(0,y+.2,head,c,17),n(0,y-.3,body,B,13)]
  if j<3:L += [line(0,y-.8,0,y-1.33,B,'-{Stealth[length=2.2mm]}')]
 return pic(L)
FIGURES={'cours_demarche':phases(),'cours_livres_inconnu':parts(1250,480,'seconde',title='Livres de la bibliothèque',labels=('Documentaires','Romans')),'cours_livres_corrige':parts(1250,480,'seconde',True,'Livres de la bibliothèque',('Documentaires','Romans')),'cours_depart':parts(1313,275,'tout',True,'Cartes avant le don',('Données','Restantes')),'cours_comparaison':compare(570,650,'petite',True,'Collections d’images',('Noé','Lina')),'fiche_livres':parts(1250,480,'seconde',True,'Livres de la bibliothèque',('Documentaires','Romans'))}
PARTS={4734:(2121,1245,'tout','Cahiers de l’école',('Bleus','Rouges')),4735:(2500,675,'seconde','Enveloppes du carton',('Prises','Restantes')),4736:(3480,2756,'seconde','Places de la salle',('Occupées','Libres')),4737:(2130,1655,'premiere','Feuilles après livraison',('Avant','Livraison')),4738:(725,268,'tout','Billes avant le don',('Données','Restantes'))}
COMPARE={4739:(1435,1680,'ecart','Livres dans deux écoles',('A','B'),False),4740:(875,1250,'petite','Collections d’images',('Noé','Lina'),False),4741:(840,965,'grande','Prix des deux gourdes',('A','B'),True),4742:(77,95,'petite','Deux quantités à comparer',('Petite','Grande'),False)}
for oid,(total,first,unknown,title,labels) in PARTS.items():
 for corr,tag in [(False,'enonce'),(True,'corrige')]:FIGURES[f'ex{oid}_{tag}']=parts(total,first,unknown,corr,title,labels)
for oid,(small,big,unknown,title,names,money) in COMPARE.items():
 for corr,tag in [(False,'enonce'),(True,'corrige')]:FIGURES[f'ex{oid}_{tag}']=compare(small,big,unknown,corr,title,names,money)
M={'cours':{'348':{}},'fiches':{'286':{}},'exercices':{}}
for j,(key,alt) in enumerate([
 ('cours_demarche','Quatre moments dans quatre cadres espacés : comprendre, représenter, calculer, répondre et vérifier ; flèches entre les cadres.'),
 ('cours_livres_inconnu','Total 1 250 livres, partie connue 480 documentaires ; partie des romans inconnue, sans réponse donnée.'),
 ('cours_livres_corrige','Total 1 250 livres, 480 documentaires et 770 romans complétés en vert ; différence 770 vérifiée.'),
 ('cours_depart','Départ reconstitué en réunissant 275 cartes données et 1 038 restantes ; total 1 313 en vert.'),
 ('cours_comparaison','Noé 570 images en vert, Lina 650 et écart 80 donnés ; barres alignées, petite quantité retrouvée.')],1):M['cours']['348'][str(j)]={'fichier':key+'.png','alt':alt}
M['fiches']['286']['1']={'fichier':'fiche_livres.png','alt':'1 250 livres en deux parties, 480 documentaires et 770 romans, partie recherchée et calcul complétés en vert.'}
for oid,(total,first,unknown,title,labels) in PARTS.items():
 second=total-first
 first_alt=f'{title} : '+(f'deux parties données {first} et {second}, total à chercher.' if unknown=='tout' else f'total {total}, partie connue {second if unknown=="premiere" else first}, autre partie à chercher.')
 final_alt=f'{title} : total {total}, parties {first} et {second} ; quantité recherchée et calcul en vert.'
 M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':first_alt},'2':{'fichier':f'ex{oid}_corrige.png','alt':final_alt}}
for oid,(small,big,unknown,title,names,money) in COMPARE.items():
 vals={'petite':small,'grande':big,'ecart':big-small}
 def value(v):return f'{v//100},{v%100:02d} euros' if money else str(v)
 human={'petite':'petite quantité','grande':'grande quantité','ecart':'écart'}
 given=', '.join(human[k]+' '+value(v) for k,v in vals.items() if k!=unknown)
 M['exercices'][str(oid)]={'1':{'fichier':f'ex{oid}_enonce.png','alt':f'{title} : barres alignées ; données : {given} ; à chercher : {human[unknown]}.'},'2':{'fichier':f'ex{oid}_corrige.png','alt':f'{title} : petite {value(small)}, grande {value(big)}, écart {value(big-small)} ; quantité recherchée en vert.'}}
if __name__=='__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES['cours_prix'] = compare(350, 475, 'grande', True, 'Prix de deux livres', ('A', 'B'), True)
FIGURES['cours_pommes'] = parts(900, 365, 'seconde', True, 'Pommes du verger', ('Vendues', 'Restantes'))
FIGURES['cours_timbres'] = parts(640, 185, 'tout', True, 'Timbres avant le don', ('Donnés', 'Restants'))
FIGURES['fiche_depart'] = parts(1313, 275, 'tout', True, 'Cartes avant le don', ('Données', 'Restantes'))
FIGURES['fiche_comparaison'] = compare(570, 650, 'petite', True, 'Collections d’images', ('Noé', 'Lina'))
FIGURES['ex4734_q4_corrige'] = parts(2480, 2121, 'tout', True, 'Cahiers après la livraison', ('Avant', 'Verts'))
FIGURES['ex4735_q4_corrige'] = parts(1825, 450, 'seconde', True, 'Enveloppes du carton', ('Prises', 'Restantes'))
FIGURES['ex4736_q4_corrige'] = parts(724, 512, 'seconde', True, 'Places libres', ('Nouvelles', 'Encore libres'))
FIGURES['ex4737_q4_corrige'] = parts(2975, 2130, 'tout', True, 'Feuilles après la seconde livraison', ('Avant', 'Livraison'))
FIGURES['ex4738_q4_corrige'] = parts(725, 136, 'tout', True, 'Billes avant la perte', ('Perdues', 'Restantes'))
FIGURES['ex4739_q4_corrige'] = compare(1680, 1920, 'ecart', True, 'Livres dans deux écoles', ('B', 'C'))
FIGURES['ex4740_q4_corrige'] = compare(1250, 1710, 'grande', True, 'Collections d’images', ('Sami', 'Zoé'))
FIGURES['ex4741_q4_corrige'] = compare(730, 965, 'petite', True, 'Prix de deux gourdes', ('C', 'B'), True)
FIGURES['ex4742_q4_corrige'] = compare(95, 113, 'grande', True, 'Deux collections de cartes', ('Noé', 'Lina'))


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
