# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comparer et calculer des fractions » (6e, notion 284).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (bandes partagées en parts égales, tablettes de chocolat, pizzas, palissade, verres,
potager, demi-droites graduées, tableaux).
Vérifications : verif_quiz.py (calculs en fractions exactes, égalités des corrigés recalculées, ordres testés dans
tous les rangements, appariements uniques, choix justes et faux recalculés, parts des figures recomptées).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_284", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 284,
    "titre": "Comparer et calculer des fractions",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : écrire autrement, comparer
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compléter une égalité",
        "partie": _P[0],
        "enonce": r"Compléter l'égalité $\dfrac{7}{8} = \dfrac{\ldots}{24}$. Les deux bandes ont la même longueur (figure).",
        "figure": "a1_enonce",
        "choix": [r"$21$", r"$23$", r"$7$", r"$3$"],
        "bonne": 0,
        "explication": r"""1. **Le dénominateur** : on passe de $8$ à $24$ en multipliant par $3$, car $8 \times 3 = 24$.
2. **Le numérateur** : on le multiplie par le même nombre : $7 \times 3 = 21$, donc $\dfrac{7}{8} = \dfrac{21}{24}$.
3. **Vérifier sur les bandes** : chaque huitième est partagé en $3$ parts égales ; les $7$ huitièmes coloriés deviennent $7 \times 3 = 21$ vingt-quatrièmes, de même longueur (figure).

::: resultat
$\dfrac{7}{8} = \dfrac{21}{24}$ : il faut écrire $21$.
:::

::: attention Erreur fréquente
Ajouter au lieu de multiplier : passer de $8$ à $24$ en ajoutant $16$, puis écrire $7 + 16 = 23$. Mais $\dfrac{23}{24}$ n'est pas égal à $\dfrac{7}{8}$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux tablettes de chocolat",
        "partie": _P[1],
        "enonce": r"Deux tablettes de chocolat ont exactement la même taille : celle de Lina est partagée en $12$ carrés égaux, celle de Noé en $20$ carrés égaux (figure). Chacun mange $5$ carrés de sa tablette. Noé a mangé plus de chocolat que Lina, car $20$ est plus grand que $12$.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Écrire les fractions** : Lina a mangé $\dfrac{5}{12}$ de sa tablette, Noé $\dfrac{5}{20}$ de la sienne (figure).
2. **Même numérateur** : chacun a mangé $5$ carrés ; mais un douzième de tablette est plus gros qu'un vingtième : plus il y a de parts, plus elles sont petites.
3. **Comparer** : $\dfrac{5}{12} > \dfrac{5}{20}$ : c'est Lina qui a mangé le plus de chocolat.

::: resultat
Faux : $\dfrac{5}{12} > \dfrac{5}{20}$, Lina a mangé plus de chocolat que Noé.
:::

::: attention Erreur fréquente
Comparer seulement les dénominateurs : $20 > 12$, mais les vingtièmes sont plus petits que les douzièmes.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Plus grand que 1",
        "partie": _P[0],
        "enonce": r"Après la fête, il reste $3$ pizzas entières et $\dfrac{6}{7}$ d'une pizza ; toutes étaient coupées en $7$ parts égales (figure). Écrire ce qui reste sous la forme d'une seule fraction de dénominateur $7$.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["27/7"],
        "acceptees": ["27/7"],
        "refusees": ["9/7", "18/7", "21/7", "16/7"],
        "placeholder": "fraction, par exemple 4/3",
        "explication": r"""1. **Les pizzas entières** : une pizza entière, ce sont $7$ septièmes ; $3$ pizzas : $3 = \dfrac{3 \times 7}{7} = \dfrac{21}{7}$ (figure).
2. **Ajouter la pizza entamée** : $\dfrac{21}{7} + \dfrac{6}{7} = \dfrac{27}{7}$.
3. **Vérifier** : $27 = 7 \times 3 + 6$, donc $\dfrac{27}{7} = 3 + \dfrac{6}{7}$ ; et $\dfrac{27}{7} > 1$, car $27 > 7$.

::: resultat
Il reste $\dfrac{27}{7}$ de pizza.
:::

