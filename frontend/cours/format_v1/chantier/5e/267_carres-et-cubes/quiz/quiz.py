# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Carrés et cubes » (5e, notion 267).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (centièmes d'un carré unité, carrés découpés, encadrements sur une droite graduée,
tableaux de contrôle, chaîne de calcul, cubes de petits cubes, agrandissement d'un carré).
Vérifications : verif_quiz.py (carrés, cubes, encadrements, priorités, valeurs d'expressions, aires, volumes et
conversions recalculés ; égalités des corrigés recalculées ; valeurs des figures relues ; données absentes des sources).
Parties = sections I à IV du cours (cours_262.txt) ; quiz _P[0:2] et _P[2:4].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_267", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 267,
    "titre": "Carrés et cubes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : carré et cube, nombres à connaître
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le carré d’un décimal",
        "partie": _P[0],
        "enonce": r"Combien vaut $0{,}9^2$ ?",
        "choix": [r"$0{,}81$", r"$1{,}8$", r"$8{,}1$", r"$0{,}18$"],
        "bonne": 0,
        "explication": r"""1. **La définition** : $0{,}9^2 = 0{,}9 \times 0{,}9$ : deux facteurs égaux à $0{,}9$ (figure).
2. **Le calcul** : $9 \times 9 = 81$, et le produit a $1 + 1 = 2$ chiffres après la virgule : $0{,}9 \times 0{,}9 = 0{,}81$.
3. **Le contrôle** : $0{,}9$ est plus petit que $1$, donc son carré est plus petit que lui : $0{,}81 < 0{,}9$.

::: resultat
$0{,}9^2 = 0{,}81$
:::

::: attention Erreur fréquente
Calculer le double ($0{,}9 \times 2 = 1{,}8$) : l’exposant $2$ compte les facteurs, ce n’est pas un facteur.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le carré de 13",
        "partie": _P[0],
        "enonce": r"$13^2 = 169$",
        "reponse": True,
        "explication": r"""1. **La définition** : $13^2 = 13 \times 13$ (figure).
2. **Découper** : $13 = 10 + 3$ ; le carré de côté $13$ se partage en un carré de $10 \times 10 = 100$, deux rectangles de $10 \times 3 = 30$ et un carré de $3 \times 3 = 9$.
3. **Additionner** : $100 + 30 + 30 + 9 = 169$ : l’affirmation est vraie.

::: resultat
Vrai : $13^2 = 13 \times 13 = 169$.
:::

::: attention Erreur fréquente
Calculer $13 \times 2 = 26$ : $13^2$, c’est $13$ multiplié par lui-même.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Retrouver le nombre",
        "partie": _P[1],
        "enonce": r"Quel nombre positif $a$ vérifie $a^2 = 0{,}64$ ?",
        "nature": "nombre",
        "reponses": ["0,8"],
        "placeholder": "un nombre",
        "acceptees": ["0,8", "0,80", "4/5"],
        "refusees": ["0,32", "8", "0,08"],
        "explication": r"""1. **Ce qu’on cherche** : un nombre qui, multiplié par lui-même, donne $0{,}64$ (figure).
2. **Avec les entiers** : $8 \times 8 = 64$ ; pour obtenir deux chiffres après la virgule, chaque facteur en a un : $0{,}8 \times 0{,}8 = 0{,}64$.
3. **La réponse** : $a = 0{,}8$, et $0{,}64 = 0{,}8^2$.

::: resultat
$a = 0{,}8$
:::

::: attention Erreur fréquente
Diviser par $2$ ($0{,}64 \div 2 = 0{,}32$) : on cherche un nombre multiplié par lui-même, pas la moitié.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Pas un carré parfait",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre les étapes pour montrer que $90$ n’est pas un carré parfait.",
        "etapes": [
            r"Chercher le carré parfait juste en dessous : $9^2 = 81.$",
            r"Chercher le carré parfait suivant : $10^2 = 100.$",
            r"Encadrer : $81 < 90 < 100.$",
            r"Conclure : il n’y a aucun entier entre $9$ et $10.$",
        ],
        "explication": r"""1. **Deux carrés qui se suivent** : $9^2 = 81$ et $10^2 = 100$ (figure).
2. **Situer $90$** : $81 < 90 < 100$.
3. **Conclure** : un nombre dont le carré vaut $90$ serait entre $9$ et $10$ ; aucun entier n’est entre $9$ et $10$ : $90$ n’est pas un carré parfait.

::: resultat
$9^2 = 81 < 90 < 100 = 10^2$ : $90$ n’est pas un carré parfait.
:::

