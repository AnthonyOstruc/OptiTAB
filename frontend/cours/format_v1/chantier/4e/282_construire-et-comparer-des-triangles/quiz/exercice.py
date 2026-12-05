# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Construire et comparer des triangles » (4e, notion 282).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le jardin partagé : terrain triangulaire JKL isocèle en J, JK = JL = 10 m, KL = 12 m ; 12 < 20, le terrain existe ;
angles à la base de 53° (au degré près), angle au sommet 74° ; plan à l'échelle 1 cm pour 2 m (5 cm, 5 cm, 6 cm) ;
hauteur JM = 8 m, aire 48 m² ; second massif PQR (PQ = 12 m, QR = PR = 10 m) égal au terrain, J ↔ R ;
affiche semblable avec K'L' = 15 cm, coefficient 1,25, J'K' = 12,5 cm ; J sur la médiatrice de [KL].
Les sept parties du cours dans l'ordre (la deuxième deux fois).
"""
PARTIES = [
    "Le triangle existe-t-il ?",
    "Angles et triangles particuliers",
    "Construire un triangle",
    "Médiatrices, hauteurs et cercle circonscrit",
    "Triangles égaux",
    "Triangles semblables",
    "Rédiger une démonstration",
]
_EXI, _ANG, _CON, _MED, _EGA, _SEM, _DEM = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jardin partagé",
    "intro": "Une épreuve en 8 questions : existence du triangle, angles, construction d'un plan, hauteur et aire, triangles égaux et semblables, puis une démonstration.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Une commune aménage un jardin partagé sur un terrain triangulaire $JKL$, isocèle en $J$ :

- $JK = JL = 10$ m ;
- $KL = 12$ m.

La figure ci-dessous est un schéma du terrain (elle n'est pas à l'échelle).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le terrain existe-t-il ?",
            "partie": _EXI,
            "enonce": r"Un tel terrain triangulaire peut-il exister ?",
            "choix": [
                r"Oui, car la plus grande longueur vérifie $12 < 10 + 10$.",
                r"Non, car $12$ est plus grand que $10$.",
                r"Oui, car $10 < 10 + 12$.",
                r"Non, car un triangle doit avoir trois côtés différents.",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer la plus grande longueur** : $KL = 12$ m (figure).
2. **Calculer la somme des deux autres** : $JK + JL = 10 + 10 = 20$ m.
3. **Comparer** : $12 < 20$, donc le triangle existe ; ses deux côtés égaux en font un triangle isocèle, ce qui est permis.

::: resultat
Oui : la plus grande longueur, $12$ m, est inférieure à $10 + 10 = 20$ m.
:::

::: attention Erreur fréquente
Tester un petit côté ($10 < 10 + 12$) : ce test est toujours vrai et ne prouve rien ; seul le test de la **plus grande** longueur compte.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les angles à la base",
            "partie": _ANG,
            "enonce": r"Dans le triangle $JKL$, les angles $\widehat{JKL}$ et $\widehat{JLK}$ ont la même mesure.",
            "reponse": True,
            "explication": r"""1. **Repérer la nature du triangle** : $JKL$ est isocèle en $J$, car $JK = JL$ (figure).
2. **Repérer les angles à la base** : ce sont les angles aux extrémités de la base $[KL]$, soit $\widehat{JKL}$ et $\widehat{JLK}$.
3. **Appliquer la propriété** : dans un triangle isocèle, les angles à la base sont égaux. L'affirmation est vraie.

::: resultat
Vrai : $\widehat{JKL} = \widehat{JLK}$, car $JKL$ est isocèle en $J$.
:::

