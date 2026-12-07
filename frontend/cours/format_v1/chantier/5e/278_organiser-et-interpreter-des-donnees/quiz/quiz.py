# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Organiser et interpréter des données » (5e, notion 278).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (pointures relevées, dépouillement par bâtonnets, tableaux d'effectifs, barre des
fréquences, barres de pourcentages, diagramme en barres, axe trompeur, diagramme circulaire, temps de six tours,
moyenne de quatre contrôles, mangeoire du club nature).
Vérifications : verif_quiz.py (effectifs, fréquences, angles et moyennes recalculés sur les données des figures ;
égalités des corrigés recalculées ; données absentes des sources).
Parties = sections I à IV du cours (cours_273.txt) ; quiz _P[0:2] et _P[2:4].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_278", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 278,
    "titre": "Organiser et interpréter des données",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : organiser, effectifs et fréquences
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le caractère étudié",
        "partie": _P[0],
        "enonce": r"On a relevé la pointure de chacun des $28$ élèves d’une classe (figure). Quel est le caractère étudié, et de quelle nature est-il ?",
        "figure": "a1_enonce",
        "choix": [r"La pointure, un caractère quantitatif", r"La pointure, un caractère qualitatif",
                  r"Les $28$ élèves, un caractère quantitatif", r"Le nombre $28$, un caractère qualitatif"],
        "bonne": 0,
        "explication": r"""1. **La population** : ce sont les $28$ élèves ; chaque élève est un individu (figure).
2. **Le caractère** : c’est ce que l’on observe sur chaque élève, sa pointure.
3. **Sa nature** : les valeurs relevées ($36$, $37$, …, $41$) sont des nombres ; on obtient un caractère quantitatif.

::: resultat
Le caractère étudié est la pointure ; c’est un caractère quantitatif.
:::

::: attention Erreur fréquente
Confondre la population (les élèves) et le caractère (ce que l’on observe sur eux) ; un caractère est qualitatif seulement si ses valeurs sont des mots.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le dépouillement de Timéo",
        "partie": _P[0],
        "enonce": r"Timéo a demandé à des élèves leur parfum de glace préféré, puis il a dépouillé les réponses par bâtonnets (figure). Il affirme : « $11$ élèves préfèrent la vanille, et $30$ élèves ont répondu. »",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Lire les bâtonnets** : un paquet barré compte $5$ ; pour la vanille, $5 + 5 + 1 = 11$ (figure).
2. **Les autres parfums** : chocolat $9$, fraise $6$, pistache $4$.
3. **Le total** : $11 + 9 + 6 + 4 = 30$ ; on obtient bien $30$ réponses : Timéo a raison.

::: resultat
Vrai : $11$ élèves préfèrent la vanille et l’effectif total est $30$.
:::

::: attention Erreur fréquente
Compter un paquet barré comme $4$ bâtonnets : le trait en travers est le cinquième.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une fréquence en pourcentage",
        "partie": _P[1],
        "enonce": r"Le tableau donne l’activité choisie par chaque adhérent d’un centre de loisirs (figure). Quelle est la fréquence de l’escalade, en pourcentage ?",
        "figure": "a3_enonce",
        "reponses": ["37,5"],
        "nature": "nombre",
        "unite": "%",
        "acceptees": ["37,5"],
        "refusees": ["12", "0,375", "3,75"],
        "explication": r"""1. **L’effectif total** : $12 + 10 + 6 + 4 = 32$ adhérents (figure).
2. **La fréquence** : $\dfrac{12}{32} = \dfrac{3}{8} = 3 \div 8 = 0{,}375$.
3. **En pourcentage** : $0{,}375 = \dfrac{37{,}5}{100}$ ; on obtient $37{,}5\,\%$.

::: resultat
La fréquence de l’escalade est $37{,}5\,\%$.
:::

