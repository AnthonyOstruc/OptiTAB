# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Relier des grandeurs et lire des graphiques » (4e, notion 259).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les six sections du cours ; quiz _P[0:2] (dépendance, tableur), _P[2:4] (représenter, lire),
_P[4:6] (proportionnalité, allure).
Données différentes du cours, des exercices et de la fiche : triangle équilatéral (P = 3c) ; citerne de 60 L qui
se vide de 4 L par minute ; tableur =3*A2, =A2^3, =A2+3, =A2/3 et =2*A2^2-5 ; rectangle de longueur 8 cm ;
pile de livres ; graduation 0, 5, 10, 20, 40 ; panneau solaire P = 300 - 25/3 (t - 12)² (maximum 300 W à 12 h,
225 W à 9 h et à 15 h) ; y = 1,5x ; points (2 ; 5), (4 ; 10), (6 ; 15) ; ascenseur, arrosoir, glaçon, balle ;
cuve (0 ; 0), (4 ; 20), (10 ; 32) ; pommes à 2,40 €/kg, disque, cercle, carte de 15 € + 3 € par entrée, y = 0,5x.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_259", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 259,
    "titre": "Relier des grandeurs et lire des graphiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : dépendance, tableau et tableur
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le périmètre d'un triangle équilatéral",
        "partie": _P[0],
        "enonce": r"Un triangle équilatéral a des côtés de longueur $c$, en cm. Quelle formule donne son périmètre $P$, en cm ?",
        "choix": [
            r"$P = 3c$",
            r"$P = c^3$",
            r"$P = c + 3$",
            r"$P = c^2$",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer la variable** : la longueur $c$ d'un côté ; les trois côtés d'un triangle équilatéral mesurent $c$ (figure).
2. **Traduire** : le périmètre est la somme des côtés, $P = c + c + c = 3c$.
3. **Tester sur une valeur simple** : pour $c = 5$ cm, $P = 3 \times 5 = 15$ cm, soit bien $5 + 5 + 5$.

::: resultat
$P = 3c$.
:::

::: attention Erreur fréquente
Écrire $P = c^3$ : $c^3 = c \times c \times c$ est un produit ; le périmètre est une **somme** de trois longueurs.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une citerne qui se vide",
        "partie": _P[0],
        "enonce": r"Une citerne contient $60$ L d'eau et se vide de $4$ L par minute. Au bout de $t$ minutes, il reste $V = 60 - 4t$ litres d'eau.",
        "reponse": True,
        "explication": r"""1. **Repérer la variable** : la durée $t$, en minutes ; le volume restant $V$ dépend de $t$ (figure).
2. **Traduire** : en $t$ minutes, la citerne perd $4 \times t$ litres, donc il reste $V = 60 - 4t$.
3. **Tester** : pour $t = 5$, $V = 60 - 20 = 40$ L ; pour $t = 15$, $V = 0$ : la citerne est vide. L'affirmation est vraie.

::: resultat
Vrai : $V = 60 - 4t$.
:::

::: attention Erreur fréquente
Écrire $V = 60 - 4$ : on oublie que la citerne perd $4$ L **à chaque** minute, donc $4t$ litres en $t$ minutes.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des formules de tableur",
        "partie": _P[1],
        "enonce": r"La cellule A2 contient un nombre. Associer chaque calcul à la formule à saisir dans le tableur.",
        "gauche": [
            r"le triple du nombre de A2",
            r"le cube du nombre de A2",
            r"le nombre de A2 augmenté de $3$",
            r"le tiers du nombre de A2",
        ],
        "droite": [r"`=3*A2`", r"`=A2^3`", r"`=A2+3`", r"`=A2/3`"],
        "explication": r"""1. **Toujours commencer par** `=` et utiliser le nom de la cellule, A2 (figure).
2. **Multiplier et diviser** : le triple s'écrit `=3*A2`, le tiers `=A2/3`.
3. **Ajouter et élever à une puissance** : augmenter de $3$ s'écrit `=A2+3` ; le cube, c'est la puissance $3$ : `=A2^3`.

::: resultat
Triple : `=3*A2` ; cube : `=A2^3` ; augmenté de $3$ : `=A2+3` ; tiers : `=A2/3`.
:::

::: attention Erreur fréquente
Confondre le triple et le cube : le triple est $3 \times$ le nombre (`*`), le cube est le nombre multiplié trois fois par lui-même (`^3`).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Ce qu'affiche le tableur",
        "partie": _P[1],
        "enonce": r"La cellule A2 contient le nombre $4$, et la cellule B2 contient la formule `=2*A2^2-5`. Quel nombre affiche la cellule B2 ?",
        "nature": "nombre",
        "reponses": ["27"],
        "acceptees": ["27"],
        "refusees": ["59", "3", "32", "11"],
        "placeholder": "un nombre",
        "explication": r"""1. **Remplacer A2 par sa valeur** : on calcule $2 \times 4^2 - 5$ (figure).
2. **Respecter les priorités** : d'abord la puissance, $4^2 = 16$, puis le produit, $2 \times 16 = 32$.
3. **Finir par la soustraction** : $32 - 5 = 27$.

::: resultat
La cellule B2 affiche $27$.
:::

::: attention Erreur fréquente
Calculer d'abord $2 \times 4 = 8$, puis $8^2 = 64$ et $64 - 5 = 59$ : la puissance porte seulement sur A2 et se calcule avant le produit.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le rectangle de longueur 8 cm",
        "partie": _P[0],
        "enonce": r"Un rectangle a une longueur de $8$ cm et une largeur de $x$ cm. Cocher les affirmations vraies.",
        "choix": [
            r"Son périmètre est $P = 16 + 2x$.",
            r"Son aire est $A = 8x$.",
            r"Pour $x = 3$, son périmètre est de $22$ cm.",
            r"Son périmètre est $P = 8 + x$.",
            r"Pour $x = 5$, son aire est de $13$ cm².",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le périmètre** : deux longueurs et deux largeurs, $P = 2 \times 8 + 2 \times x = 16 + 2x$ ; pour $x = 3$, $P = 16 + 6 = 22$ cm (figure).
2. **L'aire** : longueur fois largeur, $A = 8 \times x = 8x$ ; pour $x = 5$, $A = 40$ cm², et non $8 + 5 = 13$.
3. **Le piège** : $8 + x$ n'est que la moitié du périmètre (un demi-tour du rectangle).

::: resultat
Vraies : $P = 16 + 2x$ ; $A = 8x$ ; un périmètre de $22$ cm pour $x = 3$.
:::

::: attention Erreur fréquente
Additionner la longueur et la largeur pour trouver l'aire ($8 + 5 = 13$) : l'aire d'un rectangle est un **produit**.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : représenter et lire un graphique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Relier ou non les points",
        "partie": _P[2],
        "enonce": r"On représente la masse d'une pile de livres identiques en fonction du nombre de livres. Faut-il relier les points du graphique ?",
        "choix": [
            r"Non : le nombre de livres ne prend que des valeurs entières.",
            r"Oui : il faut toujours relier les points d'un graphique.",
            r"Oui : la masse peut prendre toutes les valeurs.",
            r"Non : on ne relie jamais les points d'un graphique.",
        ],
        "bonne": 0,
        "explication": r"""1. **Regarder la grandeur de départ** : c'est le nombre de livres, porté par l'axe horizontal (figure).
2. **Se demander quelles valeurs elle prend** : $1$, $2$, $3$… livres ; une pile de $2{,}5$ livres n'a pas de sens.
3. **Conclure** : on place les points sans les relier ; on ne relie que si la grandeur de départ peut prendre toutes les valeurs (une durée, une longueur).

::: resultat
Non : le nombre de livres ne prend que des valeurs entières, on ne relie pas les points.
:::

::: attention Erreur fréquente
Regarder la grandeur qui dépend (la masse) au lieu de la grandeur de départ : c'est la grandeur de l'axe horizontal qui décide.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une graduation",
        "partie": _P[2],
        "enonce": r"L'axe vertical ci-dessous est gradué $0$ ; $5$ ; $10$ ; $20$ ; $40$, avec des intervalles égaux. Cette graduation est correcte.",
        "figure": "b2",
        "reponse": False,
        "explication": r"""1. **Rappeler la règle** : des intervalles égaux sur un axe doivent représenter des écarts égaux (figure).
2. **Calculer les écarts** entre deux graduations voisines : $5$ ; $5$ ; $10$ ; $20$.
3. **Conclure** : les écarts ne sont pas égaux, la graduation n'est pas régulière. L'affirmation est fausse ; on pourrait graduer $0$ ; $10$ ; $20$ ; $30$ ; $40$.

::: resultat
Faux : les écarts $5$ ; $5$ ; $10$ ; $20$ ne sont pas égaux.
:::

::: attention Erreur fréquente
Écrire les valeurs utiles du tableau à intervalles égaux : la courbe serait déformée et les lectures fausses.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La puissance maximale",
        "partie": _P[3],
        "enonce": r"Le graphique donne la puissance électrique produite par un panneau solaire au cours d'une journée. Quelle est la puissance maximale produite ? Répondre en W.",
        "figure": "b3",
        "nature": "nombre",
        "reponses": ["300"],
        "acceptees": ["300"],
        "refusees": ["12", "325", "250"],
        "unite": "W",
        "placeholder": "une puissance en W",
        "explication": r"""1. **Lire les axes** : l'heure sur l'axe horizontal, la puissance (en W) sur l'axe vertical ; un carreau vertical vaut $25$ W (figure).
2. **Repérer le point le plus haut** de la courbe : il est atteint à $12$ h.
3. **Lire son ordonnée** sur l'axe vertical : $300$ W.

::: resultat
La puissance maximale est de $300$ W, atteinte à $12$ h.
:::

::: attention Erreur fréquente
Répondre $12$ : c'est l'heure à laquelle le maximum est atteint (sur l'axe horizontal), pas la valeur du maximum.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Pour quelles heures 225 W ?",
        "partie": _P[3],
        "enonce": r"Avec le même graphique, on cherche à quelles heures le panneau produit $225$ W. Ranger les étapes dans l'ordre.",
        "figure": "b3",
        "etapes": [
            r"Repérer $225$ W sur l'axe vertical.",
            r"Tracer la droite horizontale à la hauteur de $225$ W.",
            r"Repérer tous les points communs de cette droite et de la courbe.",
            r"Lire leurs abscisses sur l'axe horizontal : $9$ h et $15$ h.",
        ],
        "explication": r"""1. **Partir de l'axe vertical** : la valeur connue, $225$ W, est une puissance (figure).
2. **Tracer la droite horizontale** à cette hauteur et repérer **tous** ses points communs avec la courbe : il y en a deux.
3. **Lire les abscisses** : $9$ h et $15$ h.

::: resultat
Ordre : $225$ W sur l'axe vertical ; droite horizontale ; tous les points communs ; lecture de $9$ h et $15$ h.
:::

::: attention Erreur fréquente
S'arrêter au premier point (9 h) : la courbe monte puis redescend, elle atteint deux fois $225$ W.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Variations de la puissance",
        "partie": _P[3],
        "enonce": r"D'après le graphique du panneau solaire, cocher les affirmations vraies.",
        "figure": "b3",
        "choix": [
            r"La puissance augmente de $6$ h à $12$ h, puis diminue de $12$ h à $18$ h.",
            r"La puissance diminue de $0$ h à $6$ h.",
            r"La puissance est nulle à $6$ h et à $18$ h.",
            r"La puissance est la même à $10$ h et à $14$ h.",
            r"La puissance est plus grande à $16$ h qu'à $9$ h.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Parcourir la courbe de gauche à droite** : elle est horizontale à $0$ W jusqu'à $6$ h (la puissance est constante, nulle), monte jusqu'à $12$ h, redescend jusqu'à $18$ h, puis reste à $0$ (figure).
2. **Comparer des heures symétriques** : la courbe a la même hauteur à $10$ h et à $14$ h.
3. **Comparer $16$ h et $9$ h** : à $9$ h, la courbe est à $225$ W ; à $16$ h, elle est plus bas, vers $167$ W. La puissance est plus petite à $16$ h.

::: resultat
Vraies : elle augmente de $6$ h à $12$ h puis diminue ; nulle à $6$ h et à $18$ h ; la même à $10$ h et à $14$ h.
:::

::: attention Erreur fréquente
Dire qu'une partie horizontale « diminue » : quand la courbe est horizontale, la grandeur reste **constante**.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : proportionnalité, allure d'une courbe
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une formule de proportionnalité",
        "partie": _P[4],
        "enonce": r"Laquelle de ces formules décrit une situation de proportionnalité entre $x$ et $y$ ?",
        "choix": [
            r"$y = 1{,}5x$",
            r"$y = 1{,}5x + 2$",
            r"$y = x^2$",
            r"$y = 12 - x$",
        ],
        "bonne": 0,
        "explication": r"""1. **Rappeler la propriété** : $y$ est proportionnel à $x$ si son graphique est formé de points alignés avec l'origine, c'est-à-dire si $y = k \times x$ (figure).
2. **Tester l'origine** : pour $x = 0$, $y = 1{,}5x$ donne $0$, mais $1{,}5x + 2$ donne $2$ et $12 - x$ donne $12$.
3. **Tester l'alignement** : $y = x^2$ donne $(1\ ;\ 1)$, $(2\ ;\ 4)$, $(3\ ;\ 9)$, des points qui ne sont pas alignés.

::: resultat
$y = 1{,}5x$ : une droite qui passe par l'origine, de coefficient $1{,}5$.
:::

::: attention Erreur fréquente
Choisir $y = 1{,}5x + 2$ parce que son graphique est une droite : cette droite ne passe pas par l'origine.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Trois points et l'origine",
        "partie": _P[4],
        "enonce": r"Le graphique d'une grandeur $y$ en fonction de $x$ est formé des points $(2\ ;\ 5)$, $(4\ ;\ 10)$ et $(6\ ;\ 15)$. Il représente une situation de proportionnalité.",
        "reponse": True,
        "explication": r"""1. **Calculer les quotients** $y \div x$ : $5 \div 2 = 2{,}5$ ; $10 \div 4 = 2{,}5$ ; $15 \div 6 = 2{,}5$ (figure).
2. **Interpréter** : les quotients sont égaux, donc $y = 2{,}5x$ ; les trois points sont sur la droite qui passe par l'origine.
3. **Conclure** : les points sont alignés avec l'origine ; c'est une situation de proportionnalité. L'affirmation est vraie.

::: resultat
Vrai : les points sont alignés avec l'origine, $y = 2{,}5x$.
:::

::: attention Erreur fréquente
Regarder seulement les écarts ($+2$ en $x$, $+5$ en $y$) : des écarts réguliers montrent un alignement, mais il faut **aussi** vérifier l'origine.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Situations et allures de courbes",
        "partie": _P[5],
        "enonce": r"Associer chaque situation, décrite en fonction du temps, à l'allure de sa courbe.",
        "gauche": [
            r"un ascenseur arrêté à un étage : son altitude",
            r"un arrosoir rempli à un robinet au débit constant : le volume d'eau",
            r"un glaçon qui fond : sa masse",
            r"une balle lancée vers le haut : sa hauteur",
        ],
        "droite": [
            r"un palier horizontal",
            r"une droite qui monte",
            r"une courbe qui descend",
            r"une courbe qui monte puis redescend",
        ],
        "explication": r"""1. **Une grandeur qui ne change pas** donne un palier horizontal : l'altitude de l'ascenseur arrêté (figure).
2. **Une grandeur qui varie régulièrement** donne une partie rectiligne : le volume de l'arrosoir augmente du même nombre de litres chaque seconde.
3. **Une grandeur qui diminue** donne une courbe qui descend (la masse du glaçon) ; **un sommet** correspond au maximum de hauteur de la balle.

::: resultat
Ascenseur : palier ; arrosoir : droite qui monte ; glaçon : courbe qui descend ; balle : courbe qui monte puis redescend.
:::

::: attention Erreur fréquente
Prendre la courbe pour un dessin de la situation : la courbe de la balle n'est pas forcément le chemin de la balle, elle donne sa hauteur à chaque instant.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La partie la plus raide",
        "partie": _P[5],
        "enonce": r"Le graphique donne le volume d'eau dans une cuve pendant son remplissage. Sur la partie la plus raide de la courbe, de combien de litres le volume augmente-t-il chaque minute ?",
        "figure": "c4",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["2", "20", "4"],
        "unite": "L",
        "placeholder": "un nombre de litres",
        "explication": r"""1. **Repérer la partie la plus raide** : la première, de $0$ à $4$ min (figure).
2. **Lire ses extrémités** : le volume passe de $0$ L à $20$ L en $4$ min.
3. **Calculer l'augmentation par minute** : $20 \div 4 = 5$ L par minute ; sur la deuxième partie, $12 \div 6 = 2$ L par minute seulement.

::: resultat
Sur la partie la plus raide, le volume augmente de $5$ L chaque minute.
:::

::: attention Erreur fréquente
Répondre $20$ : c'est l'augmentation sur $4$ minutes ; on divise par la durée pour obtenir l'augmentation **par minute**.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Proportionnel ou non ?",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Des pommes coûtent $2{,}40$ € le kg : le graphique du prix en fonction de la masse est une droite qui passe par l'origine.",
            r"L'aire d'un disque est proportionnelle à son rayon.",
            r"Le périmètre d'un cercle est proportionnel à son rayon.",
            r"Avec une carte à $15$ €, puis $3$ € par entrée, le prix payé est proportionnel au nombre d'entrées.",
            r"Si $y = 0{,}5x$, le point $(8\ ;\ 4)$ est sur une droite qui passe par l'origine.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les formules de la forme $y = k \times x$** : prix $= 2{,}4 \times$ masse ; périmètre $= 2\pi \times$ rayon ; $y = 0{,}5x$, et $0{,}5 \times 8 = 4$. Leurs graphiques sont des droites qui passent par l'origine (figure).
2. **L'aire du disque** : $A = \pi r^2$ ; doubler le rayon multiplie l'aire par $4$, pas par $2$.
3. **La carte** : prix $= 15 + 3n$ ; pour $0$ entrée, on paie déjà $15$ € : la droite ne passe pas par l'origine.

::: resultat
Vraies : le prix des pommes ; le périmètre du cercle ; le point $(8\ ;\ 4)$ pour $y = 0{,}5x$.
:::

::: attention Erreur fréquente
Croire que « plus le rayon est grand, plus l'aire est grande » suffit : deux grandeurs qui augmentent ensemble ne sont pas forcément proportionnelles.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Formules et tableur",
        "intro": "Exprimer une grandeur en fonction d'une autre par une formule, la tester, puis l'écrire et la calculer dans un tableur.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Représenter et lire un graphique",
        "intro": "Relier ou non les points, graduer un axe, puis lire sur un graphique une valeur, un maximum et des variations.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Proportionnalité et allure des courbes",
        "intro": "Reconnaître la proportionnalité sur un graphique ou une formule, puis interpréter paliers, parties rectilignes et pentes.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
