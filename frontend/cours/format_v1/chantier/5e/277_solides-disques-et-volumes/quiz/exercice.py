# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Solides, disques et volumes » (5e, notion 277).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
L'abri à hérissons de Rania (figure) : prisme droit couché de 50 cm de long ; face avant en « maison » :
rectangle de 72 cm sur 30 cm surmonté d'un triangle de base 72 cm et de hauteur 15 cm (pans du toit : 39 cm,
car 36² + 15² = 39²). 7 faces ; bases à l'avant et à l'arrière ; fuyante raccourcie (dessinée aussi longue que
le mur de 30 cm) ; bande des faces latérales de 210 cm ; base de 2 700 cm² ; volume 135 000 cm³ = 135 L ;
7 sacs de 20 L. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Reconnaître des solides",
    "Représenter un solide",
    "Patrons",
    "Volumes",
    "Volumes et contenances",
]
_REC, _REP, _PAT, _VOL, _CON = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l’abri à hérissons",
    "intro": "Une épreuve en 8 questions : reconnaître les bases d’un prisme, lire une perspective cavalière, étudier un patron, puis calculer une aire, un volume et une contenance.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Rania fabrique un abri à hérissons en bois (figure). C’est un prisme droit couché, de $50$ cm de long. Sa face avant a la forme d’une « maison » : un rectangle de $72$ cm de large et $30$ cm de haut, surmonté d’un triangle de même base et de hauteur $15$ cm ; les deux pans du toit mesurent $39$ cm.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les faces de l’abri",
            "partie": _REC,
            "enonce": r"Combien l’abri a-t-il de faces ?",
            "choix": [r"$7$ faces", r"$5$ faces", r"$10$ faces", r"$6$ faces"],
            "bonne": 0,
            "explication": r"""1. **La base** : les bases de l’abri sont les deux « maisons », des polygones à $5$ côtés (figure).
2. **La règle** : un prisme droit dont la base a $n$ côtés a $n + 2$ faces.
3. **Calculer** : $5 + 2 = 7$ ; on obtient $7$ faces : $2$ bases et $5$ faces latérales.

::: resultat
L’abri a $7$ faces.
:::

::: attention Erreur fréquente
Compter seulement les faces latérales ($5$), ou confondre avec le nombre de sommets, $2 \times 5 = 10$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les bases de l’abri",
            "partie": _REC,
            "enonce": r"Sami affirme : « L’abri est posé sur une de ses bases : la face du dessous. »",
            "reponse": False,
            "explication": r"""1. **La définition** : les bases d’un prisme droit sont deux faces superposables et parallèles (figure).
2. **Chercher** : la face avant et la face arrière sont deux « maisons » superposables et parallèles ; la face du dessous est un rectangle, une face latérale.
3. **Conclure** : on obtient un prisme couché, dont les bases sont à l’avant et à l’arrière, pas en dessous.

::: resultat
Faux : les bases sont les deux « maisons », à l’avant et à l’arrière ; le dessous est une face latérale.
:::

::: attention Erreur fréquente
Croire que la base est toujours la face du dessous : pour un prisme couché, on cherche les deux faces superposables et parallèles.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "La fuyante",
            "partie": _REP,
            "enonce": r"Yanis affirme : « Sur le dessin en perspective cavalière, l’arête de $50$ cm n’est pas en vraie grandeur : on ne peut pas mesurer la longueur de l’abri sur le dessin. »",
            "reponse": True,
            "explication": r"""1. **La face avant** : elle est dessinée en vraie grandeur ; l’arête de $72$ cm et les murs de $30$ cm gardent leurs proportions (figure).
2. **Les fuyantes** : l’arête de $50$ cm part vers l’arrière ; c’est une fuyante, oblique et raccourcie.
3. **Comparer** : sur le dessin, elle est aussi longue que le mur de $30$ cm, alors qu’en vrai elle mesure $50$ cm ; on obtient que Yanis a raison.

::: resultat
Vrai : la fuyante de $50$ cm est raccourcie ; sa vraie longueur est donnée par l’énoncé.
:::

::: attention Erreur fréquente
Mesurer la fuyante sur le dessin pour trouver la longueur de l’abri : les vraies dimensions sont dans l’énoncé.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La bande du patron",
            "partie": _PAT,
            "enonce": r"Dans un patron de l’abri, les cinq faces latérales sont des rectangles de largeur $50$ cm, placés côte à côte. Quelle est la longueur totale de cette bande, en cm ?",
            "reponses": ["210"],
            "nature": "nombre",
            "unite": "cm",
            "acceptees": ["210"],
            "refusees": ["204", "171", "50"],
            "explication": r"""1. **La règle** : mis bout à bout, les rectangles des faces latérales ont pour longueur le périmètre de la base (figure).
2. **Le tour de la « maison »** : le dessous mesure $72$ cm, les deux murs $30$ cm chacun et les deux pans du toit $39$ cm chacun.
3. **Additionner** : $72 + 30 + 39 + 39 + 30 = 210$ ; on obtient une bande de $210$ cm.

