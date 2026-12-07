# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Opérations et priorités » (5e, notion 261).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (arbres de calcul du cours, calculs étape par étape, modèle d'aire de la distributivité,
écrans de calculatrice, division posée, schémas en barres).
Vérifications : verif_quiz.py (toutes les expressions recalculées en fractions exactes, arbres relus, appariements
uniques, données absentes du cours, des exercices et de la fiche).
Parties = sections du cours (cours_256.txt) ; quiz _P[0:3] et _P[3:7].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_261", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 261,
    "titre": "Opérations et priorités",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire, priorités, parenthèses et crochets
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La nature d’une expression",
        "partie": _P[0],
        "enonce": r"Quelle est la nature de l’expression $14 - 6 \div 2$ ?",
        "choix": [r"Une différence", r"Un quotient", r"Une somme", r"Un produit"],
        "bonne": 0,
        "explication": r"""1. **L’ordre des calculs** : la division passe avant la soustraction ; on calcule d’abord $6 \div 2 = 3$ (figure).
2. **La dernière opération** : on termine par $14 - 3 = 11$ : la dernière opération effectuée est une soustraction.
3. **La nature** : une expression porte le nom de sa dernière opération : $14 - 6 \div 2$ est une différence.

::: resultat
Une différence (celle de $14$ et du quotient de $6$ par $2$).
:::

::: attention Erreur fréquente
Répondre « un quotient » parce que le signe $\div$ est écrit : il est calculé en premier, ce n’est donc pas lui qui donne le nom.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Multiplier avant de soustraire",
        "partie": _P[1],
        "enonce": r"$20 - 4 \times 3 = 48$",
        "reponse": False,
        "explication": r"""1. **La règle** : sans parenthèses, la multiplication passe avant la soustraction (figure).
2. **Le produit d’abord** : $4 \times 3 = 12$.
3. **La soustraction ensuite** : $20 - 12 = 8$ ; l’égalité proposée est fausse.

::: resultat
Faux : $20 - 4 \times 3 = 8$.
:::

::: attention Erreur fréquente
Calculer de gauche à droite : $20 - 4 = 16$ puis $16 \times 3 = 48$ ; cela revient à calculer $(20 - 4) \times 3$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Divisions et multiplications de gauche à droite",
        "partie": _P[1],
        "enonce": r"Calculer $45 - 15 \div 5 \times 2$.",
        "nature": "nombre",
        "reponses": ["39"],
        "placeholder": "valeur",
        "acceptees": ["39"],
        "refusees": ["12", "43,5", "3"],
        "explication": r"""1. **Les priorités** : la division et la multiplication passent avant la soustraction ; entre elles, on calcule de gauche à droite (figure).
2. **De gauche à droite** : $15 \div 5 = 3$, puis $3 \times 2 = 6$.
3. **La soustraction** : $45 - 6 = 39$.

::: resultat
$45 - 15 \div 5 \times 2 = 39$
:::

::: attention Erreur fréquente
Commencer par $5 \times 2 = 10$ : on obtient $45 - 1{,}5 = 43{,}5$ ; une division et une multiplication qui se suivent se calculent dans l’ordre où elles sont écrites.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Parenthèses dans des crochets",
        "partie": _P[2],
        "enonce": r"Remettre dans l’ordre les étapes du calcul de $3 \times \left[20 - (2 + 5) \times 2\right]$.",
        "etapes": [
            r"Parenthèses intérieures : $2 + 5 = 7$, d’où $3 \times \left[20 - 7 \times 2\right].$",
            r"Produit dans les crochets : $7 \times 2 = 14$, d’où $3 \times \left[20 - 14\right].$",
            r"Différence dans les crochets : $20 - 14 = 6$, d’où $3 \times 6.$",
            r"Produit hors des crochets : $3 \times 6 = 18.$",
        ],
        "explication": r"""1. **Les parenthèses intérieures d’abord** : $2 + 5 = 7$ (figure).
2. **Dans les crochets, les priorités** : $7 \times 2 = 14$, puis $20 - 14 = 6$.
3. **Hors des crochets** : $3 \times 6 = 18$.

