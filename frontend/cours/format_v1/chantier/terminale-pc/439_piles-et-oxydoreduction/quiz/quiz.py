# -*- coding: utf-8 -*-
"""Quiz du chapitre « Piles et oxydoréduction » (physique-chimie Terminale, notion 439).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (piles fer-cuivre et étain-argent, contact direct, usure). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_440.txt) ; autres couples que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 439,
    "titre": "Piles et oxydoréduction",
    "parties": [
        "Oxydants et réducteurs",
        "Transfert spontané d'électrons",
        "Constitution et fonctionnement d'une pile",
        "Usure et capacité d'une pile",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : oxydants et réducteurs
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Réducteur",
        "partie": "Oxydants et réducteurs",
        "enonce": r"Un réducteur est une espèce capable de :",
        "choix": [r"céder un ou plusieurs électrons", r"capter un ou plusieurs électrons", r"céder un ion $\ce{H+}$", r"capter un ion $\ce{H+}$"],
        "bonne": 0,
        "explication": r"""Le réducteur cède des électrons : il est oxydé. L'oxydant les capte : il est réduit. ($\ce{H+}$ concerne les acides et les bases.)

::: resultat
Céder des électrons.
:::

::: attention Erreur fréquente
Confondre avec les couples acide-base, où l'on échange des ions $\ce{H+}$, pas des électrons.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Demi-équation électronique",
        "partie": "Oxydants et réducteurs",
        "enonce": r"Dans une demi-équation électronique, les électrons figurent du côté du réducteur.",
        "reponse": False,
        "explication": r"""$\mathrm{Ox} + n\,\mathrm{e^-} = \mathrm{Red}$ : les électrons sont toujours du côté de l'**oxydant**, qui les capte.

::: resultat
Faux.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Équilibrer une demi-équation",
        "partie": "Oxydants et réducteurs",
        "enonce": r"Couple $\ce{NO3-}/\ce{NO}$ en milieu acide : $\ce{NO3-} + 4\,\ce{H+} + n\,\ce{e-} = \ce{NO} + 2\,\ce{H2O}$. Combien vaut $n$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "placeholder": "un nombre",
        "tolerance": 0.01,
        "acceptees": ["3"],
        "refusees": ["1", "2", "4", "5"],
        "explication": r"""Éléments : $1$ azote, $3$ oxygènes (dont $2$ dans $2\,\ce{H2O}$ et $1$ dans $\ce{NO}$), $4$ hydrogènes de chaque côté. Charges : à gauche $-1 + 4 = +3$, à droite $0$.

::: resultat
$n = 3$ électrons à gauche, pour ramener la charge de $+3$ à $0$.
:::

::: attention Erreur fréquente
Compter les électrons d'après les atomes d'oxygène : ce sont les **charges** qui fixent $n$.
:::""",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Équation d'oxydoréduction",
        "partie": "Oxydants et réducteurs",
        "enonce": r"Le cuivre est oxydé par l'acide nitrique (couples $\ce{NO3-}/\ce{NO}$ et $\ce{Cu^2+}/\ce{Cu}$). Remettre dans l'ordre l'écriture de l'équation.",
        "etapes": [
            r"Écrire les demi-équations : $\ce{NO3- + 4 H+ + 3 e- -> NO + 2 H2O}$ et $\ce{Cu -> Cu^2+ + 2 e-}$",
            r"Multiplier la réduction par $2$ et l'oxydation par $3$ : $6$ électrons de part et d'autre",
            r"Additionner : $\ce{3 Cu + 2 NO3- + 8 H+}$ $\ce{-> 3 Cu^2+ + 2 NO + 4 H2O}$",
            r"Vérifier : éléments conservés, charge $+6$ de chaque côté",
        ],
        "explication": r"""On écrit les deux couples dans le sens de la transformation, on égalise les électrons cédés et captés (plus petit multiple commun de $3$ et $2$ : $6$), on additionne, puis on contrôle.

