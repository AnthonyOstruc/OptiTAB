from pathlib import Path
import json
B='otNavy';G='otGreenDark'
def n(x,y,t,c=B):return rf'\node[text={c}] at ({x:.6f},{y:.6f}) {{{t}}};'
def rect(x,y,w,h,c=B):return rf'\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x+w:.6f},{y+h:.6f});'
def pic(L):return '\\begin{tikzpicture}\n'+'\n'.join(L)+'\n\\end{tikzpicture}'

# Chaque rang reste une colonne ; les légendes sont séparées du quadrillage.
def ledger(rows,title='Échanger les groupes',corr=False):
 L=[n(2.4,2,title)];y=0
 for caption,vals in rows:
  L += [n(2.4,y+.8,caption)]
  for j,v in enumerate(vals):
   c=G if corr else B;x=j*1.55
   L += [rect(x-.48,y-.3,.96,.6,c),n(x,y,str(v),c),n(x,y-.75,'MCDU'[j])]
  y-=2.3
 L += [n(2.4,y+.55,'M : milliers ; C : centaines'),n(2.4,y-.05,'D : dizaines ; U : unités')]
 return pic(L)

def strips(rows,title,corr=False):
 L=[n(2.4,1.4,title)];y=0
 for caption,text in rows:
  L += [n(2.4,y,caption),n(2.4,y-.75,text,G if corr else B)]
  y-=2.1
 return pic(L)

