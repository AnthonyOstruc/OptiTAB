from pathlib import Path
import ast,json,re
D=Path(__file__).resolve().parent;B=D/'384_sauvegarde_avant_refonte_20261122'
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_385.txt',(D/'384_cours.txt').read_text(encoding='utf-8'))
write('fiche_323.txt',r'''Titre: Résumé : Comparer deux quantités

<!-- optitab:1 -->
::: objectifs
- Identifier les deux quantités et leur écart pour choisir le calcul.
:::

## I. Les trois rôles
- Nommer la petite quantité, la grande et l’écart.
- L’écart compte ce que la grande possède de plus que la petite.
- « Noé en a vingt-huit de plus » et « Lina en a vingt-huit de moins » décrivent le même écart.

## II. Une collection inconnue
- Grande inconnue : petite quantité plus écart.
- $125+28=153$ cartes pour Noé.
- Petite inconnue : grande quantité moins écart.
- $304-78=226$ perles pour Zoé.

[IMAGE_1]

## III. Un écart inconnu
- Calculer la grande moins la petite, ou chercher le complément.
- $238-196=42$ élèves d’écart.
- « Autant que » : les quantités sont égales, leur écart est nul.
- $125-125=0$ ; chaque collection peut pourtant contenir des objets.

## IV. Vérifier et faire varier
- Petite quantité plus écart doit redonner la grande.
- $226+78=304$ vérifie la collection de Zoé.
- Si la petite augmente de cinq et reste inférieure à la grande fixe, l’écart diminue de cinq.
- Si les deux augmentent de la même quantité, l’écart reste inchangé.
- Répondre avec l’unité et le rôle demandé : collection ou écart.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Choisir l’opération avec le seul mot « plus » ou « moins » : repérer l’inconnue.
2. Confondre l’écart et le total d’une collection : nommer les trois rôles.
3. Additionner les collections pour chercher l’écart : calculer leur différence.
4. Croire qu’un écart nul signifie deux collections vides : il signifie seulement leur égalité.
5. Modifier les deux collections alors qu’une seule change : garder la quantité annoncée fixe.
:::''')
source=(B/'source_en_ligne/exercices.txt').read_text(encoding='utf-8')
OLD={ident:(title,diff,body) for title,ident,diff,body in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
tree=ast.parse((D.parent/'378_multiplier-et-former-des-paires/378_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ['original','section']:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<blocs>','exec'))
CASES={5083:(125,153,28,'large','Lina','Noé','cartes'),5084:(196,238,42,'gap','École de 196','École de 238','élèves'),5085:(175,221,46,'large','Bac bleu','Bac rouge','cubes'),5086:(226,304,78,'small','Zoé','Mila','perles'),5087:(95,140,45,'gap','Ficelle de 95','Ficelle de 140','cm'),5088:(125,125,0,'gap','Lina','Sami','cartes'),5089:(38,50,12,'large','Premier jeu','Autre jeu','euros'),5090:(54,63,9,'small','Noé','Lina','billes'),5091:(185,240,55,'gap','B','A','cartes'),'nouveau-1':(86,103,17,'gap','Équipe A','Équipe B','bouchons')}
CALCULS={
5083:r'Je décompose vingt-huit : $125+20=145$, puis $145+8=153$.',
5084:r'Je cherche le complément : $196+4=200$, puis $200+38=238$. L’écart vaut $4+38=42$.',
5085:r'Je décompose quarante-six : $175+40=215$, puis $215+6=221$.',
5086:r'Je retire soixante-dix puis huit : $304-70=234$, puis $234-8=226$.',
5087:r'Je complète quatre-vingt-quinze : $95+5=100$, puis $100+40=140$. Je réunis $5+40=45$.',
5088:r'Les deux quantités sont identiques. Le calcul $125-125=0$ montre qu’aucune ne dépasse l’autre.',
5089:r'Je sépare douze en dix et deux : $38+10=48$, puis $48+2=50$.',
5090:r'Je retire neuf en retirant dix puis en remettant un : $63-10=53$, puis $53+1=54$.',
5091:r'Je complète cent quatre-vingt-cinq : $185+15=200$, puis $200+40=240$. L’écart est $15+40=55$.',
'nouveau-1':r'Je complète quatre-vingt-six : $86+14=100$, puis $100+3=103$. L’écart est $14+3=17$.'}
blocks=[]
for ident,(small,large,gap,unknown,little,big,unit) in CASES.items():
 if ident=='nouveau-1':
  title='Synthèse - Comparer les collectes';diff='hard'
  context='L’équipe A collecte 86 bouchons et l’équipe B en collecte 103. Quel est l’écart entre les deux collectes ?'
  qs=['Quelle équipe a la plus grande quantité ?','Écris le calcul qui permet de trouver l’écart.','Calcule et réponds.','Vérifie la comparaison.','L’équipe A collecte cinq bouchons de plus ; l’équipe B conserve ses 103 bouchons. Quel devient l’écart ?']
  answers=['L’équipe B.',r'$103-86$.','17 bouchons.',r'$86+17=103$.','12 bouchons.']
 else:
  title,diff,qs,answers=original(ident)
  body=OLD[str(ident)][2].split('Énoncé:')[1].split('Étapes:')[0]
  context=re.split(r'^1\. ',body,flags=re.M)[0].replace('<!-- optitab:1 -->','').replace('[IMAGE_1]','').strip()
  if ident==5091:title=title.replace('Problème','Synthèse',1)
  if ident in [5089,5090]:diff='medium'
 result={'large':large,'small':small,'gap':gap}[unknown]
 calc=(f'{small}+{gap}' if unknown=='large' else f'{large}-{gap}' if unknown=='small' else f'{large}-{small}')
 possessifs={5084:('de l’école de 196 élèves','de l’école de 238 élèves'),5085:('du bac bleu','du bac rouge'),5087:('de la ficelle de 95 cm','de la ficelle de 140 cm'),5089:('du premier jeu','de l’autre jeu'),'nouveau-1':('de l’équipe A','de l’équipe B')}
 pl,pb=possessifs.get(ident,('de '+little,'de '+big))
 roles=(f'La quantité {pb} est la plus grande et celle {pl} la plus petite. L’écart mesure uniquement ce que la grande possède en plus. Je garde ces rôles même si la phrase est rédigée avec « de moins que » plutôt qu’avec « de plus que ».' if gap else 'Lina et Sami possèdent chacun cent vingt-cinq cartes. Les nombres sont identiques : aucune collection ne dépasse l’autre. On ne doit donc pas désigner artificiellement une personne comme possédant davantage ; les deux quantités sont égales.')
 method=(f'Je connais la petite quantité {small} et l’écart {gap}. La grande quantité contient une partie égale à la petite puis les {gap} {unit} supplémentaires. Pour la retrouver, je dois réunir ces deux morceaux.' if unknown=='large' else f'Je connais la grande quantité {large} et son écart {gap} avec la petite. La partie supplémentaire est déjà comprise dans la grande : pour retrouver la petite, je retire cette partie au lieu de l’ajouter encore.' if unknown=='small' else f'Les deux quantités {small} et {large} sont connues. On cherche seulement la différence entre elles, pas leur réunion. Je pars de la grande et je retire la quantité commune correspondant à la petite ; le reste représente l’écart.')
 if ident==5090:method+=' La proposition de soixante-douze billes contredirait la phrase : Noé doit en avoir moins que Lina, qui en a soixante-trois.'
 if ident==5091:
  choice='Écrire une question d’écart';answerreason='Une question possible est : « Combien A possède-t-il de cartes de plus que B ? » Elle cherche la différence entre les collections et conduit bien à deux cent quarante moins cent quatre-vingt-cinq. Une question sur leur total demanderait une autre opération.'
 else:
  choice='Choisir le calcul';answerreason=f'J’écris ${calc}$. Cette opération cherche la '+('grande quantité' if unknown=='large' else 'petite quantité' if unknown=='small' else 'différence entre les quantités')+f'. Les nombres sont utilisés selon leur rôle et comptent des {unit}. La question suivante demandera d’effectuer ce calcul, après avoir vérifié le choix de l’opération.'
 details=[
 ('Identifier la comparaison','Lire la relation complète et nommer la grande quantité, la petite et l’écart.',roles,('Le schéma représente deux barres alignées au même début. La grande dépasse la petite d’une longueur représentant l’écart. Je peux relire la phrase dans l’autre sens : la petite possède cet écart de moins que la grande ; les rôles ne changent pas.' if gap else 'Les deux barres alignées ont la même longueur. Elles représentent deux collections de même taille et ne montrent aucun dépassement. On peut annoncer leur égalité avant même de calculer l’écart ; le calcul devra confirmer cette absence de différence.'),'Décider avec le premier nombre rencontré ou avec un seul mot peut inverser les rôles. Lire qui possède davantage et de combien, puis garder ces rôles pendant tout le calcul.'),
 (choice,'Utiliser la relation : petite quantité plus écart donne grande quantité.',method,answerreason,'Confondre une collection et l’écart conduit à une opération qui ne répond pas à la question. Le point d’interrogation doit porter sur le rôle demandé : petite quantité, grande quantité ou différence.'),
 ('Calculer et répondre','Calculer avec une décomposition ou un complément, puis annoncer le rôle du résultat.',CALCULS[ident]+' Chaque étape conserve les données de la comparaison ; les quantités doivent être exprimées dans la même unité pour que le calcul ait un sens.',f'Le calcul complet donne ${calc}={result}$. Le résultat s’exprime en '+('centimètres' if unit=='cm' else unit)+' et représente '+('la grande quantité cherchée.' if unknown=='large' else 'la petite quantité cherchée.' if unknown=='small' else 'l’écart entre les deux quantités.')+' Je relis la question pour ne pas annoncer le total lorsque l’on demande la différence, ou l’inverse.','Un calcul juste accompagné du mauvais rôle donne une réponse incorrecte. Nommer la quantité ou l’écart dans la phrase finale, et conserver l’unité des quantités comparées.'),
 ('Vérifier la relation','Ajouter l’écart à la petite quantité pour retrouver la grande.',f'La petite quantité vaut {small}, la grande {large} et l’écart {gap}. Pour vérifier, je pars de la petite et j’ajoute seulement la partie supplémentaire. Ce contrôle doit reconstituer exactement la grande quantité de l’histoire.',f'Je vérifie ${small}+{gap}={large}$. Le résultat correspond bien à la grande quantité. '+('L’écart est nul : ajouter zéro conserve la quantité initiale, ce qui confirme l’égalité des deux collections.' if gap==0 else 'La grande possède bien l’écart annoncé de plus que la petite ; en sens inverse, la petite possède cet écart de moins.'),'Vérifier avec la somme des deux collections contrôlerait leur réunion et non leur comparaison. Le contrôle doit réunir la petite quantité et l’écart, puis retrouver la grande.'),
 ('Faire évoluer l’écart','Garder la collection annoncée fixe et recalculer la différence.',('Au départ les deux collections sont égales. Lina reçoit cinq cartes tandis que Sami garde cent vingt-cinq cartes. Lina devient donc celle qui possède la plus grande quantité ; il ne faut plus conserver artificiellement les mêmes rôles qu’avant.' if gap==0 else f'La petite quantité passe de {small} à {small+5}. La grande reste fixée à {large}. La petite se rapproche donc de la grande : l’écart doit diminuer de cinq. Le nouveau petit nombre reste inférieur au grand dans cette situation.'),(r'La nouvelle collection de Lina vaut $125+5=130$. Le nouvel écart est $130-125=5$. Il vaut cinq cartes : l’ajout à une seule collection a rompu l’égalité de départ.' if gap==0 else f'Je calcule ${small}+5={small+5}$, puis ${large}-{small+5}={gap-5}$. Le nouvel écart est {gap-5} {unit}. Le contrôle ${gap}-5={gap-5}$ retrouve la même différence en utilisant la variation de l’écart.'),'Ajouter cinq aux deux collections modifierait la situation et conserverait leur écart. Ici, une seule change ; il faut respecter la collection fixe pour calculer la nouvelle différence.')]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{context}\n\n[IMAGE_1]\n\n'
 t+='\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(data,ans) in enumerate(zip(details,answers),1):
  head,met,one,two,error=data
  if j==3:two+='\n\n[IMAGE_2]'
  t+=section(j,head,met,one,two,ans,error)
 t+='\n::: retenir\n- Nommer la petite quantité, la grande et leur écart.\n- La petite plus l’écart redonne la grande.\n- Pour une variation, garder la quantité annoncée fixe et vérifier le sens du changement.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(answers,1))
 blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks))
print('384 rédigé',len((D/'cours_385.txt').read_text(encoding='utf-8')))