::: resultat
Demi-équations, multiplication, addition, vérification.
:::

::: attention Erreur fréquente
Additionner sans égaliser les électrons : il en resterait dans l'équation.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Oxydants et réducteurs usuels",
        "partie": "Oxydants et réducteurs",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Le potassium (bloc s) cède facilement son électron de valence : c'est un réducteur puissant.",
            r"L'ion $\ce{Mg^2+}$ a la configuration électronique du néon.",
            r"Une oxydation est un gain d'électrons.",
            r"L'eau de Javel, qui contient l'ion $\ce{ClO-}$, est un oxydant.",
            r"Dans l'équation d'une réaction d'oxydoréduction, des électrons apparaissent des deux côtés.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- Un seul électron de valence, cédé pour atteindre la configuration de l'argon.
- $\ce{Mg}$ ($Z = 12$) perd ses deux électrons $3s$ : il reste $10$ électrons, $1s^2\,2s^2\,2p^6$.
- Faux : c'est une **perte** d'électrons.
- Couple $\ce{ClO-}/\ce{Cl-}$ : l'ion hypochlorite capte des électrons.
- Faux : les électrons n'apparaissent jamais dans l'équation-bilan.

::: resultat
Vraies : le potassium, l'ion magnésium et l'eau de Javel.
:::""",
    },

    # ================================================================ quiz 2 : transfert et pile
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Anode",
        "partie": "Constitution et fonctionnement d'une pile",
        "enonce": r"À l'anode d'une pile qui débite :",
        "choix": [
            r"le réducteur est oxydé ; c'est le pôle $-$",
            r"l'oxydant est réduit ; c'est le pôle $+$",
            r"le réducteur est oxydé ; c'est le pôle $+$",
            r"les électrons entrent dans l'électrode",
        ],
        "bonne": 0,
        "explication": r"""L'anode est le siège de l'oxydation : le réducteur y cède des électrons, qui partent dans le circuit. Elle est le pôle $-$.

::: resultat
Oxydation, pôle $-$.
:::

::: attention Erreur fréquente
Associer « anode » à « $+$ » : dans une pile, l'anode est le pôle **négatif**.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pont salin",
        "partie": "Constitution et fonctionnement d'une pile",
        "enonce": r"Dans le pont salin, ce sont des électrons qui circulent d'une solution à l'autre.",
        "reponse": False,
        "explication": r"""Les électrons ne circulent que dans les électrodes et le fil. Dans les solutions et le pont salin, le courant est dû aux **ions**, qui assurent l'électroneutralité.

::: resultat
Faux.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Polarité d'une pile",
        "partie": "Constitution et fonctionnement d'une pile",
        "enonce": r"Pile fer-cuivre : le voltmètre, borne COM sur le fer et borne V sur le cuivre, affiche $+0{,}78\ \mathrm{V}$ (figure). Le pôle $+$ est :",
        "figure": "b3_enonce",
        "choix": [r"la lame de cuivre", r"la lame de fer", r"le pont salin", r"on ne peut pas le savoir"],
        "bonne": 0,
        "explication": r"""Un affichage positif signifie que la borne V est reliée au pôle $+$. Le cuivre est donc le pôle $+$ (cathode : $\ce{Cu^2+ + 2 e- -> Cu}$) ; le fer est le pôle $-$ (anode : $\ce{Fe -> Fe^2+ + 2 e-}$).

::: resultat
La lame de cuivre ; la tension à vide vaut $0{,}78\ \mathrm{V}$.
:::

