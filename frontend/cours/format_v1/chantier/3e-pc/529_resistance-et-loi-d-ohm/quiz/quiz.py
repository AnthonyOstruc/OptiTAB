# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Résistance et loi d'Ohm » (physique-chimie 3e, notion 529).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les cinq sections du cours ; quiz _P[0:2] (la résistance, son effet dans
un circuit), _P[2:3] (la loi d'Ohm), _P[3:5] (effet Joule, capteurs).
Données différentes du cours (47 Ω, 2,2 kΩ, 470 Ω, 0,30 / 0,18 A, 100 Ω, 220 Ω, 26,5 Ω, couveuse, éclairage
automatique…), des exercices et de la fiche : 6,8 kΩ ; 0,82 kΩ / 1 500 Ω / 680 Ω / 1,1 kΩ ; ventilateur 0,42 →
0,27 A ; 68 Ω et 25 mA ; 150 Ω et 6,3 V ; quatre calculs (120 Ω, 550 Ω, 14 mA, 2,5 kΩ) ; caractéristiques à
125 Ω ; photorésistance de 15 kΩ sous 4,5 V ; thermistance de réfrigérateur sous 3,3 V.
Épreuve : le gilet chauffant de Yanis (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_529", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 529,
    "titre": "Résistance et loi d’Ohm",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : la résistance et son effet dans un circuit
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’unité de résistance",
        "partie": _P[0],
        "enonce": r"Quelle est l’unité de la résistance électrique ?",
        "choix": [
            r"L’ohm ($\Omega$).",
            r"Le volt (V).",
            r"L’ampère (A).",
            r"Le joule (J).",
        ],
        "bonne": 0,
        "explication": r"""1. **La grandeur** : la résistance, notée $R$, mesure l’opposition d’un dipôle au passage du courant (figure).
2. **Son unité** : l’ohm, de symbole $\Omega$, la lettre grecque oméga.
3. **Les multiples** : $1$ k$\Omega$ $= 1\,000$ $\Omega$ et $1$ M$\Omega$ $= 1\,000\,000$ $\Omega$.

::: resultat
La résistance s’exprime en ohms ($\Omega$).
:::

::: attention Erreur fréquente
Confondre les unités des grandeurs électriques : la tension en volts (V), l’intensité en ampères (A), la résistance en ohms ($\Omega$).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La résistance de protection",
        "partie": _P[1],
        "enonce": r"Affirmation : « Une résistance placée en série avec une DEL limite l’intensité du courant qui traverse la DEL. »",
        "reponse": True,
        "explication": r"""1. **Le montage** : la résistance et la DEL sont en série, dans la même boucle (figure).
2. **L’effet de la résistance** : en série, une résistance fait diminuer l’intensité dans toute la boucle.
3. **Conclure** : l’intensité dans la DEL reste assez faible pour qu’elle ne grille pas ; l’affirmation est vraie.

::: resultat
Vrai : c’est le rôle de la résistance de protection.
:::

::: attention Erreur fréquente
Croire que la résistance ne protège la DEL que si elle est placée avant elle : en série, l’intensité est la même partout, la place de la résistance dans la boucle ne change rien.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des kiloohms aux ohms",
        "partie": _P[0],
        "enonce": r"Convertir $6{,}8$ k$\Omega$ en ohms.",
        "nature": "nombre",
        "reponses": ["6800"],
        "acceptees": ["6800", "6 800"],
        "refusees": ["6,8", "0,0068", "68", "680"],
        "placeholder": "résistance en Ω",
        "explication": r"""1. **La conversion** : $1$ k$\Omega$ $= 1\,000$ $\Omega$ (figure).
2. **Multiplier** : passer des kiloohms aux ohms, c’est multiplier par $1\,000$.
3. **Calculer** : $6{,}8 \times 1\,000 = 6\,800$ $\Omega$.

::: resultat
$6{,}8$ k$\Omega$ $= 6\,800$ $\Omega$.
:::

::: attention Erreur fréquente
Diviser par $1\,000$ au lieu de multiplier ($0{,}0068$) : l’ohm est une unité plus petite que le kiloohm, le nombre d’ohms est donc plus grand.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des résistances",
        "partie": _P[0],
        "enonce": r"Ranger ces résistances de la plus petite à la plus grande : $0{,}82$ k$\Omega$ ; $1\,500$ $\Omega$ ; $680$ $\Omega$ ; $1{,}1$ k$\Omega$.",
        "etapes": [r"680 Ω", r"0,82 kΩ", r"1,1 kΩ", r"1 500 Ω"],
        "explication": r"""1. **Une seule unité** : tout convertir en ohms, avec $1$ k$\Omega$ $= 1\,000$ $\Omega$ (figure).
2. **Convertir** : $0{,}82$ k$\Omega$ $= 820$ $\Omega$ et $1{,}1$ k$\Omega$ $= 1\,100$ $\Omega$.
3. **Ranger** : $680 < 820 < 1\,100 < 1\,500$.

::: resultat
$680$ $\Omega$, $0{,}82$ k$\Omega$, $1{,}1$ k$\Omega$, $1\,500$ $\Omega$.
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder l’unité : $1{,}1$ k$\Omega$ semble plus petit que $680$ $\Omega$, mais il vaut $1\,100$ $\Omega$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ralentir un ventilateur",
        "partie": _P[1],
        "enonce": r"Le petit ventilateur de Chloé, branché seul sur une pile, est traversé par un courant de $0{,}42$ A. Elle ajoute une résistance $R$ en série (figure) : l’ampèremètre indique alors $0{,}27$ A. Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Le moteur du ventilateur tourne moins vite qu’avant.",
            r"La résistance « consomme » $0{,}15$ A du courant.",
            r"Un ampèremètre placé entre la résistance et le moteur indiquerait aussi $0{,}27$ A.",
            r"Avec une résistance plus grande, l’intensité serait inférieure à $0{,}27$ A.",
            r"Placer la résistance de l’autre côté du moteur changerait l’intensité.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **L’effet de la résistance** : en série, elle fait diminuer l’intensité dans toute la boucle, de $0{,}42$ A à $0{,}27$ A ; le moteur tourne moins vite (figure).
2. **La même intensité partout** : dans une boucle en série, un ampèremètre placé entre $R$ et le moteur indiquerait aussi $0{,}27$ A ; placer $R$ de l’autre côté du moteur ne change rien.
3. **Une résistance plus grande** : l’intensité diminue d’autant plus que la résistance est grande ; elle serait inférieure à $0{,}27$ A. La résistance ne « consomme » pas $0{,}42 - 0{,}27 = 0{,}15$ A : elle réduit l’intensité dans toute la boucle.

::: resultat
Vraies : le moteur tourne moins vite ; un ampèremètre placé entre la résistance et le moteur indiquerait aussi $0{,}27$ A ; avec une résistance plus grande, l’intensité serait inférieure à $0{,}27$ A.
:::

::: attention Erreur fréquente
Croire que la résistance « mange » une partie du courant : l’intensité est la même avant et après elle ; c’est dans toute la boucle qu’elle diminue.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : la loi d'Ohm
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La loi d’Ohm",
        "partie": _P[2],
        "enonce": r"Quelle relation traduit la loi d’Ohm pour un conducteur ohmique ?",
        "choix": [
            r"$U = R \times I$",
            r"$U = R + I$",
            r"$U = \dfrac{R}{I}$",
            r"$U = \dfrac{I}{R}$",
        ],
        "bonne": 0,
        "explication": r"""1. **La caractéristique** : pour une résistance, la tension $U$ est proportionnelle à l’intensité $I$ ; le coefficient de proportionnalité est $R$ (figure).
2. **La loi d’Ohm** : $U = R \times I$, avec $U$ en volts, $R$ en ohms et $I$ en ampères.
3. **Les autres écritures** : on en déduit $I = U \div R$ et $R = U \div I$.

::: resultat
$U = R \times I$.
:::

::: attention Erreur fréquente
Écrire $U = R + I$ : on n’additionne pas des grandeurs d’unités différentes ; la tension est le produit de la résistance par l’intensité.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une tension calculée",
        "partie": _P[2],
        "enonce": r"Affirmation : « Une résistance de $68$ $\Omega$ parcourue par un courant de $25$ mA a une tension de $1\,700$ V à ses bornes. »",
        "reponse": False,
        "explication": r"""1. **La loi d’Ohm** : $U = R \times I$, avec $I$ en ampères (figure).
2. **Convertir** : $25$ mA $= 0{,}025$ A.
3. **Calculer** : $U = 68 \times 0{,}025 = 1{,}7$ V, et non $1\,700$ V ; l’affirmation est fausse.

::: resultat
Faux : la tension vaut $1{,}7$ V.
:::

::: attention Erreur fréquente
Garder l’intensité en milliampères ($68 \times 25 = 1\,700$) : le résultat est $1\,000$ fois trop grand ; une résistance de montage n’a jamais $1\,700$ V à ses bornes.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une intensité",
        "partie": _P[2],
        "enonce": r"Une résistance de $150$ $\Omega$ a une tension de $6{,}3$ V à ses bornes. Calculer l’intensité du courant qui la traverse, en mA.",
        "nature": "nombre",
        "reponses": ["42"],
        "acceptees": ["42"],
        "refusees": ["0,042", "945", "23,8"],
        "placeholder": "intensité en mA",
        "explication": r"""1. **Isoler $I$** : de $U = R \times I$, on tire $I = \dfrac{U}{R}$ (figure).
2. **Calculer en ampères** : $I = 6{,}3 \div 150 = 0{,}042$ A.
3. **Convertir** : $0{,}042$ A $= 0{,}042 \times 1\,000 = 42$ mA.

::: resultat
L’intensité vaut $42$ mA.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser ($150 \times 6{,}3 = 945$) : pour trouver l’intensité, on divise la tension par la résistance.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre calculs avec la loi d’Ohm",
        "partie": _P[2],
        "enonce": r"Pour chaque résistance, associer les données à la grandeur que l’on calcule avec la loi d’Ohm.",
        "gauche": [
            r"$R = 120$ $\Omega$ et $I = 0{,}065$ A",
            r"$U = 9{,}9$ V et $R = 550$ $\Omega$",
            r"$U = 4{,}2$ V et $I = 14$ mA",
            r"$R = 2{,}5$ k$\Omega$ et $I = 4$ mA",
        ],
        "droite": [r"$U = 7{,}8$ V", r"$I = 0{,}018$ A", r"$R = 300$ $\Omega$", r"$U = 10$ V"],
        "explication": r"""1. **Choisir la formule** : $U = R \times I$, $I = U \div R$ ou $R = U \div I$, selon la grandeur cherchée (figure).
2. **Convertir** : $14$ mA $= 0{,}014$ A ; $2{,}5$ k$\Omega$ $= 2\,500$ $\Omega$ et $4$ mA $= 0{,}004$ A.
3. **Calculer** : $120 \times 0{,}065 = 7{,}8$ V ; $9{,}9 \div 550 = 0{,}018$ A ; $4{,}2 \div 0{,}014 = 300$ $\Omega$ ; $2\,500 \times 0{,}004 = 10$ V.

::: resultat
$7{,}8$ V ; $0{,}018$ A ; $300$ $\Omega$ ; $10$ V, dans l’ordre des résistances.
:::

::: attention Erreur fréquente
Diviser $4{,}2$ par $14$ sans convertir les milliampères : on trouve $0{,}3$ $\Omega$ au lieu de $300$ $\Omega$ ; dans la loi d’Ohm, l’intensité s’écrit en ampères.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux caractéristiques",
        "partie": _P[2],
        "enonce": r"On a tracé la caractéristique de deux dipôles (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le dipôle 2 obéit à la loi d’Ohm.",
            r"Le dipôle 1 est un conducteur ohmique.",
            r"Pour le dipôle 1, une tension de $2{,}5$ V correspond à une intensité de $0{,}2$ A.",
            r"Pour le dipôle 1, on lit $U = 5$ V pour $I = 0{,}04$ A ; sa résistance vaut donc $125$ $\Omega$.",
            r"Une résistance plus grande que celle du dipôle 1 aurait une caractéristique plus pentue.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Reconnaître un conducteur ohmique** : la caractéristique du dipôle 1 est une droite qui passe par l’origine, il obéit à la loi d’Ohm ; celle du dipôle 2 est une courbe, ce n’est pas un conducteur ohmique (figure).
2. **Lire et calculer** : pour $I = 0{,}04$ A, on lit $U = 5$ V ; $R = U \div I = 5 \div 0{,}04 = 125$ $\Omega$. Pour $U = 2{,}5$ V, $I = 2{,}5 \div 125 = 0{,}02$ A, et non $0{,}2$ A.
3. **La pente** : pour une même intensité, une résistance plus grande a une tension plus grande à ses bornes ($U = R \times I$) ; sa droite est plus pentue.

::: resultat
Vraies : le dipôle 1 est un conducteur ohmique ; on lit $U = 5$ V pour $I = 0{,}04$ A, donc $R = 125$ $\Omega$ ; une résistance plus grande aurait une caractéristique plus pentue.
:::

::: attention Erreur fréquente
Appliquer la loi d’Ohm à n’importe quel dipôle : elle ne vaut que si la caractéristique est une droite passant par l’origine, ce qui n’est pas le cas du dipôle 2.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : effet Joule et capteurs
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’effet Joule",
        "partie": _P[3],
        "enonce": r"Une résistance est traversée par un courant. En quelle forme d’énergie convertit-elle l’énergie électrique qu’elle reçoit ?",
        "choix": [
            r"En énergie thermique.",
            r"En énergie lumineuse.",
            r"En énergie chimique.",
            r"En énergie cinétique.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’effet Joule** : tout conducteur traversé par un courant s’échauffe (figure).
2. **La conversion** : la résistance reçoit de l’énergie électrique et la cède sous forme d’énergie thermique.
3. **Des exemples** : c’est ce qui chauffe un radiateur, un grille-pain ou une bouilloire.

::: resultat
L’énergie électrique est convertie en énergie thermique : c’est l’effet Joule.
:::

::: attention Erreur fréquente
Penser que le courant est « usé » dans la résistance : l’intensité est la même à l’entrée et à la sortie ; c’est l’énergie électrique qui est convertie.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Un effet utile ou gênant",
        "partie": _P[3],
        "enonce": r"Dans lequel de ces appareils l’effet Joule est-il une perte d’énergie, et non l’effet recherché ?",
        "choix": [
            r"Le chargeur de téléphone.",
            r"Le grille-pain.",
            r"La bouilloire.",
            r"Le radiateur électrique.",
        ],
        "bonne": 0,
        "explication": r"""1. **Effet recherché** : le grille-pain, la bouilloire et le radiateur sont faits pour chauffer ; leur résistance convertit l’énergie électrique en énergie thermique (figure).
2. **Effet gênant** : un chargeur doit transférer l’énergie électrique à la batterie du téléphone ; quand il chauffe, cette énergie thermique est perdue.
3. **Conclure** : dans le chargeur, l’effet Joule est une perte d’énergie.

::: resultat
Le chargeur de téléphone.
:::

::: attention Erreur fréquente
Croire que seuls les appareils de chauffage chauffent : un chargeur, un câble ou un ordinateur chauffent aussi, et cette énergie est perdue.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une thermistance qui se réchauffe",
        "partie": _P[4],
        "enonce": r"Affirmation : « Une thermistance, dont la résistance diminue quand la température augmente, est alimentée sous une tension fixe. Quand elle se réchauffe, l’intensité du courant qui la traverse augmente. »",
        "reponse": True,
        "explication": r"""1. **La thermistance** : quand la température monte, sa résistance $R$ diminue (figure).
2. **La loi d’Ohm** : sous une tension $U$ fixe, $I = U \div R$.
3. **Conclure** : on divise la même tension par une résistance plus petite, l’intensité augmente ; l’affirmation est vraie.

::: resultat
Vrai : la résistance diminue, l’intensité augmente.
:::

::: attention Erreur fréquente
Croire que l’intensité varie dans le même sens que la résistance : sous une tension fixe, elle varie en sens contraire.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une photorésistance le soir",
        "partie": _P[4],
        "enonce": r"Le soir, une photorésistance a une résistance de $15$ k$\Omega$. Elle est alimentée sous une tension de $4{,}5$ V. Calculer l’intensité du courant qui la traverse, en mA.",
        "nature": "nombre",
        "reponses": ["0,3"],
        "acceptees": ["0,3"],
        "refusees": ["300", "0,0003", "67500"],
        "placeholder": "intensité en mA",
        "explication": r"""1. **Convertir** : $15$ k$\Omega$ $= 15\,000$ $\Omega$ (figure).
2. **La loi d’Ohm** : $I = \dfrac{U}{R} = 4{,}5 \div 15\,000 = 0{,}0003$ A.
3. **En milliampères** : $0{,}0003 \times 1\,000 = 0{,}3$ mA.

::: resultat
L’intensité vaut $0{,}3$ mA.
:::

::: attention Erreur fréquente
Donner $0{,}0003$ sans convertir en milliampères, ou multiplier ($4{,}5 \times 15\,000$) : on divise la tension par la résistance en ohms, puis on convertit les ampères en milliampères.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Surveiller un réfrigérateur",
        "partie": _P[4],
        "enonce": r"Dans un réfrigérateur, une thermistance est alimentée sous $3{,}3$ V. Le tableau donne sa résistance selon la température (figure) ; la température doit rester inférieure ou égale à $4$ °C. Cocher les affirmations justes.",
        "figure": "c5_enonce",
        "choix": [
            r"Quand la température monte, la résistance de la thermistance diminue.",
            r"À $4$ °C, l’intensité vaut environ $0{,}12$ mA.",
            r"La résistance est plus petite à $0$ °C qu’à $12$ °C.",
            r"À $4$ °C, l’intensité vaut $3{,}3 \div 27{,}3 \approx 0{,}12$ A.",
            r"Une intensité d’environ $0{,}15$ mA signale une température de $8$ °C : le réfrigérateur est trop chaud.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Lire le tableau** : de $0$ °C à $12$ °C, la résistance passe de $33{,}6$ k$\Omega$ à $18{,}3$ k$\Omega$ ; elle diminue quand la température monte (figure).
2. **Calculer à $4$ °C** : $27{,}3$ k$\Omega$ $= 27\,300$ $\Omega$ ; $I = 3{,}3 \div 27\,300 \approx 0{,}000\,12$ A, soit $0{,}12$ mA, et non $0{,}12$ A.
3. **Exploiter le capteur** : à $8$ °C, $I = 3{,}3 \div 22\,300 \approx 0{,}15$ mA ; cette intensité plus grande signale une température au-dessus de $4$ °C : le réfrigérateur est trop chaud.

::: resultat
Vraies : quand la température monte, la résistance diminue ; à $4$ °C, l’intensité vaut environ $0{,}12$ mA ; une intensité d’environ $0{,}15$ mA signale $8$ °C, le réfrigérateur est trop chaud.
:::

::: attention Erreur fréquente
Diviser par $27{,}3$ en gardant les kiloohms et écrire le résultat en ampères : l’intensité serait $1\,000$ fois trop grande ; on convertit d’abord les k$\Omega$ en $\Omega$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La résistance et son effet dans un circuit",
        "intro": "Unité et conversions, comparer des résistances, résistance de protection, effet d’une résistance en série.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La loi d’Ohm",
        "intro": "Écrire la loi d’Ohm, convertir les milliampères, calculer une tension, une intensité ou une résistance, lire une caractéristique.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "L’effet Joule et les capteurs",
        "intro": "Conversion d’énergie par effet Joule, effet utile ou perte, thermistance et photorésistance, exploiter un capteur.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
