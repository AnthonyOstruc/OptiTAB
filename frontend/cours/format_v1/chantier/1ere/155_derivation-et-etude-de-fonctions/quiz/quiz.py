# -*- coding: utf-8 -*-
"""Quiz du chapitre « Dérivation, variations et courbes représentatives » (mathématiques Première, notion 155).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbes et tangentes calculées point par point, triangles de pente, quatre dérivées,
boîte découpée dans une plaque, courbe de f′, épreuve des trottinettes).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_155.txt).
Données différentes du cours (x², 1/x, √x en 0, x³ − 3x, x + 1/x ≥ 2, 1,003², √2 par Newton, 3/x², 1/x⁴, enclos le
long d'un mur), des exercices (x³ − 6x² + 9x + 1, tangente y = −3x + 5, boîte cylindrique…) et de la fiche :
tangente y = −3x + 4 en 2, 2x² − x en 2, parabole −0,25x² + 0,5x + 3, x⁶, 1/x³, √x en 4, x²(x + 3),
(3x − 2)(x² + 1), (2x + 1)/(x − 3), quatre dérivées autour de 2, x³ − 12x + 5 sur [0 ; 4], x³ − 6x impaire,
f(3) = 5 et f′(3) = −2, boîte dans une plaque de 12 cm, f′ = 0,5(x + 1)(x − 3), x² + 16/x ;
épreuve : bénéfice B(x) = −x³ + 15x² − 48x − 10 d'une location de trottinettes.
"""

