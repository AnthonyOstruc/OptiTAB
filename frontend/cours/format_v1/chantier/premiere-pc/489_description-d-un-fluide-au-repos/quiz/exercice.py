# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Description d’un fluide au repos » (notion 489).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le bassin d'eau de mer d'un aquarium public (profondeur 8,0 m), une baie vitrée horizontale au fond (1,5 m²) au-dessus
du couloir des visiteurs, la bulle d'une soigneuse, un capteur de pression. Vérifications : verif_quiz.py.
"""

_EC = "Deux échelles de description"
_PR = "Pression et force pressante"
_MA = "La loi de Mariotte"
_ST = "La loi fondamentale de la statique des fluides"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le bassin d'un aquarium public",
    "intro": "Une épreuve en 8 questions : échelle des entités, pression au fond, force pressante, bulle de la soigneuse et loi de Mariotte, capteur, force totale sur la vitre.",
    "duree": 30,
    "parties": [_EC, _PR, _MA, _ST],
    "contexte": r"""Dans un aquarium public, un grand bassin d'eau de mer a une profondeur $H = 8{,}0$ m. Au fond, une baie vitrée horizontale d'aire $S = 1{,}5\ \mathrm{m^2}$ permet aux visiteurs, qui passent dans un couloir situé dessous, de voir les poissons par en dessous ; l'air du couloir est à la pression atmosphérique. Une soigneuse plonge dans le bassin et un capteur de pression est fixé sur une paroi (figure).

Données : eau de mer, $\rho = 1\,025\ \mathrm{kg\cdot m^{-3}}$ ; $g = 9{,}8\ \mathrm{N\cdot kg^{-1}}$ ; $P_{\text{atm}} = 1{,}013 \times 10^{5}$ Pa.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'eau, pratiquement incompressible",
            "partie": _EC,
            "enonce": r"L'eau de mer du bassin est pratiquement incompressible, alors que l'air se comprime facilement. À l'échelle microscopique, c'est parce que, dans l'eau liquide, les molécules :",
            "choix": [
                "sont immobiles",
                "sont plus petites que celles de l'air",
                "sont au contact les unes des autres",
                "ne se heurtent jamais",
            ],
            "bonne": 2,
            "explication": r"""1. **Liquide** : les molécules d'eau sont au contact les unes des autres, en mouvement incessant et désordonné.
2. **Gaz** : les molécules d'air sont très éloignées les unes des autres : on peut les rapprocher en diminuant le volume.
3. **Conséquence** : dans l'eau, il n'y a presque pas d'espace libre : son volume ne diminue pratiquement pas quand la pression augmente (figure).

::: resultat
Les molécules d'eau sont au contact les unes des autres.
:::

::: attention Erreur fréquente
Croire que les entités d'un liquide sont immobiles : elles sont au contact mais toujours agitées, c'est pourquoi le liquide s'écoule.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Deux points du fond",
            "partie": _ST,
            "enonce": r"Le point $M$ est au fond du bassin, au pied d'une paroi ; le point $N$ est au centre de la baie vitrée, au même niveau (figure). La pression de l'eau est la même en $M$ et en $N$.",
            "reponse": True,
            "explication": r"""1. **Situation** : $M$ et $N$ sont dans la même eau de mer, au repos, sur le même plan horizontal : le fond du bassin.
2. **Loi** : $P_N - P_M = \rho g (z_M - z_N) = 0$, puisque $z_M = z_N$.
3. **Conclusion** : la pression est la même en tous les points d'un même plan horizontal d'un même liquide, près des parois comme au milieu (figure).

::: resultat
Vrai : $P_M = P_N$.
:::

