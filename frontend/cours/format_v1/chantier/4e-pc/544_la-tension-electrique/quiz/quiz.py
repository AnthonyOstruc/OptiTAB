# -*- coding: utf-8 -*-
r"""Quiz du chapitre « La tension électrique » (PC 4e, notion 544).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (symboles normalisés du cours ; voltmètre en dérivation, borne V du côté de la borne +
du générateur, COM du côté de la borne − ; tensions en bleu dans les énoncés, réponses en vert).
Parties = les six sections de contenu du cours ; la section VII « Les erreurs à éviter » récapitule les pièges des
parties I à VI : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (mesure, tensions particulières), _P[2:4] (série, dérivation), _P[4:6] (vie courante, adapter).
Données différentes du cours (pile de 4,5 V et 4,52 V, 6,0 = 3,5 + 2,5 V, 9,0 = 4,0 + 3,0 + 2,0 V, lampes identiques
sur 6 V et 12 V, ventilateur et lampe sur 12 V, lampe marquée 6 V) et des exercices (phares de voiture, guirlande,
trois piles, 4,5 V, 2,7 V, 3,8 V…) : moteur, 750 mV, −3,27 V, générateur de 8 V, jouet USB de 5 V, batterie de
7,2 V, 9 = 5,6 + 3,4 V, 8 V en dérivation, circuit mixte sur 10 V, pile bouton 3 V, trottinette 36 V, caténaire
25 000 V, 850 mV et 0,02 kV, lampe marquée 2,8 V, accus de 1,2 V et lampe de 3,6 V, maison de poupée (9 V, 1,8 V, 6 V).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_544", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 544,
    "titre": "La tension électrique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : mesure, tensions particulières
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Mesurer la tension d’un moteur",
        "partie": _P[0],
        "enonce": r"Avec quel appareil, et branché comment, mesure-t-on la tension aux bornes d’un moteur en fonctionnement ?",
        "choix": [
            r"Un voltmètre, branché en dérivation aux bornes du moteur.",
            r"Un voltmètre, branché en série avec le moteur.",
            r"Un ampèremètre, branché en dérivation aux bornes du moteur.",
            r"Un ampèremètre, branché en série avec le moteur.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’appareil** : une tension se mesure avec un voltmètre, en volts (figure).
2. **Le branchement** : la tension se mesure entre deux points ; le voltmètre est relié aux deux bornes du moteur, en dérivation, sans ouvrir le circuit.
3. **Les bornes** : la borne V est reliée du côté de la borne $+$ du générateur, la borne COM du côté de la borne $-$.

::: resultat
Un voltmètre, branché en dérivation aux bornes du moteur.
:::

::: attention Erreur fréquente
Brancher le voltmètre en série, comme l’ampèremètre : il empêcherait presque le courant de passer, et le moteur s’arrêterait.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des millivolts aux volts",
        "partie": _P[0],
        "enonce": r"Une tension de $750$ mV est égale à $0{,}75$ V.",
        "reponse": True,
        "explication": r"""1. **La relation** : $1$ V $= 1~000$ mV ; pour passer des millivolts aux volts, on divise par $1~000$ (figure).