::: attention Erreur fréquente
Prendre l'angle au sommet $\widehat{KJL}$ pour un angle à la base : le sommet principal est celui où se rejoignent les deux côtés égaux.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'angle au sommet",
            "partie": _ANG,
            "enonce": r"Le géomètre mesure $\widehat{JKL} = 53°$ (au degré près). Quelle est, au degré près, la mesure de l'angle $\widehat{KJL}$ ?",
            "nature": "nombre",
            "reponses": ["74"],
            "acceptees": ["74"],
            "refusees": ["127", "53", "37", "106"],
            "unite": "°",
            "placeholder": "un angle en degrés",
            "explication": r"""1. **Utiliser le triangle isocèle** : $\widehat{JLK} = \widehat{JKL} = 53°$ (figure).
2. **Utiliser la somme des angles** : $\widehat{KJL} = 180° - 53° - 53°$.
3. **Calculer** : $180 - 106 = 74$, donc $\widehat{KJL} = 74°$.

::: resultat
$\widehat{KJL} = 74°$ (au degré près).
:::

::: attention Erreur fréquente
Ne retirer qu'un seul angle ($180 - 53 = 127°$) : les deux angles à la base mesurent chacun $53°$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Construire le plan du terrain",
            "partie": _CON,
            "enonce": r"On dessine le plan du terrain à l'échelle $1$ cm pour $2$ m : $KL = 6$ cm et $JK = JL = 5$ cm. Ranger les étapes de la construction dans l'ordre.",
            "etapes": [
                r"Tracer le segment $[KL]$ de $6$ cm.",
                r"Tracer un arc de cercle de centre $K$ et de rayon $5$ cm.",
                r"Tracer un arc de cercle de centre $L$ et de rayon $5$ cm.",
                r"Placer $J$ à l'intersection des deux arcs, puis tracer $[JK]$ et $[JL]$.",
            ],
            "explication": r"""1. **Convertir à l'échelle** : $12$ m $\to 6$ cm et $10$ m $\to 5$ cm ($1$ cm pour $2$ m) (figure).
2. **Tracer la base**, puis les deux arcs de rayon $5$ cm centrés en $K$ et en $L$ : $J$ est à $5$ cm de chacun.
3. **Placer $J$** à l'intersection des arcs et tracer les côtés ; les arcs restent visibles.

::: resultat
Ordre : $[KL]$ de $6$ cm ; arc de centre $K$ ; arc de centre $L$ ; $J$ à l'intersection, puis $[JK]$ et $[JL]$.
:::

::: attention Erreur fréquente
Garder les longueurs en mètres ($12$ cm, $10$ cm) : à l'échelle $1$ cm pour $2$ m, on divise chaque longueur par $2$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La hauteur et l'aire du terrain",
            "partie": _MED,
            "enonce": r"La hauteur issue de $J$ coupe $[KL]$ en son milieu $M$ et mesure $JM = 8$ m. Calculer l'aire du terrain, en m².",
            "nature": "nombre",
            "reponses": ["48"],
            "acceptees": ["48"],
            "refusees": ["96", "60", "40", "24"],
            "unite": "m²",
            "placeholder": "une aire en m²",
            "explication": r"""1. **Repérer la base et la hauteur relative** : la base $[KL]$ mesure $12$ m, la hauteur $[JM]$, perpendiculaire à $[KL]$, mesure $8$ m (figure).
2. **Appliquer la formule** : $\mathcal{A} = \dfrac{\text{base} \times \text{hauteur}}{2} = \dfrac{12 \times 8}{2}$.
3. **Calculer** : $\dfrac{96}{2} = 48$ m².

::: resultat
L'aire du terrain est $48$ m².
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ ($96$ m²) ou multiplier deux côtés ($10 \times 12$) : on prend une base et la hauteur **perpendiculaire** à cette base.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un second massif",
            "partie": _EGA,
            "enonce": r"Un second massif a la forme d'un triangle $PQR$ avec $PQ = 12$ m, $QR = 10$ m et $PR = 10$ m. Cocher les affirmations vraies.",
            "choix": [
                r"Les triangles $JKL$ et $PQR$ sont égaux, car leurs trois côtés sont égaux deux à deux.",
                r"Le sommet $J$ correspond au sommet $P$.",
                r"Pour conclure qu'ils sont égaux, il faudrait aussi connaître leurs angles.",
                r"Le massif $PQR$ a la même aire que le terrain, $48$ m².",
                r"L'angle $\widehat{PRQ}$ mesure environ $74°$.",
            ],
            "bonnes": [0, 3, 4],
            "explication": r"""1. **Comparer les côtés** : $10$, $10$ et $12$ m dans chaque triangle ; le cas d'égalité des **trois côtés** suffit, sans les angles (figure).
