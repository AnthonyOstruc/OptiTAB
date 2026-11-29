from pathlib import Path
import ast,json,re
D=Path(__file__).resolve().parent;B=D/'385_sauvegarde_avant_refonte_20261122'
def write(n,t):(D/n).write_text(t.strip().replace(' €','\u00a0€')+'\n',encoding='utf-8')
write('cours_386.txt',(D/'385_cours.txt').read_text(encoding='utf-8'))
write('fiche_324.txt',r'''Titre: Résumé : Résoudre en deux étapes

<!-- optitab:1 -->
::: objectifs
- Organiser deux calculs liés et répondre à la question finale.
:::

## I. Préparer le plan
- Lire la question finale et nommer la quantité demandée.
- Chercher l’information qui manque avant de pouvoir y répondre.
- Poser une question intermédiaire et dire quel calcul la résout.

## II. Utiliser le résultat intermédiaire
- Livres : 125 au départ, 38 apportés, puis 47 prêtés.
- Après l’apport : $125+38=163$ livres.
- Après le prêt : $163-47=116$ livres.
- Le deuxième calcul utilise le résultat du premier.

[IMAGE_1]

## III. Choisir les deux opérations
- Réunir les couleurs connues, puis retirer leur total pour la couleur restante.
- Calculer le prix des objets identiques, puis ajouter un autre achat.
- Calculer la dépense, puis la retirer de l’argent donné pour la monnaie.
- Calculer le prix d’un lot, puis multiplier par le nombre de lots.

## IV. Vérifier et rédiger
- Nommer chaque résultat : euros pour un enfant ou pour tous les enfants.
- Contrôler la deuxième étape avec la relation inverse.
- Contrôler aussi le premier calcul si nécessaire.
- Répondre avec une phrase et l’unité de la question finale.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. S’arrêter au premier résultat : vérifier qu’il répond bien à la question finale.
2. Repartir du nombre initial pour la deuxième action : reprendre le résultat intermédiaire.
3. Réunir un tout et ses parties : on compterait certains objets deux fois.
4. Soustraire le nombre d’objets à une somme d’argent : calculer d’abord leur prix.
5. Confondre le prix d’un lot et le prix de tous les lots : préciser le rôle de chaque quantité.
:::''')
source=(B/'source_en_ligne/exercices.txt').read_text(encoding='utf-8')
OLD={ident:(title,diff,body) for title,ident,diff,body in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
tree=ast.parse((D.parent/'378_multiplier-et-former-des-paires/378_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ['original','section']:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<blocs>','exec'))
# Premier calcul, valeur intermédiaire, deuxième calcul avec x, réponse, contrôle.
DATA={
5092:(r'125+38',163,r'x-47',116,r'116+47=163','livres après l’apport','livres disponibles après le prêt','livres'),
5093:(r'86+74',160,r'245-x',85,r'85+160=245','perles rouges et bleues','perles vertes','perles'),
5094:(r'43-18',25,r'x+27',52,r'52-27=25','voyageurs après la descente','voyageurs après la montée','voyageurs'),
5095:(r'6\times2',12,r'x+5',17,r'17-5=12','euros pour les six crayons','euros pour tous les achats','euros'),
5096:(r'7\times4',28,r'50-x',22,r'22+28=50','euros dépensés pour les sept jeux','euros de monnaie','euros'),
5097:(r'3+2',5,r'x\times8',40,r'8\times5=40','euros pour un enfant','euros pour les huit enfants','euros'),
5098:(r'5\times6',30,r'x+9',39,r'39-9=30','balles dans les cinq sacs','balles au total','balles'),
5099:(r'135+78',213,r'260-x',47,r'47+213=260','places réservées le matin et l’après-midi','places libres','places'),
5100:(r'4\times5',20,r'30-x',10,r'10+20=30','euros dépensés pour les quatre livres','euros restants','euros'),
'nouveau-1':(r'4\times8',32,r'x-11',21,r'21+11=32','craies dans les quatre boîtes','craies restantes après utilisation','craies')}
PLAN={
5092:'La bibliothèque reçoit d’abord les nouveaux livres, puis en prête. Il faut donc connaître les livres présents après l’apport pour pouvoir retirer ceux qui sont prêtés. La première recherche utilise le départ et l’apport, sans traiter le prêt trop tôt.',
5093:'Les perles vertes complètent les perles rouges et bleues pour former toute la boîte. Il faut d’abord connaître le total des deux couleurs déjà comptées. Les rouges et les bleues sont des objets distincts : leur réunion forme une partie connue du tout.',
5094:'Les voyageurs descendent avant que les nouveaux montent. Pour ajouter les nouveaux voyageurs à ceux qui sont encore là, il faut d’abord savoir combien restent après la descente. Le nombre initial ne représente plus les personnes présentes à ce moment.',
5095:'Le prix de deux euros concerne un seul crayon. Avant d’ajouter le cahier à l’achat, il faut savoir combien coûtent ensemble les six crayons. On transforme ainsi le nombre d’objets et leur prix unitaire en une première dépense exprimée en euros.',
5096:'La monnaie dépend de la dépense totale. Le prix de quatre euros est celui d’un seul jeu, alors que l’on en achète sept. Il faut donc calculer le prix de tous les jeux avant de comparer la dépense aux cinquante euros donnés.',
5097:'Chaque enfant a besoin des deux fournitures. On peut d’abord réunir le prix du cahier et celui de la pochette pour un enfant, puis prendre huit fois ce coût. Cette organisation compte un lot complet par enfant et n’oublie aucune fourniture.',
5098:'Les neuf balles isolées s’ajoutent à toutes les balles rangées dans les sacs. Avant la réunion finale, on doit connaître le contenu des cinq sacs réunis. Chaque sac contient six balles ; le nombre de sacs ne donne pas directement ce total.',
5099:'Les places libres sont celles qui ne sont réservées ni le matin ni l’après-midi. On commence par réunir les deux ensembles de réservations, qui concernent des places distinctes, avant de retirer cette partie de la capacité totale.',
5100:'Pour connaître l’argent restant, Lina doit d’abord connaître le prix des quatre livres. Quatre compte les livres et cinq euros le prix de chacun. Retirer quatre euros confondrait le nombre d’objets achetés avec leur coût.',
'nouveau-1':'Les craies utilisées proviennent des quatre boîtes réunies. Il faut connaître le contenu total des boîtes avant d’en retirer onze. Le premier calcul doit donc compter toutes les craies, pas seulement les quatre boîtes qui les contiennent.'}
CALC1={
5092:r'Je décompose trente-huit : $125+30=155$, puis $155+8=163$.',
5093:r'Je décompose soixante-quatorze : $86+70=156$, puis $156+4=160$.',
5094:r'Je retire dix puis huit : $43-10=33$, puis $33-8=25$.',
5095:r'Les six crayons à deux euros donnent $6\times2=12$. Je peux contrôler avec deux groupes de six : $6+6=12$.',
5096:r'Je sépare sept jeux en cinq puis deux. Les cinq jeux coûtent $5\times4=20$ euros, les deux autres $2\times4=8$ euros ; $20+8=28$.',
5097:r'Je réunis les deux dépenses pour un enfant : $3+2=5$. Le résultat compte le coût d’un cahier et d’une pochette, pris une fois chacun.',
5098:r'Cinq groupes de six donnent $5\times6=30$. Je peux aussi lire trois groupes de dix après réorganisation : le total reste trente balles.',
5099:r'Je décompose soixante-dix-huit : $135+70=205$, puis $205+8=213$.',
5100:r'Quatre livres à cinq euros coûtent $4\times5=20$ euros. Deux livres coûtent $2\times5=10$ euros ; deux autres coûtent encore dix euros, et $10+10=20$.',
'nouveau-1':r'Quatre boîtes de huit donnent $4\times8=32$. Deux boîtes donnent $2\times8=16$, puis le double de ce total donne $16+16=32$.'}
CALC2={
5092:r'Je retire quarante puis sept : $163-40=123$, puis $123-7=116$.',
5093:r'Je retire cent puis soixante : $245-100=145$, puis $145-60=85$.',
5094:r'Je réunis vingt puis sept : $25+20=45$, puis $45+7=52$.',
5095:r'J’ajoute cinq au prix des crayons : $12+5=17$. Le résultat contient bien les deux dépenses, celle des crayons et celle du cahier.',
5096:r'Je retire vingt puis huit : $50-20=30$, puis $30-8=22$.',
5097:r'Huit lots coûtent $5\times8=40$ euros. Je vérifie aussi par les fournitures : $8\times3=24$, $8\times2=16$ et $24+16=40$.',
5098:r'Je réunis les trente balles des sacs et les neuf isolées : $30+9=39$. Aucune balle n’est comptée dans les deux parties.',
5099:r'Je retire deux cents puis treize : $260-200=60$, puis $60-13=47$.',
5100:r'Je retire le prix complet des livres : $30-20=10$. Le résultat vingt-six annoncé par Lina venait du retrait du nombre de livres ; il ne correspond pas à la dépense de vingt euros.',
'nouveau-1':r'Je retire dix puis un : $32-10=22$, puis $22-1=21$.'}
blocks=[]
for ident,(f1,mid,f2,end,control,midname,endname,unit) in DATA.items():
 if ident=='nouveau-1':
  title='Synthèse - Les craies de la classe';diff='hard'
  context='Une classe possède quatre boîtes de huit craies. On utilise onze craies. Combien de craies restent disponibles ?'
  qs=['Que faut-il trouver en premier ?','Calcule cette première quantité.','Quel calcul permet maintenant de répondre à la question finale ?','Effectue ce calcul et conclus.','Vérifie le résultat de la deuxième étape.']
  answers=['Le nombre de craies dans les quatre boîtes.','32 craies.',r'$32-11$.','21 craies.',r'La vérification donne $21+11=32$.']
 else:
  title,diff,qs,answers=original(ident)
  body=OLD[str(ident)][2].split('Énoncé:')[1].split('Étapes:')[0]
  context=re.split(r'^1\. ',body,flags=re.M)[0].replace('<!-- optitab:1 -->','').replace('[IMAGE_1]','').strip()
  if ident==5100:title=title.replace('Problème','Synthèse',1)
  if ident in [5098,5099]:diff='medium'
 f2=f2.replace('x',str(mid))
 second=('addition' if '+' in f2 else 'soustraction' if '-' in f2 else 'multiplication')
 # Les quatre cas emploient le même enchaînement logique, avec les unités explicites.
 secondreason=(f'Le deuxième calcul est une addition. On réunit la quantité intermédiaire {mid} avec l’autre partie annoncée. Les deux parties comptent maintenant des {unit} ; le résultat doit les contenir toutes deux sans oublier la première.' if second=='addition' else f'Le deuxième calcul est une soustraction. On enlève une quantité au total approprié pour chercher ce qui reste ou ce qui complète une partie. Le résultat intermédiaire {mid} remplace l’information qui manquait avant de pouvoir effectuer cette recherche.' if second=='soustraction' else f'Le deuxième calcul est une multiplication : chaque enfant utilise un lot complet dont le prix vient d’être trouvé. Le résultat intermédiaire {mid} concerne un seul enfant ; il doit être pris huit fois pour les huit enfants.')
 details=[
 ('Préparer la première recherche','Partir de la question finale et chercher l’information nécessaire avant d’y répondre.',PLAN[ident],f'La première quantité à trouver s’exprime en {unit} et correspond aux {midname}. Elle n’est pas encore la réponse finale, qui concerne les {endname}. Je garde une place pour ce résultat intermédiaire dans le plan et je prévois de le reprendre dans le deuxième calcul.','Choisir deux nombres au hasard ou traiter directement la dernière action peut oublier une information nécessaire. La première recherche doit produire une quantité qui servira réellement à répondre à la question finale.'),
 ('Calculer la quantité intermédiaire','Effectuer le premier calcul et préciser ce que compte son résultat.',f'La première opération est ${f1}$. '+CALC1[ident],f'Je trouve ${f1}={mid}$. Le nombre {mid} s’exprime en {unit} et désigne les {midname}. J’écris cette signification à côté du calcul ; je ne conclus pas encore sur les {endname}, car une deuxième opération reste nécessaire.','S’arrêter au résultat intermédiaire peut donner un nombre juste mais une réponse incomplète. Nommer précisément la première quantité et relire la question finale pour voir ce qu’il reste à faire.'),
 ('Choisir la deuxième opération','Utiliser le résultat intermédiaire avec l’autre donnée de l’histoire.',secondreason,f'J’écris ${f2}$. Cette écriture utilise le résultat {mid} avec son rôle correct et les données de la dernière recherche. Elle vise les {endname}, et non de nouveau les {midname}. La question suivante demandera d’effectuer ce calcul et de conclure.','Repartir du nombre initial ou remplacer le résultat intermédiaire par un nombre d’objets de nature différente changerait le problème. La deuxième opération doit utiliser l’information construite à la première étape.'),
 ('Calculer la réponse finale','Effectuer le deuxième calcul, puis répondre à la question complète.',CALC2[ident]+' Je garde le sens des quantités : le nombre utilisé ici provient bien du premier calcul et représente la bonne information intermédiaire.',f'Le deuxième calcul donne ${f2}={end}$. Le résultat final s’exprime en {unit} et correspond aux {endname}. Je relis les deux actions ou les deux recherches de l’histoire : elles ont chacune été traitées une fois, et la phrase de réponse nomme la quantité demandée.','Donner le premier résultat à la place du second oublie la fin du raisonnement. Le résultat final doit répondre à la question posée après toutes les actions, avec l’unité et le rôle adaptés.'),
 ('Vérifier la deuxième étape','Retrouver la quantité attendue avec une relation de contrôle.',(f'Pour vérifier le produit final, je relis huit groupes de cinq euros. Changer l’ordre des facteurs permet de contrôler le même total avec les mêmes huit lots ; on peut aussi utiliser les prix séparés des cahiers et des pochettes.' if ident==5097 else f'Le contrôle doit reprendre le résultat final {end} et la donnée de la deuxième opération. On cherche à retrouver une quantité déjà connue, avec les mêmes objets et les mêmes actions. Une vérification ne doit pas modifier le résultat intermédiaire {mid} pour forcer l’égalité.'),f'La vérification donne ${control}$. '+('On retrouve quarante euros pour huit lots de cinq ; le regroupement séparé des fournitures donne aussi vingt-quatre plus seize, soit quarante euros.' if ident==5097 else 'La quantité retrouvée est exactement celle que la deuxième étape devait utiliser ou reconstituer. Le contrôle confirme donc le lien entre le résultat final et les données de cette étape.')+' Je peux ensuite vérifier le premier calcul séparément si une hésitation subsiste.','Écrire un calcul sans expliquer ce qu’il retrouve ne contrôle pas clairement la solution. La vérification doit conserver les données et montrer précisément pourquoi le résultat respecte la relation de l’histoire.')]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{context}\n\n[IMAGE_1]\n\n'
 t+='\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(data,ans) in enumerate(zip(details,answers),1):
  head,met,one,two,error=data
  if j==4:two+='\n\n[IMAGE_2]'
  t+=section(j,head,met,one,two,ans,error)
 t+='\n::: retenir\n- Chercher une quantité intermédiaire utile avant la réponse finale.\n- Nommer chaque résultat et le reprendre dans la deuxième opération.\n- Vérifier les relations avec les mêmes données et répondre à la question finale.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(answers,1))
 blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks))
print('385 rédigé',len((D/'cours_386.txt').read_text(encoding='utf-8')))
