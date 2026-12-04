# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Théorème de Thalès et triangles semblables » (3e, notion 232).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les six sections du cours ; quiz _P[0:2] (théorème, calcul), _P[2:4] (réciproque, triangles semblables),
_P[4:6] (longueur inaccessible, rédaction).
Données différentes du cours, des exercices et de la fiche : papillon R, U, S, V, T ; emboîtée E, K, F, L, G avec
EK = 2,8 cm, EF = 7 cm, EG = 9,5 cm (EL = 3,8 cm) ; O, P, Q, R, S avec OP = 6 cm, PQ = 3 cm, QS = 12 cm (PR = 8 cm) ;
réciproque T, U, V, W, X avec 2,6/4 = 5,2/8 = 0,65 ; triangles PQR et XYZ, PQ = 5 cm, QR = 7 cm, XY = 8 cm
(YZ = 11,2 cm) ; agrandissement k = 1,4 d'un triangle de périmètre 20 cm et d'aire 25 cm² (28 cm, 49 cm²) ; jalon de
1,2 m, ombre 0,9 m, mât à l'ombre de 6,3 m (8,4 m) ; rédaction d'un élève avec 2,2/4 = 3,3/6 = 0,55.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_232", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 232,
    "titre": "Théorème de Thalès et triangles semblables",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : le théorème, calculer une longueur
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire les rapports",
        "partie": _P[0],
        "enonce": r"Sur la figure, les points $U$, $R$, $S$ sont alignés, ainsi que $V$, $R$, $T$, et $(UV) \parallel (ST)$. Quelle égalité donne le théorème de Thalès ?",
        "figure": "a1_enonce",
        "choix": [
            r"$\dfrac{RU}{RS} = \dfrac{RV}{RT} = \dfrac{UV}{ST}$",
            r"$\dfrac{RU}{US} = \dfrac{RV}{VT} = \dfrac{UV}{ST}$",
            r"$\dfrac{RS}{RU} = \dfrac{RV}{RT} = \dfrac{UV}{ST}$",
            r"$\dfrac{RU}{RT} = \dfrac{RV}{RS} = \dfrac{UV}{ST}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les deux triangles** : le petit triangle $RUV$ et le grand triangle $RST$ ont le sommet $R$ en commun (figure).
2. **Les côtés correspondants** : $[RU]$ correspond à $[RS]$, $[RV]$ à $[RT]$, et les côtés parallèles $[UV]$ et $[ST]$ se correspondent.
3. **Écrire les rapports** : le petit triangle au numérateur, le grand au dénominateur : $\dfrac{RU}{RS} = \dfrac{RV}{RT} = \dfrac{UV}{ST}$.

::: resultat
$\dfrac{RU}{RS} = \dfrac{RV}{RT} = \dfrac{UV}{ST}$.
:::

::: attention Erreur fréquente
Mélanger les triangles dans un même rapport, ou utiliser $US$ et $VT$ : les longueurs se mesurent depuis le point commun $R$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La configuration papillon",
        "partie": _P[0],
        "enonce": r"Le théorème de Thalès ne s'applique pas dans une configuration papillon.",
        "reponse": False,
        "explication": r"""1. **Les hypothèses** : deux droites sécantes en un point, coupées par deux droites parallèles (figure).
2. **Les deux configurations** : emboîtée ou papillon, ces hypothèses sont les mêmes ; seule la position des points change.
3. **Conclure** : le théorème s'applique de la même façon, avec des longueurs toujours positives ; l'affirmation est fausse.

::: resultat
Faux : le théorème de Thalès s'applique aussi en configuration papillon.
:::

::: attention Erreur fréquente
Croire que le petit triangle doit être à l'intérieur du grand : en papillon, les deux triangles n'ont que le sommet commun.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une longueur",
        "partie": _P[1],
        "enonce": r"Sur la figure, $K \in [EF]$, $L \in [EG]$ et $(KL) \parallel (FG)$, avec $EK = 2{,}8$ cm, $EF = 7$ cm et $EG = 9{,}5$ cm. Calculer $EL$, en cm.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["3,8"],
        "acceptees": ["3,8", "3,80"],
        "refusees": ["23,75", "2,06", "6,7"],
        "tolerance": 0.005,
        "unite": "cm",
        "placeholder": "longueur EL",
        "explication": r"""1. **Les hypothèses** : $E$, $K$, $F$ sont alignés, $E$, $L$, $G$ aussi, et $(KL) \parallel (FG)$ ; d'après le théorème de Thalès, $\dfrac{EK}{EF} = \dfrac{EL}{EG}$ (figure).
2. **Remplacer** : $\dfrac{2{,}8}{7} = \dfrac{EL}{9{,}5}$.
3. **Produit en croix** : $EL = \dfrac{2{,}8 \times 9{,}5}{7} = 3{,}8$ cm. Contrôle : $3{,}8 < 9{,}5$.

::: resultat
$EL = 3{,}8$ cm.
:::

::: attention Erreur fréquente
Renverser un rapport ($23{,}75$ cm, plus long que $EG$) ou ajouter au lieu de multiplier : le petit triangle est une réduction du grand.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les côtés correspondants",
        "partie": _P[0],
        "enonce": r"On a $K \in [EF]$, $L \in [EG]$ et $(KL) \parallel (FG)$. Associer chaque élément du triangle $EKL$ à l'élément correspondant du triangle $EFG$.",
        "gauche": [
            r"le côté $[EK]$",
            r"le côté $[EL]$",
            r"le côté $[KL]$",
            r"le triangle $EKL$",
        ],
        "droite": [
            r"le côté $[EF]$",
            r"le côté $[EG]$",
            r"le côté $[FG]$",
            r"une réduction du triangle $EFG$",
        ],
        "explication": r"""1. **Sur la même droite** : $[EK]$ est porté par $[EF]$ et $[EL]$ par $[EG]$ ; ils se correspondent (figure).
2. **Les côtés parallèles** : $[KL]$ et $[FG]$ sont parallèles ; ils se correspondent.
3. **Les triangles** : les côtés de $EKL$ sont proportionnels à ceux de $EFG$, avec un rapport inférieur à $1$ : $EKL$ est une réduction de $EFG$.

::: resultat
$[EK]$ : $[EF]$ ; $[EL]$ : $[EG]$ ; $[KL]$ : $[FG]$ ; $EKL$ : une réduction de $EFG$.
:::

::: attention Erreur fréquente
Associer $[KL]$ à $[EF]$ ou à $[EG]$ : le côté opposé au sommet commun correspond toujours au côté parallèle.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une longueur donnée par morceaux",
        "partie": _P[1],
        "enonce": r"Sur la figure, $P \in [OQ]$, $R \in [OS]$ et $(PR) \parallel (QS)$, avec $OP = 6$ cm, $PQ = 3$ cm et $QS = 12$ cm. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"$OQ = 9$ cm",
            r"$PR = 8$ cm",
            r"$PR = \dfrac{6 \times 12}{3} = 24$ cm",
            r"$\dfrac{OP}{OQ} = \dfrac{2}{3}$",
            r"$\dfrac{OP}{PQ} = \dfrac{PR}{QS}$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Reconstituer le côté entier** : $P$ est sur $[OQ]$, donc $OQ = OP + PQ = 6 + 3 = 9$ cm (vrai) (figure).
2. **Les rapports depuis $O$** : $\dfrac{OP}{OQ} = \dfrac{6}{9} = \dfrac{2}{3}$ (vrai) ; $PQ$ ne figure jamais dans les rapports (faux pour $\dfrac{OP}{PQ}$).
3. **Calculer** : $\dfrac{OP}{OQ} = \dfrac{PR}{QS}$ donne $PR = \dfrac{6 \times 12}{9} = 8$ cm (vrai) ; diviser par $PQ = 3$ donne $24$ cm (faux).

::: resultat
Vraies : $OQ = 9$ cm ; $PR = 8$ cm ; $\dfrac{OP}{OQ} = \dfrac{2}{3}$.
:::

::: attention Erreur fréquente
Utiliser le morceau $PQ$ au lieu du côté entier $OQ$ : on calcule d'abord $OQ = OP + PQ$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : réciproque, triangles semblables
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La condition oubliée",
        "partie": _P[2],
        "enonce": r"Les points $T$, $U$, $V$ sont alignés, ainsi que $T$, $W$, $X$, et $\dfrac{TU}{TV} = \dfrac{TW}{TX}$. Que faut-il encore vérifier pour conclure que $(UW) \parallel (VX)$ ?",
        "choix": [
            "que les points sont alignés dans le même ordre sur les deux droites",
            r"que $\dfrac{UW}{VX}$ est égal aux deux autres rapports",
            r"que le triangle $TVX$ est rectangle",
            "rien : on peut déjà conclure",
        ],
        "bonne": 0,
        "explication": r"""1. **La réciproque** : elle demande des alignements **dans le même ordre** et l'égalité $\dfrac{TU}{TV} = \dfrac{TW}{TX}$ (figure).
2. **Pourquoi l'ordre** : si $W$ était de l'autre côté de $T$, les rapports pourraient être égaux sans que les droites soient parallèles.
3. **Ce qui ne sert pas** : le rapport $\dfrac{UW}{VX}$ et un angle droit ne font pas partie de la réciproque.

::: resultat
Il faut vérifier que les points sont alignés dans le même ordre.
:::

::: attention Erreur fréquente
Oublier « dans le même ordre » : c'est l'hypothèse la plus souvent omise dans les copies.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Reconnaître des triangles semblables",
        "partie": _P[3],
        "enonce": r"Deux triangles qui ont deux paires d'angles égaux sont semblables.",
        "reponse": True,
        "explication": r"""1. **La définition** : deux triangles sont semblables lorsque leurs trois angles sont égaux deux à deux (figure).
2. **La somme des angles** : elle vaut $180^\circ$ ; si deux paires d'angles sont égales, la troisième l'est aussi.
3. **Conclure** : deux paires d'angles égaux suffisent ; l'affirmation est vraie.

::: resultat
Vrai : deux paires d'angles égaux suffisent pour que deux triangles soient semblables.
:::

::: attention Erreur fréquente
Exiger des côtés égaux : des triangles semblables ont la même forme, mais pas forcément la même taille.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer dans des triangles semblables",
        "partie": _P[3],
        "enonce": r"Les triangles $PQR$ et $XYZ$ sont semblables, avec $\widehat{P} = \widehat{X}$, $\widehat{Q} = \widehat{Y}$ et $\widehat{R} = \widehat{Z}$. On donne $PQ = 5$ cm, $QR = 7$ cm et $XY = 8$ cm. Calculer $YZ$, en cm.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["11,2"],
        "acceptees": ["11,2", "11,20"],
        "refusees": ["4,375", "10", "1,6"],
        "tolerance": 0.005,
        "unite": "cm",
        "placeholder": "longueur YZ",
        "explication": r"""1. **Associer les côtés** : $[XY]$ correspond à $[PQ]$ et $[YZ]$ à $[QR]$, car ils joignent les sommets des angles égaux (figure).
2. **Le rapport d'agrandissement** : $k = \dfrac{XY}{PQ} = \dfrac{8}{5} = 1{,}6$.
3. **Calculer** : $YZ = 1{,}6 \times 7 = 11{,}2$ cm.

::: resultat
$YZ = 11{,}2$ cm.
:::

::: attention Erreur fréquente
Ajouter $3$ cm à chaque côté ($10$ cm) : un agrandissement multiplie les longueurs, il ne les augmente pas d'une même quantité.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Démontrer un parallélisme",
        "partie": _P[2],
        "enonce": r"Les points $T$, $U$, $V$ sont alignés dans cet ordre, ainsi que $T$, $W$, $X$, avec $TU = 2{,}6$ cm, $TV = 4$ cm, $TW = 5{,}2$ cm et $TX = 8$ cm. Ranger dans l'ordre les étapes qui démontrent que $(UW) \parallel (VX)$.",
        "etapes": [
            r"calculer $\dfrac{TU}{TV} = \dfrac{2{,}6}{4} = 0{,}65$ et $\dfrac{TW}{TX} = \dfrac{5{,}2}{8} = 0{,}65$",
            "constater que les deux rapports sont égaux",
            "citer l'ordre des points sur les deux droites",
            "nommer la réciproque du théorème de Thalès",
            r"conclure : $(UW) \parallel (VX)$",
        ],
        "explication": r"""1. **Calculer séparément** les deux rapports, sans arrondi : $0{,}65$ et $0{,}65$ (figure).
2. **Constater l'égalité**, puis citer l'ordre des points : $T$, $U$, $V$ et $T$, $W$, $X$ dans le même ordre.
3. **Nommer la réciproque** du théorème de Thalès et conclure : $(UW) \parallel (VX)$.

::: resultat
Calculer les rapports → constater l'égalité → citer l'ordre des points → nommer la réciproque → conclure.
:::

::: attention Erreur fréquente
Citer « le théorème de Thalès » pour démontrer un parallélisme : c'est sa réciproque qu'il faut nommer.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Agrandir un triangle",
        "partie": _P[3],
        "enonce": r"Un triangle de périmètre $20$ cm et d'aire $25$ cm² est agrandi avec le rapport $k = 1{,}4$. Cocher les affirmations vraies.",
        "choix": [
            r"Le périmètre du triangle agrandi vaut $28$ cm.",
            r"L'aire du triangle agrandi vaut $35$ cm².",
            r"L'aire du triangle agrandi vaut $49$ cm².",
            r"Les angles du triangle agrandi sont multipliés par $1{,}4$.",
            r"Une réduction de rapport $\dfrac{5}{7}$ redonne le triangle initial.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les longueurs** : elles sont multipliées par $k$, donc le périmètre aussi : $20 \times 1{,}4 = 28$ cm (vrai) (figure).
2. **Les aires** : elles sont multipliées par $k^2 = 1{,}96$ : $25 \times 1{,}96 = 49$ cm² (vrai) ; $35$ cm² correspond à une multiplication par $k$ (faux). Les angles ne changent pas (faux).
3. **Revenir au départ** : on multiplie par $\dfrac{1}{1{,}4} = \dfrac{10}{14} = \dfrac{5}{7}$ (vrai).

::: resultat
Vraies : le périmètre vaut $28$ cm ; l'aire vaut $49$ cm² ; une réduction de rapport $\dfrac{5}{7}$ redonne le triangle initial.
:::

::: attention Erreur fréquente
Multiplier l'aire par $k$ au lieu de $k^2$ : c'est l'erreur la plus fréquente sur les agrandissements.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : longueur inaccessible, rédaction
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La méthode des ombres",
        "partie": _P[4],
        "enonce": r"Pour calculer la hauteur d'un immeuble grâce à son ombre et à celle d'un jalon vertical, on utilise le fait que :",
        "choix": [
            "les rayons du soleil sont parallèles, donc les deux triangles formés sont semblables",
            "l'ombre d'un objet est toujours égale à sa hauteur",
            "le soleil est à la verticale de l'immeuble",
            "l'immeuble et le jalon ont la même hauteur",
        ],
        "bonne": 0,
        "explication": r"""1. **Les rayons du soleil** : le soleil est très loin, ses rayons sont considérés comme parallèles (figure).
2. **Les deux triangles** : hauteur, ombre et rayon forment des triangles rectangles qui ont le même angle avec le sol ; ils sont semblables.
3. **Conclure** : leurs côtés sont proportionnels, ce qui donne la hauteur cherchée par un produit en croix.

::: resultat
Les rayons du soleil sont parallèles : les deux triangles sont semblables.
:::

::: attention Erreur fréquente
Mesurer les deux ombres à des moments différents : les rayons changent de direction au cours de la journée.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une rédaction complète",
        "partie": _P[5],
        "enonce": r"Pour calculer une longueur avec le théorème de Thalès, on peut écrire directement l'égalité des rapports, sans citer les alignements ni le parallélisme.",
        "reponse": False,
        "explication": r"""1. **Un théorème a des hypothèses** : les alignements et le parallélisme (figure).
2. **La rédaction attendue** : citer les alignements, le parallélisme, nommer le théorème, puis écrire les rapports et calculer.
3. **Conclure** : sans les hypothèses, la rédaction est incomplète ; l'affirmation est fausse.

::: resultat
Faux : il faut citer les alignements et le parallélisme avant d'écrire les rapports.
:::

::: attention Erreur fréquente
Penser que seul le résultat compte : au brevet, la citation des hypothèses et du théorème rapporte des points.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La hauteur d'un mât",
        "partie": _P[4],
        "enonce": r"Un jalon vertical de $1{,}2$ m a une ombre de $0{,}9$ m. Au même instant, l'ombre d'un mât vertical mesure $6{,}3$ m. Calculer la hauteur $h$ du mât, en mètres.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["8,4"],
        "acceptees": ["8,4", "8,40"],
        "refusees": ["4,725", "7,56", "6,6"],
        "tolerance": 0.005,
        "unite": "m",
        "placeholder": "hauteur du mât",
        "explication": r"""1. **Triangles semblables** : rayons parallèles, jalon et mât verticaux ; les côtés sont proportionnels (figure).
2. **Écrire la proportion** : $\dfrac{h}{1{,}2} = \dfrac{6{,}3}{0{,}9}$.
3. **Produit en croix** : $h = \dfrac{1{,}2 \times 6{,}3}{0{,}9} = 8{,}4$ m.

::: resultat
Le mât mesure $8{,}4$ m.
:::

::: attention Erreur fréquente
Renverser le rapport ($4{,}725$ m) : l'ombre du mât est sept fois celle du jalon, sa hauteur aussi.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quel outil pour quelle question ?",
        "partie": _P[5],
        "enonce": r"Associer chaque question à l'outil qu'on cite dans la rédaction.",
        "gauche": [
            "calculer une longueur",
            "démontrer que deux droites sont parallèles",
            "démontrer que deux droites ne sont pas parallèles",
            "calculer l'aire d'un triangle agrandi",
        ],
        "droite": [
            "le théorème de Thalès",
            "la réciproque du théorème de Thalès",
            "deux rapports différents",
            r"la multiplication de l'aire par $k^2$",
        ],
        "explication": r"""1. **Calculer une longueur** : alignements et parallèles donnent des rapports égaux ; c'est le théorème de Thalès (figure).
2. **Parallèles ou non** : des rapports égaux avec des points dans le même ordre donnent le parallélisme (réciproque) ; des rapports différents prouvent que les droites ne sont pas parallèles.
3. **Les aires** : dans un agrandissement de rapport $k$, l'aire est multipliée par $k^2$.

::: resultat
Longueur : théorème de Thalès ; parallèles : réciproque ; non parallèles : rapports différents ; aire agrandie : multiplication par $k^2$.
:::

::: attention Erreur fréquente
Citer le théorème de Thalès pour démontrer un parallélisme : il sert à calculer, sa réciproque sert à démontrer.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Corriger une rédaction",
        "partie": _P[5],
        "enonce": r"""Les points $R$, $K$, $S$ sont alignés dans cet ordre, ainsi que $R$, $L$, $T$, avec $RK = 2{,}2$ cm, $RS = 4$ cm, $RL = 3{,}3$ cm et $RT = 6$ cm. Un élève rédige :

« On a $\dfrac{RK}{RS} = \dfrac{2{,}2}{4} = 0{,}55$ et $\dfrac{RL}{RT} = \dfrac{3{,}3}{6} = 0{,}55$. Donc $(KL) \parallel (ST)$ d'après le théorème de Thalès. »

Cocher les affirmations vraies.""",
        "choix": [
            "Les deux calculs de rapports sont justes.",
            "L'élève devrait citer l'ordre des points sur les deux droites.",
            "Le théorème cité est le bon.",
            r"Il faut aussi calculer $\dfrac{KL}{ST}$.",
            "Une rédaction complète nomme la réciproque du théorème de Thalès.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Les calculs** : $\dfrac{2{,}2}{4} = 0{,}55$ et $\dfrac{3{,}3}{6} = 0{,}55$ (vrai) ; le rapport $\dfrac{KL}{ST}$ ne sert pas dans la réciproque (faux) (figure).
2. **L'ordre des points** : la réciproque exige que $R$, $K$, $S$ et $R$, $L$, $T$ soient dans le même ordre ; il faut le citer (vrai).
3. **Le bon théorème** : pour démontrer un parallélisme, on cite la réciproque du théorème de Thalès, et non le théorème lui-même : le théorème cité n'est pas le bon (faux) ; une rédaction complète nomme la réciproque (vrai).

::: resultat
Vraies : les deux calculs sont justes ; il faut citer l'ordre des points ; une rédaction complète nomme la réciproque du théorème de Thalès.
:::

::: attention Erreur fréquente
Confondre le théorème et sa réciproque : le théorème part du parallélisme, la réciproque y arrive.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le théorème et le calcul d'une longueur",
        "intro": "Écrire l'égalité des rapports en configuration emboîtée ou papillon et calculer une longueur.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Réciproque et triangles semblables",
        "intro": "Démontrer un parallélisme avec la réciproque, reconnaître des triangles semblables et calculer un agrandissement.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Longueurs inaccessibles et rédaction",
        "intro": "Calculer une hauteur grâce aux ombres, choisir le bon théorème et rédiger une démonstration complète.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