::: attention Erreur fréquente
Écrire $\dfrac{9}{7}$ en ajoutant $3$ au numérateur : les $3$ pizzas entières valent $21$ parts, pas $3$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger cinq fractions",
        "partie": _P[1],
        "enonce": r"Ranger ces fractions dans l'ordre croissant : $\dfrac{11}{18}$ ; $\dfrac{4}{9}$ ; $\dfrac{19}{18}$ ; $\dfrac{7}{18}$ ; $\dfrac{7}{9}$. La demi-droite est graduée en dix-huitièmes (figure).",
        "figure": "a4_enonce",
        "etapes": [r"$\dfrac{7}{18}$", r"$\dfrac{4}{9}$", r"$\dfrac{11}{18}$", r"$\dfrac{7}{9}$", r"$\dfrac{19}{18}$"],
        "explication": r"""1. **Même dénominateur** : $18 = 9 \times 2$, donc $\dfrac{4}{9} = \dfrac{8}{18}$ et $\dfrac{7}{9} = \dfrac{14}{18}$ (figure).
2. **Comparer les numérateurs** : $7 < 8 < 11 < 14 < 19$.
3. **Repérer $1$** : $\dfrac{19}{18}$ est la seule de ces fractions plus grande que $1$, car $19 > 18$ : elle est la plus grande.

::: resultat
$\dfrac{7}{18} < \dfrac{4}{9} < \dfrac{11}{18} < \dfrac{7}{9} < \dfrac{19}{18}$.
:::

::: attention Erreur fréquente
Comparer sans changer de dénominateur : croire que $\dfrac{4}{9}$ est plus petit que $\dfrac{7}{18}$ parce que $4 < 7$. En dix-huitièmes, $\dfrac{4}{9} = \dfrac{8}{18}$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir sa méthode",
        "partie": _P[1],
        "enonce": r"Cocher les comparaisons justes. La demi-droite graduée peut aider (figure).",
        "figure": "a5_enonce",
        "choix": [r"$\dfrac{12}{11} > \dfrac{11}{12}$", r"$\dfrac{6}{13} > \dfrac{6}{11}$", r"$2 < \dfrac{23}{9} < 3$",
                  r"$\dfrac{11}{20} < \dfrac{1}{2}$", r"$\dfrac{17}{6} < 3$"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Comparer à $1$ ou à $\dfrac{1}{2}$** : $\dfrac{12}{11} > 1$, car $12 > 11$, et $\dfrac{11}{12} < 1$ : donc $\dfrac{12}{11} > \dfrac{11}{12}$. Puis $\dfrac{1}{2} = \dfrac{10}{20}$ et $11 > 10$ : $\dfrac{11}{20} > \dfrac{1}{2}$ (figure).
2. **Même numérateur** : un treizième est plus petit qu'un onzième, donc $\dfrac{6}{13} < \dfrac{6}{11}$.
3. **Encadrer entre deux entiers** : $9 \times 2 = 18$ et $9 \times 3 = 27$, avec $18 < 23 < 27$ : $2 < \dfrac{23}{9} < 3$. Et $3 = \dfrac{18}{6}$ avec $17 < 18$ : $\dfrac{17}{6} < 3$.

::: resultat
Justes : $\dfrac{12}{11} > \dfrac{11}{12}$ ; $2 < \dfrac{23}{9} < 3$ ; $\dfrac{17}{6} < 3$.
:::

::: attention Erreur fréquente
Croire que $\dfrac{6}{13} > \dfrac{6}{11}$ parce que $13 > 11$ : avec le même numérateur, c'est le plus petit dénominateur qui donne la plus grande fraction.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer, prendre une fraction
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La palissade",
        "partie": _P[2],
        "enonce": r"Une palissade est faite de $11$ planches identiques (figure). Samedi, Lou en peint les $\dfrac{4}{11}$ ; dimanche, elle en peint encore $\dfrac{5}{11}$. Quelle fraction de la palissade a-t-elle peinte en tout ?",
        "figure": "b1_enonce",
        "choix": [r"$\dfrac{9}{11}$", r"$\dfrac{9}{22}$", r"$\dfrac{20}{11}$", r"$\dfrac{1}{11}$"],
        "bonne": 0,
        "explication": r"""1. **Même dénominateur** : les deux fractions sont des onzièmes de la même palissade : on peut les additionner directement.
