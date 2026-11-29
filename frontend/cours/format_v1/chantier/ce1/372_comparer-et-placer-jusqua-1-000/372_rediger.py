from pathlib import Path
import json,re,shutil
D=Path(__file__).resolve().parent
B=D/'372_sauvegarde_avant_refonte_20261120';B.mkdir(exist_ok=True)
for n in ['cours_373.txt','fiche_311.txt','exercices.txt','etat.json']:
 if (D/n).exists() and not (B/n).exists():shutil.copy2(D/n,B/n)
def write(n,t):(D/n).write_text(t.strip().replace('1 000','1\u00a0000')+'\n',encoding='utf-8')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex principal seul','maj':'2026-11-20'},ensure_ascii=False))
write('cours_373.txt',(D/'372_cours.txt').read_text(encoding='utf-8'))
write('fiche_311.txt',r'''Titre: Résumé : Comparer et placer jusqu’à 1 000

<!-- optitab:1 -->
::: objectifs
- Comparer, ranger, encadrer et placer les nombres jusqu’à mille.
- Lire le pas avant de compter les intervalles.
:::

## I. Comparer et écrire le signe

- Comparer les centaines ; si elles sont égales, les dizaines ; puis les unités.
- La pointe du signe est tournée vers le plus petit nombre.
- $347 < 374$ ; $374 > 347$ ; $520 = 520$.

## II. Ranger et intercaler

- Croissant : du plus petit au plus grand.
- Décroissant : du plus grand au plus petit.
- Pour insérer une étiquette, vérifier son voisin de gauche et celui de droite.

## III. Encadrer

- Entre deux centaines consécutives : $600 < 647 < 700$.
- Entre deux dizaines consécutives : $640 < 647 < 650$.
- Dans un encadrement strict, les bornes sont exclues.
- Entre 356 et 360, les entiers strictement compris sont 357, 358 et 359.

## IV. Lire une graduation

[IMAGE_1]

- Lire les étiquettes connues pour trouver le pas.
- Compter les espaces entre les traits : ce sont les intervalles.
- Ajouter le pas à chaque passage vers la droite, le retirer vers la gauche.
- Sur une ligne croissante, les petits nombres sont à gauche des grands.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Comparer les unités avant les centaines : les rangs doivent être examinés dans l’ordre.
2. Inverser le signe : relire la comparaison avec des mots.
3. Confondre le voisin d’une liste et l’entier juste avant dans toute la suite.
4. Compter les traits au lieu des intervalles : cinq traits voisins délimitent quatre intervalles.
5. Supposer que le pas vaut toujours un : il peut valoir dix ou cent.
:::''')

