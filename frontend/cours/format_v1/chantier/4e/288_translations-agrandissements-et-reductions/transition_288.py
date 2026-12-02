# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 288 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Consigne du 30/11 : 10 exercices au plus, qui couvrent tout.
SAUVEGARDE = "avant_transition_20261130"

_D = "10 exercices max (consigne du 30/11) : "
RETIRES = {
    3674: _D + "translation et parallélogramme, repris par 3673 (question 6)",
    3676: _D + "réduire un triangle, même démarche que 3684 (question 6) et 3675",
    3677: _D + "vrai ou faux : propriétés reprises par 3671, 3675 et 3684",
    3678: _D + "frise : décrire des translations, comme 3671 et 3686",
    3680: _D + "construction au compas : même image par translation que 3673",
    3682: _D + "formats de photos : coefficient et proportionnalité, comme 3684 et 3675",
    3683: _D + "agrandir et réduire sur quadrillage, comme 3675 et 3687",
    3685: _D + "carrelage : enchaîner des translations, comme 3686",
    3688: _D + "plan du jardin à l'échelle, comme 3681",
    3689: _D + "maquettes à l'échelle, comme 3681",
    3690: _D + "formats de papier : coefficient et aires, comme 3687 et 3684",
}

# « À retenir » à la fin des corrigés qui n'en avaient pas
_RET = {
    3671: r"""Une translation fait glisser la figure : longueurs, angles, aire et orientation sont conservés.""",
    3672: r"""Dans un repère, une translation ajoute le même nombre à toutes les abscisses, et le même à toutes les ordonnées.""",
    3673: r"""L'image d'un segment par une translation est un segment parallèle et de même longueur.""",
    3679: r"""Symétrie axiale : retourne ; symétrie centrale : demi-tour ; translation : glisse. Les aires sont conservées.""",
    3681: r"""Du plan à la réalité, les longueurs sont multipliées par $50$, les aires par $50 \times 50$.""",
    3684: r"""Agrandir ou réduire : tous les côtés sont multipliés par le même nombre $k$ ; les angles ne changent pas.""",
    3686: r"""Enchaîner deux translations revient à une seule translation : on additionne les déplacements.""",
    3691: r"""Coefficient de l'ombre $=$ distance de l'écran $\div$ distance de la figurine.""",
}
REMPLACE = [(e, "\n\nSolution:", "\n\n::: retenir\n" + r + "\n:::\n\nSolution:") for e, r in _RET.items()]