2. **Le calcul** : $750 \div 1~000 = 0{,}75$.
3. **La conclusion** : $750$ mV $= 0{,}75$ V : l’affirmation est vraie.

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Diviser par $100$ ($7{,}5$ V) : il y a mille millivolts dans un volt, la virgule se décale de trois rangs.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un affichage négatif",
        "partie": _P[0],
        "enonce": r"Un multimètre, réglé en voltmètre sur le calibre $20$ V, est branché aux bornes d’un moteur. Son écran affiche $-3{,}27$ (figure). Quelle est la tension aux bornes du moteur, en volts ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["3,27"],
        "placeholder": "tension en V",
        "acceptees": ["3,27", "3.27"],
        "refusees": ["0", "20", "16,73", "23,27"],
        "explication": r"""1. **Le signe moins** : il indique que les bornes V et COM sont inversées : la borne COM est du côté de la borne $+$ du générateur (figure).
2. **La valeur** : inverser les bornes ne change que le signe de l’affichage, pas la tension elle-même.
3. **La conclusion** : la tension aux bornes du moteur vaut $3{,}27$ V ; en inversant les fils, l’écran afficherait $3{,}27$.

::: resultat
$U = 3{,}27$ V
:::

::: attention Erreur fréquente
Croire que la tension est nulle ou que l’appareil est en panne : un affichage négatif signale seulement des bornes inversées.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’interrupteur ouvert",
        "partie": _P[1],
        "enonce": r"Dans le circuit en série de la figure, alimenté par un générateur de $8$ V, l’interrupteur $K$ est ouvert. Qu’indiquent le voltmètre $V_1$, aux bornes de $K$, et le voltmètre $V_2$, aux bornes de la lampe ?",
        "figure": "a4_enonce",
        "choix": [
            r"$V_1$ : $8$ V et $V_2$ : $0$ V.",
            r"$V_1$ : $0$ V et $V_2$ : $8$ V.",
            r"$V_1$ : $0$ V et $V_2$ : $0$ V.",
            r"$V_1$ : $4$ V et $V_2$ : $4$ V.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le circuit ouvert** : $K$ ouvert, aucun courant ne circule ; la lampe est éteinte (figure).
2. **La lampe** : sans courant, la tension à ses bornes est nulle : $V_2$ indique $0$ V.
3. **L’interrupteur ouvert** : dans un circuit en série, on retrouve à ses bornes la tension du générateur : $V_1$ indique $8$ V.

::: resultat
$V_1$ : $8$ V ; $V_2$ : $0$ V.
:::

::: attention Erreur fréquente
Penser que la tension aux bornes d’un interrupteur ouvert est nulle parce qu’aucun courant ne le traverse : une tension peut exister sans courant.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La lampe grillée du jouet",
        "partie": _P[1],
        "enonce": r"Un jouet lumineux, alimenté en $5$ V par un port USB, comporte trois lampes en série (figure). Elles restent toutes éteintes : l’une d’elles est grillée. Un voltmètre indique $U_1 = 0$ V, $U_2 = 5$ V et $U_3 = 0$ V. Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"La lampe grillée est $L_2$.",
            r"$L_1$ et $L_3$ sont grillées, car la tension à leurs bornes est nulle.",
            r"Aucun courant ne circule dans le circuit.",
            r"La lampe grillée se comporte comme un interrupteur ouvert.",
            r"La tension aux bornes du port USB est devenue nulle.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La lampe grillée** : son filament est coupé, elle ouvre le circuit comme un interrupteur ouvert ; aucun courant ne circule (figure).
2. **Les tensions** : sans courant, la tension est nulle aux bornes des lampes intactes ; aux bornes de la lampe grillée, on retrouve celle du générateur, $5$ V.
3. **La conclusion** : $U_2 = 5$ V désigne $L_2$ ; le port USB garde ses $5$ V, même si aucun courant ne circule.

::: resultat
Vraies : $L_2$ est grillée ; aucun courant ne circule ; elle se comporte comme un interrupteur ouvert.
:::

::: attention Erreur fréquente
Accuser les lampes où l’on mesure $0$ V : en série, c’est aux bornes de la lampe grillée qu’on retrouve la tension du générateur.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : additivité en série, égalité en dérivation
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trois lampes identiques",
        "partie": _P[2],
        "enonce": r"Trois lampes identiques sont branchées en série sur la batterie de $7{,}2$ V d’un jouet radiocommandé. Quelle est la tension aux bornes de chaque lampe ?",
        "choix": [
            r"$2{,}4$ V",
            r"$7{,}2$ V",
            r"$21{,}6$ V",
            r"$3{,}6$ V",
        ],
        "bonne": 0,
        "explication": r"""1. **La loi d’additivité** : en série, $U_G = U_1 + U_2 + U_3 = 7{,}2$ V (figure).
