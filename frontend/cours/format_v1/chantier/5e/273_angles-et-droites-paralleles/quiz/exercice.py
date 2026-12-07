# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Angles et droites parallèles » (5e, notion 273).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le plan d'un quartier (figure) : rue des Tilleuls (d) parallèle à la rue des Écoles (e), avenue (s) qui les coupe en
P et Q à 66° ; chemin [PT] perpendiculaire à l'avenue. MPQ = 114° au rapporteur ; NPQ = 66° (supplémentaires) ;
MPT = 114° − 90° = 24° ; NPR = 114° (opposés par le sommet) ; MPQ et PQV ne sont pas alternes-internes ;
PQV = 180° − 114° = 66° ; les huit angles valent 66° ou 114° ; l'allée (g) : 63° ≠ 66°, pas parallèle.
Cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Nommer et mesurer un angle",
    "Angles adjacents, complémentaires, supplémentaires",
    "Angles opposés par le sommet",
    "Deux droites coupées par une sécante",
    "Angles et droites parallèles",
]
_MES, _VOC, _OPP, _SEC, _PAR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les angles du quartier",
    "intro": "Une épreuve en 8 questions : mesurer au rapporteur, calculer des angles, reconnaître leur position et démontrer qu’une allée n’est pas parallèle à une rue.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Voici le plan d’un quartier (figure). La rue des Tilleuls $(d)$ et la rue des Écoles $(e)$ sont parallèles ; l’avenue $(s)$ les coupe en $P$ et en $Q$. Un chemin piéton $[PT]$ part de $P$, perpendiculairement à l’avenue. Les points $M$ et $N$ sont sur $(d)$, les points $U$ et $V$ sur $(e)$, et le point $R$ est sur l’avenue, au-delà de $P$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Mesurer au rapporteur",
            "partie": _MES,
            "enonce": r"Léna mesure l’angle $\widehat{MPQ}$ avec son rapporteur (figure). Quelle est sa mesure ?",
            "figure": "x1_enonce",
            "choix": [r"$114^\circ$", r"$66^\circ$", r"$104^\circ$", r"$134^\circ$"],
            "bonne": 0,
            "explication": r"""1. **Placer le rapporteur** : son centre est sur le sommet $P$ et la ligne du zéro sur le côté $[PM)$ (figure).
2. **Choisir la graduation** : $[PM)$ passe par le $0$ de la graduation extérieure ; on suit cette graduation jusqu’à $[PQ)$ et on lit $114^\circ$.
3. **Contrôler** : l’angle $\widehat{MPQ}$ est obtus, sa mesure dépasse $90^\circ$ : $114^\circ$ est cohérent, $66^\circ$ ne l’est pas.

::: resultat
$\widehat{MPQ} = 114^\circ$
:::

::: attention Erreur fréquente
Lire la graduation intérieure, qui part de $0$ de l’autre côté : on obtient $66^\circ$, la mesure d’un angle aigu.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Deux angles en P",
            "partie": _VOC,
            "enonce": r"L’angle $\widehat{MPQ}$ mesure $114^\circ$. Noa affirme que $\widehat{NPQ}$ mesure $66^\circ$, car les angles $\widehat{MPQ}$ et $\widehat{NPQ}$ sont supplémentaires.",
            "reponse": True,
            "explication": r"""1. **Repérer la configuration** : $M$, $P$ et $N$ sont alignés sur la rue $(d)$ ; les angles $\widehat{MPQ}$ et $\widehat{NPQ}$ sont adjacents, de côté commun $[PQ)$ (figure).
2. **La propriété** : deux angles adjacents qui forment un angle plat sont supplémentaires ; la somme de leurs mesures vaut $180^\circ$.
3. **Calculer** : $180^\circ - 114^\circ = 66^\circ$ : Noa a raison.

::: resultat
Vrai : $114^\circ + 66^\circ = 180^\circ$.
:::

