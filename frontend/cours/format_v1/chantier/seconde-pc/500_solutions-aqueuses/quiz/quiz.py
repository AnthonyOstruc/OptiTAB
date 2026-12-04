# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Solutions aqueuses » (physique-chimie Seconde, notion 500).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à VI du cours (cours_502.txt) ; quiz _P[0:2], _P[2:4], _P[4:6].
Données différentes du cours, des exercices et de la fiche : eau iodée (diiode, iodure de potassium) ; sulfate de
magnésium (3,6 g, 150,0 mL) ; quatre conversions (45 mg/L, 0,25 g/mL, 1,2 g dans 200 mL, 40 mL à 15 g/L) ; nitrate
de potassium (316 g/L, 80 g dans 200 mL) ; chlorure de potassium (12 g/L, 250,0 mL) ; dilution par 25 (7,5 g/L,
pipette de 20,0 mL, fiole de 500,0 mL) ; échelle de sulfate de cuivre (5 à 25 g/L) ; courbe du glucose
(ρ = 1,030 g/mL) ; dilutions successives au cinquième en Python.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_500", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 500,
    "titre": "Solutions aqueuses",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : solutions et concentration en masse
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Solvant et solutés",
        "partie": _P[0],
        "enonce": r"L'eau iodée est préparée en dissolvant du diiode et de l'iodure de potassium dans de l'eau. Quels sont les solutés de cette solution ?",
        "choix": ["le diiode et l'iodure de potassium", "l'eau", "l'eau iodée", "l'eau et le diiode"],
        "bonne": 0,
        "explication": r"""1. **Le solvant** : c'est le liquide majoritaire dans lequel on dissout, ici l'eau ; la solution est donc aqueuse.
2. **Les solutés** : ce sont les espèces dissoutes dans le solvant, ici le diiode et l'iodure de potassium ; une solution peut contenir plusieurs solutés (figure).
3. **La solution** : l'eau iodée est le mélange homogène obtenu, solvant et solutés ensemble.

::: resultat
Les solutés sont le diiode et l'iodure de potassium.
:::

::: attention Erreur fréquente
Répondre « l'eau iodée » : c'est la solution entière ; les solutés ne sont que les espèces dissoutes, et il peut y en avoir plusieurs.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le volume de la formule",
        "partie": _P[1],
        "enonce": r"Dans la relation $C_m = \dfrac{m}{V}$, $V$ est le volume d'eau dans lequel on a versé le soluté.",
        "reponse": False,
        "explication": r"""1. **La définition** : $C_m$ divise la masse de soluté dissous par le volume de la **solution**.
2. **Eau versée ou solution** : en dissolvant un solide, le volume obtenu n'est pas exactement celui de l'eau versée ; c'est pourquoi on complète la fiole jaugée jusqu'au trait de jauge, après la dissolution (figure).
3. **Conclure** : $V$ est le volume final de solution, lu au trait de jauge, pas le volume d'eau.

::: resultat
Faux : $V$ est le volume de la solution.
:::

::: attention Erreur fréquente
Diviser par le volume d'eau versé : $100$ mL d'eau et un soluté ne font pas exactement $100$ mL de solution ; seul le volume final compte.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une concentration",
        "partie": _P[1],
        "enonce": r"On dissout $3{,}6$ g de sulfate de magnésium dans de l'eau et l'on obtient $150{,}0$ mL de solution. Calculer la concentration en masse du sulfate de magnésium, en g/L.",
        "nature": "nombre",
        "reponses": ["24"],
        "acceptees": ["24", "24,0", "3,6/0,15"],
        "refusees": ["0,024", "540", "41,7", "0,54", "2,4"],
        "tolerance": 0.1,
        "unite": "g/L",
        "placeholder": "concentration en masse",
        "explication": r"""1. **Les données** : $m = 3{,}6$ g de soluté ; $V = 150{,}0$ mL $= 0{,}1500$ L de solution.
2. **Le calcul** : $C_m = \dfrac{m}{V} = \dfrac{3{,}6}{0{,}1500} = 24$ g/L (figure).
3. **Contrôle** : un litre, c'est environ $6{,}7$ fois $150$ mL ; il contiendrait $3{,}6 \times 6{,}7 \approx 24$ g de soluté.

::: resultat
$C_m = 24$ g/L.
:::

::: attention Erreur fréquente
Diviser par $150$ sans convertir : $\dfrac{3{,}6}{150} = 0{,}024$ est une concentration en g/mL, mille fois plus petite que la valeur en g/L.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Convertir et calculer",
        "partie": _P[1],
        "enonce": r"Associer chaque donnée à la grandeur qui lui correspond.",
        "gauche": [
            "$45$ mg/L de calcium",
            "$0{,}25$ g/mL de sucre",
            "$1{,}2$ g de soluté dans $200$ mL de solution",
            "$40$ mL d'une solution à $15$ g/L",
        ],
        "droite": [
            "$0{,}045$ g/L",
            "$250$ g/L",
            "$6{,}0$ g/L",
            "$0{,}60$ g de soluté",
        ],
        "explication": r"""1. **De mg/L en g/L** : on divise par $1\,000$, car $1$ g $= 1\,000$ mg : $45$ mg/L $= 0{,}045$ g/L.