::: resultat
$3 \times \left[20 - (2 + 5) \times 2\right] = 18$
:::

::: attention Erreur fréquente
Dans les crochets, calculer $20 - 7 = 13$ avant $7 \times 2$ : les priorités s’appliquent aussi à l’intérieur des crochets.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le rôle des parenthèses",
        "partie": _P[2],
        "enonce": r"On considère $G = (36 - 4 \times 6) \div (2 + 1)$. Cocher toutes les affirmations justes.",
        "choix": [
            r"$G = 12 \div 3$",
            r"$G = 36 - 24 \div 3 = 28$",
            r"$G = 4$",
            r"Sans aucune parenthèse, $36 - 4 \times 6 \div 2 + 1$ vaut $25$.",
            r"$G$ est un produit.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Chaque parenthèse** : dans la première, $4 \times 6 = 24$ puis $36 - 24 = 12$ ; dans la seconde, $2 + 1 = 3$ (figure).
2. **La division** : $G = 12 \div 3 = 4$ ; la dernière opération est une division : $G$ est un quotient, pas un produit.
3. **Sans parenthèses** : $36 - 4 \times 6 \div 2 + 1 = 36 - 12 + 1 = 25$, un autre nombre : les parenthèses changent le calcul ; $36 - 24 \div 3 = 28$ efface la parenthèse autour de $36 - 4 \times 6$.

::: resultat
Vraies : $G = 12 \div 3$ ; $G = 4$ ; sans parenthèses, on obtient $25$.
:::

::: attention Erreur fréquente
Ne garder qu’une partie des parenthèses : chaque parenthèse se calcule entièrement avant la division qui les relie.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : arbres et phrases, calcul mental, calculatrice, problèmes
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Traduire une phrase en calcul",
        "partie": _P[3],
        "enonce": r"Associer chaque phrase à l’expression qu’elle décrit.",
        "gauche": [
            r"Le produit de $5$ par la somme de $3$ et de $8$",
            r"La somme de $5$ et du produit de $3$ par $8$",
            r"Le produit de la différence de $8$ et de $3$ par $5$",
            r"Le quotient de $8$ par la somme de $3$ et de $5$",
        ],
        "droite": [
            r"$5 \times (3 + 8)$",
            r"$5 + 3 \times 8$",
            r"$(8 - 3) \times 5$",
            r"$8 \div (3 + 5)$",
        ],
        "explication": r"""1. **Le premier mot** : il nomme la dernière opération, celle du sommet de l’arbre (figure).
2. **Les parenthèses** : « le produit de $5$ par la somme… » : la somme est calculée avant, donc elle est entre parenthèses : $5 \times (3 + 8)$ ; de même $(8 - 3) \times 5$ et $8 \div (3 + 5)$.
3. **Sans parenthèses** : « la somme de $5$ et du produit… » : le produit est prioritaire, on écrit $5 + 3 \times 8$.

::: resultat
Produit de $5$ par la somme : $5 \times (3 + 8)$ ; somme de $5$ et du produit : $5 + 3 \times 8$ ; produit de la différence par $5$ : $(8 - 3) \times 5$ ; quotient de $8$ par la somme : $8 \div (3 + 5)$.
:::

::: attention Erreur fréquente
Écrire les nombres dans l’ordre de la phrase sans parenthèses : $5 \times 3 + 8$ n’est pas le produit de $5$ par la somme de $3$ et de $8$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Regrouper pour calculer vite",
        "partie": _P[4],
        "enonce": r"De tête : $25 \times 13 \times 4 = 1\,300$.",
        "reponse": True,
        "explication": r"""1. **Changer l’ordre** : dans un produit, on peut changer l’ordre des facteurs : $25 \times 13 \times 4 = 25 \times 4 \times 13$ (figure).
2. **Regrouper** : $25 \times 4 = 100$.
3. **Finir** : $100 \times 13 = 1\,300$ : l’égalité est vraie.

::: resultat
Vrai : $25 \times 13 \times 4 = 100 \times 13 = 1\,300$.
:::

::: attention Erreur fréquente
Calculer $25 \times 13$ en premier : c’est juste mais long ; repérer les paires qui donnent $10$, $100$ ou $1\,000$ fait gagner du temps.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Multiplier par 98",
        "partie": _P[4],
        "enonce": r"Calculer mentalement $12 \times 98$.",
        "nature": "nombre",
        "reponses": ["1176"],
        "placeholder": "valeur",
        "acceptees": ["1176", "1 176"],
        "refusees": ["1198", "1202", "1224"],
        "explication": r"""1. **Un nombre proche et simple** : $98 = 100 - 2$, donc $12 \times 98 = 12 \times (100 - 2)$ (figure).
2. **La distributivité** : $12 \times 100 - 12 \times 2 = 1\,200 - 24$.
3. **Le résultat** : $1\,200 - 24 = 1\,176$.

::: resultat
$12 \times 98 = 1\,176$
:::

::: attention Erreur fréquente
Retirer seulement $2$ ($1\,198$) : on a compté $12$ fois $2$ de trop, il faut retirer $12 \times 2 = 24$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Taper un quotient à la calculatrice",
        "partie": _P[5],
        "enonce": r"Quelle saisie donne la valeur de $\dfrac{48 + 36}{4 \times 3}$ sur une calculatrice qui respecte les priorités ?",
        "choix": [
            r"$(48 + 36) \div (4 \times 3)$",
            r"$48 + 36 \div 4 \times 3$",
            r"$(48 + 36) \div 4 \times 3$",
            r"$48 + 36 \div (4 \times 3)$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le trait de fraction** : il regroupe tout le numérateur et tout le dénominateur ; à la calculatrice, chacun se met entre parenthèses (figure).
2. **Le calcul** : $(48 + 36) \div (4 \times 3) = 84 \div 12 = 7$.
3. **Les autres saisies** : $48 + 36 \div 4 \times 3 = 75$, $(48 + 36) \div 4 \times 3 = 63$ et $48 + 36 \div (4 \times 3) = 51$ : aucune ne donne $7$.

::: resultat
$(48 + 36) \div (4 \times 3)$, qui affiche $7$.
:::

::: attention Erreur fréquente
Oublier les parenthèses du dénominateur : $(48 + 36) \div 4 \times 3$ divise par $4$ puis multiplie par $3$, au lieu de diviser par $12$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les maillots du club",
        "partie": _P[6],
        "enonce": r"Les $30$ élèves d’un club commandent chacun un maillot à $7{,}50$ €. Le logo coûte $165$ € pour toute la commande. Le coût total est partagé à parts égales entre les $30$ élèves. Cocher toutes les affirmations justes.",
        "choix": [
            r"Le coût total s’écrit $165 + 30 \times 7{,}5$.",
            r"Le coût total s’écrit $(165 + 30) \times 7{,}5$.",
            r"Le coût total est de $390$ €.",
            r"Chaque élève paie $7{,}50$ €.",
            r"Chaque élève paie $13$ €.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le coût total** : $30$ maillots à $7{,}50$ € plus le logo, payé une seule fois : $165 + 30 \times 7{,}5$ (figure).
2. **Le calcul** : $30 \times 7{,}5 = 225$, puis $165 + 225 = 390$ € ; $(165 + 30) \times 7{,}5$ ajouterait des euros et des élèves.
3. **Le partage** : $390 \div 30 = 13$ € par élève, plus que $7{,}50$ € car chacun paie aussi une part du logo.

::: resultat
Vraies : coût total $165 + 30 \times 7{,}5$ ; $390$ € ; $13$ € par élève.
:::

::: attention Erreur fréquente
Oublier de partager le logo : chaque élève paie son maillot ET $165 \div 30 = 5{,}50$ € de logo, soit $7{,}50 + 5{,}50 = 13$ €.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vocabulaire, priorités et parenthèses",
        "intro": "Nommer une expression, appliquer les priorités opératoires, calculer avec des parenthèses et des crochets.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Arbres, calcul mental et problèmes",
        "intro": "Traduire une phrase en calcul, calculer de tête, utiliser la calculatrice, résoudre un problème à étapes.",
        "duree": 6,
        "parties": _P[3:7],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
