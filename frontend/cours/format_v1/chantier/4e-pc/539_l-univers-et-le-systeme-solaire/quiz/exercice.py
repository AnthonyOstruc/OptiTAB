# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « L'Univers et le système solaire » (PC 4e, notion 539).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
Une soirée au club d'astronomie : Saturne (à 1 350 millions de km de la Terre ce soir-là) et son satellite Titan,
l'étoile Arcturus (37 al), la galaxie M81 (12 millions d'al).
1 350 ÷ 150 = 9 UA ; 1 350 000 000 ÷ 300 000 = 4 500 s = 75 min ; 12 × 10^6 × 9,46 × 10^12 ≈ 1,1 × 10^20 km.
Six parties du cours, dans l'ordre (P0, P0, P1, P2, P3, P4, P5, P5). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le système solaire",
    "Les distances dans le système solaire",
    "La vitesse de la lumière et l’année-lumière",
    "Étoiles, galaxies et Univers",
    "Ordres de grandeur et puissances de dix",
    "Voir loin, c’est voir dans le passé",
]
_SYSTEME, _DISTANCES, _LUMIERE, _GALAXIES, _PUISSANCES, _PASSE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une soirée au club d’astronomie",
    "intro": "Une épreuve en 8 questions : étoiles et planètes, unité astronomique, vitesse de la lumière, galaxies, puissances de dix, voir dans le passé.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Au club d’astronomie, Inès observe au télescope plusieurs astres (figure) : Saturne et son satellite Titan, l’étoile Arcturus et la galaxie M81.

Données : ce soir-là, Saturne est à $1~350$ millions de km de la Terre ; Arcturus est à $37$ années-lumière (al) et M81 à $12$ millions d’al ; $1$ UA $= 150$ millions de km ; vitesse de la lumière : $300~000$ km/s ; $1$ al $\approx 9{,}46 \times 10^{12}$ km.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Produire sa lumière",
            "partie": _SYSTEME,
            "enonce": r"Parmi ces astres, lequel produit sa propre lumière ?",
            "choix": [
                r"Arcturus.",
                r"Saturne.",
                r"Titan.",
                r"La Lune.",
            ],
            "bonne": 0,
            "explication": r"""1. **Une étoile** : Arcturus est une étoile, comme le Soleil ; c’est une énorme boule de gaz très chaude qui produit sa propre lumière (figure).
2. **Une planète** : Saturne ne produit pas de lumière ; elle renvoie celle du Soleil.
3. **Des satellites** : Titan tourne autour de Saturne et la Lune autour de la Terre ; eux aussi renvoient la lumière du Soleil.

::: resultat
Arcturus.
:::

::: attention Erreur fréquente
Croire qu’un astre qui brille produit sa lumière : planètes et satellites brillent parce qu’ils sont éclairés par le Soleil.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La lumière de Titan",
            "partie": _SYSTEME,
            "enonce": r"Affirmation : « Titan, le satellite de Saturne, produit la lumière qu’Inès voit dans le télescope. »",
            "reponse": False,
            "explication": r"""1. **Un satellite** : Titan tourne autour de Saturne ; comme les planètes, il ne produit pas de lumière (figure).
2. **Le trajet de la lumière** : la lumière part du Soleil, éclaire Titan, et une partie est renvoyée vers la Terre, jusqu’au télescope.
3. **La conclusion** : Inès voit la lumière du Soleil renvoyée par Titan. L’affirmation est fausse.

::: resultat
Faux : Titan renvoie la lumière du Soleil.
:::

::: attention Erreur fréquente
Confondre « briller » et « produire de la lumière » : seules les étoiles produisent leur lumière.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Saturne en UA",
            "partie": _DISTANCES,
            "enonce": r"Exprimer en unités astronomiques (UA) la distance entre la Terre et Saturne ce soir-là.",
            "nature": "nombre",
            "reponses": ["9"],
            "acceptees": ["9", "9,0"],
            "refusees": ["202500", "1500", "1200"],
            "unite": "UA",
            "placeholder": "distance en UA",
            "explication": r"""1. **La distance en millions de km** : $1~350$ millions de km (figure).
2. **La conversion** : $1$ UA vaut $150$ millions de km ; on divise donc par $150$.
3. **Le calcul** : $1~350 \div 150 = 9$ UA : Saturne est ce soir $9$ fois plus loin de nous que le Soleil.

::: resultat
$9$ UA.
:::

::: attention Erreur fréquente
Multiplier par $150$ au lieu de diviser : on passe des km aux UA en divisant, car une UA est une très grande longueur.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La lumière de Saturne",
            "partie": _LUMIERE,
            "enonce": r"Combien de temps la lumière renvoyée par Saturne met-elle pour arriver jusqu’au télescope ? Donner la réponse en minutes.",
            "nature": "nombre",
            "reponses": ["75"],
            "acceptees": ["75"],
            "refusees": ["4500", "4,5", "45"],
            "unite": "min",
            "placeholder": "durée en min",
            "explication": r"""1. **La distance en km** : $1~350$ millions de km $= 1~350~000~000$ km (figure).
2. **La durée en secondes** : $1~350~000~000 \div 300~000 = 4~500$ s.
3. **En minutes** : $4~500 \div 60 = 75$ min, soit $1$ h $15$ min.

::: resultat
$75$ min.
:::

