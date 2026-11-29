# -*- coding: utf-8 -*-
"""Rédaction locale originale CM2 ; aucune connexion à la base."""
from pathlib import Path
import re
D=Path(__file__).resolve().parent
def save(name,s):
    s=s.strip()+'\n'
    # Une mesure et son unité restent ensemble sur téléphone.
    s=re.sub(r'(\$[^$\n]+\$|\d) +(cm²|dm²|m²|cm|dm|mm|m|euros|€)\b',lambda m:m[1]+'\u00a0'+m[2],s)
    (D/name).write_text(s,encoding='utf8')

save('cours_303.txt',r'''
Titre: Comparer et mesurer des aires

<!-- optitab:1 -->
::: objectifs
- Comparer des surfaces par superposition ou découpage.
- Mesurer et encadrer une aire avec un quadrillage.
- Utiliser et convertir les cm², dm² et m².
- Calculer l'aire d'un rectangle, d'un carré ou d'une figure composée.
- Distinguer l'aire et le périmètre.
:::

## I. Quelle surface faut-il couvrir ?

Pour couvrir une table, on cherche la quantité de papier nécessaire. Pour entourer cette table d'un ruban, on cherche la longueur de son bord. Ce sont deux grandeurs différentes.

::: definition
L'**aire** mesure l'étendue d'une surface. Le **périmètre** mesure la longueur de son contour.
:::

::: methode Comparer sans mesurer
- **Superposer** les surfaces : déplacer ou tourner l'une d'elles pour comparer. Si elle tient entièrement dans l'autre et qu'il reste une partie découverte, son aire est plus petite.
- **Découper et déplacer** des morceaux : si l'on reconstitue exactement l'autre surface sans trou ni chevauchement, les deux aires sont égales.

Déplacer ou tourner une surface ne change pas son aire. La découper puis réunir tous ses morceaux conserve aussi l'aire.
:::

## II. Choisir une unité et compter

::: definition Une unité d'aire
On choisit une petite surface comme unité. Recouvrir la figure avec des copies de cette unité, **sans trou ni chevauchement**, permet de mesurer son aire.
:::

[IMAGE_1]

::: exemple Des carreaux et des demi-carreaux
Le dessin comporte $4$ carreaux entiers et $2$ demi-carreaux. Deux moitiés forment un carreau : $2\div2=1$. L'aire est donc $4+1=5$ unités d'aire.

Si chaque carreau représente $1$ cm², l'aire vaut $5$ cm². Il faut connaître l'unité : « cinq carreaux » ne signifie pas toujours « cinq centimètres carrés ».
:::

::: methode Encadrer une surface courbe
1. Les carreaux entièrement contenus dans la surface donnent une **borne inférieure** : on a compté seulement une partie de la surface.
2. Des carreaux qui recouvrent toute la surface donnent une **borne supérieure** : on compte aussi du vide autour.
3. Des demi-carreaux peuvent améliorer cet encadrement. On précise que l'on obtient un intervalle, pas une aire exacte.
:::

## III. Les unités carrées et les conversions

::: definition
- $1$ cm² est l'aire d'un carré de côté $1$ cm.
- $1$ dm² est l'aire d'un carré de côté $1$ dm.
- $1$ m² est l'aire d'un carré de côté $1$ m.

Le cm² convient pour une petite étiquette ; le dm² peut être commode pour une dalle ; le m² convient pour le sol d'une pièce.
:::

[IMAGE_2]

::: propriete Dix rangées de dix
Un carré de côté $1$ dm a des côtés de $10$ cm. Il contient $10$ rangées de $10$ petits carrés de $1$ cm² :

$$1\text{ dm}^2=10\times10\text{ cm}^2=100\text{ cm}^2.$$

De même, $1$ m² $=100$ dm². En réunissant les deux relations, $1$ m² $=10\,000$ cm².
:::

::: exemple Convertir en expliquant
- $3{,}2$ dm² $=320$ cm², car chaque dm² contient $100$ cm² : $3{,}2\times100=320$.
- $450$ cm² $=4{,}5$ dm², car on regroupe les cm² par centaines : $450\div100=4{,}5$.
- $2$ m² $=20\,000$ cm², car $2\times10\,000=20\,000$.
:::

::: attention Longueur et aire
$1$ dm $=10$ cm, mais $1$ dm² $=100$ cm². Pour une aire, les petites unités se répartissent en rangées **et** en colonnes.
:::

## IV. Calculer l'aire d'un rectangle ou d'un carré

[IMAGE_3]

::: methode Compter les rangées
Le rectangle mesure $5$ cm sur $3$ cm. Chaque rangée contient $5$ carrés de $1$ cm², et il y a $3$ rangées. Son aire vaut $5\times3=15$ cm².
:::

::: propriete Les règles de calcul
**Aire du rectangle = longueur × largeur.**

**Aire du carré = côté × côté.**

Les deux longueurs sont exprimées dans la même unité. Avec des côtés en cm, l'aire obtenue est en cm² ; avec des côtés en m, elle est en m².
:::

::: exemple Un carré
Un carré de côté $4$ cm comporte $4$ rangées de $4$ carrés de $1$ cm². Son aire vaut $4\times4=16$ cm².
:::

::: methode Une figure composée
On peut partager la surface en rectangles sans chevauchement et additionner leurs aires. On peut aussi calculer l'aire d'un grand rectangle, puis retirer celle d'une partie absente. On dessine les séparations et on contrôle que chaque morceau est compté une seule fois.
:::

## V. Aire et périmètre ne donnent pas la même information

[IMAGE_4]

::: exemple Même aire, contours différents
Un rectangle de $6$ cm sur $2$ cm a une aire de $6\times2=12$ cm² et un périmètre de $6+2+6+2=16$ cm.

Un rectangle de $4$ cm sur $3$ cm a aussi une aire de $4\times3=12$ cm², mais son périmètre vaut $4+3+4+3=14$ cm.

Une même aire n'impose donc pas un même périmètre. Une surface plus grande peut même avoir un contour plus court.
:::

::: retenir
Je distingue couvrir une surface et suivre un contour. Je choisis l'unité, je compte sans trou ni chevauchement, puis je conclus avec une unité carrée. Pour convertir, j'explique combien de petites unités carrées contient une grande unité.
:::
''')
save('fiche_241.txt',r'''
Titre: Comparer et mesurer des aires

<!-- optitab:1 -->
::: retenir Comparer et mesurer
L'aire mesure une surface ; le périmètre mesure son contour. Déplacer, tourner ou découper puis réunir tous les morceaux sans trou ni chevauchement conserve l'aire.

Avec un quadrillage : compter les carreaux entiers et réunir les demi-carreaux par deux. L'unité doit être donnée.
:::

::: methode Calculer et encadrer
- Rectangle : **longueur × largeur**, dans la même unité.
- Carré : **côté × côté**.
- Figure composée : additionner des morceaux sans chevauchement, ou retirer la partie absente d'un grand rectangle.
- Surface courbe : les carreaux intérieurs donnent un minimum ; un recouvrement complet donne un maximum. Ce n'est pas une mesure exacte.
:::

::: retenir Les unités carrées
$1$ dm² $=100$ cm² ; $1$ m² $=100$ dm² $=10\,000$ cm².

Pourquoi $100$ ? Un carré de côté $10$ cm contient $10$ rangées de $10$ carrés de $1$ cm².

$3{,}2$ dm² $=320$ cm² ; $450$ cm² $=4{,}5$ dm².
:::

::: attention
Ne pas confondre cm et cm², ni le facteur $10$ des longueurs et le facteur $100$ entre ces unités d'aire voisines. Même aire ne signifie pas même périmètre. Toujours conclure avec l'unité.
:::
''')

