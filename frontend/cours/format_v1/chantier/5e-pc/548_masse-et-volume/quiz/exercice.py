# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Masse et volume » (physique-chimie 5e, notion 548).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
L'atelier savon de Lina (figure) : recette 0,2 L d'huile d'olive et 150 g de beurre de karité ; bol vide 148 g
(touche TARE) ; éprouvette de 250 mL graduée tous les 2 mL, 186 mL déjà versés (il en manque 14) ; 3 étoiles en verre
54 → 72 mL : 6 cm³ chacune ; pain de 480 g coupé en 6 savons : 480 g en tout ; 100 mL d'huile : 92 g, donc 200 mL :
184 g et 3 recettes (600 mL) : 552 g. Six parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La masse",
    "Le volume",
    "Mesurer le volume d’un solide",
    "Masse et volume : deux grandeurs différentes",
    "Masse et volume d’une même substance",
    "Les erreurs à éviter",
]
_MAS, _VOL, _SOL, _DIF, _PRO, _ERR = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l’atelier savon de Lina",
    "intro": "Une épreuve en 8 questions : peser avec la tare, convertir et lire des volumes, mesurer le volume d’un solide, comparer et calculer des masses, repérer les erreurs de mesure.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Lina fabrique des savons pour le marché de Noël de son collège. Sa recette demande $0{,}2$ L d’huile d’olive et $150$ g de beurre de karité. Elle mesure l’huile dans une éprouvette graduée de $250$ mL et pèse les ingrédients dans un bol, sur une balance électronique munie d’une touche TARE (figure). Pour cette huile, $100$ mL ont une masse de $92$ g.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La touche TARE",
            "partie": _MAS,
            "enonce": r"Lina pose son bol vide sur la balance : l’écran affiche $148$ g. Elle veut lire directement la masse du beurre de karité qu’elle va verser. Que doit-elle faire avant de verser le beurre ?",
            "choix": [r"Appuyer sur la touche TARE : l’écran revient à $0$.", r"Verser le beurre jusqu’à ce que l’écran affiche $150$ g.",
                      r"Ajouter $148$ g à la masse lue à la fin.", r"Remplacer le bol par un bol plus léger."],
            "bonne": 0,
            "explication": r"""1. **Ce que pèse la balance** : l’écran affiche $148$ g, la masse du bol vide (figure).
2. **La tare** : la touche TARE remet l’écran à $0$ avec le bol posé ; ensuite, l’écran n’affiche plus que la masse de ce qu’on verse.
3. **Peser le beurre** : Lina verse le beurre jusqu’à lire $150$ g, la masse demandée par la recette.

::: resultat
Appuyer sur TARE : l’écran revient à $0$, puis affiche la masse du beurre seul.
:::

::: attention Erreur fréquente
Verser jusqu’à lire $150$ g sans faire la tare : l’écran compterait le bol, et il n’y aurait que $150 - 148 = 2$ g de beurre.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le trait de l’éprouvette",
            "partie": _VOL,
            "enonce": r"Lina affirme : « $0{,}2$ L d’huile, c’est $200$ mL : je dois remplir l’éprouvette jusqu’au trait $200$. »",
            "reponse": True,
            "explication": r"""1. **L’équivalence** : $1$ L $= 1~000$ mL (figure).
2. **Convertir** : on passe à une unité plus petite, donc on multiplie : $0{,}2 \times 1~000 = 200$ mL.
3. **Conclure** : l’éprouvette est graduée en mL ; Lina doit la remplir jusqu’au trait $200$, en lisant le bas du ménisque.

::: resultat
Vrai : $0{,}2$ L $= 200$ mL.
:::

::: attention Erreur fréquente
Écrire $0{,}2$ L $= 20$ mL ou $2~000$ mL : on décale la virgule de trois rangs exactement, car $1$ L $= 1~000$ mL.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Lire l’éprouvette",
            "partie": _VOL,
            "enonce": r"Lina place son œil à la hauteur du liquide et regarde la partie agrandie de l’éprouvette (figure). Quel volume d’huile a-t-elle déjà versé, en mL ?",
            "reponses": ["186"],
            "nature": "nombre",
            "unite": "mL",
            "acceptees": ["186"],
            "refusees": ["183", "180", "190"],
            "explication": r"""1. **L’écart entre deux traits** : entre $180$ et $190$, on compte $5$ intervalles ; chaque intervalle vaut $10 \div 5 = 2$ mL (figure).
2. **Le bas du ménisque** : il est trois traits au-dessus de $180$ : $180 + 3 \times 2 = 186$.
3. **Conclure** : Lina a déjà versé $186$ mL ; il lui manque $200 - 186 = 14$ mL d’huile.

::: resultat
Lina a déjà versé $186$ mL d’huile.
:::

::: attention Erreur fréquente
Compter $1$ mL par trait : on lirait $183$ mL. On calcule toujours l’écart entre deux traits avant de lire.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les étoiles en verre",
            "partie": _SOL,
            "enonce": r"Pour décorer ses savons, Lina veut connaître le volume d’une petite étoile en verre. Elle plonge $3$ étoiles identiques dans une éprouvette contenant de l’eau : le niveau passe de $54$ mL à $72$ mL. Quel est le volume d’une étoile, en cm$^3$ ?",
            "reponses": ["6"],
            "nature": "nombre",
            "unite": "cm³",
            "acceptees": ["6"],
            "refusees": ["18", "24", "72"],
            "explication": r"""1. **Le volume des $3$ étoiles** : elles prennent la place de l’eau, qui monte ; $V = V_2 - V_1 = 72 - 54 = 18$ mL (figure).