::: attention Erreur fréquente
Donner $4~500$ : c’est la durée en secondes ; on divise par $60$ pour l’avoir en minutes.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Une étoile et une galaxie",
            "partie": _GALAXIES,
            "enonce": r"Arcturus est à $37$ al et M81 à $12$ millions d’al. Notre galaxie, la Voie lactée, mesure environ $100~000$ al de diamètre. Que peut-on en déduire ?",
            "choix": [
                r"Arcturus est une étoile de notre galaxie ; M81 est une autre galaxie, bien plus lointaine.",
                r"M81 est une étoile de notre galaxie, plus brillante qu’Arcturus.",
                r"Arcturus et M81 sont deux galaxies voisines de la Voie lactée.",
                r"M81 fait partie du système solaire, comme Saturne.",
            ],
            "bonne": 0,
            "explication": r"""1. **Arcturus** : $37$ al, c’est très peu à côté des $100~000$ al de la Voie lactée ; c’est une étoile de notre galaxie (figure).
2. **M81** : $12$ millions d’al, c’est bien plus que la taille de la Voie lactée ; c’est une autre galaxie, un immense ensemble d’étoiles.
3. **Le système solaire** : il ne contient que le Soleil, ses planètes et les petits corps qui l’entourent ; M81 en est infiniment plus loin.

::: resultat
Arcturus est une étoile de notre galaxie ; M81 est une autre galaxie, bien plus lointaine.
:::

::: attention Erreur fréquente
Prendre une galaxie pour une étoile : à l’œil nu ou dans un petit télescope, une galaxie lointaine n’est qu’une petite tache floue.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "L’ordre de grandeur",
            "partie": _PUISSANCES,
            "enonce": r"La distance de M81 s’écrit, en km, sous la forme $a \times 10^{n}$. Quel est son ordre de grandeur ? Donner l’exposant $n$ de la puissance de dix $10^{n}$ km la plus proche.",
            "nature": "nombre",
            "reponses": ["20"],
            "acceptees": ["20"],
            "refusees": ["7", "19", "13"],
            "unite": "",
            "placeholder": "exposant",
            "explication": r"""1. **En al, avec une puissance de dix** : $12$ millions d’al $= 1{,}2 \times 10^{7}$ al (figure).
2. **En km** : $1{,}2 \times 10^{7} \times 9{,}46 \times 10^{12} \approx 11{,}4 \times 10^{19}$ km, soit $1{,}1 \times 10^{20}$ km en notation scientifique.
3. **L’ordre de grandeur** : $1{,}1$ est proche de $1$, donc la puissance de dix la plus proche est $10^{20}$ km.

::: resultat
$n = 20$ : environ $10^{20}$ km.
:::

::: attention Erreur fréquente
Garder $11{,}4 \times 10^{19}$ : ce n’est pas une notation scientifique ; $11{,}4$ dépasse $10$, il faut l’écrire $1{,}14 \times 10^{20}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Voir dans le passé",
            "partie": _PASSE,
            "enonce": r"Inès regarde Saturne puis Arcturus. Cocher les affirmations vraies.",
            "choix": [
                r"La lumière d’Arcturus reçue ce soir est partie il y a $37$ ans.",
                r"Inès voit Saturne telle qu’elle était il y a $75$ minutes.",
                r"Inès voit Arcturus telle qu’elle est exactement ce soir.",
                r"Si Arcturus cessait de briller ce soir, on la verrait encore pendant $37$ ans.",
                r"La lumière d’Arcturus va plus vite que celle de Saturne, car elle vient de plus loin.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Arcturus** : à $37$ al, sa lumière met $37$ ans pour nous parvenir ; on la voit telle qu’elle était il y a $37$ ans (vrai), pas telle qu’elle est ce soir (faux) (figure).
2. **Saturne** : sa lumière met $75$ min ; on la voit telle qu’elle était il y a $75$ min (vrai).
3. **Une étoile qui s’éteindrait** : la lumière déjà en route continuerait d’arriver pendant $37$ ans (vrai) ; toutes ces lumières vont à la même vitesse, $300~000$ km/s (faux pour « plus vite »).

::: resultat
Vraies : lumière partie il y a $37$ ans ; Saturne vue telle qu’elle était il y a $75$ min ; on verrait encore Arcturus $37$ ans.
:::

::: attention Erreur fréquente
Croire qu’on voit les astres « en direct » : plus un astre est loin, plus sa lumière est ancienne.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une explosion dans M81",
            "partie": _PASSE,
            "enonce": r"En $2026$, des astronomes observent l’explosion d’une étoile dans la galaxie M81. Quand cette explosion a-t-elle eu lieu ?",
            "choix": [
                r"Il y a environ $12$ millions d’années.",
                r"En $2026$, au moment où on l’observe.",
                r"Il y a $12$ ans.",
                r"Elle aura lieu dans $12$ millions d’années.",
            ],
            "bonne": 0,
            "explication": r"""1. **La distance** : M81 est à $12$ millions d’al ; sa lumière met donc $12$ millions d’années pour nous parvenir (figure).
2. **Le passé** : la lumière reçue en $2026$ est partie il y a $12$ millions d’années : on voit l’explosion telle qu’elle s’est produite à ce moment-là.
3. **Les pièges** : « il y a $12$ ans » oublie les millions ; et une lumière reçue aujourd’hui ne peut pas montrer l’avenir.

::: resultat
Il y a environ $12$ millions d’années.
:::

::: attention Erreur fréquente
Croire que ce qu’on observe se passe au même moment : la lumière a voyagé, on voit donc un événement passé.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