# Moins de texte (plafond de 365 caractères lus par question en 4e) et deux étapes manquantes (3671 Q5, 3673 Q5)
REMPLACE += [
    (3671, r"""- Figures a, b et c : les deux formes mesurent $2$ carreaux de large et $3$ carreaux de haut.
- Figure d : la forme orange mesure $4$ carreaux de large et $6$ de haut, soit deux fois plus.""",
     r"""- a, b et c : $2$ carreaux sur $3$ pour les deux formes.
- d : $4$ carreaux sur $6$ pour la forme orange, deux fois plus."""),
    (3671, r"""La forme bleue a son petit drapeau en haut, tourné vers la droite.
- Figure a : drapeau en haut, vers la droite.
- Figure b : drapeau en haut, mais tourné vers la **gauche** : la forme est retournée comme dans un miroir.
- Figure c : drapeau en **bas**, vers la gauche : la forme a fait un demi-tour.
- Figure d : drapeau en haut, vers la droite.""",
     r"""Forme bleue : « drapeau » en haut, vers la droite.
- a et d : pareil.
- b : vers la **gauche** (retournée).
- c : en **bas** (demi-tour)."""),
    (3671, r"""On suit le coin en bas à gauche de la forme bleue jusqu'au coin correspondant de la forme orange : $5$ carreaux vers la droite et $1$ carreau vers le haut. Tous les sommets se déplacent de la même façon.""",
     r"""Du coin en bas à gauche de la forme bleue au coin orange correspondant : $5$ carreaux vers la droite, $1$ vers le haut."""),
    (3671, r"""Dans la figure **a**, la forme orange est l'image de la forme bleue par une translation : $5$ carreaux vers la droite et $1$ carreau vers le haut.""",
     r"""Figure **a** : translation de $5$ carreaux vers la droite et $1$ vers le haut."""),
    (3671, r"""La forme est retournée : c'est une **symétrie axiale**, d'axe la droite verticale tracée en vert, à égale distance des deux formes.""",
     r"""Retournée : **symétrie axiale** (axe en vert)."""),
    (3671, r"""La forme a fait un demi-tour : c'est une **symétrie centrale**, de centre le point vert, milieu des segments qui joignent les sommets correspondants.""",
     r"""Demi-tour : **symétrie centrale** (centre en vert)."""),
    (3671, r"""Même forme et même orientation, mais longueurs doublées : c'est un **agrandissement de coefficient $2$**.""",
     r"""Même orientation, longueurs doublées : **agrandissement** de coefficient $2$."""),
    (3671, r"""::: resultat
Une translation ne change ni les **longueurs**, ni les **angles**, ni l'**aire**, ni l'**orientation** : la figure glisse sans tourner, sans se retourner et sans changer de taille.
:::

::: attention Erreur fréquente
Croire que deux figures de même taille sont toujours images l'une de l'autre par une translation : il faut aussi la **même orientation** (figures b et c : même taille, mais ce ne sont pas des translations).
:::""", r"""::: etape Comparer la forme et son image
Mêmes côtés, mêmes angles, et aucune des deux n'est tournée.
:::

::: resultat
Ni les **longueurs**, ni les **angles**, ni l'**aire**, ni l'**orientation** : la figure glisse.
:::

::: attention Erreur fréquente
Croire que deux figures de même taille sont toujours liées par une translation : il faut aussi la **même orientation**.
:::"""),
    (3672, r"""- Abscisses : de $1$ à $4$, on avance de $4 - 1 = 3$ unités vers la droite.
- Ordonnées : de $1$ à $3$, on monte de $3 - 1 = 2$ unités.""",
     r"""- Abscisses : $4 - 1 = 3$ vers la droite.
- Ordonnées : $3 - 1 = 2$ vers le haut."""),
    (3672, r"""Vérification : à partir de $E(-2 ; -1)$, $3$ vers la droite et $2$ vers le haut donnent bien $(1 ; 1)$, c'est-à-dire $A$.""",
     r"""Vérification : $(-2 + 3 ; -1 + 2) = (1 ; 1)$, c'est bien $A$."""),
    (3672, r"""Le déplacement horizontal ($3$) et le déplacement vertical ($2$) forment les côtés de l'angle droit d'un triangle rectangle d'hypoténuse $[AA']$ : on applique le théorème de Pythagore.""",
     r"""Les déplacements $3$ et $2$ sont les côtés de l'angle droit : théorème de Pythagore."""),
    (3673, r"""::: resultat
$[AB]$ et $[A'B']$ sont tous deux horizontaux : $(AB) \parallel (A'B')$. L'image d'une droite par une translation est une droite parallèle.
:::""", r"""::: etape Sur le quadrillage
$[AB]$ et $[A'B']$ suivent tous les deux une ligne horizontale.
:::

::: resultat
$(AB) \parallel (A'B')$ : l'image d'une droite par une translation est une droite parallèle.
:::"""),
    (3673, r"""Un quadrilatère non croisé qui a deux côtés opposés parallèles et de même longueur est un parallélogramme : $ABB'A'$ est un **parallélogramme**.""",
     r"""$ABB'A'$ est un **parallélogramme** : deux côtés opposés parallèles et de même longueur."""),
    (3673, r"""Compter le déplacement à partir de $A'$ pour placer $B'$ : on part toujours du point dont on cherche l'image ($B$, puis $C$).""",
     r"""Croire qu'il faut mesurer des angles : deux côtés opposés parallèles et de même longueur suffisent."""),
    (3675, r"""Les côtés du rectangle agrandi suivent encore les lignes du quadrillage : deux côtés consécutifs sont perpendiculaires.""",
     r"""Les côtés de l'agrandi suivent encore les lignes du quadrillage."""),
    (3675, r"""Oui : un agrandissement conserve les angles. Les quatre angles restent droits, c'est encore un rectangle.""",
     r"""Oui : les quatre angles restent droits, c'est encore un rectangle."""),
    (3675, r"""Croire que l'aire est multipliée par $2$ comme les longueurs : la longueur **et** la largeur doublent, donc l'aire est multipliée par $2 \times 2 = 4$.""",
     r"""Croire que l'aire double : longueur **et** largeur doublent, l'aire est multipliée par $4$."""),
    (3675, r"""Pour trouver un coefficient d'agrandissement ou de réduction, on divise une longueur de la nouvelle figure par la longueur correspondante de la figure de départ.""",
     r"""Coefficient $=$ nouvelle longueur $\div$ longueur correspondante de départ."""),
    (3679, r"""$C$ est à $2$ carreaux à gauche de $(d)$ : son image est sur la même ligne horizontale, à $2$ carreaux à droite de $(d)$.""",
     r"""$C$ est à $2$ carreaux à gauche de $(d)$ : son image, à $2$ carreaux à droite."""),
    (3679, r"""De même : $A$ et $B$ sont à $5$ carreaux de $(d)$, donc leurs images sont à $5$ carreaux de l'autre côté ; $D$ aussi.""",
     r"""$A$, $B$ et $D$ : à $5$ carreaux de chaque côté de $(d)$."""),
    (3679, r"""$O$ est le **milieu** du segment qui joint un point à son image : on fait le chemin du point jusqu'à $O$, puis **le même chemin** à partir de $O$.""",
     r"""$O$ est le **milieu** de $[CC_2]$ : même chemin de $C$ à $O$, puis de $O$ à $C_2$."""),
    (3679, r"""De $A$ à $O$ : $2$ carreaux vers la droite ; l'image de $A$ est donc $2$ carreaux à droite de $O$. On fait de même pour $B$ et $D$.""",
     r"""Même méthode pour $A$, $B$ et $D$."""),
    (3679, r"""$F_3$ est tracé en vert : c'est le drapeau $F$ qui a glissé de $8$ carreaux vers la droite et $5$ vers le bas, sans changer d'orientation.""",
     r"""$F_3$ : le drapeau $F$ a glissé de $8$ carreaux vers la droite et $5$ vers le bas."""),
    (3679, r"""$F_1$ a le fanion vers la gauche (effet miroir), $F_2$ a le mât vers le bas (demi-tour), $F_3$ est orienté comme $F$.""",
     r"""$F_1$ : effet miroir ; $F_2$ : demi-tour ; $F_3$ : comme $F$."""),
    (3679, r"""Le fanion est un triangle de base $[BD]$, verticale, de $2$ carreaux, et de hauteur $3$ carreaux (de $C$ au mât) :""",
     r"""Base $[BD]$ : $2$ carreaux ; hauteur : $3$ carreaux."""),
    (3679, r"""
On trouve la même base et la même hauteur dans chaque image.""", ""),
    (3679, r"""Confondre symétrie centrale et translation : dans les deux cas l'image n'est pas retournée « en miroir », mais la symétrie centrale met la figure **tête en bas** alors que la translation garde la même orientation.""",
     r"""Croire qu'une image tournée change d'aire : les trois transformations conservent les aires."""),
    (3681, r"""Multiplier l'aire du plan par $50$ : $63 \times 50 = 3\,150$ cm², soit $0{,}315$ m², ce qui est absurde pour une chambre. Pour une aire, on calcule avec les dimensions réelles (ou on multiplie par $50 \times 50$).""",
     r"""Multiplier l'aire du plan par $50$ : on trouverait $0{,}315$ m², absurde pour une chambre."""),
    (3684, r"""On associe le plus petit côté au plus petit, le moyen au moyen, le plus grand au plus grand, et on calcule les trois quotients : ils doivent être **tous égaux**.""",
     r"""On associe les côtés du plus petit au plus grand ; les trois quotients doivent être **égaux**."""),
    (3684, r"""S'arrêter après deux quotients égaux : il faut vérifier les **trois** côtés. Ici, les deux premiers donnent $2$, mais le troisième donne $2{,}2$.""",
     r"""S'arrêter après deux quotients égaux : il faut vérifier les **trois** côtés."""),
    (3686, r"""Chaque trajet en ligne droite est l'hypoténuse d'un triangle rectangle dont les côtés de l'angle droit sont les déplacements horizontal et vertical : théorème de Pythagore.""",
     r"""Chaque trajet en biais est l'hypoténuse d'un triangle rectangle : théorème de Pythagore."""),
    (3686, r"""Additionner les déplacements en carreaux ($3 + 2 + 2 + 4$) pour trouver une longueur : une distance en biais se calcule avec le théorème de Pythagore.""",
     r"""Additionner les déplacements ($3 + 2 + 2 + 4$) : une distance en biais se calcule avec Pythagore."""),
    (3687, r"""L'aire est multipliée par $k \times k$ : on cherche le nombre positif $k$ tel que $k \times k = 6{,}25$.""",
     r"""On cherche $k$ positif tel que $k \times k = 6{,}25$ :"""),
    (3687, r"""Dans un agrandissement de coefficient $k$, une longueur est multipliée par $k$ et une aire par $k \times k$ (on le reverra en 3e).""",
     r"""Coefficient $k$ : longueurs $\times k$, aires $\times k \times k$."""),
    (3691, r"""Éloigner la figurine de la lampe pour agrandir l'ombre : c'est l'inverse. Plus la figurine est **proche** de la lampe, plus le coefficient $\dfrac{LA'}{LA}$ est grand.""",
     r"""Éloigner la figurine pour agrandir l'ombre : c'est l'inverse, il faut la **rapprocher** de la lampe."""),
]