::: attention Erreur fréquente
Penser que la pression dépend de la position dans le bassin : seule compte la profondeur sous la surface libre.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La pression au fond du bassin",
            "partie": _ST,
            "enonce": r"Calculer la pression de l'eau au fond du bassin, en $10^{5}$ Pa.",
            "nature": "nombre",
            "reponses": ["1,82"],
            "acceptees": ["1,82", "1,8", "1,817"],
            "refusees": ["0,80", "0,804", "80,4", "0,21"],
            "tolerance": 0.02,
            "unite": "× 10^5 Pa",
            "placeholder": "pression",
            "explication": r"""1. **Point de départ** : à la surface libre, $P = P_{\text{atm}} = 1{,}013 \times 10^{5}$ Pa.
2. **Loi** : le fond est $H = 8{,}0$ m plus bas : $P_{\text{fond}} = P_{\text{atm}} + \rho g H$.
3. **Calcul** : $\rho g H = 1\,025 \times 9{,}8 \times 8{,}0 = 8{,}04 \times 10^{4}$ Pa, d'où $P_{\text{fond}} = 1{,}013 \times 10^{5} + 0{,}804 \times 10^{5} = 1{,}82 \times 10^{5}$ Pa (figure).

::: resultat
$P_{\text{fond}} = 1{,}82 \times 10^{5}$ Pa.
:::

::: attention Erreur fréquente
Oublier la pression atmosphérique : $\rho g H$ n'est que l'augmentation de pression entre la surface et le fond.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La force de l'eau sur la baie vitrée",
            "partie": _PR,
            "enonce": r"Calculer la valeur de la force pressante exercée par l'eau sur la baie vitrée, en $10^{5}$ N.",
            "nature": "nombre",
            "reponses": ["2,7"],
            "acceptees": ["2,7", "2,72", "2,73"],
            "refusees": ["1,2", "1,21", "1,5", "1,52"],
            "tolerance": 0.03,
            "unite": "× 10^5 N",
            "placeholder": "force",
            "explication": r"""1. **Pression** : sur la face supérieure de la vitre, $P_{\text{fond}} = 1{,}82 \times 10^{5}$ Pa (question précédente).
2. **Force** : $F_{\text{eau}} = P_{\text{fond}} \times S = 1{,}82 \times 10^{5} \times 1{,}5 = 2{,}7 \times 10^{5}$ N.
3. **Direction** : perpendiculaire à la vitre horizontale, dirigée de l'eau vers la vitre : verticale, vers le bas (figure).

::: resultat
$F_{\text{eau}} = 2{,}7 \times 10^{5}$ N, verticale, vers le bas.
:::

::: attention Erreur fréquente
N'utiliser que $\rho g H$ : la force de l'eau dépend de toute sa pression, y compris la part due à l'atmosphère qui presse la surface.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La bulle de la soigneuse",
            "partie": _MA,
            "enonce": r"La soigneuse, à $6{,}0$ m de profondeur, expire une bulle d'air de $5{,}0\ \mathrm{cm^3}$. On suppose la température constante et aucune perte d'air. Quel volume la bulle a-t-elle juste sous la surface, en $\mathrm{cm^3}$ ?",
            "nature": "nombre",
            "reponses": ["8,0"],
            "acceptees": ["8,0", "8", "7,97", "7,98"],
            "refusees": ["3,1", "3,13", "5,0"],
            "tolerance": 0.05,
            "unite": "cm³",
            "placeholder": "volume",
            "explication": r"""1. **Pression à $6{,}0$ m** : $P_1 = 1{,}013 \times 10^{5} + 1\,025 \times 9{,}8 \times 6{,}0 = 1{,}62 \times 10^{5}$ Pa.
2. **Loi de Mariotte** : même quantité d'air, même température : $P_1 V_1 = P_2 V_2$, avec $P_2 = P_{\text{atm}}$ juste sous la surface.
3. **Calcul** : $V_2 = \dfrac{1{,}62 \times 10^{5} \times 5{,}0}{1{,}013 \times 10^{5}} = 8{,}0\ \mathrm{cm^3}$ : la bulle grossit en remontant (figure).

::: resultat
$V_2 = 8{,}0\ \mathrm{cm^3}$.
:::

::: attention Erreur fréquente
Inverser le rapport des pressions : on trouverait $3{,}1\ \mathrm{cm^3}$, une bulle qui rétrécit alors que la pression diminue en remontant.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Ce qui change dans la bulle",
            "partie": _MA,
            "enonce": r"Pendant la remontée de la bulle, à température constante, quelles affirmations sont justes ?",
            "choix": [
                "La quantité d'air de la bulle reste la même",
                r"Le volume de la bulle double entre $6{,}0$ m de profondeur et la surface",
                "Les molécules d'air de la bulle heurtent sa paroi moins souvent, car elles sont moins nombreuses par unité de volume",
                "Les molécules d'air de la bulle grossissent",
                "Le produit de la pression par le volume de la bulle reste constant",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Quantité** : sans perte d'air, la bulle contient toujours les mêmes molécules : juste.
2. **Volume** : $\dfrac{V_2}{V_1} = \dfrac{P_1}{P_2} = \dfrac{1{,}62}{1{,}013} = 1{,}6$ : le volume est multiplié par $1{,}6$, pas par $2$ ; il ne doublerait que pour une bulle partie d'environ $10$ m : faux.
3. **Échelle des entités** : le même nombre de molécules occupe un volume plus grand : moins de molécules par unité de volume, chocs moins fréquents, pression plus faible : juste ; leur taille ne change pas : faux (figure).
4. **Mariotte** : même quantité de gaz, même température : le produit $P V$ reste constant : juste.

::: resultat
Justes : même quantité d'air, chocs moins fréquents, produit $P V$ constant.
:::

::: attention Erreur fréquente
Croire que la bulle grossit parce que ses molécules grossissent : ce sont les espaces entre elles qui augmentent.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La profondeur du capteur",
            "partie": _ST,
            "enonce": r"Le capteur fixé sur la paroi indique $1\,415$ hPa. À quelle profondeur sous la surface se trouve-t-il, en m ?",
            "nature": "nombre",
            "reponses": ["4,0"],
            "acceptees": ["4,0", "4", "4,00"],
            "refusees": ["14", "14,1", "0,40", "40"],
            "tolerance": 0.05,
            "unite": "m",
            "placeholder": "profondeur",
            "explication": r"""1. **Loi** : $P_C = P_{\text{atm}} + \rho g h$, où $h$ est la profondeur du capteur.