2. **Additionner les numérateurs** : $4 + 5 = 9$ planches ; on garde le dénominateur : $\dfrac{4}{11} + \dfrac{5}{11} = \dfrac{9}{11}$ (figure).
3. **Vérifier** : $\dfrac{9}{11} < 1$ : il reste $2$ planches à peindre, ce qui est cohérent.

::: resultat
Lou a peint $\dfrac{9}{11}$ de la palissade.
:::

::: attention Erreur fréquente
Additionner aussi les dénominateurs : $\dfrac{9}{22}$ serait moins que la moitié de la palissade, alors que Lou a peint $9$ planches sur $11$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les économies de Nina",
        "partie": _P[3],
        "enonce": r"Nina veut s'offrir un livre à $28\ \text{€}$. Elle a déjà économisé les $\dfrac{3}{7}$ du prix (figure). Nina a donc déjà économisé $12\ \text{€}$.",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Partager le prix** : $\dfrac{1}{7}$ de $28\ \text{€}$, c'est $28 \div 7 = 4\ \text{€}$ (figure).
2. **Prendre $3$ parts** : $\dfrac{3}{7}$ de $28\ \text{€}$, c'est $4 \times 3 = 12\ \text{€}$.
3. **Vérifier** : il lui manque $\dfrac{4}{7}$ du prix, soit $4 \times 4 = 16\ \text{€}$ ; et $12 + 16 = 28$.

::: resultat
Vrai : $\dfrac{3}{7}$ de $28\ \text{€}$, c'est $(28 \div 7) \times 3 = 12\ \text{€}$.
:::

::: attention Erreur fréquente
Calculer $28 \div 3$ ou $28 \times 3$ : on divise par le dénominateur $7$, puis on multiplie par le numérateur $3$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le jus du goûter",
        "partie": _P[3],
        "enonce": r"Pour un goûter, $12$ élèves boivent chacun un verre de $\dfrac{3}{20}\ \text{L}$ de jus (figure). Combien de litres de jus faut-il en tout ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["9/5"],
        "acceptees": ["1,8", "9/5", "36/20"],
        "refusees": ["36/240", "15/20", "36", "3/20"],
        "placeholder": "nombre ou fraction",
        "unite": "L",
        "explication": r"""1. **Multiplier par un entier** : $12$ verres de $\dfrac{3}{20}\ \text{L}$ : $12 \times \dfrac{3}{20} = \dfrac{12 \times 3}{20} = \dfrac{36}{20}\ \text{L}$ ; on multiplie seulement le numérateur.
2. **Simplifier** : $\dfrac{36}{20} = \dfrac{36 \div 4}{20 \div 4} = \dfrac{9}{5}\ \text{L}$.
3. **Écrire en décimal** : $\dfrac{36}{20} = \dfrac{20}{20} + \dfrac{16}{20} = 1 + \dfrac{4}{5} = 1{,}8\ \text{L}$ ; c'est plus que $1\ \text{L}$, car $36 > 20$ (figure).

::: resultat
Il faut $\dfrac{9}{5}\ \text{L}$, soit $1{,}8\ \text{L}$ de jus.
:::

::: attention Erreur fréquente
Multiplier aussi le dénominateur : $\dfrac{36}{240}\ \text{L}$, c'est la quantité d'un seul verre, pas celle des $12$ verres.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Additionner et soustraire",
        "partie": _P[2],
        "enonce": r"Associer chaque calcul à son résultat, écrit sous forme simplifiée.",
        "gauche": [r"$\dfrac{1}{6} + \dfrac{5}{18}$", r"$\dfrac{11}{10} - \dfrac{3}{5}$", r"$2 - \dfrac{3}{11}$", r"$\dfrac{9}{14} + \dfrac{1}{7}$"],
        "droite": [r"$\dfrac{4}{9}$", r"$\dfrac{1}{2}$", r"$\dfrac{19}{11}$", r"$\dfrac{11}{14}$"],
        "explication": r"""1. **Même dénominateur** : $18 = 6 \times 3$, $10 = 5 \times 2$, $14 = 7 \times 2$, et un entier s'écrit en onzièmes : $\dfrac{1}{6} = \dfrac{3}{18}$ ; $\dfrac{3}{5} = \dfrac{6}{10}$ ; $2 = \dfrac{22}{11}$ ; $\dfrac{1}{7} = \dfrac{2}{14}$.
