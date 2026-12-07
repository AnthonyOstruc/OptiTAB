# -*- coding: utf-8 -*-
r"""Quiz du chapitre « La résistance électrique et la loi d'Ohm » (PC 4e, notion 545).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (symboles normalisés du cours ; ampèremètre en série, voltmètre en dérivation ; ohmmètre
sur un dipôle retiré du circuit ; DEL dans le sens passant sauf b2, volontairement dans le sens bloquant ; données en
bleu ou en noir dans les énoncés, réponses en vert).
Parties = les six sections de contenu du cours ; la section VII « Les erreurs à éviter » récapitule les pièges des
parties I à VI : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (rôle, ohmmètre), _P[2:4] (DEL, caractéristique), _P[4:6] (loi d'Ohm, vie courante).
Données différentes du cours (0,30 → 0,12 A, 4,7 kΩ, 0,220 kΩ, 100 Ω, 220 Ω et 20 mA, 150 Ω et 6,0 V, 9,0 V et
0,045 A, lampe 3,0 V ; 0,20 A) et des exercices (0,30 → 0,18 A, 0,470 kΩ, 220 Ω, 6,00 V et 50 mA, 150 Ω, DEL 2,0 V,
radiateur 46 Ω, corps humain 2 000 et 50 000 Ω) : 0,25 → 0,10 A, 0,16 A, 6,8 kΩ, 3,3 kΩ, 16 mA → 4,0 V, mesures
d'une lampe (50, 100, 150 mA), 330 Ω et 30 mA, 8,1 V et 27 mA, fer à repasser 25 Ω, corps 1 000 et 23 000 Ω,
batterie de 12 V, veilleuse de Malo (360 Ω, 1,8 V, 3,0 V et 15 mA, lampe 6,0 V ; 0,30 A).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_545", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 545,
    "titre": "La résistance électrique et la loi d'Ohm",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : rôle d'une résistance, ohm et ohmmètre
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ajouter une résistance",
        "partie": _P[0],
        "enonce": r"Dans le circuit A, une pile alimente une lampe : l’ampèremètre indique $0{,}25$ A. Dans le circuit B, avec la même pile et la même lampe, on a ajouté une résistance en série (figure). Quelle valeur peut indiquer l’ampèremètre du circuit B ?",
        "figure": "a1_enonce",
        "choix": [
            r"$0{,}10$ A",
            r"$0{,}25$ A",
            r"$0{,}40$ A",
            r"$0$ A",
        ],
        "bonne": 0,
        "explication": r"""1. **Le rôle de la résistance** : elle s’oppose au passage du courant ; ajoutée en série, elle diminue l’intensité (figure).
2. **Les valeurs à écarter** : $0{,}25$ A (aucun changement) et $0{,}40$ A (intensité plus grande) contredisent ce rôle ; $0$ A signifierait un circuit ouvert, or une résistance laisse passer le courant.
3. **La conclusion** : seule $0{,}10$ A, plus petite que $0{,}25$ A mais non nulle, convient ; la lampe brille moins.

::: resultat
$0{,}10$ A : l’intensité diminue et la lampe brille moins.
:::

::: attention Erreur fréquente
Croire que la résistance ajoute du courant, ou au contraire qu’elle le coupe : elle le freine seulement.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La place de la résistance",
        "partie": _P[0],
        "enonce": r"Dans un circuit en série formé d’une pile, d’une lampe et d’une résistance, placer la résistance après la lampe plutôt qu’avant fait briller la lampe davantage.",
        "reponse": False,
        "explication": r"""1. **Le circuit en série** : il n’y a qu’une boucle ; l’intensité y est la même en tout point (figure).
2. **Les deux montages** : avant ou après la lampe, la résistance freine le même courant ; l’ampèremètre indique $0{,}16$ A dans les deux cas.
3. **La conclusion** : la lampe brille de la même façon ; l’affirmation est fausse.

::: resultat
Faux : la place de la résistance dans un circuit en série ne compte pas.
:::

::: attention Erreur fréquente
Imaginer que le courant « s’use » le long du circuit et que la lampe placée en premier est mieux servie : l’intensité est la même partout en série.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des kiloohms aux ohms",
        "partie": _P[1],
        "enonce": r"Une résistance du commerce porte l’indication $6{,}8$ k$\Omega$ (figure). Quelle est sa valeur en ohms ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["6800"],
        "placeholder": "valeur en Ω",
        "acceptees": ["6800", "6 800"],
        "refusees": ["68", "680", "68000", "0,0068"],
        "explication": r"""1. **Le préfixe** : « k » signifie kilo : $1$ k$\Omega = 1~000~\Omega$ (figure).