::: attention Erreur fréquente
Penser que COM est toujours le pôle $-$ : c'est vrai seulement si l'affichage est positif.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Fonctionnement de la pile fer-cuivre",
        "partie": "Constitution et fonctionnement d'une pile",
        "enonce": r"Pile fer-cuivre de la question précédente, branchée sur une résistance : associer chaque élément à ce qui lui correspond.",
        "gauche": [r"anode", r"réaction à la cathode", r"porteurs de charge dans le fil", r"porteurs de charge dans le pont salin"],
        "droite": [r"la lame de fer", r"$\ce{Cu^2+ + 2 e- -> Cu}$", r"les électrons", r"les ions"],
        "explication": r"""Le fer, pôle $-$, est oxydé (anode) ; les ions $\ce{Cu^2+}$ sont réduits sur le cuivre (cathode). Les électrons passent par le fil, les ions assurent le courant dans les solutions et le pont salin.

::: resultat
Fer ; réduction de $\ce{Cu^2+}$ ; électrons ; ions.
:::

::: attention Erreur fréquente
Écrire à la cathode l'oxydation du cuivre : la cathode est le siège d'une **réduction**.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Transfert direct ou pile",
        "partie": "Transfert spontané d'électrons",
        "enonce": r"Réaction $\ce{Fe + Cu^2+ -> Fe^2+ + Cu}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"Plongée dans une solution de sulfate de cuivre(II), une lame de fer se recouvre de cuivre.",
            r"Quand la pile fer-cuivre débite, la lame de fer s'amincit.",
            r"Dans le fil, les électrons vont de la lame de cuivre vers la lame de fer.",
            r"Sans pont salin, la pile ne débite pas.",
            r"Mélanger directement les réactifs donne un courant électrique utilisable.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- Transfert direct : le fer est oxydé, le cuivre se dépose (figure).
- Le fer est consommé : $\ce{Fe -> Fe^2+ + 2 e-}$.
- Faux : ils vont du pôle $-$ (fer) vers le pôle $+$ (cuivre).
- Le pont salin ferme le circuit et maintient l'électroneutralité.
- Faux : au contact, les électrons passent directement, l'énergie est perdue en chaleur.

::: resultat
Vraies : le dépôt de cuivre, l'amincissement du fer, et le rôle du pont salin.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : usure et capacité
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Pile usée",
        "partie": "Usure et capacité d'une pile",
        "enonce": r"Une pile est usée quand :",
        "choix": [
            r"un réactif est épuisé (ou $Q_\mathrm{r}$ a atteint $K$)",
            r"le pont salin est sec",
            r"la tension atteint sa valeur maximale",
            r"le circuit extérieur est ouvert",
        ],
        "bonne": 0,
        "explication": r"""Pendant le fonctionnement, $Q_\mathrm{r}$ augmente et la tension diminue lentement, puis chute quand le réactif limitant est épuisé (figure).

::: resultat
Un réactif est épuisé : la pile ne débite plus.
:::

::: attention Erreur fréquente
Croire qu'une pile en circuit ouvert s'use : elle ne débite pas, donc ne consomme pas ses réactifs.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ampère-heure",
        "partie": "Usure et capacité d'une pile",
        "enonce": r"Une capacité de $1\ \mathrm{A\cdot h}$ correspond à $3\,600\ \mathrm{C}$.",
        "reponse": True,
        "explication": r"""$1\ \mathrm{A\cdot h} = 1\ \mathrm{A} \times 3\,600\ \mathrm{s} = 3\,600\ \mathrm{C}$.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Capacité d'une pile",
        "partie": "Usure et capacité d'une pile",
        "enonce": r"Une pile fer-cuivre contient $40{,}0\ \mathrm{mL}$ de solution d'ions $\ce{Cu^2+}$ à $0{,}25\ \mathrm{mol\cdot L^{-1}}$ ; le fer est en excès. Calculer sa capacité, en coulombs ($F = 96\,500\ \mathrm{C\cdot mol^{-1}}$).",
        "nature": "nombre",
        "reponses": ["1930"],
        "placeholder": "un nombre",
        "tolerance": 10,
        "acceptees": ["1930", "2*0,01*96500"],
        "refusees": ["965", "3860", "0,02", "96500"],
        "explication": r"""$n(\ce{Cu^2+}) = 0{,}25 \times 0{,}0400 = 1{,}0 \times 10^{-2}\ \mathrm{mol}$, réactif limitant ; $2$ électrons par ion réduit :

