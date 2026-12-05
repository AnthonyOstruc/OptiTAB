# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les ions et le pH » (physique-chimie 3e, notion 520).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (ions, solutions ioniques),
_P[2:4] (pH, mesure), _P[4:6] (tests, sécurité).
Données différentes du cours (Na+, Cu2+, Cl-, O2-, Fe3+, Mg2+, sulfate et chlorure de cuivre, eau minérale,
vinaigre, lait, eau de mer, eau de Javel, citron, cola, sang, suc gastrique, piscine, chou rouge, eau du robinet,
déboucheur) et des exercices (lithium, limonade, tubes A à D, solution S, piscine, Fe2+, Fe3+, Ca2+, O2-, océans,
eau minérale, bouilloire, aquarium, déboucheur) : ion potassium K+, ion fluorure F-, ion aluminium Al3+,
ions Ag+, Zn2+, Br-, S2-, chlorure d'aluminium ; jus de tomate, café et jus d'orange, lessive, jus de raisin,
myrtilles ; source, bouillie bordelaise, puits, anti-mousse, eau calcaire, pictogramme, sol chaulé.
Épreuve : l'acide chlorhydrique du laboratoire (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_520", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 520,
    "titre": "Les ions et le pH",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : ions et solutions ioniques
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’ion potassium",
        "partie": _P[0],
        "enonce": r"L’ion potassium $\text{K}^{+}$ s’est formé à partir d’un atome de potassium. Que s’est-il passé ?",
        "choix": [
            r"L’atome a perdu un électron.",
            r"L’atome a gagné un électron.",
            r"L’atome a gagné un proton.",
            r"L’atome a perdu un proton.",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire la charge** : $+$ en exposant, sans chiffre, signifie une charge positive (figure).
2. **Interpréter** : un ion positif a **perdu** des électrons ; le chiffre $1$ ne s’écrit pas, il en a perdu un seul.
3. **Les protons ne bougent jamais** : le noyau de l’ion est celui de l’atome de potassium.

::: resultat
L’atome de potassium a perdu un électron pour devenir l’ion $\text{K}^{+}$.
:::

::: attention Erreur fréquente
Dire que l’ion a « gagné une charge $+$ », donc un proton : c’est la perte d’un électron qui laisse un excès de charge positive.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L’ion fluorure",
        "partie": _P[0],
        "enonce": r"Le fluor a pour numéro atomique $Z = 9$. Affirmation : « L’ion fluorure $\text{F}^{-}$ possède un proton de moins que l’atome de fluor. »",
        "reponse": False,
        "explication": r"""1. **Lire la charge** : $-$ signifie que l’atome a **gagné** $1$ électron (figure).
2. **Le noyau ne change pas** : l’ion garde $9$ protons, comme l’atome.
3. **Comparer** : l’ion a $9$ protons et $9 + 1 = 10$ électrons ; ce sont les électrons qui changent, l’affirmation est fausse.

::: resultat
Faux : l’ion $\text{F}^{-}$ a toujours $9$ protons ; il a un électron de plus ($10$).
:::

::: attention Erreur fréquente
Expliquer le signe $-$ par la perte d’un proton : un ion se forme toujours par perte ou gain d’électrons.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les électrons de l’ion aluminium",
        "partie": _P[0],
        "enonce": r"L’aluminium a pour numéro atomique $Z = 13$. Combien d’électrons l’ion aluminium $\text{Al}^{3+}$ possède-t-il ?",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["16", "13", "3", "12"],
        "placeholder": "nombre d’électrons",
        "explication": r"""1. **Partir de l’atome neutre** : $Z = 13$, donc $13$ protons et $13$ électrons (figure).
2. **Lire la charge** $3+$ : l’atome a perdu $3$ électrons.
3. **Calculer** : $13 - 3 = 10$ électrons ; vérification : $+13\,e - 10\,e = +3\,e$.

::: resultat
L’ion $\text{Al}^{3+}$ possède $10$ électrons.
:::

::: attention Erreur fréquente
Ajouter les $3$ charges ($13 + 3 = 16$) : un ion positif a perdu des électrons, on les retire.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire quatre formules d’ions",
        "partie": _P[0],
        "enonce": r"Associer chaque ion à ce qui est arrivé à l’atome dont il provient.",
        "gauche": [r"$\text{Ag}^{+}$ (ion argent)", r"$\text{Zn}^{2+}$ (ion zinc)", r"$\text{Br}^{-}$ (ion bromure)", r"$\text{S}^{2-}$ (ion sulfure)"],
        "droite": [r"Il a perdu $1$ électron.", r"Il a perdu $2$ électrons.", r"Il a gagné $1$ électron.", r"Il a gagné $2$ électrons."],
        "explication": r"""1. **Le signe** : $+$ pour des électrons perdus, $-$ pour des électrons gagnés (figure).
2. **Le chiffre** devant le signe donne le nombre d’électrons ; sans chiffre, il vaut $1$.
3. **Associer** : $\text{Ag}^{+}$ perdu $1$ ; $\text{Zn}^{2+}$ perdu $2$ ; $\text{Br}^{-}$ gagné $1$ ; $\text{S}^{2-}$ gagné $2$.

::: resultat
$\text{Ag}^{+}$ : perdu $1$ électron ; $\text{Zn}^{2+}$ : perdu $2$ ; $\text{Br}^{-}$ : gagné $1$ ; $\text{S}^{2-}$ : gagné $2$.
:::

::: attention Erreur fréquente
Inverser le sens : un ion positif a perdu des électrons (charges négatives), il n’en a pas gagné.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le chlorure d’aluminium",
        "partie": _P[1],
        "enonce": r"Une solution de chlorure d’aluminium contient des ions aluminium $\text{Al}^{3+}$ et des ions chlorure $\text{Cl}^{-}$. Cocher les affirmations justes.",
        "choix": [
            r"Elle contient trois fois plus d’ions $\text{Cl}^{-}$ que d’ions $\text{Al}^{3+}$.",
            r"Elle contient autant d’ions $\text{Cl}^{-}$ que d’ions $\text{Al}^{3+}$.",
            r"Elle est électriquement neutre.",
            r"Elle porte une charge positive, car chaque ion $\text{Al}^{3+}$ a $3$ charges $+$.",
            r"On peut noter ce composé $\text{AlCl}_3$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Une solution ionique est neutre** : il y a autant de charges $+$ que de charges $-$ (figure).
2. **Compenser** les $3$ charges $+$ d’un ion $\text{Al}^{3+}$ : il faut $3$ ions $\text{Cl}^{-}$ ; il y a donc trois fois plus d’ions chlorure.
3. **La formule** : $1$ aluminium pour $3$ chlorures, d’où $\text{AlCl}_3$ ; la solution n’est pas chargée.

::: resultat
Vraies : trois fois plus d’ions $\text{Cl}^{-}$ ; solution électriquement neutre ; formule $\text{AlCl}_3$.
:::

::: attention Erreur fréquente
Mettre autant d’ions de chaque sorte : on égalise les charges, pas le nombre d’ions.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : pH et mesure
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le jus de tomate",
        "partie": _P[2],
        "enonce": r"Le jus de tomate a un pH d’environ $4{,}2$. Comment est cette solution ?",
        "choix": [r"Acide.", r"Neutre.", r"Basique.", r"On ne peut rien dire sans connaître sa couleur."],
        "bonne": 0,
        "explication": r"""1. **Lire le pH** : $4{,}2$ (figure).
2. **Comparer à $7$** : $4{,}2 < 7$.
3. **Conclure** : un pH inférieur à $7$ correspond à une solution acide.

::: resultat
pH $= 4{,}2 < 7$ : le jus de tomate est acide.
:::

::: attention Erreur fréquente
Croire qu’il faut un pH très petit pour être acide : toute valeur inférieure à $7$ correspond à une solution acide.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Café ou jus d’orange ?",
        "partie": _P[2],
        "enonce": r"Le café a un pH d’environ $5{,}0$ et le jus d’orange un pH d’environ $3{,}5$. Affirmation : « Le jus d’orange est plus acide que le café. »",
        "reponse": True,
        "explication": r"""1. **Vérifier** que les deux sont acides : $5{,}0 < 7$ et $3{,}5 < 7$ (figure).
2. **Comparer les pH** : la solution la plus acide a le pH le plus petit, donc le plus d’ions $\text{H}^{+}$.
3. **Conclure** : $3{,}5 < 5{,}0$, le jus d’orange est plus acide ; l’affirmation est vraie.

::: resultat
Vrai : $3{,}5 < 5{,}0$, le jus d’orange est plus acide que le café.
:::

::: attention Erreur fréquente
Croire que le plus grand pH est le plus acide : plus le pH est petit, plus la solution est acide.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Une lessive",
        "partie": _P[2],
        "enonce": r"Une solution de lessive a un pH de $10{,}5$. Cocher les affirmations justes.",
        "choix": [
            r"Elle est basique.",
            r"Elle contient plus d’ions $\text{HO}^{-}$ que d’ions $\text{H}^{+}$.",
            r"Elle contient plus d’ions $\text{H}^{+}$ que d’ions $\text{HO}^{-}$.",
            r"Si on la dilue avec beaucoup d’eau, son pH devient inférieur à $7$.",
            r"Si on la dilue, son pH diminue en se rapprochant de $7$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Comparer à $7$** : $10{,}5 > 7$, la lessive est basique (figure).
2. **Les ions** : une solution basique contient plus d’ions hydroxyde $\text{HO}^{-}$ que d’ions $\text{H}^{+}$.
3. **La dilution** : ajouter de l’eau fait diminuer le pH d’une base vers $7$, sans jamais descendre en dessous ; elle ne devient pas acide.

::: resultat
Vraies : basique ; plus d’ions $\text{HO}^{-}$ que d’ions $\text{H}^{+}$ ; diluée, son pH diminue vers $7$.
:::

::: attention Erreur fréquente
Penser qu’une base très diluée finit par devenir acide : le pH s’approche de $7$ sans le franchir.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Mesurer le pH d’un jus de raisin",
        "partie": _P[3],
        "enonce": r"On veut mesurer le pH d’un jus de raisin avec du papier pH. Remettre les étapes dans l’ordre.",
        "etapes": [
            r"Poser un petit morceau de papier pH sur une soucoupe propre.",
            r"Plonger une tige de verre propre dans le jus de raisin.",
            r"Déposer une goutte de jus sur le papier pH avec la tige.",
            r"Comparer la couleur du papier à l’échelle de teintes de la boîte.",
            r"Rincer la tige de verre à l’eau distillée.",
        ],
        "explication": r"""1. **Préparer** : le papier pH est posé sur une soucoupe propre, jamais trempé dans le récipient (figure).
2. **Prélever et déposer** : une goutte prise avec une tige de verre propre est déposée sur le papier.
3. **Lire, puis ranger** : on compare la teinte à l’échelle de la boîte, puis on rince la tige avant une autre mesure.

::: resultat
Papier sur la soucoupe, tige dans le jus, goutte sur le papier, comparaison à l’échelle de teintes, rinçage de la tige.
:::

::: attention Erreur fréquente
Tremper le papier pH dans le jus : on pollue le liquide avec l’indicateur et on fausse les mesures suivantes.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Le pH des myrtilles",
        "partie": _P[3],
        "enonce": r"Pour ses myrtilles, un jardinier doit garder la terre à un pH compris entre $4{,}5$ et $5{,}5$. Quel outil choisir pour vérifier ce pH ?",
        "choix": [
            r"Un pH-mètre, qui donne le pH au dixième près.",
            r"Du papier pH, qui donne le pH au dixième près.",
            r"Du jus de chou rouge, qui donne la valeur exacte du pH.",
            r"Du nitrate d’argent, qui réagit avec les acides.",
        ],
        "bonne": 0,
        "explication": r"""1. **La plage à vérifier** est étroite : de $4{,}5$ à $5{,}5$, une seule unité de pH (figure).
2. **Le papier pH** ne donne le pH qu’à une unité près, un indicateur coloré seulement une zone : trop imprécis ici.
3. **Le pH-mètre** mesure au dixième près : il permet de savoir si la terre est dans la plage. Le nitrate d’argent sert à tester les ions chlorure.

::: resultat
Il faut un pH-mètre, précis au dixième.
:::

::: attention Erreur fréquente
Choisir le papier pH pour une plage étroite : il dit « acide » ou « basique », pas $4{,}8$ ou $5{,}6$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : tests et sécurité
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Chercher des ions chlorure",
        "partie": _P[4],
        "enonce": r"Pour savoir si l’eau d’une source contient des ions chlorure, quel réactif faut-il verser dans un petit prélèvement ?",
        "choix": [r"Du nitrate d’argent.", r"De la soude.", r"De l’oxalate d’ammonium.", r"De l’eau distillée."],
        "bonne": 0,
        "explication": r"""1. **Le test des ions chlorure** utilise le nitrate d’argent (figure).
2. **Le résultat positif** : un précipité blanc qui noircit à la lumière.
3. **Les autres réactifs** : la soude met en évidence les ions cuivre et fer, l’oxalate d’ammonium les ions calcium.

::: resultat
On verse du nitrate d’argent dans un petit prélèvement.
:::

::: attention Erreur fréquente
Utiliser la soude pour chercher les ions chlorure : elle réagit avec les ions métalliques (cuivre, fer), pas avec $\text{Cl}^{-}$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre précipités",
        "partie": _P[4],
        "enonce": r"Associer chaque observation à l’ion qu’elle révèle.",
        "gauche": [
            r"Bouillie bordelaise (traitement de la vigne) + soude : précipité bleu.",
            r"Eau d’un puits + soude : précipité couleur rouille.",
            r"Anti-mousse pour gazon dissous dans l’eau + soude : précipité vert.",
            r"Eau calcaire + oxalate d’ammonium : précipité blanc.",
        ],
        "droite": [r"Ion cuivre $\text{Cu}^{2+}$", r"Ion fer III $\text{Fe}^{3+}$", r"Ion fer II $\text{Fe}^{2+}$", r"Ion calcium $\text{Ca}^{2+}$"],
        "explication": r"""1. **Avec la soude**, la couleur du précipité désigne l’ion : bleu pour le cuivre, vert pour le fer II, rouille pour le fer III (figure).
2. **Avec l’oxalate d’ammonium**, un précipité blanc révèle l’ion calcium.
3. **Associer** : bouillie bordelaise, $\text{Cu}^{2+}$ ; puits, $\text{Fe}^{3+}$ ; anti-mousse, $\text{Fe}^{2+}$ ; eau calcaire, $\text{Ca}^{2+}$.

::: resultat
Bleu : $\text{Cu}^{2+}$ ; rouille : $\text{Fe}^{3+}$ ; vert : $\text{Fe}^{2+}$ ; blanc avec l’oxalate : $\text{Ca}^{2+}$.
:::

::: attention Erreur fréquente
Confondre fer II et fer III : vert pour $\text{Fe}^{2+}$, rouille pour $\text{Fe}^{3+}$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une solution bleue",
        "partie": _P[4],
        "enonce": r"Une solution inconnue est bleue. Affirmation : « Sa couleur bleue suffit pour affirmer qu’elle contient des ions cuivre $\text{Cu}^{2+}$. »",
        "reponse": False,
        "explication": r"""1. **La couleur d’une solution** est un indice, pas une preuve : d’autres espèces peuvent colorer l’eau en bleu (figure).
2. **La preuve** est un test : quelques gouttes de soude dans un prélèvement ; un précipité bleu confirme les ions $\text{Cu}^{2+}$.
3. **Conclure** : on ne conclut jamais sur un ion à partir de la seule couleur ; l’affirmation est fausse.

::: resultat
Faux : il faut un test (soude, précipité bleu) pour affirmer la présence d’ions $\text{Cu}^{2+}$.
:::

::: attention Erreur fréquente
Confondre la couleur de la solution et celle du précipité : c’est le solide formé avec le réactif qui identifie l’ion.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Lire un pictogramme",
        "partie": _P[5],
        "enonce": r"Un flacon porte ce pictogramme (figure). Que signale-t-il ?",
        "choix": [
            r"Le produit est corrosif : il attaque la peau, les yeux et certains matériaux.",
            r"Le produit s’enflamme facilement.",
            r"Le produit est toxique seulement s’il est avalé.",
            r"Le produit est sans danger s’il est dilué dans l’eau du robinet.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le dessin** : un liquide versé par deux tubes ronge une surface et une main (figure).
2. **Le sens** : c’est le pictogramme « corrosif », que portent les acides et les bases concentrés.
3. **La conduite à tenir** : lunettes et gants ; la flamme signale un produit inflammable, la tête de mort un produit toxique.

::: resultat
C’est le pictogramme « corrosif » : le produit attaque la peau, les yeux et certains matériaux.
:::

::: attention Erreur fréquente
Confondre « corrosif » et « toxique » : le corrosif brûle ce qu’il touche, il faut se protéger avant tout contact.
:::""",
        "figure": "c4_enonce",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Un sol trop acide",
        "partie": _P[5],
        "enonce": r"La terre d’un champ a un pH de $5{,}2$, trop acide pour le blé. L’agriculteur y répand de la chaux, une poudre basique. Comment évolue le pH de la terre ?",
        "choix": [
            r"Il augmente et se rapproche de $7$.",
            r"Il diminue et se rapproche de $0$.",
            r"Il passe d’un coup à $14$.",
            r"Il ne change pas : la chaux est un solide.",
        ],
        "bonne": 0,
        "explication": r"""1. **Acide + base** : les ions $\text{H}^{+}$ de la terre acide réagissent avec la base apportée, c’est une neutralisation (figure).
2. **Moins d’ions $\text{H}^{+}$** : l’acidité diminue, donc le pH augmente.
3. **Vers $7$** : avec la bonne quantité de chaux, le pH remonte jusqu’à la valeur voulue, proche de $7$.

::: resultat
Le pH augmente et se rapproche de $7$ : la terre devient moins acide.
:::

::: attention Erreur fréquente
Penser que le pH baisse quand on ajoute une base : une base fait disparaître des ions $\text{H}^{+}$, le pH monte.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les ions et les solutions ioniques",
        "intro": "Former un ion, lire sa formule, compter ses électrons, neutralité d’une solution ionique.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le pH et sa mesure",
        "intro": "Acide, neutre ou basique, comparer des pH, ions H⁺ et HO⁻, dilution, papier pH et pH-mètre.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Identifier des ions et sécurité",
        "intro": "Tests au nitrate d’argent, à la soude et à l’oxalate, pictogramme corrosif, neutraliser un acide.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
