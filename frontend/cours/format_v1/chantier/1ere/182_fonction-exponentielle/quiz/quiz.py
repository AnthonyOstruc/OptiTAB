# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Fonction exponentielle » (mathématiques Première, notion 182).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (calcul formel sympy + exécution des programmes).
Parties = sections I à VIII du cours (cours_170.txt).
Données différentes du cours (Euler h = 0,5, euler(n), e^{x+2}, e^{2x}·e^{−x+3}, e^{−0,5n}, e^{2x−1} = e^{x+3},
e^{3x} > e^{x+4}, (x − 2)e^x, (2x − 1)e^x, 100e^{−0,1t}), des exercices (e^{2x+3}·e^{−x}, e^{0,1}, e^{x−2} = 1,
e^t / e^{0,5t} / e^{−t} / e^{−0,5t}, 5 000e^{−0,2t}, 500e^{0,04t}, (x² − 3)e^x, Euler h = 0,5 et 0,25) et de la fiche :
3e^x (f' = f sans f(0) = 1), e^{0,7} ≈ 2,014 ; Euler h = 0,4 ; e^{3x}·e^{−x+1}, e^{4x}/e^{x−4}, (e^{−x})⁴, 1/e^{5−x} ;
3e^{−0,4n} ; courbe et axe ; e^{−0,04} ; e^{3x+1}·e^x = e^9 ; e^{x+5}/e^{2x} > 1 ; (3 − x)e^{2x} ; e^6/e^2 ;
4e^{−0,5t} ; e^{±1,5t}, e^{±0,4t} ; truites 800e^{0,15t} ; voiture 24 000e^{−0,2t} ; épreuve : médicament 5t·e^{−0,5t}.
"""

_CHAPITRE = {
    "notion": 182,
    "titre": "Fonction exponentielle",
    "parties": [
        "Définition de la fonction exponentielle",
        r"Méthode d’Euler : approcher la courbe et le nombre $e$",
        r"Relation fonctionnelle et notation $e^x$",
        "Signe, variations et courbe",
        "Équations et inéquations",
        r"Les fonctions $t \mapsto e^{kt}$ et $t \mapsto e^{-kt}$",
        "Modéliser une croissance ou une décroissance exponentielle",
        "Automatismes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : définition, Euler, calculs
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Définition",
        "partie": _P[0],
        "enonce": r"La fonction exponentielle est la seule fonction $f$ dérivable sur $\mathbb{R}$ qui vérifie $f' = f$.",
        "reponse": False,
        "explication": r"""1. **Un contre-exemple** : la fonction $g(x) = 3e^x$ est dérivable et $g'(x) = 3e^x = g(x)$ : elle vérifie aussi $g' = g$, mais $g(0) = 3$ (figure).
2. **Ce qui manque** : la définition exige **deux** conditions, $f' = f$ **et** $f(0) = 1$. C'est la seconde qui rend la fonction unique.
3. **Conclusion** : l'exponentielle est l'unique fonction dérivable telle que $f' = f$ et $f(0) = 1$.

::: resultat
Faux : il faut ajouter la condition $f(0) = 1$ ; par exemple $3e^x$ vérifie aussi $f' = f$.
:::

::: attention Erreur fréquente
Oublier la condition initiale $f(0) = 1$ : toutes les fonctions $x \mapsto C\,e^x$ ($C$ constante) vérifient $f' = f$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Méthode d'Euler",
        "partie": _P[1],
        "enonce": r"On applique la méthode d'Euler à l'exponentielle avec un pas $h = 0{,}4$, en partant de $y_0 = 1$ : à chaque étape, $y_{k+1} = (1 + h)\,y_k$. Quelle valeur approchée de $e^{1{,}2}$ obtient-on ?",
        "nature": "nombre",
        "reponses": ["2,744"],
        "placeholder": "un nombre",
        "acceptees": ["2,744", "2.744", "1,4^3"],
        "refusees": ["1,96", "3,8416", "4,2", "3,32"],
        "explication": r"""1. **Nombre de pas** : pour aller de $0$ à $1{,}2$ avec un pas de $0{,}4$, il faut $1{,}2 \div 0{,}4 = 3$ pas.
2. **Calcul** : $y_1 = 1{,}4$, $y_2 = 1{,}4^2 = 1{,}96$, $y_3 = 1{,}4^3 = 2{,}744$ (figure).
3. **Comparaison** : la calculatrice donne $e^{1{,}2} \approx 3{,}32$ ; le pas $0{,}4$ est grand, l'approximation est grossière (elle reste en dessous de la courbe).

::: resultat
La méthode d'Euler donne $e^{1{,}2} \approx 1{,}4^3 = 2{,}744$.
:::

::: attention Erreur fréquente
Ajouter $1{,}4$ à chaque pas ($3 \times 1{,}4 = 4{,}2$) au lieu de **multiplier** : la suite $(y_k)$ est géométrique de raison $1 + h$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Une seule exponentielle",
        "partie": _P[2],
        "enonce": r"Pour tout réel $x$, associer chaque expression à son écriture sous la forme d'une seule exponentielle.",
        "gauche": [r"$e^{3x} \times e^{-x+1}$", r"$\dfrac{e^{4x}}{e^{x-4}}$", r"$\left(e^{-x}\right)^4$", r"$\dfrac{1}{e^{5-x}}$"],
        "droite": [r"$e^{2x+1}$", r"$e^{3x+4}$", r"$e^{-4x}$", r"$e^{x-5}$"],
        "explication": r"""1. **Produit** : on additionne les exposants : $3x + (-x + 1) = 2x + 1$, d'où $e^{2x+1}$.
2. **Quotient** : on soustrait : $4x - (x - 4) = 3x + 4$, d'où $e^{3x+4}$.
3. **Puissance** : on multiplie l'exposant : $4 \times (-x) = -4x$, d'où $e^{-4x}$.
4. **Inverse** : $\dfrac{1}{e^{a}} = e^{-a}$ avec $a = 5 - x$, d'où $e^{-(5-x)} = e^{x-5}$.

::: resultat
$e^{3x} \times e^{-x+1} = e^{2x+1}$ ; $\dfrac{e^{4x}}{e^{x-4}} = e^{3x+4}$ ; $\left(e^{-x}\right)^4 = e^{-4x}$ ; $\dfrac{1}{e^{5-x}} = e^{x-5}$.
:::

::: attention Erreur fréquente
Oublier les parenthèses en soustrayant : $4x - (x - 4) = 3x + 4$ et non $3x - 4$.
:::""",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La suite $(e^{na})$",
        "partie": _P[2],
        "enonce": r"La suite $(u_n)$ est définie pour tout entier naturel $n$ par $u_n = 3e^{-0{,}4n}$. Cette suite est :",
        "choix": [
            r"géométrique de raison $e^{-0{,}4}$, et décroissante",
            r"géométrique de raison $-0{,}4$",
            r"arithmétique de raison $-0{,}4$",
            r"géométrique de raison $e^{-0{,}4}$, et croissante",
        ],
        "bonne": 0,
        "explication": r"""1. **Quotient de deux termes consécutifs** : $u_{n+1} = 3e^{-0{,}4(n+1)} = 3e^{-0{,}4n} \times e^{-0{,}4} = e^{-0{,}4} \times u_n$.
2. **Nature** : la suite est géométrique, de premier terme $u_0 = 3$ et de raison $q = e^{-0{,}4} \approx 0{,}670$ (figure).
3. **Sens de variation** : $0 < q < 1$ et $u_0 > 0$, donc la suite est décroissante.

::: resultat
$(u_n)$ est géométrique de raison $e^{-0{,}4}$, et décroissante.
:::

::: attention Erreur fréquente
Prendre l'exposant $-0{,}4$ pour la raison : la raison est $e^{-0{,}4}$, un nombre strictement positif.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Règles de calcul",
        "partie": _P[2],
        "enonce": r"Cocher les égalités vraies **pour tout réel** $x$.",
        "choix": [
            r"$e^{x+1} = e \times e^x$",
            r"$e^{2x} = 2e^x$",
            r"$\left(e^{x}\right)^3 = e^{3x}$",
            r"$e^{x} + e^{x} = e^{2x}$",
            r"$e^{-x} \times e^{x+2} = e^2$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **$e^{x+1}$** : $e^{x+1} = e^x \times e^1 = e \times e^x$ : vraie.
2. **$e^{2x}$** : $e^{2x} = \left(e^x\right)^2$ ; pour $x = 0$, $e^0 = 1$ alors que $2e^0 = 2$ : fausse.
3. **Puissance** : $\left(e^x\right)^3 = e^{3x}$ : vraie.
4. **Somme** : $e^x + e^x = 2e^x$ ; pour $x = 0$ : $2 \neq 1$ : fausse.
5. **Produit** : $e^{-x} \times e^{x+2} = e^{-x + x + 2} = e^2$ : vraie.

::: resultat
Égalités vraies : $e^{x+1} = e \times e^x$ ; $\left(e^{x}\right)^3 = e^{3x}$ ; $e^{-x} \times e^{x+2} = e^2$.
:::

::: attention Erreur fréquente
Traiter une somme d'exponentielles comme un produit : $e^a \times e^b = e^{a+b}$, mais $e^a + e^b$ ne se simplifie pas.
:::""",
    },
    # ================================================================ quiz 2 : courbe, équations
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Position de la courbe",
        "partie": _P[3],
        "enonce": r"La courbe de la fonction exponentielle coupe l'axe des abscisses en un point d'abscisse négative.",
        "reponse": False,
        "explication": r"""1. **Signe** : pour tout réel $x$, $e^x > 0$.
2. **Conséquence** : la courbe est entièrement **au-dessus** de l'axe des abscisses ; pour $x$ très négatif, elle s'en rapproche sans jamais l'atteindre (figure).
3. **Équation** : l'équation $e^x = 0$ n'a donc aucune solution.

::: resultat
Faux : $e^x > 0$ pour tout réel $x$, la courbe ne coupe jamais l'axe des abscisses.
:::

::: attention Erreur fréquente
Se fier à une calculatrice qui affiche $0$ pour $e^{-30}$ : la valeur est très petite ($\approx 9 \times 10^{-14}$) mais strictement positive.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Tangente en 0",
        "partie": _P[3],
        "enonce": r"Avec la tangente à la courbe de l'exponentielle au point d'abscisse $0$, quelle valeur approchée de $e^{-0{,}04}$ obtient-on ?",
        "choix": [r"$0{,}96$", r"$1{,}04$", r"$1$", r"$-0{,}04$"],
        "bonne": 0,
        "explication": r"""1. **Tangente en $0$** : elle a pour équation $y = x + 1$ (coefficient directeur $e^0 = 1$, point $(0\,;1)$).
2. **Approximation** : pour $h$ proche de $0$, $e^h \approx 1 + h$ (figure).
3. **Application** : avec $h = -0{,}04$, $e^{-0{,}04} \approx 1 - 0{,}04 = 0{,}96$ ; la calculatrice donne $0{,}9608$.

::: resultat
$e^{-0{,}04} \approx 0{,}96$.
:::

::: attention Erreur fréquente
Perdre le signe de $h$ : $e^{-0{,}04} \approx 1 + (-0{,}04)$, et non $1 + 0{,}04$. Une exponentielle d'un nombre négatif est inférieure à $1$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Résoudre une équation",
        "partie": _P[4],
        "enonce": r"Résoudre dans $\mathbb{R}$ l'équation $e^{3x+1} \times e^{x} = e^{9}$. Donner la solution.",
        "nature": "nombre",
        "reponses": ["2"],
        "placeholder": "un nombre",
        "acceptees": ["2", "8/4"],
        "refusees": ["8/3", "9/4", "5/2", "4"],
        "explication": r"""1. **Une seule exponentielle** : $e^{3x+1} \times e^{x} = e^{3x + 1 + x} = e^{4x+1}$.
2. **Comparer les exposants** : $e^{4x+1} = e^9 \iff 4x + 1 = 9$, car l'exponentielle est strictement croissante.
3. **Résoudre** : $4x = 8$, donc $x = 2$.

::: resultat
$S = \{2\}$.
:::

::: attention Erreur fréquente
Oublier le facteur $e^{x}$ en écrivant directement $3x + 1 = 9$ : on trouverait $x = \dfrac{8}{3}$, qui ne vérifie pas l'équation.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Résoudre une inéquation",
        "partie": _P[4],
        "enonce": r"On résout dans $\mathbb{R}$ l'inéquation $\dfrac{e^{x+5}}{e^{2x}} > 1$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Écrire le membre de gauche en une seule exponentielle : $e^{x+5-2x} = e^{-x+5}$",
            r"Écrire $1$ sous la forme $e^0$ : l'inéquation devient $e^{-x+5} > e^0$",
            r"Comparer les exposants, même sens car l'exponentielle est croissante : $-x + 5 > 0$",
            r"Conclure : $x < 5$, donc $S = \,]{-\infty}\,;5[$",
        ],
        "explication": r"""1. **Une seule exponentielle** : on soustrait les exposants du quotient : $(x + 5) - 2x = -x + 5$.
2. **Le nombre $1$** : $1 = e^0$, d'où $e^{-x+5} > e^0$.
3. **Exposants** : $e^a > e^b \iff a > b$ (figure : $e^X > 1$ exactement quand $X > 0$), d'où $-x + 5 > 0$.
4. **Résolution** : $-x > -5$, donc $x < 5$ (on change le sens en multipliant par $-1$).

::: resultat
Ordre : une seule exponentielle → $1 = e^0$ → comparaison des exposants → $S = \,]{-\infty}\,;5[$.
:::

::: attention Erreur fréquente
Garder le sens de l'inégalité en passant de $-x > -5$ à $x > 5$ : multiplier par un nombre négatif change le sens.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Produit et signe",
        "partie": _P[4],
        "enonce": r"On considère la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = (3 - x)\,e^{2x}$. Cocher les affirmations justes.",
        "choix": [
            r"$f(x) = 0 \iff x = 3$",
            r"$f(x) > 0 \iff x < 3$",
            r"$f(x)$ est du signe de $e^{2x}$, donc toujours positif",
            r"$f(-1) > 0$",
            r"L'équation $e^{2x} = 0$ a pour solution $x = 0$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le facteur exponentiel** : $e^{2x} > 0$ pour tout réel $x$ ; il ne s'annule jamais (l'équation $e^{2x} = 0$ n'a aucune solution).
2. **Le signe vient de l'autre facteur** : $f(x)$ a le signe de $3 - x$ (figure) ; $f(x) = 0 \iff 3 - x = 0 \iff x = 3$.
3. **Signe** : $3 - x > 0 \iff x < 3$ ; donc $f(x) > 0$ pour $x < 3$ et $f(x) < 0$ pour $x > 3$.
4. **Valeur** : $f(-1) = 4e^{-2} > 0$.

::: resultat
Affirmations justes : $f(x) = 0 \iff x = 3$ ; $f(x) > 0 \iff x < 3$ ; $f(-1) > 0$.
:::

::: attention Erreur fréquente
Croire que le produit a le signe de l'exponentielle : $e^{2x}$ est toujours positif, c'est donc l'**autre** facteur qui donne le signe.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : e^{kt}, modèles, automatismes
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Quotient d'exponentielles",
        "partie": _P[7],
        "enonce": r"$\dfrac{e^{6}}{e^{2}} = e^{3}$.",
        "reponse": False,
        "explication": r"""1. **Règle** : pour un quotient, on **soustrait** les exposants : $\dfrac{e^a}{e^b} = e^{a-b}$.
2. **Calcul** : $\dfrac{e^6}{e^2} = e^{6-2} = e^4$.
3. **Contrôle** : $e^4 \approx 54{,}6$ et $e^3 \approx 20{,}1$ : les deux nombres sont différents.

::: resultat
Faux : $\dfrac{e^{6}}{e^{2}} = e^{4}$.
:::

::: attention Erreur fréquente
Diviser les exposants ($6 \div 2 = 3$) : pour un quotient, on soustrait les exposants ; on ne les divise jamais.
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Dériver $e^{at}$",
        "partie": _P[5],
        "enonce": r"Soit $g(t) = 4e^{-0{,}5t}$. Quel est le coefficient directeur de la tangente à la courbe de $g$ au point d'abscisse $0$ ?",
        "nature": "nombre",
        "reponses": ["-2"],
        "placeholder": "un nombre",
        "acceptees": ["-2"],
        "refusees": ["-0,5", "2", "4", "-4"],
        "explication": r"""1. **Dérivée** : $\left(e^{at}\right)' = a\,e^{at}$, donc $g'(t) = 4 \times (-0{,}5)\,e^{-0{,}5t} = -2e^{-0{,}5t}$.
2. **En $0$** : $g'(0) = -2e^{0} = -2$.
3. **Tangente** : elle passe par $(0\,;4)$ avec un coefficient directeur $-2$ : $y = -2t + 4$ (figure).

::: resultat
Le coefficient directeur vaut $g'(0) = -2$.
:::

::: attention Erreur fréquente
Oublier le facteur $4$ (on trouverait $-0{,}5$) ou le facteur $-0{,}5$ (on trouverait $4$) : la dérivée de $4e^{-0{,}5t}$ est $4 \times (-0{,}5)\,e^{-0{,}5t}$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Reconnaître les courbes",
        "partie": _P[5],
        "enonce": r"On a tracé les courbes $\mathscr{C}_1$, $\mathscr{C}_2$, $\mathscr{C}_3$ et $\mathscr{C}_4$ de quatre fonctions (figure). Associer chaque courbe à sa fonction.",
        "figure": "c3_enonce",
        "gauche": [r"$\mathscr{C}_1$", r"$\mathscr{C}_2$", r"$\mathscr{C}_3$", r"$\mathscr{C}_4$"],
        "droite": [r"$t \mapsto e^{-0{,}4t}$", r"$t \mapsto e^{1{,}5t}$", r"$t \mapsto e^{-1{,}5t}$", r"$t \mapsto e^{0{,}4t}$"],
        "explication": r"""1. **Sens de variation** : pour $k > 0$, $t \mapsto e^{kt}$ est croissante et $t \mapsto e^{-kt}$ décroissante. Les courbes croissantes, $\mathscr{C}_2$ et $\mathscr{C}_4$, correspondent à $e^{1{,}5t}$ et $e^{0{,}4t}$ ; les décroissantes, $\mathscr{C}_1$ et $\mathscr{C}_3$, à $e^{-0{,}4t}$ et $e^{-1{,}5t}$.
2. **Pente en $0$** : la tangente en $0$ à la courbe de $t \mapsto e^{kt}$ a pour coefficient directeur $k$ ; plus $|k|$ est grand, plus la courbe est raide (figure).
3. **Conclusion** : $\mathscr{C}_2$, la plus raide des croissantes, est celle de $e^{1{,}5t}$ ; $\mathscr{C}_3$, la plus raide des décroissantes, celle de $e^{-1{,}5t}$.

::: resultat
$\mathscr{C}_1$ → $e^{-0{,}4t}$ ; $\mathscr{C}_2$ → $e^{1{,}5t}$ ; $\mathscr{C}_3$ → $e^{-1{,}5t}$ ; $\mathscr{C}_4$ → $e^{0{,}4t}$.
:::

::: attention Erreur fréquente
Chercher le point de départ : les quatre courbes passent toutes par $(0\,;1)$. Ce qui les distingue, c'est le sens de variation et la pente $k$ en $0$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Taux d'évolution",
        "partie": _P[6],
        "enonce": r"Dans un bassin, le nombre de truites est modélisé par $P(t) = 800\,e^{0{,}15t}$, où $t$ est le temps en mois. Chaque mois, le nombre de truites augmente d'environ :",
        "choix": [r"$16{,}2\,\%$", r"$15\,\%$", r"$1{,}5\,\%$", r"$116{,}2\,\%$"],
        "bonne": 0,
        "explication": r"""1. **Un mois plus tard** : $P(t + 1) = 800\,e^{0{,}15t + 0{,}15} = e^{0{,}15} \times P(t)$ : chaque mois, le nombre est multiplié par $e^{0{,}15} \approx 1{,}162$ (figure).
2. **Taux d'évolution** : multiplier par $1{,}162$ revient à augmenter de $1{,}162 - 1 = 0{,}162$, soit $16{,}2\,\%$.

::: resultat
Le nombre de truites augmente d'environ $16{,}2\,\%$ par mois ($e^{0{,}15} - 1 \approx 0{,}162$).
:::

::: attention Erreur fréquente
Prendre $k = 0{,}15$ pour le taux d'évolution : le taux est $e^{k} - 1$, ici $16{,}2\,\%$ et non $15\,\%$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Décroissance exponentielle",
        "partie": _P[6],
        "enonce": r"La valeur d'une voiture, en euros, est modélisée par $V(t) = 24\,000\,e^{-0{,}2t}$, où $t$ est son âge en années. Cocher les affirmations justes.",
        "choix": [
            r"$V$ est strictement décroissante sur $[0\,;{+\infty}[$",
            r"Chaque année, la valeur baisse de $20\,\%$",
            r"$V(5) = 24\,000\,e^{-1} \approx 8\,829$ €",
            r"Pour tout $t \geqslant 0$, $V'(t) = -0{,}2\,V(t)$",
            r"La valeur passe sous $12\,000$ € au cours de la troisième année",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Dérivée** : $V'(t) = 24\,000 \times (-0{,}2)\,e^{-0{,}2t} = -0{,}2\,V(t) < 0$ : $V$ est strictement décroissante ; deux affirmations justes.
2. **Taux annuel** : chaque année, $V$ est multipliée par $e^{-0{,}2} \approx 0{,}819$ : elle baisse d'environ $18{,}1\,\%$, pas de $20\,\%$.
3. **Valeur à $5$ ans** : $V(5) = 24\,000\,e^{-1} \approx 8\,829$ € : juste.
4. **Seuil** : $V(3) \approx 13\,171$ € et $V(4) \approx 10\,784$ € ; la valeur passe sous $12\,000$ € entre $3$ et $4$ ans, au cours de la **quatrième** année (figure).

::: resultat
Affirmations justes : $V$ est strictement décroissante ; $V(5) \approx 8\,829$ € ; $V'(t) = -0{,}2\,V(t)$.
:::

::: attention Erreur fréquente
Confondre « au bout de $3$ ans » et « au cours de la troisième année » : la troisième année va de $t = 2$ à $t = 3$ ; ici, le passage sous $12\,000$ € a lieu entre $t = 3$ et $t = 4$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_182", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Définition, méthode d'Euler et calculs",
        "intro": "Définition de l'exponentielle, méthode d'Euler, écrire une seule exponentielle, la suite $(e^{na})$, règles de calcul.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Courbe, équations et inéquations",
        "intro": "Position de la courbe, tangente en 0, équation, inéquation, signe d'un produit avec une exponentielle.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Fonctions $e^{kt}$ et modèles exponentiels",
        "intro": "Quotient d'exponentielles, dérivée de $e^{at}$, reconnaître les courbes, taux d'évolution, décroissance exponentielle.",
        "duree": 8,
        "parties": _P[5:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
