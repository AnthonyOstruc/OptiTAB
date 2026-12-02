# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 286 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Consigne du 30/11 : 10 exercices au plus, qui couvrent tout.
# Q[(Id, k)] : k = rang de la question dans le corrigé (exercices en parties : A1 = 1, A2 = 2…, puis B1…).
SAUVEGARDE = "avant_transition_20261130"

_D = "10 exercices max (consigne du 30/11) : "
RETIRES = {
    3630: _D + "nommer les triangles et écrire les rapports, déjà fait dans 3629 (figure c) et 3631",
    3632: _D + "coefficient de réduction, repris par 3631 (questions 6 et 7) et le cours",
    3634: _D + "tableau de proportionnalité, même calcul que 3631 avec le coefficient",
    3635: _D + "choisir les bons rapports, même travail que 3641 (corriger des erreurs)",
    3637: _D + "longueurs décimales, même démarche que 3631 et 3633",
    3638: _D + "deux parallèles, même calcul répété deux fois que 3633",
    3639: _D + "charpente : Thalès puis Pythagore, comme 3636 et 3647",
    3642: _D + "triangle rectangle et parallèle : Thalès puis Pythagore, comme 3636",
    3643: _D + "hauteur d'un arbre par visée, même démarche que 3636 (ombre)",
    3646: _D + "rectangle inscrit, calcul de Thalès déjà fait dans 3645 et 3644",
    3649: _D + "largeur d'une rivière par une équation, même démarche que 3640",
}

REMPLACE = [
    # ---------------------------------------------------------------- 3631 : question 7 ajoutée (agrandissement)
    (3631, r"""6. Calculer $\dfrac{AN}{AC}$ et $\dfrac{MN}{BC}$. Que remarque-t-on ?""",
     r"""6. Calculer $\dfrac{AN}{AC}$ et $\dfrac{MN}{BC}$. Que remarque-t-on ?
7. Par quel nombre faut-il multiplier les longueurs du triangle $AMN$ pour obtenir celles du triangle $ABC$ ?"""),
    (3631, r"""::: retenir
Ce nombre commun $0{,}6$ est le coefficient de réduction : chaque côté du petit triangle mesure $0{,}6$ fois le côté correspondant du grand.
:::""", r"""## Question 7 : L'agrandissement

::: methode
Pour passer du petit triangle au grand, on multiplie par $\dfrac{AB}{AM}$.
:::

::: etape Le coefficient
$$\frac{AB}{AM} = \frac{5}{3}$$
:::

::: etape Le contrôle
$AN \times \dfrac{5}{3} = 6 \times \dfrac{5}{3} = 10 = AC$.
:::

::: resultat
On multiplie par $\dfrac{5}{3}$ : le triangle $ABC$ est un agrandissement du triangle $AMN$.
:::

::: attention Erreur fréquente
Multiplier par $0{,}6$ : on trouverait des longueurs plus petites, alors que $ABC$ est le grand triangle.
:::

::: retenir
$AMN$ est une réduction de $ABC$ (coefficient $0{,}6$) ; $ABC$ est un agrandissement de $AMN$ (coefficient $\dfrac{5}{3}$).
:::"""),
    (3631, r"""6. Les deux rapports valent $0{,}6$, comme $\dfrac{AM}{AB}$.""",
     r"""6. Les deux rapports valent $0{,}6$, comme $\dfrac{AM}{AB}$.
7. Par $\dfrac{5}{3}$ : $ABC$ est un agrandissement de $AMN$."""),
    # ---------------------------------------------------------------- 3636 Q3 : une étape manquait
    (3636, r"""En haut le petit triangle $SBM$, en bas le grand triangle $SCN$, côté par côté.
:::
""", r"""En haut le petit triangle $SBM$, en bas le grand triangle $SCN$, côté par côté.
:::

::: etape Les côtés correspondants
$[SB]$ correspond à $[SC]$, $[SM]$ à $[SN]$, et les côtés parallèles $[BM]$ et $[CN]$ se correspondent.
:::
"""),
    # ---------------------------------------------------------------- 3633 : « à retenir » manquant
    (3633, r"""le réflexe est de calculer d'abord le côté entier $AB = AM + MB$, avant d'écrire les rapports.
:::""", r"""le réflexe est de calculer d'abord le côté entier $AB = AM + MB$, avant d'écrire les rapports.
:::

::: retenir
Au dénominateur, toujours un côté entier du grand triangle : $AB$, $AC$ ou $BC$.
:::"""),
    # ---------------------------------------------------------------- titres de parties en gras (sinon comptés comme questions)
    (3647, "## Partie A : L'escabeau ouvert\n\n## Question 1 : Les parallèles",
     "**Partie A : L'escabeau ouvert**\n\n## Question 1 : Les parallèles"),
    (3647, "## Partie B : Régler la chaîne\n\n## Question 1 : La chaîne fixée plus bas",
     "**Partie B : Régler la chaîne**\n\n## Question 1 : La chaîne fixée plus bas"),
    (3648, "## Partie A : Les supports\n\n## Question 1 : Les parallèles",
     "**Partie A : Les supports**\n\n## Question 1 : Les parallèles"),
    (3648, "## Partie B : La rampe\n\n## Question 1 : La longueur de la rampe",
     "**Partie B : La rampe**\n\n## Question 1 : La longueur de la rampe"),
]