2. **Des lampes identiques** : elles se partagent la tension à parts égales.
3. **Le calcul** : $7{,}2 \div 3 = 2{,}4$ V ; contrôle : $2{,}4 + 2{,}4 + 2{,}4 = 7{,}2$ V.

::: resultat
$2{,}4$ V
:::

::: attention Erreur fréquente
Donner $7{,}2$ V à chaque lampe : en série, les tensions des récepteurs s’ajoutent pour donner celle du générateur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La lampe et le moteur en série",
        "partie": _P[2],
        "enonce": r"Une pile de $9$ V alimente en série une lampe et un moteur. La tension aux bornes de la lampe vaut $5{,}6$ V. Quelle est la tension aux bornes du moteur, en volts ?",
        "nature": "nombre",
        "reponses": ["3,4"],
        "placeholder": "tension en V",
        "acceptees": ["3,4", "3.4", "3,40"],
        "refusees": ["14,6", "9", "5,6", "4,5"],
        "explication": r"""1. **La loi d’additivité** : en série, $U_G = U_L + U_M$ (figure).
2. **Le calcul** : $U_M = U_G - U_L = 9 - 5{,}6 = 3{,}4$ V.
3. **Le contrôle** : $5{,}6 + 3{,}4 = 9$ V, la tension de la pile.

::: resultat
$U_M = 3{,}4$ V
:::

::: attention Erreur fréquente
Additionner $9 + 5{,}6$ ($14{,}6$ V) : c’est la tension du générateur qui est la somme des tensions des récepteurs.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Deux lampes en dérivation",
        "partie": _P[3],
        "enonce": r"Deux lampes identiques sont branchées en dérivation sur un générateur de $8$ V. Chacune a $4$ V à ses bornes.",
        "reponse": False,
        "explication": r"""1. **Le montage** : les deux lampes sont branchées entre les deux mêmes nœuds, reliés au générateur (figure).
2. **La loi d’égalité** : en dérivation, $U_G = U_1 = U_2$ ; il n’y a aucun partage.
3. **La conclusion** : chaque lampe a $8$ V à ses bornes, et non $4$ V : l’affirmation est fausse.

::: resultat
Faux : chacune a $8$ V.
:::

