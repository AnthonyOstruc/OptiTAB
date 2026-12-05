# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Programmes de calcul » (6e, notion 150).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (schémas fléchés horizontaux et verticaux, schémas « aller et retour », tableaux de
valeurs, schémas en barres, tableau d'offres, cartes de tarifs).
Vérifications : verif_quiz.py (chaque programme appliqué en fractions exactes, chaque case des schémas recalculée,
retours vérifiés, appariements uniques, ordres testés dans tous les rangements, choix justes et faux recalculés).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_150", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 150,
    "titre": "Programmes de calcul",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : appliquer, présenter, ordonner
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Appliquer un programme",
        "partie": _P[0],
        "enonce": r"Voici un programme de calcul : multiplier par $7$, puis soustraire $4$, puis diviser par $2$ (figure). On l'applique au nombre $6$. Quel résultat obtient-on ?",
        "figure": "a1_enonce",
        "choix": [r"$19$", r"$40$", r"$38$", r"$21$"],
        "bonne": 0,
        "explication": r"""1. **Multiplier par $7$** : $6 \times 7 = 42$ (figure).
2. **Soustraire $4$ au résultat précédent** : $42 - 4 = 38$.
3. **Diviser par $2$** : $38 \div 2 = 19$.

::: resultat
Le programme appliqué à $6$ donne $19$.
:::

::: attention Erreur fréquente
Ne diviser que le $4$ par $2$ ($42 - 4 \div 2 = 40$), ou s'arrêter à $38$ : la division porte sur tout le résultat précédent, et c'est la dernière étape.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Toujours partir du résultat précédent",
        "partie": _P[0],
        "enonce": r"Pour appliquer le programme « ajouter $6$, puis multiplier par $3$ » au nombre $9$, Léo écrit $9 + 6 = 15$ et $9 \times 3 = 27$ (figure). Il annonce que le résultat est $27$. Léo a raison.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **La règle** : chaque étape s'applique au résultat de l'étape précédente, jamais au nombre de départ (figure).
2. **Ajouter $6$** : $9 + 6 = 15$ ; c'est ce $15$ qu'il faut ensuite multiplier.
3. **Multiplier par $3$** : $15 \times 3 = 45$. Léo a calculé $9 \times 3$ : il est reparti du nombre de départ.

::: resultat
Faux : le résultat est $(9 + 6) \times 3 = 45$, pas $27$.
:::

::: attention Erreur fréquente
Appliquer chaque étape au nombre choisi : l'étape « ajouter $6$ » ne sert alors plus à rien.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un tableau de valeurs",
        "partie": _P[1],
        "enonce": r"Le programme « multiplier par $4$, puis soustraire $5$ » est présenté dans un tableau de valeurs (figure). Quel nombre faut-il écrire dans la case vide, sous $6{,}5$ ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["21"],
        "acceptees": ["21"],
        "refusees": ["26", "6", "31"],
        "placeholder": "résultat",
        "explication": r"""1. **Multiplier par $4$** : $6{,}5 \times 4 = 26$ (figure).
2. **Soustraire $5$** : $26 - 5 = 21$.
3. **Contrôler avec le tableau** : de $5$ à $6{,}5$, le nombre choisi augmente de $1{,}5$ ; le résultat augmente donc de $1{,}5 \times 4 = 6$ : $15 + 6 = 21$.

::: resultat
Sous $6{,}5$, on écrit $21$.
:::