# Une vérification et une erreur propres à chaque question ; les méthodes initiales sont relues.
DETAILS={
4975:[
('En partant du trait 400, on avance de dix par espace. Les positions demandées sont les deuxième, cinquième et huitième intervalles. On vérifie chacune en repartant de 400.', 'Compter le trait de départ comme premier intervalle : un intervalle est un passage entre deux traits. Le premier passage conduit à 410 et non à 400.'),
('Le départ est 400 et l’arrivée 500. Dix ajouts de dix représentent cent unités. Les onze traits visibles délimitent bien dix espaces entre les deux extrémités.', 'Répondre onze parce que l’on compte les traits : les espaces sont moins nombreux d’une unité que les traits qui les délimitent.'),
('On recule d’un espace sur une ligne dont le pas vaut dix. Le voisin précédent doit donc être inférieur de dix, et non d’une seule unité. En avançant, on retrouve 450.', 'Répondre 449 : c’est l’entier juste avant 450, mais pas la graduation précédente d’une ligne qui avance de dix en dix.'),
('Le premier passage arrive à 490 et le deuxième à 500. Le trait 480 est seulement le départ. Deux intervalles ajoutent donc vingt unités à la valeur initiale.', 'S’arrêter à 490 en comptant le départ comme un passage : deux intervalles demandent deux déplacements complets vers les traits suivants.'),
('La consigne demande l’ordre décroissant. Les trois centaines sont identiques ; on compare les dizaines et on commence par huit, puis cinq, puis deux dizaines.', 'Écrire les nombres du plus petit au plus grand : ce serait l’ordre croissant. Ici, le premier nombre doit être le plus grand des trois.')],
4976:[
('Dans chaque couple, le premier rang différent décide. Pour les deux 500, tous les chiffres coïncident : ils représentent exactement la même quantité, donc le signe égal convient.', 'Comparer les unités de 721 et 719 avant leurs dizaines : les deux dizaines de 721 décident déjà de la comparaison, malgré ses unités plus petites.'),
('Seuls 306 et 360 ont trois centaines. Les nombres à cinq ou sept centaines viennent après. Entre les deux premiers, aucune dizaine est plus petit que six dizaines.', 'Choisir 500 parce qu’il contient des zéros : le chiffre des centaines est cinq. Il faut commencer par ce rang avant d’examiner les zéros.'),
('Les deux nombres à trois centaines doivent venir avant celui à cinq centaines. Parmi eux, le zéro des dizaines place 306 avant 360. Les trois nombres sont utilisés une seule fois.', 'Intervertir 306 et 360 parce que leurs unités sont 6 et 0 : les dizaines sont différentes et doivent être comparées avant les unités.'),
('Les deux bornes sont des dizaines entières et diffèrent de dix. Le nombre étudié dépasse la première de neuf unités et reste une unité avant la seconde.', 'Prendre 700 et 800 : cela encadre bien 719, mais entre deux centaines. La question exige des dizaines consécutives.'),
('Le successeur de 719 est 720. Les nombres 720 et 721 ont les mêmes centaines et dizaines ; leurs unités, zéro et un, permettent cette fois de décider.', 'Passer directement de 719 à 721 : il existe 720 entre les deux. Juste après signifie avancer d’une seule unité dans toute la suite.')],
4977:[
('On vérifie les voisins successifs : chaque nombre dépasse le précédent. Les cinq étiquettes sont présentes une seule fois ; la dernière est celle qui a quatre centaines et trois dizaines.', 'Ranger les chiffres au lieu des nombres : toutes les étiquettes gardent leurs chiffres et leur valeur. On change seulement l’ordre des cartes.'),
('La liste est rangée du plus petit au plus grand. Le dernier nombre est donc le plus grand. On peut contrôler qu’il dépasse chaque autre carte en comparant les rangs.', 'Prendre le nombre qui contient le plus grand chiffre des unités : une unité plus grande ne compense pas des centaines ou des dizaines plus petites.'),
('La question parle du rangement des cinq cartes. On y rencontre 400, puis 423. Le nombre 422, bien qu’il soit juste avant 423 dans toute la suite, n’est pas une carte disponible.', 'Répondre 422 : c’est le voisin entier immédiat, mais il n’appartient pas à la liste d’étiquettes. Il faut respecter le rangement dont parle la question.'),
('Les bornes demandées sont des centaines entières qui se suivent. Trois centaines ne dépassent pas 342 ; quatre centaines sont déjà plus grandes. Les deux côtés sont contrôlés.', 'Choisir 340 et 350 : ces bornes sont des dizaines consécutives. L’encadrement demandé ici porte sur les centaines.'),
('On retire d’abord la carte 324 comme demandé. On conserve les quatre autres cartes et on ajoute 430 entre 423 et 432. Le rangement final contient donc encore cinq étiquettes.', 'Retirer une autre carte que 324 : seule cette suppression est autorisée. Les quatre autres étiquettes doivent rester présentes quand on insère 430.')],
4978:[
('Le chiffre des centaines est cinq, donc 568 dépasse cinq-cents. Il n’a pas encore six centaines complètes. Les bornes choisies se suivent bien de cent en cent.', 'Utiliser 560 et 570 dès cette question : cela donnerait un encadrement plus serré, mais entre des dizaines au lieu des centaines demandées.'),
('La dizaine entière située avant 568 est 560. La suivante est 570. On vérifie que huit unités permettent d’aller de la borne basse au nombre étudié.', 'Écrire 568 lui-même comme borne avec un signe strict : un nombre n’est pas strictement inférieur à lui-même. Les bornes doivent l’entourer.'),
('Sur une portion graduée de un en un, huit passages mènent de 560 à 568. On contrôle dans l’autre sens en retirant ces huit unités à 568.', 'Compter neuf traits de 560 à 568 : le trait de départ n’est pas une unité de distance. La distance correspond au nombre d’intervalles parcourus.'),
('Après 568 viennent 569 puis 570. Les deux passages représentent deux unités. Avec huit unités de l’autre côté, on retrouve les dix unités entre 560 et 570.', 'Soustraire les chiffres sans regarder les nombres : le passage de 568 à 570 franchit une dizaine et doit être compris comme un complément.'),
('Les deux distances sont mesurées dans la même unité et sur la même ligne. Deux unités forment une distance plus courte que huit unités : la borne haute est donc la plus proche.', 'Choisir 560 parce qu’il est plus petit : le nombre le plus proche est celui dont la distance est la plus courte, pas toujours le plus petit.')],
4979:[
('On contrôle les deux bornes : 800 et 801 sont plus grands que 799 et plus petits que 802. Aucun autre entier ne se trouve entre deux nombres consécutifs de cette liste.', 'Inclure 799 ou 802 : strictement compris entre signifie que les deux bornes sont exclues. On ne les compte pas comme des réponses possibles.'),
('On avance une seule fois depuis 799 : on arrive à 800. Ce nombre dépasse la borne basse et reste avant 802, ce qui le rend admissible.', 'Répondre 799 parce que c’est le début de la portion : la borne de départ est exclue et ne peut pas être le plus petit nombre cherché.'),
('On recule une seule fois depuis 802 et on atteint 801. Le nombre obtenu est encore supérieur à 799 ; il respecte donc aussi la borne basse.', 'Choisir 802 en prenant le dernier nombre cité : la consigne exclut cette borne. Le dernier entier autorisé doit se trouver juste avant elle.'),
('Les réponses ont été énumérées : une carte porte 800 et une autre 801. On compte ces deux cartes, sans compter les deux bornes de la recherche.', 'Répondre quatre en comptant 799 et 802 avec les deux réponses : ces valeurs servent seulement à délimiter l’intervalle demandé.'),
('Le nombre 801 est une unité après 800 et neuf unités avant 810. Les deux bornes sont des dizaines entières consécutives, séparées par dix unités.', 'Utiliser 799 et 802 : cela encadre 801, mais les bornes ne sont pas des dizaines entières. La précision de la consigne compte.')],
4980:[
('Le trait zéro ne compte pas comme un déplacement. On rencontre 100, 200, 300, 400, 500 puis le point A. Il est donc six intervalles complets après zéro.', 'Compter sept traits et annoncer 700 : on doit compter les espaces depuis le trait zéro, qui marque seulement le point de départ.'),
('Sur cette ligne, reculer d’un trait signifie retirer cent. En avançant ensuite d’un seul intervalle depuis la graduation trouvée, on doit revenir au point A.', 'Répondre 599 : c’est l’entier juste avant 600, mais la graduation précédente sur cette ligne est distante d’une centaine.'),
('Depuis A, le premier intervalle arrive à 700 et le deuxième à 800. Deux intervalles représentent deux centaines ; le point de départ ne compte pas parmi les passages.', 'Arriver à 700 en comptant le trait A comme premier passage : un déplacement doit relier deux traits voisins. Il en faut deux ici.'),
('On part de 600 et on atteint 700, 800, 900 puis mille. On peut contrôler que quatre centaines représentent exactement l’écart entre 600 et mille.', 'Répondre cinq en comptant le trait 600 avec les quatre traits d’arrivée : la question demande les intervalles, donc les déplacements entre les traits.'),
('Le point B est sur le quatrième intervalle depuis zéro. A est sur le sixième. Quatre-cents étant plus petit que six-cents, B se trouve à gauche sur la ligne croissante.', 'Placer B à droite parce que la lettre B vient après A dans l’alphabet : ce sont les valeurs des points qui fixent leurs positions.')],
4981:[
('La deuxième école dépasse la centaine 400, alors que la première ne l’atteint pas encore. Le nombre plus grand décrit donc la seconde école, même si 398 a de grandes dizaines.', 'Comparer le 9 des dizaines de 398 au 0 de 403 avant les centaines : les quatre centaines de la seconde école suffisent à décider.'),
('La première école est encore dans les trois centaines. La seconde possède déjà quatre centaines et trois élèves supplémentaires. Un seul effectif est donc avant 400.', 'Choisir 403 parce que ses dizaines sont nulles : un zéro dans les dizaines ne supprime pas les quatre centaines du nombre.'),
('En comptant les élèves supplémentaires, on passe de 398 à 399 puis à 400. On a ajouté deux élèves, et non les trois étiquettes visibles dans cette courte suite.', 'Compter le point de départ comme un élève ajouté : aucun élève supplémentaire n’est encore arrivé quand on est toujours à 398.'),
('On peut représenter la seconde école par quatre centaines d’élèves et trois élèves isolés. Les trois unités indiquent précisément ce qui dépasse 400.', 'Répondre quatre en reprenant le chiffre des centaines : les quatre centaines constituent le repère, pas le dépassement au-delà de ce repère.'),
('Les deux morceaux de parcours se rejoignent à 400 sans trou ni répétition : deux élèves jusqu’à 400, puis trois jusqu’à 403. Leur réunion donne l’écart total.', 'Additionner les deux effectifs : cela donnerait le nombre d’élèves des deux écoles réunies. L’écart mesure combien l’une dépasse l’autre.')],
4982:[
('Les nombres 240 et 241 sont sur des traits voisins. On ajoute une unité pour passer du premier au second, puis encore une pour atteindre 242. Le pas est confirmé deux fois.', 'Supposer un pas de dix parce que les nombres ont trois chiffres : le pas se lit entre deux traits connus, quelle que soit la taille des nombres.'),
('Les quatre déplacements sont 242 vers 243, puis 244, puis 245, puis 246. Le point d’arrivée est obtenu après quatre passages complets, pas quatre traits comptés avec le départ.', 'S’arrêter à 245 : cela vient de compter le trait 242 comme premier passage. On doit avancer quatre fois depuis ce trait.'),
('En reculant, on passe par 241, 240, 239 puis 238. On vérifie en avançant de quatre unités depuis 238 : on retrouve bien le nombre de départ 242.', 'Reculer de quatre dizaines : chaque intervalle vaut une unité sur cette règle. La même valeur de pas s’utilise dans les deux sens.'),
('La dizaine entière avant 246 est 240 ; la suivante est 250. Le nombre se trouve six unités après la première borne et quatre avant la seconde.', 'Choisir 200 et 300 : ces bornes sont des centaines. La consigne veut les deux dizaines consécutives qui entourent le nombre.'),
('Quatre passages relient 238 à 242, puis quatre autres relient 242 à 246. Cela fait huit passages d’une unité, ce qui confirme la différence calculée.', 'Répondre neuf après avoir compté tous les traits : la distance est le nombre d’espaces entre le départ et l’arrivée, pas le nombre de repères dessinés.')],
4983:[
('Les centaines sont différentes : quatre centaines restent en dessous de cinq centaines. On ne doit donc pas utiliser les dizaines pour inverser ce résultat déjà décidé.', 'Reprendre le raisonnement de Lina : son erreur est de commencer par les dizaines. Les rangs les plus grands doivent être examinés en premier.'),
('509 a dépassé la centaine 500, mais pas atteint 600. Ces deux centaines se suivent ; aucune autre centaine entière ne se place entre elles.', 'Utiliser 490 comme borne inférieure : c’est un nombre plus petit, mais ce n’est pas une centaine entière. Il ne répond pas à cette consigne.'),
('On vérifie séparément que 490 est inférieur à 500 et que 500 est inférieur à 509. La même centaine se situe donc bien entre les deux nombres, sans les confondre.', 'Choisir 400 parce qu’il précède 490 : il doit aussi être supérieur au premier nombre pour se trouver entre les deux valeurs.'),
('Une dizaine supplémentaire fait passer de quarante-neuf dizaines à cinquante dizaines. On retrouve ainsi cinq-cents unités en ajoutant exactement dix unités à 490.', 'Répondre une unité parce que le chiffre des centaines augmente : ce passage ajoute une dizaine entière, et le changement des chiffres ne donne pas directement l’écart.'),
('Le parcours de 490 à 509 passe par 500 : dix unités avant ce repère, puis neuf après. On réunit les deux distances pour obtenir la distance totale.', 'Soustraire seulement les chiffres des unités : les deux nombres n’ont pas les mêmes centaines. Le passage par 500 permet de garder toutes les unités du parcours.')]
}
source=(B/'exercices.txt').read_text(encoding='utf-8')
blocks={int(re.search(r'^Id: (\d+)',b,re.M)[1]):b for b in source.split('\n===\n') if 'Id:' in b}
out=[]
HEADS={
4975:['Lire les trois repères','Compter les intervalles','Reculer d’un pas','Avancer de deux pas','Ranger en décroissant'],
4976:['Comparer chaque couple','Trouver le plus petit','Ranger trois nombres','Encadrer entre deux dizaines','Trouver le successeur'],
4977:['Ranger les cinq cartes','Trouver le plus grand','Lire le voisin dans la liste','Encadrer entre deux centaines','Insérer une nouvelle carte'],
4978:['Encadrer entre deux centaines','Encadrer entre deux dizaines','Mesurer le premier écart','Mesurer le second écart','Choisir la borne la plus proche'],
4979:['Trouver les nombres autorisés','Choisir le plus petit','Choisir le plus grand','Compter les réponses','Encadrer entre deux dizaines'],
4980:['Lire le point A','Reculer d’une centaine','Avancer de deux centaines','Rejoindre mille','Placer le point B'],
4981:['Comparer les effectifs','Situer par rapport à 400','Atteindre la centaine','Compter le dépassement','Trouver l’écart total'],
4982:['Trouver le pas','Avancer de quatre intervalles','Reculer de quatre intervalles','Encadrer entre deux dizaines','Compter les intervalles du parcours'],
4983:['Corriger le rang comparé','Encadrer entre deux centaines','Intercaler la centaine','Atteindre 500','Calculer l’écart total']}
for ident in [4975,4976,4977,4978,4979,4980,4981,4982,4983]:
 b=blocks[ident];title=re.search(r'^=== (.+)',b,re.M)[1]
 if ident==4983:title='Synthèse - Les centaines d’abord'
 typ=title.split(' - ')[0];diff='easy' if typ=='Découverte' else 'hard' if typ=='Synthèse' else 'medium'
 en=b.split('Énoncé:')[1].split('Étapes:')[0].strip()
 en=re.sub(r'\[IMAGE_\d+\]','',en)
 # La figure est toujours fournie ; aucune figure distante n'est conservée.
 pos=re.search(r'^1\. ',en,re.M).start();en=en[:pos]+'[IMAGE_1]\n\n'+en[pos:]
 if ident==4975:en=en.replace('Sur la ligne, deux graduations voisines sont séparées de 10.','Sur la ligne de 400 à 500, deux graduations voisines sont séparées de 10. Les étiquettes A, B et C sont à compléter.')
 if ident==4977:en=en.replace('Insère 430 à sa place dans le rangement.','Retire la carte 324, puis insère 430 à sa place dans le rangement.')
 if ident==4983:en=en.replace('Encadre 490 et 509 par une même centaine placée entre eux.','Écris une centaine entière strictement comprise entre 490 et 509, puis les deux comparaisons.')
 et=b.split('Étapes:')[1].split('Solution:')[0];sections=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n{en}\n\nÉtapes:\n<!-- optitab:1 -->\n'
 results=[]
 for j,sec in enumerate(sections,1):
  heading=HEADS[ident][j-1]
  def block(kind):return re.search(r'::: '+kind+r'[^\n]*\n(.*?)\n:::',sec,re.S)[1].strip()
  method=block('methode');a=block('etape');res=block('resultat')
  if ident==4976 and j==1:res='$306 < 360$ ; $721 > 719$ ; $500 = 500$.'
  if ident==4977 and j==5:res='342 ; 400 ; 423 ; 430 ; 432.'
  detail,error=DETAILS[ident][j-1]
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Chercher\n{a}\n:::\n\n::: etape Vérifier et expliquer\n{detail}\n:::\n'
  if (ident==4978 and j==5) or (ident!=4978 and j==1):t+='\n[IMAGE_2]\n'
  t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n'
  results.append(res)
 t+='\n::: retenir\n- '+re.search(r'::: methode\s*\n(.*?)\n:::',et,re.S)[1].strip()+'\n- Relire la consigne et vérifier le rang, les bornes ou le pas avant de conclure.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {r}' for j,r in enumerate(results,1))+'\n\n===\n';out.append(t)