::: attention Erreur fréquente
Confondre avec « complémentaires » (somme de $90^\circ$) : $114^\circ$ dépasse déjà $90^\circ$, aucun angle ne peut le compléter jusqu’à $90^\circ$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’angle du chemin",
            "partie": _VOC,
            "enonce": r"Le chemin $[PT]$ est perpendiculaire à l’avenue : $\widehat{QPT} = 90^\circ$. Sachant que $\widehat{MPQ} = 114^\circ$, combien mesure l’angle $\widehat{MPT}$, en degrés ?",
            "nature": "nombre",
            "reponses": ["24"],
            "placeholder": "mesure en degrés",
            "unite": "°",
            "acceptees": ["24"],
            "refusees": ["66", "114", "204", "156"],
            "explication": r"""1. **Des angles adjacents** : $[PT)$ est entre $[PQ)$ et $[PM)$ ; l’angle $\widehat{MPQ}$ est partagé en $\widehat{QPT}$ et $\widehat{TPM}$ (figure).
2. **Les mesures s’ajoutent** : $\widehat{QPT} + \widehat{TPM} = \widehat{MPQ}$, c’est-à-dire $90^\circ$ plus l’angle cherché donne $114^\circ$.
3. **Calculer** : $\widehat{MPT}$ mesure $114^\circ - 90^\circ = 24^\circ$.

::: resultat
$24^\circ$
:::

::: attention Erreur fréquente
Ajouter l’angle droit au lieu de le retirer : $114^\circ + 90^\circ = 204^\circ$ est impossible, car $\widehat{MPT}$ n’est qu’une partie de $\widehat{MPQ}$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L’angle opposé",
            "partie": _OPP,
            "enonce": r"Combien mesure l’angle $\widehat{NPR}$ ?",
            "choix": [r"$114^\circ$", r"$66^\circ$", r"$24^\circ$", r"$156^\circ$"],
            "bonne": 0,
            "explication": r"""1. **Repérer la configuration** : la rue $(d)$ et l’avenue $(s)$ se coupent en $P$ ; $\widehat{NPR}$ et $\widehat{MPQ}$ ont le même sommet et leurs côtés sont dans le prolongement l’un de l’autre (figure).
2. **La propriété** : deux angles opposés par le sommet ont la même mesure.
3. **Conclure et contrôler** : $\widehat{NPR}$ mesure $114^\circ$ ; il forme un angle plat avec $\widehat{NPQ}$, et $114^\circ + 66^\circ = 180^\circ$.

::: resultat
$114^\circ$
:::

::: attention Erreur fréquente
Répondre $66^\circ$ : c’est la mesure de $\widehat{NPQ}$, l’angle adjacent à $\widehat{NPR}$ ; l’angle opposé par le sommet à $\widehat{MPQ}$ est celui qui lui fait face.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Alternes-internes ?",
            "partie": _SEC,
            "enonce": r"Noé affirme que les angles $\widehat{MPQ}$ et $\widehat{PQV}$ sont alternes-internes.",
            "reponse": False,
            "explication": r"""1. **Les conditions** : deux angles alternes-internes ont des sommets différents, sont entre $(d)$ et $(e)$, et sont de part et d’autre de la sécante $(s)$ (figure).
2. **Vérifier** : $\widehat{MPQ}$ (sommet $P$) et $\widehat{PQV}$ (sommet $Q$) sont bien entre les deux rues, mais tous les deux à droite de l’avenue, du même côté.
3. **Conclure** : ils ne sont pas alternes-internes ; l’alterne-interne de $\widehat{MPQ}$ est $\widehat{PQU}$, de l’autre côté de l’avenue.

::: resultat
Faux : $\widehat{MPQ}$ et $\widehat{PQV}$ sont du même côté de $(s)$.
:::

::: attention Erreur fréquente
Ne vérifier que « entre les deux droites » : « alternes » veut dire de part et d’autre de la sécante.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un angle au carrefour Q",
            "partie": _PAR,
            "enonce": r"Les rues $(d)$ et $(e)$ sont parallèles et $\widehat{MPQ} = 114^\circ$. Combien mesure l’angle $\widehat{PQV}$, en degrés ?",
            "nature": "nombre",
            "reponses": ["66"],
            "placeholder": "mesure en degrés",
            "unite": "°",
            "acceptees": ["66"],
            "refusees": ["114", "24", "90"],
            "explication": r"""1. **Un angle alterne-interne** : $\widehat{PQU}$ et $\widehat{MPQ}$ sont alternes-internes (figure).