2. **Le calcul** : $6{,}8 \times 1~000 = 6~800$.
3. **La conclusion** : $R = 6~800~\Omega$ ; comme pour passer des kilomètres aux mètres, on multiplie par $1~000$.

::: resultat
$R = 6~800~\Omega$
:::

::: attention Erreur fréquente
Décaler la virgule d’un ou deux rangs seulement ($68$ ou $680~\Omega$) : il y a mille ohms dans un kiloohm, donc trois rangs.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Mesurer une résistance",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre les étapes de la mesure d’une résistance avec un ohmmètre.",
        "etapes": [
            r"Ouvrir le circuit et retirer la résistance.",
            r"Placer le sélecteur du multimètre dans la zone $\Omega$ et choisir un calibre.",
            r"Relier les deux pattes de la résistance aux bornes COM et V$\Omega$.",
            r"Lire la valeur affichée, dans l’unité du calibre.",
        ],
        "explication": r"""1. **D’abord hors du circuit** : on ne mesure jamais une résistance dans un circuit alimenté ; on la retire (figure).
2. **Le réglage puis le branchement** : on règle le multimètre en ohmmètre (zone $\Omega$, calibre), puis on relie la résistance aux bornes COM et V$\Omega$, dans n’importe quel sens.
3. **La lecture** : on lit la valeur dans l’unité du calibre ; sur un calibre en kiloohms, la valeur est en kiloohms.

::: resultat
Retirer la résistance → zone $\Omega$ et calibre → bornes COM et V$\Omega$ → lecture.
:::

::: attention Erreur fréquente
Mesurer la résistance sans la sortir du circuit alimenté : la mesure est fausse et l’ohmmètre peut être abîmé.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un « 1 » sur l’écran",
        "partie": _P[1],
        "enonce": r"Pour mesurer une résistance, un élève règle l’ohmmètre sur le calibre $2$ k$\Omega$. L’écran n’affiche qu’un « 1 » à gauche (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Ce « 1 » à gauche signale que la valeur dépasse le calibre choisi.",
            r"La résistance vaut $1~\Omega$.",
            r"L’élève doit choisir un calibre plus grand, par exemple $20$ k$\Omega$.",
            r"Pour la mesure, la résistance peut rester dans le circuit alimenté.",
            r"Échanger les fils reliés aux bornes COM et V$\Omega$ ne change pas la valeur mesurée.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le « 1 » à gauche** : il signifie que la valeur dépasse le calibre ; la résistance est plus grande que $2$ k$\Omega$ (figure).
2. **La bonne démarche** : on passe sur un calibre plus grand ; sur le calibre $20$ k$\Omega$, l’écran affiche alors $3{,}30$, soit $3{,}30$ k$\Omega = 3~300~\Omega$.
3. **Les règles de l’ohmmètre** : la résistance se mesure hors du circuit alimenté, et le sens de branchement n’a pas d’importance.

::: resultat
Vraies : la valeur dépasse le calibre ; il faut un calibre plus grand ; le sens des fils ne compte pas.
:::

::: attention Erreur fréquente
Lire « $1~\Omega$ » : ce « 1 » isolé à gauche n’est pas une mesure, c’est le signal d’un calibre trop petit.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : DEL, caractéristique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La résistance de protection",
        "partie": _P[2],
        "enonce": r"Pourquoi branche-t-on toujours une résistance de protection en série avec une diode électroluminescente (DEL) ?",
        "choix": [
            r"Pour limiter l’intensité du courant qui traverse la DEL.",
            r"Pour augmenter la tension aux bornes de la DEL.",
            r"Pour que le courant puisse traverser la DEL dans les deux sens.",
            r"Pour que la DEL brille plus fort.",
        ],
        "bonne": 0,
        "explication": r"""1. **La DEL** : c’est un composant fragile ; traversée par un courant trop intense, elle est détruite (figure).
