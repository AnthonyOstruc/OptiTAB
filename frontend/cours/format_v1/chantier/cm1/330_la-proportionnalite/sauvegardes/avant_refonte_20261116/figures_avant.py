from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B):return rf'\node[text={c}] at ({x},{y}) {{{t}}};'
def line(x,y,xx,yy,c=B,opt=''):return rf'\draw[{c},line width=.8pt{","+opt if opt else ""}] ({x},{y})--({xx},{yy});'
def rect(x,y,w,h,c=B):return rf'\draw[{c},fill={c}!5,line width=.8pt] ({x},{y}) rectangle ({x+w},{y+h});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'
def book(x,y):return [rect(x,y,.38,.7),line(x+.08,y,x+.08,y+.7)]
def books():
 L=[n(2.5,5,'Livres identiques, sans emballage')]
 for j,(count,y,lab,mass) in enumerate([(4,3,'4 livres','6 kg'),(12,0,'12 livres','18 kg')]):
  for i in range(count):L+=book(.4+(i%4)*.65,y+(i//4)*.85)
  L += [n(4,y+.8,lab),n(4,y,mass,G if j else B)]
 L += [n(2.5,-.85,'Trois fois autant : masse triplée',G)]
 return pic(L)
def pair(top,a,b,bottom,c,d,corr=False,answer='',foot='',icon='bag'):
 L=[]
 for title,left,right,y,isanswer in [(top,a,b,3.4,False),(bottom,c,d,0,corr)]:
  L += [n(2.5,y+1.6,title)]
  if icon=='bag':
   L += [rect(0,y,1.1,.9),line(.15,y+.9,.3,y+1.15),line(.3,y+1.15,.8,y+1.15),line(.8,y+1.15,.95,y+.9)]
  elif icon=='clock':
   L += [rf'\draw[{B}] (.55,{y+.5}) circle (.5);',line(.55,y+.5,.55,y+.85),line(.55,y+.5,.85,y+.5)]
  elif icon=='ribbon':
   L += [rect(0,y+.2,1.1,.45)]
  elif icon=='tank':
   L += [rect(0,y,1.1,1)]
  L += [n(2.6,y+.8,left),n(2.6,y+.05,answer if isanswer else right,G if isanswer else B)]
 if corr and foot:L += [n(2.5,-1.05,foot,G)]
 return pic(L)
def half():return pair('Même tarif','10 étiquettes','8 euros','Moitié du groupe','5 étiquettes','',True,'4 euros','Prendre la moitié des deux quantités')
def bars(fixed,unit,counts,corr=False,course=False):
 L=[n(2.5,6.5,rf'Inscription : {fixed} euros, une fois'),n(2.5,5.8,rf'Puis {unit} euros par '+('séance' if course else 'entrée'))]
 for y,k in [(3.4,counts[0]),(0,counts[1])]:
  fw=fixed*.23;vw=unit*k*.23
  L += [n(2.5,y+1.4,str(k)+(' séances' if course else ' entrées')),rect(0,y,fw,.55),rect(fw,y,vw,.55,'otOrange'),n(fw/2,y-.5,str(fixed)+' fixes')]
  if corr:L += [n(fw+vw/2,y-.5,str(unit*k),G),n(2.5,y-1.15,rf'Total : {fixed+unit*k} euros',G)]
  else:L += [n(fw+vw/2,y-.5,'Entrées'),n(2.5,y-1.15,'Total à trouver')]
 return pic(L)
def contexts(corr=False):
 L=[]
 for y,title,sub,result in [(6,'A : boîtes identiques','Nombre et masse','Oui : mêmes boîtes'),(3,'B : enfants','Âge et taille','Non : grandir ne suit pas l’âge'),(0,'C : billets au même tarif','Nombre et prix, sans frais fixes','Oui : tarif constant')]:
  L += [n(2.5,y+1,title),n(2.5,y+.3,sub)]
  if corr:L += [n(2.5,y-.5,result,G)]
 return pic(L)
def recipe(corr=False):
 L=[n(2.5,6,'Recette pour 4 personnes'),rect(.4,3.1,4.2,2.1),n(2.5,4.7,'150 g de farine'),n(2.5,4,'2 œufs'),n(2.5,3.4,'25 cL de lait'),n(2.5,2.2,'Même recette pour 12 personnes')]
 for y,t in [(1.4,'450 g de farine' if corr else 'Farine : ?'),(.7,'6 œufs' if corr else 'Œufs : ?'),(0,'75 cL de lait' if corr else 'Lait : ?')]:L += [n(2.5,y,t,G if corr else B)]
 if corr:L += [n(2.5,-.9,'Chaque ingrédient est triplé',G)]
 return pic(L)
def squares(corr=False):
 L=[]
 for side,y in [(2,6),(4,0)]:
  for i in range(side+1):L += [line(0,y+i*.8,side*.8,y+i*.8),line(i*.8,y,i*.8,y+side*.8)]
  L += [n(1.6,y+side*.8+.65,rf'Côté : {side} carreaux')]
  if corr:L += [n(2.5,y-.65,rf'Contour : {4*side} unités',G),n(2.5,y-1.3,rf'Surface : {side*side} carreaux',G)]
 return pic(L)
FIGURES={'cours_livres':books(),'cours_moitie':half(),'cours_frais':bars(5,3,[2,4],True,True),'cours_baguettes':pair('Baguettes identiques','5 baguettes','50 cm','Longueur demandée','2 m = 200 cm','',True,'20 baguettes','Quatre fois la longueur connue',icon='ribbon'),'fiche_moitie':half()}
for corr in [False,True]:
 suf='_corrige' if corr else '_enonce'
 FIGURES['conditions'+suf]=contexts(corr)
 FIGURES['pommes'+suf]=pair('Même tarif au kilogramme','2 kg de pommes','3,60 euros','Quantité demandée','6 kg de pommes','Prix : ?',corr,'10,80 euros','Trois fois autant de pommes')
 FIGURES['recette'+suf]=recipe(corr)
 FIGURES['cerises'+suf]=pair('Même tarif au kilogramme','600 g de cerises','9 euros','Quantité demandée','300 g de cerises','Prix : ?',corr,'4,50 euros','900 centimes : moitié = 450 centimes')
 FIGURES['train'+suf]=pair('Vitesse constante','3 min de marche','18 m','Sans arrêt','9 min de marche','Distance : ?',corr,'54 m','Avec 3 min d’arrêt : 6 min de marche, 36 m',icon='clock')
 FIGURES['inscription'+suf]=bars(6,2,[3,6],corr)
 FIGURES['pompe'+suf]=pair('Débit constant','24 L en 6 min','Cuve vide : 80 L','Volume à verser','72 L','Durée : ?',corr,'18 min','Marge restante dans la cuve : 8 L',icon='tank')
 FIGURES['offres'+suf]=pair('Boulangerie Amandine','6 pains','9 euros','Boulangerie Basile','12 pains','17,40 euros',False,icon='bag') if not corr else pair('Pour 12 pains chez Amandine','12 pains','18 euros','Pour 12 pains chez Basile','12 pains','17,40 euros',True,'17,40 euros','Basile : économie de 0,60 euro')
 if corr:FIGURES['offres'+suf]=FIGURES['offres'+suf].replace('{18 euros}','{\\textcolor{otGreenDark}{18 euros}}')
 FIGURES['carres'+suf]=squares(corr)
 FIGURES['ruban'+suf]=pair('Éléments identiques bout à bout','20 éléments','80 cm','Longueur demandée','8 m','Éléments : ?',corr,'200 éléments','8 m = 800 cm ; dix fois 80 cm',icon='ribbon')
if __name__=='__main__':
 C={'cours':{'331':{}},'fiches':{'269':{}},'exercices':{}}
 course=[('cours_livres','Livres identiques en groupes de quatre : quatre livres pèsent 6 kg et douze livres 18 kg, réponse en vert.'),('cours_moitie','Dix étiquettes coûtent 8 euros ; cinq étiquettes coûtent 4 euros, moitié complétée en vert.'),('cours_frais','Part fixe de 5 euros et part variable de 3 euros par séance : deux séances coûtent 11 euros et quatre 17 euros.'),('cours_baguettes','Cinq baguettes mesurent 50 cm ; pour 2 m, soit 200 cm, vingt baguettes sont nécessaires, réponse verte.')]
 for i,(stem,alt) in enumerate(course,1):C['cours']['331'][str(i)]={'fichier':stem+'.png','alt':alt}
 C['fiches']['269']['1']={'fichier':'fiche_moitie.png','alt':course[1][1]}
 descriptions={4557:('conditions','Trois situations, boîtes identiques, âge et taille, billets à tarif constant'),4558:('pommes','Pommes au même tarif, 2 kg pour 3,60 euros et prix de 6 kg'),4559:('recette','Recette de quatre à douze personnes, farine, œufs et lait'),4562:('cerises','Cerises au même tarif, 600 g pour 9 euros et prix de 300 g'),4564:('train','Train à vitesse constante, 18 m en 3 minutes et distance en 9 minutes'),4566:('inscription','Inscription fixe de 6 euros et 2 euros par entrée, trois et six entrées'),4567:('pompe','Pompe à débit constant, 24 L en 6 minutes, objectif 72 L et cuve de 80 L'),4569:('offres','Deux offres de pain, six pains pour 9 euros et douze pour 17,40 euros'),4571:('carres','Carrés quadrillés de côtés deux et quatre carreaux, contour et surface à comparer'),4570:('ruban','Guirlande de vingt éléments pour 80 cm, longueur demandée 8 m')}
 for oid,(stem,alt) in descriptions.items():C['exercices'][str(oid)]={str(i):{'fichier':stem+suf+'.png','alt':alt+(' ; réponses complétées en vert.' if i==2 else ' ; aucune réponse à trouver indiquée.')} for i,suf in [(1,'_enonce'),(2,'_corrige')]}
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
