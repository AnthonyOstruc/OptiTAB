# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Lettres, formules et motifs » (5e, notion 268).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
Le stand de crêpes d'Inès : crêpière louée 9 €, pâte 0,5 € par crêpe, vente 2 € la crêpe. Coût 9 + 0,5 × n,
recette 2n (et non n2), nappe de longueur 3ℓ (P = 2 × 3ℓ + 2ℓ), bénéfice 2n − (9 + 0,5n) = 51 € pour 40 crêpes,
égalité 2n = 9 + 0,5n vraie pour n = 6, programme de la caisse 1,5(n − 6) (36 € pour 30 crêpes), tableur
=1,5*(A2-6), au moins 60 € dès 46 crêpes.
Six parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Une lettre pour désigner un nombre",
    "Les conventions d'écriture",
    "Produire une formule",
    "Calculer avec une lettre",
    "Programmes de calcul",
    "Des formules dans un tableur",
]
_LET, _CONV, _FORM, _CALC, _PROG, _TAB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le stand de crêpes d'Inès",
    "intro": "Une épreuve en 8 questions : traduire, écrire sans signe ×, produire une formule, calculer, tester une égalité, programme de calcul et tableur.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Inès tient un stand de crêpes à la fête du collège. Elle loue une crêpière $9$ € pour la journée, chaque crêpe lui coûte $0{,}5$ € de pâte, et elle vend chaque crêpe $2$ € (figure). On note $n$ le nombre de crêpes vendues.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le coût de la journée",
            "partie": _LET,
            "enonce": r"Le coût de la journée, en euros, est « la somme de $9$ et du produit de $0{,}5$ par $n$ ». Quelle expression le traduit ?",
            "choix": [r"$9 + 0{,}5 \times n$", r"$(9 + 0{,}5) \times n$", r"$9 \times 0{,}5 + n$", r"$9 + 0{,}5 + n$"],
            "bonne": 0,
            "explication": r"""1. **Les deux morceaux** : la location, $9$ €, payée une seule fois ; la pâte, $0{,}5$ € pour chacune des $n$ crêpes, soit $0{,}5 \times n$ (figure).
2. **« La somme de … et de … »** : on additionne les deux morceaux : $9 + 0{,}5 \times n$.
3. **Le contrôle** : pour $10$ crêpes, $9 + 0{,}5 \times 10 = 9 + 5 = 14$ € : la location et dix fois la pâte.

::: resultat
$9 + 0{,}5 \times n$
:::

::: attention Erreur fréquente
Écrire $(9 + 0{,}5) \times n$ : la location serait payée pour chaque crêpe ; pour $10$ crêpes, on trouverait $95$ € au lieu de $14$ €.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Écrire la recette",
            "partie": _CONV,
            "enonce": r"Pour $n$ crêpes, la recette est $n \times 2$ euros. Inès affirme : « Sans le signe $\times$, la recette s’écrit $n2$. »",
            "reponse": False,
            "explication": r"""1. **La règle** : quand on supprime le signe $\times$ entre un nombre et une lettre, le nombre s’écrit devant la lettre (figure).
2. **Réécrire** : $n \times 2 = 2 \times n$, que l’on écrit $2n$.
3. **Conclure** : on écrit $2n$, jamais $n2$ : l’affirmation est fausse.

::: resultat
Faux : $n \times 2 = 2n$.
:::

::: attention Erreur fréquente
Effacer le $\times$ sans changer l’ordre : le nombre se place toujours devant la lettre.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La nappe du stand",
            "partie": _FORM,
            "enonce": r"La nappe du stand est un rectangle dont la longueur est le triple de la largeur $\ell$. Quelle formule donne son périmètre $P$ ?",
            "choix": [r"$P = 2 \times 3\ell + 2\ell$", r"$P = 3\ell + \ell$", r"$P = 3\ell \times \ell$", r"$P = 2 \times 3 + 2 \times \ell$"],
            "bonne": 0,
            "explication": r"""1. **Les côtés** : deux longueurs de $3\ell$, le triple de $\ell$, et deux largeurs de $\ell$ (figure).
2. **Le tour** : $P = 3\ell + \ell + 3\ell + \ell$ : deux fois la longueur et deux fois la largeur, soit $P = 2 \times 3\ell + 2\ell$.
3. **Le contrôle** : pour une largeur de $1$ m, la nappe mesure $3$ m sur $1$ m ; son tour vaut $3 + 1 + 3 + 1 = 8$ m, et $2 \times 3 + 2 \times 1 = 8$.

::: resultat
$P = 2 \times 3\ell + 2\ell$
:::

::: attention Erreur fréquente
Ne compter qu’une longueur et une largeur ($3\ell + \ell$) : c’est la moitié du tour ; et $3\ell \times \ell$ est une aire, pas un périmètre.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Le bénéfice pour 40 crêpes",
            "partie": _CALC,
            "enonce": r"Le bénéfice d’Inès, en euros, est $2n - (9 + 0{,}5n)$. Remettre dans l’ordre les étapes du calcul pour $n = 40$.",
            "etapes": [
                r"Remplacer $n$ par $40$ : $2 \times 40 - (9 + 0{,}5 \times 40).$",
                r"Calculer les produits : $80 - (9 + 20).$",
                r"Calculer la parenthèse : $80 - 29.$",
                r"Soustraire : $80 - 29 = 51.$",
            ],
            "explication": r"""1. **Remplacer et rétablir les $\times$** : $2n$ devient $2 \times 40$ et $0{,}5n$ devient $0{,}5 \times 40$ (figure).