$$Q = 2 \times 1{,}0 \times 10^{-2} \times 96\,500$$

::: resultat
$Q \approx 1{,}93 \times 10^{3}\ \mathrm{C}$, soit environ $0{,}54\ \mathrm{A\cdot h}$.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ ($965\ \mathrm{C}$) : chaque ion $\ce{Cu^2+}$ capte deux électrons.
:::""",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Méthode de la capacité",
        "partie": "Usure et capacité d'une pile",
        "enonce": r"Remettre dans l'ordre la détermination de la durée de fonctionnement d'une pile qui débite un courant constant $I$.",
        "etapes": [
            r"Écrire l'équation de fonctionnement et repérer le nombre $n$ d'électrons échangés",
            r"Déterminer le réactif limitant et l'avancement maximal $x_{\max}$",
            r"Calculer la capacité $Q = n\,x_{\max}\,F$",
            r"Calculer la durée $\Delta t = \dfrac{Q}{I}$",
        ],
        "explication": r"""Chaque étape utilise le résultat de la précédente : $n$ et $x_{\max}$ donnent $Q$, puis $Q$ et $I$ donnent $\Delta t$.

::: resultat
Équation, réactif limitant, capacité, durée.
:::

::: attention Erreur fréquente
Comparer les quantités initiales sans les diviser par les nombres stœchiométriques pour trouver le réactif limitant.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Loi de Faraday",
        "partie": "Usure et capacité d'une pile",
        "enonce": r"La pile fer-cuivre débite $0{,}10\ \mathrm{A}$ pendant $30\ \mathrm{min}$. Données : $F = 96\,500\ \mathrm{C\cdot mol^{-1}}$, $M(\ce{Cu}) = 63{,}5$ et $M(\ce{Fe}) = 55{,}8\ \mathrm{g\cdot mol^{-1}}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"La charge qui a circulé vaut $Q = 180\ \mathrm{C}$.",
            r"La quantité d'électrons échangés vaut environ $1{,}9 \times 10^{-3}\ \mathrm{mol}$.",
            r"Il s'est déposé environ $0{,}12\ \mathrm{g}$ de cuivre.",
            r"La lame de fer a perdu environ $52\ \mathrm{mg}$.",
            r"L'énergie fournie par la pile vaut $\dfrac{Q}{U}$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $Q = 0{,}10 \times 1\,800 = 180\ \mathrm{C}$.
- $n(\mathrm{e^-}) = \dfrac{180}{96\,500} \approx 1{,}87 \times 10^{-3}\ \mathrm{mol}$.
- Faux : $n(\ce{Cu}) = \dfrac{n(\mathrm{e^-})}{2} \approx 9{,}3 \times 10^{-4}\ \mathrm{mol}$, soit $0{,}059\ \mathrm{g}$.
- $9{,}3 \times 10^{-4} \times 55{,}8 \approx 0{,}052\ \mathrm{g}$.
- Faux : $E = Q \times U$.

::: resultat
Vraies : $Q = 180\ \mathrm{C}$, $1{,}9 \times 10^{-3}\ \mathrm{mol}$ d'électrons, et $52\ \mathrm{mg}$ de fer consommé.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice439", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Oxydants et réducteurs",
        "intro": "Couples, demi-équations, équation d'oxydoréduction, réducteurs du bloc s.",
        "duree": 8,
        "parties": [_P[0]],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fonctionnement d'une pile",
        "intro": "Anode et cathode, polarité au voltmètre, pont salin, transfert direct ou par un circuit.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Usure et capacité",
        "intro": "Pile usée, capacité, durée de fonctionnement et loi de Faraday.",
        "duree": 8,
        "parties": [_P[3]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