::: attention Erreur fréquente
S'arrêter à $26$ en oubliant de soustraire $5$, ou soustraire $5$ avant de multiplier : $(6{,}5 - 5) \times 4 = 6$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre programmes, un même nombre",
        "partie": _P[1],
        "enonce": r"On applique quatre programmes au nombre $9$ (figure). Associer chaque programme à son résultat.",
        "figure": "a4_enonce",
        "gauche": [r"Ajouter $3$, puis multiplier par $5$", r"Multiplier par $5$, puis ajouter $3$",
                   r"Soustraire $3$, puis multiplier par $5$", r"Multiplier par $5$, puis soustraire $3$"],
        "droite": [r"$60$", r"$48$", r"$30$", r"$42$"],
        "explication": r"""1. **Écrire chaque programme en une ligne** : quand on multiplie en second, le calcul fait avant se met entre parenthèses : $(9 + 3) \times 5$ et $(9 - 3) \times 5$ (figure).
2. **Calculer d'abord les parenthèses** : $(9 + 3) \times 5 = 12 \times 5 = 60$ ; $(9 - 3) \times 5 = 6 \times 5 = 30$.
3. **Les deux autres programmes** : $9 \times 5 + 3 = 45 + 3 = 48$ ; $9 \times 5 - 3 = 45 - 3 = 42$.

::: resultat
Ajouter $3$ puis multiplier par $5$ : $60$ ; multiplier par $5$ puis ajouter $3$ : $48$ ; soustraire $3$ puis multiplier par $5$ : $30$ ; multiplier par $5$ puis soustraire $3$ : $42$.
:::

::: attention Erreur fréquente
Écrire $9 + 3 \times 5$ sans parenthèses : la multiplication passe d'abord et l'on trouve $24$ au lieu de $60$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Mêmes étapes, autre ordre",
        "partie": _P[2],
        "enonce": r"Programme A : ajouter $2$, puis multiplier par $7$. Programme B : multiplier par $7$, puis ajouter $2$ (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [r"Avec $4$, A donne $42$ et B donne $30$.",
                  r"Quel que soit le nombre choisi, A donne $12$ de plus que B.",
                  r"A et B donnent toujours le même résultat, puisqu'ils ont les mêmes étapes.",
                  r"Avec $0$, A et B donnent le même résultat.",
                  r"Avec « ajouter $2$, puis ajouter $5$ », changer l'ordre des étapes ne change pas le résultat."],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Avec $4$** : A : $4 + 2 = 6$, puis $6 \times 7 = 42$ ; B : $4 \times 7 = 28$, puis $28 + 2 = 30$ (figure).
2. **L'écart** : dans A, le $2$ ajouté est multiplié par $7$ : il compte $14$ ; dans B, il compte $2$. A donne donc toujours $14 - 2 = 12$ de plus que B ; avec $0$ : $14$ contre $2$.
3. **Quand l'ordre ne compte pas** : avec seulement des additions, on ajoute $7$ en tout, dans un ordre comme dans l'autre.

::: resultat
Justes : avec $4$, A donne $42$ et B donne $30$ ; A donne toujours $12$ de plus que B ; avec deux additions, l'ordre des étapes ne change pas le résultat.
:::

::: attention Erreur fréquente
Croire que deux programmes aux mêmes étapes sont identiques : ajouter avant de multiplier fait multiplier aussi le nombre ajouté.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : remonter, raisonner, traduire
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Remonter un programme",
        "partie": _P[3],
        "enonce": r"Le programme « multiplier par $4$, puis ajouter $6$ » donne $38$ (figure). Quel nombre a-t-on choisi au départ ?",
        "figure": "b1_enonce",
        "choix": [r"$8$", r"$3{,}5$", r"$11$", r"$128$"],
        "bonne": 0,
        "explication": r"""1. **Défaire la dernière étape** : « ajouter $6$ » se défait en soustrayant $6$ : $38 - 6 = 32$ (figure).
2. **Défaire l'étape d'avant** : « multiplier par $4$ » se défait en divisant par $4$ : $32 \div 4 = 8$.
3. **Vérifier** : $8 \times 4 + 6 = 32 + 6 = 38$.

::: resultat
On a choisi $8$ au départ.
:::

::: attention Erreur fréquente
Défaire les étapes dans l'ordre du programme : $38 \div 4 = 9{,}5$, puis $9{,}5 - 6 = 3{,}5$ ; la vérification donne $3{,}5 \times 4 + 6 = 20$, et non $38$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les opérations inverses",
        "partie": _P[3],
        "enonce": r"Le programme « ajouter $8$, puis multiplier par $3$ » donne $45$ (figure). Pour retrouver le nombre de départ, Mila calcule $45 \div 3 = 15$, puis $15 - 8 = 7$. Le nombre de départ est bien $7$.",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Défaire d'abord la dernière étape** : « multiplier par $3$ » se défait en divisant par $3$ : $45 \div 3 = 15$ (figure).
2. **Puis l'étape d'avant** : « ajouter $8$ » se défait en soustrayant $8$ : $15 - 8 = 7$.
3. **Vérifier** : $(7 + 8) \times 3 = 15 \times 3 = 45$.

::: resultat
Vrai : Mila remonte dans le bon ordre, avec les opérations inverses ; le nombre de départ est $7$.
:::