2. **Les priorités** : les produits d’abord, $2 \times 40 = 80$ et $0{,}5 \times 40 = 20$, puis la parenthèse : $9 + 20 = 29$.
3. **La soustraction** : $80 - 29 = 51$ : pour $40$ crêpes, Inès gagne $51$ €.

::: resultat
$2 \times 40 - (9 + 0{,}5 \times 40) = 80 - 29 = 51$, soit $51$ €.
:::

::: attention Erreur fréquente
Oublier la parenthèse ($80 - 9 + 20 = 91$) : tout le coût, location et pâte, est retiré de la recette.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Ni gain ni perte",
            "partie": _CALC,
            "enonce": r"Inès affirme : « Avec $6$ crêpes vendues, la recette est égale au coût : l’égalité $2n = 9 + 0{,}5n$ est vraie pour $n = 6$. »",
            "reponse": True,
            "explication": r"""1. **Le membre de gauche** : pour $n = 6$, $2 \times 6 = 12$ (figure).
2. **Le membre de droite** : $9 + 0{,}5 \times 6 = 9 + 3 = 12$.
3. **Conclure** : $12 = 12$ : l’égalité est vraie pour $n = 6$ ; avec $6$ crêpes, Inès ne gagne rien et ne perd rien.

::: resultat
Vrai : pour $n = 6$, les deux membres valent $12$.
:::

::: attention Erreur fréquente
Croire l’égalité vraie pour tous les nombres : pour $n = 10$, $2 \times 10 = 20$ mais $9 + 0{,}5 \times 10 = 14$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le programme de la caisse",
            "partie": _PROG,
            "enonce": r"La caisse d’Inès calcule le bénéfice avec ce programme (figure). Quel résultat donne-t-il pour $30$ crêpes ?",
            "figure": "x6_enonce",
            "nature": "nombre",
            "reponses": ["36"],
            "placeholder": "bénéfice en €",
            "unite": "€",
            "acceptees": ["36"],
            "refusees": ["21", "45", "39"],
            "explication": r"""1. **L’expression** : on part de $n$, puis $n - 6$ ; on multiplie cette différence par $1{,}5$, donc avec des parenthèses : $1{,}5(n - 6)$ (figure).
2. **Pour $30$ crêpes** : $30 - 6 = 24$, puis $24 \times 1{,}5 = 36$.
3. **Le contrôle** : avec la formule du bénéfice, $2 \times 30 - (9 + 0{,}5 \times 30) = 60 - 24 = 36$ : le programme donne bien le bénéfice.

::: resultat
$36$ €
:::

::: attention Erreur fréquente
Écrire $30 - 6 \times 1{,}5$ : avec les priorités, on trouverait $21$ ; la soustraction se fait d’abord, d’où les parenthèses.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La feuille de calcul",
            "partie": _TAB,
            "enonce": r"Inès prépare une feuille de tableur : le nombre de crêpes est dans la colonne A et le bénéfice doit s’afficher dans la colonne B (figure). Cocher toutes les affirmations justes.",
            "figure": "x7_enonce",
            "choix": [
                r"Dans B2, elle peut taper `=1,5*(A2-6)`.",
                r"La formule `=1,5*A2-6` donne les mêmes résultats.",
                r"Recopiée vers le bas, la formule de B2 devient `=1,5*(A5-6)` dans B5.",
                r"Pour $10$ crêpes, la cellule B2 affiche $6$.",
                r"Pour $20$ crêpes, la cellule B3 affiche $30$.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **La formule** : elle commence par $=$, A2 remplace $n$, le $\times$ s’écrit `*` et la parenthèse reste : `=1,5*(A2-6)` (figure).
2. **Recopier** : en descendant, A2 devient A3, A4 puis A5 : B5 contient `=1,5*(A5-6)`.
3. **Les valeurs** : $1{,}5 \times (10 - 6) = 6$ et $1{,}5 \times (20 - 6) = 21$, pas $30$ ; sans parenthèses, `=1,5*A2-6` donnerait $1{,}5 \times 10 - 6 = 9$ au lieu de $6$.

::: resultat
Vraies : `=1,5*(A2-6)` dans B2 ; `=1,5*(A5-6)` dans B5 ; $6$ € pour $10$ crêpes.
:::

::: attention Erreur fréquente
Oublier les parenthèses dans le tableur : il applique les priorités comme sur papier.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Gagner au moins 60 €",
            "partie": _TAB,
            "enonce": r"Inès veut gagner au moins $60$ €. Elle tape $42$, $44$, $46$ et $48$ dans la colonne A et la formule de bénéfice dans la colonne B (figure). Quel est le plus petit nombre de crêpes de ce tableau qui lui rapporte au moins $60$ € ?",
            "figure": "x8_enonce",
            "choix": [r"$46$", r"$42$", r"$44$", r"$48$"],
            "bonne": 0,
            "explication": r"""1. **Les valeurs** : $1{,}5 \times (42 - 6) = 54$ ; $1{,}5 \times (44 - 6) = 57$ ; $1{,}5 \times (46 - 6) = 60$ ; $1{,}5 \times (48 - 6) = 63$ (figure).
2. **Comparer à $60$** : $54 < 60$ et $57 < 60$ : pas assez ; avec $46$ crêpes, le bénéfice atteint $60$ €.
3. **Conclure** : « au moins $60$ € » veut dire $60$ € ou plus : $46$ crêpes suffisent.

::: resultat
$46$ crêpes.
:::

::: attention Erreur fréquente
Choisir $48$ en cherchant un bénéfice strictement plus grand que $60$ € : « au moins $60$ » accepte $60$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