questions=[
('Trouver le pas','Quel est le pas du compteur ?', 'Comparer deux étiquettes connues et compter les espaces.', 'La ligne va de 940 à 960 en deux intervalles égaux. Le passage par 950 partage cet écart en deux ajouts de dix.', 'On continue de la même façon : 970, 980, 990 puis mille. Les deux extrémités de la ligne sont cohérentes avec un pas de dix.', 'Le pas est de 10 unités.', 'Prendre vingt pour le pas : vingt est l’écart entre les deux étiquettes connues, mais cet écart contient deux intervalles.'),
('Lire le point A','Quel nombre représente A, trois intervalles après 940 ?', 'Avancer de trois pas depuis le départ connu.', 'Depuis 940, un premier intervalle conduit à 950, un deuxième à 960 et un troisième à 970.', 'On contrôle : $940 + 30 = 970$. Le départ ne compte pas comme un passage ; le point est bien sur le troisième trait rencontré après lui.', 'A représente 970.', 'Répondre 960 en comptant le trait de 940 comme premier intervalle : il faut compter trois déplacements, pas trois traits avec celui du départ.'),
('Encadrer A','Encadre la valeur de A entre deux centaines consécutives.', 'Chercher les centaines entières placées de part et d’autre de la valeur.', '970 est plus grand que neuf-cents et n’atteint pas mille. La centaine entière qui suit 900 est 1 000.', 'On vérifie les deux côtés de l’encadrement. Même si la portion dessinée commence à 940, la borne centaine inférieure reste 900.', r'$900 < 970 < 1\,000$.', 'Utiliser 940 comme borne centaine : c’est le départ visible de la ligne, mais ce n’est pas une centaine entière.'),
('Comparer une autre valeur','Compare 970 et 907, puis dis lequel se trouverait le plus à gauche.', 'Comparer les rangs avant d’utiliser le sens de la ligne.', 'Les deux nombres ont neuf centaines. Le premier a sept dizaines, tandis que le second n’a aucune dizaine isolée.', 'Les dizaines suffisent à décider que 970 est plus grand. Sur une ligne croissante, 907 serait donc à gauche, même s’il n’est pas visible sur cette portion.', '$907 < 970$ : 907 serait à gauche.', 'Comparer seulement les unités et choisir 970 comme plus petit : les dizaines sont différentes et décident avant les unités.'),
('Vérifier un message','Le compteur annonce « A est trois unités avant mille ». Corrige ce message.', 'Distinguer le nombre d’intervalles et la quantité qu’ils représentent.', 'De 970 à mille, on passe par 980 puis 990 puis 1 000. Cela fait bien trois intervalles, mais chacun représente dix unités.', r'On contrôle : $1\,000 - 970 = 30$. Le message doit donc annoncer trois intervalles de dix, soit trente unités, avant mille.', 'A est à 3 intervalles de mille, soit 30 unités.', 'Conserver le mot unités après avoir compté trois espaces : les espaces ont ici un pas de dix. Il faut convertir leur nombre en quantité représentée.')]
t='=== Synthèse - Le message du compteur\nId: nouveau-1\nDifficulté: hard\n\nÉnoncé:\n<!-- optitab:1 -->\nUn compteur est représenté par une ligne régulièrement graduée. Deux intervalles séparent 940 de 960. Le point A se situe trois intervalles après 940. La portion se termine à mille.\n\n[IMAGE_1]\n\n'
t+='\n'.join(f'{j}. {q[1]}' for j,q in enumerate(questions,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
for j,(head,_,method,a,b,res,err) in enumerate(questions,1):
 t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Chercher\n{a}\n:::\n\n::: etape Vérifier\n{b}\n:::\n'
 if j==2:t+='\n[IMAGE_2]\n'
 t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{err}\n:::\n'
t+='\n::: retenir\n- Une distance en unités dépend du nombre d’intervalles et du pas.\n- Les bornes d’un encadrement sont choisies selon la consigne, même hors de la portion visible.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
t+='\n'.join(f'{j}. {q[5]}' for j,q in enumerate(questions,1))+'\n\n===\n';out.append(t)
write('exercices.txt','\n'.join(out));write('exercices_retires.txt','')
print('Cours',len((D/'cours_373.txt').read_text(encoding='utf-8')),'caractères ; dix exercices.')