2. **De g/mL en g/L** : on multiplie par $1\,000$, car un litre contient $1\,000$ mL : $0{,}25$ g/mL $= 250$ g/L.
3. **Les calculs** : $C_m = \dfrac{1{,}2}{0{,}200} = 6{,}0$ g/L ; $m = C_m \times V = 15 \times 0{,}040 = 0{,}60$ g (figure).

::: resultat
$45$ mg/L → $0{,}045$ g/L ; $0{,}25$ g/mL → $250$ g/L ; $1{,}2$ g dans $200$ mL → $6{,}0$ g/L ; $40$ mL à $15$ g/L → $0{,}60$ g.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser lors d'une conversion : un litre contient plus de soluté qu'un millilitre ; une valeur « par litre » est donc plus grande qu'une valeur « par millilitre ».
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Solution saturée",
        "partie": _P[0],
        "enonce": r"À $20$ °C, la solubilité du nitrate de potassium dans l'eau vaut environ $316$ g par litre d'eau. On verse $80$ g de ce solide dans $200$ mL d'eau et l'on agite longtemps. Cocher les affirmations vraies.",
        "choix": [
            "Au plus $63{,}2$ g de nitrate de potassium peuvent se dissoudre.",
            "En ajoutant $50$ mL d'eau et en agitant, tout le solide se dissout.",
            "La solution obtenue est saturée.",
            "Il reste environ $16{,}8$ g de solide au fond.",
            "Le solide resté au fond n'est plus du nitrate de potassium.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La masse maximale dissoute** : $316 \times 0{,}200 = 63{,}2$ g (vrai) ; on a versé $80$ g, davantage : la solution est saturée (vrai) et il reste $80 - 63{,}2 = 16{,}8$ g au fond (vrai) (figure).
2. **Avec $50$ mL d'eau en plus** : $250$ mL d'eau dissolvent au plus $316 \times 0{,}250 = 79{,}0$ g, encore moins que $80$ g ; un peu de solide reste (faux).
3. **Le solide au fond** : c'est l'excès de nitrate de potassium, qui ne s'est pas dissous ; il n'a pas changé de nature (faux).

::: resultat
Vraies : au plus $63{,}2$ g peuvent se dissoudre ; la solution est saturée ; il reste environ $16{,}8$ g de solide au fond.
:::

::: attention Erreur fréquente
Croire qu'un peu plus d'eau suffit toujours : il faut recalculer la masse maximale avec le nouveau volume d'eau ; ici $79{,}0$ g restent inférieurs aux $80$ g versés.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : dissolution et dilution
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La bonne verrerie",
        "partie": _P[2],
        "enonce": r"Pour préparer par dissolution une solution de volume et de concentration précis, dans quel récipient dissout-on le soluté avant de compléter au volume final ?",
        "choix": ["une fiole jaugée", "un bécher", "une éprouvette graduée", "un erlenmeyer"],
        "bonne": 0,
        "explication": r"""1. **Ce qu'il faut** : un volume final précis, car il détermine la concentration $C_m = \dfrac{m}{V}$.
2. **La précision de la verrerie** : le bécher et l'erlenmeyer ne servent qu'à contenir ; l'éprouvette graduée donne un volume approché ; la fiole jaugée contient un volume précis, au trait de jauge (figure).
3. **Conclure** : on dissout le soluté dans la fiole jaugée, puis on la complète jusqu'au trait de jauge.

::: resultat
On utilise une fiole jaugée.
:::

::: attention Erreur fréquente
Choisir l'éprouvette graduée parce qu'elle porte des graduations : elle mesure un volume approché ; seule la fiole jaugée donne un volume final précis.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le volume d'eau ajouté",
        "partie": _P[3],
        "enonce": r"Pour diluer $5$ fois $20{,}0$ mL d'une solution mère, on leur ajoute $100{,}0$ mL d'eau distillée.",
        "reponse": False,
        "explication": r"""1. **Le volume final voulu** : diluer $5$ fois, c'est obtenir $V_1 = 5 \times V_0 = 5 \times 20{,}0 = 100{,}0$ mL de solution fille.
2. **Ce que donne l'ajout** : $20{,}0 + 100{,}0 = 120{,}0$ mL, soit un facteur $\dfrac{120{,}0}{20{,}0} = 6$, et non $5$ (figure).
3. **Le bon geste** : on verse les $20{,}0$ mL dans une fiole jaugée de $100{,}0$ mL et l'on complète avec de l'eau jusqu'au trait de jauge (environ $80$ mL d'eau).