EX=[]
def ex(eid,title,diff,statement,questions,warning,solution):
    s=f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'
    for i,(heading,method,steps,result) in enumerate(questions,1):
        s+=f'\n## Question {i} : {heading}\n\n::: methode\n{method}\n:::\n'
        for h,t in steps:s+=f'\n::: etape {h}\n{t}\n:::\n'
        s+=f'\n::: resultat\n{result}\n:::\n'
    s+=f'\n::: attention Erreur fréquente\n{warning}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{solution.strip()}\n'
    EX.append(s)

ex(4078,'Découverte - Comparer par superposition','easy',r'''
Les deux surfaces sont représentées à la même échelle. On peut déplacer et tourner une surface, mais pas l'étirer. Aucune mesure de l'écran n'est demandée.

[IMAGE_1]

1. Quelle surface a la plus grande aire ? Expliquer comment tourner puis placer A pour comparer.
2. Tourner A change-t-il son aire ? Pourquoi ne peut-on pas étirer A pour remplir B ?
''',[
('Placer une surface sur l’autre','On tourne A pour aligner ses côtés avec ceux de B.',[
('Superposer sans déformer',"Après un quart de tour, A tient entièrement dans B. Une bande de B reste découverte : B contient toute la surface A et une surface supplémentaire.\n\n[IMAGE_2]")],
'B a une aire plus grande que A.'),
('Conserver la surface','On distingue un déplacement et une déformation.',[
('Expliquer',"Tourner A ne retire ni n'ajoute aucune partie. Étirer A modifierait sa surface : on ne comparerait plus les deux figures de départ.")],
"Tourner conserve l'aire ; étirer ne convient pas pour cette comparaison.")],
"La hauteur apparente ou la place sur la page ne suffit pas : on compare les surfaces, sans les déformer.",
'1. B : A tournée tient dans B et laisse une bande libre.\n2. Tourner conserve l’aire ; étirer changerait la surface.')