2. **Trouver la correspondance** : $J$ est entre les deux côtés de $10$ m ; dans $PQR$, c'est $R$ ($RP = RQ = 10$ m). Donc $J \to R$, et le côté de $12$ m, $[KL]$, correspond à $[PQ]$.
3. **En déduire** : des triangles égaux ont la même aire, $48$ m², et des angles correspondants égaux : $\widehat{PRQ} = \widehat{KJL} \approx 74°$.

::: resultat
Vraies : les triangles sont égaux par leurs trois côtés ; même aire, $48$ m² ; $\widehat{PRQ} \approx 74°$.
:::

::: attention Erreur fréquente
Associer les sommets dans l'ordre des lettres ($J \to P$) : on cherche les sommets qui jouent le même rôle, ici celui qui est entre les deux côtés égaux.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le terrain sur une affiche",
            "partie": _SEM,
            "enonce": r"Sur une affiche, le terrain est représenté par un triangle $J'K'L'$ dont les angles sont égaux à ceux de $JKL$, avec $K'L' = 15$ cm. Calculer $J'K'$, en cm.",
            "nature": "nombre",
            "reponses": ["12,5"],
            "acceptees": ["12,5", "12.5", "25/2"],
            "refusees": ["13", "8", "15", "10"],
            "unite": "cm",
            "placeholder": "une longueur en cm",
            "explication": r"""1. **Reconnaître des triangles semblables** : leurs angles sont égaux deux à deux, donc leurs côtés correspondants sont proportionnels (figure).
2. **Calculer le coefficient** : $K'L'$ correspond à $KL$, et $\dfrac{15}{12} = 1{,}25$ (ici, en cm d'affiche pour un mètre de terrain).
3. **Appliquer** : $J'K' = JK \times 1{,}25$, soit $10 \times 1{,}25 = 12{,}5$ cm.

::: resultat
$J'K' = 12{,}5$ cm.
:::

::: attention Erreur fréquente
Ajouter la différence ($15 - 12 = 3$, donc $10 + 3 = 13$) : des longueurs proportionnelles se **multiplient** par un même coefficient.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Démontrer que J est sur la médiatrice",
            "partie": _DEM,
            "enonce": r"On veut démontrer que le point $J$ est sur la médiatrice de $[KL]$. On écrit : « On sait que $JK = JL$. Or … Donc $J$ est sur la médiatrice de $[KL]$. » Quelle phrase faut-il écrire après « Or » ?",
            "choix": [
                r"Si un point est à égale distance des extrémités d'un segment, alors il est sur la médiatrice de ce segment.",
                r"La médiatrice d'un segment est perpendiculaire à ce segment en son milieu.",
                r"Dans un triangle isocèle, les angles à la base sont égaux.",
                r"On voit sur la figure que $J$ est au-dessus du milieu de $[KL]$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Partir des données** : « On sait que » $JK = JL$ : $J$ est à égale distance de $K$ et de $L$ (figure).
2. **Choisir la propriété qui relie données et conclusion** : la réciproque de l'équidistance, « si $MA = MB$, alors $M$ est sur la médiatrice de $[AB]$ ».
3. **Conclure** : « Donc $J$ est sur la médiatrice de $[KL]$ » ; la définition de la médiatrice ou les angles ne relient pas $JK = JL$ à la conclusion.

::: resultat
Or : si un point est à égale distance des extrémités d'un segment, alors il est sur sa médiatrice.
:::

::: attention Erreur fréquente
Justifier par la figure (« on voit que ») : une figure ne démontre rien, il faut citer une propriété du cours.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