::: resultat
Faux : il faut compléter à $100{,}0$ mL, pas ajouter $100{,}0$ mL d'eau.
:::

::: attention Erreur fréquente
Confondre le volume final de la solution et le volume d'eau ajouté : le facteur de dilution vaut $F = \dfrac{V_1}{V_0}$, où $V_1$ est le volume **final**.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Masse à peser",
        "partie": _P[2],
        "enonce": r"On veut préparer $250{,}0$ mL d'une solution de chlorure de potassium de concentration en masse $12$ g/L. Quelle masse de chlorure de potassium faut-il peser, en grammes ?",
        "nature": "nombre",
        "reponses": ["3,0"],
        "acceptees": ["3", "3,0", "3,00", "12*0,25"],
        "refusees": ["3000", "20,8", "0,048", "48", "0,003"],
        "tolerance": 0.02,
        "unite": "g",
        "placeholder": "masse à peser",
        "explication": r"""1. **La relation** : la masse à dissoudre vaut $m = C_m \times V$.
2. **Les unités** : $C_m = 12$ g/L et $V = 250{,}0$ mL $= 0{,}2500$ L.
3. **Le calcul** : $m = 12 \times 0{,}2500 = 3{,}0$ g (figure) ; on pèse $3{,}0$ g, on les dissout dans une fiole jaugée de $250{,}0$ mL et l'on complète au trait.

::: resultat
Il faut peser $m = 3{,}0$ g de chlorure de potassium.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier : $\dfrac{250}{12} \approx 20{,}8$ n'a pas d'unité de masse ; $C_m$ en g/L multiplié par un volume en L donne bien des grammes.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Protocole de dilution",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes d'une dilution.",
        "etapes": [
            "Verser un peu de solution mère dans un bécher propre.",
            "Prélever le volume $V_0$ avec une pipette jaugée rincée avec la solution mère.",
            "Verser le prélèvement dans la fiole jaugée de volume $V_1$.",
            "Compléter avec de l'eau distillée jusqu'au trait de jauge.",
            "Boucher la fiole et la retourner plusieurs fois pour homogénéiser.",
        ],
        "explication": r"""1. **Prélever** : on ne prélève jamais directement dans le flacon, qu'on risquerait de polluer ; on verse un peu de solution mère dans un bécher, puis on prélève $V_0$ à la pipette jaugée (figure).
2. **Transférer** : le prélèvement est versé dans la fiole jaugée, qui fixe le volume final $V_1$.
3. **Compléter puis homogénéiser** : on ajoute de l'eau distillée jusqu'au trait de jauge (bas du ménisque, œil à sa hauteur), puis on bouche et on agite.

::: resultat
Bécher de solution mère → pipette jaugée → fiole jaugée → compléter au trait → boucher et agiter.
:::