def relations():
 L=[n(2.5,1.1,'Réunir dix groupes de même sorte')]
 for row,(lab,result) in enumerate([('unités','1 dizaine'),('dizaines','1 centaine'),('centaines','1 millier')]):
  y=-row*2.4
  for k in range(10):
   x=(k%5)*.43;yy=y-(k//5)*.5
   L += [rect(x,yy,.27,.27)]
  L += [n(.95,y-1.05,'10 '+lab),rf'\draw[->,{B},line width=.8pt] (2.3,{y-.1})--(3,{y-.1});',rect(3.35,y-.4,.6,.6,G),n(3.65,y-1.05,result,G)]
 return pic(L)

def stock(corr=False):
 # 3 milliers, 12 centaines, 4 dizaines, 16 unités, effectivement dessinés.
 counts=[3,12,4,16];L=[n(2.55,4.7,'Collection avant les échanges')]
 for j,count in enumerate(counts):
  x=j*1.75;L += [n(x,3.95,'MCDU'[j])]
  for k in range(count):
   xx=x+((k%2)-.5)*.28;yy=3.35-(k//2)*.38
   L += [rect(xx-.08,yy-.08,.16,.16)]
 L += [n(2.55,-.35,'Un carré = un groupe du rang indiqué'),n(2.55,-1,'M : milliers ; C : centaines'),n(2.55,-1.65,'D : dizaines ; U : unités')]
 if corr:L += [n(2.55,-2.5,'Après échanges : 4 M, 2 C, 5 D, 6 U',G),n(2.55,-3.15,'4 256 objets',G)]
 return pic(L)

FIGURES={
 'cours_relations':relations(),
 'cours_echanges':ledger([('Avant les échanges',[2,14,3,17]),('Après échange de 10 unités',[2,14,4,7]),('Après échange de 10 centaines',[3,4,4,7])],corr=True),
 'cours_decompositions':strips([('Selon les chiffres','3 M + 4 C + 4 D + 7 U'),('En centaines et unités','34 C + 47 U'),('En dizaines et unités','344 D + 7 U')],'Même quantité : 3 447',True),
 'cours_groupes':strips([('Chiffre des centaines','7, qui représente 700'),('Toutes les centaines entières','47 centaines et 35 unités'),('Toutes les dizaines entières','473 dizaines et 5 unités')],'Lire 4 735',True),
 'cours_lots':strips([('Besoin : 1 465 étiquettes','Lots de 100 seulement'),('14 lots : 1 400','Il manque 65 étiquettes'),('15 lots : 1 500','Il restera 35 étiquettes')],'Acheter suffisamment',True),
 'fiche_echanges':ledger([('Même quantité avant échange',[2,14,3,17]),('Même quantité après échange',[3,4,4,7])],corr=True),
 'collection_enonce':stock(),
 'collection_corrige':stock(True),
}
for corr in [False,True]:
 suf='_corrige' if corr else '_enonce'
 FIGURES['zero'+suf]=ledger([('Construire 6 082',[6,0,8,2] if corr else ['?']*4)],'Garder les rangs vides',corr)
 FIGURES['taille'+suf]=strips([('4 700','47 centaines = 470 dizaines' if corr else '? centaines = ? dizaines'),('2 350','235 dizaines = 23 C + 50 U' if corr else '? dizaines = ? C + ? U')],'Changer de groupes',corr)
 FIGURES['chiffre'+suf]=strips([('Chiffre des centaines','4, qui représente 400' if corr else '?'),('Centaines entières et reste','74 C + 62 U' if corr else '? C + ? U'),('Dizaines entières et reste','746 D + 2 U' if corr else '? D + ? U')],'Examiner 7 462',corr)
 FIGURES['ouvrir'+suf]=ledger([('Collection de départ',[5,0,1,8]),('Après ouverture d’un millier',[4,10,1,8] if corr else ['?']*4)],'Conserver 5 018 objets',corr)
 FIGURES['retirer'+suf]=ledger([('Départ : 8 000',[8,0,0,0]),('Après ouverture de groupes',[7,9,10,0] if corr else ['?']*4),('Après retrait d’une dizaine',[7,9,9,0] if corr else ['?']*4)],'Préparer puis retirer',corr)
 FIGURES['lots'+suf]=strips([('Besoin : 1 260 feuilles','Lots de 100 uniquement'),('12 lots : 1 200 feuilles' if corr else '12 lots : ? feuilles','Il manque 60 feuilles' if corr else 'Suffisant ?'),('Nombre de lots choisi','13 lots ; 40 feuilles restantes' if corr else '? lots ; ? feuilles restantes')],'Commander des lots complets',corr)
 FIGURES['reserve'+suf]=ledger([('Collection de la réserve',[0,26,0,48]),('Après regroupement',[2,6,4,8] if corr else ['?']*4)],'Préparer 2 648 perles',corr)
 FIGURES['noe'+suf]=strips([('Toutes les centaines entières','34 C + 5 U' if corr else '? C + ? U'),('Avec 33 centaines','33 C + 105 U' if corr else '33 C + ? U'),('Avec 33 C et des dizaines','33 C + 10 D + 5 U' if corr else '33 C + ? D + ? U')],'Conserver 3 405 objets',corr)

LEGENDES={
 'cours_relations':'Trois échanges : dix unités pour une dizaine, dix dizaines pour une centaine, dix centaines pour un millier.',
 'cours_echanges':'Deux milliers, quatorze centaines, trois dizaines et dix-sept unités deviennent trois milliers, quatre centaines, quatre dizaines et sept unités.',
 'cours_decompositions':'Trois décompositions de 3 447 : 3 M 4 C 4 D 7 U ; 34 centaines et 47 unités ; 344 dizaines et 7 unités.',
 'cours_groupes':'Pour 4 735, chiffre des centaines 7 ; 47 centaines et 35 unités ; 473 dizaines et 5 unités.',
 'cours_lots':'Pour 1 465 étiquettes : quatorze lots insuffisants, quinze lots suffisants avec trente-cinq étiquettes restantes.',
 'fiche_echanges':'Les échanges conservent le total de 3 447 objets.',
}
M={'cours':{'335':{}},'fiches':{'273':{}},'exercices':{}}
for j,name in enumerate(['cours_relations','cours_echanges','cours_decompositions','cours_groupes','cours_lots'],1):M['cours']['335'][str(j)]={'fichier':name+'.png','alt':LEGENDES[name]}
M['fiches']['273']['1']={'fichier':'fiche_echanges.png','alt':LEGENDES['fiche_echanges']}
for i,name in zip(range(4617,4626),['collection','zero','taille','chiffre','ouvrir','retirer','lots','reserve','noe']):
 M['exercices'][str(i)]={str(j):{'fichier':name+suf+'.png','alt':('Données et cases à compléter, sans réponses ajoutées.' if j==1 else 'Échanges et décompositions corrigés, réponses en vert.')+' '+{'collection':'Collection de 3 milliers, 12 centaines, 4 dizaines et 16 unités.','zero':'Construction de 6 082.','taille':'Conversions de 4 700 et 2 350.','chiffre':'Chiffre et groupes entiers dans 7 462.','ouvrir':'Ouverture d’un millier dans 5 018.','retirer':'Retrait d’une dizaine à 8 000.','lots':'Commande de lots de cent pour 1 260 feuilles.','reserve':'Réserve de 26 centaines et 48 unités.','noe':'Plusieurs décompositions de 3 405.'}[name]} for j,suf in [(1,'_enonce'),(2,'_corrige')]}
if __name__=='__main__':
 (Path(__file__).parent/'correspondance.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf8')
