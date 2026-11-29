from pathlib import Path
import re,json,shutil
D=Path(__file__).resolve().parent;B=D/'373_sauvegarde_avant_refonte_20261120';B.mkdir(exist_ok=True)
for n in ['cours_374.txt','fiche_312.txt','exercices.txt','etat.json']:
 if (D/n).exists() and not (B/n).exists():shutil.copy2(D/n,B/n)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex principal seul','maj':'2026-11-20'},ensure_ascii=False))
write('cours_374.txt',(D/'373_cours.txt').read_text(encoding='utf-8'))
write('fiche_312.txt',r'''Titre: Résumé : Rangs, suites et motifs

<!-- optitab:1 -->
::: objectifs
- Repérer les places et suivre une règle de suite.
- Distinguer le rang, la valeur et le nombre de groupes.
:::

## I. Les rangs

- Fixer le départ et le sens ; commencer au rang 1.
- Le rang indique une place, pas un nombre de personnes devant.
- Devant le 24e, il y a 23 personnes.
- Avec 19 personnes devant soi, on est 20e.

## II. Une file entière

- Dans une file de 30, une personne 24e a 6 personnes derrière.
- Vérification : $23 + 1 + 6 = 30$.
- Un simple échange de places ne change pas le nombre de personnes.

## III. Les motifs répétés

[IMAGE_1]

- Chercher le plus petit groupe qui revient dans le même ordre.
- Dans R S T, les rangs 3, 6 et 9 terminent des motifs et portent T.
- Huit motifs de trois lettres remplissent 24 places ; le rang 25 porte R.

## IV. Les suites numériques

- Distinguer le rang de la carte et sa valeur.
- Pas de dix depuis 210 : 210, 220, 230, 240.
- Doubler depuis 3 : 3, 6, 12, 24.
- Pas successifs de un, deux, trois depuis 2 : 2, 3, 5, 8.
- Tester la règle annoncée sur tous les passages connus.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Changer le sens en comptant : le départ doit rester le même.
2. Compter une personne devant elle-même : on retire sa propre place du rang.
3. Confondre rang et valeur : la première carte peut porter un autre nombre que 1.
4. Mettre la première lettre à la fin d’un groupe complet : c’est la dernière lettre du motif qui termine ce groupe.
5. Appliquer une règle qui ne convient qu’au premier passage : il faut vérifier tous les passages donnés.
:::''')
DETAILS={
4984:[
('Le groupe A B permet de reconstruire les six premières lettres sans changement. Une lettre seule ne fonctionne pas, car A est suivi de B, et non d’un autre A.', 'Proposer seulement A comme motif : sa répétition donnerait A A A. Un motif doit permettre de retrouver toutes les lettres dans leur ordre exact.'),
('Les dix-neuf groupes remplissent les rangs 1 à 38. Le rang 38 termine un motif par B. Une place de plus commence donc le vingtième motif par A.', 'Choisir B parce qu’on a formé des groupes complets : le rang 39 ne termine pas ces groupes. Il est la première place après le rang 38.'),
('Le rang 38 termine le dix-neuvième motif. Dans A B, le deuxième élément est toujours B. Cela confirme la lecture obtenue avec le voisin de rang 39.', 'Recopier A parce que le rang 39 porte A : les lettres voisines sont différentes. Il faut reculer d’une place dans le motif, pas répéter la même lettre.'),
('On avance de la première à la deuxième place du vingtième motif. La lettre après A est B. Les rangs 39 et 40 forment ainsi un groupe complet.', 'Recommencer le motif après chaque lettre : on doit parcourir A puis B avant de revenir à A. Le motif ne contient pas une seule lettre.'),
('Le rang 41 commence le groupe qui suit celui des rangs 39 et 40. Avancer de deux places correspond à un motif entier, donc on retrouve la première lettre.', 'Penser qu’une lettre éloignée doit changer : après un motif entier, on retrouve la même place. C’est la position dans le groupe qui permet de décider.')],
4985:[
('Les soixante-trois premiers comprennent le coureur étudié. Il faut donc l’enlever une fois pour ne garder que ceux qui l’ont précédé, chacun à un rang différent.', 'Répondre soixante-trois coureurs devant lui : le coureur étudié occupe lui-même une des soixante-trois premières places. Il ne peut pas être devant lui-même.'),
('Le rang précédent est une place avant le rang 63. On peut vérifier les trois rangs voisins : 62e, 63e, 64e. La place précédente ne désigne pas tous les coureurs devant.', 'Donner soixante-deux coureurs au lieu d’un rang : la valeur est liée, mais la question demande une place. Il faut répondre soixante-deuxième.'),
('Le coureur suivant occupe une place de plus. On garde le même sens, celui de l’ordre d’arrivée, et on ne revient pas à la première place après le rang 63.', 'Reculer vers 62 parce que le coureur est derrière : dans l’ordre d’arrivée, les rangs augmentent lorsqu’on s’éloigne de la première place.'),
('Les soixante-neuf places devant sont déjà occupées. Le coureur étudié vient ensuite et ajoute sa propre place. Il est donc le soixante-dixième arrivé.', 'Répondre 69e en reprenant le nombre de coureurs devant : cette place est déjà celle du dernier coureur qui le précède. Il faut ajouter sa propre place.'),
('Les rangs derrière lui parmi les soixante-dix premiers sont 64e à 70e. On compte ces sept places sans inclure le 63e, qui est celui du coureur étudié.', 'Compter huit places de 63 à 70 : le rang 63 appartient à la personne étudiée. La question demande seulement ceux qui sont derrière elle.')],
4986:[
('La suite des rangs franchit cent comme la suite des nombres : après 99 vient 100. Le mot centième désigne cette place, même si son écriture utilise maintenant trois chiffres.', 'Écrire dixième en voyant un changement de chiffre : la file continue après quatre-vingt-dix-neuvième. Il faut atteindre cent, et non revenir à dix.'),
('Les rangs voisins sont 98e, 99e puis 100e. La place précédente s’obtient en reculant d’une seule place depuis la quatre-vingt-dix-neuvième.', 'Répondre 100e : c’est le rang suivant. Pour chercher celui qui précède, on recule vers le début de la file.'),
('Les cent premières places contiennent les quatre-vingt-dix-neuf personnes devant et la personne centième. On peut vérifier en réunissant ces deux parties.', 'Compter cent personnes devant la centième : on l’inclurait parmi celles qui la précèdent. Sa propre place doit être retirée une fois.'),
('Les places restantes sont 101e, 102e, 103e, 104e et 105e. Elles viennent toutes après la centième. On les compte sans inclure la personne étudiée.', 'Compter la 100e parmi ceux qui sont derrière : elle est la personne de référence, pas une personne placée derrière elle.'),
('Les cent personnes devant occupent les rangs 1 à 100. La personne qui vient ensuite prend une nouvelle place, le rang 101, juste après elles.', 'Répondre centième en recopiant la quantité donnée : les cent places sont déjà prises par les personnes devant. La personne étudiée occupe la suivante.')],
4987:[
('Le groupe A B C permet de reconstruire les neuf premières lettres. A B ne convient pas, car la troisième lettre est C au lieu d’un nouveau A.', 'Oublier C en proposant A B : le motif doit reproduire tous les éléments donnés. Sa longueur ne se choisit pas en regardant seulement les deux premières lettres.'),
('Vingt groupes complets occupent exactement soixante places. Le rang 60 termine donc le vingtième groupe ; la troisième et dernière lettre du motif est C.', 'Répondre A parce qu’un nouveau groupe va commencer : il commence au rang suivant. Le rang 60 est encore la dernière place du groupe précédent.'),
('Le rang 59 se trouve juste avant la fin du vingtième groupe. Il occupe la deuxième place du motif, située entre A et C. Cette place porte toujours B.', 'Choisir A en reculant jusqu’au début du motif : la consigne demande une seule place avant C. Il faut passer par B.'),
('Le rang 60 termine un motif par C. Le rang 61 commence immédiatement le motif suivant. Il revient à la première lettre, sans continuer l’alphabet avec D.', 'Écrire D après C : on répète le motif A B C. Ce n’est pas la suite de toutes les lettres de l’alphabet.'),
('Trois places supplémentaires correspondent à un motif entier. Le rang 63 termine le groupe suivant et porte donc la même lettre que le rang 60.', 'Confondre trois rangs de plus avec la troisième lettre suivante d’un alphabet : le déplacement se fait dans le motif répété, qui contient seulement A, B et C.')],
4988:[
('La règle est un pas constant de dix. Après 145, une dizaine supplémentaire donne 155, puis une autre donne 165. On vérifie le même écart entre tous les voisins.', 'Ajouter une unité au lieu d’une dizaine : le pas annoncé est dix. Les rangs augmentent de un, mais les valeurs de la suite augmentent de dix.'),
('Le premier rang porte déjà 125. Pour écrire quatre nombres, on ajoute donc dix trois fois seulement. La dernière valeur de cette liste est au rang 4.', 'Faire quatre ajouts après 125 et écrire cinq valeurs : le nombre de déplacements est inférieur d’une unité au nombre de valeurs écrites.'),
('Le dernier nombre connu ne termine pas un motif qui recommencerait. On poursuit le même ajout de dix ; les valeurs restent de plus en plus grandes.', 'Recopier 165 ou revenir à 125 : la règle n’annonce pas un motif répété. Elle demande d’ajouter encore dix à la dernière valeur.'),
('Les valeurs complétées occupent les rangs 1 à 5. On compte la valeur initiale 125 avec les autres, car elle est le premier élément de la suite.', 'Ne compter que les deux cases ajoutées : la question porte sur toute la suite complétée, y compris les trois nombres déjà donnés.'),
('Recopier 165 ferait un écart nul entre deux voisins. La règle demande un écart de dix à chaque passage ; il faut donc remplacer cette copie par 175.', 'Accepter la copie parce que le nombre est déjà dans la suite : être une ancienne valeur ne suffit pas. La nouvelle place doit respecter la règle de passage.')],
4989:[
('Pour doubler, on réunit deux quantités égales à la précédente. Après seize vient trente-deux ; après trente-deux vient soixante-quatre. Les deux passages respectent le double.', 'Ajouter toujours deux parce qu’on entend doubler : doubler signifie prendre deux fois la quantité précédente, pas augmenter cette quantité de deux unités.'),
('Les quatre valeurs sont aux rangs 1, 2, 3 et 4. On part de deux et on double trois fois pour atteindre la quatrième place, qui porte seize.', 'Compter le départ comme un premier double déjà effectué : la première valeur est donnée. Les transformations commencent seulement pour trouver la deuxième.'),
('On peut réunir deux groupes de soixante-quatre : soixante-quatre et encore soixante-quatre donnent cent-vingt-huit. Le calcul utilise la règle annoncée, pas un pas fixe.', 'Ajouter soixante-quatre à toutes les valeurs de la suite : cette quantité convient pour ce passage seulement. À chaque rang, on double la nouvelle valeur.'),
('On compte les valeurs 2, 4, 8, 16, 32 et 64 à partir du rang 1. Elles occupent six places, même si leurs écritures n’ont pas toutes le même nombre de chiffres.', 'Compter les chiffres écrits sur les cartes au lieu des cartes : un nombre de deux chiffres constitue toujours une seule valeur dans la suite.'),
('Une répétition de 64 ne ferait aucun changement. Le prochain nombre doit être deux fois 64 ; le contrôle par addition de deux quantités identiques donne bien 128.', 'Croire qu’une suite peut rester constante malgré la règle du double : pour une valeur positive, doubler change la quantité. Il faut effectuer le passage annoncé.')],
4990:[
('On écrit douze rangs à partir de 1. Le premier porte 1 ; ensuite on avance onze fois de deux. La douzième valeur est donc vingt-trois, et non vingt-cinq.', 'Ajouter deux douze fois après le départ : le rang 1 est déjà occupé par 1. Pour atteindre le rang 12, onze déplacements suffisent.'),
('Le départ est 1 et chaque passage ajoute deux. Les quatre premières cartes sont donc 1, 3, 5 et 7. Leur rang est différent de leur valeur à partir de la deuxième.', 'Écrire 1, 2, 3, 4 en recopiant les rangs : la suite porte des valeurs qui avancent de deux. Les rangs servent seulement à compter les places.'),
('Après vingt-trois, on ajoute encore deux unités, ce qui donne vingt-cinq. Le nombre vingt-quatre se trouve entre les deux, mais il ne fait pas partie de cette suite.', 'Répondre vingt-quatre en donnant l’entier suivant : la question concerne le suivant dans une suite qui avance de deux, pas dans toute la suite des entiers.'),
('La recherche allait jusqu’au douzième rang inclus. On doit donc avoir douze valeurs, en comptant la première et celle du rang 12. L’énumération permet de contrôler.', 'Répondre onze en comptant les passages : douze valeurs sont reliées par onze déplacements. La question demande les nombres écrits.'),
('Une copie de 23 laisserait un écart de zéro. Or tous les écarts entre voisins doivent être deux. La règle impose donc 25 à la place suivante.', 'Accepter une répétition parce que 23 est impair : être impair est nécessaire ici, mais la valeur doit aussi être exactement deux unités après la précédente.')],
4991:[
('Après les pas de un, deux, trois et quatre, on doit utiliser cinq puis six. Le prochain pas n’est donc pas égal au dernier déjà observé.', 'Ajouter encore quatre après 11 : la règle fait augmenter les pas. Il faut d’abord trouver le prochain pas avant de calculer la prochaine valeur.'),
('Les quatre premières valeurs sont celles des rangs 1 à 4. On ne doit pas confondre cette liste avec les quatre premiers pas, qui sont un, deux, trois et quatre.', 'Répondre 1, 2, 3, 4 en donnant les pas : les pas indiquent ce que l’on ajoute, tandis que la question demande les valeurs de la suite.'),
('Le passage de seize à vingt-deux utilisait six. Le pas suivant vaut donc sept. On contrôle en réunissant vingt-deux et sept pour obtenir vingt-neuf.', 'Doubler vingt-deux : cette règle ne décrit pas les passages précédents. La consigne annonce des ajouts successifs qui augmentent de un.'),
('La liste complétée comprend le départ et six passages. Elle occupe les rangs 1 à 7. Compter les étiquettes permet de vérifier qu’aucune valeur n’a été sautée.', 'Ne compter que les pas ajoutés : une suite commence par une valeur avant le premier passage. Il faut compter cette première carte avec les autres.'),
('Recopier 22 ferait un pas nul alors que le prochain pas doit valoir sept. Le calcul du nouveau pas permet de choisir 29 et de justifier la correction.', 'Choisir une valeur plus grande au hasard : augmenter ne suffit pas. L’écart doit être précisément celui prévu par la règle annoncée.')],
4992:[
('Les trente-sept premières personnes comprennent toi et celles devant. Le reste de la file commence au rang 38. On compte ces personnes jusqu’au rang 100 inclus.', 'Retirer seulement les personnes devant sans retirer ta propre place : tu serais alors compté parmi ceux qui sont derrière toi.'),
('Parmi les trente-sept premières places, une est la tienne. Les trente-six autres te précèdent. Le départ de la file est le rang 1, pas le rang zéro.', 'Répondre trente-sept en lisant directement le rang : ce rang inclut ta propre place. Il faut l’exclure pour compter uniquement les personnes devant.'),
('Les trois parties sont distinctes : trente-six personnes devant, toi, puis soixante-trois derrière. Aucune personne n’appartient à deux de ces parties.', 'Additionner seulement devant et derrière : il manquerait ta propre personne pour retrouver les cent personnes de la file entière.'),
('Avancer signifie se rapprocher du début : le rang devient plus petit. Dans un échange avec la personne juste devant, le total de la file reste cent.', 'Ajouter un au rang parce qu’on avance : dans la file, avancer vers le début fait diminuer le numéro de place. C’est le sens de déplacement qui décide.'),
('À la place 36, les trente-six premiers comprennent les personnes devant et toi. Les soixante-quatre autres sont derrière ; on retrouve toujours cent personnes au total.', 'Garder soixante-trois personnes derrière après l’échange : en avançant d’une place, tu as maintenant une personne supplémentaire derrière toi.')]
}
src=(B/'exercices.txt').read_text(encoding='utf-8')
blocks={int(re.search(r'^Id: (\d+)',b,re.M)[1]):b for b in src.split('\n===\n') if 'Id:' in b}
INTROS={4988:'On part de 125 et on ajoute dix à chaque nouvelle place. On garde cette règle pour toutes les questions.',4989:'On part de 2 et on double la valeur à chaque nouvelle place. On garde cette règle pour toutes les questions.',4990:'On part de 1 et on ajoute deux à chaque nouvelle place. On compte les rangs depuis 1.',4991:'On part de 1, puis on ajoute un, puis deux, puis trois, et ainsi de suite : le pas augmente de un à chaque passage.'}
out=[]
HEADS={4984:['Identifier le motif','Chercher le rang 39','Lire le rang précédent','Lire le rang suivant','Avancer d’un motif entier'],
4985:['Compter les coureurs devant','Lire le rang précédent','Lire le rang suivant','Retrouver un rang','Compter parmi les soixante-dix premiers'],
4986:['Atteindre le rang cent','Reculer d’une place','Compter devant la centième','Compter derrière la centième','Retrouver le rang suivant cent'],
4987:['Identifier le motif','Chercher le rang 60','Lire le rang 59','Commencer un nouveau motif','Avancer d’un motif entier'],
4988:['Continuer avec le pas de dix','Écrire quatre valeurs','Continuer après 165','Compter les rangs écrits','Corriger une répétition'],
4989:['Continuer en doublant','Écrire quatre valeurs','Doubler soixante-quatre','Compter les valeurs écrites','Corriger une répétition'],
4990:['Atteindre le douzième rang','Écrire quatre valeurs','Continuer après vingt-trois','Compter les rangs écrits','Respecter le pas de deux'],
4991:['Continuer les pas successifs','Lire les quatre premières valeurs','Choisir le prochain pas','Compter les rangs écrits','Corriger une répétition'],
4992:['Compter les personnes derrière','Compter les personnes devant','Vérifier la file entière','Échanger avec le voisin devant','Recompter après l’échange']}
for k,ident in enumerate([4984,4985,4986,4987,4988,4989,4990,4991,4992],1):
 b=blocks[ident];title=re.search(r'^=== (.+)',b,re.M)[1]
 if ident==4992:title='Synthèse - Dans la file'
 typ=title.split(' - ')[0];diff='easy' if typ=='Découverte' else 'hard' if typ=='Synthèse' else 'medium'
 en=b.split('Énoncé:')[1].split('Étapes:')[0].strip();en=re.sub(r'\[IMAGE_\d+\]','',en)
 if ident in INTROS:
  p=re.search(r'^1\. ',en,re.M).start();en='<!-- optitab:1 -->\n'+INTROS[ident]+'\n\n'+en[p:]
 p=re.search(r'^1\. ',en,re.M).start();en=en[:p]+'[IMAGE_1]\n\n'+en[p:]
 if ident==4992:en=en.replace('Si tu avances d’une place,','Si tu échanges ta place avec la personne juste devant toi,')
 et=b.split('Étapes:')[1].split('Solution:')[0];secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n{en}\n\nÉtapes:\n<!-- optitab:1 -->\n';results=[]
 for j,sec in enumerate(secs,1):
  def get(kind):return re.search(r'::: '+kind+r'[^\n]*\n(.*?)\n:::',sec,re.S)[1].strip()
  method,a,res=get('methode'),get('etape'),get('resultat');detail,error=DETAILS[ident][j-1]
  head=HEADS[ident][j-1]
  t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Chercher\n{a}\n:::\n\n::: etape Vérifier et expliquer\n{detail}\n:::\n'
  placement={4985:1,4986:3,4988:1}.get(ident,2)
  if j==placement:t+='\n[IMAGE_2]\n'
  t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n';results.append(res)
 t+='\n::: retenir\n- Repérer le départ et distinguer le rang de la valeur ou de la quantité.\n- Vérifier chaque passage avec la règle annoncée ou les voisins connus.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {r}' for j,r in enumerate(results,1))+'\n\n===\n';out.append(t)