ex(4085,'Découverte - Déplacer une pièce sans perdre de surface','easy',r'''
La surface A est en L. La ligne pointillée indique une découpe possible ; la pièce du haut est orange. La surface B est un rectangle. Tous les dessins sont à la même échelle.

[IMAGE_1]

1. Décrire où déplacer la pièce orange pour reconstituer B, sans trou ni chevauchement.
2. Comparer les aires de A et B. Faut-il connaître les longueurs de leurs côtés pour conclure ?
''',[
('Réassembler les morceaux',"On garde tous les morceaux et on ne les superpose pas.",[
('Un déplacement utile',"On laisse en place la bande inférieure de A. On déplace le rectangle orange à son extrémité droite : les deux morceaux forment exactement B.\n\n[IMAGE_2]")],
"Le rectangle B est reconstitué par les deux morceaux de A."),
('Comparer sans calcul',"Un découpage suivi d'un réassemblage complet conserve l'aire.",[
('Justifier',"Aucune partie n'a été ajoutée, retirée ou comptée deux fois. B occupe donc autant de surface que A. Les longueurs ne sont pas nécessaires pour cette preuve.")],
"A et B ont la même aire, même si leurs formes sont différentes.")],
"Des morceaux qui se chevauchent ou un trou dans le réassemblage ne permettent pas cette conclusion.",
'1. Déplacer la pièce orange à droite de la bande inférieure.\n2. Aires égales ; le réassemblage suffit, sans mesure.')

ex(4074,'Découverte - Réunir les demi-carreaux','easy',r'''
Chaque carreau du quadrillage représente $1$ cm². Les côtés obliques de la surface suivent des diagonales de carreaux.

[IMAGE_1]

1. Compter les carreaux entiers et les demi-carreaux de la surface colorée.
2. Calculer son aire en expliquant les regroupements.
3. Sur un autre quadrillage, chaque carreau représente $4$ cm². La même forme occupe le même nombre de carreaux. Quelle serait son aire ?
''',[
('Compter sans oublier de morceau',"On examine les rangées de bas en haut.",[
('Organiser le comptage',"La rangée du bas contient quatre carreaux entiers. Au-dessus, on trouve deux carreaux entiers et deux demi-carreaux. La dernière rangée contient deux demi-carreaux. On a donc $4+2=6$ carreaux entiers et $2+2=4$ demi-carreaux.")],
"Il y a $6$ carreaux entiers et $4$ demi-carreaux."),
('Mesurer avec l’unité donnée',"Deux demi-carreaux forment un carreau entier.",[
('Regrouper puis additionner',r"$4\div2=2$ carreaux entiers reconstitués. L'aire vaut donc $6+2=8$ cm²."),
('Voir les regroupements','[IMAGE_2]')],
"L'aire de la surface vaut $8$ cm²."),
('Changer l’unité du quadrillage',"La forme occupe huit unités ; on utilise l'aire de la nouvelle unité.",[
('Utiliser quatre centimètres carrés par unité',r"Chaque carreau représente maintenant $4$ cm² : $8\times4=32$ cm². Le nombre de carreaux n'a pas changé, mais leur aire est différente.")],
"Avec cette nouvelle unité, l'aire serait $32$ cm².")],
"Compter un demi-carreau comme un carreau entier donnerait une aire trop grande. La valeur d'un carreau doit toujours être lue.",
'1. Six entiers et quatre moitiés.\n2. $8$ cm².\n3. $32$ cm².')

