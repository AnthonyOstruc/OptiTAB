# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Vocabulaire ensembliste et logique » (notion 568).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le sondage du lycée : 120 élèves, A = prennent le bus (70), B = mangent à la cantine (85), A ∩ B = 48.
Notation d'un ensemble, cardinal du complémentaire, cardinal de la réunion, les quatre zones du diagramme,
négation d'un « pour tout … ou … », contre-exemples d'une implication, démonstration par contraposée (ordre),
bilan. Tous les nombres sont recalculés par verif_quiz.py à partir d'une population construite élève par élève.
"""

PARTIES = [
    "Ensembles et appartenance",
    "Intersection, réunion, complémentaire",
    "Cardinal et produit cartésien",
    "Propositions, négation, « et », « ou »",
    "Implication, réciproque, contraposée",
    "Raisonner",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le sondage du lycée",
    "intro": "Une épreuve en 8 questions : notations, cardinaux, diagramme, négation, implication et contre-exemples, démonstration par contraposée, bilan.",
    "duree": 30,
    "parties": [_II, _III, _IV, _V, _VI, _VII],
    "contexte": r"""Un lycée interroge $120$ élèves ; on note $E$ l'ensemble de ces élèves. On appelle $A$ l'ensemble des élèves interrogés qui prennent le bus et $B$ l'ensemble de ceux qui mangent à la cantine (figure).

Le sondage donne : $\mathrm{Card}(A) = 70$, $\mathrm{Card}(B) = 85$ et $\mathrm{Card}(A \cap B) = 48$. Les complémentaires sont pris dans $E$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Écrire un ensemble",
            "partie": _II,
            "enonce": r"L'ensemble des élèves interrogés qui prennent le bus mais ne mangent pas à la cantine s'écrit :",
            "choix": [r"$A \cap \overline{B}$", r"$A \cup \overline{B}$", r"$\overline{A} \cap B$", r"$\overline{A \cap B}$"],
            "bonne": 0,
            "explication": r"""1. **« Prennent le bus »** : ces élèves sont dans $A$.
2. **« Ne mangent pas à la cantine »** : ils sont hors de $B$, donc dans le complémentaire $\overline{B}$.
3. **« Mais »** : les deux conditions sont exigées à la fois, c'est un **et** : on prend l'intersection $A \cap \overline{B}$ (figure).

::: resultat
Cet ensemble s'écrit $A \cap \overline{B}$.
:::

::: attention Erreur fréquente
Écrire $\overline{A \cap B}$ : c'est l'ensemble des élèves qui ne font pas **les deux**, ce qui inclut aussi ceux qui mangent à la cantine sans prendre le bus.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Cardinal d'un complémentaire",
            "partie": _III,
            "enonce": r"$\mathrm{Card}(\overline{A}) = 50$.",
            "reponse": True,
            "explication": r"""1. **Le complémentaire** : $\overline{A}$ contient les élèves de $E$ qui ne prennent **pas** le bus (figure).
2. **La formule** : $\mathrm{Card}(\overline{A}) = \mathrm{Card}(E) - \mathrm{Card}(A)$.
3. **Le calcul** : $120 - 70 = 50$.

::: resultat
Vrai : $50$ élèves interrogés ne prennent pas le bus.
:::