2. **On sait que… Or… Donc…** : on sait que $(d) \parallel (e)$ ; or deux droites parallèles coupées par une sécante forment des angles alternes-internes de même mesure ; donc $\widehat{PQU} = 114^\circ$.
3. **L’angle plat** : $U$, $Q$ et $V$ sont alignés, donc $\widehat{PQV}$ mesure $180^\circ - 114^\circ = 66^\circ$.

::: resultat
$66^\circ$
:::

::: attention Erreur fréquente
Répondre $114^\circ$ en prenant $\widehat{PQV}$ pour l’alterne-interne de $\widehat{MPQ}$ : il est du même côté de l’avenue.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les huit angles",
            "partie": _PAR,
            "enonce": r"Les rues $(d)$ et $(e)$ sont parallèles et l’avenue fait avec elles des angles de $66^\circ$ et de $114^\circ$. Cocher toutes les affirmations justes.",
            "choix": [
                r"$\widehat{NPQ}$ et $\widehat{PQV}$ sont alternes-internes.",
                r"$\widehat{MPQ}$ et $\widehat{PQV}$ ont la même mesure.",
                r"$\widehat{RPM}$ et $\widehat{PQV}$ sont correspondants.",
                r"Aux deux carrefours, les huit angles ne prennent que deux mesures : $66^\circ$ et $114^\circ$.",
                r"$\widehat{NPQ}$ et $\widehat{MPQ}$ sont opposés par le sommet.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Repérer les positions** : $\widehat{NPQ}$ (à gauche de $(s)$) et $\widehat{PQV}$ (à droite) sont entre les rues, de part et d’autre de l’avenue : alternes-internes ; $\widehat{RPM}$ et $\widehat{PQV}$ sont tous deux au-dessus de leur rue et à droite de l’avenue : correspondants (figure).
2. **Utiliser le parallélisme** : alternes-internes et correspondants ont la même mesure ; avec les angles opposés par le sommet et les angles plats, les huit angles valent $66^\circ$ ou $114^\circ$.
3. **Les affirmations fausses** : $\widehat{MPQ}$ mesure $114^\circ$ et $\widehat{PQV}$ mesure $66^\circ$ ; $\widehat{NPQ}$ et $\widehat{MPQ}$ ont un côté commun : ils sont adjacents et supplémentaires, pas opposés par le sommet.

::: resultat
Vraies : $\widehat{NPQ}$ et $\widehat{PQV}$ sont alternes-internes ; $\widehat{RPM}$ et $\widehat{PQV}$ sont correspondants ; les huit angles ne prennent que deux mesures, $66^\circ$ et $114^\circ$.
:::

::: attention Erreur fréquente
Appeler « opposés par le sommet » deux angles qui ont un côté commun : deux angles opposés par le sommet ont leurs côtés dans le prolongement l’un de l’autre.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L’allée des Saules",
            "partie": _PAR,
            "enonce": r"L’allée des Saules $(g)$ coupe l’avenue en $K$, plus bas sur le plan. On a mesuré les angles marqués : $66^\circ$ en $Q$ et $63^\circ$ en $K$ (figure). L’allée est-elle parallèle à la rue des Écoles $(e)$ ?",
            "figure": "x8_enonce",
            "choix": [
                r"Non : si elles étaient parallèles, ces angles correspondants seraient égaux ; or $66^\circ \neq 63^\circ$.",
                r"Oui : sur le plan, les deux droites semblent parallèles.",
                r"Oui : $66^\circ$ et $63^\circ$ sont presque égaux.",
                r"Non : deux angles correspondants ne sont jamais égaux.",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer la position des angles** : en $Q$ et en $K$, les angles marqués sont tous deux sous leur droite et à gauche de l’avenue : ils sont correspondants (figure).
2. **Raisonner** : si $(g)$ et $(e)$ étaient parallèles, ces angles correspondants auraient la même mesure.
3. **Conclure** : or $66^\circ \neq 63^\circ$, donc l’allée $(g)$ n’est pas parallèle à la rue des Écoles.

::: resultat
Non : $66^\circ \neq 63^\circ$, les deux droites ne sont pas parallèles.
:::

::: attention Erreur fréquente
Conclure au parallélisme parce que « ça se voit » sur le plan : un écart de $3^\circ$ se voit à peine ; seules les mesures permettent de conclure.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
