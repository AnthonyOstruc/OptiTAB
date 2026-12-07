# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les états physiques de la matière » (physique-chimie 5e, notion 549).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (verre penché, pompe bouchée, seringue graduée, semoule et huile, quatre observations,
huile et modèle, rosée, modèle de la pompe, voyage de l'eau, notes de Sofia, baptême de plongée de Samir).
Vérifications : verif_quiz.py (surface libre horizontale et volume d'eau conservé, lecture de la seringue sur les
graduations dessinées, particules comptées, ordre du cycle de l'eau, compression 2 400 ÷ 12, masse de l'air,
égalités recalculées, données absentes des sources).
Parties = sections I à VI du cours (cours_551.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_549", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 549,
    "titre": "Les états physiques de la matière",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : solides, liquides et gaz
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le verre de Mia",
        "partie": _P[0],
        "enonce": r"Mia tient son verre d’eau penché et attend que l’eau soit immobile (figure). Comment est alors la surface de l’eau ?",
        "figure": "a1_enonce",
        "choix": [r"Plane et horizontale, parallèle à la table.", r"Parallèle au fond du verre, donc penchée.",
                  r"Bombée vers le haut en son milieu.", r"Penchée dans l’autre sens que le verre."],
        "bonne": 0,
        "explication": r"""1. **La surface libre** : la surface de l’eau en contact avec l’air s’appelle la surface libre (figure).
2. **La propriété** : au repos, la surface libre d’un liquide est plane et horizontale, quelle que soit l’inclinaison du récipient.
3. **Conclure** : le verre est penché, mais la surface de l’eau reste horizontale, parallèle à la table.

::: resultat
La surface de l’eau est plane et horizontale, parallèle à la table.
:::

::: attention Erreur fréquente
Dessiner la surface parallèle au fond du verre : elle ne suit pas le récipient, elle reste horizontale.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La pompe bouchée",
        "partie": _P[1],
        "enonce": r"Jade bouche avec son doigt l’embout d’une pompe à vélo pleine d’air, puis pousse le piston (figure). Elle affirme : « Le piston ne peut pas avancer du tout, car la pompe est déjà pleine d’air. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Ce qu’il y a dans la pompe** : de l’air, un gaz, qui reste enfermé car l’embout est bouché (figure).
2. **Un gaz est compressible** : quand Jade pousse, l’air se laisse comprimer, il occupe un volume plus petit ; le piston avance.
3. **Conclure** : le piston avance, en résistant de plus en plus ; l’affirmation est fausse.

::: resultat
Faux : l’air se comprime, le piston avance.
:::

::: attention Erreur fréquente
Croire qu’un récipient plein d’air ne peut plus rien accepter : un gaz se comprime ; c’est avec de l’eau que le piston n’avancerait presque pas.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La seringue de Zoé",
        "partie": _P[1],
        "enonce": r"Zoé enferme $50$ mL d’air dans une seringue bouchée, puis pousse le piston (figure). Quel volume l’air occupe-t-il maintenant, en mL ?",
        "figure": "a3_enonce",
        "reponses": ["35"],
        "nature": "nombre",
        "unite": "mL",
        "acceptees": ["35"],
        "refusees": ["50", "15", "31"],
        "explication": r"""1. **Les graduations** : entre $30$ et $40$, il y a $2$ intervalles ; chaque intervalle vaut $10 \div 2 = 5$ mL (figure).
2. **Lire** : le piston est face au trait qui suit $30$ : $30 + 5 = 35$ mL.
3. **Interpréter** : l’air occupait $50$ mL, il en occupe maintenant $35$ ; rien n’est sorti, il a été comprimé.

::: resultat
L’air occupe maintenant $35$ mL.
:::

::: attention Erreur fréquente
Donner la diminution du volume, $50 - 35 = 15$ mL, au lieu du volume occupé : on lit la graduation face au piston.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "La semoule d’Ilyes",
        "partie": _P[2],
        "enonce": r"Ilyes verse de la semoule dans un bécher et de l’huile dans un autre (figure). Cocher toutes les affirmations justes.",
        "figure": "a4_enonce",
        "choix": [
            r"La semoule est un solide : chaque grain garde sa forme.",
            r"La semoule est un liquide, car elle coule.",
            r"La surface de la semoule forme un tas ; celle de l’huile est plane et horizontale.",
            r"La semoule et l’huile prennent toutes les deux la forme du bécher.",
            r"À la loupe, on verrait de minuscules gouttes de semoule.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Ce qu’elles ont en commun** : la semoule et l’huile coulent et prennent la forme du bécher (figure).
2. **La surface** : l’huile au repos a une surface plane et horizontale ; la semoule forme un tas.
3. **À la loupe** : la semoule est faite de grains qui gardent chacun leur forme : c’est un solide en poudre, pas un liquide.

::: resultat
Vraies : la semoule est un solide, chaque grain garde sa forme ; la surface de la semoule forme un tas, celle de l’huile est plane et horizontale ; toutes les deux prennent la forme du bécher.
:::

::: attention Erreur fréquente
Croire qu’une poudre est un liquide parce qu’elle coule : on regarde sa surface (un tas) et ses grains à la loupe.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Quatre observations",
        "partie": _P[0],
        "enonce": r"Nolan a noté quatre observations faites chez lui (figure). Associer chaque observation à la propriété qu’elle montre.",
        "figure": "a5_enonce",
        "gauche": [r"Une pièce de monnaie garde la même forme dans la main ou dans une tirelire.",
                   r"$250$ mL de thé versés dans une théière occupent toujours $250$ mL.",
                   r"Le miel coule et prend la forme du pot.",
                   r"L’odeur de la soupe se sent dans toute la cuisine."],
        "droite": [r"Un solide a une forme propre.", r"Un liquide a un volume propre.", r"Un liquide n’a pas de forme propre.",
                   r"Un gaz occupe tout l’espace qui lui est offert."],
        "explication": r"""1. **Le solide** : la pièce garde la même forme partout : un solide a une forme propre (figure).
2. **Le liquide** : le thé change de forme mais garde son volume, $250$ mL : un liquide a un volume propre ; le miel prend la forme du pot : un liquide n’a pas de forme propre.
3. **Le gaz** : l’odeur vient d’un gaz qui s’échappe de la soupe et se répand dans toute la pièce : un gaz occupe tout l’espace qui lui est offert.

::: resultat
Pièce : un solide a une forme propre ; thé : un liquide a un volume propre ; miel : un liquide n’a pas de forme propre ; odeur : un gaz occupe tout l’espace.
:::

::: attention Erreur fréquente
Confondre « volume propre » et « forme propre » : un liquide garde son volume, mais pas sa forme.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : les particules, l'eau dans la nature, les pièges
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’huile de Lucas",
        "partie": _P[3],
        "enonce": r"Lucas veut représenter l’huile d’une bouteille avec le modèle des particules (figure). Comment doit-il dessiner les particules de cette huile ?",
        "figure": "b1_enonce",
        "choix": [r"Serrées et en désordre : elles glissent les unes sur les autres.", r"Serrées et rangées : elles vibrent sur place.",
                  r"Très éloignées, en désordre et très agitées.", r"Éloignées et rangées en lignes."],
        "bonne": 0,
        "explication": r"""1. **L’état de l’huile** : l’huile coule et prend la forme de la bouteille, en gardant son volume : c’est un liquide (figure).
2. **Le modèle du liquide** : les particules d’un liquide sont serrées, elles se touchent, mais en désordre.
3. **Ce que ça explique** : elles glissent les unes sur les autres, donc le liquide coule ; déjà serrées, elles ne se rapprochent pas : un liquide est pratiquement incompressible.

::: resultat
Serrées et en désordre : elles glissent les unes sur les autres.
:::

::: attention Erreur fréquente
Dessiner des particules rangées comme dans un solide, ou éloignées comme dans un gaz : dans un liquide, elles se touchent, mais sans ordre.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La rosée du matin",
        "partie": _P[4],
        "enonce": r"Le matin, Ambre voit de petites gouttes sur l’herbe du jardin (figure). Elle affirme : « Ces gouttes de rosée sont de l’eau à l’état liquide. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Ce qu’on voit** : des gouttes qui glissent le long des brins d’herbe : de l’eau liquide (figure).
2. **D’où elles viennent** : l’air contient de la vapeur d’eau, invisible ; pendant la nuit, l’herbe se refroidit.
3. **Conclure** : au contact de l’herbe froide, la vapeur d’eau devient des gouttes d’eau liquide ; l’affirmation est vraie.

::: resultat
Vrai : la rosée est de l’eau liquide, venue de la vapeur d’eau invisible de l’air.
:::

::: attention Erreur fréquente
Croire que la rosée est de la vapeur d’eau : la vapeur est invisible ; les gouttes que l’on voit sont de l’eau liquide.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le modèle de la pompe",
        "partie": _P[3],
        "enonce": r"Malik représente l’air enfermé dans une pompe bouchée avec $10$ particules (figure). Il pousse le piston : l’air occupe deux fois moins de place. Combien de particules doit-il dessiner dans la pompe ?",
        "figure": "b3_enonce",
        "reponses": ["10"],
        "nature": "nombre",
        "unite": "particules",
        "acceptees": ["10"],
        "refusees": ["5", "20", "0"],
        "explication": r"""1. **Rien n’entre, rien ne sort** : la pompe est bouchée ; l’air comprimé est fait des mêmes particules (figure).
2. **Ce qui change** : l’espace vide entre les particules diminue ; elles sont plus rapprochées, toujours en désordre.
3. **Conclure** : Malik dessine encore $10$ particules, plus serrées, dans un volume deux fois plus petit.

::: resultat
Malik dessine $10$ particules, plus rapprochées.
:::

::: attention Erreur fréquente
Diviser le nombre de particules par deux ($5$) parce que le volume est divisé par deux : la quantité d’air ne change pas.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le voyage de l’eau",
        "partie": _P[4],
        "enonce": r"La figure montre la mer, le Soleil et un nuage au-dessus des terres. Remettre dans l’ordre le voyage de l’eau, de la mer jusqu’à la pluie.",
        "figure": "b4_enonce",
        "etapes": [
            r"Chauffée par le Soleil, l’eau de la mer s’évapore.",
            r"La vapeur d’eau, invisible, monte dans l’air.",
            r"En altitude, la vapeur d’eau forme les gouttelettes d’un nuage.",
            r"Les gouttelettes grossissent et retombent en pluie.",
        ],
        "explication": r"""1. **Le départ** : le Soleil chauffe la mer ; de l’eau liquide devient de la vapeur d’eau, un gaz invisible (figure).
2. **Le nuage** : la vapeur monte ; en altitude, il fait plus froid et elle forme de minuscules gouttelettes d’eau liquide : un nuage.
3. **Le retour** : les gouttelettes grossissent et retombent en pluie, qui rejoint les rivières puis la mer.

::: resultat
L’eau de mer s’évapore, la vapeur invisible monte, elle forme les gouttelettes d’un nuage, puis elles retombent en pluie.
:::

::: attention Erreur fréquente
Croire qu’un nuage est fait de vapeur d’eau : la vapeur est invisible ; un nuage est fait de gouttelettes d’eau liquide.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les notes de Sofia",
        "partie": _P[5],
        "enonce": r"Sofia relit ses notes sur les états de la matière, illustrées par trois objets de sa cuisine (figure). Cocher toutes les phrases justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Une bouteille « vide » est en réalité remplie d’air.",
            r"Le café moulu est un liquide, car il coule.",
            r"La « fumée » blanche au-dessus d’un bol de chocolat chaud est faite de gouttelettes d’eau liquide.",
            r"L’air n’a pas de masse, car on ne le voit pas.",
            r"Dans une bouteille couchée, la surface de l’eau au repos est horizontale.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La bouteille « vide »** : elle contient de l’air ; l’air est invisible, mais c’est de la matière : il a une masse (figure).
2. **Le café moulu** : il coule, mais il forme un tas et ses grains gardent leur forme : c’est un solide en poudre.
3. **La « fumée » et la surface** : la « fumée » blanche est faite de gouttelettes d’eau liquide, la vapeur étant invisible ; au repos, la surface de l’eau reste horizontale, même dans une bouteille couchée.

::: resultat
Vraies : une bouteille « vide » est remplie d’air ; la « fumée » du chocolat chaud est faite de gouttelettes d’eau liquide ; dans une bouteille couchée, la surface de l’eau au repos est horizontale.
:::

::: attention Erreur fréquente
Se fier aux apparences : ce qui coule n’est pas toujours un liquide, et ce qu’on ne voit pas, comme l’air ou la vapeur d’eau, existe quand même.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solides, liquides et gaz",
        "intro": "Reconnaître les trois états et leurs propriétés, la surface libre d’un liquide, un gaz qui se comprime, et ne pas confondre une poudre avec un liquide.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les particules et l’eau dans la nature",
        "intro": "Représenter la matière avec le modèle des particules, suivre l’eau sous ses trois états dans la nature et éviter les pièges classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