2. **La résistance en série** : elle s’oppose au courant et limite l’intensité à une valeur que la DEL supporte.
3. **La conclusion** : la DEL brille sans être détruite ; la résistance peut être placée avant ou après elle.

::: resultat
Pour limiter l’intensité du courant qui traverse la DEL.
:::

::: attention Erreur fréquente
Croire que la résistance permet au courant de passer dans les deux sens : une DEL ne conduit que dans son sens passant, avec ou sans résistance.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le sens de la DEL",
        "partie": _P[2],
        "enonce": r"Une DEL est branchée en série avec une résistance sur une pile de $6{,}0$ V (figure). La DEL brille.",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Le sens passant** : le triangle du symbole de la DEL doit pointer dans le sens du courant, qui va de la borne $+$ vers la borne $-$ (figure).
2. **Le circuit** : le courant sort par la borne $+$, en haut, et devrait descendre dans la DEL ; or son triangle pointe vers le haut : elle est branchée dans le sens bloquant.
3. **La conclusion** : dans le sens bloquant, aucun courant ne circule ; la DEL reste éteinte : l’affirmation est fausse.

::: resultat
Faux : la DEL est dans le sens bloquant, elle ne brille pas.
:::

::: attention Erreur fréquente
Croire que la résistance suffit pour que la DEL s’allume : il faut aussi la brancher dans le sens passant.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une intensité trois fois plus grande",
        "partie": _P[3],
        "enonce": r"Pour une résistance, une intensité de $16$ mA donne une tension de $4{,}0$ V (figure). Quelle tension, en volts, mesure-t-on à ses bornes pour une intensité de $48$ mA ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["12"],
        "placeholder": "tension en V",
        "acceptees": ["12", "12,0"],
        "refusees": ["4", "52", "1,33", "192"],
        "explication": r"""1. **La caractéristique** : pour une résistance, la tension $U$ est proportionnelle à l’intensité $I$ (figure).
2. **Le coefficient** : $48 \div 16 = 3$ : l’intensité est multipliée par $3$.
3. **Le calcul** : la tension est aussi multipliée par $3$ : $U = 4{,}0 \times 3 = 12$ V.

::: resultat
$U = 12$ V
:::

::: attention Erreur fréquente
Ajouter au lieu de multiplier ($4{,}0 + 48$) : dans une situation de proportionnalité, on multiplie les deux grandeurs par le même nombre.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire une caractéristique",
        "partie": _P[3],
        "enonce": r"Pour la caractéristique d’une résistance, associer chaque élément à ce qu’il représente.",
        "gauche": [
            r"L’axe horizontal (abscisses)",
            r"L’axe vertical (ordonnées)",
            r"La forme de la caractéristique",
            r"Le coefficient de proportionnalité",
        ],
        "droite": [
            r"L’intensité $I$ du courant",
            r"La tension $U$ aux bornes de la résistance",
            r"Une droite qui passe par l’origine",
            r"La résistance $R$",
        ],
        "explication": r"""1. **Les axes** : on place l’intensité $I$ en abscisse et la tension $U$ en ordonnée (figure).