_CHAPITRE = {
    "notion": 155,
    "titre": "Dérivation, variations et courbes représentatives",
    "parties": [
        "Taux de variation et nombre dérivé",
        "Tangente à une courbe",
        "Fonction dérivée",
        "Opérations sur les fonctions dérivables",
        "Dérivée et variations",
        "Fonctions paires et impaires",
        "Automatismes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : nombre dérivé, tangente, dérivées usuelles
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire l'équation d'une tangente",
        "partie": "Tangente à une courbe",
        "enonce": r"La tangente à la courbe d'une fonction $f$ au point d'abscisse $2$ a pour équation $y = -3x + 4$. On peut en déduire que $f(2) = -3$.",
        "reponse": False,
        "explication": r"""1. **Ce que contient l'équation** : la tangente en $2$ s'écrit $y = f'(2)(x - 2) + f(2)$ ; son coefficient directeur est $f'(2)$ et elle passe par le point de contact $A(2\,;f(2))$.
2. **Coefficient directeur** : le coefficient de $x$ vaut $-3$, donc $f'(2) = -3$.
3. **Ordonnée du point de contact** : on remplace $x$ par $2$ dans l'équation : $f(2) = -3 \times 2 + 4 = -2$.
4. **Conclusion** : $f(2) = -2$ ; c'est $f'(2)$, et non $f(2)$, qui vaut $-3$ (figure).

::: resultat
Faux : $f(2) = -2$ et $f'(2) = -3$.
:::

::: attention Erreur fréquente
Confondre $f(2)$ et $f'(2)$, ou prendre l'ordonnée à l'origine $4$ pour $f(2)$. Le coefficient de $x$ donne la pente $f'(2)$ ; l'image $f(2)$ est l'ordonnée de la tangente pour $x = 2$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Taux de variation",
        "partie": "Taux de variation et nombre dérivé",
        "enonce": r"Soit $f(x) = 2x^2 - x$. Pour $h \ne 0$, simplifier le taux de variation de $f$ entre $2$ et $2 + h$ : $\dfrac{f(2 + h) - f(2)}{h}$. Écrire le résultat en fonction de $h$.",
        "nature": "expression",
        "variable": "h",
        "reponses": ["7+2h"],
        "placeholder": "une expression en h",
        "acceptees": ["7+2h", "2h+7", "2*h+7", "(7h+2h^2)/h"],
        "refusees": ["7", "2h^2+7h", "9+2h", "7h", "7+h"],
        "explication": r"""1. **Image de $2 + h$** : $f(2 + h) = 2(2 + h)^2 - (2 + h) = 2(4 + 4h + h^2) - 2 - h = 2h^2 + 7h + 6$.
2. **Différence** : $f(2) = 8 - 2 = 6$, donc $f(2 + h) - f(2) = 2h^2 + 7h = h(2h + 7)$.
3. **Simplification** : comme $h \ne 0$, $\dfrac{h(2h + 7)}{h} = 7 + 2h$.
4. **Nombre dérivé** : quand $h$ tend vers $0$, $7 + 2h$ tend vers $7$ : $f'(2) = 7$, pente de la tangente en $A(2\,;6)$. Contrôle : $f'(x) = 4x - 1$ donne bien $f'(2) = 7$ (figure).

::: resultat
$\dfrac{f(2 + h) - f(2)}{h} = 7 + 2h$, d'où $f'(2) = 7$.
:::

::: attention Erreur fréquente
Développer $(2 + h)^2$ en $4 + h^2$, ou oublier de soustraire $f(2)$. Bon contrôle : le numérateur $f(2 + h) - f(2)$ doit valoir $0$ pour $h = 0$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Lire un nombre dérivé",
        "partie": "Tangente à une courbe",
        "enonce": r"La figure montre la courbe d'une fonction $f$ et sa tangente au point $A$ d'abscisse $2$. Que vaut $f'(2)$ ?",
        "figure": "a3_enonce",
        "choix": [r"$-\dfrac{1}{2}$", r"$-2$", r"$3$", r"$4$"],
        "bonne": 0,
        "explication": r"""1. **Méthode** : $f'(2)$ est le coefficient directeur de la tangente en $A$ ; on le lit avec deux points de la tangente situés sur des nœuds du quadrillage.
2. **Deux points** : $A(2\,;3)$ et $B(4\,;2)$ sont sur la tangente.
3. **Calcul** : $f'(2) = \dfrac{y_B - y_A}{x_B - x_A} = \dfrac{2 - 3}{4 - 2} = -\dfrac{1}{2}$ : on avance de $2$, on descend de $1$ (figure).
4. **Contrôle** : la tangente descend de gauche à droite, sa pente est bien négative.

::: resultat
$f'(2) = -\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Répondre $3$ (c'est $f(2)$, l'ordonnée de $A$), $4$ (l'ordonnée à l'origine de la tangente) ou $-2$ (quotient inversé : écart horizontal sur écart vertical).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Dérivées des fonctions usuelles",
        "partie": "Fonction dérivée",
        "enonce": r"Cocher les égalités justes (chaque fonction est dérivée sur un intervalle où elle est dérivable).",
        "choix": [
            r"$(x^6)' = 6x^5$",
            r"$\left(\dfrac{1}{x}\right)' = \dfrac{1}{x^2}$",
            r"$(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$ pour $x \gt 0$",
            r"$\left(\dfrac{1}{x^3}\right)' = -\dfrac{3}{x^4}$",
            r"$(x^2 + 7)' = 2x + 7$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Puissance** : $(x^n)' = nx^{n-1}$, donc $(x^6)' = 6x^5$ : juste.
2. **Inverse** : $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$ : il manque le signe moins, faux.
3. **Racine carrée** : $(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$ sur ${]0\,;+\infty[}$ ($\sqrt{\phantom{x}}$ n'est pas dérivable en $0$) : juste.
4. **Exposant négatif** : $\dfrac{1}{x^3} = x^{-3}$, de dérivée $-3x^{-4} = -\dfrac{3}{x^4}$ : juste.
5. **Constante** : la dérivée d'une constante est nulle, donc $(x^2 + 7)' = 2x$ : faux.

::: resultat
Justes : $(x^6)' = 6x^5$, $(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$ et $\left(\dfrac{1}{x^3}\right)' = -\dfrac{3}{x^4}$.
:::

::: attention Erreur fréquente
Garder la constante en dérivant ($7$ ne devient pas $7$ mais $0$), ou oublier le signe moins de $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$.
:::""",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Équation d'une tangente",
        "partie": "Tangente à une courbe",
        "enonce": r"Soit $f(x) = \sqrt{x}$ sur $[0\,;+\infty[$. Donner l'équation réduite de la tangente à la courbe de $f$ au point d'abscisse $4$ (écrire seulement l'expression en $x$ qui suit $y =$).",
        "nature": "expression",
        "variable": "x",
        "reponses": ["x/4+1"],
        "placeholder": "par exemple 2x-3",
        "acceptees": ["x/4+1", "0,25x+1", "1/4*x+1", "(x+4)/4", "0.25x+1"],
        "refusees": ["x/4+2", "x/4", "2(x-4)+1/4", "x/4-1"],
        "explication": r"""1. **Formule** : $T : y = f'(4)(x - 4) + f(4)$.
2. **Image** : $f(4) = \sqrt{4} = 2$.
3. **Nombre dérivé** : $f'(x) = \dfrac{1}{2\sqrt{x}}$, donc $f'(4) = \dfrac{1}{2 \times 2} = \dfrac{1}{4}$.
4. **Équation réduite** : $y = \dfrac{1}{4}(x - 4) + 2 = \dfrac{1}{4}x - 1 + 2 = \dfrac{1}{4}x + 1$ (figure).

::: resultat
$T : y = \dfrac{1}{4}x + 1$.
:::

::: attention Erreur fréquente
Inverser les rôles et écrire $y = 2(x - 4) + \dfrac{1}{4}$ : la pente est le nombre dérivé $f'(4) = \dfrac{1}{4}$, et $f(4) = 2$ est l'ordonnée du point de contact.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : règles de calcul, dérivée et variations
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dérivée d'un produit",
        "partie": "Opérations sur les fonctions dérivables",
        "enonce": r"La fonction $f(x) = x^2(x + 3)$ a pour dérivée $f'(x) = 2x \times 1 = 2x$.",
        "reponse": False,
        "explication": r"""1. **Méthode** : $f = uv$ avec $u(x) = x^2$ et $v(x) = x + 3$ ; on applique $(uv)' = u'v + uv'$.
2. **Dérivées** : $u'(x) = 2x$ et $v'(x) = 1$.
3. **Calcul** : $f'(x) = 2x(x + 3) + x^2 \times 1 = 2x^2 + 6x + x^2 = 3x^2 + 6x$.
4. **Contrôle** : en développant d'abord, $f(x) = x^3 + 3x^2$, d'où $f'(x) = 3x^2 + 6x$.

::: resultat
Faux : $f'(x) = 3x^2 + 6x$.
:::

::: attention Erreur fréquente
Dériver un produit en multipliant les dérivées : $(uv)' \ne u'v'$. La bonne formule est $(uv)' = u'v + uv'$.
:::""",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Dérivée d'un produit",
        "partie": "Opérations sur les fonctions dérivables",
        "enonce": r"Soit $f(x) = (3x - 2)(x^2 + 1)$ sur $\mathbb{R}$. Écrire $f'(x)$ sous forme développée.",
        "nature": "expression",
        "variable": "x",
        "reponses": ["9x^2-4x+3"],
        "placeholder": "par exemple 2x^2+x-1",
        "acceptees": ["9x^2-4x+3", "3(x^2+1)+(3x-2)*2x", "9*x^2-4*x+3", "3x^2+3+6x^2-4x"],
        "refusees": ["6x", "9x^2+3", "9x^2-4x", "6x^2", "9x^2+4x+3"],
        "explication": r"""1. **Méthode** : $f = uv$ avec $u(x) = 3x - 2$ et $v(x) = x^2 + 1$.
2. **Dérivées** : $u'(x) = 3$ et $v'(x) = 2x$.
3. **Formule** : $f'(x) = u'v + uv' = 3(x^2 + 1) + (3x - 2) \times 2x$.
4. **Développement** : $3x^2 + 3 + 6x^2 - 4x = 9x^2 - 4x + 3$.
5. **Contrôle** : $f(x) = 3x^3 - 2x^2 + 3x - 2$ donne directement $f'(x) = 9x^2 - 4x + 3$.

::: resultat
$f'(x) = 9x^2 - 4x + 3$.
:::

::: attention Erreur fréquente
Écrire $f'(x) = u'(x)v'(x) = 3 \times 2x = 6x$, ou perdre le signe en développant : $(3x - 2) \times 2x = 6x^2 - 4x$.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Dérivée d'un quotient",
        "partie": "Opérations sur les fonctions dérivables",
        "enonce": r"Soit $f(x) = \dfrac{2x + 1}{x - 3}$ sur ${]3\,;+\infty[}$. Quelle est l'expression de $f'(x)$ ?",
        "choix": [r"$\dfrac{-7}{(x - 3)^2}$", r"$\dfrac{7}{(x - 3)^2}$", r"$2$", r"$\dfrac{-5}{(x - 3)^2}$"],
        "bonne": 0,
        "explication": r"""1. **Méthode** : $f = \dfrac{u}{v}$ avec $u(x) = 2x + 1$ et $v(x) = x - 3$, non nul sur ${]3\,;+\infty[}$ : $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$.
2. **Dérivées** : $u'(x) = 2$ et $v'(x) = 1$.
3. **Numérateur** : $2(x - 3) - (2x + 1) \times 1 = 2x - 6 - 2x - 1 = -7$.
4. **Résultat** : $f'(x) = \dfrac{-7}{(x - 3)^2}$, toujours négatif : $f$ est décroissante sur ${]3\,;+\infty[}$.

::: resultat
$f'(x) = \dfrac{-7}{(x - 3)^2}$.
:::

::: attention Erreur fréquente
Inverser l'ordre du numérateur ($uv' - u'v$ donne $+7$) ou oublier la parenthèse : $-(2x + 1) = -2x - 1$, et non $-2x + 1$ (on trouverait $-5$).
:::""",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Signe de la dérivée et extremum",
        "partie": "Dérivée et variations",
        "enonce": r"Chaque expression donne $f'(x)$ pour tout réel $x$, où $f$ est une fonction dérivable sur $\mathbb{R}$. Associer chaque dérivée à la conclusion qu'elle donne sur $f$.",
        "gauche": [
            r"$f'(x) = -2(x - 2)$",
            r"$f'(x) = 3(x - 2)$",
            r"$f'(x) = 3(x - 2)^2$",
            r"$f'(x) = -(x - 2)^2 - 1$",
        ],
        "droite": [
            r"$f$ admet un maximum local en $2$",
            r"$f$ admet un minimum local en $2$",
            r"$f$ est croissante sur $\mathbb{R}$, sans extremum",
            r"$f$ est strictement décroissante sur $\mathbb{R}$",
        ],
        "explication": r"""1. **$f'(x) = -2(x - 2)$** : positive pour $x \lt 2$, négative pour $x \gt 2$ ; $f$ croît puis décroît : maximum local en $2$.
2. **$f'(x) = 3(x - 2)$** : négative puis positive ; $f$ décroît puis croît : minimum local en $2$.
3. **$f'(x) = 3(x - 2)^2$** : s'annule en $2$ mais reste positive ou nulle, sans changer de signe : pas d'extremum, $f$ est croissante sur $\mathbb{R}$.
4. **$f'(x) = -(x - 2)^2 - 1$** : toujours inférieure ou égale à $-1$, donc strictement négative : $f$ est strictement décroissante (figure).

::: resultat
$-2(x - 2)$ : maximum local en $2$ ; $3(x - 2)$ : minimum local en $2$ ; $3(x - 2)^2$ : croissante sans extremum ; $-(x - 2)^2 - 1$ : strictement décroissante.
:::

::: attention Erreur fréquente
Conclure à un extremum dès que $f'(2) = 0$ : il faut que $f'$ **change de signe** en $2$. Avec $3(x - 2)^2$, la dérivée s'annule sans changer de signe.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Extremum sur un intervalle",
        "partie": "Dérivée et variations",
        "enonce": r"Soit $f(x) = x^3 - 12x + 5$ sur l'intervalle $[0\,;4]$. Quelle est la valeur minimale de $f$ sur cet intervalle ?",
        "nature": "nombre",
        "reponses": ["-11"],
        "placeholder": "valeur du minimum",
        "tolerance": 0,
        "acceptees": ["-11", "−11", "-11,0"],
        "refusees": ["2", "5", "21", "-16", "11"],
        "explication": r"""1. **Dérivée** : $f'(x) = 3x^2 - 12 = 3(x^2 - 4) = 3(x - 2)(x + 2)$.
2. **Signe sur $[0\,;4]$** : $x + 2 \gt 0$, donc $f'(x)$ a le signe de $x - 2$ : négative sur $[0\,;2[$, positive sur ${]2\,;4]}$.
3. **Variations** : $f$ décroît sur $[0\,;2]$ puis croît sur $[2\,;4]$ : le minimum est atteint en $x = 2$.
4. **Valeur** : $f(2) = 8 - 24 + 5 = -11$ ; aux bornes, $f(0) = 5$ et $f(4) = 21$ sont plus grands (figure).

::: resultat
Le minimum de $f$ sur $[0\,;4]$ vaut $-11$ ; il est atteint en $x = 2$.
:::

::: attention Erreur fréquente
Répondre $2$ (l'abscisse du minimum, pas sa valeur), ou garder la racine $-2$ de $f'$, qui n'appartient pas à $[0\,;4]$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : variations, parité, automatismes
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Fonction impaire",
        "partie": "Fonctions paires et impaires",
        "enonce": r"La fonction $f$ définie sur $\mathbb{R}$ par $f(x) = x^3 - 6x$ est impaire.",
        "reponse": True,
        "explication": r"""1. **Ensemble de définition** : $\mathbb{R}$ est symétrique par rapport à $0$.
2. **Calcul de $f(-x)$** : $f(-x) = (-x)^3 - 6(-x) = -x^3 + 6x$.
3. **Comparaison** : $-f(x) = -(x^3 - 6x) = -x^3 + 6x$, donc $f(-x) = -f(x)$ pour tout réel $x$.
4. **Interprétation** : la courbe est symétrique par rapport à l'origine $O$ ; par exemple $f(2) = -4$ et $f(-2) = 4$ (figure).

::: resultat
Vrai : $f(-x) = -f(x)$ pour tout $x$, donc $f$ est impaire.
:::

::: attention Erreur fréquente
Conclure avec un seul exemple : $f(-2) = -f(2)$ ne prouve pas que $f$ est impaire ; il faut le calcul pour **tout** $x$. Un exemple suffit seulement pour prouver qu'une fonction n'est **pas** impaire.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Approximation affine",
        "partie": "Automatismes",
        "enonce": r"Une fonction $f$ dérivable vérifie $f(3) = 5$ et $f'(3) = -2$. Quelle valeur approchée de $f(3{,}02)$ donne l'approximation affine ?",
        "choix": [r"$4{,}96$", r"$5{,}04$", r"$4{,}98$", r"$4{,}6$"],
        "bonne": 0,
        "explication": r"""1. **Formule** : pour $h$ proche de $0$, $f(a + h) \approx f(a) + f'(a)\,h$.
2. **Valeurs** : $a = 3$ et $h = 3{,}02 - 3 = 0{,}02$.
3. **Calcul** : $f(3{,}02) \approx 5 + (-2) \times 0{,}02 = 5 - 0{,}04 = 4{,}96$.
4. **Contrôle** : $f'(3) \lt 0$, donc $f$ diminue près de $3$ : la valeur approchée doit être un peu inférieure à $5$.

::: resultat
$f(3{,}02) \approx 4{,}96$.
:::

::: attention Erreur fréquente
Oublier le signe de $f'(3)$ ($5{,}04$), oublier de multiplier par $f'(3)$ ($4{,}98$) ou prendre $h = 0{,}2$ ($4{,}6$).
:::""",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Problème d'optimisation",
        "partie": "Dérivée et variations",
        "enonce": r"Dans une plaque carrée de $12\ \mathrm{cm}$ de côté, on découpe un carré de côté $x$ à chaque coin, puis on plie les bords pour obtenir une boîte sans couvercle (figure). Remettre dans l'ordre les étapes de la recherche du volume maximal.",
        "figure": "c3_enonce",
        "etapes": [
            r"Choisir la variable : $x$, en centimètres, avec $0 \lt x \lt 6$",
            r"Exprimer le volume : $V(x) = x(12 - 2x)^2$",
            r"Dériver : $V'(x) = 12(x - 2)(x - 6)$",
            r"Étudier le signe : $V'(x) \gt 0$ sur ${]0\,;2[}$ et $V'(x) \lt 0$ sur ${]2\,;6[}$",
            r"Conclure : volume maximal $V(2) = 128\ \mathrm{cm^3}$",
        ],
        "explication": r"""1. **Variable** : on découpe $x$ de chaque côté, et il faut $12 - 2x \gt 0$ : $0 \lt x \lt 6$.
2. **Volume** : le fond est un carré de côté $12 - 2x$ et la hauteur vaut $x$ : $V(x) = x(12 - 2x)^2 = 4x^3 - 48x^2 + 144x$.
3. **Dérivée** : $V'(x) = 12x^2 - 96x + 144 = 12(x^2 - 8x + 12) = 12(x - 2)(x - 6)$.
4. **Signe** : sur ${]0\,;6[}$, $x - 6 \lt 0$ ; $V'(x)$ est positive avant $2$, négative après : $V$ croît puis décroît.
5. **Conclusion** : maximum en $x = 2$, boîte de $8 \times 8 \times 2$ : $V(2) = 128\ \mathrm{cm^3}$ (figure).

::: resultat
Variable, volume, dérivée, signe, conclusion : volume maximal $128\ \mathrm{cm^3}$, pour $x = 2\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Oublier l'intervalle $0 \lt x \lt 6$ et garder la racine $x = 6$ de $V'$ : elle donne une boîte de volume nul.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Lire la courbe de la dérivée",
        "partie": "Dérivée et variations",
        "enonce": r"La figure représente la courbe de la **dérivée** $f'$ d'une fonction $f$ définie sur $\mathbb{R}$. Cocher les affirmations justes.",
        "figure": "c4_enonce",
        "choix": [
            r"$f$ est croissante sur $[-1\,;3]$",
            r"$f$ admet un maximum local en $-1$",
            r"$f$ admet un minimum local en $1$",
            r"$f$ est décroissante sur $[-1\,;3]$",
            r"$f$ admet un minimum local en $3$",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Ce qu'on lit** : la courbe est celle de $f'$ ; on y lit le **signe** de $f'$ (au-dessus ou au-dessous de l'axe), pas les variations de $f$.
2. **Signe de $f'$** : $f'$ s'annule en $-1$ et en $3$ ; elle est positive sur ${]{-\infty}\,;-1[}$, négative sur ${]{-1}\,;3[}$, positive sur ${]3\,;+\infty[}$.
3. **Variations de $f$** : $f$ croît, puis décroît sur $[-1\,;3]$, puis croît.
4. **Extremums** : en $-1$, $f'$ passe de $+$ à $-$ : maximum local ; en $3$, de $-$ à $+$ : minimum local. En $1$, $f'$ est minimale mais reste négative : pas d'extremum de $f$ (figure).

::: resultat
Justes : maximum local en $-1$, décroissante sur $[-1\,;3]$, minimum local en $3$.
:::

::: attention Erreur fréquente
Lire la courbe de $f'$ comme si c'était celle de $f$ : son point le plus bas, en $1$, est le minimum de $f'$, pas un minimum de $f$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Minimum d'une fonction",
        "partie": "Dérivée et variations",
        "enonce": r"Soit $g(x) = x^2 + \dfrac{16}{x}$ sur ${]0\,;+\infty[}$. Quelle est la valeur minimale de $g$ ?",
        "nature": "nombre",
        "reponses": ["12"],
        "placeholder": "valeur du minimum",
        "tolerance": 0,
        "acceptees": ["12", "12,0"],
        "refusees": ["2", "8", "17", "20"],
        "explication": r"""1. **Dérivée** : $g'(x) = 2x - \dfrac{16}{x^2} = \dfrac{2x^3 - 16}{x^2} = \dfrac{2(x^3 - 8)}{x^2}$.
2. **Signe** : $x^2 \gt 0$ ; $x^3 - 8$ a le signe de $x - 2$ (la fonction cube est croissante et $2^3 = 8$) : $g' \lt 0$ sur ${]0\,;2[}$ et $g' \gt 0$ sur ${]2\,;+\infty[}$.
3. **Variations** : $g$ décroît sur ${]0\,;2]}$ puis croît sur $[2\,;+\infty[$ : minimum en $x = 2$.
4. **Valeur** : $g(2) = 4 + \dfrac{16}{2} = 12$ (figure).

::: resultat
Le minimum de $g$ vaut $12$ ; il est atteint en $x = 2$.
:::

::: attention Erreur fréquente
Mal dériver $\dfrac{16}{x}$ (en $16$ ou en $\dfrac{16}{x^2}$) : $\left(\dfrac{16}{x}\right)' = 16 \times \left(-\dfrac{1}{x^2}\right) = -\dfrac{16}{x^2}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_155", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nombre dérivé, tangente et dérivées usuelles",
        "intro": "Lire l'équation d'une tangente, simplifier un taux de variation, lire un nombre dérivé, dérivées des fonctions usuelles, équation d'une tangente.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Règles de calcul et variations",
        "intro": "Dérivée d'un produit et d'un quotient, signe de la dérivée et extremum, minimum sur un intervalle.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Parité, approximation et optimisation",
        "intro": "Fonction impaire, approximation affine, problème d'optimisation, lecture de la courbe de f′, minimum d'une fonction.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