2. **Isoler** : $h = \dfrac{P_C - P_{\text{atm}}}{\rho g}$, avec les pressions en Pa : $P_C = 1\,415$ hPa $= 1{,}415 \times 10^{5}$ Pa.
3. **Calcul** : $h = \dfrac{1{,}415 \times 10^{5} - 1{,}013 \times 10^{5}}{1\,025 \times 9{,}8} = \dfrac{4{,}02 \times 10^{4}}{1{,}00 \times 10^{4}} = 4{,}0$ m (figure).

::: resultat
Le capteur est à $h = 4{,}0$ m sous la surface.
:::

::: attention Erreur fréquente
Oublier de retrancher la pression atmosphérique : $\dfrac{1{,}415 \times 10^{5}}{1\,025 \times 9{,}8} = 14$ m, plus que la profondeur du bassin !
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La force totale sur la baie vitrée",
            "partie": _PR,
            "enonce": r"L'air du couloir, à la pression atmosphérique, presse la baie vitrée par en dessous. Quelle est la force totale exercée par l'eau et par l'air sur la vitre ?",
            "choix": [
                r"$2{,}7 \times 10^{5}$ N, vers le bas",
                r"$1{,}2 \times 10^{5}$ N, vers le bas",
                r"$1{,}2 \times 10^{5}$ N, vers le haut",
                r"$4{,}2 \times 10^{5}$ N, vers le bas",
            ],
            "bonne": 1,
            "explication": r"""1. **Force de l'eau** : $F_{\text{eau}} = 2{,}7 \times 10^{5}$ N, vers le bas (question 4).
2. **Force de l'air** : $F_{\text{air}} = P_{\text{atm}} \times S = 1{,}013 \times 10^{5} \times 1{,}5 = 1{,}5 \times 10^{5}$ N, perpendiculaire à la vitre, de l'air vers la vitre : vers le haut.
3. **Bilan** : les deux forces sont opposées : $F = F_{\text{eau}} - F_{\text{air}} = \rho g H \times S = 8{,}04 \times 10^{4} \times 1{,}5 = 1{,}2 \times 10^{5}$ N, vers le bas (figure).

::: resultat
Force totale : $1{,}2 \times 10^{5}$ N, vers le bas, autant que le poids d'une masse d'environ $12$ t.
:::

::: attention Erreur fréquente
Additionner les deux forces : elles sont de sens opposés, il faut soustraire leurs valeurs.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