ex(4076,'Entraînement - Expliquer les unités carrées','medium',r'''
1. Choisir une unité commode parmi cm², dm² et m² pour l'aire d'un timbre, celle d'une petite dalle et celle du sol d'une salle. Expliquer.
2. Un carré de côté $1$ dm est partagé en carrés de côté $1$ cm. Combien de rangées et combien de petits carrés contient-il ? En déduire la relation entre dm² et cm².
3. Convertir $2{,}7$ dm² en cm², $650$ cm² en dm² et $0{,}08$ m² en cm². Justifier chaque calcul.
''',[
('Choisir une unité commode',"On adapte l'unité à l'étendue de la surface.",[
('Trois échelles',"Un timbre est une très petite surface : les cm² sont commodes. Une dalle de quelques dizaines de centimètres de côté peut se décrire en dm². Le sol d'une salle se décrit commodément en m². D'autres unités restent possibles si l'on convertit correctement.")],
"Choix commodes : timbre en cm², petite dalle en dm², salle en m²."),
('Construire la relation',"Un décimètre mesure dix centimètres dans les deux directions.",[
('Rangées et colonnes',r"On place $10$ carrés dans chaque rangée et $10$ rangées : $10\times10=100$ petits carrés.\n\n[IMAGE_1]".replace(r'\n','\n'))],
"$1$ dm² $=100$ cm²."),
('Convertir avec le bon facteur',"On compte les petites unités ou on les regroupe.",[
('Des décimètres carrés aux centimètres carrés',r"$2{,}7\times100=270$ : $2{,}7$ dm² $=270$ cm²."),
('Dans l’autre sens',r"$650\div100=6{,}5$ : $650$ cm² $=6{,}5$ dm²."),
('Depuis les mètres carrés',r"$1$ m² $=100$ dm² et chaque dm² contient $100$ cm² : $100\times100=10\,000$. Donc $0{,}08\times10\,000=800$ : $0{,}08$ m² $=800$ cm².")],
"$270$ cm² ; $6{,}5$ dm² ; $800$ cm².")],
"Multiplier par dix comme pour une longueur serait faux : un carré de dix petits côtés contient cent petits carrés.",
'1. cm² ; dm² ; m², par exemple.\n2. Dix rangées de dix : $100$ petits carrés.\n3. $270$ cm² ; $6{,}5$ dm² ; $800$ cm².')