2. **La forme** : les points sont alignés sur une droite qui passe par l’origine : $U$ est proportionnelle à $I$.
3. **Le coefficient** : il vaut $U \div I$, avec $I$ en ampères ; c’est la résistance $R$ du dipôle.

::: resultat
Abscisses → $I$ ; ordonnées → $U$ ; forme → droite passant par l’origine ; coefficient → $R$.
:::

::: attention Erreur fréquente
Dire seulement « c’est une droite » : si elle ne passait pas par l’origine, il n’y aurait pas proportionnalité.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un dipôle mystère",
        "partie": _P[3],
        "enonce": r"Un élève relève la tension $U$ aux bornes d’un dipôle et l’intensité $I$ du courant qui le traverse (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"La tension n’est pas proportionnelle à l’intensité.",
            r"La caractéristique de ce dipôle n’est pas une droite passant par l’origine.",
            r"Ce dipôle est une résistance, qui obéit à la loi d’Ohm.",
            r"Le quotient $U \div I$ est le même pour les trois mesures non nulles.",
            r"Ce dipôle peut être une lampe, dont le filament chauffe.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Les quotients** : avec $I$ en ampères, $U \div I$ vaut $1{,}0 \div 0{,}050 = 20$, puis $3{,}0 \div 0{,}100 = 30$, puis $6{,}0 \div 0{,}150 = 40$ : ils ne sont pas égaux (figure).
2. **La conclusion** : $U$ n’est pas proportionnelle à $I$ ; la caractéristique est une courbe, pas une droite passant par l’origine ; ce dipôle n’est pas une résistance.
3. **Le dipôle** : c’est le comportement d’une lampe, dont le filament chauffe et dont la résistance change.

::: resultat
Vraies : pas de proportionnalité ; pas une droite passant par l’origine ; ce peut être une lampe.
:::

::: attention Erreur fréquente
Conclure « c’est une résistance » parce que $U$ augmente quand $I$ augmente : il faut que $U$ soit proportionnelle à $I$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : loi d'Ohm, résistances au quotidien
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La loi d’Ohm",
        "partie": _P[4],
        "enonce": r"Quelle relation traduit la loi d’Ohm pour une résistance ?",
        "choix": [
            r"$U = R \times I$",
            r"$U = R \div I$",
            r"$I = R \times U$",
            r"$R = U \times I$",
        ],
        "bonne": 0,
        "explication": r"""1. **La loi d’Ohm** : la tension aux bornes d’une résistance est égale au produit de sa résistance par l’intensité qui la traverse : $U = R \times I$ (figure).
2. **Les unités** : $U$ en volts, $R$ en ohms, $I$ en ampères.
3. **Les autres formes** : on en déduit $I = U \div R$ et $R = U \div I$ ; aucune des autres écritures proposées n’est juste.

::: resultat
$U = R \times I$
:::

::: attention Erreur fréquente
Écrire $R = U \times I$ : la résistance est le quotient de la tension par l’intensité, $R = U \div I$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une tension",
        "partie": _P[4],
        "enonce": r"Une résistance de $330~\Omega$ est traversée par un courant de $30$ mA (figure). Quelle est, en volts, la tension à ses bornes ?",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["9,9"],
        "placeholder": "tension en V",
        "acceptees": ["9,9", "9.9", "9,90"],
        "refusees": ["9900", "11", "0,09", "99"],
        "explication": r"""1. **La conversion** : l’intensité doit être en ampères : $30$ mA $= 0{,}030$ A (figure).
2. **La loi d’Ohm** : $U = R \times I = 330 \times 0{,}030$.
3. **Le calcul** : $U = 9{,}9$ V.

::: resultat
$U = 9{,}9$ V
:::

