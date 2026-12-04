# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Statistiques » (3e, notion 242).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:1] (effectifs et fréquences), _P[1:3] (moyenne, médiane et
étendue), _P[3:5] (représenter une série, tableur et comparaison).
Données différentes du cours, des exercices et de la fiche : frères et sœurs de 25 élèves ; 7 votants sur 25 ;
48 % de 75 personnes ; pointures 36 à 39 (3, 6, 7, 4) ; 150 viennoiseries (66, 57, 27) ; série 12 ; 5 ; 17 ; 8 ;
série 9 ; 2 ; 14 ; 5 ; 7 ; livres lus par 25 élèves ; temps de 7 coureurs ; 21 personnes sur 120 (natation) ; hauteurs de
40 plants ; tableur 2, 5, 9 et 6, 3, 1 ; tirs de Nora et Sacha ; visiteurs d'un musée (412 et 436).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_242", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 242,
    "titre": "Statistiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : effectifs et fréquences
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Population et caractère",
        "partie": _P[0],
        "enonce": r"On demande aux $25$ élèves d'une classe combien ils ont de frères et sœurs. Quel est le caractère étudié ?",
        "choix": [
            r"Le nombre de frères et sœurs.",
            r"Les $25$ élèves de la classe.",
            r"Le nombre $25$.",
            r"Le nombre d'élèves qui ont un frère.",
        ],
        "bonne": 0,
        "explication": r"""1. **La population** : c'est l'ensemble étudié, ici les $25$ élèves de la classe (figure).
2. **Le caractère** : c'est ce que l'on observe chez chaque élève, ici son nombre de frères et sœurs ($0$, $1$, $2$…).
3. **L'effectif total** : $N = 25$, le nombre d'observations ; ce n'est pas le caractère.

::: resultat
Le caractère étudié est le nombre de frères et sœurs.
:::

::: attention Erreur fréquente
Confondre la population (les élèves interrogés) et le caractère (ce qu'on leur demande).
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Calculer une fréquence",
        "partie": _P[0],
        "enonce": r"Sur $25$ votants, $7$ ont choisi le film A. Affirmation : « La fréquence du film A est $0{,}28$, soit $28\,\%$. »",
        "reponse": True,
        "explication": r"""1. **La formule** : fréquence $=$ effectif de la valeur $\div$ effectif total (figure).
2. **Calculer** : $\dfrac{7}{25} = 0{,}28$.
3. **En pourcentage** : $0{,}28 = \dfrac{28}{100} = 28\,\%$ ; l'affirmation est vraie.

::: resultat
Vrai : la fréquence du film A est $0{,}28$, soit $28\,\%$.
:::

::: attention Erreur fréquente
Diviser dans le mauvais sens ($25 \div 7 \approx 3{,}57$) : une fréquence est toujours comprise entre $0$ et $1$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "D'une fréquence à un effectif",
        "partie": _P[0],
        "enonce": r"Dans un sondage, $48\,\%$ des $75$ personnes interrogées préfèrent le train. Combien de personnes cela représente-t-il ?",
        "nature": "nombre",
        "reponses": ["36"],
        "acceptees": ["36"],
        "refusees": ["48", "27", "156,25"],
        "unite": "personnes",
        "placeholder": "effectif",
        "explication": r"""1. **Retourner la formule** : effectif $=$ fréquence $\times$ effectif total (figure).
2. **Calculer** : $0{,}48 \times 75 = 36$.
3. **Contrôler** : $\dfrac{36}{75} = 0{,}48 = 48\,\%$, et $36$ est un peu moins de la moitié de $75$.

::: resultat
$36$ personnes préfèrent le train.
:::

::: attention Erreur fréquente
Répondre $48$ : c'est un pourcentage, pas un nombre de personnes ; on prend $48\,\%$ **de** $75$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire un tableau d'effectifs",
        "partie": _P[0],
        "enonce": r"Le tableau de la figure donne les pointures de $20$ élèves. Associer chaque grandeur à sa valeur.",
        "figure": "a4_enonce",
        "gauche": [
            r"L'effectif de la pointure $38$",
            r"La fréquence de la pointure $37$",
            r"L'effectif cumulé de la pointure $38$",
            r"La fréquence de la pointure $39$, en pourcentage",
        ],
        "droite": [r"$7$", r"$0{,}3$", r"$16$", r"$20\,\%$"],
        "explication": r"""1. **Effectif** : on le lit sous la pointure, $7$ élèves chaussent du $38$ (figure).
