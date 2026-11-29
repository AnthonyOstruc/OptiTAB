# -*- coding: utf-8 -*-
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def write(n,t):
    for unite in ['m','L','euros']:
        t=t.replace('$ '+unite,'$\u00a0'+unite)
    (D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_299.txt',r'''
Titre: Diviser et interpréter le quotient

<!-- optitab:1 -->
::: objectifs
- Comprendre une division comme un partage ou une recherche de groupes.
- Poser une division par un entier de $1$ à $9$, sans oublier les zéros du quotient.
- Vérifier le quotient et le reste, puis interpréter la réponse.
- Poursuivre un partage d'un entier jusqu'au dixième ou au centième pour obtenir un quotient exact.
:::

## I. Partager ou former des groupes ?

On partage **$37$ jetons entre $5$ enfants**, en donnant autant de jetons à chacun. Chaque enfant en reçoit $7$ et il reste $2$ jetons.

[IMAGE_1]

Si l'on range plutôt **$37$ jetons par paquets de $5$**, on obtient $7$ paquets complets et il reste $2$ jetons. Le calcul est le même ; ce que l'on compte change.

::: definition Les mots de la division euclidienne
$$37=5\times7+2$$
- $37$ est le **dividende** : la quantité de départ.
- $5$ est le **diviseur** : le nombre de parts ou la taille d'un groupe.
- $7$ est le **quotient entier** : la taille de chaque part ou le nombre de groupes complets.
- $2$ est le **reste** : ce qui n'a pas pu être réparti.

Le diviseur ne peut pas être $0$. Le reste est positif ou nul et **strictement plus petit que le diviseur**.
:::

::: propriete Deux contrôles indispensables
**Dividende = diviseur × quotient entier + reste**, et **$0\leq\text{reste}<\text{diviseur}$**.

Une égalité juste ne suffit pas si le reste permet encore de former un groupe.
:::

::: exemple Interpréter selon la question
Avec $230$ œufs et des boîtes de $6$ : $230=6\times38+2$.

On peut remplir **$38$ boîtes** et il reste **$2$ œufs**. Pour transporter **tous** les œufs, il faut **$39$ boîtes**, dont une incomplète. S'il n'y avait aucun reste, on n'ajouterait pas de boîte.
:::

## II. Poser une division en respectant les rangs

::: methode Avant de poser : estimer
Pour $1\,258\div6$, $1\,200\div6=200$. Le quotient doit donc être proche de $200$. Un résultat proche de $20$ serait trop petit.
:::

::: exemple Diviser $1\,258$ par $6$
1. Les $12$ centaines se partagent en $2$ centaines par part : $6\times2=12$, reste $0$ centaine.
2. On traite les $5$ dizaines. Il n'y a pas assez pour donner une dizaine à chacune des six parts : on écrit **$0$ au rang des dizaines du quotient**. Les $5$ dizaines restent à partager.
3. On les échange en $50$ unités et on prend les $8$ unités : cela donne $58$ unités. Chaque part reçoit $9$ unités ; $6\times9=54$, et il reste $58-54=4$ unités.

[IMAGE_2]

Le quotient entier est $209$, le reste est $4$.
:::

::: methode Contrôler le résultat
$$6\times209=1\,254$$
$$1\,254+4=1\,258$$
Le reste vérifie $0\leq4<6$. Le quotient $209$ est cohérent avec l'estimation proche de $200$.
:::

::: attention Un rang vide s'écrit zéro
Omettre le zéro transformerait $209$ en $29$. On traite chaque rang, même s'il ne fournit aucune dizaine, centaine ou unité au quotient.
:::

## III. Continuer un partage exact dans les décimaux

Un ruban de **$23$ mètres** doit être partagé en **$4$ morceaux égaux**, sans perte. Une longueur peut être partagée plus finement qu'en mètres entiers.

::: methode Passer des unités aux dixièmes, puis aux centièmes
1. $23=4\times5+3$ : chaque morceau reçoit $5$ mètres, mais il reste $3$ mètres.
2. Échanger les $3$ unités restantes contre **$30$ dixièmes**. On commence à écrire les dixièmes au quotient : on place donc la **virgule après ses unités**.
3. $30=4\times7+2$ : chaque morceau reçoit $7$ dixièmes de mètre. Il reste $2$ dixièmes.
4. Échanger ces $2$ dixièmes contre **$20$ centièmes**. Comme $20=4\times5$, chaque morceau reçoit encore $5$ centièmes. Le reste devient $0$ : le partage est exact.

[IMAGE_3]

$$23\div4=5{,}75$$
Chaque morceau mesure **$5{,}75$ m**. On vérifie : $5{,}75\times4=23$.
:::

::: remarque Les zéros ajoutés ne changent pas la quantité
$23$ unités font $23{,}00$ unités. Les zéros ajoutés dans la potence permettent de traiter les dixièmes et les centièmes après les unités. Ils n'ajoutent aucune longueur.

Dans ce chapitre, les dividendes sont des **entiers** d'au plus cinq chiffres ; les diviseurs sont des entiers de $1$ à $9$. Les quotients décimaux demandés sont **exacts**, avec un reste nul au plus tard au centième.
:::

## IV. Choisir une réponse qui a du sens

::: exemple S'arrêter dès que le reste est nul
Pour partager $48$ mètres en $5$ morceaux : $48=5\times9+3$. Les $3$ mètres restants donnent $30$ dixièmes ; $30=5\times6$, sans reste.

Ainsi $48\div5=9{,}6$ : chaque morceau mesure $9{,}6$ m. Le contrôle donne $9{,}6\times5=48$. Ici, on s'arrête au **dixième**.
:::

::: methode Se poser trois questions
1. **Que compte le quotient ?** Des objets par personne, des groupes, des mètres par morceau…
2. **Que devient le reste ?** On le garde à part, on prévoit un contenant de plus ou on poursuit le partage si la grandeur le permet.
3. **Quel contrôle convient ?** Pour un quotient entier : produit plus reste, avec $0\leq\text{reste}<\text{diviseur}$. Pour un quotient décimal exact : quotient × diviseur = dividende, sans reste.
:::

::: attention Le reste n'est pas un chiffre après la virgule
Dans $23=4\times5+3$, le reste $3$ représente **trois unités encore à partager**, pas trois dixièmes pour chaque part. Le quotient exact est $5{,}75$, pas $5{,}3$.

On ne découpe pas un jeton ou une personne. Une longueur, une somme en euros ou un volume peuvent être partagés plus finement selon la situation.
:::

::: retenir
J'estime avant de calculer. Je respecte les rangs et les zéros du quotient. Je contrôle le calcul et le reste, puis j'écris une phrase qui répond à la question avec la bonne unité.
:::
''')
write('fiche_237.txt',r'''
Titre: Diviser et interpréter le quotient

<!-- optitab:1 -->
::: retenir Division euclidienne
**Dividende = diviseur × quotient entier + reste.**

Le diviseur est non nul. Le reste vérifie **$0\leq\text{reste}<\text{diviseur}$**.

$37=5\times7+2$ : dividende $37$, diviseur $5$, quotient entier $7$, reste $2$.
:::

::: methode Poser et contrôler
Estimer, puis partager de gauche à droite en respectant les rangs. Écrire un **zéro au quotient** quand le rang traité ne fournit aucune part.

$1\,258=6\times209+4$ ; $0\leq4<6$.

Vérification : $6\times209+4=1\,258$.
:::

::: methode Poursuivre un partage exact
Échanger le reste en dixièmes, puis si besoin en centièmes. Placer la virgule au quotient lorsqu'on commence les dixièmes.

$23\div4=5{,}75$ : trois unités restantes donnent trente dixièmes ; les deux dixièmes encore restants donnent vingt centièmes. Le reste final est nul.

Contrôle : $5{,}75\times4=23$.
:::

::: methode Interpréter
- **Objets entiers par personne** : quotient entier et reste à part.
- **Groupes complets** : quotient entier.
- **Tout ranger** : un contenant de plus si le reste n'est pas nul.
- **Mesure exacte d'une part** : poursuivre si la grandeur le permet.
:::

::: attention
Le reste $3$ dans $23=4\times5+3$ n'est pas un chiffre à écrire après la virgule. Je précise toujours ce que le quotient compte et ce que devient le reste.
:::
''')
EX=[]
def nl(s):return s.replace(r'\n','\n')
def ex(eid,title,diff,intro,qs,cor,sol,attention):
    b=f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro}\n\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
    for i,(titre,meth,etapes,result) in enumerate(cor,1):
        b+=f'\n## Question {i} : {titre}\n\n::: methode\n{meth}\n:::\n'
        for t,c in etapes:b+=f'\n::: etape {t}\n{c}\n:::\n'
        b+=f'\n::: resultat\n{result}\n:::\n'
    b+=f'\n::: attention Erreur fréquente\n{attention}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(sol,1));EX.append(b)

ex(3990,'Découverte - Partager ou faire des paquets','easy',nl(r'On a $23$ jetons indivisibles.\n\n[IMAGE_1]'),[
r'On les partage entre $4$ enfants, avec autant de jetons pour chacun. Combien chacun reçoit-il de jetons ? Combien en reste-t-il ?',r'On reprend les $23$ jetons et on forme des paquets de $4$. Combien obtient-on de paquets complets ? Quel est le reste ?',r'Écrire l’égalité de division et nommer le dividende, le diviseur, le quotient entier et le reste. Vérifier le reste.'],[
('Partager entre quatre enfants','Chercher combien de groupes de quatre permettent de donner un jeton à chaque enfant.',[('Utiliser les multiples de quatre',r'$4\times5=20$ et $4\times6=24$. On peut donner $5$ jetons à chacun, car $20<23<24$. Il reste $23-20=3$ jetons.')],r'Chaque enfant reçoit **$5$ jetons** ; il reste **$3$ jetons**.'),
('Former des paquets de quatre','Chercher combien de fois quatre jetons sont contenus dans le stock.',[('Comparer les deux sens',nl(r'$5$ paquets de $4$ utilisent $5\times4=20$ jetons. Les $3$ jetons restants ne suffisent pas pour un paquet de plus.\n\n[IMAGE_2]'))],r'On obtient **$5$ paquets complets**, avec **$3$ jetons à part**. Ici le quotient compte des paquets, pas des jetons par enfant.'),
('Nommer et contrôler','Lire l’égalité, puis comparer le reste au diviseur.',[('Vérifier les deux conditions',r'$4\times5+3=20+3=23$. Le reste vérifie $0\leq3<4$ : on ne peut pas faire un groupe de plus.')],r'**$23=4\times5+3$.** Dividende **$23$**, diviseur **$4$**, quotient entier **$5$**, reste **$3$**.')],
[r'$5$ jetons chacun et $3$ restants.',r'$5$ paquets et $3$ jetons à part.',r'$23=4\times5+3$ ; $23$, $4$, $5$, $3$ ; $0\leq3<4$.'],r'Le même calcul peut compter des parts différentes. La phrase de réponse doit dire ce que représente le quotient.')

ex(3991,'Découverte - Un zéro au milieu du quotient','easy',nl(r'On veut effectuer la division euclidienne de $3\,618$ par $9$. La potence est à compléter.\n\n[IMAGE_1]'),[
r'Poser la division en expliquant les centaines, les dizaines et les unités du quotient. Écrire l’égalité et contrôler le reste.',r'Léa a oublié un chiffre et propose $42$. Expliquer pourquoi son quotient ne convient pas.'],[
('Respecter tous les rangs','Traiter chaque rang, même lorsqu’il ne donne aucune dizaine au quotient.',[('Les centaines',r'Les $36$ centaines se partagent en $4$ centaines par part : $9\times4=36$, reste $0$ centaine.'),('Les dizaines',r'Il n’y a qu’une dizaine. On ne peut pas donner une dizaine à chacune des neuf parts : on écrit $0$ au rang des dizaines du quotient et on garde cette dizaine.'),('Les unités',nl(r'Cette dizaine fait $10$ unités. Avec les $8$ unités, on obtient $18$ unités : $9\times2=18$, reste $0$.\n\n[IMAGE_2]')),('Contrôler',r'$9\times402=3\,618$ et $0\leq0<9$.')],r'Quotient **$402$**, reste **$0$** : **$3\,618=9\times402+0$.**'),
('Repérer le rang oublié','Le zéro conserve la place des dizaines.',[('Comparer et vérifier',r'$402$ contient quatre centaines et deux unités. $42$ contient seulement quatre dizaines et deux unités. Le contrôle donne $9\times42=378$, bien inférieur à $3\,618$.')],r'**$42$ est faux.** Léa a oublié le zéro des dizaines : il faut **$402$**.')],
[r'$402$, reste $0$ ; $3\,618=9\times402+0$.',r'Le zéro des dizaines manque ; $9\times42=378$.'],r'Quand on abaisse un chiffre insuffisant, on ne saute pas ce rang du quotient : on écrit zéro.')

ex(3993,'Découverte - Du reste au partage exact','easy',nl(r'Un ruban de $27$ m doit être coupé en $4$ morceaux de même longueur, sans perte. On néglige l’épaisseur des coupes.\n\n[IMAGE_1]'),[
r'Effectuer la division euclidienne de $27$ par $4$. Que représente le reste dans ce problème ?',r'Poursuivre la division pour donner la longueur exacte d’un morceau. Expliquer les échanges et la virgule, puis vérifier.'],[
('Commencer en mètres entiers','Chercher les multiples de quatre qui entourent vingt-sept.',[('Partager les unités',r'$4\times6=24$ et $4\times7=28$. On donne $6$ mètres à chaque morceau ; il reste $27-24=3$ mètres à répartir. Le reste vérifie $0\leq3<4$.')],r'**$27=4\times6+3$.** Quotient entier **$6$**, reste **$3$ m** encore à partager.'),
('Poursuivre aux dixièmes puis aux centièmes','Une longueur peut être partagée plus finement qu’en mètres entiers.',[('Les dixièmes',r'Les $3$ unités restantes deviennent $30$ dixièmes. On place la virgule après le $6$ du quotient. $30=4\times7+2$ : chaque morceau reçoit $7$ dixièmes de mètre ; il reste $2$ dixièmes.'),('Les centièmes',nl(r'Ces $2$ dixièmes deviennent $20$ centièmes. $20=4\times5$ : chaque morceau reçoit $5$ centièmes, reste $0$.\n\n[IMAGE_2]')),('Contrôler le partage exact',r'$6{,}75\times4=27$. Les quatre morceaux reconstituent toute la longueur.')],r'**$27\div4=6{,}75$.** Chaque morceau mesure **$6{,}75$ m**, sans reste.')],
[r'$27=4\times6+3$ ; reste $3$ m.',r'$6{,}75$ m par morceau ; $6{,}75\times4=27$.'],r'Le reste de trois mètres doit encore être partagé entre quatre morceaux : ce n’est pas trois dixièmes pour chacun.')

ex(3997,'Entraînement - Estimer avant de poser','medium',nl(r'Un entrepôt répartit $59\,437$ objets indivisibles entre $6$ rayons, aussi équitablement que possible.\n\n[IMAGE_1]'),[
r'Le nombre d’objets par rayon sera-t-il proche de $100$, de $1\,000$ ou de $10\,000$ ? Justifier sans poser la division.',r'Effectuer la division euclidienne et donner la répartition. Contrôler l’égalité et la condition sur le reste.'],[
('Choisir un ordre de grandeur','Remplacer la quantité par un nombre proche facile à partager.',[('Utiliser soixante mille',r'$59\,437$ est proche de $60\,000$ et $60\,000\div6=10\,000$. On attend donc environ dix mille objets par rayon.')],r'Le quotient est proche de **$10\,000$**.'),
('Calculer et interpréter','Poser par rangs, puis préciser ce qui reste hors de la répartition égale.',[('Dizaines de milliers et milliers',r'On prend les $59$ milliers : $6\times9=54$, reste $5$ milliers. Avec les $4$ centaines, cela fait $54$ centaines : $6\times9=54$, reste $0$ centaine.'),('Dizaines et unités',nl(r'Il y a $3$ dizaines : on écrit $0$ dizaine au quotient. Les $3$ dizaines et les $7$ unités font $37$ unités : $6\times6=36$, reste $1$.\n\n[IMAGE_2]')),('Contrôler',nl(r'$6\times9\,906=59\,436$.\n\n$59\,436+1=59\,437$ ; $0\leq1<6$. Le résultat est bien proche de dix mille.'))],r'Chaque rayon reçoit **$9\,906$ objets** ; **$1$ objet reste à part**. **$59\,437=6\times9\,906+1$.**')],
[r'Proche de $10\,000$.',r'$9\,906$ objets par rayon et $1$ à part ; $59\,437=6\times9\,906+1$.'],r'Estimer ne donne pas le résultat exact. Le contrôle doit vérifier aussi bien le produit plus reste que la taille du reste.')

ex(4002,'Entraînement - Trois contrôles à examiner','medium',r'''Pour diviser $507$ par $8$, trois élèves proposent les égalités suivantes :
| Proposition | Égalité |
|---|---|
| A | $507=8\times62+11$ |
| B | $507=8\times64-5$ |
| C | $507=8\times63+2$ |''',[
r'Pour chaque proposition, vérifier l’égalité et dire si elle décrit une division euclidienne correcte.',r'Donner le quotient entier et le reste corrects. Expliquer comment corriger la proposition A.'],[
('Vérifier le calcul et le reste','Une égalité juste ne suffit pas ; le reste doit être positif ou nul et plus petit que huit.',[('Examiner A',r'$8\times62+11=496+11=507$ : l’égalité est vraie. Mais $11\geq8$ : on peut encore former un groupe de huit.'),('Examiner B',r'$8\times64-5=512-5=507$ : l’égalité est vraie, mais un reste ne peut pas être négatif.'),('Examiner C',r'$8\times63+2=504+2=506$, pas $507$ : l’égalité elle-même est fausse.')],r'**A et B : égalités vraies, restes invalides. C : égalité fausse. Aucune ne décrit la bonne division euclidienne.**'),
('Corriger A','Dans les onze objets restants, former encore un groupe de huit.',[('Augmenter le quotient et diminuer le reste',r'$62+1=63$ groupes ; $11-8=3$ objets restants. On vérifie $8\times63+3=504+3=507$ et $0\leq3<8$.')],r'Quotient **$63$**, reste **$3$** : **$507=8\times63+3$.**')],
[r'A et B : égalités vraies mais restes invalides ; C : égalité fausse.',r'$63$, reste $3$ ; $507=8\times63+3$.'],r'Le reste doit vérifier les deux inégalités : il ne peut être ni négatif, ni égal ou supérieur au diviseur.')

ex(4000,'Entraînement - Reconstituer une potence','medium',nl(r'On effectue le partage exact de $12\,345$ par $4$. Des chiffres du quotient manquent dans cette potence. Les calculs de gauche sont aussi à compléter.\n\n[IMAGE_1]'),[
r'Avant de compléter, le quotient est-il entre $300$ et $400$, entre $3\,000$ et $4\,000$, ou entre $30\,000$ et $40\,000$ ? Justifier.',r'Compléter la potence en expliquant les rangs et les chiffres manquants.',r'Contrôler le résultat. Pourquoi peut-on dire qu’il est exact ?'],[
('Choisir la taille du quotient','Comparer le dividende à quatre fois les bornes.',[('Tester les milliers',r'$4\times3\,000=12\,000$ et $4\times4\,000=16\,000$. $12\,000<12\,345<16\,000$.')],r'Le quotient est **entre $3\,000$ et $4\,000$**.'),
('Reconstituer les chiffres','Traiter les rangs de gauche à droite, puis poursuivre après la virgule.',[('Milliers et centaines',r'$12$ milliers partagés par $4$ donnent $3$ milliers, reste $0$. Les $3$ centaines ne donnent aucune centaine par part : on écrit $0$ au quotient et on garde les trois centaines.'),('Dizaines et unités',r'Ces centaines et les $4$ dizaines font $34$ dizaines. $34=4\times8+2$ : $8$ dizaines au quotient, reste $2$ dizaines. Avec les $5$ unités : $25=4\times6+1$, donc $6$ unités et reste $1$ unité.'),('Dixièmes',r'Une unité restante fait dix dixièmes. On place la virgule après les unités du quotient. $10=4\times2+2$ : $2$ dixièmes par part, reste $2$ dixièmes.'),('Centièmes',nl(r'Les $2$ dixièmes deviennent $20$ centièmes ; $20=4\times5$, reste $0$. Le quotient est $3\,086{,}25$.\n\n[IMAGE_2]'))],r'Les cases manquantes sont **$0$ ; $6$ ; $2$**. **$12\,345\div4=3\,086{,}25$.**'),
('Vérifier le quotient exact','Multiplier le quotient par le diviseur et contrôler que le reste final est nul.',[('Reconstituer le dividende',nl(r'$3\,086\times4=12\,344$ et $0{,}25\times4=1$.\n\n$12\,344+1=12\,345$. Le reste final est $0$, au rang des centièmes.'))],r'**$3\,086{,}25\times4=12\,345$.** Le quotient est **exact**, sans reste.')],
[r'Entre $3\,000$ et $4\,000$.',r'$0$ ; $6$ ; $2$ ; quotient $3\,086{,}25$.',r'$3\,086{,}25\times4=12\,345$ et reste nul.'],r'Le zéro des centaines et la virgule ont chacun une place précise. Un reste nul permet d’arrêter le partage.')

ex(4006,'Problème - Les packs et le dernier carton','medium',nl(r'Un magasin reçoit $1\,350$ bouteilles. Un carton peut contenir au plus $8$ bouteilles et un pack vendu doit contenir exactement $8$ bouteilles.\n\n[IMAGE_1]'),[
r'Combien de packs complets peut-on préparer ? Combien de bouteilles restent seules ?',r'Combien de cartons faut-il pour transporter toutes les bouteilles ?',r'Combien de bouteilles manque-t-il pour préparer un pack complet de plus ?'],[
('Compter les packs complets','La division entière compte les groupes de huit ; le reste compte les bouteilles hors de ces groupes.',[('Poser et contrôler',r'$13$ centaines donnent $1$ centaine de packs, reste $5$ centaines. Avec les $5$ dizaines : $55$ dizaines donnent $6$ dizaines de packs, reste $7$ dizaines. Avec $0$ unité : $70$ unités donnent $8$ packs, reste $6$. On vérifie $8\times168=1\,344$, puis $1\,344+6=1\,350$ et $0\leq6<8$.')],r'**$168$ packs complets** et **$6$ bouteilles seules**.'),
('Transporter toutes les bouteilles','Le reste non nul nécessite un carton supplémentaire.',[('Prévoir le carton incomplet',nl(r'Les $168$ cartons pleins emportent $1\,344$ bouteilles. Les $6$ autres tiennent dans un carton de plus, car $6<8$. $168+1=169$.\n\n[IMAGE_2]'))],r'Il faut **$169$ cartons**, dont le dernier contient **$6$ bouteilles**.'),
('Compléter le dernier pack','Comparer le reste à la taille d’un pack.',[('Chercher le complément',r'Le dernier groupe contient déjà six bouteilles ; $8-6=2$ bouteilles le complètent.')],r'Il manque **$2$ bouteilles** pour un pack complet de plus.')],
[r'$168$ packs et $6$ bouteilles seules.',r'$169$ cartons.',r'$2$ bouteilles.'],r'Le quotient entier compte les packs complets. Le nombre de cartons nécessaires pour tout transporter peut être plus grand d’un.')

ex(4007,'Problème - Cinq rubans pour le spectacle','medium',nl(r'Un atelier dispose de $47$ m de ruban et veut cinq morceaux de même longueur, sans chute. On néglige l’épaisseur des coupes.\n\n[IMAGE_1]'),[
r'Quelle est la longueur exacte d’un morceau ? Poser la division et expliquer les échanges.',r'Chaque morceau doit mesurer au moins $9$ m. Le ruban suffit-il ?',r'Une autre décoration demanderait cinq morceaux de $10$ m. Les $47$ m suffiraient-ils ? Sinon, quelle longueur manquerait-il ?'],[
('Partager la longueur exactement','Une longueur peut être divisée en dixièmes de mètre.',[('Partager les mètres entiers',r'$47=5\times9+2$ : chaque morceau reçoit neuf mètres ; il reste deux mètres à répartir entre les cinq morceaux. $0\leq2<5$.'),('Échanger les unités restantes en dixièmes',nl(r'Les deux mètres restants donnent vingt dixièmes. On place la virgule après le neuf du quotient. $20=5\times4$ : chaque morceau reçoit quatre dixièmes, sans reste. On s’arrête donc au dixième.\n\n[IMAGE_2]')),('Contrôler',r'$9{,}4\times5=47$ : les cinq morceaux reconstituent toute la longueur.')],r'Chaque morceau mesure exactement **$9{,}4$ m**.'),
('Vérifier la longueur minimale','Comparer la mesure exacte avec le seuil demandé.',[('Comparer les longueurs',r'$9{,}4>9$. Chaque morceau dépasse donc la longueur minimale.')],r'**Oui**, le ruban suffit pour cinq morceaux d’au moins **$9$ m**.'),
('Examiner une autre demande','Calculer la longueur totale nécessaire pour les cinq morceaux.',[('Comparer au stock',r'$5\times10=50$ m sont nécessaires. On n’a que $47$ m ; il manque $50-47=3$ m.')],r'**Non** pour cinq morceaux de $10$ m : il manquerait **$3$ m**.')],
[r'$9{,}4$ m.',r'Oui, car $9{,}4>9$.',r'Non ; il manquerait $3$ m.'],r'On s’arrête dès que le reste est nul. Il est inutile de poursuivre jusqu’au centième quand le partage est déjà exact au dixième.')

ex(4010,'Problème - Des tickets et une cagnotte','medium',nl(r'Quatre groupes se partagent aussi équitablement que possible $75$ tickets indivisibles. Ils se partagent aussi exactement une cagnotte de $75$ euros, en utilisant les centimes.\n\n[IMAGE_1]'),[
r'Combien de tickets chaque groupe reçoit-il ? Combien en reste-t-il ?',r'Quelle somme exacte reçoit chaque groupe ? Expliquer pourquoi on peut poursuivre le partage après la virgule.',r'Noé propose $18{,}3$ euros par groupe parce que le reste de la première division est $3$. Vérifier sa proposition et expliquer l’erreur.'],[
('Partager des objets indivisibles','Utiliser un quotient entier ; les tickets restants restent à part.',[('Chercher les groupes de quatre',r'$4\times18=72$, donc $75=4\times18+3$ et $0\leq3<4$. Le quotient compte les tickets reçus par groupe, le reste les tickets non distribués.')],r'Chaque groupe reçoit **$18$ tickets** ; **$3$ tickets restent à part**.'),
('Partager une somme en euros','Les euros restants peuvent être échangés en dixièmes puis en centièmes d’euro.',[('Poursuivre les trois unités restantes',nl(r'Après $18$ euros par groupe, il reste $3$ euros. Ces $30$ dixièmes donnent $7$ dixièmes par groupe et laissent $2$ dixièmes. Les $20$ centièmes donnent $5$ centièmes par groupe, reste nul.\n\n[IMAGE_2]')),('Contrôler',r'$18{,}75\times4=75$. Les centimes permettent de partager exactement toute la somme.')],r'Chaque groupe reçoit **$18{,}75$ euros**.'),
('Vérifier la proposition','Le reste de trois euros est encore à partager entre les quatre groupes.',[('Contrôler par multiplication',r'$18{,}3\times4=73{,}2$, pas $75$. Noé a donné seulement trois dixièmes supplémentaires à chaque groupe ; il n’a pas réparti toute la somme.')],r'**Noé a tort.** Le bon quotient est **$18{,}75$ euros**, pas $18{,}3$ euros.')],
[r'$18$ tickets chacun et $3$ restants.',r'$18{,}75$ euros chacun.',r'Faux : $18{,}3\times4=73{,}2$.'],r'Le contexte décide : on ne découpe pas les tickets, mais on peut échanger les euros restants contre des centimes.')

ex(4004,'Synthèse - Organiser le stage sportif','hard',nl(r'Un stage accueille $83$ participants. On prépare des équipes de $6$, des tables de $8$ places et $57$ L de boisson à répartir dans quatre distributeurs identiques. Chaque distributeur contient au plus $15$ L.\n\n[IMAGE_1]'),[
r'Combien d’équipes complètes de six peut-on former ? Combien de participants restent sans équipe complète ?',r'Combien de tables de huit places faut-il au minimum pour asseoir tous les participants ?',r'Quel volume exact faut-il verser dans chacun des quatre distributeurs ? La capacité de $15$ L convient-elle ? Vérifier.'],[
('Former des équipes complètes','Le quotient entier compte les équipes de six ; le reste compte les participants hors des équipes complètes.',[('Calculer et contrôler',r'$6\times13=78$ et $83-78=5$. Ainsi $83=6\times13+5$, avec $0\leq5<6$.')],r'**$13$ équipes complètes** ; **$5$ participants** restent à regrouper autrement.'),
('Prévoir toutes les places','Si le partage par huit laisse un reste, une table supplémentaire est nécessaire.',[('Compter les tables et le reste',r'$8\times10=80$ ; il reste $83-80=3$ participants. Dix tables sont pleines ; une onzième accueille les trois autres. $10+1=11$.')],r'Il faut au minimum **$11$ tables**.'),
('Partager la boisson et vérifier la capacité','Un volume peut être partagé exactement dans les rangs décimaux.',[('Partager les litres',r'$57=4\times14+1$ : quatorze litres par distributeur, puis un litre à répartir. Ce litre devient dix dixièmes : $10=4\times2+2$. Les deux dixièmes restants deviennent vingt centièmes : $20=4\times5$, reste nul.'),('Contrôler et décider',nl(r'On obtient $14{,}25$ L par distributeur. $14{,}25\times4=57$ et $14{,}25<15$.\n\n[IMAGE_2]'))],r'**$14{,}25$ L dans chaque distributeur. Oui**, la capacité de **$15$ L** suffit.')],
[r'$13$ équipes et $5$ participants hors des équipes complètes.',r'$11$ tables.',r'$14{,}25$ L par distributeur ; capacité suffisante.'],r'Les trois quotients n’ont pas le même sens : équipes complètes, tables nécessaires et volume exact par récipient demandent des interprétations différentes.')

write('exercices.txt','\n\n===\n\n'.join(EX))
gardes={3990,3991,3993,3997,4002,4000,4006,4007,4010,4004}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
reasons={3994:'Dividende décimal : compétence réservée au chapitre 299.',4001:'Dividende décimal : compétence réservée au chapitre 299.',4008:'Dividende décimal : compétence réservée au chapitre 299.',3996:'Dividende décimal et opérations sur décimaux : reprises au chapitre 299.',4003:'Dividende décimal et opérations sur décimaux : reprises au chapitre 299.'}
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — {reasons.get(e['id'],'Variante de même compétence remplacée par une tâche conservée plus complète, pour garder dix exercices distincts.')}" for e in meta['exercices'] if e['id'] not in gardes))
print('298 : cours, fiche et dix exercices rédigés.')