::: attention Erreur fréquente
Soustraire $8$ en premier : $45 - 8 = 37$, qu'on ne peut même pas partager en $3$ nombres entiers égaux ; on doit défaire d'abord la dernière étape.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un schéma en barres",
        "partie": _P[4],
        "enonce": r"Noah pense à un nombre. Il lui ajoute $6$, puis il triple le résultat : il obtient $42$. Le schéma en barres représente ce programme (figure). À quel nombre Noah a-t-il pensé ?",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["12", "14", "36"],
        "placeholder": "nombre",
        "explication": r"""1. **Lire le schéma** : tripler « nombre $+ 6$ » donne trois barres identiques, chacune formée du nombre et de $6$ ; ensemble, elles valent $42$ (figure).
2. **Une seule barre** : $42 \div 3 = 14$ ; le nombre et $6$ valent $14$ ensemble.
3. **Le nombre** : $14 - 6 = 8$ ; vérification : $(8 + 6) \times 3 = 14 \times 3 = 42$.

::: resultat
Noah a pensé au nombre $8$.
:::

::: attention Erreur fréquente
Soustraire $6$ une seule fois au total ($42 - 6 = 36$, puis $36 \div 3 = 12$) : le $6$ figure dans chacune des trois barres.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Quatre offres de location",
        "partie": _P[5],
        "enonce": r"Un club loue des paddles et propose quatre offres (figure). Pour une location de $5$ heures, ranger les offres de la moins chère à la plus chère.",
        "figure": "b4_enonce",
        "etapes": [
            r"L'offre Vague : $10\ \text{€}$ de frais, puis $3\ \text{€}$ par heure.",
            r"L'offre Corail : $18\ \text{€}$ de frais, puis $2\ \text{€}$ par heure.",
            r"L'offre Récif : $4\ \text{€}$ de frais, puis $5\ \text{€}$ par heure.",
            r"L'offre Soleil : $6\ \text{€}$ par heure, sans frais.",
        ],
        "explication": r"""1. **Traduire chaque offre en programme** : nombre d'heures $\times$ prix d'une heure, puis $+$ frais (figure).
2. **Pour $5$ heures** : Vague $5 \times 3 + 10 = 25\ \text{€}$ ; Corail $5 \times 2 + 18 = 28\ \text{€}$ ; Récif $5 \times 5 + 4 = 29\ \text{€}$ ; Soleil $5 \times 6 = 30\ \text{€}$.
3. **Ranger** : $25 < 28 < 29 < 30$.

::: resultat
Vague ($25\ \text{€}$), puis Corail ($28\ \text{€}$), puis Récif ($29\ \text{€}$), puis Soleil ($30\ \text{€}$).
:::

::: attention Erreur fréquente
Ranger d'après les frais seuls : l'offre Soleil n'a aucuns frais, et c'est pourtant la plus chère pour $5$ heures.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Prouver avec des barres",
        "partie": _P[4],
        "enonce": r"On étudie le programme « ajouter $5$, multiplier par $2$, puis soustraire $10$ » (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"Avec $7$, le programme donne $14$.",
                  r"Avec $2{,}5$, le programme donne $5$.",
                  r"Le programme donne toujours le nombre choisi augmenté de $5$.",
                  r"Les essais avec $3$ et avec $10$ donnent $6$ et $20$ : cela prouve que le résultat est toujours le double du nombre choisi.",
                  r"Le schéma en barres montre que le résultat est toujours le double du nombre choisi."],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Des essais** : $(7 + 5) \times 2 - 10 = 24 - 10 = 14$ ; $(2{,}5 + 5) \times 2 - 10 = 15 - 10 = 5$ (figure).
2. **Le schéma en barres** : doubler « nombre $+ 5$ » donne deux barres « nombre » et deux barres de $5$ ; soustraire $10$ enlève les deux barres de $5$ : il reste deux barres « nombre », le double du nombre choisi, quel que soit ce nombre.
3. **Essais et preuve** : quelques essais permettent une conjecture, mais ne prouvent rien ; c'est le schéma qui prouve. Et le résultat n'est pas « nombre $+ 5$ » : avec $7$, on aurait $12$, pas $14$.

::: resultat
Justes : avec $7$, le programme donne $14$ ; avec $2{,}5$, il donne $5$ ; le schéma en barres montre que le résultat est toujours le double du nombre choisi.
:::

::: attention Erreur fréquente
Croire que deux ou trois essais réussis prouvent une propriété : des exemples ne prouvent pas ; un seul contre-exemple suffit, en revanche, à la réfuter.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Appliquer, présenter, ordonner",
        "intro": "Appliquer un programme étape par étape, le présenter dans un tableau ou en une ligne, voir que l'ordre des étapes compte.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Remonter, raisonner, traduire",
        "intro": "Retrouver le nombre de départ, raisonner avec un schéma en barres, traduire une situation par un programme.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
