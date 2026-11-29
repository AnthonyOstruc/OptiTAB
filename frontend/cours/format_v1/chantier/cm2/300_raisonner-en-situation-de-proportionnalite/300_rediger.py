# -*- coding: utf-8 -*-
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def write(name,t):
    for u in ['m','g','L','mm','min','euros']:
        t=t.replace('$ '+u,'$\u00a0'+u)
    (D/name).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_301.txt',r'''
Titre: Raisonner en situation de proportionnalité

<!-- optitab:1 -->
::: objectifs
- Reconnaître une situation de proportionnalité entre deux grandeurs et justifier son choix.
- Multiplier, partager ou assembler des quantités en expliquant ce que l'on fait.
- Choisir un raisonnement commode, puis résoudre des problèmes en plusieurs étapes.
:::

## I. Reconnaître une situation de proportionnalité

Trois cahiers identiques coûtent $6$ euros. **Chaque cahier garde le même prix**, quelle que soit la quantité achetée : il n'y a ni réduction, ni frais supplémentaires.

Deux lots de trois cahiers font six cahiers. Ils coûtent deux fois six euros : **deux fois plus de cahiers coûtent deux fois plus cher**. Trois lots coûteraient trois fois plus cher.

[IMAGE_1]

::: retenir Ce que l'on cherche
Dans une situation de **proportionnalité**, si l'on multiplie ou partage une quantité, la grandeur associée subit la même transformation.

On commence par nommer les deux grandeurs et lire les conditions : mêmes objets, mêmes portions, écoulement régulier… La règle doit être valable pour **toutes les quantités envisagées**.
:::

::: exemple Des objets identiques
Une pile de livres identiques est trois fois plus lourde si elle contient trois fois plus de livres. On considère la masse des livres seuls : aucun carton n'est ajouté. Le nombre de livres et leur masse totale sont proportionnels.
:::

::: attention « Cela augmente » ne suffit pas
À $6$ ans, un enfant mesure $1{,}15$ m ; à $12$ ans, il mesure $1{,}50$ m. L'âge double, mais la taille ne double pas : elle ne vaut pas $2{,}30$ m. Ici, âge et taille ne sont pas proportionnels.

Un seul contre-exemple suffit à écarter la proportionnalité. À l'inverse, une seule vérification réussie ne prouve pas que la règle reste vraie pour toutes les autres quantités.
:::

## II. Multiplier ou partager une quantité

Pour $6$ personnes, une recette demande $210$ g de semoule. On garde **la même portion par personne**.

::: methode Faire la même transformation
1. Pour $18$ personnes, il y a **trois fois plus** de personnes : on prend trois fois la masse, soit $210\times3=630$ g.
2. Pour $3$ personnes, il y a **deux fois moins** de personnes : on partage la masse en deux, soit $210\div2=105$ g.

On explique toujours le lien entre les quantités avant de calculer.
:::

::: attention Partager les deux grandeurs
Quand on divise le nombre de personnes par deux, on divise aussi la masse par deux. On ne retire pas simplement $3$ grammes parce qu'il y a trois personnes de moins.
:::

## III. Assembler des quantités connues

Au même prix au mètre, $4$ m de corde coûtent $8$ euros et $3$ m coûtent $6$ euros.

::: methode Réunir deux lots
On veut $7$ m : on peut réunir le morceau de $4$ m et celui de $3$ m.

Le prix des $7$ m est la somme des prix : $8+6=14$ euros.

Pour $11$ m, on peut réunir $4$ m, encore $4$ m et $3$ m : $8+8+6=22$ euros.
:::

[IMAGE_2]

::: retenir Une même règle pour les lots
On additionne les quantités et leurs prix **dans la même situation de proportionnalité**. Les deux morceaux doivent être vendus au même prix au mètre, sans supplément ni réduction.
:::

## IV. Choisir un chemin commode

### Utiliser un petit groupe

Une pile de $120$ feuilles identiques a une épaisseur de $18$ mm. Quelle est l'épaisseur de $150$ feuilles ? Les feuilles sont posées de la même manière, sans être comprimées différemment.

::: exemple Deux raisonnements possibles
On commence par $30$ feuilles : il y en a quatre fois moins que dans la pile de départ. Leur épaisseur est $18\div4=4{,}5$ mm.