::: attention Erreur fréquente
Confondre $9 \times 10 = 90$ avec un carré : les deux facteurs d’un carré sont égaux.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Carrés parfaits et cubes",
        "partie": _P[1],
        "enonce": r"Cocher toutes les affirmations justes.",
        "choix": [
            r"$196$ est un carré parfait.",
            r"$0{,}001$ est le cube de $0{,}1$.",
            r"$8$ est un carré parfait.",
            r"$150$ est un carré parfait.",
            r"$1{,}1^2 = 1{,}21$",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le carré et le cube** : $14 \times 14 = 196$, donc $196 = 14^2$ ; $0{,}1 \times 0{,}1 \times 0{,}1 = 0{,}001$, donc $0{,}001 = 0{,}1^3$ (figure).
2. **Le décimal** : $11 \times 11 = 121$ et deux chiffres après la virgule : $1{,}1^2 = 1{,}21$.
3. **Les encadrements** : $2^2 = 4 < 8 < 9 = 3^2$ et $12^2 = 144 < 150 < 169 = 13^2$ : ni $8$ ni $150$ n’est un carré parfait ($8 = 2^3$ est un cube).

::: resultat
Vraies : $196 = 14^2$ ; $0{,}001 = 0{,}1^3$ ; $1{,}1^2 = 1{,}21$.
:::

::: attention Erreur fréquente
Doubler $1{,}1$ (on trouverait $2{,}2$) : $1{,}1^2$, c’est $1{,}1 \times 1{,}1$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer, aires et volumes
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Les priorités",
        "partie": _P[2],
        "enonce": r"Associer chaque expression à sa valeur.",
        "gauche": [r"$4 \times 5^2$", r"$(4 \times 5)^2$", r"$4^2 \times 5$", r"$4 + 5^2$"],
        "droite": [r"$100$", r"$400$", r"$80$", r"$29$"],
        "explication": r"""1. **Les priorités** : parenthèses, puis carrés, puis multiplications, puis additions (figure).
2. **Les carrés d’abord** : $4 \times 5^2 = 4 \times 25 = 100$ ; $4^2 \times 5 = 16 \times 5 = 80$ ; $4 + 5^2 = 4 + 25 = 29$.
3. **La parenthèse d’abord** : $(4 \times 5)^2 = 20^2 = 400$.

::: resultat
$4 \times 5^2 = 100$ ; $(4 \times 5)^2 = 400$ ; $4^2 \times 5 = 80$ ; $4 + 5^2 = 29$.
:::

::: attention Erreur fréquente
Calculer $4 \times 5$ avant le carré dans $4 \times 5^2$ : sans parenthèses, le carré ne porte que sur $5$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le carré d’une somme",
        "partie": _P[2],
        "enonce": r"$(3 + 5)^2 = 3^2 + 5^2$",
        "reponse": False,
        "explication": r"""1. **La parenthèse d’abord** : $(3 + 5)^2 = 8^2 = 64$ (figure).
2. **L’autre membre** : $3^2 + 5^2 = 9 + 25 = 34$.
3. **Comparer** : $64 \neq 34$ ; le grand carré contient aussi deux rectangles de $3 \times 5 = 15$ : l’affirmation est fausse.

::: resultat
Faux : $(3 + 5)^2 = 64$ et $3^2 + 5^2 = 34$.
:::

::: attention Erreur fréquente
Élever au carré chaque terme de la parenthèse : on calcule d’abord la somme, puis son carré.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Remplacer la lettre",
        "partie": _P[2],
        "enonce": r"Calculer $4x^2 - 3$ pour $x = 6$.",
        "nature": "nombre",
        "reponses": ["141"],
        "placeholder": "un nombre",
        "acceptees": ["141"],
        "refusees": ["573", "45", "21"],
        "explication": r"""1. **Remplacer** : $4x^2 - 3 = 4 \times 6^2 - 3$ (figure).
2. **Le carré d’abord** : $6^2 = 36$, puis $4 \times 36 = 144$.
3. **La soustraction** : $144 - 3 = 141$.

::: resultat
$141$
:::

::: attention Erreur fréquente
Calculer $(4 \times 6)^2 - 3 = 573$ : dans $4x^2$, seul $x$ est élevé au carré.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’aquarium",
        "partie": _P[3],
        "enonce": r"Un aquarium cubique a une arête de $9$ dm (figure). Combien de litres d’eau contient-il quand il est plein ?",
        "figure": "b4_enonce",
        "choix": [r"$729$ L", r"$27$ L", r"$81$ L", r"$729\,000$ L"],
        "bonne": 0,
        "explication": r"""1. **Le volume d’un cube** : $c^3$ ; ici $9^3 = 9 \times 9 \times 9$ (figure).
2. **Le calcul** : une couche fait $9 \times 9 = 81$ dm³, et il y a $9$ couches : $81 \times 9 = 729$ dm³.
3. **La conversion** : un dm³ contient un litre : $729$ dm³, c’est $729$ L.

::: resultat
$729$ L
:::

::: attention Erreur fréquente
Calculer $9 \times 3 = 27$ : l’exposant $3$ compte les facteurs ; le volume est $9 \times 9 \times 9$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La caisse cubique",
        "partie": _P[3],
        "enonce": r"Une caisse cubique a une arête de $40$ cm (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Son volume est $64\,000$ cm³.",
            r"Elle contient $640$ L.",
            r"Chaque face a une aire de $16$ dm².",
            r"Une caisse d’arête deux fois plus longue aurait un volume deux fois plus grand.",
            r"Son volume est $64$ dm³.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **En décimètres** : $40$ cm, c’est $4$ dm ; volume $4^3 = 64$ dm³, soit $64$ L ; en centimètres, $40^3 = 64\,000$ cm³ (figure).
2. **Une face** : un carré de $4$ dm de côté : $4^2 = 16$ dm².
3. **L’arête doublée** : $8^3 = 512 = 8 \times 64$ : le volume est multiplié par $2^3 = 8$, pas par $2$.

::: resultat
Vraies : $64\,000$ cm³ ; chaque face mesure $16$ dm² ; $64$ dm³.
:::

::: attention Erreur fréquente
Diviser $64\,000$ par $100$ pour obtenir des litres ($640$ L) : un litre vaut $1\,000$ cm³, donc $64\,000$ cm³ font $64$ L.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Carrés, cubes et nombres à connaître",
        "intro": "Calculer un carré ou un cube, retrouver un nombre, reconnaître un carré parfait.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer, aires et volumes",
        "intro": "Priorités, expressions avec une lettre, aire d’un carré, volume d’un cube et conversions.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
