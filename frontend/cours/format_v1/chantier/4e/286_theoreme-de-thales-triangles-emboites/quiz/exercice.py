# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Théorème de Thalès (triangles emboîtés) » (4e, notion 286).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La grand-voile d'un voilier : triangle SBC, mât [SB] vertical (SB = 8 m), bôme [BC] horizontale (BC = 3 m) ;
lattes horizontales parallèles à la bôme : [MN] avec SM = 2 m (MN = 0,75 m, coefficient 0,25) ; [KL] avec
KB = 1,6 m (SK = 6,4 m, KL = 2,4 m) ; latte [EF] de 1,5 m fixée à SE = 4 m ; latte [PQ] à SP = 6 m (coefficient
0,75) ; plan au 1/50 (bôme : 6 cm).
Les six parties du cours dans l'ordre : I, II, III, III, IV, V, V, VI.
"""
PARTIES = [
    "La configuration des triangles emboîtés",
    "Le théorème de Thalès",
    "Calculer une longueur",
    "Agrandissement et réduction",
    "Dans la vie courante",
    "Rédiger une solution",
]
_CONF, _THE, _CAL, _RED, _VIE, _RED_SOL = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la grand-voile du voilier",
    "intro": "Une épreuve en 8 questions : configuration, égalité des rapports, calculs de longueurs, coefficient de réduction, problèmes concrets et rédaction.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""La grand-voile d'un voilier a la forme d'un triangle $SBC$ : le mât $[SB]$ est vertical et la bôme $[BC]$ est horizontale. Pour rigidifier la voile, on y coud des **lattes horizontales** ; la latte $[MN]$ a une extrémité $M$ sur $[SB]$ et l'autre $N$ sur $[SC]$ :

- $SB = 8$ m (le long du mât) ;
- $BC = 3$ m (la bôme).

La figure ci-dessous est un schéma de la voile.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les conditions du théorème",
            "partie": _CONF,
            "enonce": r"Pourquoi peut-on appliquer le théorème de Thalès dans le triangle $SBC$ avec la latte $[MN]$ ?",
            "choix": [
                r"$M \in [SB]$, $N \in [SC]$, et $(MN) \parallel (BC)$ car la latte et la bôme sont perpendiculaires au mât.",
                r"Le triangle $SBC$ est rectangle en $B$, car le mât est vertical et la bôme horizontale.",
                r"Sur le schéma, la latte $[MN]$ a l'air parallèle à la bôme $[BC]$.",
                r"La latte $[MN]$ est plus courte que la bôme $[BC]$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Placer les points** : $M$ est sur le côté $[SB]$ et $N$ sur le côté $[SC]$ (figure).
2. **Démontrer le parallélisme** : la latte et la bôme sont horizontales, le mât est vertical ; $(MN)$ et $(BC)$ sont perpendiculaires à la même droite $(SB)$, donc parallèles.
3. **Conclure** : les trois conditions sont réunies ; le théorème de Thalès s'applique dans le triangle $SBC$.

::: resultat
$M \in [SB]$, $N \in [SC]$ et $(MN) \parallel (BC)$, car les deux droites sont perpendiculaires au mât.
:::

::: attention Erreur fréquente
Se fier au dessin : « a l'air parallèle » ne prouve rien. On justifie avec une propriété (deux droites perpendiculaires à une même droite sont parallèles).
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'égalité des trois rapports",
            "partie": _THE,
            "enonce": r"D'après le théorème de Thalès, $\dfrac{SM}{SB} = \dfrac{SN}{SC} = \dfrac{MN}{BC}$.",
            "reponse": True,
            "explication": r"""1. **Repérer les deux triangles** : le petit triangle $SMN$ est emboîté dans le grand triangle $SBC$, de sommet commun $S$ (figure).
2. **Apparier les côtés** : $[SM]$ avec $[SB]$, $[SN]$ avec $[SC]$, et les côtés parallèles $[MN]$ avec $[BC]$.
3. **Écrire les rapports** : petit triangle au numérateur, grand triangle au dénominateur ; c'est l'égalité proposée.

::: resultat
Vrai : $\dfrac{SM}{SB} = \dfrac{SN}{SC} = \dfrac{MN}{BC}$.
:::