- **Multiplier** : $150$ feuilles, c'est cinq groupes de $30$. L'épaisseur est $4{,}5\times5=22{,}5$ mm.
- **Assembler** : $150$ feuilles, c'est $120$ feuilles et $30$ feuilles. L'épaisseur est $18+4{,}5=22{,}5$ mm.

Les deux chemins conviennent. Ici, l'addition est commode ; il n'est pas nécessaire de chercher l'épaisseur d'une feuille.
:::

### Revenir à un objet quand cela aide

::: exemple Des plaques identiques
Quatre plaques identiques empilées mesurent $28$ mm d'épaisseur. Une plaque est quatre fois moins épaisse : $28\div4=7$ mm. Sept plaques mesurent donc $7\times7=49$ mm.

On a d'abord partagé un lot en quatre parts égales, puis réuni sept de ces parts. Chaque calcul garde son sens.
:::

## V. Résoudre un problème et contrôler la réponse

::: methode Garder le sens à chaque étape
1. **Comprendre** : quelles grandeurs compare-t-on ? Qu'est-ce qui reste identique ?
2. **Choisir** : double, moitié, petit groupe, un objet, assemblage…
3. **Calculer** : expliquer chaque transformation dans une phrase, avec les unités.
4. **Répondre et contrôler** : la quantité trouvée convient-elle ? Faut-il ensuite comparer un stock, une capacité ou un budget ?
:::

::: exemple Besoin exact et achat réel
On distribue $2$ bouteilles identiques pour chaque groupe de $4$ enfants. Pour $20$ enfants, cinq fois plus nombreux, il faut $2\times5=10$ bouteilles.

Si les bouteilles se vendent uniquement par paquets de $6$, il faut acheter $2$ paquets, soit $12$ bouteilles. Il restera $12-10=2$ bouteilles. **Le besoin exact** est proportionnel au nombre d'enfants ; **l'achat par paquets entiers** ajoute une autre contrainte.
:::

::: attention Frais fixes et arrondis
Acheter deux fois plus d'objets ne fait pas toujours doubler la dépense totale : un supplément fixe ou l'obligation d'acheter des paquets entiers peut changer le raisonnement. On vérifie les conditions avant d'appliquer une règle de proportionnalité.
:::

::: retenir
Je justifie la situation, puis je choisis un chemin adapté aux nombres. Je fais la même transformation sur les grandeurs associées. J'explique mes calculs en phrases et je vérifie la réponse dans le contexte.
:::
''')
write('fiche_239.txt',r'''
Titre: Raisonner en situation de proportionnalité

<!-- optitab:1 -->
::: retenir Reconnaître et justifier
Nommer les deux grandeurs et lire les conditions : objets identiques, portions identiques, débit constant… Quand on multiplie ou partage une quantité, l'autre subit la même transformation.

Un contre-exemple suffit pour dire **non**. Une seule vérification réussie ne suffit pas pour affirmer que la règle vaut toujours.
:::

::: methode Choisir un chemin
- **Multiplier ou partager** : pour $6$ personnes, $210$ g ; pour $18$ personnes, $210\times3=630$ g ; pour $3$ personnes, $210\div2=105$ g.
- **Assembler** : $4$ m coûtent $8$ euros et $3$ m coûtent $6$ euros au même prix au mètre ; $7$ m coûtent $8+6=14$ euros.
- **Petit groupe** : $120$ feuilles font $18$ mm ; $30$ feuilles font $4{,}5$ mm ; $150$ feuilles font $18+4{,}5=22{,}5$ mm.
- **Un objet**, si cela aide : $4$ plaques font $28$ mm ; une fait $7$ mm, sept font $49$ mm.
:::

::: attention
« Les deux augmentent » n'est pas une justification. Âge et taille ne sont pas proportionnels. Attention aux frais fixes, aux réductions et aux achats par paquets entiers.
:::

