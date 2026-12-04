# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Lumière et spectres » (physique-chimie Seconde, notion 512).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Spectacle nocturne sur une cathédrale : projecteur halogène posé au sol (filament à 3 200 K), statue de 2,5 m à
8,0 m du projecteur, façade à 24 m : ombre de 2,5 × 24 / 8,0 = 7,5 m ; laser de 638 nm ; tubes lumineux à gaz
(néon 585, 640, 703 nm ; argon 697, 707, 750 nm ; krypton 557, 587 nm ; xénon 462, 467, 473 nm) ; programme Python
des hauteurs d'ombre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "La propagation de la lumière",
    "Lumière blanche et lumières colorées",
    "Les spectres d’émission",
]
_I, _II, _III = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un spectacle de lumière sur une cathédrale",
    "intro": "Une épreuve en 8 questions : propagation rectiligne et ombre, radiations et couleurs, spectre d'un corps chaud, spectres de raies, et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III],
    "contexte": r"""Pour un spectacle nocturne, on éclaire la façade d'une cathédrale (figure) :
- un projecteur halogène, posé au sol à $24$ m de la façade ; son filament est porté à environ $3\,200$ K ;
- un laser qui dessine des motifs, de longueur d'onde $638$ nm ;
- quatre tubes lumineux A, B, C et D, remplis chacun d'un gaz à basse pression traversé par une décharge électrique.

Une statue de $2{,}5$ m de haut, placée à $8{,}0$ m du projecteur, projette son ombre sur la façade. On assimile le projecteur à une source ponctuelle.

Raies relevées pour les tubes (en nm) : A : $557$ et $587$ ; B : $585$, $640$ et $703$ ; C : $462$, $467$ et $473$ ; D : $697$, $707$ et $750$.
Raies de référence (en nm) : néon : $585$, $640$, $703$ ; argon : $697$, $707$, $750$ ; krypton : $557$, $587$ ; xénon : $462$, $467$, $473$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'ombre de la statue",
            "partie": _I,
            "enonce": r"La statue produit une ombre sur la façade parce que :",
            "choix": [
                "elle est opaque et la lumière se propage en ligne droite",
                "la lumière contourne la statue avant d'atteindre la façade",
                "la lumière ralentit en passant près de la statue",
                "la façade absorbe la lumière du projecteur",
            ],
            "bonne": 0,
            "explication": r"""1. **Propagation rectiligne** : dans l'air, transparent et homogène, la lumière du projecteur se propage en ligne droite (figure).
2. **Un objet opaque** : la statue arrête les rayons qui la rencontrent ; ils ne peuvent pas la contourner.
3. **L'ombre portée** : la zone de la façade située derrière la statue, entre les rayons limites, ne reçoit aucune lumière.

::: resultat
Elle est opaque et la lumière se propage en ligne droite.
:::

::: attention Erreur fréquente
Croire que la lumière contourne les obstacles : si c'était le cas, les ombres n'auraient pas de contours nets.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La lumière du laser",
            "partie": _II,
            "enonce": r"La lumière du laser, de longueur d'onde $638$ nm, est monochromatique et rouge.",
            "reponse": True,
            "explication": r"""1. **Une seule radiation** : un laser émet pratiquement une seule radiation, de longueur d'onde $638$ nm : sa lumière est monochromatique (figure).
2. **Le domaine** : $400 < 638 < 800$ : la radiation est dans le domaine visible.
3. **La couleur** : $638$ nm se situe dans la partie rouge du spectre. L'affirmation est vraie.

::: resultat
Vrai : une seule radiation, de $638$ nm, dans le rouge.
:::

::: attention Erreur fréquente
Penser qu'une lumière colorée est toujours monochromatique : une lumière rouge peut contenir plusieurs radiations ; seule celle du laser n'en contient qu'une.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La hauteur de l'ombre",
            "partie": _I,
            "enonce": r"Calculer la hauteur de l'ombre de la statue sur la façade, en m.",
            "nature": "nombre",
            "reponses": ["7,5"],
            "acceptees": ["7,5", "7,50"],
            "refusees": ["0,83", "5", "2,5"],
            "tolerance": 0.1,
            "unite": "m",
            "placeholder": "hauteur",
            "explication": r"""1. **Les rayons limites** : le projecteur est posé au sol ; le rayon qui passe par le sommet de la statue limite l'ombre en haut (figure).