::: attention Erreur fréquente
Retrancher aussi l'intersection ($120 - 70 - 48$) : l'intersection est déjà comprise dans $A$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Cardinal d'une réunion",
            "partie": _III,
            "enonce": r"Combien d'élèves interrogés prennent le bus ou mangent à la cantine ? Autrement dit, calculer $\mathrm{Card}(A \cup B)$.",
            "nature": "nombre",
            "reponses": ["107"],
            "acceptees": ["107"],
            "refusees": ["155", "59", "48", "13"],
            "tolerance": 0,
            "placeholder": "nombre d'élèves",
            "explication": r"""1. **La formule** : $\mathrm{Card}(A \cup B) = \mathrm{Card}(A) + \mathrm{Card}(B) - \mathrm{Card}(A \cap B)$.
2. **Pourquoi retrancher** : les $48$ élèves qui font les deux sont comptés une fois dans $A$ et une fois dans $B$ (figure).
3. **Le calcul** : $70 + 85 - 48 = 107$.

::: resultat
$\mathrm{Card}(A \cup B) = 107$ élèves.
:::

::: attention Erreur fréquente
Additionner $70 + 85 = 155$ : ce nombre dépasse même les $120$ élèves interrogés, signe qu'on a compté deux fois l'intersection.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Les quatre zones du diagramme",
            "partie": _II,
            "enonce": r"Associer chaque ensemble à son cardinal.",
            "gauche": [r"$A \cap B$", r"$A \cap \overline{B}$", r"$\overline{A} \cap B$", r"$\overline{A} \cap \overline{B}$"],
            "droite": [r"$48$", r"$22$", r"$37$", r"$13$"],
            "explication": r"""1. **Le centre** : on place d'abord l'intersection, $\mathrm{Card}(A \cap B) = 48$.
2. **Une seule des deux** : bus sans cantine, $70 - 48 = 22$ ; cantine sans bus, $85 - 48 = 37$ (figure).
3. **Ni l'un ni l'autre** : $120 - (22 + 48 + 37) = 120 - 107 = 13$.

::: resultat
$A \cap B$ : $48$ ; $A \cap \overline{B}$ : $22$ ; $\overline{A} \cap B$ : $37$ ; $\overline{A} \cap \overline{B}$ : $13$.
:::

::: attention Erreur fréquente
Écrire $70$ dans la zone « bus seulement » : $70$ est le cardinal de tout $A$, intersection comprise.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Nier une phrase avec « tous » et « ou »",
            "partie": _IV,
            "enonce": r"Quelle est la négation de la phrase « tous les élèves interrogés prennent le bus ou mangent à la cantine » ?",
            "choix": [
                r"Au moins un élève interrogé ne prend pas le bus et ne mange pas à la cantine",
                r"Aucun élève interrogé ne prend le bus ni ne mange à la cantine",
                r"Au moins un élève interrogé ne prend pas le bus ou ne mange pas à la cantine",
                r"Tous les élèves interrogés ne prennent pas le bus et ne mangent pas à la cantine",
            ],
            "bonne": 0,
            "explication": r"""1. **« Tous » devient « au moins un »** : la négation de « pour tout élève, $P$ » est « il existe un élève tel que non $P$ ».
2. **« Ou » devient « et »** : la négation de « bus **ou** cantine » est « pas de bus **et** pas de cantine » (figure).
3. **Ici** : la négation est vraie, puisque $13$ élèves ne sont ni dans $A$ ni dans $B$ ; la phrase de départ est donc fausse.

::: resultat
La négation est : « au moins un élève interrogé ne prend pas le bus et ne mange pas à la cantine ».
:::

::: attention Erreur fréquente
Répondre « aucun élève… » : nier « tous » ne donne pas « aucun », il suffit d'**un** élève qui fasse exception.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Les contre-exemples d'une implication",
            "partie": _V,
            "enonce": r"On considère l'implication « si un élève interrogé prend le bus, alors il mange à la cantine ». Combien d'élèves interrogés sont des contre-exemples à cette implication ?",
            "nature": "nombre",
            "reponses": ["22"],
            "acceptees": ["22"],
            "refusees": ["37", "48", "13", "70"],
            "tolerance": 0,
            "placeholder": "nombre d'élèves",
            "explication": r"""1. **Le seul cas qui rend une implication fausse** : l'hypothèse est vraie et la conclusion fausse.
2. **Ici** : un contre-exemple est un élève qui prend le bus (hypothèse vraie) **et** ne mange pas à la cantine (conclusion fausse), donc un élève de $A \cap \overline{B}$ (figure).
3. **Le nombre** : $\mathrm{Card}(A \cap \overline{B}) = 70 - 48 = 22$ ; l'implication est donc fausse.

::: resultat
$22$ élèves sont des contre-exemples : l'implication est fausse.
:::