Q = {
    # ---------------------------------------------------------------- 3629
    (3629, 1): dict(a=r"""Placer $M$ et $N$ sur des côtés qui ne partent pas du même sommet : ce n'est plus la configuration."""),
    (3629, 2): dict(a=r"""Mettre le grand triangle en haut dans un seul rapport : le petit triangle est toujours en haut."""),
    (3629, 3): dict(m=r"""On vérifie les trois conditions, une par une.""", img="tr3629_q3"),
    (3629, 4): dict(a=r"""Chercher le sommet commun en haut : c'est le point d'où partent les côtés qui portent $U$ et $V$."""),
    (3629, 5): dict(a=r"""Oublier le parallélisme : sans lui, les rapports ne sont pas égaux.""", img="tr3629_q5"),
    # ---------------------------------------------------------------- 3631
    (3631, 1): dict(m=r"""On cherche les trois conditions dans l'énoncé et sur le codage.""",
                    a=r"""Justifier par « ça se voit » : le parallélisme vient de l'énoncé."""),
    (3631, 2): dict(m=r"""Petit triangle en haut, grand triangle en bas, puis on remplace.""",
                    a=r"""Remplacer $AN$ par $NC$ : la longueur inconnue reste $AN$."""),
    (3631, 3): dict(a=r"""Calculer $\dfrac{5 \times 10}{3}$ : on multiplie $3$ et $10$, en diagonale, puis on divise par $5$.""",
                    img="tr3631_q3"),
    (3631, 4): dict(a=r"""Comparer $MN$ à $AC$ : $[MN]$ est parallèle à $[BC]$, c'est donc $BC$ qui lui correspond."""),
    (3631, 5): dict(m=r"""$N$ est sur $[AC]$ : $NC = AC - AN$.""", img="tr3631_q5"),
    (3631, 6): dict(m=r"""On calcule les deux quotients et on les compare à $\dfrac{AM}{AB}$.""",
                    a=r"""Calculer $\dfrac{AC}{AN}$ : on obtiendrait l'inverse, $\dfrac{10}{6}$."""),
    # ---------------------------------------------------------------- 3633
    (3633, 1): dict(a=r"""Prendre $MB = 6$ cm pour le côté : le côté entier est $AB = 10$ cm.""", img="tr3633_q1"),
    (3633, 2): dict(m=r"""On écrit les trois rapports, puis on remplace par $4$, $10$, $6$ et $5$.""",
                    a=r"""Écrire $\dfrac{4}{6}$ : le dénominateur est $AB$, pas $MB$."""),
    (3633, 3): dict(a=r"""Calculer $\dfrac{4 \times 6}{10} = 2{,}4$ : $AC$ serait plus court que $AN$, impossible."""),
    (3633, 4): dict(m=r"""$N$ est sur $[AC]$ : $NC = AC - AN$.""",
                    a=r"""Répondre $AC$ : la question porte sur le morceau $[NC]$."""),
    (3633, 5): dict(m=r"""Produit en croix avec $\dfrac{4}{10} = \dfrac{5}{BC}$.""",
                    a=r"""Trouver $BC$ plus petit que $MN$ : le côté du grand triangle doit être le plus long."""),
    (3633, 6): dict(m=r"""On cherche, dans l'égalité de Léo, le morceau mis à la place d'un côté entier.""", img="tr3633_q6"),
    # ---------------------------------------------------------------- 3636
    (3636, 1): dict(a=r"""Dire « ils ont l'air parallèles » : on le justifie par la perpendicularité au sol."""),
    (3636, 2): dict(m=r"""On cherche le point d'où partent les deux côtés qui portent $B$ et $M$.""",
                    a=r"""Prendre $C$ ou $N$ comme sommet commun : c'est $S$, le bout des deux ombres."""),
    (3636, 3): dict(a=r"""Mélanger l'ordre : petit triangle en haut dans les trois rapports."""),
    (3636, 4): dict(m=r"""On garde $\dfrac{SB}{SC} = \dfrac{BM}{CN}$, qui contient $CN$."""),
    (3636, 5): dict(a=r"""Additionner $2 + 1{,}5$ : on additionne les carrés, puis on prend la racine.""", img="tr3636_q5"),
    (3636, 6): dict(m=r"""On garde $\dfrac{SB}{SC} = \dfrac{SM}{SN}$, avec $SM = 2{,}5$ m.""",
                    a=r"""Prendre $SN = SC$ : $[SN]$ est l'hypoténuse, plus longue que $[SC]$."""),
    # ---------------------------------------------------------------- 3640
    (3640, 1): dict(m=r"""Un côté entier est la somme de ses deux morceaux.""",
                    a=r"""Écrire $AB = 4$ : on oublie le morceau inconnu $x$.""", img="tr3640_q1"),
    (3640, 2): dict(m=r"""$AC = AN + NC$.""",
                    a=r"""Prendre $AC = 6$ cm : c'est le morceau $NC$."""),
    (3640, 3): dict(m=r"""On remplace chaque longueur par sa valeur ou son expression en $x$."""),
    (3640, 4): dict(m=r"""Produit en croix, puis développement de $3(x + 4)$.""",
                    a=r"""Écrire $3x + 4$ : le $3$ multiplie aussi le $4$."""),
    (3640, 5): dict(m=r"""On regroupe les $x$ d'un côté, les nombres de l'autre.""",
                    a=r"""Écrire $9x + 3x$ : on soustrait $3x$ des deux côtés.""", img="tr3640_q5"),
    (3640, 6): dict(m=r"""Avec $AM = 2$ cm, $AB = 6$ cm : on garde $\dfrac{AM}{AB} = \dfrac{MN}{BC}$.""",
                    a=r"""Garder $AB = x + 4$ sans remplacer $x$ par $2$."""),
    # ---------------------------------------------------------------- 3641
    (3641, 1): dict(m=r"""$AB = AM + MB$.""",
                    a=r"""Prendre $AB = 3$ cm : c'est le morceau $AM$."""),
    (3641, 2): dict(a=r"""Associer $[MN]$ à $[AC]$ parce qu'il le touche en $N$ : il correspond au côté parallèle.""",
                    img="tr3641_q2"),
    (3641, 3): dict(m=r"""On garde $\dfrac{AM}{AB} = \dfrac{MN}{BC}$.""",
                    a=r"""Refaire le calcul de Zoé avec $AC$ : on retrouverait $4{,}5$ cm."""),
    (3641, 4): dict(m=r"""On vérifie que chaque dénominateur est un côté entier du grand triangle.""",
                    a=r"""Croire que $\dfrac{AN}{NC}$ marche aussi : ce rapport compare deux morceaux."""),
    (3641, 5): dict(m=r"""On compare d'abord le résultat à $AC$, puis on refait le produit en croix.""", img="tr3641_q5"),
    (3641, 6): dict(m=r"""Les trois rapports doivent donner le même nombre.""",
                    a=r"""Ne contrôler qu'un rapport : il faut les trois pour vérifier $MN$ et $AN$."""),
    # ---------------------------------------------------------------- 3644
    (3644, 1): dict(a=r"""Écrire $7\,500$ m : $7{,}5 \times 1\,000$ donne des centimètres, soit $75$ m.""", img="tr3644_q1"),
    (3644, 2): dict(a=r"""Mettre $MB = 4{,}5$ cm au dénominateur : le côté entier est $AB = 7{,}5$ cm."""),
    (3644, 3): dict(m=r"""On convertit avec l'échelle : $1$ cm sur le plan pour $10$ m en vrai.""",
                    a=r"""Répondre $2{,}4$ m : $2{,}4$ cm sur le plan représentent $24$ m."""),
    (3644, 4): dict(m=r"""Prix $=$ longueur réelle $\times$ prix d'un mètre.""",
                    a=r"""Multiplier la longueur du plan ($2{,}4$) par le prix."""),
    (3644, 5): dict(img="tr3644_q5"),
    # ---------------------------------------------------------------- 3645
    (3645, 1): dict(m=r"""On se demande si l'on peut tendre un décamètre de $B$ à $C$.""",
                    a=r"""Croire qu'il faut traverser l'étang : le calcul n'utilise que des longueurs prises sur la terre ferme."""),
    (3645, 2): dict(m=r"""$AB = AM + MB$.""",
                    a=r"""Garder $AB = 36$ m : c'est le morceau $MB$."""),
    (3645, 3): dict(m=r"""On garde $\dfrac{AM}{AB} = \dfrac{MN}{BC}$, qui contient $BC$."""),
    (3645, 4): dict(m=r"""Produit en croix pour $AC$, puis soustraction pour $NC$.""",
                    a=r"""Écrire $\dfrac{13}{48}$ : $AN$ correspond à $AC$, pas à $AB$."""),
    (3645, 5): dict(a=r"""Répondre $120$ min : ce sont $120$ secondes, soit $2$ minutes."""),
    (3645, 6): dict(m=r"""On compare les trajets $B \to A \to C$ et $B \to C$.""",
                    a=r"""Comparer avec $AB$ seul : le promeneur parcourt $BA + AC$.""", img="tr3645_q6"),
    # ---------------------------------------------------------------- 3647 (A : k = 1 à 3 ; B : 4 à 6)
    (3647, 1): dict(m=r"""Deux droites horizontales d'un même plan vertical sont parallèles.""",
                    a=r"""Oublier que la chaîne est tendue et horizontale : c'est ce qui donne le parallélisme."""),
    (3647, 2): dict(a=r"""Écrire $\dfrac{2}{0{,}5} = \dfrac{0{,}4}{BC}$ : le petit triangle reste en haut dans les deux rapports."""),
    (3647, 4): dict(m=r"""Même théorème avec $AM = 0{,}8$ m et $BC = 1{,}6$ m.""",
                    a=r"""Garder $MN = 0{,}4$ m : une chaîne fixée plus bas est plus longue.""", img="tr3647_q4"),
    (3647, 5): dict(m=r"""On calcule l'écartement que donnerait cette chaîne, puis on le compare à $1{,}5$ m.""",
                    a=r"""Comparer la chaîne ($0{,}35$ m) à $1{,}5$ m : c'est l'écartement qu'on compare."""),
    (3647, 6): dict(a=r"""Répondre « au plus $0{,}375$ m » : une chaîne plus courte rapproche les pieds.""", img="tr3647_q6"),
    # ---------------------------------------------------------------- 3648 (A : k = 1 à 4 ; B : 5 à 7)
    (3648, 1): dict(m=r"""Deux droites perpendiculaires à une même droite sont parallèles.""",
                    a=r"""Dire « les supports sont droits » : il faut qu'ils soient perpendiculaires au sol."""),
    (3648, 2): dict(a=r"""Mettre $AC = 12$ en haut : le petit triangle $ADR$ va au numérateur."""),
    (3648, 3): dict(m=r"""Même calcul avec $AE = 6$ m, puis $AF = 9$ m.""",
                    a=r"""Oublier que $E$ et $F$ sont plus loin de $A$ : les supports sont de plus en plus hauts."""),
    (3648, 4): dict(m=r"""On additionne les trois hauteurs.""",
                    a=r"""Compter aussi $[CB]$ ($0{,}6$ m) : ce n'est pas un support."""),
    (3648, 6): dict(m=r"""Pente $=$ hauteur $\div$ longueur horizontale.""",
                    a=r"""Diviser par la longueur de la rampe $AB$ au lieu de la longueur au sol $AC$.""", img="tr3648_q6"),
    (3648, 7): dict(a=r"""Donner une longueur maximale : plus la rampe est longue, plus la pente est douce.""", img="tr3648_q7"),
}

