from pathlib import Path
import ast,re
D=Path(__file__).resolve().parent
def write(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf-8')
write('cours_401.txt',(D/'400_cours.txt').read_text(encoding='utf-8'))
write('fiche_339.txt','''Titre: Résumé : Enquêter et construire un graphique

<!-- optitab:1 -->
::: objectifs
- Organiser une enquête et construire des barres qui respectent les réponses.
:::

## I. Préparer et recueillir
- Une question claire, deux à cinq catégories distinctes.
- Un groupe défini de moins de cent personnes ; un petit groupe suffit pour apprendre.
- Une seule réponse par personne ; clarifier un double choix avant de le noter.
- Une marque sur la bonne ligne et un pointage pour éviter les doublons.

## II. Compter et ranger
- L’effectif est le nombre de personnes pour un choix.
- Une ligne par catégorie ; placer chaque nombre en face du bon nom.
- Additionner les effectifs et retrouver le nombre de réponses valides.
- Conserver une catégorie sans réponse et écrire zéro, pas une case vide.

## III. Construire les barres
- Un titre, les noms des choix et un axe indiquant le nombre de personnes.
- Des graduations de un en un ; une graduation représente une personne.
- Même niveau zéro, même échelle et même largeur pour toutes les barres.
- Monter chaque barre jusqu’à l’effectif indiqué par sa ligne.

[IMAGE_1]

## IV. Vérifier et expliquer
- Comparer relevé, tableau et barres pour chaque catégorie, puis pour le total.
- Le plus fréquent a le plus grand effectif ; signaler toutes les égalités.
- Pour un écart : retirer le plus petit effectif du plus grand.
- Une nouvelle réponse change une catégorie et le total ; refaire les comparaisons.
- Parler du groupe interrogé, sans généraliser à des personnes non interrogées.

## V. Les pièges à éviter
::: attention Les 5 erreurs classiques
1. Compter deux choix d’une même personne : demander une seule réponse valide.
2. Décaler les nombres du tableau : relire chaque nom avec son effectif.
3. Commencer une barre au-dessus de zéro : garder une base commune.
4. Valider avec le seul total : vérifier aussi chaque catégorie.
5. Annoncer un seul gagnant en cas d’égalité : citer tous les choix au plus grand effectif.
:::''')
tree=ast.parse((D.parent/'387_decouvrir-les-fractions/387_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name=='section':exec(compile(ast.Module(body=[node],type_ignores=[]),'<section>','exec'))
source=(D/'400_sauvegarde_avant_refonte_20261123/source_en_ligne/exercices.txt').read_text(encoding='utf-8')
old={i:(t,d,b) for t,i,d,b in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
def table(names,vals,head='Effectif'):return '| Choix | '+head+' |\n|---|---|\n'+'\n'.join(f'| {n} | {v} |' for n,v in zip(names,vals))
A=['Lecture','Dessin','Ballon'];V=[4,3,5];FR=['Pomme','Poire','Banane'];FV=[6,4,3]
TA=table(A,V);TF=table(FR,FV)
PERSONAL='Un relevé personnel de 6 à 12 marques, une par personne. Exemple fourni :\n\n'+table(A,['I I I I','I I I','I I I I I'],'Marques')
BASEA=[TA,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','2 réponses.']
BASEF=[TF,'13 personnes.','Barres de hauteurs 6, 4, 3, dans l’ordre des choix.','Pomme : 6 réponses.','3 réponses.']
ANS={}
for ident in ['5228','5229','5227','5230','5231','5232']:ANS[ident]=BASEA.copy()
for ident in ['5235','5234','5233']:ANS[ident]=BASEF.copy()
ANS['5227'][0]=PERSONAL
ANS['5230'][0]='Ballon : 5 réponses.';ANS['5230'][3]='Non : Dessin a 3 réponses et Lecture 4.'
ANS['5231'][4]='Non : il doit y avoir 12 cases coloriées, il manque 1 case.'
ANS['5232'][0]='Lui demander de choisir une seule activité ; compter ensuite une seule réponse.';ANS['5232'][4]='Lecture : 5 ; Dessin : 3 ; Ballon : 5 ; total : 13.'
ANS['5235'][0]='La hauteur 6 représente les 6 personnes qui ont choisi Pomme.'
ANS['5234'][4]='Pomme : 6 ; Poire : 4 ; Banane : 3 ; total : 13.'
ANS['5233'][0]='Quel fruit préfères-tu : pomme, poire ou banane ?'
ANS['nouveau-1']=['À pied : 4 ; Vélo : 0 ; Bus : 4.','8 élèves.','Barres de hauteurs 4, 0, 4, dans l’ordre des choix.','À pied et Bus : 4 réponses chacun.','Aucun des huit élèves interrogés n’a choisi Vélo.']

def standard(names,vals):
 total=sum(vals);lo=min(vals);hi=max(vals);winner=names[vals.index(hi)];small=names[vals.index(lo)];listing=' ; '.join(f'{n} : {v}' for n,v in zip(names,vals));calc='+'.join(map(str,vals))
 return [
 ['Compléter les effectifs','Regrouper les réponses de même catégorie et compter une seule fois chaque marque.',f'On reprend le relevé dans l’ordre et on pointe chaque réponse dès qu’elle est classée. Les trois catégories donnent {listing}. Aucun choix ne reçoit une marque provenant d’une autre ligne.',f'On reporte ces nombres en face des noms correspondants dans le tableau. Chaque ligne associe un choix à son effectif ; le contrôle du total viendra ensuite, mais il faut déjà vérifier cette association pour chaque catégorie.','Compter seulement les lignes donnerait le nombre de choix, pas celui des personnes. Compter les marques de chaque catégorie et écrire le nombre en face du bon nom.'],
 ['Retrouver le nombre de personnes','Additionner les effectifs car chaque personne fournit une seule réponse valide.',f'Les effectifs retenus sont {listing}. Ils regroupent des personnes différentes puisque la règle du recueil autorise un seul choix pour chaque personne du groupe étudié.',f'On calcule ${calc}={total}$. Le résultat doit être le nombre de réponses du relevé. On peut vérifier en pointant les réponses une par une ; on ne confond pas ce total avec le nombre de catégories.',f'Garder seulement le plus grand effectif {hi} ne compte que les personnes d’un choix. Ajouter toutes les catégories pour retrouver le groupe entier.'],
 ['Construire les barres','Utiliser un zéro commun et une graduation d’une personne pour chaque catégorie.',f'On trace un axe vertical gradué de un en un et on écrit les noms dans l’ordre : {", ".join(names)}. Les barres gardent la même largeur et commencent toutes au niveau zéro pour rendre les hauteurs comparables.',f'On monte les barres jusqu’aux effectifs {", ".join(map(str,vals))}. On relit chaque sommet sur l’axe, puis on contrôle le total de {total} cases représentées avec une personne par case. Titre et unité rappellent ce que l’on compte.','Commencer une barre une case au-dessus des autres peut faire croire à une réponse supplémentaire. Compter depuis le même niveau zéro et vérifier les noms avec leurs hauteurs.'],
 ['Annoncer le choix le plus fréquent','Comparer tous les effectifs et donner le nom avec le nombre de réponses.',f'On lit {listing}. Le nombre le plus grand est {hi}, associé au choix {winner}. Avec la même échelle et le même zéro, sa barre atteint le niveau le plus haut parmi les trois catégories.',f'On annonce donc {winner} avec {hi} réponses dans ce groupe. Cette conclusion décrit les personnes interrogées ; elle ne signifie pas que toutes les personnes ont fait ce choix ni que d’autres groupes donneraient le même résultat.','Choisir la barre placée en premier ou le mot le plus long ne compare pas des quantités. Utiliser les effectifs et conserver le nom de la bonne catégorie.'],
 ['Calculer l’écart','Soustraire le plus petit effectif du plus grand pour comparer les extrêmes.',f'Le choix le plus fréquent est {winner} avec {hi} réponses. Le moins fréquent est {small} avec {lo} réponses. On relève ces deux nombres avant de calculer, sans prendre la catégorie intermédiaire à leur place.',f'On calcule ${hi}-{lo}={hi-lo}$. L’écart mesure un nombre de réponses : on peut retrouver le grand effectif en ajoutant cet écart au petit. On ne mesure pas l’image en centimètres pour donner la différence.','Additionner les deux effectifs donnerait le total de ces deux groupes, pas leur écart. Chercher combien il faut ajouter au petit nombre pour atteindre le grand.']]

SPECIAL={
('5227',0):['Recueillir des réponses personnelles','Préparer trois lignes et noter une seule marque par personne interrogée.','Tu poses la même question à six à douze personnes et tu leur demandes de choisir une seule activité. Tu pointes chaque participation pour éviter les doublons et tu classes la réponse sur la ligne de Lecture, Dessin ou Ballon.','Ton propre relevé dépend de ces personnes. Le tableau du résultat montre seulement l’exemple fourni, avec quatre marques Lecture, trois Dessin et cinq Ballon ; pour les questions suivantes, la consigne demande cet exemple commun.','Copier les douze marques de l’exemple ne réalise pas une nouvelle enquête. Distinguer le recueil personnel de la liste imposée pour les autres questions.'],
('5230',3):['Comparer Dessin et Lecture','Lire les deux effectifs avant de décider d’une égalité.','Le relevé donne trois réponses Dessin et quatre réponses Lecture. Les noms différents ne prouvent pas à eux seuls des quantités différentes : ce sont bien les nombres trois et quatre qu’il faut comparer.','Trois est inférieur à quatre. Dessin a donc une réponse de moins que Lecture et les deux catégories ne sont pas à égalité ; on peut le vérifier avec des barres partant du même zéro.','Répondre autant parce que les barres paraissent proches ignore la graduation. Une égalité exige exactement le même effectif, pas une hauteur approximativement semblable.'],
('5231',4):['Contrôler le total du dessin','Comparer le nombre de cases coloriées au nombre de réponses valides.','Le relevé et le tableau comptent quatre réponses Lecture, trois Dessin et cinq Ballon. Leur total vaut douze personnes. Avec une personne par case, un graphique correct doit représenter ces douze réponses.','Le graphique annoncé a seulement onze cases. On calcule $12-11=1$ : il manque une case au total. Pour savoir quelle barre corriger, on doit ensuite comparer chacune aux hauteurs quatre, trois et cinq du tableau.','Ajouter au hasard une case pour retrouver douze peut laisser les catégories fausses. Le total révèle le manque, mais le contrôle ligne par ligne indique la correction exacte.'],
('5232',0):['Clarifier le double choix','Appliquer la même règle d’une seule réponse à la nouvelle personne.','La treizième personne annonce d’abord Lecture et Dessin. La réponse n’est pas encore dans le relevé ; on ne doit donc modifier aucune des douze réponses déjà validées tant que son choix unique n’est pas connu.','On lui demande de retenir une seule des activités proposées. Quand elle l’a fait, on ajoutera une seule marque sur la ligne correspondante et le nombre de personnes représentées augmentera d’une unité.','Ajouter une marque à Lecture et une autre à Dessin compterait deux réponses pour une seule personne. Clarifier le choix avant tout ajout au relevé.'],
('5232',4):['Ajouter la treizième réponse','Modifier seulement Lecture après son choix final.','Les douze premières réponses donnent Lecture quatre, Dessin trois et Ballon cinq. La nouvelle personne choisit Lecture : cet effectif devient $4+1=5$. Les deux autres catégories ne changent pas, car aucune nouvelle réponse ne les concerne.','On obtient cinq, trois et cinq, puis $5+3+5=13$ réponses. Le corrigé montre le graphique mis à jour, distinct de celui des douze premières personnes : Lecture et Ballon sont maintenant à égalité.','Conserver le total douze après une nouvelle réponse oublie une personne. Inversement, ajouter aussi un Dessin réintroduit son double choix qui n’était pas valide.'],
('5235',0):['Interpréter la barre Pomme','Relier sa hauteur à l’effectif et à la question sur les préférences.','La ligne Pomme contient six marques, une par personne ayant choisi ce fruit. La graduation est d’une personne : la barre correspondante doit donc monter de zéro jusqu’à six, sans changer l’unité en cours de lecture.','La hauteur six représente six personnes qui ont choisi Pomme. Elle ne représente pas six fruits mangés ou six jours : le sens du nombre vient de la question posée aux treize personnes dans cette enquête.','Dire six pommes confond la catégorie de réponse et ce que l’axe compte. Ici, on dénombre des personnes ayant donné une préférence, pas une quantité de fruits.'],
('5234',4):['Comparer tableau et graphique','Contrôler la même catégorie sur les deux supports puis le total.','Le tableau doit donner Pomme six, Poire quatre et Banane trois. On cherche sous chaque barre le même nom et on lit son sommet sur l’axe gradué de un en un pour vérifier que les hauteurs sont respectées.','Les trois barres doivent atteindre six, quatre et trois ; leur total vaut $6+4+3=13$. Ce contrôle ne se réduit pas à la somme : échanger Pomme et Banane laisserait treize cases tout en faussant les deux catégories.','Valider avec le seul total peut masquer deux barres échangées. Comparer chaque nom et chaque effectif, puis seulement confirmer le nombre global de réponses.'],
('5233',0):['Préparer la nouvelle question','Choisir un sujet et deux à cinq catégories distinctes avec un seul choix autorisé.','On peut reprendre l’exemple des fruits : Pomme, Poire et Banane sont trois choix différents. La question doit permettre à chaque personne de comprendre ce qu’elle choisit et d’annoncer une seule préférence parmi les possibilités.','Quel fruit préfères-tu : pomme, poire ou banane ? est une proposition possible. Un autre sujet est accepté s’il respecte les mêmes règles ; les questions suivantes utilisent toutefois les treize réponses de l’exemple fourni.','Écrire seulement quel fruit sans annoncer les possibilités ne fixe pas les catégories du recueil. Formuler la question et les choix avant de commencer l’enquête.']}
NEW=[
['Ranger les trois effectifs','Associer chaque nombre à son moyen de transport.','Le relevé donne quatre élèves à pied, aucun à vélo et quatre en bus. Aucun signifie que l’effectif Vélo vaut zéro ; la catégorie reste présente parce qu’elle faisait partie des choix proposés.','Le tableau comporte donc quatre, zéro et quatre dans l’ordre À pied, Vélo, Bus. La case zéro indique une réponse connue, tandis qu’une case laissée vide pourrait simplement attendre son comptage.','Supprimer Vélo parce que personne ne l’a choisi retire une information du résultat. Conserver son nom et écrire zéro pour montrer que le recueil est terminé.'],
['Retrouver les huit élèves','Additionner tous les effectifs, y compris celui qui vaut zéro.','Les catégories contiennent quatre élèves à pied, zéro à vélo et quatre en bus. Chaque élève figure dans un seul groupe selon la règle du choix unique ; on peut réunir les trois effectifs sans doublon.','On calcule $4+0+4=8$. Zéro ne rajoute aucun élève mais garde la trace de la catégorie sans réponse ; le total retrouve bien les huit personnes annoncées dans l’énoncé.','Compter trois élèves parce qu’il existe trois catégories confond noms de réponses et effectifs. Ajouter les nombres d’élèves de toutes les lignes du tableau.'],
['Construire une hauteur nulle','Garder le même zéro et une personne par graduation.','On inscrit À pied, Vélo et Bus sous les trois emplacements. Les barres À pied et Bus montent jusqu’à quatre. Pour Vélo, la hauteur vaut zéro : aucune case ne doit être coloriée au-dessus de la base.','Le graphique présente les hauteurs quatre, zéro et quatre. Le nom Vélo reste sous son emplacement et le zéro précise l’absence de réponse ; les deux autres barres ont la même hauteur dans une échelle commune.','Colorier une case pour montrer la catégorie Vélo inventerait un élève. Le nom suffit à montrer le choix proposé ; la hauteur doit rester nulle.'],
['Annoncer les deux premiers choix','Comparer les effectifs sans départager arbitrairement une égalité.','Les deux nombres quatre sont les plus grands effectifs et ils sont identiques. Ils correspondent à À pied et à Bus ; Vélo a reçu zéro réponse et ne fait pas partie de cette égalité au plus haut niveau.','À pied et Bus sont tous les deux les choix les plus fréquents, avec quatre réponses chacun. Le graphique montre deux sommets au même niveau ; la place des catégories sur le dessin ne permet pas de choisir un seul gagnant.','Annoncer seulement À pied parce que sa barre est à gauche oublie Bus. En cas de même plus grand effectif, citer toutes les catégories à égalité.'],
['Expliquer le zéro sans généraliser','Relier l’absence de barre au groupe effectivement interrogé.','La ligne Vélo porte zéro et sa hauteur de barre est nulle. Cela signifie qu’aucun des huit élèves de ce relevé n’a choisi ce moyen de transport ; cela ne dit rien sur une autre classe ou une autre journée.','On conclut seulement qu’aucun des huit élèves interrogés n’a choisi Vélo. Le contrôle du total huit montre que les réponses sont complètes : zéro n’est pas ici la marque d’un comptage resté à faire.','Dire que personne ne vient jamais à vélo généralise au-delà des données. Limiter la phrase aux huit élèves et à l’enquête décrite.']]
ids=['5228','5229','5227','5230','5231','5232','5235','5234','5233','nouveau-1'];blocks=[]
for k,ident in enumerate(ids,1):
 if ident=='nouveau-1':
  title='Synthèse - Zéro réponse et égalité';diff='hard';context='Huit élèves répondent à la question : « Parmi à pied, vélo et bus, comment es-tu venu à l’école ce matin ? » Une seule réponse est retenue par élève. Quatre répondent À pied, aucun Vélo et quatre Bus.'
  qs=['Écris les effectifs des trois catégories.','Combien d’élèves ont répondu ?','Construis les barres avec une graduation par élève.','Quels choix sont les plus fréquents ?','Que signifie le zéro pour Vélo dans cette enquête ?'];details=NEW
 else:
  title,diff,body=old[ident];en=body.split('Énoncé:')[1].split('Étapes:')[0];context=re.split(r'^1\. ',en,flags=re.M)[0];context=re.sub(r'\[IMAGE_\d+\]|<!-- optitab:1 -->','',context).strip();qs=re.findall(r'^\d+\. (.*)',en,re.M)
  if k in [7,8]:diff='medium'
  if k==9:title=title.replace('Problème','Synthèse',1)
  details=standard(A,V) if k<=6 else standard(FR,FV)
  for j in range(5):
   if (ident,j) in SPECIAL:details[j]=SPECIAL[ident,j]
  if ident=='5232':context+=' Les questions 2 à 4 utilisent seulement les douze réponses validées initiales. La mise à jour est demandée à la question 5.'
  if ident=='5227':context+=' La figure propose les lignes à préparer ; tes marques personnelles peuvent différer de celles de l’exemple.'
 answers=ANS[ident];t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{context}\n\n[IMAGE_1]\n\n'+'\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(detail,ans) in enumerate(zip(details,answers),1):t+=section(j,*detail[:4],ans,detail[4],image=j==(5 if k==6 else 3))
 t+='\n::: retenir\n- Compter une seule réponse valide par personne et la placer dans la bonne catégorie.\n- Reporter les mêmes effectifs dans le tableau et les barres, avec une graduation par personne.\n- Vérifier chaque catégorie et le total ; annoncer les égalités sans généraliser au-delà du groupe.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {ans}' for j,ans in enumerate(answers,1));blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks).replace('Observer le tout','Relever et classer').replace('Expliquer et vérifier','Compter et contrôler'))
print('Cours',len((D/'cours_401.txt').read_text(encoding='utf-8')),'caractères ; dix exercices rédigés.')