::: attention Erreur fréquente
Diviser par un autre effectif que l’effectif total, ou s’arrêter à $0{,}375$ alors que la question demande un pourcentage.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Les couleurs des yeux",
        "partie": _P[1],
        "enonce": r"Le tableau donne la couleur des yeux des $50$ élèves de deux classes (figure). Cocher toutes les affirmations justes.",
        "figure": "a4_enonce",
        "choix": [
            r"La fréquence des yeux bleus est $\dfrac{1}{5}$.",
            r"La fréquence des yeux bleus est $20\,\%$.",
            r"La fréquence des yeux verts est $9\,\%$.",
            r"La somme des fréquences des quatre couleurs vaut $1$.",
            r"Plus de la moitié des élèves ont les yeux marron.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les yeux bleus** : $\dfrac{10}{50} = \dfrac{1}{5} = 0{,}2 = 20\,\%$ (figure).
2. **Les yeux verts** : $\dfrac{9}{50} = 0{,}18 = 18\,\%$ ; les yeux marron : $\dfrac{24}{50} = 48\,\%$, moins de la moitié.
3. **La somme** : $48 + 20 + 18 + 14 = 100$, soit $100\,\%$ ou $1$ ; on obtient trois affirmations justes.

::: resultat
Vraies : la fréquence des yeux bleus est $\dfrac{1}{5}$, soit $20\,\%$ ; la somme des fréquences vaut $1$.
:::

::: attention Erreur fréquente
Prendre l’effectif pour un pourcentage ($9$ élèves ne font pas $9\,\%$) : c’est vrai seulement si l’effectif total est $100$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Comparer des parts",
        "partie": _P[1],
        "enonce": r"Le tableau donne le nombre de filles et le nombre d’adhérents de quatre clubs (figure). Associer chaque club à la fréquence des filles parmi ses adhérents.",
        "figure": "a5_enonce",
        "gauche": [r"Tennis : $9$ filles sur $20$", r"Rugby : $6$ filles sur $25$", r"Escrime : $21$ filles sur $30$",
                   r"Aviron : $13$ filles sur $50$"],
        "droite": [r"$45\,\%$", r"$24\,\%$", r"$70\,\%$", r"$26\,\%$"],
        "explication": r"""1. **Passer à $100$** : $\dfrac{9}{20} = \dfrac{45}{100}$ et $\dfrac{6}{25} = \dfrac{24}{100}$ (figure).
2. **Simplifier d’abord** : $\dfrac{21}{30} = \dfrac{7}{10} = \dfrac{70}{100}$ et $\dfrac{13}{50} = \dfrac{26}{100}$.
3. **Conclure** : on obtient $45\,\%$, $24\,\%$, $70\,\%$ et $26\,\%$ ; l’aviron a plus de filles que le rugby en part, et beaucoup moins que le tennis.

::: resultat
Tennis : $45\,\%$ ; rugby : $24\,\%$ ; escrime : $70\,\%$ ; aviron : $26\,\%$.
:::

::: attention Erreur fréquente
Comparer les effectifs au lieu des fréquences : l’aviron compte plus de filles que le tennis ($13 > 9$), mais une part bien plus faible ($26\,\% < 45\,\%$).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : représenter, moyenne
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un diagramme en barres",
        "partie": _P[2],
        "enonce": r"Le diagramme donne le nombre de tickets vendus pour chaque spectacle d’un festival (figure). Combien de tickets ont été vendus pour le concert ?",
        "figure": "b1_enonce",
        "choix": [r"$140$ tickets", r"$120$ tickets", r"$160$ tickets", r"$100$ tickets"],
        "bonne": 0,
        "explication": r"""1. **La graduation** : l’axe vertical va de $20$ en $20$, à partir de $0$ (figure).
2. **Lire la barre** : on suit le haut de la barre du concert jusqu’à l’axe vertical ; il arrive sur la graduation $140$.
3. **Conclure** : on obtient $140$ tickets vendus pour le concert.

::: resultat
$140$ tickets ont été vendus pour le concert.
:::

::: attention Erreur fréquente
Lire la barre voisine, ou compter les lignes de la grille comme si elles valaient $10$ : on regarde d’abord le pas de la graduation.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un diagramme trompeur",
        "partie": _P[2],
        "enonce": r"Le diagramme compare les croissants vendus un dimanche par deux boulangeries (figure). Lila affirme : « La boulangerie du Port a vendu trois fois plus de croissants que celle de la Gare. »",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **L’axe** : il commence à $200$, et non à $0$ ; les hauteurs des barres ne sont donc pas proportionnelles aux ventes (figure).
2. **Lire les valeurs** : $260$ croissants au Port et $220$ à la Gare ; $260 - 220 = 40$.
3. **Comparer** : le triple de $220$ serait $3 \times 220 = 660$ ; on obtient que Lila se trompe.

::: resultat
Faux : le Port a vendu $260$ croissants et la Gare $220$, seulement $40$ de moins.
:::

::: attention Erreur fréquente
Comparer la taille des barres quand l’axe ne commence pas à $0$ : on compare les valeurs lues sur l’axe.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire un diagramme circulaire",
        "partie": _P[2],
        "enonce": r"Le tableau donne l’instrument choisi par chacun des $36$ élèves d’un atelier de musique (figure). Remettre dans l’ordre les étapes pour construire le diagramme circulaire.",
        "figure": "b3_enonce",
        "etapes": [
            r"Calculer l’angle qui correspond à un élève : $360^\circ \div 36 = 10^\circ.$",
            r"Calculer l’angle de chaque instrument, par exemple la guitare : $15 \times 10^\circ = 150^\circ.$",
            r"Contrôler que la somme des angles vaut $360^\circ$ : $150 + 90 + 80 + 40 = 360.$",
            r"Tracer un rayon, reporter les angles au rapporteur, puis légender : $150^\circ$, $90^\circ$, $80^\circ$ et $40^\circ.$",
        ],
        "explication": r"""1. **L’angle d’un élève** : le disque entier, $360^\circ$, représente les $36$ élèves : $360^\circ \div 36 = 10^\circ$ (figure).
2. **Les angles** : guitare $15 \times 10^\circ = 150^\circ$ ; piano $90^\circ$ ; batterie $80^\circ$ ; violon $40^\circ$ ; contrôle : $150 + 90 + 80 + 40 = 360$.
3. **Tracer** : on reporte les angles au rapporteur à partir d’un rayon ; on obtient le diagramme, que l’on légende.

::: resultat
Angle d’un élève, angle de chaque instrument, contrôle de la somme, puis tracé au rapporteur.
:::

::: attention Erreur fréquente
Tracer avant d’avoir contrôlé la somme des angles : une erreur de calcul ne se voit qu’au moment où le disque ne se referme pas.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le temps moyen de Maëlle",
        "partie": _P[3],
        "enonce": r"Maëlle a chronométré ses six tours de piste à vélo (figure). Quel est son temps moyen par tour, en secondes ?",
        "figure": "b4_enonce",
        "reponses": ["48"],
        "nature": "nombre",
        "unite": "s",
        "acceptees": ["48"],
        "refusees": ["57,6", "288", "48,2"],
        "explication": r"""1. **Les valeurs** : $47$, $52$, $47$, $41$, $55$ et $46$ secondes ; la valeur $47$ apparaît deux fois (figure).
2. **La somme** : $47 + 52 + 47 + 41 + 55 + 46 = 288$.
3. **Diviser par le nombre de tours** : $288 \div 6 = 48$ ; on obtient un temps moyen de $48$ s.

::: resultat
Le temps moyen de Maëlle est $48$ s par tour.
:::

::: attention Erreur fréquente
Ne compter qu’une fois la valeur répétée $47$ ($241 \div 5 = 48{,}2$), ou diviser par $5$ au lieu de $6$ ($288 \div 5 = 57{,}6$).
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La moyenne de Hugo",
        "partie": _P[3],
        "enonce": r"Après quatre contrôles, la moyenne de Hugo est $13$ sur $20$ (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Hugo a forcément eu $13$ à l’un des contrôles.",
            r"La somme de ses quatre notes est $52$.",
            r"Au moins une de ses notes est supérieure ou égale à $13$.",
            r"Avec $18$ au cinquième contrôle, sa moyenne passe à $15{,}5$.",
            r"Avec $18$ au cinquième contrôle, sa moyenne passe à $14$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le total** : total $=$ moyenne $\times$ nombre de notes, soit $13 \times 4 = 52$ points (figure).
2. **Interpréter** : la moyenne est comprise entre la plus petite et la plus grande note, donc une note au moins vaut $13$ ou plus ; mais aucune note n’est forcément égale à $13$ (par exemple $10$, $12$, $14$ et $16$).
3. **Avec un cinquième contrôle** : $(52 + 18) \div 5 = 70 \div 5 = 14$ ; on obtient trois affirmations justes.

::: resultat
Vraies : la somme des notes est $52$ ; une note au moins est supérieure ou égale à $13$ ; avec $18$, la moyenne passe à $14$.
:::

::: attention Erreur fréquente
Faire la moyenne de l’ancienne moyenne et de la nouvelle note, $(13 + 18) \div 2 = 15{,}5$ : l’ancienne moyenne compte pour quatre notes, pas pour une.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Organiser des données et calculer des fréquences",
        "intro": "Reconnaître la population et le caractère, dépouiller une enquête, calculer des fréquences en fraction, en nombre décimal et en pourcentage.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Représenter des données et calculer une moyenne",
        "intro": "Lire un diagramme en barres, repérer un graphique trompeur, construire un diagramme circulaire, calculer et interpréter une moyenne.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