::: attention Erreur fréquente
Compter les élèves qui mangent à la cantine sans prendre le bus ($37$) : ils ne contredisent pas l'implication, puisque son hypothèse n'est pas vérifiée pour eux.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Une démonstration par contraposée",
            "partie": _VI,
            "enonce": r"On veut démontrer, pour deux ensembles finis $A$ et $B$ quelconques : « si $\mathrm{Card}(A \cup B) \lt \mathrm{Card}(A) + \mathrm{Card}(B)$, alors $A$ et $B$ ont au moins un élément commun », puis l'appliquer au sondage. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"On démontre la contraposée : si $A \cap B = \varnothing$, alors $\mathrm{Card}(A \cup B) = \mathrm{Card}(A) + \mathrm{Card}(B)$",
                r"Supposons $A \cap B = \varnothing$ ; alors $\mathrm{Card}(A \cap B) = 0$",
                r"La formule du cardinal d'une réunion donne $\mathrm{Card}(A \cup B) = \mathrm{Card}(A) + \mathrm{Card}(B) - 0$",
                r"La contraposée est vraie, donc l'implication de départ l'est aussi",
                r"Pour le sondage, $107 \lt 70 + 85$ : bus et cantine ont au moins un élève en commun",
            ],
            "explication": r"""1. **Annoncer la méthode** : la conclusion « au moins un élément commun » se nie simplement en « $A \cap B = \varnothing$ » ; on démontre donc la contraposée, en partant de cette négation.
2. **Démontrer** : si $A \cap B = \varnothing$, son cardinal est nul, et la formule du cardinal d'une réunion donne l'égalité $\mathrm{Card}(A \cup B) = \mathrm{Card}(A) + \mathrm{Card}(B)$ (figure).
3. **Conclure, puis appliquer** : une implication et sa contraposée sont vraies ensemble ; avec $107 \lt 155$, l'implication garantit un élève commun, ce que confirment les $48$ élèves qui font les deux.

::: resultat
Ordre : annoncer la contraposée ; supposer $A \cap B = \varnothing$ ; appliquer la formule ; conclure ; appliquer au sondage.
:::

::: attention Erreur fréquente
Démontrer la réciproque (« s'ils ont un élément commun, alors $\mathrm{Card}(A \cup B) \lt \mathrm{Card}(A) + \mathrm{Card}(B)$ ») : elle est vraie aussi, mais ce n'est pas ce qui était demandé.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan du sondage",
            "partie": _VII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"« Si un élève interrogé mange à la cantine, alors il prend le bus » est vraie, puisque $48$ élèves font les deux",
                r"Pour tous ensembles finis $A$ et $B$, $\mathrm{Card}(A \cup B) \le \mathrm{Card}(A) + \mathrm{Card}(B)$",
                r"Les élèves « qui prennent le bus ou mangent à la cantine » comprennent les $48$ qui font les deux",
                r"$\mathrm{Card}(A \cap B)$ peut être strictement supérieur à $\mathrm{Card}(A)$",
                r"La contraposée de « si un élève ne mange pas à la cantine, alors il ne prend pas le bus » est « si un élève prend le bus, alors il mange à la cantine »",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Contre-exemples** : les $37$ élèves de $\overline{A} \cap B$ mangent à la cantine sans prendre le bus ; des exemples ne démontrent rien, et l'implication est fausse (faux). **Inclusion** : $A \cap B \subset A$, donc $\mathrm{Card}(A \cap B) \le \mathrm{Card}(A)$ (faux).
2. **Formule** : $\mathrm{Card}(A \cup B) = \mathrm{Card}(A) + \mathrm{Card}(B) - \mathrm{Card}(A \cap B)$, et l'on retire un nombre positif ou nul (vrai) ; le « ou » mathématique est **inclusif** (vrai ; figure).
3. **Contraposée** : on nie et on échange : non « ne prend pas le bus » donne « prend le bus », non « ne mange pas à la cantine » donne « mange à la cantine » (vrai).

::: resultat
Vraies : l'inégalité des cardinaux ; le « ou » inclusif ; la contraposée proposée.
:::

::: attention Erreur fréquente
Croire qu'une implication est vraie parce qu'on a trouvé des exemples : il faut qu'il n'y ait **aucun** contre-exemple.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