questions=[
('Reconnaître le motif','Quel est le motif le plus court qui se répète ?', 'Vérifier le groupe qui permet de reconstruire toutes les lettres données.', 'La frise commence par A A B A A B A A B. Après chaque groupe A A B, les trois mêmes lettres reviennent dans le même ordre.', 'Une lettre seule ne convient pas. A B ne convient pas non plus, car les deux premières lettres sont identiques. Le groupe A A B reconstruit toute la frise.', 'Le motif est A A B : 3 lettres.', 'Proposer A B en oubliant le deuxième A : le motif doit conserver toutes les lettres et leur ordre. Deux A successifs ne se réduisent pas à un seul.'),
('Lire le rang 30','Quelle lettre se trouve au rang 30 ?', 'Former des groupes complets de trois lettres.', r'Dix motifs de trois lettres remplissent trente places : $10 \times 3 = 30$. Le rang 30 termine donc le dixième motif.', 'La dernière lettre du motif A A B est B. On peut contrôler les rangs 28, 29 et 30 : ils portent A, A puis B dans cet ordre.', 'Au rang 30, on trouve B.', 'Choisir A parce qu’un nouveau motif va commencer : le nouveau motif commence seulement au rang 31. Le rang 30 termine encore le groupe précédent.'),
('Lire le rang suivant','Quelle lettre se trouve au rang 31 ?', 'Revenir au début du motif après sa dernière lettre.', 'Le rang 30 porte B et termine un motif complet. La place suivante commence le onzième motif, dont la première lettre est A.', 'On ne poursuit pas l’alphabet avec C. Les seules lettres de ce motif sont A, A et B ; l’ordre de ces trois lettres recommence sans changement.', 'Au rang 31, on trouve A.', 'Écrire C après B en suivant l’alphabet : la règle est une répétition de A A B. Elle ne demande pas de poursuivre l’alphabet.'),
('Compter les B','Combien de lettres B y a-t-il dans les 30 premières places ?', 'Compter les lettres B par motif complet.', 'Les trente premières places contiennent dix motifs complets. Chaque motif A A B contient exactement une lettre B.', 'Dix groupes contenant chacun un B donnent dix B. On compte ici une quantité de lettres, et non la lettre portée par un seul rang.', 'Il y a 10 lettres B dans les 30 premières places.', 'Répondre trente parce que la dernière place est le rang 30 : toutes les places ne portent pas B. Il n’y a qu’un B par motif de trois lettres.'),
('Compter les A','Combien de lettres A y a-t-il dans les 31 premières places ?', 'Compter les A des groupes complets puis ajouter la place restante.', 'Chaque motif contient deux A. Dans dix motifs, il y a vingt A. Le rang 31 ajoute encore un A, car il commence le motif suivant.', 'On réunit : $20 + 1 = 21$. Avec les dix B déjà comptés, on retrouve $21 + 10 = 31$ lettres au total, ce qui vérifie la réponse.', 'Il y a 21 lettres A dans les 31 premières places.', 'Garder seulement les vingt A des motifs complets : il faut aussi compter la trente-et-unième place. La recherche inclut cette place supplémentaire.')]
t='=== Synthèse - La frise des fanions\nId: nouveau-1\nDifficulté: hard\n\nÉnoncé:\n<!-- optitab:1 -->\nUne frise porte A A B A A B A A B et continue en répétant le même motif. On compte les places depuis la gauche, à partir du rang 1.\n\n[IMAGE_1]\n\n'
t+='\n'.join(f'{j}. {q[1]}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
for j,(head,_,method,a,b,res,error) in enumerate(questions,1):
 t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Chercher\n{a}\n:::\n\n::: etape Vérifier\n{b}\n:::\n'
 if j==3:t+='\n[IMAGE_2]\n'
 t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n'
t+='\n::: retenir\n- La lettre d’un rang et le nombre de lettres dans une portion sont deux questions différentes.\n- On compte les groupes complets puis les places restantes, sans les oublier.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
t+='\n'.join(f'{j}. {q[5]}' for j,q in enumerate(questions,1))+'\n\n===\n';out.append(t)
write('exercices.txt','\n'.join(out));write('exercices_retires.txt','')
print('Cours',len((D/'cours_374.txt').read_text(encoding='utf-8')),'caractères ; dix exercices.')