::: retenir Répondre
Expliquer les transformations, donner l'unité, puis vérifier le stock, la capacité ou le budget. Distinguer le besoin exact de la quantité réellement achetée.
:::
''')
EX=[]
def nl(t):return t.replace(r'\n','\n')
def ex(eid,title,diff,intro,qs,cor,sol,err):
    b=f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro}\n\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
    for i,(title,meth,steps,res) in enumerate(cor,1):
        b+=f'\n## Question {i} : {title}\n\n::: methode\n{meth}\n:::\n'
        for t,c in steps:b+=f'\n::: etape {t}\n{c}\n:::\n'
        b+=f'\n::: resultat\n{res}\n:::\n'
    b+=f'\n::: attention Erreur fréquente\n{err}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(sol,1));EX.append(b)

ex(4032,'Découverte - Quelles situations conviennent ?','easy',r'Pour chaque situation, nommer les deux grandeurs, puis justifier la réponse en phrases.',[
r'Des carnets identiques coûtent toujours $2$ euros chacun, sans réduction ni supplément. Le prix total est-il proportionnel au nombre de carnets ?',r'Un enfant mesure $1$ m à $5$ ans et $1{,}40$ m à $10$ ans. La taille est-elle proportionnelle à l’âge ?',r'Une livraison coûte $4$ euros fixes, puis $2$ euros par colis. Le prix total est-il proportionnel au nombre de colis ?'],[
('Des carnets au même prix','Lire la règle annoncée pour toutes les quantités.',[('Deux grandeurs et une règle',r'On compare le nombre de carnets et le prix total. Chaque carnet coûte le même prix, sans autre paiement. Deux fois plus de carnets coûtent deux fois plus ; trois fois plus coûtent trois fois plus. Par exemple, trois carnets coûtent $3\times2=6$ euros et six coûtent $6\times2=12$ euros.')],r'**Oui**, le prix total est proportionnel au nombre de carnets, car chaque carnet garde le même prix.'),
('L’âge et la taille','Chercher un doublement qui ne fonctionne pas.',[('Comparer',r'On compare l’âge et la taille. $10=5\times2$ : l’âge double. Si la taille doublait aussi, elle serait de $1\times2=2$ m. Or elle est de $1{,}40$ m.')],r'**Non** : l’âge double, mais la taille ne double pas.'),
('Une livraison avec frais fixes','Comparer les prix d’un et de deux colis.',[('Calculer deux prix',r'Un colis coûte $4+2=6$ euros. Deux colis coûtent $4+(2\times2)=8$ euros. Si le prix doublait, il serait de $6\times2=12$ euros. Or $8\ne12$.')],r'**Non**, le prix total n’est pas proportionnel au nombre de colis : les frais fixes ne doublent pas.')],
[r'Oui : nombre de carnets et prix total, même prix par carnet.',r'Non : âge doublé, taille non doublée.',r'Non : $6$ euros pour un colis, $8$ euros pour deux, au lieu de $12$ euros.'],r'Le fait que deux grandeurs augmentent ensemble ne suffit pas. Il faut lire la règle ou donner un contre-exemple précis.')

ex(4033,'Découverte - Garder les mêmes portions','easy',nl(r'Pour $4$ personnes, une recette demande $180$ g de farine. On garde la même portion par personne.\n\n[IMAGE_1]'),[
r'Quelle masse de farine faut-il pour $8$ personnes ?',r'Quelle masse faut-il pour $12$ personnes ?',r'Quelle masse faut-il pour $2$ personnes ?'],[
('Doubler les portions','Deux fois plus de personnes demandent deux fois plus de farine.',[('Doubler les deux grandeurs',r'$8=4\times2$. On prépare deux fois la recette : $180\times2=360$ g.')],r'Pour $8$ personnes, il faut **$360$ g** de farine.'),
('Tripler les portions','Trois fois plus de personnes demandent trois fois plus de farine.',[('Tripler les deux grandeurs',r'$12=4\times3$. La masse est $180\times3=540$ g.')],r'Pour $12$ personnes, il faut **$540$ g**.'),
('Prendre la moitié','Deux personnes forment la moitié du groupe de quatre.',[('Partager en deux',nl(r'$4\div2=2$. La farine doit aussi être partagée en deux : $180\div2=90$ g.\n\n[IMAGE_2]'))],r'Pour $2$ personnes, il faut **$90$ g**.')],
[r'$360$ g.',r'$540$ g.',r'$90$ g.'],r'On ne retire pas deux grammes parce qu’il y a deux personnes de moins. On partage la masse comme le nombre de personnes.')

ex(4035,'Découverte - Réunir des morceaux','easy',nl(r'Un magasin vend une même corde au même prix au mètre, sans frais ni réduction. Un morceau de $3$ m coûte $6$ euros ; un morceau de $5$ m coûte $10$ euros.\n\n[IMAGE_1]'),[
r'Quel est le prix de $8$ m ? Expliquer comment réunir deux morceaux connus.',r'Quel est le prix de $13$ m ? Utiliser des morceaux de $3$ m et de $5$ m.'],[
('Assembler trois mètres et cinq mètres','Additionner les longueurs et leurs prix.',[('Réunir deux morceaux',r'$3+5=8$ m. Au même prix au mètre, le prix de l’ensemble est $6+10=16$ euros.')],r'**$8$ m coûtent $16$ euros.**'),
('Composer treize mètres','Réunir deux morceaux de cinq mètres et un de trois mètres.',[('Réunir trois morceaux',nl(r'$5+5+3=13$ m. Le prix est $10+10+6=26$ euros.\n\n[IMAGE_2]'))],r'**$13$ m coûtent $26$ euros.**')],
[r'$16$ euros.',r'$26$ euros.'],r'On additionne des prix pour des morceaux vendus selon la même règle. On ne mélange pas les mètres et les euros dans une addition.')

ex(4036,'Entraînement - Une plaque puis cinq','medium',nl(r'Trois plaques identiques empilées, sans espace entre elles, ont une épaisseur totale de $21$ mm. On veut connaître l’épaisseur de cinq plaques.\n\n[IMAGE_1]'),[
r'Quelle est l’épaisseur d’une plaque ? Expliquer pourquoi ce passage est utile.',r'Quelle est l’épaisseur de cinq plaques ? Vérifier que la réponse convient.'],[
('Partager le lot en trois','Les trois plaques ont la même épaisseur.',[('Trouver une part',r'Une plaque est trois fois moins épaisse que la pile de trois : $21\div3=7$ mm. Passer de trois plaques à cinq ne correspond ni à un double, ni à un triple ; revenir à une plaque fournit un lot facile à répéter.')],r'Une plaque mesure **$7$ mm** d’épaisseur.'),
('Réunir cinq plaques','Prendre cinq fois l’épaisseur d’une seule plaque.',[('Multiplier et contrôler',nl(r'$7\times5=35$ mm. On retrouve bien $7\times3=21$ mm pour les trois plaques de départ ; cinq plaques doivent être plus épaisses que trois.\n\n[IMAGE_2]'))],r'Cinq plaques mesurent **$35$ mm** d’épaisseur.')],
[r'$7$ mm ; une plaque est un lot commode à répéter.',r'$35$ mm ; le contrôle de trois plaques redonne $21$ mm.'],r'Le calcul $21+2=23$ serait faux : ajouter deux plaques ne signifie pas ajouter deux millimètres.')

ex(4039,'Entraînement - Un doublement ne suffit pas','medium',r'Une boutique affiche : « $3$ cahiers pour $6$ euros ; $6$ cahiers pour $12$ euros ; $9$ cahiers pour $17$ euros. » Elle ne donne aucune autre règle de prix. Inès affirme : « Le nombre de cahiers a doublé et le prix aussi : tous les prix sont donc proportionnels. »',[
r'Le passage de trois à six cahiers est-il compatible avec la proportionnalité ? Cela suffit-il pour valider tous les tarifs ?',r'Utiliser le lot de neuf cahiers pour décider si le tarif affiché est proportionnel au nombre de cahiers.'],[
('Examiner le doublement','Distinguer une vérification réussie d’une règle générale.',[('Vérifier puis limiter la conclusion',r'$6=3\times2$ et $12=6\times2$ : ce doublement fonctionne. Mais il ne dit rien à lui seul sur les autres quantités. La même règle doit être vraie pour toutes les quantités envisagées.')],r'**Oui**, les deux premiers lots sont compatibles. **Non**, cela ne suffit pas pour valider tout le tarif.'),
('Tester le troisième lot','Neuf cahiers représentent trois fois le premier lot.',[('Chercher le prix attendu',r'$9=3\times3$. Un prix proportionnel donnerait $6\times3=18$ euros. Le tarif affiche $17$ euros, et $17\ne18$.')],r'**Le tarif affiché n’est pas proportionnel** au nombre de cahiers. Inès conclut trop vite.')],
[r'Oui pour le doublement ; non pour une conclusion sur tous les tarifs.',r'Non : neuf cahiers devraient coûter $18$ euros, mais coûtent $17$ euros.'],r'Une liste de prix ne garantit pas une règle valable pour toutes les quantités. Ici, un seul contre-exemple suffit à rejeter le tarif proportionnel.')

ex(4042,'Entraînement - Deux chemins pour une pile','medium',nl(r'Une pile de $160$ feuilles identiques a une épaisseur de $24$ mm. Les feuilles sont empilées de la même manière, sans compression différente. On cherche l’épaisseur de $200$ feuilles.\n\n[IMAGE_1]'),[
r'Trouver l’épaisseur de $40$ feuilles en expliquant le partage.',r'Lina réunit cinq petits lots de $40$ feuilles. Trouver l’épaisseur de sa pile.',r'Samir réunit la pile de $160$ feuilles et un lot de $40$ feuilles. Trouver l’épaisseur, puis comparer les deux méthodes.'],[
('Trouver un petit lot','Quarante feuilles représentent le quart de cent soixante feuilles.',[('Partager en quatre',r'$160\div4=40$. L’épaisseur est donc quatre fois plus petite : $24\div4=6$ mm.')],r'**$40$ feuilles ont une épaisseur de $6$ mm.**'),
('La méthode de Lina','Multiplier les deux quantités du petit lot par cinq.',[('Assembler cinq lots identiques',r'$40\times5=200$ feuilles. L’épaisseur est $6\times5=30$ mm.')],r'La pile de Lina mesure **$30$ mm**.'),
('La méthode de Samir et le choix','Additionner deux lots connus, puis comparer le travail demandé.',[('Assembler les deux piles',nl(r'$160+40=200$ feuilles. Leur épaisseur est $24+6=30$ mm.\n\n[IMAGE_2]')),('Comparer les procédures',r'Lina a partagé puis multiplié ; Samir a partagé puis additionné. Les deux méthodes gardent la même épaisseur pour chaque feuille. Ici, $24+6$ est très simple, mais $6\times5$ l’est aussi : les deux choix sont commodes. Il n’est pas nécessaire de calculer l’épaisseur d’une feuille.')],r'**$200$ feuilles mesurent $30$ mm. Les deux méthodes sont correctes** ; on choisit celle dont on fait facilement les calculs.')],
[r'$6$ mm.',r'$30$ mm, par $6\times5$.',r'$30$ mm, par $24+6$ ; les deux chemins conviennent.'],r'On ne choisit pas une méthode parce qu’elle est toujours obligatoire. On cherche un chemin qui garde le sens et utilise des nombres commodes.')

ex(4048,'Problème - Un achat et ses frais fixes','medium',nl(r'Six carnets identiques coûtent $15$ euros. Chaque carnet garde le même prix. Une commande ajoute aussi $4$ euros de livraison, quelle que soit la quantité. Léa veut $10$ carnets et possède $30$ euros.\n\n[IMAGE_1]'),[
r'Calculer le prix des dix carnets seuls, en passant par deux carnets.',r'Calculer la dépense totale et la somme qui restera à Léa.',r'Le prix des carnets seuls et la dépense avec livraison sont-ils tous les deux proportionnels au nombre de carnets ? Justifier.'],[
('Trouver le prix des carnets','Partager le lot de six en trois, puis répéter le petit lot.',[('Deux carnets puis dix',r'$6\div3=2$ carnets, donc $15\div3=5$ euros pour deux carnets. Dix carnets forment cinq lots de deux : $5\times5=25$ euros.')],r'Les dix carnets coûtent **$25$ euros**.'),
('Ajouter les frais et contrôler le budget','Les frais de livraison s’ajoutent une seule fois à la commande.',[('Calculer le total et le reste',nl(r'$25+4=29$ euros. Comme $29<30$, le budget suffit. Il restera $30-29=1$ euro.\n\n[IMAGE_2]'))],r'La dépense est de **$29$ euros** ; il restera **$1$ euro**.'),
('Distinguer les deux situations','Le prix fixe par carnet permet la proportionnalité, mais le supplément fixe change le total.',[('Tester un doublement',r'Six carnets coûtent $15$ euros et douze coûtent $15\times2=30$ euros : les prix des carnets doublent. Avec livraison, les totaux sont $15+4=19$ euros et $30+4=34$ euros. Or le double de $19$ est $38$, pas $34$.')],r'**Carnets seuls : oui. Total avec livraison : non.**')],
[r'$25$ euros.',r'$29$ euros ; $1$ euro reste.',r'Carnets seuls : oui ; avec livraison : non, car $34\ne38$.'],r'On ne multiplie pas les frais fixes quand on multiplie le nombre de carnets d’une seule commande.')

ex(4045,'Problème - Utiliser le stock de riz','medium',nl(r'Pour $6$ personnes, on prépare $240$ g de riz sec. Les portions restent identiques. On dispose de $840$ g de riz.\n\n[IMAGE_1]'),[
r'Quelle masse faut-il pour $15$ personnes ? Passer par un groupe de trois personnes.',r'Quelle masse reste-t-il après ce repas ?',r'Combien de personnes supplémentaires peut-on servir avec tout le riz restant ? Combien cela fait-il de personnes en tout ?'],[
('Prévoir quinze portions','Partager la recette en deux pour obtenir trois portions, puis multiplier par cinq.',[('Trois personnes puis quinze',r'$6\div2=3$ personnes et $240\div2=120$ g. Quinze personnes font cinq groupes de trois : $3\times5=15$ ; il faut $120\times5=600$ g.')],r'Il faut **$600$ g** de riz pour $15$ personnes.'),
('Calculer le stock restant','Retirer la masse utilisée de la masse disponible.',[('Soustraire',r'$840-600=240$ g.')],r'Il reste **$240$ g** de riz.'),
('Revenir aux personnes','Reconnaître dans le reste un groupe déjà connu.',[('Retrouver les portions',nl(r'Les $240$ g restants correspondent exactement à la recette pour $6$ personnes. On peut donc servir $6$ personnes de plus : $15+6=21$ personnes au total. Vérification : $600+240=840$ g.\n\n[IMAGE_2]'))],r'On sert **$6$ personnes supplémentaires**, soit **$21$ personnes en tout**, sans riz restant.')],
[r'$600$ g.',r'$240$ g.',r'$6$ de plus, soit $21$ en tout.'],r'Un résultat en grammes ne répond pas directement à une question sur le nombre de personnes. Il faut relier le reste aux portions connues.')

ex(4051,'Problème - Le robinet fait une pause','medium',nl(r'Un robinet fournit $12$ L en $3$ minutes. Son débit est constant lorsqu’il est ouvert. Il reste ouvert $6$ minutes, est fermé pendant $2$ minutes sans aucun écoulement, puis est rouvert pendant $1{,}5$ minute au même débit.\n\n[IMAGE_1]'),[
r'Quel volume est fourni pendant les six premières minutes ?',r'Quel volume est fourni après la pause ? Quel volume a été fourni en tout ?',r'Calculer le temps total écoulé et le temps d’ouverture. Le volume est-il proportionnel au temps total incluant la pause ? Expliquer.'],[
('Avant la pause','Six minutes représentent deux fois la durée de référence.',[('Doubler la durée d’ouverture',r'$6=3\times2$ ; le volume est $12\times2=24$ L.')],r'Avant la pause, le robinet a fourni **$24$ L**.'),
('Après la pause et au total','Une minute et demie représente la moitié de trois minutes ; le robinet fermé ne fournit rien.',[('Prendre la moitié puis additionner',nl(r'$3\div2=1{,}5$ minute. Le volume fourni après la pause est $12\div2=6$ L. Pendant les deux minutes de fermeture, le volume fourni est nul. Le total est $24+6=30$ L.\n\n[IMAGE_2]'))],r'Après la pause : **$6$ L**. En tout : **$30$ L**.'),
('Choisir la bonne durée','Seul le temps où le robinet coule permet le raisonnement de proportionnalité.',[('Deux durées différentes',r'Le temps écoulé est $6+2+1{,}5=9{,}5$ minutes. Le temps d’ouverture est $6+1{,}5=7{,}5$ minutes.'),('Un contre-exemple',r'Après $6$ minutes écoulées, on a $24$ L ; après $8$ minutes écoulées, on a encore $24$ L, car la pause n’a rien ajouté. À débit toujours constant et sans fermeture, les deux minutes supplémentaires auraient ajouté de l’eau.')],r'**$9{,}5$ min écoulées, dont $7{,}5$ min d’ouverture.** Le volume est proportionnel au temps d’ouverture, **pas au temps total avec pause**.')],
[r'$24$ L.',r'$6$ L après la pause ; $30$ L au total.',r'$9{,}5$ min écoulées, $7{,}5$ min d’ouverture ; seul le temps d’ouverture convient.'],r'« Débit constant » concerne les périodes où le robinet est ouvert. Une pause sans écoulement ne peut pas être comptée comme un temps d’ouverture.')

ex(4052,'Synthèse - Préparer les bouteilles de la sortie','hard',nl(r'Pour une sortie, on prévoit $2$ bouteilles d’eau identiques pour $5$ enfants, avec la même quantité par enfant. Il y a $35$ enfants. Les bouteilles se vendent uniquement par paquets de $6$, à $9$ euros le paquet. Le budget est de $30$ euros.\n\n[IMAGE_1]'),[
r'Combien de bouteilles faut-il exactement pour les enfants ?',r'Combien de paquets faut-il acheter au minimum ? Combien de bouteilles resteront après la distribution ?',r'Le budget suffit-il ? Quelle somme restera-t-il ?',r'Pour $10$ enfants, il faudrait $4$ bouteilles, donc un paquet suffit. Comparer avec $5$ enfants pour expliquer pourquoi le nombre de paquets achetés n’est pas proportionnel au nombre d’enfants.'],[
('Calculer le besoin exact','Trente-cinq enfants forment sept groupes de cinq.',[('Multiplier les deux quantités',r'$35=5\times7$. Le besoin est donc $2\times7=14$ bouteilles.')],r'Le besoin exact est de **$14$ bouteilles**.'),
('Acheter des paquets entiers','Comparer les nombres de bouteilles de deux et trois paquets au besoin.',[('Trouver le minimum',r'Deux paquets contiennent $6\times2=12$ bouteilles : c’est trop peu, car $12<14$. Trois paquets contiennent $6\times3=18$ bouteilles : cela suffit, car $18\geq14$. Il restera $18-14=4$ bouteilles.')],r'Il faut acheter **$3$ paquets**, soit **$18$ bouteilles** ; **$4$ bouteilles resteront**.'),
('Vérifier le budget','Calculer la dépense pour les paquets réellement achetés.',[('Payer les trois paquets',nl(r'$9\times3=27$ euros. $27<30$ : le budget suffit. Il restera $30-27=3$ euros.\n\n[IMAGE_2]'))],r'**Oui**, la dépense est de **$27$ euros** ; il restera **$3$ euros**.'),
('Distinguer besoin et achat','Doubler les enfants double le besoin, mais pas toujours les paquets nécessaires.',[('Comparer cinq et dix enfants',r'Pour $5$ enfants, le besoin est de $2$ bouteilles et un paquet suffit. Pour $10$ enfants, le besoin double à $4$ bouteilles et un seul paquet suffit encore. Le nombre de paquets n’a pas doublé.')],r'**Le besoin exact est proportionnel, mais le nombre de paquets achetés ne l’est pas** : il passe ici d’un paquet à un paquet quand le nombre d’enfants double.')],
[r'$14$ bouteilles.',r'$3$ paquets ; $4$ bouteilles resteront.',r'Oui : $27$ euros ; $3$ euros resteront.',r'Pour $5$ comme pour $10$ enfants, un paquet suffit : le nombre de paquets n’est pas proportionnel.'],r'On calcule d’abord le besoin exact, puis on respecte la vente par paquets entiers. Le prix à payer dépend des paquets achetés, pas seulement des bouteilles distribuées.')

write('exercices.txt','\n\n===\n\n'.join(EX))
kept={4032,4033,4035,4036,4039,4042,4048,4045,4051,4052}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
raisons={4034:'Partages d’un achat repris dans 4048, avec budget et frais fixes.',4038:'Variante de repas remplacée par 4045, qui interprète aussi le stock restant.',4037:'Débit régulier repris dans 4051, avec distinction ouverture et pause.',4040:'Double, triple et moitié déjà couverts par 4033.',4041:'Variante de partage d’un achat reprise dans 4048.',4043:'Passage par un objet identique déjà travaillé dans 4036.',4044:'Variante de débit régulier reprise dans 4051.',4049:'Assemblages déjà couverts par 4035 et comparaison de procédures dans 4042.',4047:'Variante de recette déjà couverte par 4033.',4046:'Reconnaissance déjà couverte par 4032 et contre-exemple de tarif dans 4039.',4050:'Passage par un objet identique déjà travaillé dans 4036.'}
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — {raisons[e['id']]}" for e in meta['exercices'] if e['id'] not in kept))
print('300 : cours, fiche et dix exercices écrits.')