::: attention Erreur fréquente
Associer $[MN]$ à $[SC]$ : la latte $[MN]$ correspond au côté qui lui est parallèle, la bôme $[BC]$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur de la latte haute",
            "partie": _CAL,
            "enonce": r"La latte $[MN]$ est fixée à $SM = 2$ m du sommet. Calculer sa longueur $MN$, en m.",
            "nature": "nombre",
            "reponses": ["0,75"],
            "acceptees": ["0,75", "0.75"],
            "refusees": ["12", "1", "2,25", "0,25"],
            "unite": "m",
            "placeholder": "une longueur en m",
            "explication": r"""1. **Écrire les rapports** : dans le triangle $SBC$, $M \in [SB]$, $N \in [SC]$ et $(MN) \parallel (BC)$, donc $\dfrac{SM}{SB} = \dfrac{MN}{BC}$ (figure).
2. **Remplacer** : $\dfrac{2}{8} = \dfrac{MN}{3}$.
3. **Produit en croix** : $MN = \dfrac{3 \times 2}{8} = \dfrac{6}{8} = 0{,}75$ m ; contrôle : $0{,}75 < 3$, la latte est plus courte que la bôme.

::: resultat
La latte $[MN]$ mesure $0{,}75$ m.
:::

::: attention Erreur fréquente
Inverser un rapport : $\dfrac{3 \times 8}{2} = 12$ m donnerait une latte plus longue que la bôme, ce qui est impossible.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La latte basse",
            "partie": _CAL,
            "enonce": r"Une latte basse $[KL]$, horizontale, a son extrémité $K$ sur le mât à $KB = 1{,}6$ m au-dessus de la bôme, et $L$ sur $[SC]$. Calculer $KL$, en m.",
            "nature": "nombre",
            "reponses": ["2,4"],
            "acceptees": ["2,4", "2.4"],
            "refusees": ["0,6", "3,75", "1,4", "15"],
            "unite": "m",
            "placeholder": "une longueur en m",
            "explication": r"""1. **Reconstituer le côté du petit triangle** : $SK = SB - KB = 8 - 1{,}6 = 6{,}4$ m (figure).
2. **Écrire et remplacer** : $(KL) \parallel (BC)$, donc $\dfrac{SK}{SB} = \dfrac{KL}{BC}$, soit $\dfrac{6{,}4}{8} = \dfrac{KL}{3}$.
3. **Produit en croix** : $KL = \dfrac{3 \times 6{,}4}{8} = \dfrac{19{,}2}{8} = 2{,}4$ m ; contrôle : $2{,}4 < 3$.

::: resultat
La latte basse $[KL]$ mesure $2{,}4$ m.
:::

::: attention Erreur fréquente
Utiliser le morceau $KB = 1{,}6$ m dans le rapport ($\dfrac{3 \times 1{,}6}{8} = 0{,}6$ m) : le rapport se calcule avec $SK$, côté du petit triangle issu du sommet $S$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le coefficient de réduction",
            "partie": _RED,
            "enonce": r"Le triangle $SMN$ (latte haute, $SM = 2$ m) est une réduction du triangle $SBC$. Quel est le coefficient de réduction ?",
            "choix": [r"$0{,}25$", r"$4$", r"$0{,}75$", r"$2$"],
            "bonne": 0,
            "explication": r"""1. **Choisir deux côtés correspondants** : $[SM]$ dans le petit triangle et $[SB]$ dans le grand (figure).
2. **Calculer le coefficient** : $k = \dfrac{SM}{SB} = \dfrac{2}{8} = 0{,}25$.
3. **Contrôler** : $k < 1$ pour une réduction ; et $3 \times 0{,}25 = 0{,}75$ m, la longueur de la latte $[MN]$.

::: resultat
Le coefficient de réduction est $0{,}25$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{SB}{SM} = 4$ : c'est le coefficient d'agrandissement de $SMN$ vers $SBC$ ; une réduction a un coefficient inférieur à $1$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Où fixer une latte ?",
            "partie": _VIE,
            "enonce": r"On veut coudre une nouvelle latte horizontale $[EF]$ de $1{,}5$ m, avec $E \in [SB]$ et $F \in [SC]$. Ranger dans l'ordre les étapes qui donnent la distance $SE$ à laquelle la fixer.",
            "etapes": [
                r"$(EF)$ et $(BC)$ sont perpendiculaires au mât $(SB)$, donc parallèles.",
                r"Dans le triangle $SBC$, $E \in [SB]$ et $F \in [SC]$ ; d'après le théorème de Thalès, $\dfrac{SE}{SB} = \dfrac{SF}{SC} = \dfrac{EF}{BC}$.",
                r"On remplace par les longueurs connues : $\dfrac{SE}{8} = \dfrac{1{,}5}{3}$.",
                r"$SE = \dfrac{8 \times 1{,}5}{3} = 4$ : la latte se fixe à $4$ m du sommet.",
            ],
            "explication": r"""1. **Justifier le parallélisme** d'abord : sans $(EF) \parallel (BC)$, le théorème ne s'applique pas (figure).
