# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Ombres, phases de la Lune et éclipses » (physique-chimie 5e, notion 562).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (borne sous un lampadaire, carton et plaque transparente, piquet vu de dessus, ombre
sur quadrillage, lampe-carton-écran, aspects de la Lune, éclipse de Soleil et observateurs, alignement Soleil-Terre-Lune,
soirée du club d'astronomie).
Vérifications : verif_quiz.py (ombres recalculées par les rayons qui frôlent l'objet, direction opposée au Soleil,
tailles d'ombre selon les positions, fractions éclairées de la Lune, cônes d'ombre des éclipses, égalités recalculées,
données absentes des sources).
Parties = sections I à V du cours (cours_564.txt) ; quiz _P[0:2] et _P[2:5].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_562", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 562,
    "titre": "Ombres, phases de la Lune et éclipses",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : ombres
    {
        "id": "a1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "La borne sous le lampadaire",
        "partie": _P[0],
        "enonce": r"Le soir, un lampadaire éclaire une borne posée sur le trottoir (figure). Associer chaque zone à son nom.",
        "figure": "a1_enonce",
        "gauche": [r"La moitié de la borne tournée vers le lampadaire.",
                   r"La moitié de la borne opposée au lampadaire.",
                   r"La région de l’espace, derrière la borne, où la lumière n’arrive pas.",
                   r"La tache sombre dessinée sur le sol."],
        "droite": [r"La partie éclairée.", r"L’ombre propre.", r"Le cône d’ombre.", r"L’ombre portée."],
        "explication": r"""1. **La partie éclairée** : la moitié de la borne tournée vers le lampadaire reçoit sa lumière (figure).
2. **L’ombre propre et le cône d’ombre** : la moitié opposée ne reçoit pas de lumière, c’est l’ombre propre ; derrière la borne, la région de l’espace où la lumière n’arrive pas est le cône d’ombre.
3. **L’ombre portée** : là où le cône d’ombre rencontre le sol, on obtient une tache sombre : l’ombre portée.

::: resultat
Moitié tournée vers le lampadaire : partie éclairée ; moitié opposée : ombre propre ; région derrière la borne : cône d’ombre ; tache sur le sol : ombre portée.
:::

::: attention Erreur fréquente
Confondre ombre propre et ombre portée : l’ombre propre est sur l’objet lui-même, l’ombre portée est sur le sol ou sur un écran.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le carton de Maëlle",
        "partie": _P[0],
        "enonce": r"Maëlle éclaire un carton avec une lampe : une ombre sombre apparaît sur l’écran (figure). Elle affirme : « Si je remplace le carton par une plaque de plastique transparent de même taille, l’ombre portée sera aussi sombre. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Le carton** : il est opaque, il arrête la lumière ; derrière lui, l’écran ne reçoit rien et on voit une ombre portée sombre (figure).
2. **La plaque transparente** : elle laisse passer presque toute la lumière ; l’écran reste éclairé derrière elle.
3. **Conclure** : plus un objet est opaque, plus son ombre portée est sombre ; avec la plaque, on obtient presque pas d’ombre : Maëlle se trompe.

::: resultat
Faux : la plaque transparente laisse passer la lumière, elle ne donne presque pas d’ombre.
:::

::: attention Erreur fréquente
Croire que tout objet éclairé donne la même ombre : l’ombre n’existe que là où l’objet arrête la lumière.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La direction d’une ombre",
        "partie": _P[1],
        "enonce": r"En fin de matinée, le Soleil est au sud-est (figure). Dans quelle direction s’étend l’ombre du piquet planté dans la cour ?",
        "figure": "a3_enonce",
        "choix": [r"Vers le nord-ouest", r"Vers le sud-est", r"Vers le nord-est", r"Vers le sud-ouest"],
        "bonne": 0,
        "explication": r"""1. **Le principe** : le piquet est entre le Soleil et son ombre ; l’ombre se forme du côté opposé au Soleil (figure).
2. **La direction opposée** : l’opposé du sud est le nord, l’opposé de l’est est l’ouest ; l’opposé du sud-est est donc le nord-ouest.
3. **Conclure** : on obtient une ombre qui s’étend vers le nord-ouest.

::: resultat
L’ombre du piquet s’étend vers le nord-ouest.
:::

::: attention Erreur fréquente
Placer l’ombre du côté du Soleil : la lumière vient du Soleil, l’ombre se forme derrière l’objet, à l’opposé.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’ombre sur le quadrillage",
        "partie": _P[1],
        "enonce": r"Sur ce quadrillage (figure), la lampe est ponctuelle et le carton est vertical. Combien de carreaux mesure la hauteur de l’ombre portée sur l’écran ?",
        "figure": "a4_enonce",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["2", "3", "4"],
        "unite": "carreaux",
        "placeholder": "hauteur",
        "explication": r"""1. **Les rayons qui frôlent le carton** : on trace le rayon issu de la lampe qui passe par le haut du carton, et celui qui passe par le bas (figure).
2. **Prolonger jusqu’à l’écran** : l’écran est $3$ fois plus loin de la lampe que le carton ($6$ carreaux contre $2$) ; le haut du carton est $1$ carreau au-dessus de la lampe, le haut de l’ombre $3$ carreaux au-dessus ; de même en bas.
3. **Mesurer** : l’ombre va de la ligne $1$ à la ligne $7$ : $7 - 1 = 6$ ; on obtient $6$ carreaux.

::: resultat
L’ombre portée mesure $6$ carreaux de haut.
:::

::: attention Erreur fréquente
Répondre $2$, la hauteur du carton : l’écran étant plus loin de la lampe que le carton, l’ombre est plus grande que l’objet.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Faire varier la taille de l’ombre",
        "partie": _P[1],
        "enonce": r"Une lampe éclaire un carton ; son ombre se forme sur un écran (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Si on éloigne la lampe du carton, l’ombre sur l’écran grandit.",
            r"Si on rapproche le carton de la lampe, l’ombre sur l’écran grandit.",
            r"Si on monte la lampe, l’ombre ne bouge pas sur l’écran.",
            r"Si on recule l’écran, l’ombre sur l’écran grandit.",
            r"L’ombre portée sur l’écran est toujours plus petite que le carton.",
        ],
        "bonnes": [1, 3],
        "explication": r"""1. **La règle** : l’ombre est limitée par les rayons qui frôlent les bords du carton ; plus ces rayons s’écartent avant d’atteindre l’écran, plus l’ombre est grande (figure).
2. **Rapprocher le carton ou reculer l’écran** : les rayons s’écartent davantage avant l’écran, l’ombre grandit ; éloigner la lampe rend au contraire les rayons moins écartés, l’ombre rapetisse.
3. **Monter la lampe, comparer au carton** : une lampe plus haute fait descendre l’ombre sur l’écran ; ici l’écran est plus loin de la lampe que le carton, donc l’ombre est plus grande que lui ; on obtient deux affirmations justes.

::: resultat
Vraies : rapprocher le carton de la lampe fait grandir l’ombre ; reculer l’écran fait grandir l’ombre.
:::

::: attention Erreur fréquente
Croire que l’ombre grandit quand on éloigne la lampe : c’est l’inverse, l’ombre est d’autant plus grande que la lampe est proche du carton.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : phases de la Lune, éclipses, pièges
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Pourquoi la Lune change d’aspect",
        "partie": _P[2],
        "enonce": r"Au cours d’un même mois, la Lune change d’aspect (figure). Pourquoi ?",
        "figure": "b1_enonce",
        "choix": [r"Selon sa position autour de la Terre, on voit une partie plus ou moins grande de sa moitié éclairée par le Soleil.",
                  r"L’ombre de la Terre cache une partie plus ou moins grande de la Lune.",
                  r"La Lune produit sa propre lumière, plus ou moins forte selon les jours.",
                  r"Des nuages cachent chaque soir une partie différente de la Lune."],
        "bonne": 0,
        "explication": r"""1. **La Lune ne brille pas seule** : elle est éclairée par le Soleil ; sa moitié tournée vers le Soleil est toujours éclairée (figure).
2. **Le point de vue change** : en tournant autour de la Terre, la Lune nous montre une partie plus ou moins grande de cette moitié éclairée.
3. **Conclure** : on obtient les phases de la Lune, sans intervention de l’ombre de la Terre ni des nuages.

::: resultat
On voit, selon la position de la Lune autour de la Terre, une partie plus ou moins grande de sa moitié éclairée par le Soleil.
:::

::: attention Erreur fréquente
Attribuer les phases à l’ombre de la Terre : celle-ci n’atteint la Lune que lors d’une éclipse de Lune, à la pleine lune.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La Lune d’Adam",
        "partie": _P[2],
        "enonce": r"Adam observe la Lune ce soir (figure) : elle est éclairée à droite, sur plus de la moitié de son disque. Il affirme : « C’est une Lune croissante : la pleine lune aura lieu dans quelques jours. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Le côté éclairé** : vue de France, une Lune éclairée à droite est croissante : la partie éclairée visible grandit de soir en soir (figure).
2. **La part éclairée** : plus de la moitié du disque est éclairée ; c’est une Lune gibbeuse, entre le premier quartier et la pleine lune.
3. **Conclure** : la partie éclairée va encore grandir jusqu’au disque entier ; on obtient la pleine lune dans quelques jours : Adam a raison.

::: resultat
Vrai : c’est une Lune gibbeuse croissante, la pleine lune approche.
:::

::: attention Erreur fréquente
Croire qu’une Lune presque pleine est forcément décroissante : c’est le côté éclairé, ici le côté droit, qui indique si elle croît ou décroît.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger les aspects de la Lune",
        "partie": _P[2],
        "enonce": r"Ces cinq aspects de la Lune ont été observés au cours d’un même mois (figure), dans le désordre. Les ranger dans l’ordre d’observation, en commençant par le fin croissant.",
        "figure": "b3_enonce",
        "etapes": [r"Un fin croissant, éclairé à droite.",
                   r"La moitié droite éclairée : le premier quartier.",
                   r"Plus de la moitié éclairée, à droite : la Lune gibbeuse.",
                   r"Tout le disque éclairé : la pleine lune.",
                   r"La moitié gauche éclairée : le dernier quartier."],
        "explication": r"""1. **Le début** : après la nouvelle lune apparaît un fin croissant éclairé à droite ; la partie éclairée grandit ensuite chaque soir (figure).
2. **La Lune croissante** : vient le premier quartier (moitié droite), puis la Lune gibbeuse, puis la pleine lune, disque entier.
3. **La Lune décroissante** : la partie éclairée diminue, à gauche cette fois ; on obtient le dernier quartier en fin de série.

::: resultat
Ordre : fin croissant, premier quartier, Lune gibbeuse, pleine lune, puis dernier quartier.
:::

::: attention Erreur fréquente
Placer le dernier quartier juste après le premier quartier : entre les deux, la Lune passe par la pleine lune, environ deux semaines plus tard.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Qui voit le Soleil caché ?",
        "partie": _P[3],
        "enonce": r"Une éclipse de Soleil se produit ; quatre observateurs sont placés sur la Terre (figure). Lequel voit le Soleil entièrement caché ?",
        "figure": "b4_enonce",
        "choix": [r"L’observateur 1", r"L’observateur 2", r"L’observateur 3", r"L’observateur 4"],
        "bonne": 0,
        "explication": r"""1. **Le cône d’ombre de la Lune** : la Lune passe entre le Soleil et la Terre ; derrière elle s’étend son cône d’ombre, où la lumière du Soleil n’arrive pas (figure).
2. **Qui est dedans** : la pointe de ce cône touche la Terre en une petite région, celle de l’observateur 1 ; les observateurs 2 et 4 sont hors du cône, l’observateur 3 est du côté nuit.
3. **Conclure** : on obtient que seul l’observateur 1 voit le Soleil entièrement caché.

::: resultat
L’observateur 1 voit le Soleil entièrement caché.
:::

::: attention Erreur fréquente
Croire que toute la face éclairée de la Terre voit l’éclipse totale : le cône d’ombre de la Lune ne couvre qu’une petite région.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Soleil, Terre, Lune alignés",
        "partie": _P[4],
        "enonce": r"Le Soleil, la Terre et la Lune sont alignés dans cet ordre (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Il peut se produire une éclipse de Lune.",
            r"Ce jour-là, la Lune est pleine.",
            r"Ce phénomène n’est visible que depuis une petite région de la Terre.",
            r"La Lune se trouve dans l’ombre propre de la Terre.",
            r"On peut l’observer à l’œil nu, sans danger.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **L’astre au milieu** : c’est la Terre ; son cône d’ombre, derrière elle, atteint la Lune : c’est une éclipse de Lune, pas une éclipse de Soleil (figure).
2. **La phase et la visibilité** : la Lune est à l’opposé du Soleil, sa face éclairée est tournée vers nous : c’est la pleine lune ; elle est visible de tout le côté nuit de la Terre, et la regarder est sans danger.
3. **Le bon mot** : l’ombre propre de la Terre est sa moitié plongée dans la nuit ; la Lune, elle, est dans le cône d’ombre de la Terre ; on obtient trois affirmations justes.

::: resultat
Vraies : il peut se produire une éclipse de Lune ; ce jour-là, la Lune est pleine ; on peut l’observer à l’œil nu, sans danger.
:::

::: attention Erreur fréquente
Inverser les deux éclipses : Terre au milieu, c’est une éclipse de Lune ; Lune au milieu, c’est une éclipse de Soleil.
:::""",
        "figure_corrige": "b5_corrige",
    },
]
_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Ombres : propre, portée, taille et direction",
        "intro": "Nommer les parties d’une ombre, prévoir sa direction et sa taille selon les positions de la source, de l’objet et de l’écran.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Phases de la Lune et éclipses",
        "intro": "Expliquer les phases, les ranger dans l’ordre, reconnaître une éclipse de Soleil ou de Lune et éviter les pièges classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