2. **Thalès** : les triangles formés avec le projecteur sont semblables : $\dfrac{h_{\text{ombre}}}{2{,}5} = \dfrac{24}{8{,}0}$.
3. **Calculer** : $h_{\text{ombre}} = 2{,}5 \times \dfrac{24}{8{,}0} = 2{,}5 \times 3{,}0 = 7{,}5$ m.

::: resultat
$h_{\text{ombre}} = 7{,}5$ m.
:::

::: attention Erreur fréquente
Écrire le rapport à l'envers ($2{,}5 \times \dfrac{8{,}0}{24} \approx 0{,}83$ m) : la façade est plus loin du projecteur que la statue, l'ombre est donc plus grande que la statue.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le spectre du projecteur",
            "partie": _III,
            "enonce": r"Le spectre de la lumière émise par le filament du projecteur halogène est :",
            "choix": [
                "un spectre continu, d'origine thermique",
                "un spectre de raies, caractéristique du filament",
                "une seule raie, comme celle du laser",
                "un spectre continu, uniquement dans l'ultraviolet",
            ],
            "bonne": 0,
            "explication": r"""1. **La source** : le filament est un solide porté à haute température, environ $3\,200$ K : c'est un corps chaud et dense (figure).
2. **Le type de spectre** : un corps chaud émet un spectre continu, une bande colorée sans interruption.
3. **Son allure** : à $3\,200$ K, le spectre couvre tout le visible, plus intense du côté rouge ; une grande partie du rayonnement est infrarouge.

::: resultat
Un spectre continu, d'origine thermique.
:::

::: attention Erreur fréquente
Associer un spectre de raies à toute lampe : seuls les gaz à basse pression excités donnent des raies ; un filament chaud donne un spectre continu.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Le gaz de chaque tube",
            "partie": _III,
            "enonce": r"À l'aide des raies relevées et des raies de référence, associer chaque tube au gaz qu'il contient.",
            "gauche": [
                "tube A",
                "tube B",
                "tube C",
                "tube D",
            ],
            "droite": [
                "krypton",
                "néon",
                "xénon",
                "argon",
            ],
            "explication": r"""1. **La méthode** : un élément est présent si toutes ses raies se retrouvent, aux mêmes longueurs d'onde, dans le spectre étudié (figure).
2. **Comparer** : A ($557$ ; $587$) = krypton ; B ($585$ ; $640$ ; $703$) = néon.
3. **Comparer encore** : C ($462$ ; $467$ ; $473$) = xénon ; D ($697$ ; $707$ ; $750$) = argon.

::: resultat
A : krypton ; B : néon ; C : xénon ; D : argon.
:::

