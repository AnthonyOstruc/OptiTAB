# -*- coding: utf-8 -*-
"""Quiz du chapitre « Fonction logarithme népérien » (Terminale, notion 86) : 3 quiz de 5 questions + épreuve de synthèse.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>

Parties = sections du cours (cours_90.txt) : I, II, III + VI, IV + X + XI, V + VIII, VII + IX + XII. Autres valeurs que le cours.
"""

_CHAPITRE = {
    "notion": 86,
    "titre": "Fonction logarithme népérien",
    "parties": [
        "Définition",
        "Propriétés algébriques",
        r"Étude de la fonction $\ln$",
        "Limites et croissances comparées",
        "Équations, inéquations et seuils",
        r"Étude d'une fonction avec $\ln$",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : définition et propriétés algébriques
    {
        "id": "a1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Équation eˣ = a",
        "partie": "Définition",
        "enonce": r"Résoudre l'équation $e^{x} = 7$. Donner la solution exacte.",
        "nature": "nombre",
        "reponses": ["ln(7)"],
        "placeholder": "valeur exacte",
        "acceptees": ["ln(7)", "ln7", "ln 7"],
        "refusees": ["e^7", "7/e", "7", "1/7", "ln(1/7)"],
        "explication": r"""Par définition, pour $a \gt 0$ : $e^{x} = a \iff x = \ln a$.

::: resultat
$S = \{\ln 7\}$, avec $\ln 7 \approx 1{,}95$.
:::

::: attention Erreur fréquente
Répondre $e^{7}$ : on cherche l'exposant $x$ tel que $e^{x}$ vaille $7$, c'est le **logarithme** de $7$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Logarithme d'une somme",
        "partie": "Propriétés algébriques",
        "enonce": r"Pour tous réels $a \gt 0$ et $b \gt 0$, $\ln(a + b) = \ln a + \ln b$.",
        "reponse": False,
        "explication": r"""Contre-exemple avec $a = b = 1$ : $\ln(1 + 1) = \ln 2 \approx 0{,}69$, alors que $\ln 1 + \ln 1 = 0$.

La relation fonctionnelle porte sur le **produit** : $\ln(ab) = \ln a + \ln b$.

::: resultat
Faux : c'est $\ln(ab)$, et non $\ln(a + b)$, qui vaut $\ln a + \ln b$.
:::

::: attention Erreur fréquente
« Distribuer » le logarithme sur une somme : il n'existe aucune formule pour $\ln(a + b)$.
:::""",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Écrire avec ln 2",
        "partie": "Propriétés algébriques",
        "enonce": r"Associer chaque nombre à son écriture en fonction de $\ln 2$.",
        "gauche": [r"$\ln 8$", r"$\ln\dfrac{1}{4}$", r"$\ln\sqrt{2}$", r"$\ln 12 - \ln 3$"],
        "droite": [r"$3\ln 2$", r"$-2\ln 2$", r"$\dfrac{1}{2}\ln 2$", r"$2\ln 2$"],
        "explication": r"""On écrit chaque nombre à l'aide d'une puissance de $2$, puis on applique les règles.

- Puissance : $\ln 8 = \ln\left(2^{3}\right) = 3\ln 2$.
- Inverse : $\ln\dfrac{1}{4} = -\ln\left(2^{2}\right) = -2\ln 2$.
- Racine carrée : $\ln\sqrt{2} = \dfrac{1}{2}\ln 2$.
- Quotient : $\ln 12 - \ln 3 = \ln\dfrac{12}{3} = \ln 4 = 2\ln 2$.

::: resultat
$\ln 8 = 3\ln 2$ ; $\ln\frac{1}{4} = -2\ln 2$ ; $\ln\sqrt{2} = \frac{1}{2}\ln 2$ ; $\ln 12 - \ln 3 = 2\ln 2$.
:::

::: attention Erreur fréquente
Écrire $\ln 12 - \ln 3 = \ln 9$ : une **différence** de logarithmes est le logarithme d'un **quotient**.
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Simplifier",
        "partie": "Définition",
        "enonce": r"Écrire $e^{2\ln 3}$ sous la forme d'un nombre entier.",
        "nature": "nombre",
        "reponses": ["9"],
        "placeholder": "un entier",
        "acceptees": ["9", "3^2", "9,0"],
        "refusees": ["6", "3", "8", "e^6", "2*ln(3)"],
        "explication": r"""On écrit d'abord l'exposant comme un seul logarithme : $2\ln 3 = \ln\left(3^{2}\right) = \ln 9$.

Puis $e^{\ln a} = a$ pour $a \gt 0$ :

$$e^{2\ln 3} = e^{\ln 9} = 9$$

::: resultat
$e^{2\ln 3} = 9$
:::

::: attention Erreur fréquente
Répondre $6$ : le facteur $2$ devient un **exposant** ($3^{2}$), pas un multiplicateur.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Règles de calcul",
        "partie": "Propriétés algébriques",
        "enonce": r"Cocher les égalités **vraies pour tout réel $x \gt 0$**.",
        "choix": [
            r"$\ln\left(x^{2}\right) = 2\ln x$",
            r"$\ln\left(e^{3x}\right) = 3x$",
            r"$\ln\dfrac{x}{e} = \ln x - 1$",
            r"$\ln(2x) = 2\ln x$",
            r"$(\ln x)^{2} = 2\ln x$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- Puissance (avec $x \gt 0$) : $\ln\left(x^{2}\right) = 2\ln x$.
- $\ln\left(e^{X}\right) = X$ pour tout réel $X$, ici $X = 3x$.
- Quotient : $\ln\dfrac{x}{e} = \ln x - \ln e = \ln x - 1$.
- Produit : $\ln(2x) = \ln 2 + \ln x$, et non $2\ln x$ (pour $x = 1$ : $\ln 2 \neq 0$).
- $(\ln x)^{2}$ est un carré, pas $\ln\left(x^{2}\right)$ : pour $x = e$, $(\ln e)^{2} = 1$ alors que $2\ln e = 2$.

::: resultat
Vraies : $\ln\left(x^{2}\right) = 2\ln x$, $\ln\left(e^{3x}\right) = 3x$ et $\ln\frac{x}{e} = \ln x - 1$.
:::

::: attention Erreur fréquente
Confondre $(\ln x)^{2}$ et $\ln\left(x^{2}\right)$ : seul le second se transforme en $2\ln x$.
:::""",
    },

    # ================================================================ quiz 2 : dérivée, variations, limites
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Dérivée de ln u",
        "partie": r"Étude de la fonction $\ln$",
        "enonce": r"Pour tout réel $x$, la dérivée de $f(x) = \ln\left(x^{2} + 3\right)$ est :",
        "choix": [
            r"$\dfrac{2x}{x^{2} + 3}$",
            r"$\dfrac{1}{x^{2} + 3}$",
            r"$\dfrac{1}{2x}$",
            r"$2x\ln\left(x^{2} + 3\right)$",
        ],
        "bonne": 0,
        "explication": r"""$u(x) = x^{2} + 3$ est dérivable et strictement positive sur $\mathbb{R}$, et $(\ln u)' = \dfrac{u'}{u}$ avec $u'(x) = 2x$.

::: resultat
$f'(x) = \dfrac{2x}{x^{2} + 3}$
:::

::: attention Erreur fréquente
Oublier $u'$ au numérateur : $\dfrac{1}{u}$ n'est la dérivée de $\ln u$ que si $u(x) = x$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Signe de ln x",
        "partie": r"Étude de la fonction $\ln$",
        "enonce": r"Pour tout réel $x \in \,]0\,;1[$, $\ln x \lt 0$.",
        "reponse": True,
        "explication": r"""$\ln$ est strictement croissante sur $]0\,;+\infty[$ et $\ln 1 = 0$ : pour $0 \lt x \lt 1$, $\ln x \lt \ln 1 = 0$.

::: resultat
Vrai : $\ln x \lt 0$ sur $]0\,;1[$, $\ln 1 = 0$ et $\ln x \gt 0$ sur $]1\,;+\infty[$.
:::

::: attention Erreur fréquente
Croire qu'un logarithme est toujours positif : c'est le nombre $x$ qui doit être positif, pas $\ln x$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Croissance comparée",
        "partie": "Limites et croissances comparées",
        "enonce": r"Déterminer $\lim\limits_{x \to +\infty} \dfrac{3\ln x + x}{x}$.",
        "nature": "nombre",
        "reponses": ["1"],
        "placeholder": "un nombre",
        "acceptees": ["1", "1,0", "0+1"],
        "refusees": ["0", "3", "4", "+infini"],
        "explication": r"""On sépare le quotient : $\dfrac{3\ln x + x}{x} = 3 \times \dfrac{\ln x}{x} + 1$.

Par croissance comparée, $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.

::: resultat
$\lim\limits_{x \to +\infty} \dfrac{3\ln x + x}{x} = 3 \times 0 + 1 = 1$
:::

::: attention Erreur fréquente
Conclure « $\frac{\infty}{\infty}$, donc $1$ » sans calcul, ou « $3\ln x \to +\infty$, donc $+\infty$ » : il faut séparer et utiliser $\frac{\ln x}{x} \to 0$.
:::""",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Tangente",
        "partie": r"Étude de la fonction $\ln$",
        "enonce": r"Une équation de la tangente à la courbe de $\ln$ au point d'abscisse $e$ est :",
        "choix": [r"$y = \dfrac{x}{e}$", r"$y = x - 1$", r"$y = \dfrac{x}{e} + 1$", r"$y = ex - e$"],
        "bonne": 0,
        "explication": r"""Formule $y = f'(a)(x - a) + f(a)$ avec $a = e$ : $\ln e = 1$ et $\ln'(e) = \dfrac{1}{e}$.

$$y = \frac{1}{e}(x - e) + 1 = \frac{x}{e} - 1 + 1$$

::: resultat
$y = \dfrac{x}{e}$ : cette tangente passe par l'origine du repère.
:::

::: attention Erreur fréquente
Recopier la tangente en $1$ ($y = x - 1$) : la pente dépend du point, ici $\frac{1}{e}$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Limites",
        "partie": "Limites et croissances comparées",
        "enonce": r"Associer chaque limite à sa valeur.",
        "gauche": [
            r"$\lim\limits_{x \to 0^{+}} x\ln x$",
            r"$\lim\limits_{x \to 1^{+}} \ln(x - 1)$",
            r"$\lim\limits_{x \to +\infty} (x - \ln x)$",
            r"$\lim\limits_{x \to 0} \dfrac{\ln(1 + x)}{x}$",
        ],
        "droite": [r"$0$", r"$-\infty$", r"$+\infty$", r"$1$"],
        "explication": r"""- $x\ln x$ en $0^{+}$ : croissance comparée, la limite vaut $0$.
- $\ln(x - 1)$ en $1^{+}$ : $x - 1 \to 0^{+}$ et $\lim\limits_{X \to 0^{+}} \ln X = -\infty$ (composition).
- $x - \ln x$ en $+\infty$ : forme « $\infty - \infty$ » ; on factorise, $x\left(1 - \dfrac{\ln x}{x}\right)$, et la parenthèse tend vers $1$.
- $\dfrac{\ln(1 + x)}{x}$ en $0$ : nombre dérivé de $x \mapsto \ln(1 + x)$ en $0$, égal à $\dfrac{1}{1 + 0} = 1$.

::: resultat
$x\ln x \to 0$ ; $\ln(x - 1) \to -\infty$ ; $x - \ln x \to +\infty$ ; $\dfrac{\ln(1 + x)}{x} \to 1$.
:::

::: attention Erreur fréquente
Appliquer une croissance comparée à une **différence** : on factorise d'abord pour obtenir un produit.
:::""",
    },

    # ================================================================ quiz 3 : équations, seuils, étude de fonction
    {
        "id": "c1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Équation ln A = ln B",
        "partie": "Équations, inéquations et seuils",
        "enonce": r"Résoudre $\ln(3x - 2) = \ln(x + 4)$. Donner la solution.",
        "nature": "nombre",
        "reponses": ["3"],
        "placeholder": "un nombre",
        "acceptees": ["3", "3,0", "6/2"],
        "refusees": ["1", "6", "-3", "2"],
        "explication": r"""1. Existence : $3x - 2 \gt 0$ et $x + 4 \gt 0$, soit $x \gt \frac{2}{3}$.
2. $\ln$ est strictement croissante : $\ln A = \ln B \iff A = B$, donc $3x - 2 = x + 4$, soit $2x = 6$.
3. $x = 3$ vérifie bien $x \gt \frac{2}{3}$.

::: resultat
$S = \{3\}$
:::

::: attention Erreur fréquente
Oublier l'étape 1 : une solution de $A = B$ qui rend $A$ ou $B$ négatif doit être rejetée.
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Inéquation",
        "partie": "Équations, inéquations et seuils",
        "enonce": r"L'ensemble des solutions de $\ln(x - 1) \lt 2$ est :",
        "choix": [
            r"$\left]1\,;1 + e^{2}\right[$",
            r"$\left]-\infty\,;1 + e^{2}\right[$",
            r"$\left]1\,;3\right[$",
            r"$\left]1 + e^{2}\,;+\infty\right[$",
        ],
        "bonne": 0,
        "explication": r"""1. Existence : $x - 1 \gt 0$, soit $x \gt 1$.
2. $2 = \ln\left(e^{2}\right)$ et $\ln$ est strictement croissante : $\ln(x - 1) \lt \ln\left(e^{2}\right) \iff x - 1 \lt e^{2}$.
3. On croise : $1 \lt x \lt 1 + e^{2}$.

::: resultat
$S = \left]1\,;1 + e^{2}\right[$ (avec $1 + e^{2} \approx 8{,}39$).
:::

::: attention Erreur fréquente
Oublier la condition $x \gt 1$ (on obtiendrait $]-\infty\,;1 + e^{2}[$) ou écrire $x - 1 \lt 2$ : on compare à $e^{2}$, pas à $2$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Seuil",
        "partie": "Équations, inéquations et seuils",
        "enonce": r"Remettre dans l'ordre la recherche du plus petit entier $n$ tel que $0{,}85^{n} \lt 0{,}01$.",
        "etapes": [
            r"$0{,}85^{n} \lt 0{,}01 \iff \ln\left(0{,}85^{n}\right) \lt \ln 0{,}01$, car $\ln$ est strictement croissante.",
            r"$\iff n\ln 0{,}85 \lt \ln 0{,}01$",
            r"$\iff n \gt \dfrac{\ln 0{,}01}{\ln 0{,}85}$, car $\ln 0{,}85 \lt 0$ : le sens change.",
            r"$\dfrac{\ln 0{,}01}{\ln 0{,}85} \approx 28{,}3$, donc le plus petit entier est $n = 29$.",
        ],
        "explication": r"""Méthode du seuil : on **prend le logarithme**, on utilise $\ln\left(q^{n}\right) = n\ln q$, puis on divise par $\ln q$ en surveillant son signe.

Contrôle : $0{,}85^{28} \approx 0{,}010\,6$ et $0{,}85^{29} \approx 0{,}009\,0$.

::: resultat
Le plus petit entier est $n = 29$.
:::

::: attention Erreur fréquente
Garder le sens « $\lt$ » en divisant par $\ln 0{,}85$, qui est **négatif** : on obtiendrait $n \lt 28{,}3$, ce qui est absurde.
:::""",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Minimum",
        "partie": r"Étude d'une fonction avec $\ln$",
        "enonce": r"Sur $]0\,;+\infty[$, la fonction $f : x \mapsto x - \ln x$ admet un minimum égal à :",
        "choix": [r"$1$", r"$0$", r"$e - 1$", r"$-1$"],
        "bonne": 0,
        "explication": r"""$f'(x) = 1 - \dfrac{1}{x} = \dfrac{x - 1}{x}$, du signe de $x - 1$ puisque $x \gt 0$.

$f$ est décroissante sur $]0\,;1]$ et croissante sur $[1\,;+\infty[$ : le minimum est atteint en $1$.

$$f(1) = 1 - \ln 1 = 1 - 0$$

::: resultat
Le minimum de $f$ vaut $1$, atteint en $x = 1$ ; en particulier $x - \ln x \ge 1 \gt 0$.
:::

::: attention Erreur fréquente
Donner $0$ en pensant à $\ln 1 = 0$ : le minimum est la valeur $f(1) = 1 - 0 = 1$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux du bac",
        "partie": r"Étude d'une fonction avec $\ln$",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Pour tout réel $x \gt 0$, $\ln x \le x - 1$.",
            r"L'équation $\ln x = -5$ n'a pas de solution.",
            r"Pour tout réel $x \neq 0$, $\ln\left(x^{2}\right) = 2\ln|x|$.",
            r"La fonction $\ln$ est convexe sur $]0\,;+\infty[$.",
            r"Pour tout réel $x \gt 0$, $\ln x \lt x$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- $d(x) = x - 1 - \ln x$ a pour minimum $d(1) = 0$ : $\ln x \le x - 1$ (la courbe est sous sa tangente en $1$).
- $\ln$ prend toutes les valeurs réelles : $\ln x = -5 \iff x = e^{-5}$.
- $x^{2} = |x|^{2}$ avec $|x| \gt 0$, donc $\ln\left(x^{2}\right) = 2\ln|x|$ (et non $2\ln x$, qui n'existe pas pour $x \lt 0$).
- $\ln''(x) = -\dfrac{1}{x^{2}} \lt 0$ : $\ln$ est **concave**.
- $\ln x \le x - 1 \lt x$.

::: resultat
Vraies : $\ln x \le x - 1$, $\ln\left(x^{2}\right) = 2\ln|x|$ et $\ln x \lt x$.
:::

::: attention Erreur fréquente
Penser que $\ln x$ est toujours positif ou qu'il ne peut pas valoir $-5$ : sur $]0\,;1[$, $\ln$ prend toutes les valeurs négatives.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice86", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Définition et propriétés algébriques",
        "intro": "Passer de l'exponentielle au logarithme et utiliser les règles de calcul.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dérivée, variations et limites",
        "intro": "Dériver ln u, lire le signe de ln x, tangente, croissances comparées et composition.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Équations, seuils et étude de fonction",
        "intro": "Résoudre avec ln, trouver un seuil, étudier une fonction et trancher des vrai-faux du bac.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