REMPLACE += [
    (3684, r"""| Triangle | Côté $[DE]$ | Côté $[EF]$ | Côté $[DF]$ |
|---|---|---|---|
| $DEF$ | $6$ | $8$ | $5$ |
| $D'E'F'$ | $9$ | $12$ | $7{,}5$ |

""", ""),
    (3671, r"""Une translation fait glisser la figure : l'image a la **même taille** et la **même orientation**.""",
     r"""Translation : même taille **et** même orientation."""),
    (3671, r"""Seule la figure a vérifie les deux conditions (même taille : a, b, c ; même orientation : a, d).""",
     r"""Seule la figure a remplit les deux conditions."""),
    (3679, r"""On compare l'orientation de chaque image à celle de $F$, en s'appuyant sur la question 4.""",
     r"""On relit l'orientation de chaque image (question 4)."""),
    (3679, r"""Le symétrique d'un point par rapport à $(d)$ est à la **même distance** de $(d)$, de l'autre côté, sur la perpendiculaire à $(d)$.""",
     r"""**Même distance** à $(d)$, de l'autre côté, sur la perpendiculaire à $(d)$."""),
    (3691, r"""$A \in [LA']$, $B \in [LB']$ et $(AB) \parallel (A'B')$ : les triangles $LAB$ et $LA'B'$ sont emboîtés, on applique le théorème de Thalès.""",
     r"""Triangles emboîtés $LAB$ et $LA'B'$, avec $(AB) \parallel (A'B')$ : théorème de Thalès."""),
]
REMPLACE += [
    (3675, r"""On range exactement $4$ petits rectangles dans le grand : $24 = 4 \times 6$.""", r"""$24 = 4 \times 6$ : $4$ petits rectangles dans le grand."""),
    (3679, r"""- $F_1$ : mât vers le haut, fanion vers la gauche.
- $F_2$ : mât vers le bas, fanion vers la gauche.
- $F_3$ : mât vers le haut, fanion vers la droite.""", r"""$F_1$ : fanion à gauche ; $F_2$ : mât en bas ; $F_3$ : comme $F$."""),
    (3686, r"""- Verticalement : $2$ m vers le haut puis $4$ m vers le bas, soit $4 - 2 = 2$ m vers le bas.""",
     r"""- Verticalement : $+2$ puis $-4$, soit $2$ m vers le bas."""),
    (3672, r"""On cherche le point de départ : on fait le déplacement **en sens inverse** à partir de $A$ (on retire $3$ à l'abscisse et $2$ à l'ordonnée).""",
     r"""Déplacement **en sens inverse** depuis $A$ : $-3$ en abscisse, $-2$ en ordonnée."""),
    (3672, r"""Ajouter le déplacement au lieu de le retrancher : on obtiendrait $A'$, l'**image** de $A$, et non le point dont $A$ est l'image.""",
     r"""Ajouter le déplacement : on obtiendrait $A'$, l'**image** de $A$."""),
    (3687, r"""En partant du coin en bas à gauche et en tournant : $4$ ; $2$ ; $2$ ; $2$ ; $2$ ; $4$ cm.""",
     r"""Côtés : $4$ ; $2$ ; $2$ ; $2$ ; $2$ ; $4$ cm."""),
]
_RET.update({
    3671: r"""Translation : la figure glisse, sans tourner ni changer de taille.""",
    3672: r"""Translation dans un repère : $+a$ sur toutes les abscisses, $+b$ sur toutes les ordonnées.""",
    3679: r"""Symétrie axiale : retourne ; centrale : demi-tour ; translation : glisse.""",
})
REMPLACE = [(e, "\n\nSolution:", "\n\n::: retenir\n" + r + "\n:::\n\nSolution:") for e, r in _RET.items()] + REMPLACE[len(_RET):]