::: attention Erreur fréquente
Conclure à partir d'une seule raie voisine ($585$ et $587$ nm, par exemple) : ce sont deux éléments différents ; il faut retrouver toutes les raies, exactement aux mêmes longueurs d'onde.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les couleurs des tubes",
            "partie": _III,
            "enonce": r"Cocher les affirmations vraies sur les tubes lumineux.",
            "choix": [
                "Le tube de néon paraît rouge-orangé : ses raies sont dans l'orange et le rouge.",
                "Le tube de xénon paraît bleuté.",
                "Le spectre du tube d'argon est continu, car il comporte plusieurs raies.",
                r"La raie de l'argon à $750$ nm appartient au domaine ultraviolet.",
                r"Un tube contenant à la fois du néon et du krypton donnerait les cinq raies $557$, $585$, $587$, $640$ et $703$ nm.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Les couleurs** : les raies du néon ($585$ à $703$ nm) sont orange et rouges : rouge-orangé (vrai) ; celles du xénon ($462$ à $473$ nm) sont bleues : bleuté (vrai) (figure).
2. **Le type de spectre** : quelques raies fines sur fond noir forment un spectre de raies, pas un spectre continu (faux) ; $750$ nm est compris entre $400$ et $800$ nm : visible, dans le rouge (faux).
3. **Un mélange** : chaque gaz émet ses propres raies ; le mélange donne les raies des deux gaz réunies : $557$, $585$, $587$, $640$ et $703$ nm (vrai).

::: resultat
Vraies : le tube de néon paraît rouge-orangé ; le tube de xénon paraît bleuté ; le mélange néon et krypton donnerait les cinq raies réunies.
:::

::: attention Erreur fréquente
Croire qu'un spectre devient continu dès qu'il comporte plusieurs raies : tant qu'il reste du noir entre des raies fines, c'est un spectre de raies.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un filament plus chaud",
            "partie": _III,
            "enonce": r"On augmente le courant dans le projecteur : son filament passe de $3\,200$ K à $3\,400$ K. Cocher les affirmations vraies.",
            "choix": [
                "Le projecteur émet davantage de lumière à toutes les longueurs d'onde.",
                "Sa lumière s'enrichit en radiations bleues.",
                "Sa lumière devient plus rouge.",
                "Son spectre ne contient aucune radiation infrarouge.",
                "Son spectre reste continu.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Plus chaud, plus lumineux** : quand la température d'un corps chaud augmente, il émet davantage à toutes les longueurs d'onde (vrai) (figure).
2. **Vers le bleu** : le spectre s'enrichit en radiations de courte longueur d'onde : la lumière devient plus blanche, plus riche en bleu (vrai), et non plus rouge (faux).
3. **Toujours continu** : le filament reste un corps chaud et dense : spectre continu (vrai) ; à $3\,400$ K, il émet encore une grande partie de son rayonnement dans l'infrarouge (faux).

::: resultat
Vraies : le projecteur émet davantage à toutes les longueurs d'onde ; sa lumière s'enrichit en bleu ; son spectre reste continu.
:::

::: attention Erreur fréquente
Associer le rouge au chaud, comme sur un robinet : en physique, un corps plus chaud émet une lumière plus riche en bleu.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les ombres en Python",
            "partie": _I,
            "enonce": r"""Le régisseur calcule la hauteur de l'ombre, en m, pour plusieurs distances $d$ entre le projecteur et la statue.

```python
h, D = 2.5, 24
for d in [4, 6, 8]:
    print(d, h * D / d)
```

Cocher les affirmations vraies.""",
            "choix": [
                "Le programme affiche 15.0, 10.0 puis 7.5 : l'ombre rapetisse quand on éloigne la statue du projecteur.",
                "La formule h * D / d vient du théorème de Thalès.",
                "Pour d = 12, le programme afficherait 10.0.",
                "Statue collée à la façade (d = 24), l'ombre mesurerait 2,5 m, la hauteur de la statue.",
                "Les valeurs affichées sont des durées de propagation, en secondes.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **L'affichage** : $\dfrac{2{,}5 \times 24}{4} = 15$, $\dfrac{2{,}5 \times 24}{6} = 10$ et $\dfrac{2{,}5 \times 24}{8} = 7{,}5$ : `4 15.0`, `6 10.0`, `8 7.5` ; l'ombre rapetisse quand $d$ augmente (vrai) (figure).
2. **L'origine de la formule** : $\dfrac{h_{\text{ombre}}}{h} = \dfrac{D}{d}$ (Thalès) (vrai) ; ce sont des hauteurs en mètres, pas des durées (faux).
3. **D'autres valeurs** : pour $d = 12$, $\dfrac{2{,}5 \times 24}{12} = 5{,}0$, et non $10{,}0$ (faux) ; pour $d = 24$, $\dfrac{2{,}5 \times 24}{24} = 2{,}5$ m : l'ombre a la taille de la statue (vrai).

::: resultat
Vraies : le programme affiche 15.0, 10.0 puis 7.5 et l'ombre rapetisse ; la formule vient du théorème de Thalès ; statue collée à la façade, l'ombre mesure 2,5 m.
:::

::: attention Erreur fréquente
Croire que l'ombre grandit quand on éloigne l'objet de la source : c'est l'inverse ; plus l'objet est proche de la source, plus son ombre sur l'écran est grande.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