2. **Écrire les rapports, puis remplacer** : on garde le rapport qui contient l'inconnue, $\dfrac{SE}{SB}$, et le rapport connu $\dfrac{EF}{BC}$.
3. **Produit en croix et conclusion** : $SE = \dfrac{8 \times 1{,}5}{3} = 4$ m ; contrôle : la latte mesure la moitié de la bôme, $E$ est au milieu du mât.

::: resultat
Ordre : le parallélisme ; le théorème de Thalès ; le remplacement ; le produit en croix et la phrase de conclusion.
:::

::: attention Erreur fréquente
Commencer par le calcul : une solution complète justifie d'abord le parallélisme, puis cite le théorème, et se termine par une phrase avec l'unité.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Plan, périmètre et angles",
            "partie": _VIE,
            "enonce": r"Une autre latte $[PQ]$ est fixée à $SP = 6$ m du sommet ($P \in [SB]$, $Q \in [SC]$). Cocher les affirmations vraies.",
            "choix": [
                r"Sur un plan de la voile à l'échelle $\dfrac{1}{50}$, la bôme mesure $6$ cm.",
                r"Le périmètre du triangle $SPQ$ est égal à $0{,}75$ fois celui du triangle $SBC$.",
                r"L'angle $\widehat{SQP}$ est plus petit que l'angle $\widehat{SCB}$.",
                r"Plus une latte est proche de la bôme, plus elle est courte.",
                r"L'angle $\widehat{SMN}$ est un angle droit.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **L'échelle** : $3$ m $= 300$ cm, et $300 \div 50 = 6$ cm sur le plan (figure).
2. **Le coefficient** : pour $[PQ]$, $k = \dfrac{SP}{SB} = \dfrac{6}{8} = 0{,}75$ ; le périmètre est multiplié par $k$, mais les angles ne changent pas : $\widehat{SQP} = \widehat{SCB}$. Plus bas, $k$ est plus grand : la latte est plus longue.
3. **L'angle droit** : la latte $[MN]$ est perpendiculaire au mât, donc $\widehat{SMN}$ est droit.

::: resultat
Vraies : la bôme mesure $6$ cm sur le plan ; le périmètre de $SPQ$ vaut $0{,}75$ fois celui de $SBC$ ; l'angle $\widehat{SMN}$ est droit.
:::

::: attention Erreur fréquente
Croire qu'une réduction rétrécit les angles : seules les longueurs (et le périmètre) sont multipliées par le coefficient ; les angles sont conservés.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Corriger des rédactions",
            "partie": _RED_SOL,
            "enonce": r"Pour calculer la latte basse $[KL]$, quatre élèves ont commencé leur rédaction. Associer chaque début de rédaction à son erreur.",
            "gauche": [
                r"« $\dfrac{SK}{KB} = \dfrac{KL}{BC}$ »",
                r"« $\dfrac{SK}{SB} = \dfrac{KL}{SC}$ »",
                r"« $\dfrac{SB}{SK} = \dfrac{KL}{BC}$ »",
                r"« $(KL)$ semble parallèle à $(BC)$, donc on applique Thalès »",
            ],
            "droite": [
                r"un morceau au lieu du côté entier",
                r"$[KL]$ associé au mauvais côté",
                r"petit et grand triangles mélangés",
                r"parallélisme non justifié",
            ],
            "explication": r"""1. **Le côté entier** : au dénominateur, on écrit $SB$, côté du grand triangle, et non le morceau $KB$ (figure).
2. **Les côtés correspondants** : $[KL]$ est parallèle à $[BC]$, donc $KL$ va avec $BC$, pas avec $SC$ ; et le petit triangle $SKL$ est toujours au numérateur, jamais $\dfrac{SB}{SK}$ d'un côté et $\dfrac{KL}{BC}$ de l'autre.
3. **La justification** : le parallélisme se démontre (les deux droites sont perpendiculaires au mât), il ne se lit pas sur le schéma.

::: resultat
$\dfrac{SK}{KB}$ : un morceau au lieu du côté entier ; $\dfrac{KL}{SC}$ : mauvais côté ; $\dfrac{SB}{SK}$ : triangles mélangés ; « semble parallèle » : parallélisme non justifié.
:::

::: attention Erreur fréquente
Recopier les rapports sans les relire : on vérifie que chaque rapport a le petit triangle en haut, le côté entier correspondant en bas.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