::: resultat
La bande mesure $210$ cm.
:::

::: attention Erreur fréquente
Prendre le périmètre du seul rectangle, $2 \times (72 + 30) = 204$ cm : le haut de la « maison » est formé des deux pans du toit, pas d’un côté de $72$ cm.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L’aire d’une base",
            "partie": _VOL,
            "enonce": r"Quelle est l’aire $\mathcal{B}$ d’une base de l’abri, en cm$^2$ ?",
            "reponses": ["2700"],
            "nature": "nombre",
            "unite": "cm²",
            "acceptees": ["2700"],
            "refusees": ["3240", "2160", "540"],
            "explication": r"""1. **Découper** : la « maison » est un rectangle de $72$ cm sur $30$ cm surmonté d’un triangle de base $72$ cm et de hauteur $15$ cm (figure).
2. **Les deux aires** : rectangle, $72 \times 30 = 2\,160$ cm$^2$ ; triangle, $\dfrac{72 \times 15}{2} = 540$ cm$^2$.
3. **Additionner** : $2\,160 + 540 = 2\,700$ ; on obtient $\mathcal{B} = 2\,700$ cm$^2$.

::: resultat
$\mathcal{B} = 2\,700$ cm$^2$.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ l’aire du triangle : on trouverait $2\,160 + 1\,080 = 3\,240$ cm$^2$. Ne compter que le rectangle ($2\,160$ cm$^2$) oublie le toit.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le volume de l’abri",
            "partie": _VOL,
            "enonce": r"Quel est le volume de l’abri ?",
            "choix": [r"$135\,000$ cm$^3$", r"$162\,000$ cm$^3$", r"$108\,000$ cm$^3$", r"$2\,750$ cm$^3$"],
            "bonne": 0,
            "explication": r"""1. **La formule** : $V = \mathcal{B} \times h$, où $h$ est la hauteur du prisme, la distance entre ses deux bases : ici sa longueur, $50$ cm (figure).
2. **Remplacer** : $V = 2\,700 \times 50$.
3. **Calculer** : on obtient $V = 135\,000$ cm$^3$.

::: resultat
Le volume de l’abri est $135\,000$ cm$^3$.
:::

::: attention Erreur fréquente
Prendre pour $h$ la hauteur du toit ou celle du mur : la hauteur d’un prisme couché est la distance entre l’avant et l’arrière. Et on multiplie l’aire de la base par $h$, on ne les additionne pas.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La contenance",
            "partie": _CON,
            "enonce": r"Quelle est la contenance de l’abri, en litres ?",
            "reponses": ["135"],
            "nature": "nombre",
            "unite": "L",
            "acceptees": ["135"],
            "refusees": ["1350", "13,5", "13500"],
            "explication": r"""1. **Les unités** : $1$ dm$^3 = 1\,000$ cm$^3$ et $1$ dm$^3 = 1$ L (figure).
2. **Convertir** : $135\,000 \div 1\,000 = 135$, donc $135\,000$ cm$^3 = 135$ dm$^3$.
3. **Conclure** : on obtient une contenance de $135$ L.

::: resultat
L’abri contient $135$ L.
:::

::: attention Erreur fréquente
Diviser par $100$ ($1\,350$ L) ou par $10\,000$ ($13{,}5$ L) : d’une unité de volume à la suivante, on multiplie ou on divise par $1\,000$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les sacs de copeaux",
            "partie": _CON,
            "enonce": r"Rania veut remplir l’abri de copeaux, vendus en sacs de $20$ L. Cocher toutes les affirmations justes.",
            "choix": [
                r"$135\,000$ cm$^3 = 135$ dm$^3$.",
                r"Il faut au moins $7$ sacs pour remplir l’abri.",
                r"$6$ sacs suffisent pour remplir l’abri.",
                r"Le volume de l’abri est $1{,}35$ m$^3$.",
                r"Le volume de l’abri est $0{,}135$ m$^3$.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Les unités** : $135\,000$ cm$^3 = 135$ dm$^3 = 135$ L ; et comme $1$ m$^3 = 1\,000$ dm$^3$, on a $135$ dm$^3 = 0{,}135$ m$^3$ (figure).
2. **Les sacs** : $6$ sacs font $120$ L, moins que $135$ L ; $7$ sacs font $140$ L, c’est assez.
3. **Conclure** : on obtient trois affirmations justes ; $1{,}35$ m$^3$ vient d’une division par $100\,000$ au lieu de $1\,000\,000$.

::: resultat
Vraies : $135\,000$ cm$^3 = 135$ dm$^3$ ; il faut au moins $7$ sacs ; le volume est $0{,}135$ m$^3$.
:::

::: attention Erreur fréquente
Garder seulement la partie entière de $135 \div 20 = 6{,}75$, soit $6$ sacs : il manquerait $15$ L de copeaux ; pour remplir, on arrondit au nombre entier supérieur.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
