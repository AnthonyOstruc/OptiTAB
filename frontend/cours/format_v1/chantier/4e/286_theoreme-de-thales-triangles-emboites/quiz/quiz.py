# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Théorème de Thalès (triangles emboîtés) » (4e, notion 286).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les six sections du cours ; quiz _P[0:2] (configuration, théorème), _P[2:4] (calculer une longueur,
agrandissement et réduction), _P[4:6] (vie courante, rédiger une solution).
Données différentes du cours, des exercices et de la fiche : EFG (K, L) ; PQR (T, W) ; XYZ (U, V) ; DEF (G, H :
6 ; 8 ; 12 → 9) ; JKL (P, Q : 2 ; 3 ; 7 → 2,8) ; CDE (F, G : 6 ; 4 ; 6 → 15) ; coefficient 0,6 et côté 9 cm ;
perche 2 m, ombre 1,6 m, ombre du mât 12 m (15 m) ; perche 1,5 m, ombre 1,2 m, lampadaire 4,8 m d'ombre (6 m) ;
lac : OD = 20 m, DP = 30 m, DE = 18 m (45 m) ; HKM (E, G : 4 ; 10 ; 6,5 → 2,6) ; RUV (E, F : 2 ; 7 ; 10,5 → 3).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_286", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 286,
    "titre": "Théorème de Thalès (triangles emboîtés)",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : configuration et théorème
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître les triangles emboîtés",
        "partie": _P[0],
        "enonce": r"Sur la figure ci-dessous, $K \in [EF]$, $L \in [EG]$, et les petites flèches indiquent que $(KL) \parallel (FG)$. Quels sont les deux triangles emboîtés ?",
        "figure": "a1",
        "choix": [
            r"$EKL$ et $EFG$",
            r"$KLF$ et $EFG$",
            r"$EKL$ et $KFG$",
            r"$KFL$ et $LFG$",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer le sommet commun** : $E$, d'où partent les deux côtés $[EF]$ et $[EG]$ qui portent $K$ et $L$ (figure).
2. **Le petit triangle** : il a pour sommets $E$, $K$ et $L$ ; son côté $[KL]$ est parallèle à $[FG]$.
3. **Le grand triangle** : $EFG$, qui contient le petit triangle $EKL$.

::: resultat
Les triangles emboîtés sont $EKL$ et $EFG$, de sommet commun $E$.
:::

::: attention Erreur fréquente
Choisir un triangle qui ne contient pas le sommet commun, comme $KFG$ : les deux triangles emboîtés partagent toujours le sommet $E$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le parallélisme se justifie",
        "partie": _P[0],
        "enonce": r"Sur une figure, si deux segments ont l'air parallèles, on peut appliquer le théorème de Thalès sans autre justification.",
        "reponse": False,
        "explication": r"""1. **Rappeler les conditions** : deux points sur les côtés du triangle et deux droites parallèles (figure).
2. **D'où vient le parallélisme** : il est donné par l'énoncé ou par un codage, ou bien démontré par une propriété.
3. **Conclure** : une impression visuelle ne prouve rien ; deux segments presque parallèles ne le sont pas forcément.

::: resultat
Faux : le parallélisme doit être donné ou démontré, jamais lu « à l'œil ».
:::

::: attention Erreur fréquente
Appliquer le théorème parce que « ça a l'air parallèle » : sans parallélisme justifié, les rapports ne sont pas égaux.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Compléter l'égalité des rapports",
        "partie": _P[1],
        "enonce": r"Dans le triangle $PQR$, $T \in [PQ]$, $W \in [PR]$ et $(TW) \parallel (QR)$. Associer chaque égalité à la longueur qui la complète.",
        "gauche": [
            r"$\dfrac{PT}{PQ} = \dfrac{PW}{\dots}$",
            r"$\dfrac{TW}{QR} = \dfrac{PT}{\dots}$",
            r"$\dfrac{PW}{PR} = \dfrac{TW}{\dots}$",
            r"$\dfrac{PQ}{PT} = \dfrac{PR}{\dots}$",
        ],
        "droite": [r"$PR$", r"$PQ$", r"$QR$", r"$PW$"],
        "explication": r"""1. **Apparier les côtés** : $[PT]$ avec $[PQ]$, $[PW]$ avec $[PR]$, et les côtés parallèles $[TW]$ avec $[QR]$ (figure).
2. **Petit en haut, grand en bas** : $\dfrac{PT}{PQ} = \dfrac{PW}{PR} = \dfrac{TW}{QR}$ ; il manque $PR$, puis $PQ$, puis $QR$.
3. **Rapports inversés** : on peut tout inverser, à condition de le faire des deux côtés : $\dfrac{PQ}{PT} = \dfrac{PR}{PW}$.

::: resultat
$\dfrac{PW}{PR}$ ; $\dfrac{PT}{PQ}$ ; $\dfrac{TW}{QR}$ ; $\dfrac{PR}{PW}$.
:::

::: attention Erreur fréquente
Mettre au dénominateur un côté qui n'est pas le correspondant : $[TW]$ va toujours avec le côté parallèle $[QR]$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Les égalités justes",
        "partie": _P[1],
        "enonce": r"Dans le triangle $XYZ$, $U \in [XY]$, $V \in [XZ]$ et $(UV) \parallel (YZ)$. Cocher les égalités justes.",
        "choix": [
            r"$\dfrac{XU}{XY} = \dfrac{XV}{XZ}$",
            r"$\dfrac{UV}{YZ} = \dfrac{XV}{XY}$",
            r"$\dfrac{XY}{XU} = \dfrac{XZ}{XV}$",
            r"$\dfrac{XU}{XY} = \dfrac{YZ}{UV}$",
            r"$\dfrac{XV}{XZ} = \dfrac{UV}{YZ}$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Écrire l'égalité du théorème** : $\dfrac{XU}{XY} = \dfrac{XV}{XZ} = \dfrac{UV}{YZ}$ (figure).
2. **Tester chaque égalité** : les justes prennent deux de ces rapports, ou les inversent tous les deux.
3. **Repérer les fausses** : $\dfrac{XV}{XY}$ mélange deux côtés qui ne se correspondent pas ; $\dfrac{YZ}{UV}$ met le grand triangle en haut d'un seul côté.

::: resultat
Vraies : $\dfrac{XU}{XY} = \dfrac{XV}{XZ}$ ; $\dfrac{XY}{XU} = \dfrac{XZ}{XV}$ ; $\dfrac{XV}{XZ} = \dfrac{UV}{YZ}$.
:::

::: attention Erreur fréquente
Inverser un seul rapport : si le petit triangle est en haut à gauche du signe $=$, il est aussi en haut à droite.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Justifier des parallèles",
        "partie": _P[0],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Deux droites perpendiculaires à une même droite sont parallèles entre elles.",
            r"Si $K \in [EF]$, $L \in [EG]$ et $EK = EL$, alors $(KL) \parallel (FG)$.",
            r"Deux lampadaires verticaux plantés sur une place horizontale sont parallèles.",
            r"Pour appliquer le théorème de Thalès, il suffit que $K$ soit sur $[EF]$ et $L$ sur $[EG]$.",
            r"Deux segments de même longueur sont parallèles.",
        ],
        "bonnes": [0, 2],
        "explication": r"""1. **La propriété du cours** : deux droites perpendiculaires à une même droite sont parallèles (figure).
2. **L'appliquer** : deux lampadaires verticaux sont perpendiculaires au sol horizontal, donc parallèles.
3. **Écarter les pièges** : $EK = EL$ ne suffit pas (il faudrait aussi $EF = EG$) ; des points sur les côtés ne suffisent pas sans parallèles ; une même longueur ne dit rien de la direction.

::: resultat
Vraies : deux perpendiculaires à une même droite sont parallèles ; les deux lampadaires verticaux sont parallèles.
:::

::: attention Erreur fréquente
Oublier la troisième condition : $K \in [EF]$ et $L \in [EG]$ ne suffisent pas, il faut aussi $(KL) \parallel (FG)$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer, agrandir, réduire
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un premier calcul",
        "partie": _P[2],
        "enonce": r"Dans le triangle $DEF$, $G \in [DE]$, $H \in [DF]$ et $(GH) \parallel (EF)$, avec $DG = 6$ cm, $DE = 8$ cm et $DF = 12$ cm. Combien mesure $DH$ ?",
        "choix": [r"$9$ cm", r"$16$ cm", r"$10$ cm", r"$4{,}5$ cm"],
        "bonne": 0,
        "explication": r"""1. **Écrire les rapports utiles** : $\dfrac{DG}{DE} = \dfrac{DH}{DF}$ (figure).
2. **Remplacer** : $\dfrac{6}{8} = \dfrac{DH}{12}$.
3. **Produit en croix** : $DH = \dfrac{12 \times 6}{8} = \dfrac{72}{8} = 9$ cm ; contrôle : $9 < 12$.

::: resultat
$DH = 9$ cm.
:::

::: attention Erreur fréquente
Retrancher au lieu de multiplier ($12 - 2 = 10$ cm) : les longueurs sont proportionnelles, on utilise un produit en croix.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Reconstituer le côté entier",
        "partie": _P[2],
        "enonce": r"Dans le triangle $JKL$, $P \in [JK]$, $Q \in [JL]$ et $(PQ) \parallel (KL)$, avec $JP = 2$ cm, $PK = 3$ cm et $KL = 7$ cm. Alors $PQ = 2{,}8$ cm.",
        "reponse": True,
        "explication": r"""1. **Reconstituer le côté entier** : $JK = JP + PK = 2 + 3 = 5$ cm (figure).
2. **Écrire et remplacer** : $\dfrac{JP}{JK} = \dfrac{PQ}{KL}$, soit $\dfrac{2}{5} = \dfrac{PQ}{7}$.
3. **Produit en croix** : $PQ = \dfrac{7 \times 2}{5} = \dfrac{14}{5} = 2{,}8$ cm.

::: resultat
Vrai : $PQ = 2{,}8$ cm.
:::

::: attention Erreur fréquente
Diviser par le morceau $PK$ : $\dfrac{7 \times 2}{3} \approx 4{,}7$ cm ; le dénominateur est le côté entier $JK$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer un côté du grand triangle",
        "partie": _P[2],
        "enonce": r"Dans le triangle $CDE$, $F \in [CD]$, $G \in [CE]$ et $(FG) \parallel (DE)$, avec $CF = 6$ cm, $CG = 4$ cm et $GE = 6$ cm. Calculer $CD$, en cm.",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["9", "2,4", "10", "4"],
        "unite": "cm",
        "placeholder": "une longueur en cm",
        "explication": r"""1. **Reconstituer le côté entier** : $CE = CG + GE = 4 + 6 = 10$ cm (figure).
2. **Écrire et remplacer** : $\dfrac{CF}{CD} = \dfrac{CG}{CE}$, soit $\dfrac{6}{CD} = \dfrac{4}{10}$.
3. **Produit en croix** : $CD = \dfrac{6 \times 10}{4} = \dfrac{60}{4} = 15$ cm ; contrôle : $15 > 6$, le grand côté est bien le plus long.

::: resultat
$CD = 15$ cm.
:::

::: attention Erreur fréquente
Utiliser le morceau $GE$ à la place de $CE$ : $\dfrac{6 \times 6}{4} = 9$ cm est faux ; on additionne d'abord $CG + GE$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Utiliser le coefficient",
        "partie": _P[3],
        "enonce": r"Dans une configuration de Thalès, le petit triangle est une réduction du grand de coefficient $0{,}6$. Le côté parallèle du grand triangle mesure $9$ cm. Combien mesure le côté parallèle du petit triangle ?",
        "choix": [r"$5{,}4$ cm", r"$15$ cm", r"$8{,}4$ cm", r"$3{,}6$ cm"],
        "bonne": 0,
        "explication": r"""1. **Sens de la réduction** : on passe du grand triangle au petit en multipliant par $0{,}6$ (figure).
2. **Multiplier** : $9 \times 0{,}6 = 5{,}4$ cm.
3. **Contrôler** : $5{,}4 < 9$, le côté du petit triangle est bien plus court.

::: resultat
Le côté parallèle du petit triangle mesure $5{,}4$ cm.
:::

::: attention Erreur fréquente
Diviser par le coefficient ($9 \div 0{,}6 = 15$ cm) : cela agrandit, alors qu'une réduction raccourcit.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ce que conserve une réduction",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si le coefficient de réduction est $0{,}75$, le périmètre du petit triangle est égal à $0{,}75$ fois celui du grand.",
            r"Les angles du petit triangle sont multipliés par le coefficient de réduction.",
            r"Un coefficient de réduction est toujours plus grand que $1$.",
            r"Si le petit triangle est une réduction de coefficient $0{,}4$, le grand en est un agrandissement de coefficient $2{,}5$.",
            r"Avec $XU = 4$ cm et $XY = 10$ cm, le coefficient de réduction vaut $2{,}5$.",
        ],
        "bonnes": [0, 3],
        "explication": r"""1. **Longueurs et périmètre** : ils sont multipliés par le coefficient, ici $0{,}75$ (figure).
2. **Les angles** : ils ne changent pas, les deux triangles ont la même forme ; et une réduction a un coefficient inférieur à $1$.
3. **Les deux coefficients** : l'agrandissement est l'inverse de la réduction, $\dfrac{1}{0{,}4} = 2{,}5$ ; avec $XU = 4$ et $XY = 10$, $k = \dfrac{4}{10} = 0{,}4$, et non $2{,}5$.

::: resultat
Vraies : le périmètre est multiplié par $0{,}75$ ; l'agrandissement inverse a pour coefficient $2{,}5$.
:::

::: attention Erreur fréquente
Diviser le grand côté par le petit pour une réduction : $k = \dfrac{\text{petit}}{\text{grand}}$, toujours inférieur à $1$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : vie courante, rédaction
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'ombre d'un mât",
        "partie": _P[4],
        "enonce": r"Au même moment, une perche verticale de $2$ m a une ombre de $1{,}6$ m, et un mât vertical a une ombre de $12$ m ; les deux ombres ont la même extrémité $O$. Quelle égalité permet de calculer la hauteur $h$ du mât ?",
        "choix": [
            r"$\dfrac{1{,}6}{12} = \dfrac{2}{h}$",
            r"$\dfrac{1{,}6}{2} = \dfrac{h}{12}$",
            r"$\dfrac{12}{1{,}6} = \dfrac{2}{h}$",
            r"$\dfrac{2}{12} = \dfrac{1{,}6}{h}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer les triangles emboîtés** : sommet commun $O$ ; le petit triangle contient la perche, le grand le mât (figure).
2. **Justifier le parallélisme** : la perche et le mât sont verticaux, donc perpendiculaires au sol, donc parallèles.
3. **Écrire les rapports** : ombre de la perche sur ombre du mât, perche sur mât : $\dfrac{1{,}6}{12} = \dfrac{2}{h}$, d'où $h = \dfrac{12 \times 2}{1{,}6} = 15$ m.

::: resultat
$\dfrac{1{,}6}{12} = \dfrac{2}{h}$ ; le mât mesure $15$ m.
:::

::: attention Erreur fréquente
Mélanger une ombre et une hauteur dans un même rapport : chaque rapport compare deux longueurs correspondantes (ombre avec ombre, hauteur avec hauteur).
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La hauteur d'un lampadaire",
        "partie": _P[4],
        "enonce": r"Une perche verticale de $1{,}5$ m a une ombre de $1{,}2$ m. Au même moment, l'ombre d'un lampadaire vertical mesure $4{,}8$ m, avec la même extrémité. Alors le lampadaire mesure $3{,}84$ m.",
        "reponse": False,
        "explication": r"""1. **Écrire les rapports** : perche et lampadaire sont parallèles (verticaux) ; $\dfrac{1{,}2}{4{,}8} = \dfrac{1{,}5}{h}$ (figure).
2. **Produit en croix** : $h = \dfrac{4{,}8 \times 1{,}5}{1{,}2} = \dfrac{7{,}2}{1{,}2} = 6$ m.
3. **Contrôler** : l'ombre du lampadaire est $4$ fois celle de la perche, sa hauteur aussi : $1{,}5 \times 4 = 6$ m.

::: resultat
Faux : le lampadaire mesure $6$ m.
:::

::: attention Erreur fréquente
Inverser un rapport ($\dfrac{4{,}8 \times 1{,}2}{1{,}5} = 3{,}84$ m) : on garde ombre avec ombre et hauteur avec hauteur.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La longueur d'un lac",
        "partie": _P[4],
        "enonce": r"Pour connaître la longueur $PQ$ d'un lac, on plante deux piquets : $D \in [OP]$, $E \in [OQ]$ et $(DE) \parallel (PQ)$. On mesure $OD = 20$ m, $DP = 30$ m et $DE = 18$ m. Calculer $PQ$, en m.",
        "nature": "nombre",
        "reponses": ["45"],
        "acceptees": ["45"],
        "refusees": ["27", "7,2", "12", "50"],
        "unite": "m",
        "placeholder": "une longueur en m",
        "explication": r"""1. **Reconstituer le côté entier** : $OP = OD + DP = 20 + 30 = 50$ m (figure).
2. **Écrire et remplacer** : $\dfrac{OD}{OP} = \dfrac{DE}{PQ}$, soit $\dfrac{20}{50} = \dfrac{18}{PQ}$.
3. **Produit en croix** : $PQ = \dfrac{50 \times 18}{20} = \dfrac{900}{20} = 45$ m ; contrôle : $45 > 18$.

::: resultat
Le lac mesure $45$ m de long.
:::

::: attention Erreur fréquente
Prendre $DP = 30$ m au lieu de $OP$ : $\dfrac{30 \times 18}{20} = 27$ m est faux ; le rapport utilise le côté entier issu de $O$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une rédaction complète",
        "partie": _P[5],
        "enonce": r"Dans le triangle $HKM$, $E \in [HK]$, $G \in [HM]$ et $(EG) \parallel (KM)$, avec $HE = 4$ cm, $HK = 10$ cm et $KM = 6{,}5$ cm. Ranger les phrases de la rédaction dans l'ordre.",
        "etapes": [
            r"Dans le triangle $HKM$, $E \in [HK]$, $G \in [HM]$ et $(EG) \parallel (KM)$.",
            r"D'après le théorème de Thalès : $\dfrac{HE}{HK} = \dfrac{HG}{HM} = \dfrac{EG}{KM}$.",
            r"On remplace : $\dfrac{4}{10} = \dfrac{EG}{6{,}5}$.",
            r"$EG = \dfrac{6{,}5 \times 4}{10} = 2{,}6$ : le segment $[EG]$ mesure $2{,}6$ cm.",
        ],
        "explication": r"""1. **Citer les données** : les trois conditions, points sur les côtés et droites parallèles (figure).
2. **Nommer le théorème** et écrire les trois rapports, puis remplacer par les valeurs connues en gardant deux rapports.
3. **Calculer et conclure** : produit en croix, puis une phrase avec l'unité.

::: resultat
Ordre : les données ; le théorème de Thalès ; le remplacement ; le calcul et la conclusion.
:::

::: attention Erreur fréquente
Écrire directement $\dfrac{4}{10} = \dfrac{EG}{6{,}5}$ sans citer les données ni le théorème : le calcul est juste, mais la solution n'est pas justifiée.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Relire une rédaction",
        "partie": _P[5],
        "enonce": r"Les longueurs sont en cm. Noé rédige : « Dans le triangle $RUV$,$E \in [RU]$, $F \in [RV]$ et $(EF) \parallel (UV)$. D'après le théorème de Thalès, $\dfrac{RE}{RU} = \dfrac{RF}{RV} = \dfrac{EF}{UV}$, donc $\dfrac{2}{7} = \dfrac{EF}{10{,}5}$. » Cocher les affirmations vraies.",
        "choix": [
            r"Les trois conditions du théorème sont citées.",
            r"Il faut d'abord mesurer $EF$ sur la figure pour vérifier.",
            r"Le produit en croix donne $EF = \dfrac{10{,}5 \times 2}{7} = 3$.",
            r"Le résultat est plausible : $3 < 10{,}5$.",
            r"La rédaction est complète : il n'y a rien à ajouter.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Relire le début** : les données (points sur les côtés, parallèles) et le théorème sont bien cités (figure).
2. **Finir le calcul** : $EF = \dfrac{10{,}5 \times 2}{7} = \dfrac{21}{7} = 3$, et $3 < 10{,}5$ : le côté du petit triangle est plus court.
3. **Repérer ce qui manque** : le calcul final et la phrase de conclusion avec l'unité ; une mesure sur la figure n'est jamais une preuve.

::: resultat
Vraies : les trois conditions sont citées ; le produit en croix donne $EF = 3$ ; le résultat est plausible.
:::

::: attention Erreur fréquente
S'arrêter à l'égalité des rapports : une solution se termine par le calcul et une phrase de conclusion avec l'unité.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Triangles emboîtés et théorème",
        "intro": "Reconnaître la configuration, justifier le parallélisme et écrire l'égalité des trois rapports.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer une longueur, agrandir et réduire",
        "intro": "Produit en croix, côté entier reconstitué, puis coefficient de réduction et d'agrandissement.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Problèmes concrets et rédaction",
        "intro": "Ombres, hauteurs et distances inaccessibles, puis une rédaction complète et relue.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