::: attention Erreur fréquente
Partager la tension comme en série : le partage à parts égales ne vaut que pour des récepteurs identiques branchés en série.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Tension et intensité",
        "partie": _P[3],
        "enonce": r"Associer chaque grandeur, dans chaque montage, à la loi qui la décrit.",
        "gauche": [
            r"Les tensions, en série",
            r"Les tensions, en dérivation",
            r"L’intensité, en série",
            r"Les intensités, en dérivation",
        ],
        "droite": [
            r"Elles s’ajoutent : $U_G = U_1 + U_2$",
            r"Elles sont égales : $U_G = U_1 = U_2$",
            r"Elle est la même en tout point",
            r"Elles s’ajoutent : $I = I_1 + I_2$",
        ],
        "explication": r"""1. **En série** : les tensions des récepteurs s’ajoutent, $U_G = U_1 + U_2$, et l’intensité est la même partout (figure).
2. **En dérivation** : c’est l’inverse : les tensions sont égales, $U_G = U_1 = U_2$, et les intensités s’ajoutent, $I = I_1 + I_2$.
3. **Le moyen de s’en souvenir** : tension et intensité échangent leurs rôles quand on passe de la série à la dérivation.

::: resultat
Tensions en série → s’ajoutent ; tensions en dérivation → égales ; intensité en série → la même partout ; intensités en dérivation → s’ajoutent.
:::

::: attention Erreur fréquente
Écrire la même loi pour la tension et pour l’intensité : dans un même montage, l’une s’ajoute quand l’autre reste égale.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un circuit mixte",
        "partie": _P[3],
        "enonce": r"Un générateur de $10$ V alimente deux branches en dérivation (figure) : la lampe $L_1$ dans la première, deux lampes identiques $L_2$ et $L_3$ en série dans la seconde. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"La tension aux bornes de $L_1$ vaut $10$ V.",
            r"La tension aux bornes de $L_2$ vaut $10$ V.",
            r"$L_2$ et $L_3$ ont chacune $5$ V à leurs bornes.",
            r"Si $L_1$ grille, $L_2$ et $L_3$ s’éteignent.",
            r"La seconde branche, $L_2$ et $L_3$ ensemble, a $10$ V à ses bornes.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La loi d’égalité** : les deux branches sont en dérivation sur le générateur : $U_{L_1} = U_{\text{branche 2}} = 10$ V (figure).
2. **La loi d’additivité dans la seconde branche** : $U_2 + U_3 = 10$ V ; les lampes étant identiques, $U_2 = U_3 = 5$ V.
3. **La lampe grillée** : $L_1$ grillée n’ouvre que sa propre branche ; la seconde reste une boucle fermée, $L_2$ et $L_3$ restent allumées.

::: resultat
Vraies : $U_{L_1} = 10$ V ; $U_2 = U_3 = 5$ V ; la seconde branche a $10$ V à ses bornes.
:::

::: attention Erreur fréquente
Appliquer une seule loi à tout le circuit : on applique l’égalité entre les branches, puis l’additivité à l’intérieur de chaque branche.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : vie courante, adapter la tension
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le fil dénudé",
        "partie": _P[4],
        "enonce": r"Pourquoi ne faut-il jamais toucher un fil dénudé d’une rallonge branchée sur une prise de courant ?",
        "choix": [
            r"Sa tension de $230$ V peut provoquer une électrocution.",
            r"Le fil est trop chaud pour être touché.",
            r"Le courant s’arrêterait et les appareils s’éteindraient.",
            r"Le fil n’a aucune tension : il n’y a aucun danger.",
        ],
        "bonne": 0,
        "explication": r"""1. **La tension de la prise** : $230$ V, bien plus que quelques dizaines de volts (figure).
2. **Le danger** : une tension supérieure à quelques dizaines de volts peut faire passer à travers le corps un courant dangereux.
3. **La conclusion** : toucher un fil dénudé sous $230$ V peut provoquer une électrocution ; on débranche avant toute manipulation.

::: resultat
Sa tension de $230$ V peut provoquer une électrocution.
:::

::: attention Erreur fréquente
Croire qu’un fil qui n’alimente aucun appareil allumé est sans danger : la tension existe, même sans courant.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des tensions de la vie courante",
        "partie": _P[4],
        "enonce": r"Associer chaque source à sa tension.",
        "gauche": [
            r"La pile bouton d’une montre",
            r"La batterie d’une trottinette électrique",
            r"Une prise de courant de la maison",
            r"La caténaire d’une ligne de train à grande vitesse",
        ],
        "droite": [
            r"$3$ V",
            r"$36$ V",
            r"$230$ V",
            r"$25~000$ V",
        ],
        "explication": r"""1. **Les petites tensions** : une pile bouton fournit quelques volts, $3$ V ; la batterie d’une trottinette, quelques dizaines de volts, $36$ V (figure).
2. **La maison** : les prises fournissent $230$ V.
3. **Les transports** : la caténaire d’une ligne à grande vitesse est sous $25~000$ V, soit $25$ kV.

::: resultat
Pile bouton → $3$ V ; trottinette → $36$ V ; prise → $230$ V ; caténaire → $25~000$ V.
:::

::: attention Erreur fréquente
Penser qu’une batterie est toujours plus faible qu’une prise : celle d’une trottinette dépasse déjà les tensions sans danger.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des tensions",
        "partie": _P[4],
        "enonce": r"Ranger ces tensions de la plus petite à la plus grande.",
        "etapes": [
            r"$850$ mV",
            r"$0{,}9$ V",
            r"$12$ V",
            r"$0{,}02$ kV",
        ],
        "explication": r"""1. **Une seule unité** : on convertit tout en volts : $850$ mV $= 0{,}85$ V et $0{,}02$ kV $= 20$ V (figure).