ex(4083,'Entraînement - Encadrer une surface courbe','medium',r'''
Un carreau entier représente une unité d'aire, notée u. Les pointillés verticaux partagent chaque carreau en deux rectangles de même aire. On veut encadrer l'aire de la surface ovale, sans formule.

[IMAGE_1]

1. Compter les carreaux entiers entièrement à l'intérieur, puis les carreaux qui rencontrent l'ovale. Donner un premier encadrement.
2. En utilisant les demi-carreaux entièrement intérieurs, améliorer la borne inférieure. Les compter par rangées de bas en haut.
3. Peut-on affirmer que l'aire est exactement $14$ u ? Expliquer ce que prouve l'encadrement.
''',[
('Trouver un minimum et un maximum',"L'intérieur donne un minimum ; un recouvrement complet donne un maximum.",[
('Compter les carreaux entiers',r"Les carreaux entièrement intérieurs sont au nombre de cinq : trois dans la rangée centrale et un juste au-dessus et un juste au-dessous. Le quadrillage compte $5\times5=25$ carreaux. Seuls les quatre coins ne rencontrent pas l'ovale : $25-4=21$ carreaux suffisent à le recouvrir."+'\n\n[IMAGE_3]')],
r"Premier encadrement : $5$ u $\leq$ aire $\leq21$ u."),
('Affiner avec les demi-carreaux',"On compte seulement les petits rectangles entièrement contenus dans la surface.",[
('Par rangées',r"De bas en haut, les nombres sont $0$, $4$, $8$, $4$, $0$ demi-carreaux. Le total est $4+8+4=16$ demi-carreaux. Deux moitiés valent une unité : $16\div2=8$ u. Ces morceaux couvrent une partie de la surface, jamais l'extérieur.\n\n[IMAGE_2]".replace(r'\n','\n'))],
r"Encadrement amélioré : $8$ u $\leq$ aire $\leq21$ u."),
('Ne pas confondre intervalle et valeur exacte',"Un encadrement laisse plusieurs valeurs possibles.",[
('Limiter la conclusion',"$14$ est entre $8$ et $21$, mais beaucoup d'autres nombres le sont aussi. Le comptage ne prouve pas que $14$ est la valeur exacte. Il garantit seulement les deux bornes.")],
"Non : on connaît un encadrement, pas l'aire exacte.")],
"Ne pas compter tout carreau rencontré comme entièrement rempli : cette somme fournit un maximum, pas la mesure exacte.",
r'''1. Cinq carreaux intérieurs, vingt et un pour recouvrir : $5$ u $\leq$ aire $\leq21$ u.
2. Seize moitiés, soit huit unités : $8$ u $\leq$ aire $\leq21$ u.
3. Non, $14$ u n’est pas démontré.''')

ex(4075,'Entraînement - Compter les rangées d’un rectangle','medium',r'''
Un rectangle mesure $2$ dm sur $7$ cm. Un carré a un côté de $9$ cm. Les dessins ne sont pas à mesurer sur l'écran.

[IMAGE_1]

1. Exprimer les deux dimensions du rectangle en centimètres, puis calculer son aire en expliquant les rangées de carrés de $1$ cm².
2. Calculer l'aire du carré avec la même méthode.
3. Quelle figure a la plus grande aire ? De combien de centimètres carrés ?
''',[
('Mettre les côtés dans la même unité',"On convertit la longueur avant de multiplier.",[
('Vingt carrés dans chaque rangée',r"$1$ dm $=10$ cm, donc $2$ dm $=20$ cm. Une rangée contient $20$ carrés de $1$ cm² et il y a $7$ rangées : $20\times7=140$ cm².")],
"L'aire du rectangle vaut $140$ cm²."),
('Calculer l’aire du carré',"Les deux dimensions du carré mesurent neuf centimètres.",[
('Neuf rangées de neuf',r"$9\times9=81$ carrés de $1$ cm².\n\n[IMAGE_2]".replace(r'\n','\n'))],
"L'aire du carré vaut $81$ cm²."),
('Comparer dans la même unité',"On soustrait les deux aires exprimées en cm².",[
('Calculer l’écart',r"$140>81$ et $140-81=59$ cm².")],
"Le rectangle a une aire plus grande de $59$ cm².")],
r"Le produit $2\times7$ ne convient pas tant que les côtés sont dans des unités différentes.",
'1. $20$ cm sur $7$ cm ; $140$ cm².\n2. $81$ cm².\n3. Le rectangle, de $59$ cm².')