2. **Une étoile** : les $3$ étoiles sont identiques, donc chacune a un volume de $18 \div 3 = 6$ mL.
3. **L’unité** : $1$ mL $= 1$ cm$^3$ ; on obtient $6$ cm$^3$.

::: resultat
Une étoile a un volume de $6$ cm$^3$.
:::

::: attention Erreur fréquente
Oublier de diviser par $3$ : $18$ cm$^3$ est le volume des trois étoiles ensemble. On en plonge plusieurs pour que la montée de l’eau soit plus facile à lire.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le pain de savon",
            "partie": _DIF,
            "enonce": r"Lina démoule un pain de savon de $480$ g et le coupe en $6$ savons, sans rien perdre. Quelle est la masse des $6$ savons réunis ?",
            "choix": [r"$480$ g", r"$80$ g", r"$2~880$ g", r"Moins de $480$ g, car les savons sont plus petits que le pain."],
            "bonne": 0,
            "explication": r"""1. **Changer de forme** : couper le pain ne fait que changer sa forme, sans rien ajouter ni enlever (figure).
2. **La masse** : la masse ne dépend pas de la forme ; les $6$ savons réunis ont la même masse que le pain, $480$ g.
3. **Un savon** : chacun a une masse de $480 \div 6 = 80$ g ; c’est la masse d’un seul savon, pas celle des six.

::: resultat
Les $6$ savons réunis ont une masse de $480$ g.
:::

::: attention Erreur fréquente
Multiplier par $6$ ($2~880$ g) ou croire que la masse diminue quand on coupe : les morceaux réunis ont toujours la masse du pain entier.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Trois fois la recette",
            "partie": _PRO,
            "enonce": r"Pour le marché, Lina fait $3$ fois sa recette. Quelle masse d’huile d’olive doit-elle prévoir, en g ?",
            "reponses": ["552"],
            "nature": "nombre",
            "unite": "g",
            "acceptees": ["552"],
            "refusees": ["600", "184", "55,2"],
            "explication": r"""1. **Le volume d’huile** : $3$ fois $0{,}2$ L, soit $3 \times 0{,}2 = 0{,}6$ L, c’est-à-dire $600$ mL (figure).
2. **La proportionnalité** : pour cette huile, $100$ mL ont une masse de $92$ g ; $600$ mL, c’est $6$ fois plus.
3. **Calculer** : $92 \times 6 = 552$ ; on obtient $552$ g.

::: resultat
Lina doit prévoir $552$ g d’huile d’olive.
:::

::: attention Erreur fréquente
Prendre $600$ g, comme si l’huile était de l’eau : $100$ mL d’huile ont une masse de $92$ g, et non de $100$ g.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "L’affirmation de Rayan",
            "partie": _ERR,
            "enonce": r"Lina a complété son éprouvette jusqu’à $200$ mL d’huile. Son ami Rayan affirme : « Versée dans le bol taré, cette huile fera afficher $200$ g à la balance, puisqu’il y en a $200$ mL. »",
            "reponse": False,
            "explication": r"""1. **Deux grandeurs** : $200$ mL est un volume, lu sur l’éprouvette ; la balance mesure une masse (figure).
2. **La masse de l’huile** : $100$ mL d’huile ont une masse de $92$ g, donc $200$ mL ont une masse de $2 \times 92 = 184$ g.
3. **Conclure** : la balance affichera $184$ g, et non $200$ g ; seule l’eau a une masse d’environ $1$ g par mL.

::: resultat
Faux : la balance affichera $184$ g.
:::

::: attention Erreur fréquente
Confondre masse et volume, ou utiliser les valeurs de l’eau pour l’huile : la proportionnalité relie la masse et le volume d’une même substance seulement.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les bons gestes",
            "partie": _ERR,
            "enonce": r"Cocher toutes les affirmations justes sur les mesures de Lina.",
            "choix": [
                r"Pour lire l’éprouvette, l’œil doit être à la hauteur du bas du ménisque.",
                r"Sur l’éprouvette de Lina, deux traits voisins sont séparés de $1$ mL.",
                r"Les $186$ mL d’huile déjà versés occupent $186$ cm$^3$.",
                r"Si Lina oublie la tare, la balance compte la masse du bol avec celle du beurre.",
                r"Le volume d’un savon se mesure avec la balance.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Lire un volume** : l’œil à la hauteur du liquide, on lit le bas du ménisque ; sur l’éprouvette de Lina, deux traits voisins sont séparés de $10 \div 5 = 2$ mL, et non de $1$ mL (figure).
2. **Les unités** : $1$ mL $= 1$ cm$^3$, donc $186$ mL d’huile occupent $186$ cm$^3$.
3. **Masse et volume** : sans la tare, l’écran affiche aussi les $148$ g du bol ; une balance mesure une masse, jamais un volume.

::: resultat
Vraies : l’œil à la hauteur du bas du ménisque ; $186$ mL occupent $186$ cm$^3$ ; sans la tare, la balance compte le bol avec le beurre.
:::

::: attention Erreur fréquente
Croire que deux traits sont toujours séparés de $1$ mL, ou mesurer un volume avec une balance : chaque grandeur a son instrument.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
