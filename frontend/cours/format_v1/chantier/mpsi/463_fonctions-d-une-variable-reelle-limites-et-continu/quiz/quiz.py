# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Fonctions d'une variable réelle : limites, continuité, dérivabilité » (MPSI, notion 463).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (taux d'accroissement de la racine carrée, prolongement de sin(3x)/x, dichotomie,
limites à gauche et à droite, bijection x + eˣ ; demi-tangentes de |ln x|, accroissements finis pour x³, point
fixe de 1 + sin(x)/5, encadrement de eˣ, méthode de Newton ; formule de Leibniz, cercle parcouru par e^{3it},
inflexion de ln(1 + x²), quatre degrés de régularité, inégalités de convexité).
Vérifications : verif_quiz.py (sympy). Parties = sections I à IX du cours (cours_464.txt) ; quiz _P[0:3], _P[3:6],
_P[6:9].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : (√(9 + x) − 3)/x,
sin(3x)/x, x² − 10 sur [3 ; 3,5], ⌊x⌋ en 3⁻, √x ln x, e^{1/x}, |x|/x, x + eˣ ; |ln x|, x³ sur [−1 ; 2],
1 + sin(x)/5, 1 + x < eˣ < 1 + x eˣ, Newton pour eˣ − 3 ; (x² sin x)⁽⁵⁾(0), e^{3it}, ln(1 + x²), √|x|,
x² cos(1/x), x|x|, x²|x|, sin x ≥ 2x/π ; épreuve : la fonction x/(eˣ − 1).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_463", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 463,
    "titre": "Fonctions d'une variable réelle : limites, continuité, dérivabilité",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : limites, continuité
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une limite en 0",
        "partie": _P[0],
        "enonce": r"Que vaut $\displaystyle\lim_{x \to 0} \dfrac{\sqrt{9 + x} - 3}{x}$ ?",
        "choix": [r"$\dfrac{1}{6}$", r"$\dfrac{1}{3}$", r"$0$", r"Elle n'existe pas : c'est une forme $\frac{0}{0}$."],
        "bonne": 0,
        "explication": r"""1. **Reconnaître un taux d'accroissement** : $\dfrac{\sqrt{9 + x} - 3}{x} = \dfrac{g(9 + x) - g(9)}{(9 + x) - 9}$ avec $g = \sqrt{\ }$, dérivable en $9$.
2. **Passer à la limite** : il tend vers $g'(9) = \dfrac{1}{2\sqrt{9}} = \dfrac{1}{6}$ : c'est la pente de la tangente à la courbe de la racine carrée au point d'abscisse $9$ (figure).
3. **Contrôler par la quantité conjuguée** : $\dfrac{\sqrt{9 + x} - 3}{x} = \dfrac{(9 + x) - 9}{x\left(\sqrt{9 + x} + 3\right)} = \dfrac{1}{\sqrt{9 + x} + 3} \longrightarrow \dfrac{1}{3 + 3}$.

::: resultat
$\displaystyle\lim_{x \to 0} \dfrac{\sqrt{9 + x} - 3}{x} = \dfrac{1}{6}$.
:::

::: attention Erreur fréquente
Conclure « forme $\frac{0}{0}$, donc pas de limite » : une forme indéterminée demande un calcul (taux d'accroissement, quantité conjuguée), elle ne signifie pas que la limite n'existe pas.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Prolongement par continuité",
        "partie": _P[1],
        "enonce": r"La fonction $g : x \mapsto \dfrac{\sin(3x)}{x}$, définie sur $\mathbb{R}^*$, se prolonge par continuité en $0$ en posant $g(0) = 3$.",
        "reponse": True,
        "explication": r"""1. **Faire apparaître la limite usuelle** : pour $x \ne 0$, $g(x) = 3 \times \dfrac{\sin(3x)}{3x}$.
2. **Composer** : quand $x \to 0$, $u = 3x$ tend vers $0$ sans être nul, et $\dfrac{\sin u}{u} \to 1$ ; donc $g(x) \to 3 \times 1 = 3$.
3. **Prolonger** : la limite est finie ; la fonction égale à $g$ sur $\mathbb{R}^*$ et à $3$ en $0$ est continue en $0$ : le « trou » de la courbe en $(0\,;3)$ est bouché (figure).

::: resultat
Vrai : $\dfrac{\sin(3x)}{x} \longrightarrow 3$, et le prolongement par continuité est $g(0) = 3$.
:::