Q = {
    # ---------------------------------------------------------------- 3671
    (3671, 1): dict(a=r"""Confondre « même taille » et « même place » : on compare les longueurs."""),
    (3671, 2): dict(m=r"""On regarde si la forme est tournée ou retournée.""",
                    a=r"""Croire que la forme b garde son orientation : elle est retournée, comme dans un miroir."""),
    (3671, 3): dict(a=r"""Choisir d : l'orientation est gardée, mais la taille double."""),
    (3671, 4): dict(m=r"""On cherche si la forme est retournée, a fait un demi-tour ou a changé de taille.""",
                    a=r"""Confondre symétrie centrale et translation : la symétrie centrale fait faire un demi-tour."""),
    (3671, 5): dict(m=r"""On compare longueurs, angles, aire et orientation de la forme et de son image.""", img="tr3671_q5"),
    # ---------------------------------------------------------------- 3673
    (3673, 1): dict(m=r"""On compte les carreaux à l'horizontale, puis à la verticale.""",
                    a=r"""Compter les traits de la grille au lieu des carreaux."""),
    (3673, 2): dict(a=r"""Déplacer seulement $A$ : chaque sommet glisse du même déplacement."""),
    (3673, 3): dict(m=r"""On compte les carreaux de $[AB]$ et de $[A'B']$.""",
                    a=r"""Croire qu'une translation peut agrandir la figure."""),
    (3673, 4): dict(a=r"""Oublier de diviser par $2$ : aire $=$ base $\times$ hauteur $\div 2$.""", img="tr3673_q4"),
    (3673, 5): dict(m=r"""On regarde la direction des deux segments sur le quadrillage.""",
                    a=r"""Croire que $(AB)$ et $(A'B')$ sont la même droite : elles sont parallèles et distinctes."""),
    (3673, 6): dict(m=r"""On regarde les côtés $[AA']$ et $[BB']$.""", img="tr3673_q6"),
    # ---------------------------------------------------------------- 3675
    (3675, 1): dict(a=r"""Ajouter $2$ cm au lieu de multiplier par $2$."""),
    (3675, 2): dict(a=r"""Croire qu'un agrandissement double les angles : un angle droit reste droit.""", img="tr3675_q2"),
    (3675, 3): dict(m=r"""Périmètre $= 2 \times (\text{longueur} + \text{largeur})$ pour chaque rectangle.""",
                    a=r"""Croire que le périmètre est multiplié par $4$ comme l'aire."""),
    (3675, 4): dict(m=r"""On compte les carreaux de chaque rectangle."""),
    (3675, 5): dict(m=r"""Pour revenir au petit rectangle, on divise par $2$, c'est-à-dire qu'on multiplie par $0{,}5$.""",
                    a=r"""Répondre $\dfrac{1}{4}$ : c'est le coefficient des aires, pas celui des longueurs."""),
    (3675, 6): dict(a=r"""Ajouter $4{,}5$ cm à la largeur : on la multiplie par le même coefficient.""", img="tr3675_q6"),
    # ---------------------------------------------------------------- 3672
    (3672, 1): dict(a=r"""Dire seulement « en diagonale » : on donne les unités vers la droite et vers le haut.""",
                    img="tr3672_q1"),
    (3672, 2): dict(m=r"""On ajoute $3$ à l'abscisse et $2$ à l'ordonnée.""",
                    a=r"""Ajouter $3$ à l'ordonnée et $2$ à l'abscisse : on inverse les deux nombres."""),
    (3672, 3): dict(m=r"""Même règle : $+3$ en abscisse, $+2$ en ordonnée.""",
                    a=r"""Se tromper avec les négatifs : $-2 + 3 = 1$."""),
    (3672, 5): dict(m=r"""On compare les flèches qui relient chaque point à son image.""",
                    a=r"""Croire que les segments se croisent : ils sont parallèles."""),
    (3672, 6): dict(a=r"""Additionner $3 + 2 = 5$ : la longueur se calcule avec Pythagore.""", img="tr3672_q6"),
    # ---------------------------------------------------------------- 3679
    (3679, 1): dict(a=r"""Reporter $C$ à la bonne distance, mais pas perpendiculairement à $(d)$."""),
    (3679, 2): dict(a=r"""Confondre avec la symétrie axiale : $O$ est le milieu de $[CC_2]$."""),
    (3679, 3): dict(m=r"""On compte le déplacement de $A$ vers $E$, puis on l'applique à chaque point.""",
                    a=r"""Partir du haut du mât : c'est le point $A$ qui va en $E$.""", img="tr3679_q3"),
    (3679, 4): dict(m=r"""On compare la direction du mât et du fanion à celle de $F$.""",
                    a=r"""Croire que la symétrie centrale garde l'orientation : elle fait faire un demi-tour."""),
    (3679, 5): dict(a=r"""Associer « glisser » à une symétrie : seule la translation fait glisser sans tourner."""),
    (3679, 6): dict(m=r"""Ces trois transformations conservent les aires."""),
    # ---------------------------------------------------------------- 3684
    (3684, 1): dict(a=r"""Calculer $6 \div 9$ : un coefficient d'agrandissement est plus grand que $1$."""),
    (3684, 2): dict(m=r"""On multiplie chaque côté de $DEF$ par $k = 1{,}5$.""",
                    a=r"""Ajouter $3$ cm à chaque côté : on multiplie, on n'ajoute pas."""),
    (3684, 3): dict(a=r"""Multiplier l'angle par $1{,}5$ : les angles ne changent pas."""),
    (3684, 4): dict(m=r"""On additionne les côtés de chaque triangle, puis on compare.""",
                    a=r"""Multiplier le périmètre par $1{,}5^2$ : seules les aires sont multipliées par $k^2$."""),
    (3684, 5): dict(img="tr3684_q5"),
    (3684, 6): dict(m=r"""On calcule les trois quotients $\dfrac{3}{6}$, $\dfrac{4}{8}$ et $\dfrac{2{,}5}{5}$.""",
                    a=r"""Vérifier un seul quotient : les trois doivent être égaux.""", img="tr3684_q6"),
    # ---------------------------------------------------------------- 3681
    (3681, 1): dict(m=r"""L'échelle compare une longueur du plan à la longueur réelle.""",
                    a=r"""Croire que $1$ cm représente $50$ m : il représente $50$ cm."""),
    (3681, 2): dict(a=r"""Oublier de convertir : $450$ cm $= 4{,}5$ m.""", img="tr3681_q2"),
    (3681, 3): dict(m=r"""$1{,}8$ cm sur le plan, multiplié par $50$.""",
                    a=r"""Diviser par $50$ : du plan vers la réalité, on multiplie."""),
    (3681, 4): dict(m=r"""Aire $=$ longueur $\times$ largeur, avec les dimensions réelles.""",
                    a=r"""Multiplier l'aire du plan par $50$ : on calcule avec les longueurs réelles."""),
    (3681, 5): dict(a=r"""Multiplier par $50$ : le lit serait plus grand que la chambre.""", img="tr3681_q5"),
    (3681, 6): dict(m=r"""Aire sur le plan, aire réelle en cm², puis leur quotient."""),
    # ---------------------------------------------------------------- 3686
    (3686, 1): dict(a=r"""Ajouter $2$ à l'abscisse et $3$ à l'ordonnée : on inverse droite et haut."""),
    (3686, 2): dict(m=r"""Depuis $R_1$ : $+2$ en abscisse, $-4$ en ordonnée.""",
                    a=r"""Ajouter $4$ à l'ordonnée : « vers le bas » veut dire $-4$."""),
    (3686, 3): dict(m=r"""On ajoute les déplacements : $3 + 2$ vers la droite, $2 - 4$ en hauteur.""",
                    a=r"""Additionner $2 + 4$ : on monte de $2$ puis on descend de $4$, soit $2$ vers le bas."""),
    (3686, 4): dict(m=r"""On applique $t_2$ à $R$, puis $t_1$ au point obtenu.""",
                    a=r"""Croire que l'ordre change l'arrivée : seul le point intermédiaire change."""),
    (3686, 5): dict(img="tr3686_q5"),
    (3686, 6): dict(m=r"""Le retour est la translation opposée.""",
                    a=r"""Garder les mêmes sens : on va vers la gauche et vers le haut.""", img="tr3686_q6"),
    # ---------------------------------------------------------------- 3687
    (3687, 1): dict(m=r"""Chaque côté est multiplié par $1{,}5$.""",
                    a=r"""Ajouter $1{,}5$ cm à chaque côté : on multiplie."""),
    (3687, 2): dict(m=r"""On additionne les six côtés de chaque logo.""",
                    a=r"""Multiplier le périmètre par $2{,}25$ : il suit les longueurs, $\times 1{,}5$."""),
    (3687, 3): dict(a=r"""Calculer $4 \times 4$ : le logo n'est pas un carré, on le découpe.""", img="tr3687_q3"),
    (3687, 4): dict(m=r"""On découpe le logo agrandi en deux rectangles.""",
                    a=r"""Calculer $12 \times 1{,}5$ : l'aire n'est pas multipliée par $1{,}5$.""",
                    img="tr3687_q4"),
    (3687, 5): dict(m=r"""Quotient des aires $27 \div 12$, comparé à $1{,}5 \times 1{,}5$."""),
    (3687, 6): dict(m=r"""$75 \div 12 = 6{,}25$, puis le nombre qui, multiplié par lui-même, donne $6{,}25$.""",
                    a=r"""Prendre $6{,}25$ comme coefficient des longueurs : c'est celui des aires."""),
    # ---------------------------------------------------------------- 3691
    (3691, 1): dict(m=r"""Deux droites perpendiculaires au sol sont parallèles.""",
                    a=r"""Dire « elles sont droites » : il faut citer la perpendicularité au sol."""),
    (3691, 2): dict(a=r"""Écrire $\dfrac{50}{200} = \dfrac{A'B'}{10}$ : la figurine va avec $50$, l'ombre avec $200$."""),
    (3691, 3): dict(m=r"""Coefficient $=$ hauteur de l'ombre $\div$ hauteur de la figurine.""",
                    a=r"""Calculer $10 \div 40$ : c'est le coefficient de réduction."""),
    (3691, 4): dict(m=r"""Toutes les longueurs de l'ombre sont multipliées par $4$.""",
                    a=r"""Ajouter $30$ cm à la largeur, comme à la hauteur : on multiplie par $4$."""),
    (3691, 5): dict(m=r"""Il faut un coefficient $100 \div 10 = 10$ : la figurine est à $200 \div 10$ cm.""", img="tr3691_q5"),
    (3691, 6): dict(m=r"""Nouveau coefficient $=$ distance de l'écran $\div$ distance de la figurine.""",
                    a=r"""Garder le coefficient $4$ : il dépend de la position de l'écran.""", img="tr3691_q6"),
}