::: attention Erreur fréquente
Garder l’intensité en milliampères : $330 \times 30 = 9~900$ n’est pas la tension en volts.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Calculer une résistance",
        "partie": _P[4],
        "enonce": r"Une résistance soumise à une tension de $8{,}1$ V est traversée par un courant de $27$ mA. Quelle est sa valeur ?",
        "choix": [
            r"$300~\Omega$",
            r"$0{,}3~\Omega$",
            r"$218{,}7~\Omega$",
            r"$0{,}2187~\Omega$",
        ],
        "bonne": 0,
        "explication": r"""1. **La conversion** : $27$ mA $= 0{,}027$ A (figure).
2. **La loi d’Ohm** : $R = U \div I = 8{,}1 \div 0{,}027$.
3. **Le calcul** : $R = 300~\Omega$ ; contrôle : $300 \times 0{,}027 = 8{,}1$ V.

::: resultat
$R = 300~\Omega$
:::

::: attention Erreur fréquente
Diviser par $27$ sans convertir ($0{,}3~\Omega$) ou multiplier $U$ par $I$ : on divise la tension par l’intensité exprimée en ampères.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le fer à repasser",
        "partie": _P[5],
        "enonce": r"Un fer à repasser contient une résistance chauffante de $25~\Omega$, branchée sur une prise de $230$ V. Elle est traversée par un courant de $9{,}2$ A.",
        "reponse": True,
        "explication": r"""1. **La loi d’Ohm** : la résistance chauffante obéit à $U = R \times I$, donc $I = U \div R$ (figure).
2. **Le calcul** : $I = 230 \div 25 = 9{,}2$ A.
3. **La conclusion** : l’affirmation est vraie ; traversée par ce courant, la résistance chauffe : c’est l’effet Joule qui chauffe la semelle du fer.

::: resultat
Vrai : $I = 9{,}2$ A.
:::

::: attention Erreur fréquente
Calculer $230 \times 25$ : pour trouver l’intensité, on divise la tension par la résistance.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le corps humain",
        "partie": _P[5],
        "enonce": r"Le corps humain se comporte à peu près comme une résistance : environ $23~000~\Omega$ avec la peau sèche et $1~000~\Omega$ avec la peau mouillée. Un courant de plus de $30$ mA peut être très dangereux (figure). Cocher toutes les affirmations justes.",
        "figure": "c5_enonce",
        "choix": [
            r"Peau mouillée, au contact de $230$ V, le corps serait traversé par $230$ mA.",
            r"Peau sèche, au contact de $230$ V, le corps serait traversé par $10$ mA.",
            r"Mouiller la peau augmente la résistance du corps.",
            r"Peau mouillée, au contact d’une batterie de $12$ V, le corps serait traversé par $12$ mA.",
            r"Une intensité de $230$ mA reste en dessous du seuil de danger.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La loi d’Ohm** : $I = U \div R$ ; peau mouillée : $230 \div 1~000 = 0{,}230$ A $= 230$ mA ; peau sèche : $230 \div 23~000 = 0{,}010$ A $= 10$ mA (figure).
2. **La batterie** : $12 \div 1~000 = 0{,}012$ A $= 12$ mA.
3. **Le danger** : mouillée, la peau a une résistance bien plus petite, d’où un courant bien plus intense ; $230$ mA dépasse très largement le seuil de $30$ mA.

::: resultat
Vraies : $230$ mA peau mouillée ; $10$ mA peau sèche ; $12$ mA avec la batterie.
:::

::: attention Erreur fréquente
Penser que l’eau protège la peau : mouillée, elle a une résistance plus petite ; on ne touche jamais un appareil électrique avec des mains mouillées.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le rôle d’une résistance, l’ohm et l’ohmmètre",
        "intro": "Une résistance freine le courant, sa place en série, conversions en ohms, mesure à l’ohmmètre et calibre.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Protéger une DEL et la caractéristique",
        "intro": "Résistance de protection, sens passant, proportionnalité entre tension et intensité, lampe ou résistance.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "La loi d’Ohm et les résistances au quotidien",
        "intro": "U = R × I, calculer une tension, une résistance ou une intensité, effet Joule et danger du courant.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
