"""Monnaie de jeu : valeur des pièces, zéros et compléments verticaux."""
from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B,size=17):return rf'\node[text={c},font=\fontsize{{{size}}}{{{size+3}}}\selectfont] at ({x:.5f},{y:.5f}) {{{t}}};'
def line(x,y,a,b,c=B,opt=''):return rf'\draw[{c},line width=.9pt{","+opt if opt else ""}] ({x:.5f},{y:.5f})--({a:.5f},{b:.5f});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.5f},{y:.5f}) rectangle ({x+w:.5f},{y+h:.5f});'
def math(t):return '$'+t+'$'
def price(c):return f'{c//100},{c%100:02d} €'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def coin(x,y,value,c=B):
 amount=value//100 if value>=100 else value;unit='€' if value>=100 else 'c'
 return [rf'\draw[{c},fill={c}!7,line width=.9pt] ({x:.5f},{y:.5f}) circle (.7);',n(x,y+.22,str(amount),c,19),n(x,y-.32,unit,c,13)]
def coins(values,c=B,y0=0):
 L=[]
 for j,v in enumerate(values):L+=coin(1+2.7*(j%3),y0-2.1*(j//3),v,c)
 return L
def bill(x,y,value,c=B):
 return [rect(x-1,y-.65,2,1.3,c),n(x,y,str(value)+' €',c,20)]
def euro():
 L=[n(3.7,4.6,'Un euro en pièces de dix centimes',B,16)]+coin(3.7,2.9,100)
 L+=[line(3.7,1.9,3.7,1.2,G,'->')]
 for j in range(10):L+=coin(.6+1.55*(j%5),-2.0*(j//5),10,G)
 L+=[n(3.7,-3.9,math(r'10\times10=100')+' c',G,21)]
 return pic(L)
def pair():
 L=[n(3.7,2.6,'Deux prix à ne pas confondre',B,17)]
 for j,c in enumerate([5,50]):
  y=-5*j
  L+=coin(2,y,200)+coin(5.3,y,c)
  L += [n(3.7,y-1.7,price(200+c),G,23)]
 return pic(L)
def conversion(data,corr,title,direction='to_c',with_coins=False):
 L=[n(3.7,2.6,title,B,17)]
 for j,(c,known) in enumerate(data):
  y=-3*j
  answer=str(c)+' c' if direction=='to_c' else price(c)
  L += [rect(0,y-.6,3,1.2),n(1.5,y,known,B,21),line(3.35,y,4,y,G if corr else B,'->'),rect(4.4,y-.6,3,1.2,G if corr else B),n(5.9,y,answer if corr else ('? c' if direction=='to_c' else '? €'),G if corr else B,21)]
 if corr and with_coins:
  L+=[n(3.7,-6,'Exemple pour 12,60 €',B,17)]+bill(1.3,-8,10,G)+coin(4,-8,200,G)+coin(6.5,-8,50,G)+coin(4,-10.1,10,G)
 return pic(L)
def dictated(corr):
 L=[n(3.7,2.5,'Écrire les prix dictés',B,18)]
 for j,(words,a) in enumerate([('Trois euros et huit centimes',308),('Douze euros et cinquante centimes',1250)]):
  y=-4*j
  L += [n(3.7,y,words,B,16),n(3.7,y-1.6,price(a) if corr else '? €',G if corr else B,24)]
 return pic(L)
def comparison(corr):
 L=[n(3.7,2.5,'Deux paires à comparer',B,18)]
 for j,(a,b,sign) in enumerate([(price(605),price(650),'<'),(price(480),'480 c','=')]):
  y=-3*j
  L += [n(1.5,y,a,B,21),n(5.9,y,b,B,21),n(3.7,y,math(sign) if corr else '?',G if corr else B,23)]
 L += [n(3.7,-5.6,'Deux porte-monnaie',B,18),n(1,-7,'A',B,20)]
 for j in range(4):L+=coin(2.1+1.5*(j%2),-7-2*(j//2),10)
 L += [n(5.2,-7,'B',B,20)]+coin(6.6,-7,50)
 if corr:L += [n(3.7,-11.2,math(r'4\times10=40')+' c',G,21),n(3.7,-13,math(r'40<50')+' : B a plus d’argent.',G,18)]
 return pic(L)
def compose(corr):
 if not corr:
  return pic([n(3.7,2.6,'Modèles de pièces disponibles',B,17)]+coins([200,100,50,20,10,5,2,1]))
 L=[n(3.7,2.5,'Une composition de 3,75 €',B,18)]+coins([200,100,50,20,5],G)
 L += [n(3.7,-4.2,math(r'200+100=300')+' c',G,20),n(3.7,-5.8,math(r'50+20+5=75')+' c',G,20),n(3.7,-7.4,math(r'300+75=375')+' c',G,20),n(3.7,-9.4,'Échanger la pièce de 20 c',B,17)]
 L += coin(1.3,-11.4,20)+[line(2.4,-11.4,3.3,-11.4,G,'->')]+coin(4.5,-11.4,10,G)+coin(6.4,-11.4,10,G)
 L += [n(3.7,-13.4,'Six pièces ; toujours 3,75 €.',G,18)]
 return pic(L)
def change(start,middle,end,corr,title,show_coins=False):
 L=[n(3.7,2.6,title,B,17)]
 vals=[start,middle,end] if middle is not None else [start,end]
 for j,v in enumerate(vals):
  y=-3.6*j
  L += [line(1.1,y,1.7,y),n(4.5,y,price(v),B,23)]
  if j:
   prev=vals[j-1];label=(str(v-prev)+' c' if v-prev<100 else price(v-prev)) if corr else '?'
   L += [line(1.4,y+3.6,1.4,y,G if corr else B,'->'),n(4.5,y+1.8,'+ '+label,G if corr else B,21)]
 if corr:
  base=-3.6*(len(vals)-1)-2.2
  L += [n(3.7,base,'Monnaie : '+price(end-start),G,22)]
  if show_coins:L += coins([20,10,5] if end-start==35 else [200,10,5],G,base-2.4)
 return pic(L)
def ranking(corr):
 L=[n(3.7,2.5,'Quatre étiquettes de prix',B,18)]
 for j,(a,v) in enumerate([('A',809),('B',890),('C',850),('D',805)]):
  x=0 if j%2==0 else 4.3;y=-3*(j//2)
  L += [rect(x,y-.7,3.1,1.4),n(x+1.55,y,a+' : '+price(v),B,18)]
 L += [n(3.7,-5.6,'Budget : '+price(810),B,21)]
 if corr:
  L += [n(3.7,-7.9,'Du moins cher au plus cher',G,17)]
  for j,(a,v) in enumerate([('D',805),('A',809),('C',850),('B',890)]):L+=[n(3.7,-9.6-1.7*j,a+' : '+str(v)+' c',G,21)]
  L += [n(3.7,-17,'A ou D : un seul article à la fois.',G,17)]
 return pic(L)
def zeros(corr):
 L=[n(3.7,2.6,'Lire les deux chiffres de centimes',B,16)]
 for j,(v,amount) in enumerate([(906,'9,06 €'),(960,'9,60 €')] if corr else [(906,'9,06 €')]):
  y=-6*j
  L += [n(3.7,y,amount,B,24)]
  for k,(head,num) in enumerate([('euros',9),('dizaines de c',(v%100)//10),('centimes',v%10)]):
   x=.2+2.7*k
   L += [n(x+1,y-1.6,head,B,12),rect(x,y-3.7,2,1.4),n(x+1,y-3,num,G if corr else B,25)]
  if corr:L += [n(3.7,y-4.9,str(v)+' c',G,22)]
 if corr:L += [n(3.7,-13,math(r'960-906=54')+' c',G,22)]
 return pic(L)
FIGURES={
 'cours_euro':euro(),
 'cours_deux_prix':pair(),
 'cours_centimes':conversion([(308,'3,08 €')],True,'Échanger les euros, puis ajouter'),
 'cours_composer':pic([n(3.7,2.5,'Une somme de 3,75 €',B,18)]+coins([200,100,50,20,5],G)+[n(3.7,-4.2,'375 c, soit 3,75 €',G,22)]),
 'cours_complement':change(368,400,500,True,'Compléter de 3,68 € jusqu’à 5 €'),
 'fiche_deux_prix':pair(),
}
CASES={
4851:('Écrire les prix dictés',dictated),
4852:('Échanger les euros',lambda c:conversion([(425,'4,25 €'),(703,'7,03 €'),(1000,'10 €')],c,'Exprimer les prix en centimes')),
4853:('Regrouper les centimes',lambda c:conversion([(508,'508 c'),(1260,'1 260 c')],c,'Former des euros','to_e',True)),
4854:('Comparer les valeurs',comparison),
4855:('Composer et échanger',compose),
4856:('Rendre sur cinq euros',lambda c:change(465,None,500,c,'Un achat payé avec 5 €',True)),
4857:('Rendre sur dix euros',lambda c:change(785,800,1000,c,'Compléter jusqu’à 10 €',True)),
4858:('Ranger et respecter le budget',ranking),
4859:('Lire les zéros',zeros),
}
for i,(title,fn) in CASES.items():
 for suffix,c in [('enonce',False),('corrige',True)]:FIGURES[f'ex{i}_{suffix}']=fn(c)
M={'cours':{'361':{}},'fiches':{'299':{}},'exercices':{}}
alts=['Une pièce de un euro équivaut à dix pièces de dix centimes, en vert.','Deux euros et cinq centimes, puis deux euros et cinquante centimes : deux sommes distinctes.','Trois euros et huit centimes donnent trois cent huit centimes.','Cinq pièces de jeu représentent trois euros et soixante-quinze centimes.','Deux compléments : trente-deux centimes pour atteindre quatre euros, puis un euro pour atteindre cinq euros.']
for j,name in enumerate(list(FIGURES)[:5],1):M['cours']['361'][str(j)]={'fichier':name+'.png','alt':alts[j-1]}
M['fiches']['299']['1']={'fichier':'fiche_deux_prix.png','alt':alts[1]}
for i,(title,fn) in CASES.items():
 M['exercices'][str(i)]={str(j):{'fichier':f'ex{i}_{s}.png','alt':title+(' : prix et valeurs donnés ; sommes, comparaison ou monnaie à chercher.' if j==1 else ' : écritures, pièces, comparaison ou compléments expliqués en vert.')} for j,s in [(1,'enonce'),(2,'corrige')]}
if __name__ == '__main__':(Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


# ------------------------------------------------------------------ reprise des schémas (17/11)
def dict_list(items,title):
 L=[n(3.7,2.5,title,B,18)]
 for j,(words,a) in enumerate(items):
  y=-4*j;L += [n(3.7,y,words,B,16),n(3.7,y-1.6,price(a),G,24)]
 return pic(L)
def cmp_prices(pairs,title):
 L=[n(3.7,2.5,title,B,18)]
 for j,(a,b,sign,ca,cb) in enumerate(pairs):
  y=-4*j
  L += [n(1.5,y,a,B,21),n(5.9,y,b,B,21),n(3.7,y,math(sign),G,23),n(3.7,y-1.7,math(str(ca)+r'\text{ c}'+sign+str(cb)+r'\text{ c}'),G,20)]
 return pic(L)
def rank_prices(items,title,sub,foot):
 L=[n(3.7,2.6,title,B,17),n(3.7,1.3,sub,G,16)]
 for j,(a,v,new) in enumerate(items):L += [n(3.7,-.3-1.6*j,a+' : '+price(v),G if new else B,20)]
 L += [n(3.7,-.3-1.6*len(items)-.5,foot,G,17)]
 return pic(L)
def zeros2(v1,v2):
 L=[n(3.7,2.6,'Lire les deux chiffres de centimes',B,16)]
 for j,v in enumerate([v1,v2]):
  y=-7.2*j
  L += [n(3.7,y,price(v),B,24)]
  for k,(head,num) in enumerate([('euros',v//100),('dizaines de c',(v%100)//10),('centimes',v%10)]):
   x=.2+2.7*k
   L += [n(x+1,y-1.6,head,B,12),rect(x,y-3.7,2,1.4),n(x+1,y-3,num,G,25)]
  L += [n(3.7,y-4.9,str(v)+' c',G,22)]
 L += [n(3.7,-14.6,math(str(v2)+'-'+str(v1)+'='+str(v2-v1))+' c',G,22)]
 return pic(L)
def compo(values,title,foot):
 return pic([n(3.7,2.5,title,B,18)]+coins(values,G)+[n(3.7,-4.2,foot,G,21)])
FIGURES['cours_euros_centimes'] = conversion([(200,'2 €'),(150,'1,50 €')],True,'Des euros en centimes')
FIGURES['cours_prix_zero'] = conversion([(305,'3,05 €'),(350,'3,50 €')],True,'Deux prix différents')
FIGURES['cours_regrouper'] = conversion([(745,'745 c'),(1020,'1 020 c')],True,'Regrouper des centimes','to_e')
FIGURES['cours_somme'] = compo([200,20,20],'Une somme de 2,40 €','240 c, soit 2,40 €')
FIGURES['cours_monnaie'] = change(270,300,500,True,'Compléter de 2,70 € jusqu’à 5 €')
FIGURES['fiche_centimes'] = conversion([(425,'4,25 €'),(1000,'10 €')],True,'Écrire en centimes')
FIGURES['fiche_comparer'] = cmp_prices([('3,09 €','3,90 €','<',309,390)],'Comparer deux prix')
FIGURES['fiche_monnaie'] = change(650,700,1000,True,'Compléter jusqu’à 10 €')
FIGURES['ex4851_q4_corrige'] = dict_list([('Cinq euros et quatre-vingt-dix centimes',590),('Vingt euros et sept centimes',2007)],'Deux autres prix dictés')
FIGURES['ex4852_q4_corrige'] = conversion([(1540,'15,40 €')],True,'Un autre prix en centimes')
FIGURES['ex4853_q4_corrige'] = conversion([(2005,'2 005 c')],True,'Une autre somme en euros','to_e')
FIGURES['ex4854_q4_corrige'] = cmp_prices([('2,09 €','2,90 €','<',209,290),('7 €','700 c','=',700,700)],'Deux nouvelles paires')
FIGURES['ex4855_q4_corrige'] = compo([200,50,20,10,5],'Une composition de 2,85 €','285 c, soit 2,85 €')
FIGURES['ex4856_q4_corrige'] = change(340,400,500,True,'Un achat de 3,40 € payé avec 5 €')
FIGURES['ex4857_q4_corrige'] = change(630,700,1000,True,'Compléter de 6,30 € jusqu’à 10 €')
FIGURES['ex4858_q4_corrige'] = rank_prices([('D',805,False),('A',809,False),('E',810,True),('C',850,False),('B',890,False)],'Placer l’article E','Du moins cher au plus cher','E coûte exactement le budget.')
FIGURES['ex4859_q4_corrige'] = zeros2(508,580)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