::: attention Erreur fréquente
Poser $g(0) = 1$ en appliquant « $\frac{\sin x}{x} \to 1$ » sans ajuster : la limite usuelle porte sur $\frac{\sin u}{u}$ avec **le même** $u$ en haut et en bas.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Dichotomie",
        "partie": _P[2],
        "enonce": r"On cherche la solution de $x^2 - 10 = 0$ dans $[3\,;3{,}5]$ par dichotomie : à chaque étape, on coupe l'intervalle en deux et l'on garde la moitié où $x^2 - 10$ change de signe. Combien d'étapes faut-il au minimum pour obtenir un intervalle de longueur au plus $10^{-4}$ ?",
        "nature": "nombre",
        "reponses": ["13"],
        "acceptees": ["13"],
        "refusees": ["14", "12", "10", "4"],
        "tolerance": 0,
        "placeholder": "nombre d'étapes",
        "explication": r"""1. **Le théorème des valeurs intermédiaires** : $h(x) = x^2 - 10$ est continue, avec $h(3) = -1 \lt 0$ et $h(3{,}5) = 2{,}25 \gt 0$ ; la solution $\sqrt{10}$ est dans $[3\,;3{,}5]$, et chaque étape garde un intervalle qui la contient.
2. **La longueur** : elle part de $\frac{1}{2}$ et est divisée par $2$ à chaque étape ; après $n$ étapes, elle vaut $\dfrac{1}{2^{n+1}}$ ; les premières étapes donnent $[3\,;3{,}25]$, $[3{,}125\,;3{,}25]$, $[3{,}125\,;3{,}1875]$ (figure).
3. **L'inéquation** : $\dfrac{1}{2^{n+1}} \le 10^{-4}$ équivaut à $2^{n+1} \ge 10\,000$ ; or $2^{13} = 8\,192$ et $2^{14} = 16\,384$, donc $n + 1 \ge 14$.

::: resultat
$13$ étapes : l'intervalle obtenu a pour longueur $\frac{1}{16\,384} \approx 6{,}1 \times 10^{-5}$.
:::

::: attention Erreur fréquente
Répondre $14$ en oubliant que l'intervalle de départ a pour longueur $\frac{1}{2}$, et non $1$ : après $n$ étapes, la longueur est $\frac{b - a}{2^n}$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Limites à gauche et à droite",
        "partie": _P[0],
        "enonce": r"Associer chaque limite à sa valeur.",
        "gauche": [
            r"$\displaystyle\lim_{x \to 3^-} \lfloor x \rfloor$",
            r"$\displaystyle\lim_{x \to 0^+} \sqrt{x}\,\ln x$",
            r"$\displaystyle\lim_{x \to 0^+} \mathrm{e}^{1/x}$",
            r"$\displaystyle\lim_{x \to 0^-} \dfrac{|x|}{x}$",
        ],
        "droite": [r"$2$", r"$0$", r"$+\infty$", r"$-1$"],
        "explication": r"""1. **Partie entière** : pour $x \in [2\,;3[$, $\lfloor x \rfloor = 2$ ; la limite à gauche en $3$ vaut donc $2$, alors que $\lfloor 3 \rfloor = 3$ : saut en $3$ (figure).
2. **Croissances comparées et composition** : $\sqrt{x}\,\ln x = 2\sqrt{x}\,\ln\sqrt{x} \to 0$ quand $x \to 0^+$ (car $u\ln u \to 0$) ; et $\frac{1}{x} \to +\infty$ quand $x \to 0^+$, donc $\mathrm{e}^{1/x} \to +\infty$.
3. **Valeur absolue** : pour $x \lt 0$, $|x| = -x$ et $\frac{|x|}{x} = -1$ ; la limite à gauche vaut $-1$ (à droite, elle vaudrait $1$).

::: resultat
$2$ ; $0$ ; $+\infty$ ; $-1$.
:::

::: attention Erreur fréquente
Répondre $3$ pour $\lfloor x \rfloor$ en $3^-$ en « remplaçant $x$ par $3$ » : la partie entière n'est pas continue à gauche en $3$ ; juste avant $3$, elle vaut $2$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Théorème de la bijection",
        "partie": _P[2],
        "enonce": r"Soit $f : x \mapsto x + \mathrm{e}^x$, définie sur $\mathbb{R}$. Cocher les affirmations vraies.",
        "choix": [
            r"$f$ réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}$.",
            r"L'équation $x + \mathrm{e}^x = 0$ a une unique solution $\alpha$, et $-1 \lt \alpha \lt -\frac{1}{2}$.",
            r"$f\big([0\,;1]\big) = [1\,;1 + \mathrm{e}]$.",
            r"L'image par $f$ de l'intervalle $\left]-1\,;0\right[$ est un segment.",
            r"La bijection réciproque $f^{-1}$ est continue et strictement décroissante.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Bijection** : $f$ est continue et strictement croissante (somme de deux fonctions strictement croissantes), de limites $-\infty$ en $-\infty$ et $+\infty$ en $+\infty$ : elle réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}$ (vrai), et $f^{-1}$ est continue et strictement **croissante**, de même sens que $f$ (faux).
2. **Localiser $\alpha$** : $f(-1) = -1 + \mathrm{e}^{-1} \approx -0{,}63 \lt 0$ et $f\left(-\frac{1}{2}\right) = -\frac{1}{2} + \mathrm{e}^{-1/2} \approx 0{,}11 \gt 0$ : $0$ a un unique antécédent, entre $-1$ et $-\frac{1}{2}$ (vrai ; $\alpha \approx -0{,}567$, figure).
3. **Images d'intervalles** : $f$ croissante et continue donne $f([0\,;1]) = [f(0)\,;f(1)] = [1\,;1 + \mathrm{e}]$ (vrai) ; mais $f\big(\left]-1\,;0\right[\big) = \left]-1 + \mathrm{e}^{-1}\,;1\right[$ est un intervalle **ouvert** (faux).

::: resultat
Justes : $f$ réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}$ ; l'équation $x + \mathrm{e}^x = 0$ a une unique solution $\alpha$, avec $-1 \lt \alpha \lt -\frac{1}{2}$ ; $f\big([0\,;1]\big) = [1\,;1 + \mathrm{e}]$.
:::

::: attention Erreur fréquente
Croire que l'image d'un intervalle est toujours un segment : seule l'image d'un **segment** par une fonction continue est un segment ; un intervalle ouvert peut avoir une image ouverte.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : dérivabilité, accroissements finis, suites
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Dérivées à gauche et à droite",
        "partie": _P[3],
        "enonce": r"En $1$, la fonction $f : x \mapsto |\ln x|$, définie sur $\left]0\,;+\infty\right[$ :",
        "choix": [
            r"a une dérivée à gauche égale à $-1$ et une dérivée à droite égale à $1$ : elle n'est pas dérivable en $1$.",
            r"est dérivable, et $f'(1) = 0$.",
            r"n'est pas continue en $1$.",
            r"a une tangente verticale au point d'abscisse $1$.",
        ],
        "bonne": 0,
        "explication": r"""1. **Enlever la valeur absolue** : $\ln x \ge 0$ pour $x \ge 1$ et $\ln x \lt 0$ pour $0 \lt x \lt 1$ ; donc $f(x) = \ln x$ à droite de $1$ et $f(x) = -\ln x$ à gauche.
2. **Taux d'accroissement de chaque côté** : $\dfrac{f(x) - f(1)}{x - 1}$ vaut $\dfrac{\ln x}{x - 1} \to 1$ quand $x \to 1^+$, et $-\dfrac{\ln x}{x - 1} \to -1$ quand $x \to 1^-$.
3. **Conclure** : $f$ est continue en $1$, mais ses deux demi-tangentes ont des pentes $-1$ et $1$ différentes : la courbe a un **point anguleux** en $(1\,;0)$ (figure).

::: resultat
$f'_g(1) = -1$ et $f'_d(1) = 1$ : $f$ n'est pas dérivable en $1$.
:::

::: attention Erreur fréquente
Dériver « $|\ln x|$ » en $\frac{1}{x}$ et en déduire $f'(1) = 1$ : la valeur absolue change de formule de part et d'autre de $1$ ; il faut calculer les deux limites du taux d'accroissement.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Égalité des accroissements finis",
        "partie": _P[4],
        "enonce": r"Pour $f : x \mapsto x^3$ sur $[-1\,;2]$, il existe exactement un réel $c \in \left]-1\,;2\right[$ tel que $f'(c) = \dfrac{f(2) - f(-1)}{2 - (-1)}$.",
        "reponse": True,
        "explication": r"""1. **La pente de la corde** : $\dfrac{f(2) - f(-1)}{3} = \dfrac{8 - (-1)}{3} = 3$ ; le théorème garantit au moins un $c \in \left]-1\,;2\right[$ où la tangente est parallèle à la corde.
2. **Résoudre** : $f'(c) = 3c^2 = 3$ donne $c = 1$ ou $c = -1$.
3. **Garder l'intérieur** : $c = -1$ est une borne, exclue de l'intervalle ouvert ; il reste le seul $c = 1$, où la tangente $y = 3x - 2$ est parallèle à la corde $y = 3x + 2$ (figure).

::: resultat
Vrai : $c = 1$ est l'unique réel de $\left]-1\,;2\right[$ qui convient.
:::

::: attention Erreur fréquente
Compter aussi $c = -1$ : le théorème des accroissements finis donne $c$ **strictement** entre $a$ et $b$ ; il faut vérifier que chaque solution trouvée est bien dans $\left]a\,;b\right[$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Vitesse d'une suite récurrente",
        "partie": _P[5],
        "enonce": r"Soit $g(x) = 1 + \dfrac{\sin x}{5}$, $u_0 = 1$ et $u_{n+1} = g(u_n)$. On admet que $g$ a un unique point fixe $\ell$, et que $\ell \in \left[\frac{4}{5}\,;\frac{6}{5}\right]$. On a alors $|u_n - \ell| \le \left(\frac{1}{5}\right)^n |u_0 - \ell| \le \left(\frac{1}{5}\right)^{n+1}$. Quel est le plus petit entier $n$ pour lequel cette majoration garantit $|u_n - \ell| \le 10^{-6}$ ?",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["9", "7", "6", "5"],
        "tolerance": 0,
        "placeholder": "n",
        "explication": r"""1. **D'où vient la majoration** : $|g'(x)| = \frac{|\cos x|}{5} \le \frac{1}{5}$, donc $|u_{n+1} - \ell| = |g(u_n) - g(\ell)| \le \frac{1}{5}|u_n - \ell|$ (accroissements finis) ; et $|u_0 - \ell| = |1 - \ell| \le \frac{1}{5}$.
2. **L'inéquation** : $\left(\frac{1}{5}\right)^{n+1} \le 10^{-6}$ équivaut à $5^{n+1} \ge 10^6$ ; or $5^8 = 390\,625$ et $5^9 = 1\,953\,125$ : il faut $n + 1 \ge 9$.
3. **Contrôle** : $5^{-9} \approx 5{,}1 \times 10^{-7}$ convient ; l'erreur est divisée par $5$ au moins à chaque pas, la convergence est **géométrique** ; en pratique $\ell \approx 1{,}185$ (figure).

::: resultat
$n = 8$.
:::

::: attention Erreur fréquente
Répondre $9$ en résolvant $5^n \ge 10^6$ : on oublie le facteur $|u_0 - \ell| \le \frac{1}{5}$, qui fait gagner une étape.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une inégalité par les accroissements finis",
        "partie": _P[4],
        "enonce": r"Remettre dans l'ordre les étapes de la preuve : pour tout $x \gt 0$, $1 + x \lt \mathrm{e}^x \lt 1 + x\,\mathrm{e}^x$.",
        "etapes": [
            r"Soit $x \gt 0$ : $\exp$ est continue sur $[0\,;x]$ et dérivable sur $\left]0\,;x\right[.$",
            r"L'égalité des accroissements finis donne $c \in \left]0\,;x\right[$ tel que $\mathrm{e}^x - 1 = x\,\mathrm{e}^c.$",
            r"Comme $0 \lt c \lt x$ et que $\exp$ est strictement croissante, $1 \lt \mathrm{e}^c \lt \mathrm{e}^x.$",
            r"On multiplie par $x \gt 0$ : $x \lt \mathrm{e}^x - 1 \lt x\,\mathrm{e}^x$, d'où l'encadrement.",
        ],
        "explication": r"""1. **Les hypothèses d'abord** : la continuité sur le segment et la dérivabilité à l'intérieur autorisent le théorème.
2. **Le théorème** : il fournit un $c$ inconnu, mais **encadré** : $0 \lt c \lt x$ ; la pente de la corde entre $(0\,;1)$ et $(x\,;\mathrm{e}^x)$ est comprise entre les pentes des tangentes aux extrémités, $1$ et $\mathrm{e}^x$ (figure).
3. **Encadrer $\mathrm{e}^c$ puis multiplier** : la croissance de $\exp$ transmet l'encadrement de $c$, et la multiplication par $x \gt 0$ le conserve.

::: resultat
Pour tout $x \gt 0$, $1 + x \lt \mathrm{e}^x \lt 1 + x\,\mathrm{e}^x$.
:::

::: attention Erreur fréquente
Chercher à calculer $c$ : le théorème ne le donne pas, et l'on n'en a pas besoin ; tout le travail consiste à exploiter $a \lt c \lt b$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Méthode de Newton",
        "partie": _P[5],
        "enonce": r"On applique la méthode de Newton à $f(x) = \mathrm{e}^x - 3$, avec $x_0 = 1$ : $x_{n+1} = N(x_n)$, où $N(x) = x - \dfrac{f(x)}{f'(x)}$. Cocher les affirmations vraies.",
        "choix": [
            r"$x_1 = \dfrac{3}{\mathrm{e}}$.",
            r"$N(x) = x - 1 + 3\,\mathrm{e}^{-x}$.",
            r"$N'(\ln 3) = 0$ : c'est ce qui rend la convergence très rapide (quadratique).",
            r"$x_1 \lt \ln 3$.",
            r"La méthode gagne environ une décimale exacte par itération, comme une convergence géométrique.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La formule** : $f'(x) = \mathrm{e}^x$, donc $N(x) = x - \dfrac{\mathrm{e}^x - 3}{\mathrm{e}^x} = x - 1 + 3\,\mathrm{e}^{-x}$ (vrai), et $x_1 = N(1) = \dfrac{3}{\mathrm{e}} \approx 1{,}1036$ (vrai).
2. **Position** : $\ln 3 \approx 1{,}0986$, donc $x_1 \gt \ln 3$ (faux) ; la tangente en $x_0 = 1$ coupe l'axe des abscisses **après** la solution, car la courbe est convexe (figure).
3. **Vitesse** : $N'(x) = 1 - 3\,\mathrm{e}^{-x}$ s'annule en $\ln 3$ (vrai) ; l'erreur est alors élevée au carré à chaque pas, le nombre de décimales exactes **double** : ce n'est pas une décimale par pas (faux).

::: resultat
Justes : $x_1 = \dfrac{3}{\mathrm{e}}$ ; $N(x) = x - 1 + 3\,\mathrm{e}^{-x}$ ; $N'(\ln 3) = 0$, d'où la convergence quadratique.
:::

::: attention Erreur fréquente
Confondre convergence géométrique (erreur multipliée par $k \lt 1$) et convergence quadratique de Newton (erreur élevée au carré, environ) : la seconde double le nombre de décimales exactes à chaque itération.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : classe C^k, complexes, convexité
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Formule de Leibniz",
        "partie": _P[6],
        "enonce": r"Que vaut la dérivée cinquième de $x \mapsto x^2\sin x$ en $0$ ?",
        "choix": [r"$-20$", r"$20$", r"$0$", r"$-10$"],
        "bonne": 0,
        "explication": r"""1. **Leibniz** : $(x^2\sin x)^{(5)} = \displaystyle\sum_{k=0}^{5} \binom{5}{k}\,(x^2)^{(k)}\,\sin^{(5-k)}x$, avec $(x^2)' = 2x$, $(x^2)'' = 2$ et $(x^2)^{(k)} = 0$ pour $k \ge 3$.
2. **En $0$** : les termes $k = 0$ et $k = 1$ contiennent $x^2$ et $2x$, nuls en $0$ ; il reste $\binom{5}{2} \times 2 \times \sin^{(3)}(0)$.
3. **Calculer** : $\sin^{(3)} = -\cos$, donc $\sin^{(3)}(0) = -1$, et la valeur est $10 \times 2 \times (-1) = -20$ (figure).

::: resultat
$(x^2\sin x)^{(5)}(0) = -20$.
:::

::: attention Erreur fréquente
Oublier le coefficient binomial $\binom{5}{2} = 10$ (on trouve $-2$ ou $-10$), ou se tromper de signe : les dérivées de $\sin$ suivent le cycle $\cos$, $-\sin$, $-\cos$, $\sin$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pas de Rolle pour les fonctions complexes",
        "partie": _P[7],
        "enonce": r"Soit $f(t) = \mathrm{e}^{3\mathrm{i}t}$ sur $\left[0\,;\frac{2\pi}{3}\right]$. Comme $f(0) = f\left(\frac{2\pi}{3}\right)$, il existe $c \in \left]0\,;\frac{2\pi}{3}\right[$ tel que $f'(c) = 0$.",
        "reponse": False,
        "explication": r"""1. **Les valeurs aux bornes** : $f(0) = 1$ et $f\left(\frac{2\pi}{3}\right) = \mathrm{e}^{2\mathrm{i}\pi} = 1$ : elles sont bien égales.
2. **La dérivée** : $f'(t) = 3\mathrm{i}\,\mathrm{e}^{3\mathrm{i}t}$, de module $|f'(t)| = 3$ ; elle ne s'annule **jamais** : le point $f(t)$ fait un tour complet du cercle unité à vitesse constante (figure).
3. **Ce qui reste vrai** : le théorème de Rolle ne s'étend pas aux fonctions à valeurs complexes ; seule l'**inégalité** des accroissements finis subsiste : $|f(b) - f(a)| \le 3\,|b - a|$.

::: resultat
Faux : $f'$ ne s'annule pas, bien que $f(0) = f\left(\frac{2\pi}{3}\right)$.
:::

::: attention Erreur fréquente
Appliquer Rolle à $\mathrm{Re}\,f$ et à $\mathrm{Im}\,f$ et « recoller » : on obtient deux réels $c_1$ et $c_2$ en général **différents** (ici $c_1 = \frac{\pi}{3}$ pour $\cos(3t)$, $c_2 = \frac{\pi}{6}$ ou $\frac{\pi}{2}$ pour $\sin(3t)$), donc aucun point où les deux dérivées s'annulent ensemble.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Intervalle de convexité",
        "partie": _P[8],
        "enonce": r"Soit $f(x) = \ln(1 + x^2)$. Quel est le plus grand réel $b \gt 0$ tel que $f$ soit convexe sur $[-b\,;b]$ ?",
        "nature": "nombre",
        "reponses": ["1"],
        "acceptees": ["1"],
        "refusees": ["0", "2", "sqrt(3)", "1/2"],
        "tolerance": 0,
        "placeholder": "b",
        "explication": r"""1. **Dériver deux fois** : $f'(x) = \dfrac{2x}{1 + x^2}$, puis $f''(x) = \dfrac{2(1 + x^2) - 2x \times 2x}{(1 + x^2)^2} = \dfrac{2\left(1 - x^2\right)}{(1 + x^2)^2}$.
2. **Le signe de $f''$** : il est celui de $1 - x^2$ : positif sur $[-1\,;1]$, négatif ailleurs ; une fonction deux fois dérivable est convexe sur un intervalle si et seulement si $f'' \ge 0$ sur cet intervalle.
3. **Conclure** : $f$ est convexe sur $[-1\,;1]$, concave sur $\left[1\,;+\infty\right[$ ; les points d'abscisses $\pm 1$ sont des points d'inflexion, où la courbe traverse sa tangente (figure).

::: resultat
$b = 1$.
:::

::: attention Erreur fréquente
Écrire $f''(x) = \frac{2}{1 + x^2}$ en dérivant le numérateur seul : la dérivée d'un quotient a deux termes, et c'est le terme $-4x^2$ qui fait apparaître les inflexions.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Degrés de régularité",
        "partie": _P[6],
        "enonce": r"Les fonctions ci-dessous sont définies sur $\mathbb{R}$ ($x \mapsto x^2\cos\frac{1}{x}$ est prolongée par $0$ en $0$). Associer chacune à sa régularité en $0$.",
        "gauche": [r"$x \mapsto \sqrt{|x|}$", r"$x \mapsto x^2\cos\dfrac{1}{x}$", r"$x \mapsto x\,|x|$", r"$x \mapsto x^2\,|x|$"],
        "droite": [
            r"continue en $0$, non dérivable en $0$",
            r"dérivable sur $\mathbb{R}$, mais pas de classe $\mathcal{C}^1$",
            r"de classe $\mathcal{C}^1$, mais pas deux fois dérivable en $0$",
            r"de classe $\mathcal{C}^2$, mais pas trois fois dérivable en $0$",
        ],
        "explication": r"""1. **$\sqrt{|x|}$** : continue, mais $\dfrac{\sqrt{|x|}}{x}$ tend vers $\pm\infty$ en $0$ : tangente verticale, pas de dérivée.
2. **$x^2\cos\frac{1}{x}$** : en $0$, $\dfrac{f(x)}{x} = x\cos\frac{1}{x} \to 0$, donc $f'(0) = 0$ ; mais pour $x \ne 0$, $f'(x) = 2x\cos\frac{1}{x} + \sin\frac{1}{x}$, qui n'a pas de limite en $0$ : $f'$ n'est pas continue en $0$.
3. **$x|x|$ et $x^2|x|$** : $(x|x|)' = 2|x|$, continue mais non dérivable en $0$ ; $(x^2|x|)' = 3x|x|$ et $(x^2|x|)'' = 6|x|$, continue mais non dérivable en $0$ : chaque facteur $x$ ajoute un cran de régularité (figure).

::: resultat
$\sqrt{|x|}$ : continue, non dérivable ; $x^2\cos\frac{1}{x}$ : dérivable, pas $\mathcal{C}^1$ ; $x|x|$ : $\mathcal{C}^1$, pas deux fois dérivable ; $x^2|x|$ : $\mathcal{C}^2$, pas trois fois dérivable.
:::

::: attention Erreur fréquente
Croire « dérivable, donc $\mathcal{C}^1$ » : une fonction peut avoir une dérivée en tout point sans que cette dérivée soit continue, comme $x^2\cos\frac{1}{x}$, dont la dérivée oscille près de $0$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Inégalités de convexité",
        "partie": _P[8],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour tous $a, b \gt 0$, $\ln\left(\dfrac{a + b}{2}\right) \ge \dfrac{\ln a + \ln b}{2}$.",
            r"Pour tout $x \in \left[0\,;\frac{\pi}{2}\right]$, $\sin x \ge \dfrac{2x}{\pi}$.",
            r"La fonction $x \mapsto x^3$ est convexe sur $\mathbb{R}$.",
            r"Une fonction convexe et majorée sur $\mathbb{R}$ est constante.",
            r"Le produit de deux fonctions convexes sur $\mathbb{R}$ est convexe sur $\mathbb{R}$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Concavité** : $\ln$ est concave ($\ln'' \lt 0$), donc au-dessus de ses cordes : $\ln\left(\frac{a + b}{2}\right) \ge \frac{\ln a + \ln b}{2}$ (vrai) ; $\sin$ est concave sur $\left[0\,;\frac{\pi}{2}\right]$, donc au-dessus de la corde $y = \frac{2x}{\pi}$ joignant $(0\,;0)$ à $\left(\frac{\pi}{2}\,;1\right)$ (vrai, figure).
2. **Majorée** : si $f$ convexe n'est pas constante, l'une de ses pentes de corde est non nulle, et la courbe reste au-dessus de la droite qui la prolonge, qui tend vers $+\infty$ d'un côté : $f$ n'est pas majorée (vrai).
3. **Contre-exemples** : $(x^3)'' = 6x \lt 0$ pour $x \lt 0$ (faux) ; $x \mapsto x$ et $x \mapsto x^2$ sont convexes, leur produit $x^3$ ne l'est pas (faux).

::: resultat
Justes : $\ln\left(\dfrac{a + b}{2}\right) \ge \dfrac{\ln a + \ln b}{2}$ ; $\sin x \ge \dfrac{2x}{\pi}$ sur $\left[0\,;\frac{\pi}{2}\right]$ ; une fonction convexe et majorée sur $\mathbb{R}$ est constante.
:::

::: attention Erreur fréquente
Retenir « convexe, donc au-dessus de ses cordes » : c'est l'inverse. Une fonction convexe est sous ses cordes ; une fonction **concave**, comme $\ln$ ou $\sin$ sur $\left[0\,;\frac{\pi}{2}\right]$, est au-dessus.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Limites et continuité",
        "intro": "Limites en un point et à gauche ou à droite, prolongement par continuité, dichotomie, théorème de la bijection.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dérivabilité et accroissements finis",
        "intro": "Dérivées à gauche et à droite, égalité et inégalité des accroissements finis, vitesse d'une suite récurrente, méthode de Newton.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Classe Cᵏ, fonctions complexes, convexité",
        "intro": "Formule de Leibniz, degrés de régularité, fonctions à valeurs complexes, convexité et inégalités.",
        "duree": 9,
        "parties": _P[6:9],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