ALT = {
    "tr3671_q5": "La forme bleue et son image verte, glissée de 6 carreaux : mêmes côtés codés, mêmes angles droits, même aire.",
    "tr3673_q4": "Les triangles ABC et A'B'C' sur quadrillage, chacun avec une base de 4 et une hauteur de 3 en pointillés : aire 4 × 3 ÷ 2 = 6 cm².",
    "tr3673_q6": "Le quadrilatère ABB'A' colorié en vert : [AB] et [A'B'] parallèles et de même longueur, [AA'] et [BB'] aussi : un parallélogramme.",
    "tr3675_q2": "Le rectangle de 3 cm sur 2 cm et son agrandissement de 6 cm sur 4 cm, avec leurs quatre angles droits codés.",
    "tr3675_q6": "Le rectangle de 3 cm sur 2 cm et son agrandissement de 7,5 cm sur 5 cm : coefficient 7,5 ÷ 3 = 2,5.",
    "tr3672_q1": "Dans le repère, la flèche de A(1 ; 1) à A'(4 ; 3) décomposée en 3 unités vers la droite puis 2 vers le haut.",
    "tr3672_q6": "Triangle rectangle de côtés 3 et 2 entre A et A' : AA' = racine de 13, environ 3,6 unités.",
    "tr3679_q3": "Le drapeau F et son image F3 : le point A va en E, 5 carreaux vers le bas puis 8 carreaux vers la droite.",
    "tr3684_q5": "Les quotients 12/6 = 2, 16/8 = 2 et 11/5 = 2,2 : ils ne sont pas égaux, GHI n'est pas un agrandissement de DEF.",
    "tr3684_q6": "Le triangle DEF de côtés 6, 8 et 5 et le triangle JKL de côtés 3, 4 et 2,5 : réduction de coefficient 0,5.",
    "tr3681_q2": "Le plan de la chambre avec ses dimensions réelles en vert : 4,5 m sur 3,5 m, porte de 90 cm.",
    "tr3681_q5": "Le plan de la chambre (9 cm sur 7 cm) avec le lit dessiné en vert : 4 cm sur 3,2 cm.",
    "tr3686_q5": "Le trajet du robot en deux étapes, racine de 13 puis racine de 20, en vert, et le trajet direct de racine de 29 en orange.",
    "tr3686_q6": "La flèche du retour, de R2 à R : 5 vers la gauche et 2 vers le haut.",
    "tr3687_q3": "Le logo de départ découpé en deux rectangles d'aires 8 et 4 : aire 12 cm².",
    "tr3687_q4": "Le logo agrandi découpé en deux rectangles d'aires 18 et 9 : aire 27 cm².",
    "tr3691_q5": "Lampe, figurine de 10 cm à 20 cm de la lampe et ombre de 1 m sur l'écran à 200 cm.",
    "tr3691_q6": "Lampe, figurine de 10 cm à 50 cm et écran à 300 cm : coefficient 6, ombre de 60 cm.",
}