ex(4080,'Problème - Retrouver la largeur d’un tapis','medium',r'''
Un tapis rectangulaire a une aire de $36$ m². Sa longueur mesure $9$ m. Il est constitué de carrés de $1$ m².

[IMAGE_1]

1. Quelle est sa largeur ? Expliquer à l'aide du nombre de carrés par rangée.
2. Vérifier l'aire obtenue puis calculer la longueur de bordure nécessaire pour faire tout le tour du tapis.
''',[
('Trouver le nombre de rangées',"Chaque rangée contient neuf carrés ; on cherche combien de rangées donnent trente-six carrés.",[
('Partager en rangées',r"$36\div9=4$. Il y a quatre rangées de carrés de côté $1$ m : la largeur vaut $4$ m.\n\n[IMAGE_2]".replace(r'\n','\n'))],
"La largeur du tapis est $4$ m."),
('Contrôler puis suivre le contour',"On vérifie la surface avant d'additionner les côtés du bord.",[
('Contrôle de l’aire',r"$9\times4=36$ m² : on retrouve la donnée."),
('Bordure',r"Le tour mesure $9+4+9+4=26$ m.")],
"Aire vérifiée : $36$ m² ; il faut $26$ m de bordure.")],
"La largeur est une longueur en m, pas une aire en m². La bordure se calcule avec le contour.",
'1. $4$ m.\n2. $36$ m² vérifiés ; $26$ m de bordure.')

ex(4077,'Problème - Deux chemins pour une pièce en L','medium',r'''
Une pièce en L s'obtient en retirant le coin supérieur droit de $3$ m sur $2$ m à un rectangle de $8$ m sur $6$ m.

[IMAGE_1]

1. Calculer l'aire de la pièce en retirant le coin du grand rectangle.
2. Retrouver cette aire en partageant la pièce en deux rectangles horizontaux. Donner les dimensions de chaque rectangle.
3. Vérifier que les deux méthodes donnent la même aire. Pourquoi ne faut-il pas ajouter le coin absent ?
''',[
('Retirer une surface absente',"On calcule les aires avant de soustraire.",[
('Le grand rectangle et le coin',r"Grand rectangle : $8\times6=48$ m². Coin retiré : $3\times2=6$ m². Pièce : $48-6=42$ m².")],
"La pièce a une aire de $42$ m²."),
('Partager sans recouvrement',"On sépare la bande du bas et le rectangle du haut à gauche.",[
('Trouver les dimensions',r"La bande du bas a pour hauteur $6-2=4$ m et pour longueur $8$ m. Le rectangle du haut à gauche mesure $8-3=5$ m sur $2$ m."),
('Additionner les aires',r"Bande : $8\times4=32$ m². En haut à gauche : $5\times2=10$ m². Total : $32+10=42$ m².\n\n[IMAGE_2]".replace(r'\n','\n'))],
"Deux rectangles de $32$ m² et $10$ m², soit $42$ m²."),
('Vérifier le découpage',"Les morceaux doivent recouvrir exactement le sol de la pièce.",[
('Comparer',"Les deux méthodes donnent $42$ m². Le coin retiré ne fait pas partie de la pièce : l'ajouter compterait une surface absente.")],
"Les deux résultats concordent ; on ne compte pas le coin absent.")],
"Ne pas soustraire directement une longueur à une aire : on retire $6$ m², pas $3$ m ou $2$ m.",
'1. $42$ m².\n2. $8$ m sur $4$ m et $5$ m sur $2$ m ; $32+10=42$ m².\n3. Même aire ; le coin ne fait pas partie du sol.')

ex(4092,'Problème - Une plus grande aire et un plus petit contour','medium',r'''
Le rectangle A mesure $8$ cm sur $1$ cm. Le carré B a un côté de $3$ cm. Maya affirme : « La figure qui a la plus grande aire a toujours le plus grand périmètre. »

[IMAGE_1]

1. Calculer et comparer les aires de A et B.
2. Calculer et comparer leurs périmètres.
3. L'affirmation de Maya est-elle vraie ? Expliquer avec ces deux figures.
''',[
('Comparer les surfaces',"On utilise les dimensions dans une même unité.",[
('Deux calculs d’aire',r"A : $8\times1=8$ cm². B : $3\times3=9$ cm². $9>8$.")],
"B a la plus grande aire : $9$ cm² contre $8$ cm²."),
('Comparer les contours',"On suit tous les côtés de chaque figure.",[
('Deux tours',r"A : $8+1+8+1=18$ cm. B : $3+3+3+3=12$ cm. $12<18$.\n\n[IMAGE_2]".replace(r'\n','\n'))],
"B a le plus petit périmètre : $12$ cm contre $18$ cm."),
('Réfuter une règle par un exemple',"Un contre-exemple suffit à rejeter une affirmation contenant toujours.",[
('Distinguer les grandeurs',"B couvre plus de surface que A, mais son bord est plus court. Aire et périmètre n'évoluent donc pas toujours dans le même sens.")],
"L'affirmation est fausse : B a une aire plus grande et un périmètre plus petit.")],
"Une unité carrée mesure une surface ; une unité de longueur mesure le bord. On ne compare pas directement $9$ cm² et $18$ cm.",
'1. A : $8$ cm² ; B : $9$ cm².\n2. A : $18$ cm ; B : $12$ cm.\n3. Faux : B est un contre-exemple.')

