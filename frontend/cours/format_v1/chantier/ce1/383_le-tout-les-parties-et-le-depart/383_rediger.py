from pathlib import Path
import ast,json,re
D=Path(__file__).resolve().parent
B=D/'383_sauvegarde_avant_refonte_20261122'
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_384.txt',(D/'383_cours.txt').read_text(encoding='utf-8'))
write('fiche_322.txt',r'''Titre: Résumé : Le tout, les parties et le départ

<!-- optitab:1 -->
::: objectifs
- Repérer l’inconnue, choisir le calcul et vérifier l’histoire.
:::

## I. Le tout et les parties
- Nommer ce que compte chaque nombre.
- Le tout réunit les parties, sans doublon et sans objet oublié.
- Pour le tout, additionner les deux parties connues.
- Pour une partie, soustraire au tout l’autre partie.

[IMAGE_1]

## II. Avant un retrait
- Le départ comprenait le reste et les objets retirés.
- 57 images données, 186 restantes : $186+57=243$ au départ.
- Contrôle : $243-57=186$.

## III. Avant un ajout
- Les objets reçus sont déjà compris dans le total final.
- 48 cartes reçues, 302 maintenant : $302-48=254$ au départ.
- Contrôle : $254+48=302$.

## IV. Vérifier et répondre
- Prévoir si le résultat est plus petit ou plus grand que la donnée de référence.
- Réunir les parties ou rejouer le changement avec le départ calculé.
- Répondre avec le nom des objets : cartes au départ, places libres, fruits cueillis.
- Si le départ reste le même, donner moins laisse davantage d’objets.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Ajouter un tout et une partie déjà comprise dedans : on la compterait deux fois.
2. Décider avec un seul mot comme « donne » : chercher d’abord l’inconnue.
3. Soustraire après un don alors que l’on cherche le départ : remettre les objets donnés.
4. Ajouter encore les objets reçus au total final : ils y sont déjà comptés.
5. Confondre places libres et places manquantes : expliquer ce que mesure la différence.
:::''')
source=(B/'source_en_ligne/exercices.txt').read_text(encoding='utf-8')
OLD={ident:(title,diff,body) for title,ident,diff,body in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
tree=ast.parse((D.parent/'378_multiplier-et-former-des-paires/378_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ['original','section']:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<blocs>','exec'))
# mode, quantité entière, partie connue, quantité cherchée, nom de la réponse.
DATA={5074:('part',360,145,215,'perles bleues'),5075:('total',412,238,412,'cubes en tout'),5076:('part',500,367,133,'places libres'),5077:('beforeloss',243,57,243,'images au départ'),5078:('beforegain',302,48,254,'cartes au départ'),5079:('part',125,89,36,'fruits cueillis'),5081:('beforeloss',510,126,510,'feuilles au départ'),'nouveau-1':('beforegain',340,35,305,'livres au départ')}
TAIL={
5074:('Les dix perles retirées appartiennent à la partie bleue, pas à la partie verte. On part donc des deux cent quinze perles bleues trouvées et on diminue cette partie de dix.',r'Je calcule $215-10=205$. Il reste deux cent cinq perles bleues. Les cent quarante-cinq perles vertes ne sont pas modifiées ; les dix perles retirées ne doivent pas être prises dans les deux couleurs.'),
5075:('Le premier bac reçoit huit cubes supplémentaires et le second conserve cent soixante-quatorze cubes. Le total initial quatre cent douze doit donc augmenter de huit, sans compter une deuxième fois le second bac.',r'Je calcule $412+8=420$. Le premier bac contient maintenant $238+8=246$ cubes et le contrôle $246+174=420$ redonne le même total. Il y a donc quatre cent vingt cubes.'),
5076:('Chaque nouvelle photo occupe une place qui était libre. Les vingt photos supplémentaires retirent donc vingt aux cent trente-trois places libres ; la capacité totale de l’album reste cinq cents.',r'Je calcule $133-20=113$. Il reste cent treize places libres. Les places occupées deviennent $367+20=387$ et le contrôle $387+113=500$ retrouve la capacité totale de l’album.'),
5077:('Le départ reste deux cent quarante-trois images. Seule la quantité donnée change : cinquante au lieu de cinquante-sept. Donner sept images de moins doit laisser sept images de plus qu’auparavant.',r'Je calcule $243-50=193$. Il resterait cent quatre-vingt-treize images. Le contrôle de variation $186+7=193$ confirme le résultat : le don plus petit laisse davantage d’images pour un même départ.'),
5078:('Le départ reste deux cent cinquante-quatre cartes. On reçoit cinquante cartes au lieu de quarante-huit, soit deux cartes de plus. Le nouveau total doit donc dépasser trois cent deux de deux cartes.',r'Je calcule $254+50=304$. On aurait trois cent quatre cartes. Le contrôle $302+2=304$ confirme le résultat : le départ est inchangé, seule la réception augmente de deux.'),
5079:('Après la première cueillette, quatre-vingt-neuf fruits restent dans l’arbre. Les dix nouveaux fruits sont cueillis parmi ceux-ci ; on ne repart pas du total initial de cent vingt-cinq.',r'Je calcule $89-10=79$. Il reste soixante-dix-neuf fruits. Le nombre total cueilli devient $36+10=46$ et le contrôle $46+79=125$ retrouve tous les fruits du départ.'),
5081:('Le départ reconstitué vaut cinq cent dix feuilles. Une perte de cent feuilles remplace la perte initiale de cent vingt-six : on ne doit pas soustraire les deux pertes l’une après l’autre.',r'Je calcule $510-100=410$. Il resterait quatre cent dix feuilles. La perte est plus petite de vingt-six ; le contrôle $384+26=410$ confirme que le reste augmente bien de vingt-six.'),
'nouveau-1':('La bibliothèque possédait trois cent cinq livres au départ. Elle en reçoit maintenant quarante au lieu de trente-cinq. Le départ reste fixé et le nouvel ajout dépasse le précédent de cinq livres.',r'Je calcule $305+40=345$. La bibliothèque aurait trois cent quarante-cinq livres. Le contrôle $340+5=345$ confirme que cinq livres reçus de plus font augmenter le total de cinq.')}
blocks=[]
CALCULS={
5074:r'Je retire les trois parties de cent quarante-cinq : $360-100=260$, puis $260-40=220$, puis $220-5=215$.',
5075:r'Je décompose cent soixante-quatorze : $238+100=338$, puis $338+70=408$, puis $408+4=412$.',
5076:r'Je complète jusqu’à cinq cents : $367+33=400$, puis $400+100=500$. Le complément est $33+100=133$.',
5077:r'Je remets cinquante puis sept images : $186+50=236$, puis $236+7=243$.',
5078:r'Je retire quarante puis huit cartes : $302-40=262$, puis $262-8=254$.',
5079:r'Je cherche le complément de quatre-vingt-neuf à cent vingt-cinq : $89+11=100$, puis $100+25=125$. Je réunis $11+25=36$.',
5081:r'Je remets cent, vingt puis six feuilles : $384+100=484$, puis $484+20=504$, puis $504+6=510$.',
'nouveau-1':r'Je retire trente puis cinq livres : $340-30=310$, puis $310-5=305$.'}
for ident in [5074,5075,5076,5077,5078,5079,5080,5081,5082,'nouveau-1']:
 if ident=='nouveau-1':
  title='Synthèse - Avant la livraison de livres';diff='hard'
  context='Une bibliothèque reçoit 35 livres et en possède maintenant 340. Combien en possédait-elle avant la livraison ?'
  qs=['Que cherche-t-on ? La quantité cherchée sera-t-elle plus petite ou plus grande que 340 ?','Écris le calcul qui permet de répondre.','Effectue le calcul et réponds à la question de l’histoire.','Vérifie ta réponse en rejouant la livraison.','Avec le même départ, combien y aurait-il de livres après une livraison de 40 livres ?']
  answers=['Le nombre de livres avant la livraison ; plus petite que 340.',r'$340-35$.','305 livres au départ.',r'La réponse est vérifiée : $305+35=340$.','345 livres.']
 else:
  title,diff,qs,answers=original(ident)
  body=OLD[str(ident)][2].split('Énoncé:')[1].split('Étapes:')[0]
  context=re.split(r'^1\. ',body,flags=re.M)[0].replace('<!-- optitab:1 -->','').replace('[IMAGE_1]','').strip()
  if ident==5082:title=title.replace('Problème','Synthèse',1)
  if ident in [5080,5081]:diff='medium'
 if ident in DATA:
  mode,total,known,result,unit=DATA[ident]
  if mode=='total':
   a,b=known,total-known;calc=f'{a}+{b}'
   interpretation=f'Les {a} cubes du premier bac et les {b} cubes du second sont deux collections distinctes. La quantité cherchée est leur réunion : les {unit}. Elle doit être plus grande que chacune des deux parties, puisque l’autre bac apporte des cubes supplémentaires.'
   reasoning=f'Je cherche le tout à partir de deux parties connues. Le schéma place {a} dans un morceau et {b} dans l’autre ; l’inconnue porte sur la barre entière. Je dois additionner les deux quantités, car aucun cube n’appartient aux deux bacs.'
   inverse=f'{total}-{b}={a}'
   control=f'En retirant les {b} cubes du deuxième bac au total calculé, je dois retrouver les {a} cubes du premier. Ce contrôle enlève une partie du tout pour retrouver l’autre, sans changer les données de l’histoire.'
  elif mode=='beforeloss':
   rest=total-known;calc=f'{rest}+{known}'
   interpretation=f'On cherche les {unit}, avant le retrait de {known}. Le nombre {rest} représente ce qui reste après le changement. Le départ contenait encore les objets retirés ; il doit donc être plus grand que le reste, puisqu’on remet une quantité positive.'
   reasoning=f'Le départ est le tout inconnu. Ses deux parties sont les {rest} objets restants et les {known} objets retirés. Pour reconstituer ce tout, je réunis les deux parties : je ne retire pas encore les objets à la quantité qui reste déjà après le retrait.'
   inverse=f'{total}-{known}={rest}'
   control=f'Je repars du départ calculé, {total}, puis je rejoue le retrait de {known}. Je dois retrouver exactement {rest}, qui est la quantité restante annoncée. C’est le sens initial de l’histoire, et non un nouveau retrait à partir du reste.'
  else:
   calc=f'{total}-{known}'
   interpretation=(f'On cherche les {unit}, avant l’ajout de {known}. Le total final {total} comprend déjà ces objets reçus. Le départ doit donc être plus petit que {total} : enlever l’ajout permet de retrouver les objets déjà présents avant.' if mode=='beforegain' else f'On cherche les {unit}. Le total {total} contient une partie connue de {known} et la partie cherchée. Cette partie inconnue doit être plus petite que {total}, puisque la partie connue contient déjà des objets du total.')
   reasoning=f'Le tout vaut {total} et la partie connue vaut {known}. La quantité inconnue est ce qui complète cette partie pour former tout le total. Je soustrais donc {known} à {total} ; les additionner compterait encore une partie déjà comprise dans le tout.'
   inverse=f'{result}+{known}={total}'
   control=(f'Je rejoue la réception : au départ calculé, {result}, j’ajoute les {known} objets reçus. Le total doit redevenir {total}, comme dans l’histoire. Ce contrôle conserve exactement le même ajout et la même arrivée.' if mode=='beforegain' else f'Je réunis la partie cherchée, {result}, et la partie connue, {known}. Le résultat doit être le tout {total}. Ce contrôle vérifie qu’aucune partie n’a été oubliée ni comptée deux fois.')
  details=[
  ('Repérer l’inconnue','Nommer les quantités connues et décider si l’on cherche un tout, une partie ou un départ.',interpretation,'Je place le point d’interrogation sur la quantité demandée. Avant de calculer, je vérifie le sens de la comparaison : une partie ne peut pas dépasser le tout ; le départ avant un retrait dépasse le reste, tandis que le départ avant un ajout est inférieur au total final.','Choisir un calcul avec un seul mot de l’histoire peut inverser la situation. Il faut d’abord repérer l’inconnue, puis la comparer à la quantité connue qui sert de référence.'),
  ('Choisir le calcul','Utiliser le lien entre les deux parties et leur réunion.',reasoning,f'J’écris le calcul ${calc}$. Il porte sur les quantités de l’histoire et cherche exactement les {unit}. L’écriture de l’opération suffit ici ; la question suivante demandera de l’effectuer. Je contrôle déjà que son sens correspond au schéma.','Réunir un tout et une partie déjà comprise dedans compterait certains objets deux fois. Repérer la place de l’inconnue sur le schéma permet de décider s’il faut réunir ou retirer une partie.'),
  ('Calculer et répondre','Effectuer l’opération choisie, puis donner le nom de la quantité obtenue.',f'Le calcul à effectuer est ${calc}$. Les deux nombres comptent le même type d’objets : je ne mélange pas des collections et leur nombre. '+CALCULS[ident],f'Je trouve ${calc}={result}$. Le résultat représente les {unit}. Je relis la question et j’indique cette unité dans la réponse ; le nombre obtenu respecte aussi la comparaison prévue avant le calcul.','Donner seulement un nombre ne précise pas ce que l’on compte. Une réponse doit distinguer le total, une partie et le départ ; relire la question après le calcul permet de choisir la bonne phrase.'),
  ('Vérifier l’histoire','Utiliser la relation inverse avec les mêmes quantités.',control,f'Le contrôle donne ${inverse}$. Je retrouve exactement la donnée annoncée, et non seulement un nombre proche. Cela vérifie le résultat et la relation choisie ; toutes les quantités restent celles de l’histoire de départ.','Vérifier avec une autre donnée ou refaire exactement la même erreur ne contrôle pas l’histoire. Rejouer le changement ou réunir les parties doit retrouver une quantité connue précise.'),
  ('Adapter au nouveau changement','Garder la donnée annoncée fixe et ne modifier que la quantité demandée.',TAIL[ident][0],TAIL[ident][1],'Modifier le départ et le changement en même temps résout une autre histoire. Relire ce qui reste fixé, puis contrôler si le résultat doit augmenter ou diminuer avec la nouvelle action.')]
 elif ident==5080:
  details=[
  ('Choisir la quantité à comparer','Compter toutes les photos qui doivent entrer dans l’album.','Les trois cent cinquante places doivent accueillir les photos des deux personnes. Les deux cent soixante-dix-huit photos de Lina ne sont qu’une partie de la collection à ranger. Les quatre-vingt-cinq photos de Noé doivent aussi être prises en compte.','Je dois donc comparer la capacité avec le total des deux collections. La comparaison avec la seule collection de Lina pourrait annoncer à tort que l’album suffit, car elle oublierait toutes les photos de Noé.','Comparer la capacité à une seule partie oublie des objets à ranger. La quantité utilisée dans la comparaison doit compter toutes les photos annoncées dans le problème.'),
  ('Trouver le total','Réunir les deux collections distinctes de photos.','Lina possède deux cent soixante-dix-huit photos et Noé quatre-vingt-cinq autres. Aucun doublon n’est retiré dans cette histoire : toutes les photos doivent être rangées. Le total demandé est la réunion de ces deux parties.',r'Je calcule $278+85=363$. Il faut donc ranger trois cent soixante-trois photos. Le total dépasse chacune des deux collections, ce qui est cohérent avec leur réunion ; c’est ce nombre qu’il faut comparer aux places.','Soustraire les deux collections compterait leur différence au lieu de leur réunion. Pour savoir combien de photos ranger, il faut prendre tous les objets des deux personnes.'),
  ('Comparer à la capacité','Vérifier si toutes les photos possèdent une place.','L’album possède trois cent cinquante places et l’on doit ranger trois cent soixante-trois photos. Une photo occupe une place. Comme trois cent soixante-trois dépasse trois cent cinquante, certaines photos n’auront pas de place.','L’album ne suffit donc pas. La comparaison porte bien sur les trois cent soixante-trois photos réunies ; le fait que chaque collection séparée puisse tenir dans l’album ne garantit pas que leur réunion tienne aussi.','Conclure que l’album suffit parce que les deux collections tiennent séparément oublie qu’elles doivent y entrer ensemble. La capacité ne peut pas être utilisée deux fois pour un même album.'),
  ('Calculer le manque','Chercher le complément à la capacité pour atteindre le total des photos.','Les trois cent cinquante places disponibles accueillent déjà une partie des trois cent soixante-trois photos. Il faut compter les photos qui restent sans place. Le manque est donc la partie qui complète trois cent cinquante pour atteindre trois cent soixante-trois.',r'Je calcule $363-350=13$. Il manque treize places pour ranger toutes les photos. Ce nombre ne désigne pas des places encore libres : l’album est déjà trop petit, et ces places devraient être ajoutées.','Appeler le résultat « places libres » inverse la situation. Lorsque le nombre de photos dépasse la capacité, la différence mesure les places supplémentaires nécessaires.'),
  ('Contrôler le manque','Ajouter les places manquantes à la capacité initiale.','Si treize est le bon manque, trois cent cinquante places plus treize doivent permettre de ranger exactement toutes les photos. Le contrôle doit retrouver trois cent soixante-trois et ne pas compter une collection une deuxième fois.',r'Je vérifie $350+13=363$. Les treize places supplémentaires permettent donc de ranger les trois cent soixante-trois photos. Le total des places après ajout est exactement égal au nombre de photos, sans place manquante.','Soustraire à nouveau le manque au total ne vérifie pas directement la nouvelle capacité. Refaire le complément doit montrer que les places initiales et supplémentaires suffisent exactement.')]
 else:
  details=[
  ('Donner un rôle à cent quarante','Relier l’addition proposée à un départ avant un don.','L’histoire doit contenir un don de vingt-cinq objets et demander le départ. Pour retrouver ce départ par une addition, il faut réunir les objets donnés et les objets restants. Le nombre cent quarante ne peut donc pas déjà être le départ.','Cent quarante représente les objets restants après le don. En lui ajoutant les vingt-cinq donnés, on reconstitue tous les objets possédés avant. Les deux nombres décrivent des parties distinctes de la collection initiale.','Faire de cent quarante le départ demanderait ensuite de soustraire le don. Cela ne correspondrait pas à l’addition imposée pour résoudre l’histoire.'),
  ('Écrire une histoire','Annoncer le don, le reste et une question sur la quantité possédée avant.','Je choisis des cartes et je garde les deux données : vingt-cinq cartes données et cent quarante cartes restantes. La question doit porter sur la quantité possédée avant l’action, car c’est celle que la réunion des deux parties permet de retrouver.','Une histoire possible est : « J’ai donné vingt-cinq cartes et il m’en reste cent quarante. Combien en avais-je au départ ? » Elle fournit les deux parties connues et laisse le départ inconnu ; aucun nombre supplémentaire n’est nécessaire.','Poser une question sur le reste alors que cent quarante est déjà annoncé ne demande pas le calcul voulu. Il faut que l’inconnue de l’histoire soit bien le départ.'),
  ('Reconstituer le départ','Réunir le reste et la quantité donnée.','Avant le don, la collection contenait les cent quarante cartes conservées et les vingt-cinq cartes données. Les deux parties sont distinctes et doivent être réunies. Le départ sera donc supérieur à cent quarante.',r'Je calcule $140+25=165$. Il y avait cent soixante-cinq cartes au départ. Ce total permet de donner vingt-cinq cartes tout en gardant cent quarante ; le nombre trouvé répond bien à la question inventée.','Soustraire vingt-cinq au reste enlèverait encore des cartes déjà données. Pour remonter au départ, il faut remettre la quantité retirée.'),
  ('Rejouer le don','Retirer vingt-cinq du départ calculé et comparer au reste.','Le départ proposé est cent soixante-cinq cartes. Je rejoue l’histoire en donnant vingt-cinq de ces cartes. Le contrôle doit retrouver exactement les cent quarante annoncées après le don, avec les mêmes données.',r'Je calcule $165-25=140$. La quantité restante correspond bien au récit. Le départ de cent soixante-cinq cartes est donc vérifié ; l’histoire et son calcul utilisent correctement les rôles de départ, de don et de reste.','Refaire seulement l’addition sans rejouer l’action ne permet pas de contrôler le sens de l’histoire. La soustraction du don doit retrouver le reste annoncé.'),
  ('Changer seulement le don','Conserver le départ et retirer la nouvelle quantité.','Le départ reste cent soixante-cinq cartes et le don devient trente. Ce don est plus grand de cinq que le précédent. Le reste doit donc être plus petit de cinq que cent quarante, puisque l’on conserve le même départ.',r'Je calcule $165-30=135$. Il reste cent trente-cinq cartes. Le contrôle $140-5=135$ confirme la variation : donner cinq cartes de plus en laisse cinq de moins.','Garder cent quarante comme reste malgré un don plus grand changerait implicitement le départ. Il faut conserver la quantité de départ et adapter le reste au nouveau don.')]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{context}\n\n[IMAGE_1]\n\n'
 t+='\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(data,ans) in enumerate(zip(details,answers),1):
  head,method,one,two,error=data
  if j==3:two+='\n\n[IMAGE_2]'
  t+=section(j,head,method,one,two,ans,error)
 t+='\n::: retenir\n- Nommer le tout, les parties et la quantité cherchée.\n- Choisir l’opération avec les relations entre les données.\n- Vérifier en réunissant les parties ou en rejouant l’histoire.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(answers,1))
 blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks))
print('383 rédigé',len((D/'cours_384.txt').read_text(encoding='utf-8')))