2. **La comparaison** : $0{,}85 < 0{,}9 < 12 < 20$.
3. **Le classement** : $850$ mV, puis $0{,}9$ V, puis $12$ V, puis $0{,}02$ kV.

::: resultat
$850$ mV $< 0{,}9$ V $< 12$ V $< 0{,}02$ kV
:::

::: attention Erreur fréquente
Comparer les nombres sans regarder les unités : $850$ semble grand et $0{,}02$ petit, mais $850$ mV est moins d’un volt et $0{,}02$ kV vaut $20$ V.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La petite lampe sur une pile de 9 V",
        "partie": _P[5],
        "enonce": r"Une lampe marquée $2{,}8$ V, branchée seule sur une pile de $9$ V, risque de griller.",
        "reponse": True,
        "explication": r"""1. **La tension nominale** : $2{,}8$ V, la tension sous laquelle la lampe fonctionne normalement (figure).
2. **La comparaison** : branchée seule, la lampe reçoit les $9$ V de la pile, bien plus que $2{,}8$ V : elle est en surtension.
3. **La conclusion** : elle brille très fort et risque de griller : l’affirmation est vraie.

::: resultat
Vrai : surtension.
:::

::: attention Erreur fréquente
Croire qu’une tension plus grande fait seulement mieux briller : au-delà de sa tension nominale, une lampe s’use vite et peut griller.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La lampe de vélo et ses accus",
        "partie": _P[5],
        "enonce": r"Une lampe de vélo est marquée $3{,}6$ V. On l’alimente avec des accus rechargeables de $1{,}2$ V chacun, branchés en série. Cocher toutes les affirmations justes.",
        "choix": [
            r"Avec trois accus bien orientés, la lampe reçoit $3{,}6$ V : elle brille normalement.",
            r"Avec deux accus seulement, la lampe est en sous-tension : elle brille faiblement.",
            r"Avec trois accus dont un retourné, la lampe reçoit encore $3{,}6$ V.",
            r"Avec cinq accus, la lampe brille normalement, juste un peu plus fort.",
            r"Quand les accus se déchargent, leur tension baisse et la lampe brille de moins en moins.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Les accus en série** : bien orientés, leurs tensions s’ajoutent : deux accus donnent $2{,}4$ V, trois $3{,}6$ V, cinq $6$ V ; un accu retourné retranche sa tension : $1{,}2 + 1{,}2 - 1{,}2 = 1{,}2$ V (figure).
2. **La comparaison avec $3{,}6$ V** : $2{,}4$ V et $1{,}2$ V donnent une sous-tension, $3{,}6$ V un éclat normal, $6$ V une surtension qui risque de griller la lampe.
3. **L’usure** : des accus qui se déchargent voient leur tension baisser : la lampe finit en sous-tension.

::: resultat
Vraies : trois accus, éclat normal ; deux accus, sous-tension ; accus déchargés, éclat de plus en plus faible.
:::

::: attention Erreur fréquente
Croire que plus d’accus donnent seulement un meilleur éclairage : $6$ V sur une lampe de $3{,}6$ V, c’est une surtension.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Mesurer une tension et tensions particulières",
        "intro": "Volt et millivolt, voltmètre en dérivation, bornes V et COM, interrupteur ouvert ou fermé, lampe grillée.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les lois des tensions en série et en dérivation",
        "intro": "Additivité en série, égalité en dérivation, comparaison avec l’intensité, circuit mixte.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Tensions de la vie courante et tension nominale",
        "intro": "Ordres de grandeur, danger électrique, conversions, sous-tension et surtension.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