2. **Calculer avec les numérateurs** : $\dfrac{3}{18} + \dfrac{5}{18} = \dfrac{8}{18}$ ; $\dfrac{11}{10} - \dfrac{6}{10} = \dfrac{5}{10}$ ; $\dfrac{22}{11} - \dfrac{3}{11} = \dfrac{19}{11}$ ; $\dfrac{9}{14} + \dfrac{2}{14} = \dfrac{11}{14}$ (figure).
3. **Simplifier** : $\dfrac{8}{18} = \dfrac{4}{9}$ (par $2$) ; $\dfrac{5}{10} = \dfrac{1}{2}$ (par $5$) ; $\dfrac{19}{11}$ et $\dfrac{11}{14}$ ne se simplifient pas.

::: resultat
$\dfrac{1}{6} + \dfrac{5}{18} = \dfrac{4}{9}$ ; $\dfrac{11}{10} - \dfrac{3}{5} = \dfrac{1}{2}$ ; $2 - \dfrac{3}{11} = \dfrac{19}{11}$ ; $\dfrac{9}{14} + \dfrac{1}{7} = \dfrac{11}{14}$.
:::

::: attention Erreur fréquente
Soustraire aussi les dénominateurs : $\dfrac{11}{10} - \dfrac{3}{5}$ ne fait pas $\dfrac{8}{5}$. On écrit d'abord les deux fractions avec le même dénominateur.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le potager du collège",
        "partie": _P[4],
        "enonce": r"Le potager du collège est un rectangle de $8\ \text{m}$ sur $5\ \text{m}$ (figure). Les tomates en occupent les $\dfrac{7}{20}$, les salades $\dfrac{1}{4}$, et les fraises le reste. Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"Les tomates et les salades occupent ensemble les $\dfrac{3}{5}$ du potager.",
                  r"Les fraises occupent $16\ \text{m}^2$.",
                  r"Les salades occupent plus de place que les tomates.",
                  r"Tomates et salades : $\dfrac{7}{20} + \dfrac{1}{4} = \dfrac{8}{24}$ du potager.",
                  r"Les tomates occupent $14\ \text{m}^2$."],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le tout** : le potager mesure $8 \times 5 = 40\ \text{m}^2$ ; il vaut $1$ (figure).
2. **Les fractions** : $\dfrac{1}{4} = \dfrac{5}{20}$ ; tomates et salades : $\dfrac{7}{20} + \dfrac{5}{20} = \dfrac{12}{20} = \dfrac{3}{5}$ ; fraises : $1 - \dfrac{12}{20} = \dfrac{8}{20}$. Et $\dfrac{5}{20} < \dfrac{7}{20}$ : les salades occupent moins de place que les tomates.
3. **Revenir aux mètres carrés** : $\dfrac{1}{20}$ du potager, c'est $40 \div 20 = 2\ \text{m}^2$ ; tomates : $7 \times 2 = 14\ \text{m}^2$ ; salades : $5 \times 2 = 10\ \text{m}^2$ ; fraises : $8 \times 2 = 16\ \text{m}^2$. Vérification : $14 + 10 + 16 = 40$.

::: resultat
Justes : tomates et salades occupent les $\dfrac{3}{5}$ du potager ; les fraises occupent $16\ \text{m}^2$ ; les tomates occupent $14\ \text{m}^2$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs : $\dfrac{7}{20} + \dfrac{1}{4}$ ne fait pas $\dfrac{8}{24}$ ; on écrit d'abord $\dfrac{1}{4} = \dfrac{5}{20}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Fractions égales et comparaisons",
        "intro": "Écrire une fraction autrement (égalités, simplification, plus grand que 1), puis comparer, encadrer et ranger des fractions.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer avec des fractions",
        "intro": "Additionner et soustraire des fractions, multiplier par un entier, prendre une fraction d'une quantité et résoudre un problème.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