::: attention Erreur fréquente
Rincer la pipette à l'eau distillée juste avant le prélèvement : les gouttes d'eau restées sur ses parois diluent la solution prélevée ; on la rince avec la solution mère.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Facteur de dilution",
        "partie": _P[3],
        "enonce": r"On dilue une solution mère de concentration $C_0 = 7{,}5$ g/L avec une pipette jaugée de $20{,}0$ mL et une fiole jaugée de $500{,}0$ mL. Cocher les affirmations vraies.",
        "choix": [
            "Le facteur de dilution vaut $25$.",
            "La solution fille a pour concentration $0{,}30$ g/L.",
            "On ajoute $500{,}0$ mL d'eau au prélèvement.",
            "La fiole contient $0{,}15$ g de soluté.",
            "La solution fille est $25$ fois plus concentrée que la solution mère.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le facteur** : $F = \dfrac{V_1}{V_0} = \dfrac{500{,}0}{20{,}0} = 25$ (vrai) ; la solution fille est $25$ fois **moins** concentrée : $C_1 = \dfrac{7{,}5}{25} = 0{,}30$ g/L (vrai), et non $25$ fois plus (faux).
2. **Le geste** : on complète la fiole jusqu'au trait de jauge ; on ajoute environ $480$ mL d'eau, pas $500{,}0$ mL (faux).
3. **Le soluté** : la masse prélevée, $m = 7{,}5 \times 0{,}0200 = 0{,}15$ g, se retrouve entière dans la fiole (vrai) ; contrôle : $0{,}30 \times 0{,}5000 = 0{,}15$ g (figure).

::: resultat
Vraies : le facteur de dilution vaut $25$ ; la solution fille est à $0{,}30$ g/L ; la fiole contient $0{,}15$ g de soluté.
:::

::: attention Erreur fréquente
Penser que la dilution fait « perdre » du soluté : elle ajoute seulement du solvant ; la masse de soluté prélevée se retrouve entière dans la solution fille.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : étalonnage et dilutions successives
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une échelle de teintes",
        "partie": _P[4],
        "enonce": r"Une échelle de teintes de sulfate de cuivre est préparée avec des étalons à $5$, $10$, $15$, $20$ et $25$ g/L (figure). Que peut-on dire de la concentration $C_m$ de la solution S ?",
        "figure": "c1_enonce",
        "choix": [
            "$15$ g/L $< C_m < 20$ g/L",
            "$10$ g/L $< C_m < 15$ g/L",
            "$C_m > 25$ g/L",
            "$C_m = 20$ g/L exactement",
        ],
        "bonne": 0,
        "explication": r"""1. **Le principe** : plus une solution de sulfate de cuivre est concentrée, plus son bleu est foncé.
2. **Comparer** : S est plus foncée que l'étalon à $15$ g/L et plus claire que celui à $20$ g/L (figure).
3. **Encadrer** : sa concentration est comprise entre ces deux valeurs.

::: resultat
$15$ g/L $< C_m < 20$ g/L.
:::

::: attention Erreur fréquente
Annoncer la valeur exacte d'un étalon voisin : S n'a la teinte d'aucun étalon ; l'échelle ne donne qu'un encadrement.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Rester dans la gamme",
        "partie": _P[4],
        "enonce": r"Une solution plus foncée que l'étalon le plus concentré peut être dosée directement avec cette échelle de teintes.",
        "reponse": False,
        "explication": r"""1. **Ce que l'on peut dire** : la solution est plus concentrée que le plus concentré des étalons ; on sait seulement que sa concentration dépasse la sienne.
2. **La méthode** : on la dilue d'un facteur connu, par exemple $2$, pour que sa teinte tombe dans l'échelle, puis on l'encadre (figure).
3. **Remonter** : on multiplie les valeurs lues par le facteur de dilution pour obtenir la concentration de départ.

::: resultat
Faux : il faut d'abord la diluer d'un facteur connu, puis multiplier par ce facteur.
:::

::: attention Erreur fréquente
Annoncer la valeur de l'étalon le plus foncé : une solution hors de la gamme ne peut pas être encadrée ; on obtient seulement une borne inférieure de sa concentration.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une courbe d'étalonnage",
        "partie": _P[4],
        "enonce": r"La figure donne la masse volumique de solutions étalons de glucose en fonction de leur concentration en masse. Une boisson sucrée au glucose a une masse volumique de $1{,}030$ g/mL. Déterminer graphiquement sa concentration en glucose, en g/L.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["75"],
        "acceptees": ["75", "75,0", "74", "76"],
        "refusees": ["1030", "50", "100", "1,03", "30"],
        "tolerance": 3,
        "unite": "g/L",
        "placeholder": "concentration en glucose",
        "explication": r"""1. **Placer la mesure** : on repère $1{,}030$ g/mL sur l'axe vertical, à mi-chemin entre $1{,}02$ et $1{,}04$.
2. **Tracer** : une horizontale jusqu'à la droite, puis une verticale jusqu'à l'axe des concentrations ; on lit $C_m = 75$ g/L (figure).
3. **Contrôle** : la droite monte de $0{,}020$ g/mL tous les $50$ g/L ; $0{,}030$ g/mL au-dessus de l'eau pure correspondent bien à $75$ g/L, à l'intérieur de la gamme.

::: resultat
La boisson contient environ $75$ g/L de glucose.
:::

::: attention Erreur fréquente
Confondre les deux grandeurs : $1{,}030$ g/mL, soit $1\,030$ g/L, est la masse volumique de **toute** la boisson ; la concentration en glucose se lit sur l'autre axe.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir la méthode",
        "partie": _P[4],
        "enonce": r"Associer chaque situation à la façon d'en trouver la concentration.",
        "gauche": [
            "une solution colorée de bleu de méthylène",
            "une eau sucrée incolore",
            "une solution plus concentrée que tous les étalons",
            "une teinte comprise entre celles de deux étalons",
        ],
        "droite": [
            "la comparer à une échelle de teintes",
            "mesurer sa masse volumique et lire la courbe d'étalonnage",
            "la diluer d'un facteur connu, puis multiplier la valeur lue",
            "encadrer la concentration par celles des deux étalons",
        ],
        "explication": r"""1. **Une solution colorée** : sa teinte dépend de sa concentration ; on la compare à une échelle de teintes.
2. **Une solution incolore** : on ne peut pas comparer les couleurs ; on mesure sa masse volumique et l'on lit la concentration sur la courbe d'étalonnage (figure).
3. **Les lectures** : une teinte entre deux étalons donne un encadrement ; une solution hors de la gamme se dilue d'abord d'un facteur connu.

::: resultat
Colorée → échelle de teintes ; incolore → courbe d'étalonnage ; trop concentrée → diluer puis multiplier ; entre deux étalons → encadrer.
:::

::: attention Erreur fréquente
Vouloir doser une eau sucrée avec une échelle de teintes : toutes les solutions de sucre sont incolores ; il faut une grandeur qui varie avec la concentration, comme la masse volumique.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dilutions successives",
        "partie": _P[5],
        "enonce": r"""On considère le programme suivant, où `C` est une concentration en g/L.

```python
C = 25.0
for etape in range(1, 4):
    C = C / 5
    print(etape, C)
```

Cocher les affirmations vraies.""",
        "choix": [
            "Au total, la concentration est divisée par $15$.",
            "Le programme affiche trois lignes.",
            "La deuxième ligne affichée est `2 1.0`.",
            "Pour enchaîner quatre dilutions, on remplace `C / 5` par `C / 4`.",
            "Après la troisième dilution, la concentration vaut $0{,}2$ g/L, soit $200$ mg/L.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **La boucle** : `range(1, 4)` donne `etape` $= 1$, $2$ puis $3$ : trois passages, trois lignes (vrai) ; pour quatre dilutions, on écrit `range(1, 5)` ; remplacer `C / 5` par `C / 4` change le facteur, pas le nombre de dilutions (faux).
2. **Les valeurs** : $25{,}0 \div 5 = 5{,}0$, puis $1{,}0$, puis $0{,}2$ ; le programme affiche `1 5.0`, `2 1.0` (vrai) et `3 0.2`, soit $0{,}2$ g/L $= 200$ mg/L (vrai) (figure).
3. **Le facteur total** : les dilutions se multiplient, $5 \times 5 \times 5 = 125$, et non $5 + 5 + 5 = 15$ (faux).

::: resultat
Vraies : le programme affiche trois lignes ; la deuxième est `2 1.0` ; après la troisième dilution, la concentration vaut $0{,}2$ g/L, soit $200$ mg/L.
:::

::: attention Erreur fréquente
Additionner les facteurs de dilution : chaque dilution divise la concentration **déjà diluée** ; trois dilutions au cinquième la divisent par $125$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solutions et concentration en masse",
        "intro": "Solvant et solutés, concentration en masse, conversions, solubilité et solution saturée.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dissolution et dilution",
        "intro": "Verrerie de précision, masse à peser, protocole et facteur de dilution.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Étalonnage et dilutions successives",
        "intro": "Échelle de teintes, courbe d'étalonnage, choix de la méthode et un programme Python.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