2. **Fréquences** : pointure $37$, $\dfrac{6}{20} = 0{,}3$ ; pointure $39$, $\dfrac{4}{20} = 0{,}2 = 20\,\%$.
3. **Effectif cumulé** : on additionne de gauche à droite jusqu'à $38$ : $3 + 6 + 7 = 16$ élèves chaussent du $38$ ou moins.

::: resultat
Effectif de $38$ : $7$ ; fréquence de $37$ : $0{,}3$ ; effectif cumulé de $38$ : $16$ ; fréquence de $39$ : $20\,\%$.
:::

::: attention Erreur fréquente
Confondre effectif et effectif cumulé : l'effectif cumulé compte toutes les valeurs **inférieures ou égales**.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les ventes d'une boulangerie",
        "partie": _P[0],
        "enonce": r"Une boulangerie a vendu $150$ viennoiseries : $66$ croissants, $57$ pains au chocolat et d'autres viennoiseries. Cocher les affirmations vraies.",
        "choix": [
            r"Elle a vendu $27$ autres viennoiseries.",
            r"La fréquence des croissants est $0{,}44$.",
            r"Les pains au chocolat représentent $57\,\%$ des ventes.",
            r"La somme des trois fréquences vaut $1$.",
            r"Les croissants représentent plus de la moitié des ventes.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'effectif manquant** : $150 - 66 - 57 = 27$ autres viennoiseries (vrai) (figure).
2. **Les fréquences** : croissants $\dfrac{66}{150} = 0{,}44$ (vrai), soit $44\,\%$, moins de la moitié (faux) ; pains au chocolat $\dfrac{57}{150} = 0{,}38 = 38\,\%$, et non $57\,\%$ (faux).
3. **La somme** : $0{,}44 + 0{,}38 + 0{,}18 = 1$ ; c'est toujours le cas, car les effectifs ont pour somme l'effectif total (vrai).

::: resultat
Vraies : $27$ autres viennoiseries ; fréquence des croissants $0{,}44$ ; la somme des fréquences vaut $1$.
:::

::: attention Erreur fréquente
Prendre un effectif pour un pourcentage ($57$ pains $\to 57\,\%$) : ce n'est vrai que si l'effectif total vaut $100$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : moyenne, médiane et étendue
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une moyenne simple",
        "partie": _P[1],
        "enonce": r"Quelle est la moyenne de la série $12\ ;\ 5\ ;\ 17\ ;\ 8$ ?",
        "choix": [r"$10{,}5$", r"$10$", r"$12$", r"$42$"],
        "bonne": 0,
        "explication": r"""1. **Additionner les valeurs** : $12 + 5 + 17 + 8 = 42$ (figure).
2. **Diviser par le nombre de valeurs** : $\dfrac{42}{4} = 10{,}5$.
3. **Écarter les autres nombres** : $42$ est la somme, $10$ la médiane (moyenne de $8$ et $12$), $12$ l'étendue ($17 - 5$).

::: resultat
La moyenne de la série est $10{,}5$.
:::

::: attention Erreur fréquente
Oublier de diviser : la somme $42$ n'est pas la moyenne ; une moyenne est comprise entre la plus petite et la plus grande valeur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ranger avant la médiane",
        "partie": _P[2],
        "enonce": r"Affirmation : « La médiane de la série $9\ ;\ 2\ ;\ 14\ ;\ 5\ ;\ 7$ est $14$, la valeur du milieu. »",
        "reponse": False,
        "explication": r"""1. **Ranger la série** : $2\ ;\ 5\ ;\ 7\ ;\ 9\ ;\ 14$ (figure).
2. **Le rang** : $5$ valeurs, nombre impair ; la médiane est la valeur de rang $\dfrac{5 + 1}{2} = 3$.
3. **Lire** : la 3ᵉ valeur de la série rangée est $7$, et non $14$ ; l'affirmation est fausse.

::: resultat
Faux : la médiane est $7$.
:::

::: attention Erreur fréquente
Prendre la valeur du milieu de la série **non rangée** : on range toujours la série avant de chercher la médiane.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une moyenne pondérée",
        "partie": _P[1],
        "enonce": r"Le tableau de la figure donne le nombre de livres lus pendant l'été par les $25$ élèves d'une classe. Calculer le nombre moyen de livres lus.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["1,88"],
        "acceptees": ["1,88"],
        "refusees": ["2,2", "9,4", "47"],
        "unite": "livres",
        "placeholder": "moyenne",
        "explication": r"""1. **Multiplier chaque valeur par son effectif** : $0 \times 4 = 0$ ; $1 \times 6 = 6$ ; $2 \times 8 = 16$ ; $3 \times 5 = 15$ ; $5 \times 2 = 10$ (figure).
2. **Additionner** : $0 + 6 + 16 + 15 + 10 = 47$ livres au total.
3. **Diviser par l'effectif total** : $\dfrac{47}{25} = 1{,}88$ livre par élève.

::: resultat
Le nombre moyen de livres lus est $1{,}88$.
:::

::: attention Erreur fréquente
Faire la moyenne des valeurs sans les effectifs ($\dfrac{0 + 1 + 2 + 3 + 5}{5} = 2{,}2$) ou diviser $47$ par $5$ : on divise par le nombre d'**élèves**, $25$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une médiane avec les effectifs cumulés",
        "partie": _P[2],
        "enonce": r"Avec le même tableau (figure), ranger dans l'ordre les étapes de la recherche de la médiane du nombre de livres lus.",
        "figure": "b4_enonce",
        "etapes": [
            r"Calculer l'effectif total : $N = 25$, un nombre impair.",
            r"La médiane est la valeur de rang $\dfrac{25 + 1}{2} = 13$.",
            r"Calculer les effectifs cumulés : $4$ ; $10$ ; $18$ ; $23$ ; $25$.",
            r"Les élèves de rangs $11$ à $18$ ont lu $2$ livres, donc le 13ᵉ aussi.",
            r"La médiane vaut $2$ livres.",
        ],
        "explication": r"""1. **Le rang** : $N = 25$ est impair, la médiane est la 13ᵉ valeur de la série rangée (figure).
2. **Les effectifs cumulés** : $4$, $4 + 6 = 10$, $10 + 8 = 18$ ; les rangs $11$ à $18$ correspondent à $2$ livres.
3. **Conclure** : la 13ᵉ valeur est $2$ ; au moins la moitié des élèves ont lu $2$ livres ou moins.

::: resultat
$N = 25$ → rang $13$ → effectifs cumulés → le 13ᵉ élève a lu $2$ livres → médiane $2$.
:::

::: attention Erreur fréquente
Prendre l'effectif du milieu du tableau ($8$) pour la médiane : la médiane est une **valeur** du caractère (un nombre de livres), pas un effectif.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une valeur extrême",
        "partie": _P[2],
        "enonce": r"Sept coureurs ont terminé une course en $38$ ; $41$ ; $42$ ; $44$ ; $45$ ; $47$ et $79$ minutes. Cocher les affirmations vraies.",
        "choix": [
            r"La médiane est $44$ min.",
            r"La moyenne est $48$ min.",
            r"Plus de la moitié des coureurs ont un temps supérieur à la moyenne.",
            r"Si le dernier coureur avait mis $59$ min, la médiane ne changerait pas.",
            r"L'étendue est $79$ min.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Médiane et étendue** : la série est rangée ; $7$ valeurs, la 4ᵉ est $44$ min (vrai) ; l'étendue vaut $79 - 38 = 41$ min, pas $79$ (faux) (figure).
2. **Moyenne** : $\dfrac{38 + 41 + 42 + 44 + 45 + 47 + 79}{7} = \dfrac{336}{7} = 48$ min (vrai) ; un seul coureur, celui de $79$ min, dépasse $48$ min (faux).
3. **Valeur extrême** : avec $59$ min au lieu de $79$, la 4ᵉ valeur reste $44$ (vrai), mais la moyenne descendrait à $\dfrac{316}{7} \approx 45{,}1$ min.

::: resultat
Vraies : la médiane est $44$ min ; la moyenne est $48$ min ; avec $59$ min, la médiane ne changerait pas.
:::

::: attention Erreur fréquente
Croire que la moyenne partage la série en deux moitiés : c'est le rôle de la médiane ; une valeur extrême tire la moyenne, pas la médiane.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : représenter, tableur, comparer
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'angle d'un secteur",
        "partie": _P[3],
        "enonce": r"Sur $120$ personnes interrogées, $21$ préfèrent la natation. Dans un diagramme circulaire, quel est l'angle du secteur « natation » ?",
        "choix": [r"$63^\circ$", r"$21^\circ$", r"$17{,}5^\circ$", r"$3^\circ$"],
        "bonne": 0,
        "explication": r"""1. **La fréquence** : $\dfrac{21}{120} = 0{,}175$, soit $17{,}5\,\%$ (figure).
2. **L'angle** : angle $= 360^\circ \times$ fréquence $= 360^\circ \times 0{,}175 = 63^\circ$.
3. **Contrôler** : $120$ personnes se partagent $360^\circ$, soit $3^\circ$ par personne, et $21 \times 3^\circ = 63^\circ$.

::: resultat
Le secteur « natation » mesure $63^\circ$.
:::

::: attention Erreur fréquente
Prendre le pourcentage ($17{,}5$) ou l'effectif ($21$) pour l'angle : le disque entier mesure $360^\circ$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire un histogramme",
        "partie": _P[3],
        "enonce": r"L'histogramme de la figure donne les hauteurs de $40$ plants de tomates. Affirmation : « $20$ plants mesurent au moins $30$ cm. »",
        "figure": "c2_enonce",
        "reponse": True,
        "explication": r"""1. **Repérer les classes** : « au moins $30$ cm » regroupe les classes $[30\ ;\ 40[$ et $[40\ ;\ 50[$ (figure).
2. **Lire les effectifs** : $12$ plants dans $[30\ ;\ 40[$ et $8$ dans $[40\ ;\ 50[$.
3. **Additionner** : $12 + 8 = 20$ ; l'affirmation est vraie, c'est la moitié des $40$ plants.

::: resultat
Vrai : $12 + 8 = 20$ plants mesurent au moins $30$ cm.
:::

::: attention Erreur fréquente
Compter la classe $[20\ ;\ 30[$ : elle s'arrête **avant** $30$ cm, ses plants mesurent moins de $30$ cm.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une formule de tableur",
        "partie": _P[4],
        "enonce": r"Dans la feuille de calcul de la figure, quel nombre affiche la formule `=SOMMEPROD(A2:A4;B2:B4)/SOMME(B2:B4)` ?",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["3,6"],
        "acceptees": ["3,6"],
        "refusees": ["5,33", "36", "12"],
        "unite": "",
        "placeholder": "résultat",
        "explication": r"""1. **SOMMEPROD** : elle multiplie les cases deux à deux puis additionne : $2 \times 6 + 5 \times 3 + 9 \times 1 = 12 + 15 + 9 = 36$ (figure).
2. **SOMME** : $6 + 3 + 1 = 10$, l'effectif total.
3. **Le quotient** : $\dfrac{36}{10} = 3{,}6$, la moyenne pondérée de la série.

::: resultat
La formule affiche $3{,}6$.
:::

::: attention Erreur fréquente
Calculer la moyenne des trois valeurs ($16 \div 3 \approx 5{,}33$) : c'est ce que donnerait `=MOYENNE(A2:A4)`, qui oublie les effectifs.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer deux séries de tirs",
        "partie": _P[4],
        "enonce": r"À l'arc, Nora a marqué $7$ ; $8$ ; $8$ ; $9$ ; $8$ points et Sacha $4$ ; $10$ ; $9$ ; $10$ ; $7$ points. Ranger dans l'ordre les étapes de la comparaison.",
        "etapes": [
            r"Calculer les moyennes : $8$ points pour Nora, $8$ points pour Sacha.",
            r"Les moyennes sont égales : elles ne suffisent pas à départager.",
            r"Calculer les étendues : $9 - 7 = 2$ pour Nora, $10 - 4 = 6$ pour Sacha.",
            r"Comparer : les scores de Nora sont beaucoup moins dispersés.",
            r"Conclure : Nora est la plus régulière.",
        ],
        "explication": r"""1. **Un indicateur de position** : Nora $\dfrac{40}{5} = 8$, Sacha $\dfrac{40}{5} = 8$ ; même moyenne (figure).
2. **Un indicateur de dispersion** : étendue $2$ pour Nora, $6$ pour Sacha.
3. **Conclure** : à moyenne égale, la plus petite étendue désigne la série la plus régulière, celle de Nora.

::: resultat
Moyennes → égalité → étendues → comparaison → Nora est la plus régulière.
:::

::: attention Erreur fréquente
Conclure sur la moyenne seule : deux séries de même moyenne peuvent être très différentes ; on regarde aussi la dispersion.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un graphique trompeur",
        "partie": _P[4],
        "enonce": r"Le diagramme de la figure présente le nombre de visiteurs d'un musée : $412$ le samedi et $436$ le dimanche. Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"Sur le diagramme, la barre du dimanche paraît trois fois plus haute que celle du samedi.",
            r"Il y a eu trois fois plus de visiteurs le dimanche que le samedi.",
            r"Le dimanche, il y a eu $24$ visiteurs de plus que le samedi.",
            r"La hausse est d'environ $6\,\%$.",
            r"Avec un axe vertical commençant à $0$, les deux barres paraîtraient très différentes.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **L'axe vertical commence à $400$** : les barres montent de $12$ et de $36$ au-dessus de $400$, d'où une barre trois fois plus haute (vrai) (figure).
2. **Les vrais nombres** : $436 - 412 = 24$ visiteurs de plus (vrai) ; $\dfrac{24}{412} \approx 0{,}058$, une hausse d'environ $6\,\%$ (vrai), loin d'un triplement (faux).
3. **Avec un axe partant de $0$** : les barres de $412$ et $436$ auraient presque la même hauteur (faux).

::: resultat
Vraies : la barre du dimanche paraît trois fois plus haute ; il y a eu $24$ visiteurs de plus ; la hausse est d'environ $6\,\%$.
:::

::: attention Erreur fréquente
Comparer les hauteurs des barres sans lire l'axe : un axe qui ne commence pas à $0$ exagère les différences.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Effectifs et fréquences",
        "intro": "Utiliser le vocabulaire des statistiques, calculer des fréquences et des effectifs cumulés.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Moyenne, médiane et étendue",
        "intro": "Calculer une moyenne simple ou pondérée, une médiane et une étendue, et les interpréter.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Diagrammes, tableur et comparaison",
        "intro": "Lire et construire des diagrammes, utiliser un tableur et comparer deux séries avec un regard critique.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
