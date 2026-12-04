# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Synthèse d'espèces chimiques » (physique-chimie Seconde, notion 506).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à V du cours (cours_508.txt) ; quiz _P[0:2], _P[1:3], _P[3:5].
Données différentes du cours, des exercices et de la fiche : linalol de la lavande (1 % d'huile, 30 % de linalol) ;
huile essentielle de girofle ; pictogrammes corrosif, comburant, environnement, gaz sous pression ; toluène ; déchets à
l'évier ; butanoate d'éthyle (25,0 mL, 22,0 g ; mélanges 0,20/0,10, 0,15/0,40, 0,30/0,30, 0,05/0,50) ; montage à
reflux de bas en haut ; acide cinnamique filtré sous vide ; plaque P et R ; camphre (175 °C) ; R_f 4,8 / 7,5 ;
programme D = 7,0, taches 2,1 et 4,9.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_506", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 506,
    "titre": "Synthèse d’espèces chimiques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : origine des espèces, sécurité
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le linalol de la lavande",
        "partie": _P[0],
        "enonce": r"Le linalol donne son parfum à la lavande, dont on peut l'extraire. On le fabrique aussi en usine, par une transformation chimique, pour les parfums et les lessives. Le linalol fabriqué en usine est une espèce :",
        "choix": [
            "synthétique, identique au linalol de la lavande",
            "naturelle, puisqu'il existe dans la lavande",
            "artificielle, puisqu'il est fabriqué en usine",
            "synthétique, d'odeur différente de celle du linalol de la lavande",
        ],
        "bonne": 0,
        "explication": r"""1. **Chercher son origine** : il est fabriqué par une transformation chimique : c'est une espèce synthétique (figure).
2. **Existe-t-il dans la nature ?** Oui, dans la lavande : il n'est donc pas artificiel.
3. **Conclure** : même formule, mêmes propriétés, même odeur : c'est la même espèce que le linalol extrait de la lavande.

::: resultat
Une espèce synthétique, identique au linalol de la lavande.
:::

::: attention Erreur fréquente
Confondre « synthétique » et « artificielle » : une espèce artificielle n'existe pas dans la nature ; le linalol, lui, existe dans la lavande.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Naturel et danger",
        "partie": _P[0],
        "enonce": r"L'huile essentielle de clou de girofle, extraite d'une plante, ne présente aucun danger puisqu'elle est naturelle.",
        "reponse": False,
        "explication": r"""1. **Naturel ne veut pas dire sans danger** : les propriétés d'une espèce ne dépendent pas de son origine, naturelle ou synthétique.
2. **Lire l'étiquette** : le flacon porte le point d'exclamation : l'huile est irritante pour la peau et les yeux (figure).
3. **Conclure** : on la manipule avec précaution, sans l'appliquer pure sur la peau.

::: resultat
Faux : une espèce naturelle peut être dangereuse ; l'huile de girofle est irritante.
:::

::: attention Erreur fréquente
Juger la dangerosité d'un produit à son origine : seuls ses pictogrammes et ses propriétés comptent.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Extraire ou synthétiser ?",
        "partie": _P[0],
        "enonce": r"Les fleurs de lavande contiennent environ $1$ % (en masse) d'huile essentielle, elle-même formée d'environ $30$ % de linalol. Quelle masse de fleurs faudrait-il distiller pour obtenir $1{,}0$ kg de linalol, en kilogrammes ?",
        "nature": "nombre",
        "reponses": ["333"],
        "acceptees": ["333", "330", "333,3", "3,3×10^2"],
        "refusees": ["3,3", "0,003", "33", "100"],
        "tolerance": 4,
        "unite": "kg",
        "placeholder": "masse",
        "explication": r"""1. **La masse d'huile** : le linalol en représente $30$ % ; il faut $\dfrac{1{,}0}{0{,}30} = 3{,}3$ kg d'huile essentielle.
2. **La masse de fleurs** : l'huile représente $1$ % des fleurs ; il faut $\dfrac{3{,}3}{0{,}010} \approx 3{,}3 \times 10^{2}$ kg de fleurs (figure).
3. **Interpréter** : plus de $300$ kg de fleurs pour $1$ kg de linalol ; la synthèse évite de cultiver d'immenses surfaces.

::: resultat
Il faudrait environ $3{,}3 \times 10^{2}$ kg, soit près de $333$ kg de fleurs.
:::

::: attention Erreur fréquente
Multiplier par les pourcentages : $1{,}0 \times 0{,}01 \times 0{,}30 = 0{,}003$ kg est la masse de linalol contenue dans $1$ kg de fleurs, pas la masse de fleurs nécessaire.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre autres pictogrammes",
        "partie": _P[1],
        "enonce": r"Associer chaque pictogramme de la figure à sa signification.",
        "figure": "a4_enonce",
        "gauche": ["pictogramme 1", "pictogramme 2", "pictogramme 3", "pictogramme 4"],
        "droite": [
            "corrosif : ronge la peau et les métaux",
            "comburant : entretient une combustion",
            "dangereux pour l'environnement",
            "gaz sous pression : peut exploser s'il est chauffé",
        ],
        "explication": r"""1. **Pictogramme 1** : un liquide qui ronge une surface et une main : corrosif (figure).
2. **Pictogrammes 2 et 3** : une flamme au-dessus d'un cercle : comburant, il entretient une combustion ; un arbre mort et un poisson mort : dangereux pour l'environnement.
3. **Pictogramme 4** : une bouteille de gaz : gaz sous pression, qui peut exploser sous l'effet de la chaleur.

::: resultat
1 → corrosif ; 2 → comburant ; 3 → dangereux pour l'environnement ; 4 → gaz sous pression.
:::

::: attention Erreur fréquente
Confondre « comburant » (flamme au-dessus d'un cercle) et « inflammable » (flamme posée sur un trait) : un comburant ne brûle pas lui-même, il entretient la combustion d'autres espèces.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'étiquette du toluène",
        "partie": _P[1],
        "enonce": r"L'étiquette d'un flacon de toluène, un solvant, porte les trois pictogrammes de la figure. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            "Il faut éloigner toute flamme et toute source de chaleur.",
            "Sans tête de mort sur l'étiquette, on peut se passer de gants.",
            "On le manipule sous la hotte pour ne pas respirer ses vapeurs.",
            "On peut le sentir au-dessus du flacon pour le reconnaître.",
            "La silhouette étoilée signale un danger grave pour la santé, parfois à long terme.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La flamme** : le toluène est inflammable : aucune flamme ni source de chaleur à proximité (vrai).
2. **Le point d'exclamation et la silhouette étoilée** : produit nocif ou irritant, et danger grave, parfois à long terme (vrai) : gants, lunettes et hotte (vrai) ; l'absence de tête de mort ne dispense pas des gants (faux) (figure).
3. **Les réflexes** : on ne sent jamais un produit au-dessus du flacon (faux).

::: resultat
Vraies : éloigner toute flamme ; manipuler sous la hotte ; la silhouette étoilée signale un danger grave pour la santé.
:::

::: attention Erreur fréquente
Croire que seuls les produits marqués d'une tête de mort sont dangereux : chaque pictogramme impose ses propres précautions.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : sécurité, étapes d'une synthèse
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Pourquoi chauffer ?",
        "partie": _P[2],
        "enonce": r"Lors d'une synthèse, pourquoi chauffe-t-on le mélange réactionnel ?",
        "choix": [
            "pour que la transformation soit plus rapide",
            "pour obtenir plus de produit que le réactif limitant ne le permet",
            "pour évaporer le produit au fur et à mesure",
            "pour détruire les espèces spectatrices",
        ],
        "bonne": 0,
        "explication": r"""1. **Un facteur cinétique** : plus la température est élevée, plus la transformation est rapide (figure).
2. **La quantité finale** : elle est fixée par le réactif limitant ; chauffer ne la change pas, on l'atteint seulement plus vite.
3. **Sans perte** : le montage à reflux évite que les espèces s'évaporent pendant le chauffage.

::: resultat
On chauffe pour que la transformation soit plus rapide.
:::

::: attention Erreur fréquente
Croire qu'en chauffant on obtient davantage de produit : on obtient la même quantité, mais en beaucoup moins de temps.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les déchets",
        "partie": _P[1],
        "enonce": r"En fin de séance, on peut vider à l'évier quelques millilitres de solvant organique, à condition de faire couler beaucoup d'eau.",
        "reponse": False,
        "explication": r"""1. **La règle** : les déchets vont dans les bidons de récupération prévus, jamais à l'évier (figure).
2. **Pourquoi** : beaucoup de solvants sont dangereux pour l'environnement ; l'eau les dilue mais ne les fait pas disparaître.
3. **Conclure** : on verse les restes dans le bidon adapté, celui des solvants organiques.

::: resultat
Faux : un solvant organique se jette dans un bidon de récupération, jamais à l'évier.
:::

::: attention Erreur fréquente
Croire que la dilution rend un produit inoffensif : la quantité rejetée dans les eaux reste la même.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La densité du produit",
        "partie": _P[2],
        "enonce": r"Après la synthèse du butanoate d'éthyle, à l'odeur d'ananas, on recueille ce liquide : $25{,}0$ mL ont une masse de $22{,}0$ g. Calculer sa densité. Donnée : masse volumique de l'eau $1{,}00$ g/mL.",
        "nature": "nombre",
        "reponses": ["0,88"],
        "acceptees": ["0,88", "0,880"],
        "refusees": ["1,14", "880", "22"],
        "tolerance": 0.005,
        "unite": "",
        "placeholder": "densité",
        "explication": r"""1. **La masse volumique** : $\rho = \dfrac{m}{V} = \dfrac{22{,}0}{25{,}0} = 0{,}880$ g/mL.
2. **La densité** : $d = \dfrac{\rho}{\rho_{eau}} = \dfrac{0{,}880}{1{,}00} = 0{,}88$, sans unité (figure).
3. **Interpréter** : $d < 1$ : dans une ampoule à décanter, le butanoate d'éthyle formerait la phase située au-dessus de l'eau.

::: resultat
$d = 0{,}88$.
:::

::: attention Erreur fréquente
Diviser le volume par la masse : $\dfrac{25{,}0}{22{,}0} = 1{,}14$ ; la masse volumique est la masse divisée par le volume.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Monter un reflux",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre, de bas en haut, les éléments d'un montage à reflux.",
        "etapes": [
            "le support élévateur",
            "le chauffe-ballon",
            "le ballon, avec le mélange et la pierre ponce",
            "le réfrigérant à eau",
            "l'extrémité du haut, laissée ouverte",
        ],
        "explication": r"""1. **En bas** : le support élévateur, qui permet de retirer très vite le chauffage, puis le chauffe-ballon (figure).
2. **Au milieu** : le ballon, rempli au plus à moitié, avec quelques grains de pierre ponce.
3. **En haut** : le réfrigérant, l'eau entrant par le bas et sortant par le haut, et son extrémité laissée ouverte.

::: resultat
Support élévateur, chauffe-ballon, ballon, réfrigérant, extrémité ouverte.
:::

::: attention Erreur fréquente
Oublier le support élévateur ou le placer ailleurs : il est tout en bas, pour pouvoir abaisser le chauffe-ballon d'un geste en cas de problème.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Filtrer sous vide",
        "partie": _P[2],
        "enonce": r"À la fin d'une synthèse, des cristaux d'acide cinnamique se sont formés dans le mélange refroidi. On les isole par filtration sous vide sur un entonnoir Büchner. Cocher les affirmations vraies.",
        "choix": [
            "La filtration sous vide est plus rapide qu'une filtration simple.",
            "Le liquide recueilli dans la fiole à vide est le filtrat.",
            "On lave les cristaux à l'eau chaude, qui entraîne mieux les impuretés.",
            "Après le lavage, on sèche les cristaux à l'étuve.",
            "Le produit synthétisé se trouve dans la fiole à vide.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La filtration sous vide** : la trompe à eau aspire le liquide : la filtration est plus rapide et le solide plus sec (vrai) ; le liquide recueilli est le filtrat (vrai) (figure).
2. **Le produit** : les cristaux restent sur le papier filtre, pas dans la fiole (faux).
3. **La purification** : on lave à l'eau glacée, qui ne dissout pas le produit, moins soluble à froid (faux pour l'eau chaude), puis on sèche à l'étuve (vrai).

::: resultat
Vraies : la filtration sous vide est plus rapide ; le liquide de la fiole est le filtrat ; on sèche les cristaux à l'étuve.
:::

::: attention Erreur fréquente
Laver à l'eau chaude : le produit, plus soluble à chaud, se dissoudrait et partirait avec le filtrat.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : identification, quantité de produit
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un produit et sa référence",
        "partie": _P[3],
        "enonce": r"On analyse un produit synthétisé P par chromatographie, à côté de l'espèce attendue pure R (figure). Que peut-on conclure ?",
        "figure": "c1_enonce",
        "choix": [
            "P contient l'espèce attendue et semble pur",
            "P est un mélange de deux espèces",
            "P ne contient pas l'espèce attendue",
            "on ne peut rien conclure sans calculer les rapports frontaux",
        ],
        "bonne": 0,
        "explication": r"""1. **Compter les taches** : P ne donne qu'une tache : une seule espèce est séparée (figure).
2. **Comparer les hauteurs** : cette tache est à la même hauteur que celle de R : c'est la même espèce.
3. **Conclure** : P contient l'espèce attendue et semble pur ; sur une même plaque, comparer les hauteurs suffit.

::: resultat
P contient l'espèce attendue et semble pur.
:::

::: attention Erreur fréquente
Croire qu'il faut toujours calculer les rapports frontaux : sur une même plaque, deux taches à la même hauteur correspondent à la même espèce.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le camphre impur",
        "partie": _P[3],
        "enonce": r"Le camphre pur fond à $175$ °C. Un échantillon de camphre impur commence à fondre au-dessus de $175$ °C.",
        "reponse": False,
        "explication": r"""1. **La propriété** : un solide impur commence à fondre à une température plus basse que l'espèce pure (figure).
2. **Appliquer** : un camphre impur commence à fondre en dessous de $175$ °C.
3. **L'intérêt** : une fusion nette à $175$ °C, la valeur des tables, est un indice de pureté.

::: resultat
Faux : un camphre impur commence à fondre en dessous de $175$ °C.
:::

::: attention Erreur fréquente
Penser que les impuretés « retardent » la fusion : elles l'abaissent.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer un rapport frontal",
        "partie": _P[3],
        "enonce": r"Sur une plaque de chromatographie, le front de l'éluant est à $7{,}5$ cm de la ligne de dépôt et la tache du produit à $4{,}8$ cm (figure). Calculer le rapport frontal de cette tache.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["0,64"],
        "acceptees": ["0,64"],
        "refusees": ["1,56", "1,6", "0,48", "64"],
        "tolerance": 0.005,
        "unite": "",
        "placeholder": "rapport frontal",
        "explication": r"""1. **La relation** : $R_f = \dfrac{d}{D}$, avec $d$ la distance parcourue par la tache et $D$ celle de l'éluant, depuis la ligne de dépôt.
2. **Calculer** : $R_f = \dfrac{4{,}8}{7{,}5} = 0{,}64$ (figure).
3. **Contrôler** : un nombre sans unité, entre $0$ et $1$ ; on le compare à une référence mesurée dans les mêmes conditions.

::: resultat
$R_f = 0{,}64$.
:::

::: attention Erreur fréquente
Diviser $D$ par $d$ : on trouverait $1{,}56$, impossible pour un rapport frontal, toujours compris entre $0$ et $1$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le parfum d'ananas",
        "partie": _P[4],
        "enonce": r"On synthétise le butanoate d'éthyle à partir d'acide butanoïque et d'éthanol : $\mathrm{C_4H_8O_2 + C_2H_6O \rightarrow C_6H_{12}O_2 + H_2O}$. On suppose la transformation totale. Associer chaque mélange initial à la quantité maximale d'ester obtenue.",
        "gauche": [
            r"$0{,}20$ mol d'acide et $0{,}10$ mol d'éthanol",
            r"$0{,}15$ mol d'acide et $0{,}40$ mol d'éthanol",
            r"$0{,}30$ mol d'acide et $0{,}30$ mol d'éthanol",
            r"$0{,}05$ mol d'acide et $0{,}50$ mol d'éthanol",
        ],
        "droite": [r"$0{,}10$ mol", r"$0{,}15$ mol", r"$0{,}30$ mol", r"$0{,}05$ mol"],
        "explication": r"""1. **Les proportions** : tous les nombres stœchiométriques valent $1$ ; on compare directement les deux quantités.
2. **Le réactif limitant** : l'éthanol ($0{,}10$), l'acide ($0{,}15$), les deux à la fois ($0{,}30$, mélange stœchiométrique), l'acide ($0{,}05$) (figure).
3. **L'ester** : il s'en forme autant que de réactif limitant consommé : $0{,}10$ ; $0{,}15$ ; $0{,}30$ ; $0{,}05$ mol.

::: resultat
$0{,}20$ et $0{,}10$ → $0{,}10$ mol ; $0{,}15$ et $0{,}40$ → $0{,}15$ mol ; $0{,}30$ et $0{,}30$ → $0{,}30$ mol ; $0{,}05$ et $0{,}50$ → $0{,}05$ mol.
:::

::: attention Erreur fréquente
Prendre la quantité du réactif le plus abondant : c'est le réactif limitant qui fixe la quantité maximale de produit.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer à une référence en Python",
        "partie": _P[4],
        "enonce": r"""Pour contrôler un produit de synthèse, on mesure sur la plaque $D = 7{,}0$ cm et deux taches, à $2{,}1$ cm et $4{,}9$ cm. L'espèce attendue a un rapport frontal de $0{,}70$ dans les mêmes conditions.

```python
D = 7.0
ref = 0.7
for d in [2.1, 4.9]:
    Rf = round(d / D, 2)
    print(Rf, Rf == ref)
```

Cocher les affirmations vraies.""",
        "choix": [
            "Le programme affiche deux lignes.",
            "La première ligne affichée est `0.3 False`.",
            "Le produit est pur, puisqu'une de ses taches correspond à la référence.",
            "La tache à $4{,}9$ cm a le même rapport frontal que l'espèce attendue.",
            "Remplacer `D = 7.0` par `D = 70` donnerait les rapports frontaux en pourcentage.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La boucle** : deux distances, deux lignes (vrai) ; $2{,}1 / 7{,}0 = 0{,}3$ donne `0.3 False` (vrai), et $4{,}9 / 7{,}0 = 0{,}7$ donne `0.7 True` (figure).
2. **Interpréter** : la tache à $4{,}9$ cm a le rapport frontal de la référence (vrai) ; mais le produit donne deux taches, il n'est pas pur (faux).
3. **Le pourcentage** : diviser par $70$ donnerait des nombres dix fois plus petits, `0.03` et `0.07` ; un pourcentage s'obtient en multipliant par $100$ (faux).

::: resultat
Vraies : le programme affiche deux lignes ; la première est `0.3 False` ; la tache à $4{,}9$ cm a le rapport frontal de l'espèce attendue.
:::

::: attention Erreur fréquente
Conclure qu'un produit est pur dès qu'une de ses taches correspond à la référence : une espèce pure ne donne qu'une seule tache.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Origine des espèces et sécurité",
        "intro": "Naturel, synthétique ou artificiel, intérêt de la synthèse, pictogrammes et précautions.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Sécurité et étapes d'une synthèse",
        "intro": "Déchets, chauffage, montage à reflux, densité du produit et filtration sous vide.",
        "duree": 7,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Identification et quantité de produit",
        "intro": "Chromatographie, rapport frontal, température de fusion, réactif limitant et un programme Python.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
