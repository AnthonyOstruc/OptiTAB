# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les angles » (CM2, notion 303).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (angle à nommer, cinq angles à ranger, horloge à 10 h, triangle obtusangle, deux angles
de même ouverture, gabarit reporté, reproduction au calque, pliage d'un angle obtus, angle droit et deux reports).
Vérifications : verif_quiz.py (ouvertures des figures recalculées par leurs côtés, sommet = lettre du milieu, ordre
strict des angles, angles de l'horloge et du triangle, sommes, doubles et moitiés recalculés, données absentes).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Sommet, côtés, ouverture",
    "Aigu, droit ou obtus",
    "Comparer et reproduire",
    "Additionner, doubler, tripler",
    "Partager par pliage",
]

_CHAPITRE = {
    "notion": 303,
    "titre": "Les angles",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : nommer et classer
    {
        "id": "e1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nommer un angle",
        "partie": _P[0],
        "enonce": r"Quel nom désigne l'angle marqué par l'arc ?",
        "figure": "e1_enonce",
        "choix": [r"$\widehat{TRS}$", r"$\widehat{RTS}$", r"$\widehat{RST}$", r"$\widehat{STR}$"],
        "bonne": 0,
        "explication": r"""1. **Repérer le sommet** : les deux côtés de l'angle marqué partent du point $R$ (figure).
2. **Le sommet au milieu** : on écrit un point d'un côté, puis $R$, puis un point de l'autre côté : $\widehat{TRS}$, ou aussi $\widehat{SRT}$.
3. **Écarter les autres noms** : dans $\widehat{RTS}$ et $\widehat{STR}$, le sommet serait $T$ ; dans $\widehat{RST}$, ce serait $S$.

::: resultat
L'angle marqué se nomme $\widehat{TRS}$.
:::

::: attention Erreur fréquente
Écrire les lettres dans l'ordre où on les lit sur la figure : la lettre du milieu doit toujours être le sommet.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux noms pour un angle",
        "partie": _P[0],
        "enonce": r"$\widehat{KLM}$ et $\widehat{MLK}$ désignent le même angle.",
        "reponse": True,
        "explication": r"""1. **Le sommet** : dans les deux noms, la lettre du milieu est $L$ : le sommet est $L$ (figure).
2. **Les côtés** : dans les deux cas, les côtés partent de $L$ vers $K$ et vers $M$.
3. **Conclure** : on a seulement lu l'angle dans l'autre sens ; c'est la même ouverture.

::: resultat
Vrai : $\widehat{KLM}$ et $\widehat{MLK}$ désignent le même angle, de sommet $L$.
:::

::: attention Erreur fréquente
Croire que tout changement d'ordre des lettres est permis : $\widehat{LKM}$, lui, a pour sommet $K$ ; c'est un autre angle.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des ouvertures",
        "partie": _P[1],
        "enonce": r"Ranger les angles de la figure du plus petit au plus grand.",
        "figure": "e3_enonce",
        "etapes": [r"$B$", r"$E$", r"$C$", r"$A$", r"$D$"],
        "explication": r"""1. **Repérer l'angle droit** : en posant le coin de l'équerre, on voit que $C$ est droit (figure).
2. **Classer les autres** : $B$ et $E$ sont aigus, $B$ étant le plus fermé ; $A$ et $D$ sont obtus, $D$ étant le plus ouvert.
3. **Ranger** : $B$, $E$, $C$, $A$, $D$, sans tenir compte de la longueur des côtés ni de leur position.

::: resultat
Du plus petit au plus grand : $B$, $E$, $C$, $A$, $D$.
:::

::: attention Erreur fréquente
Se fier à la longueur des côtés : $B$ a les côtés les plus longs, mais c'est l'angle le plus fermé.
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les aiguilles à 10 h",
        "partie": _P[1],
        "enonce": r"À $10\ \text{h}$, les aiguilles d'une horloge forment un angle obtus.",
        "reponse": False,
        "explication": r"""1. **Les positions** : la grande aiguille montre le $12$, la petite aiguille le $10$ (figure).
2. **Comparer au coin de l'équerre** : de $12$ à $9$, les aiguilles feraient un angle droit ; le $10$ est entre les deux, donc l'angle est plus petit qu'un droit.
3. **Conclure** : $2$ intervalles d'une heure, au lieu de $3$ pour un angle droit : l'angle est aigu.

::: resultat
Faux : à $10\ \text{h}$, les aiguilles forment un angle aigu.
:::

::: attention Erreur fréquente
Regarder l'ouverture par le grand côté du cadran : l'angle des aiguilles est la plus petite ouverture entre elles.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un triangle avec un angle obtus",
        "partie": _P[1],
        "enonce": r"Un triangle a un angle obtus. Cocher les affirmations justes.",
        "choix": [r"Ses deux autres angles sont aigus.",
                  r"Il peut avoir un deuxième angle obtus.",
                  r"Il peut aussi avoir un angle droit.",
                  r"Son angle obtus est plus grand qu'un angle droit.",
                  r"Avec l'équerre posée sur cet angle obtus, coin sur le sommet et un bord sur un côté, l'autre côté reste à l'extérieur."],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **L'angle obtus** : il est plus grand qu'un angle droit ; l'équerre posée, coin sur le sommet, laisse l'autre côté à l'extérieur (figure).
2. **Un seul grand angle** : un triangle peut avoir un angle droit ou un angle obtus, jamais deux ; avec un angle obtus, il ne reste de la place que pour deux angles aigus.
3. **Conclure** : pas de deuxième angle obtus, pas d'angle droit en plus ; les deux autres angles sont aigus.

::: resultat
Justes : les deux autres angles sont aigus ; l'angle obtus est plus grand qu'un droit ; l'autre côté reste à l'extérieur de l'équerre.
:::

::: attention Erreur fréquente
Penser qu'un triangle peut avoir deux grands angles : dès qu'un angle est droit ou obtus, les deux autres sont aigus.
:::""",
        "figure_corrige": "e5_corrige",
    },
    # ================================================================ quiz 2 : comparer, reproduire, additionner, partager
    {
        "id": "f1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des côtés plus longs",
        "partie": _P[2],
        "enonce": r"L'angle $A$ a des côtés plus longs que l'angle $B$. Donc l'angle $A$ est plus grand que l'angle $B$.",
        "figure": "f1_enonce",
        "reponse": False,
        "explication": r"""1. **Comparer au calque** : on décalque $B$, puis on pose sommet sur sommet et un côté sur un côté de $A$ (figure).
2. **Regarder l'autre côté** : il tombe exactement sur l'autre côté de $A$ : les deux ouvertures sont égales.
3. **Conclure** : la longueur des traits ne compte pas ; seule l'ouverture compte.

::: resultat
Faux : les angles $A$ et $B$ ont la même ouverture.
:::

::: attention Erreur fréquente
Juger un angle à la longueur de ses côtés : des traits plus longs ne font pas un angle plus grand.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Reporter un gabarit",
        "partie": _P[3],
        "enonce": r"Un gabarit d'angle mesure $30^\circ$. Associer chaque construction à sa mesure.",
        "gauche": [r"Le double du gabarit", r"Le triple du gabarit", r"La moitié d'un angle droit", r"Un angle droit et le gabarit réunis"],
        "droite": [r"$60^\circ$", r"$90^\circ$", r"$45^\circ$", r"$120^\circ$"],
        "explication": r"""1. **Reporter le gabarit au même sommet** : double, $30 + 30 = 60^\circ$ ; triple, $30 + 30 + 30 = 90^\circ$, un angle droit (figure).
2. **Partager l'angle droit** : $90 \div 2 = 45^\circ$.
3. **Réunir** : $90 + 30 = 120^\circ$, un angle obtus.

::: resultat
Double : $60^\circ$. Triple : $90^\circ$. Moitié d'un droit : $45^\circ$. Droit et gabarit réunis : $120^\circ$.
:::

::: attention Erreur fréquente
Reporter le gabarit avec des sommets différents : pour additionner des angles, tous les reports partagent le même sommet, sans trou ni chevauchement.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Reproduire au calque, dans l'ordre",
        "partie": _P[2],
        "enonce": r"On veut reproduire un angle modèle sur une demi-droite $[Ox)$ avec un calque. Remettre les étapes dans l'ordre.",
        "etapes": [r"Décalquer l'angle modèle.",
                   r"Poser le sommet du calque sur le point $O.$",
                   r"Placer un côté du calque le long de $[Ox).$",
                   r"Marquer un point $P$ sur l'autre côté, puis retirer le calque.",
                   r"Tracer $[OP)$ et contrôler en reposant le calque."],
        "explication": r"""1. **Fabriquer le gabarit** : on décalque l'angle modèle (figure).
2. **Le placer** : sommet du calque sur $O$, un côté le long de $[Ox)$ ; on marque un point $P$ sur l'autre côté.
3. **Tracer et contrôler** : on retire le calque, on trace $[OP)$, puis on repose le calque pour vérifier.

::: resultat
Décalquer, poser le sommet sur $O$, aligner un côté sur $[Ox)$, marquer $P$, tracer $[OP)$ et contrôler.
:::

::: attention Erreur fréquente
Poser le calque sans mettre son sommet sur $O$ : l'angle tracé n'aurait plus le bon sommet ; c'est toujours sommet sur sommet.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La moitié d'un angle obtus",
        "partie": _P[4],
        "enonce": r"On plie un angle de $150^\circ$ pour faire coïncider ses deux côtés, sommet sur sommet. Chacune des deux moitiés est un angle aigu.",
        "reponse": True,
        "explication": r"""1. **Le pli partage l'angle en deux angles égaux** : $150 \div 2 = 75^\circ$ (figure).
2. **Comparer à un angle droit** : $75 < 90$ : chaque moitié est plus petite qu'un droit.
3. **Conclure** : chaque moitié est un angle aigu.

::: resultat
Vrai : chaque moitié mesure $75^\circ$, c'est un angle aigu.
:::

::: attention Erreur fréquente
Croire que la moitié d'un angle obtus reste obtuse : un angle obtus est plus petit qu'un angle plat, donc sa moitié est plus petite qu'un droit.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un droit et deux reports",
        "partie": _P[3],
        "enonce": r"On trace un angle droit, puis on reporte deux fois un gabarit de $20^\circ$ à la suite, au même sommet, sans trou ni chevauchement. Quelle est la mesure de l'angle obtenu, en degrés ?",
        "nature": "nombre",
        "reponses": ["130"],
        "acceptees": ["130"],
        "refusees": ["110", "40"],
        "placeholder": "mesure en degrés",
        "explication": r"""1. **L'angle droit** : il mesure $90^\circ$ (figure).
2. **Les deux reports** : $20 + 20 = 40^\circ$, ajoutés au même sommet : $90 + 40 = 130^\circ$.
3. **Contrôler** : $130 > 90$ : l'angle obtenu est obtus, plus grand qu'un droit, comme sur la figure.

::: resultat
L'angle obtenu mesure $130^\circ$.
:::

::: attention Erreur fréquente
Ne compter qu'un seul report (on trouverait $110^\circ$) : le gabarit est reporté deux fois.
:::""",
        "figure_corrige": "f5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nommer et classer des angles",
        "intro": "Nommer un angle avec son sommet au milieu, puis classer et ranger des angles aigus, droits ou obtus avec l'équerre comme repère.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
    {
        "titre": "Comparer, reproduire, additionner, partager",
        "intro": "Comparer et reproduire au calque, reporter un gabarit au même sommet, puis partager un angle par pliage.",
        "duree": 7,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
]}