ALT = {
    "tr3629_q3": "Figure b seule : triangle EFG avec P sur [EF] et Q sur [EG] ; le segment [PQ] n'a aucune flèche : le parallélisme de (PQ) et (FG) n'est pas donné.",
    "tr3629_q5": "Les trois conditions : M sur le côté [AB] en orange, N sur le côté [AC] en bleu, (MN) parallèle à (BC) en violet.",
    "tr3631_q3": "Triangle ABC avec AM = 3 cm, AB = 5 cm, AC = 10 cm et AN = 6 cm en vert : 3/5 = AN/10, donc AN = 6 cm.",
    "tr3631_q5": "Le segment [AC] de 10 cm coupé en N : AN = 6 cm et NC = 4 cm, donc NC = AC − AN.",
    "tr3633_q1": "Le segment [AB] coupé en M : AM = 4 cm, MB = 6 cm, et le côté entier AB = 10 cm en vert.",
    "tr3633_q6": "Triangle ABC : le morceau [MB] de 6 cm en orange et le côté entier AB = 10 cm en vert, celui qu'il faut mettre au dénominateur.",
    "tr3636_q5": "Triangle SBM rectangle en B : SB = 2 m, BM = 1,5 m et l'hypoténuse SM = 2,5 m en vert ; SM² = 2² + 1,5² = 6,25.",
    "tr3640_q1": "Le segment [AB] coupé en M : AM = x en orange, MB = 4 cm, et le côté entier AB = x + 4 en vert.",
    "tr3640_q5": "Deux segments : AM = 2 sur AB = 6 et AN = 3 sur AC = 9 ; dans les deux cas, le premier tiers en vert.",
    "tr3641_q2": "Triangle ABC avec les côtés parallèles [MN] et [BC] en violet : c'est à [BC], et non à [AC], que correspond [MN].",
    "tr3641_q5": "Le segment [AC] de 7,5 cm : AN = 4,5 cm et NC = 3 cm ; au-dessus, en pointillés orange, les 12,5 cm de Sami, plus longs que AC.",
    "tr3644_q1": "Plan du terrain avec l'échelle 1 cm pour 10 m : AB = 75 m, AC = 90 m et BC = 60 m en vert.",
    "tr3644_q5": "Plan avec la nouvelle clôture : AM = 45 m et MN = 36 m en vert, AB = 75 m et BC = 60 m ; sur le plan, AM = 4,5 cm.",
    "tr3645_q6": "L'étang : le trajet du canard de B à C en vert (60 m), celui du promeneur par A en orange (48 m + 52 m = 100 m).",
    "tr3647_q4": "Escabeau : AB = 2 m, la chaîne fixée à 0,8 m du sommet mesure 0,64 m, l'écartement BC reste 1,6 m.",
    "tr3647_q6": "Escabeau : pour un écartement de 1,5 m, la chaîne fixée à 0,5 m du sommet doit mesurer au moins 0,375 m.",
    "tr3648_q6": "Triangle rectangle de la rampe : 12 m au sol et 0,6 m de hauteur ; pente 0,6 ÷ 12 = 0,05, soit 5 %.",
    "tr3648_q7": "Triangle rectangle d'une autre rampe : 0,8 m de hauteur, longueur au sol L d'au moins 16 m pour une pente de 5 %.",
    "cours_conditions": "À gauche, (MN) parallèle à (BC) codé par des flèches : le théorème s'applique ; à droite, (MN) n'est pas parallèle à (BC) : on ne peut rien dire.",
    "cours_perpendiculaires": "Deux poteaux verticaux (d) et (d') sur un sol horizontal, avec un angle droit chacun : perpendiculaires au sol, donc parallèles.",
    "cours_morceaux": "Le segment [AB] coupé en M : AM = 2,5 cm, MB = 1,5 cm et le côté entier AB = 4 cm en vert, à mettre au dénominateur.",
    "cours_tournee": "Configuration tournée : sommet commun S en bas, U sur [SR], V sur [ST], (UV) parallèle à (RT) penché ; SU/SR = SV/ST = UV/RT.",
}