ex(4093,'Synthèse - Préparer le dallage d’une terrasse','hard',r'''
Une terrasse rectangulaire mesure $4$ m sur $3$ m. On la couvre entièrement avec des dalles carrées de côté $50$ cm, posées bord à bord, sans découpe ni joint à prendre en compte. Une boîte contient $5$ dalles et coûte $18$ euros. Le budget est de $180$ euros.

[IMAGE_1]

1. Calculer l'aire de la terrasse, puis celle d'une dalle en cm² et en m².
2. Trouver combien de dalles entrent sur chaque côté, puis combien il en faut au total. Vérifier avec les aires.
3. Combien de boîtes faut-il acheter au minimum ? Combien de dalles resteront ?
4. Le budget suffit-il ? Donner la somme restante ou manquante.
''',[
('Choisir les unités d’aire',"On calcule chaque surface avec deux longueurs dans la même unité.",[
('La terrasse',r"$4\times3=12$ m²."),
('Une dalle',r"$50\times50=2\,500$ cm². Comme $1$ m² $=10\,000$ cm², $2\,500\div10\,000=0{,}25$ m².")],
r"Terrasse : $12$ m² ; dalle : $2\,500$ cm², soit $0{,}25$ m²."),
('Vérifier que les dalles s’ajustent',"On compte les dalles dans chaque rangée et le nombre de rangées.",[
('Longueur et largeur',r"$4$ m $=400$ cm : $400\div50=8$ dalles. $3$ m $=300$ cm : $300\div50=6$ rangées."),
('Total et contrôle',r"$8\times6=48$ dalles. Leur aire totale vaut $0{,}25\times48=12$ m² : on retrouve exactement l'aire de la terrasse.\n\n[IMAGE_2]".replace(r'\n','\n'))],
"Il faut $48$ dalles, en six rangées de huit."),
('Acheter des boîtes entières',"On compare deux achats successifs au besoin.",[
('Le minimum',r"Neuf boîtes donnent $9\times5=45$ dalles, trop peu. Dix boîtes donnent $10\times5=50$ dalles, assez. Il restera $50-48=2$ dalles.")],
"Dix boîtes sont nécessaires ; deux dalles resteront."),
('Contrôler le budget',"On paie les boîtes réellement achetées.",[
('La dépense',r"$10\times18=180$ euros. Le budget est exactement $180$ euros : $180-180=0$ euro.")],
"Oui, le budget suffit exactement ; il ne reste pas d'argent.")],
"Comparer seulement les aires ne garantit pas toujours un dallage sans découpe : ici, on vérifie aussi que huit dalles et six dalles s'ajustent aux côtés.",
r'''1. $12$ m² ; $2\,500$ cm² $=0{,}25$ m².
2. $8$ par $6$, soit $48$ dalles.
3. Dix boîtes ; deux dalles restent.
4. $180$ euros, budget exact.''')

save('exercices.txt','\n===\n\n'.join(EX))
kept={4078,4085,4074,4076,4083,4075,4080,4077,4092,4093}
import json
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — variante remplacée par une tâche distincte dans les dix exercices conservés." for e in meta['exercices'] if e['id'] not in kept))
print('302 : cours, fiche, dix exercices originaux rédigés localement.')
