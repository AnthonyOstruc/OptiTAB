# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Analyse asymptotique » (MPSI, notion 468).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (équivalents d'un quotient, quotient (ln x)⁵ / x^(1/10), ln x et 2(√x − 1) près de 1,
substitutions, partie entière encadrée ; produit de développements, coefficients et dérivées, compensation,
asymptote oblique, minimum plat ; ordres de grandeur des suites, quantité conjuguée, Wallis, vitesses de
convergence, Stirling).
Vérifications : verif_quiz.py (limites, développements et équivalents recalculés par sympy, valeurs numériques
par mpmath).
Parties = sections I à V du cours (cours_469.txt) ; quiz _P[0:1], _P[1:3], _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_468", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 468,
    "titre": "Analyse asymptotique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : relations de comparaison (fonctions)
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Limite par équivalents",
        "partie": _P[0],
        "enonce": r"Que vaut $\displaystyle\lim_{x \to 0} \dfrac{\operatorname{sh}(2x)\tan(3x)}{1 - \cos(4x)}$ ?",
        "choix": [r"$\dfrac{3}{4}$", r"$\dfrac{3}{8}$", r"$3$", r"$\dfrac{3}{2}$"],
        "bonne": 0,
        "explication": r"""1. **Équivalents usuels et substitution** : $\operatorname{sh}(2x) \sim 2x$, $\tan(3x) \sim 3x$ et $1 - \cos(4x) \sim \dfrac{(4x)^2}{2} = 8x^2$ (figure).
2. **Produit et quotient** d'équivalents : $\dfrac{\operatorname{sh}(2x)\tan(3x)}{1 - \cos(4x)} \sim \dfrac{2x \times 3x}{8x^2} = \dfrac{6}{8}$.
3. **Conclure** : la fonction est équivalente à une constante non nulle, qui est donc sa limite : $\dfrac{3}{4}$.

::: resultat
La limite vaut $\dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Écrire $1 - \cos(4x) \sim \dfrac{4x^2}{2}$ : on substitue $4x$ **en entier**, d'où $(4x)^2 = 16x^2$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Croissances comparées",
        "partie": _P[0],
        "enonce": r"Au voisinage de $+\infty$, $(\ln x)^5 = o\left(x^{1/10}\right)$, bien que $(\ln x)^5 \gt x^{1/10}$ pour $x = \mathrm{e}^{100}$.",
        "reponse": True,
        "explication": r"""1. **Croissances comparées** : pour tous $\alpha \gt 0$ et $\beta \gt 0$, $(\ln x)^\beta = o\left(x^\alpha\right)$ en $+\infty$ ; ici $\beta = 5$ et $\alpha = \dfrac{1}{10}$.
2. **Le quotient** : avec $x = \mathrm{e}^t$, $\dfrac{(\ln x)^5}{x^{1/10}} = t^5\,\mathrm{e}^{-t/10}$ ; il vaut environ $4{,}5 \times 10^5$ pour $t = 100$, ne passe sous $1$ que vers $t \approx 282$, puis tend vers $0$ (figure).
3. **Lecture** : une relation $o$ décrit le comportement **à la limite** ; elle ne dit rien pour des valeurs particulières, même immenses comme $\mathrm{e}^{100}$.

::: resultat
Vrai : $(\ln x)^5 = o\left(x^{1/10}\right)$ en $+\infty$, même si le quotient reste grand très longtemps.
:::

::: attention Erreur fréquente
Tester quelques « grandes » valeurs et conclure que $(\ln x)^5$ l'emporte : la relation $o$ porte sur la limite du quotient, pas sur des valeurs isolées.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Se ramener en 0",
        "partie": _P[0],
        "enonce": r"Que vaut $\displaystyle\lim_{x \to 1} \dfrac{\ln x}{\sqrt{x} - 1}$ ?",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["1/2", "1", "0"],
        "tolerance": 0,
        "placeholder": "limite",
        "explication": r"""1. **Se ramener en $0$** : on pose $x = 1 + h$, avec $h \to 0$.
2. **Équivalents** : $\ln(1 + h) \sim h$ et $\sqrt{1 + h} - 1 = (1 + h)^{1/2} - 1 \sim \dfrac{h}{2}$ ; près de $1$, les courbes de $\ln x$ et de $2\left(\sqrt{x} - 1\right)$ se confondent (figure).
3. **Quotient** : $\dfrac{\ln(1 + h)}{\sqrt{1 + h} - 1} \sim \dfrac{h}{h/2} = 2$.

::: resultat
La limite vaut $2$.
:::

::: attention Erreur fréquente
Écrire $\sqrt{1 + h} - 1 \sim h$ : l'équivalent de $(1 + h)^\alpha - 1$ est $\alpha h$, ici $\dfrac{h}{2}$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Équivalents usuels et substitution",
        "partie": _P[0],
        "enonce": r"Associer chaque fonction à son équivalent simple en $0$.",
        "gauche": [r"$\mathrm{e}^{4x} - 1$", r"$1 - \cos(4x)$", r"$\sqrt{1 + 4x} - 1$", r"$\ln\left(1 + 4x^2\right)$"],
        "droite": [r"$4x$", r"$8x^2$", r"$2x$", r"$4x^2$"],
        "explication": r"""1. **Substituer $u = 4x$** dans les équivalents usuels : $\mathrm{e}^u - 1 \sim u = 4x$ et $1 - \cos u \sim \dfrac{u^2}{2} = 8x^2$ (figure).
2. **Puissance $\dfrac{1}{2}$** : $(1 + u)^{1/2} - 1 \sim \dfrac{u}{2}$, donc $\sqrt{1 + 4x} - 1 \sim 2x$.
3. **Substituer $u = 4x^2$** : $\ln(1 + u) \sim u$, donc $\ln\left(1 + 4x^2\right) \sim 4x^2$.

::: resultat
$\mathrm{e}^{4x} - 1 \to 4x$ ; $1 - \cos(4x) \to 8x^2$ ; $\sqrt{1 + 4x} - 1 \to 2x$ ; $\ln\left(1 + 4x^2\right) \to 4x^2$.
:::

::: attention Erreur fréquente
Oublier le coefficient $\dfrac{1}{2}$ : $\sqrt{1 + u} - 1 \sim \dfrac{u}{2}$ et $1 - \cos u \sim \dfrac{u^2}{2}$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Règles et pièges des équivalents",
        "partie": _P[0],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"En $+\infty$, $\lfloor 3x \rfloor \sim 3x$.",
            r"En $+\infty$, $x^2 + 5x \sim x^2$, donc $\mathrm{e}^{x^2 + 5x} \sim \mathrm{e}^{x^2}$.",
            r"En $0$, $x^2\cos\dfrac{1}{x} = O\left(x^2\right)$, mais ce n'est pas un $o\left(x^2\right)$.",
            r"Si $f \sim g$ au voisinage de $a$, alors $f - g \longrightarrow 0$ en $a$.",
            r"En $+\infty$, $x^{10} = o\left(\mathrm{e}^{x/10}\right)$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Encadrement** : $3x - 1 \lt \lfloor 3x \rfloor \le 3x$ et $3x - 1 \sim 3x$, donc $\lfloor 3x \rfloor \sim 3x$ (figure) ; et $\dfrac{x^2\cos(1/x)}{x^2} = \cos\dfrac{1}{x}$ est borné sans tendre vers $0$ : c'est un $O$, pas un $o$.
2. **Croissances comparées** : $x^\alpha = o\left(\mathrm{e}^{\gamma x}\right)$ pour tous $\alpha \gt 0$ et $\gamma \gt 0$, en particulier pour $\alpha = 10$ et $\gamma = \dfrac{1}{10}$.
3. **Les deux pièges** : $\dfrac{\mathrm{e}^{x^2 + 5x}}{\mathrm{e}^{x^2}} = \mathrm{e}^{5x} \longrightarrow +\infty$, on ne compose pas un équivalent à gauche ; et $x + 1 \sim x$ en $+\infty$, alors que la différence vaut toujours $1$.

::: resultat
Justes : $\lfloor 3x \rfloor \sim 3x$ ; $x^2\cos\dfrac{1}{x} = O\left(x^2\right)$ sans être un $o\left(x^2\right)$ ; $x^{10} = o\left(\mathrm{e}^{x/10}\right)$.
:::

::: attention Erreur fréquente
Composer un équivalent par l'exponentielle : $\mathrm{e}^f \sim \mathrm{e}^g$ exige $f - g \longrightarrow 0$, pas seulement $f \sim g$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : développements limités, étude locale
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Produit de deux développements",
        "partie": _P[1],
        "enonce": r"Quel est le développement limité à l'ordre $3$ en $0$ de $\mathrm{e}^x\cos x$ ?",
        "choix": [
            r"$1 + x - \dfrac{x^3}{3} + o\left(x^3\right)$",
            r"$1 + x + x^2 - \dfrac{x^3}{3} + o\left(x^3\right)$",
            r"$1 + x - \dfrac{x^2}{2} + \dfrac{x^3}{6} + o\left(x^3\right)$",
            r"$1 + x + \dfrac{x^3}{6} + o\left(x^3\right)$",
        ],
        "bonne": 0,
        "explication": r"""1. **Les facteurs à l'ordre $3$** : $\mathrm{e}^x = 1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6} + o\left(x^3\right)$ et $\cos x = 1 - \dfrac{x^2}{2} + o\left(x^3\right)$.
2. **Produits rangés par degré** : degré $2$ : $\dfrac{x^2}{2} - \dfrac{x^2}{2} = 0$ ; degré $3$ : $\dfrac{x^3}{6} + x \times \left(-\dfrac{x^2}{2}\right) = -\dfrac{x^3}{3}$ (figure).
3. **Tronquer** : les produits de degré au moins $4$ partent dans le $o\left(x^3\right)$.

::: resultat
$\mathrm{e}^x\cos x = 1 + x - \dfrac{x^3}{3} + o\left(x^3\right)$.
:::

::: attention Erreur fréquente
Oublier le produit croisé $x \times \left(-\dfrac{x^2}{2}\right)$ : on trouverait $\dfrac{x^3}{6}$ pour le terme de degré $3$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dérivées et coefficients",
        "partie": _P[1],
        "enonce": r"Soit $f$ de classe $\mathcal{C}^2$ au voisinage de $0$ telle que $f(x) = 2 - 3x + 5x^2 + o\left(x^2\right)$. Alors $f''(0) = 5$.",
        "reponse": False,
        "explication": r"""1. **Taylor-Young** : $f(x) = f(0) + f'(0)\,x + \dfrac{f''(0)}{2}\,x^2 + o\left(x^2\right)$.
2. **Unicité** des coefficients : $f(0) = 2$, $f'(0) = -3$ et $\dfrac{f''(0)}{2} = 5$ (figure).
3. **Conclure** : $f''(0) = 2 \times 5 = 10$.

::: resultat
Faux : $f''(0) = 10$.
:::

::: attention Erreur fréquente
Lire $f''(0)$ directement comme le coefficient de $x^2$ : ce coefficient vaut $\dfrac{f''(0)}{2!}$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Limite par le premier terme non nul",
        "partie": _P[2],
        "enonce": r"Que vaut $\displaystyle\lim_{x \to 0} \dfrac{\ln(1 + x) - \sin x}{x^2}$ ?",
        "nature": "nombre",
        "reponses": ["-1/2"],
        "acceptees": ["-1/2", "-0,5", "-0.5"],
        "refusees": ["1/2", "0", "-1"],
        "tolerance": 0,
        "placeholder": "limite",
        "explication": r"""1. **Développer à l'ordre $2$** : $\ln(1 + x) = x - \dfrac{x^2}{2} + o\left(x^2\right)$ et $\sin x = x + o\left(x^2\right)$, car le sinus, impair, n'a pas de terme en $x^2$.
2. **Compensation** : les termes en $x$ s'annulent ; $\ln(1 + x) - \sin x = -\dfrac{x^2}{2} + o\left(x^2\right)$, donc $\ln(1 + x) - \sin x \sim -\dfrac{x^2}{2}$ (figure).
3. **Diviser par $x^2$** : le quotient tend vers $-\dfrac{1}{2}$.

::: resultat
La limite vaut $-\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Remplacer $\ln(1 + x)$ et $\sin x$ par leur équivalent commun $x$ : une différence d'équivalents ne donne rien, il faut les développements limités.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Asymptote et position",
        "partie": _P[2],
        "enonce": r"Soit $f(x) = (x + 2)\,\mathrm{e}^{1/x}$. Remettre dans l'ordre les étapes de l'étude de sa branche infinie en $+\infty$.",
        "etapes": [
            r"Développer : $\mathrm{e}^{1/x} = 1 + \dfrac{1}{x} + \dfrac{1}{2x^2} + o\left(\dfrac{1}{x^2}\right).$",
            r"Multiplier par $x + 2$ : $f(x) = x + 3 + \dfrac{5}{2x} + o\left(\dfrac{1}{x}\right).$",
            r"Lire l'asymptote : la droite d'équation $y = x + 3$.",
            r"Conclure : $f(x) - (x + 3) \sim \dfrac{5}{2x} \gt 0$, la courbe est au-dessus.",
        ],
        "explication": r"""1. **Poser $u = \dfrac{1}{x} \to 0^+$** : $\mathrm{e}^{u} = 1 + u + \dfrac{u^2}{2} + o\left(u^2\right)$ ; l'ordre $2$ suffit, car on multiplie ensuite par $x + 2$, de l'ordre de $x$.
2. **Produit** : $(x + 2)\left(1 + \dfrac{1}{x} + \dfrac{1}{2x^2}\right) = x + 1 + \dfrac{1}{2x} + 2 + \dfrac{2}{x} + \dfrac{1}{x^2}$, d'où $f(x) = x + 3 + \dfrac{5}{2x} + o\left(\dfrac{1}{x}\right)$.
3. **Lecture** : $f(x) - (x + 3) \longrightarrow 0$, donc la droite $y = x + 3$ est asymptote, et l'écart, équivalent à $\dfrac{5}{2x}$, est positif : la courbe est au-dessus (figure).

::: resultat
Développer $\mathrm{e}^{1/x}$, multiplier par $x + 2$, lire l'asymptote $y = x + 3$, conclure : la courbe est au-dessus en $+\infty$.
:::

::: attention Erreur fréquente
S'arrêter à l'ordre $1$ pour $\mathrm{e}^{1/x}$ : on obtient bien $x + 3$, mais avec un reste $o(1)$ qui ne dit rien de la position.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Tangente, extremum et signe",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $f(1 + h) = 2 - h + 3h^2 + o\left(h^2\right)$, la courbe de $f$ est au-dessus de sa tangente au point d'abscisse $1$.",
            r"Si $f(h) = 1 + 2h^3 + o\left(h^3\right)$, $f$ admet un minimum local en $0$.",
            r"Si $f'(a) = f''(a) = 0$, $f$ n'admet pas d'extremum local en $a$.",
            r"La fonction $x \mapsto \cos x + \dfrac{x^2}{2}$ admet un minimum local strict en $0$.",
            r"Au voisinage de $0$, $\sin x - x \sim -\dfrac{x^3}{6}$ ; donc $\sin x \lt x$ pour $x \gt 0$ voisin de $0$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Position** : l'écart à la tangente $y = 2 - (x - 1)$ est équivalent à $3h^2 \gt 0$ : la courbe est au-dessus. Pour $1 + 2h^3$, l'écart $2h^3$ change de signe en $0$ : point d'inflexion, pas d'extremum.
2. **L'ordre $2$ ne décide pas toujours** : $x^4$ vérifie $f'(0) = f''(0) = 0$ et admet pourtant un minimum ; de même, $\cos x + \dfrac{x^2}{2} = 1 + \dfrac{x^4}{24} + o\left(x^4\right)$ : le premier terme non nul après la constante est de degré pair et de coefficient positif, d'où un minimum local strict (figure).
3. **Signe** : deux fonctions équivalentes ont le même signe près du point ; $-\dfrac{x^3}{6} \lt 0$ pour $x \gt 0$, donc $\sin x - x \lt 0$.

::: resultat
Justes : la courbe au-dessus de sa tangente en $1$ ; le minimum local strict de $\cos x + \dfrac{x^2}{2}$ en $0$ ; $\sin x \lt x$ pour $x \gt 0$ voisin de $0$.
:::

::: attention Erreur fréquente
Conclure dès que $f''(a) = 0$ : on pousse le développement jusqu'au premier terme non nul ; s'il est de degré pair, c'est un extremum.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : suites, développements asymptotiques
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Croissances comparées des suites",
        "partie": _P[3],
        "enonce": r"On note $u_n \ll v_n$ lorsque $u_n = o(v_n)$. Quel est le bon classement au voisinage de $+\infty$ ?",
        "choix": [
            r"$(\ln n)^{20} \ll n^5 \ll 3^n \ll n!$",
            r"$n^5 \ll (\ln n)^{20} \ll 3^n \ll n!$",
            r"$(\ln n)^{20} \ll 3^n \ll n^5 \ll n!$",
            r"$(\ln n)^{20} \ll n^5 \ll n! \ll 3^n$",
        ],
        "bonne": 0,
        "explication": r"""1. **Logarithme et puissance** : $(\ln n)^\beta = o\left(n^\alpha\right)$ pour tous $\alpha \gt 0$ et $\beta \gt 0$, donc $(\ln n)^{20} = o\left(n^5\right)$, malgré le grand exposant $20$.
2. **Puissance, suite géométrique, factorielle** : $n^5 = o\left(3^n\right)$, car $3 \gt 1$, et $3^n = o(n!)$.
3. **Attention aux petites valeurs** : pour $n = 10$, $(\ln n)^{20} \approx 1{,}8 \times 10^7$ dépasse $10! \approx 3{,}6 \times 10^6$ ; l'ordre ne s'établit qu'à la limite (figure).

::: resultat
$(\ln n)^{20} \ll n^5 \ll 3^n \ll n!$.
:::

::: attention Erreur fréquente
Classer d'après les premières valeurs : pour $n = 10$, l'ordre observé est tout autre ; les croissances comparées décrivent la limite.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Quantité conjuguée",
        "partie": _P[3],
        "enonce": r"$\sqrt{n^2 + 1} - n \sim \dfrac{1}{2n}$.",
        "reponse": True,
        "explication": r"""1. **Quantité conjuguée** : $\sqrt{n^2 + 1} - n = \dfrac{\left(n^2 + 1\right) - n^2}{\sqrt{n^2 + 1} + n} = \dfrac{1}{\sqrt{n^2 + 1} + n}$.
2. **Équivalent du dénominateur** : $\sqrt{n^2 + 1} = n\sqrt{1 + \dfrac{1}{n^2}} \sim n$, donc $\sqrt{n^2 + 1} + n = 2n + o(n) \sim 2n$.
3. **Quotient** : $\sqrt{n^2 + 1} - n \sim \dfrac{1}{2n}$ ; le quotient des deux suites vaut déjà environ $0{,}997\,5$ pour $n = 10$ (figure).

::: resultat
Vrai : $\sqrt{n^2 + 1} - n \sim \dfrac{1}{2n}$.
:::

::: attention Erreur fréquente
Conclure de $\sqrt{n^2 + 1} \sim n$ que la différence est « équivalente à $0$ » : on ne soustrait pas des équivalents, on passe par la quantité conjuguée.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Intégrales de Wallis",
        "partie": _P[4],
        "enonce": r"Avec $W_n = \displaystyle\int_0^{\pi/2} \sin^n t\,\mathrm{d}t$, que vaut $W_5$ ?",
        "nature": "nombre",
        "reponses": ["8/15"],
        "acceptees": ["8/15"],
        "refusees": ["4/5", "2/3", "16/15", "3/5"],
        "tolerance": 0,
        "placeholder": "valeur exacte",
        "explication": r"""1. **La relation de récurrence** : $W_{n+2} = \dfrac{n + 1}{n + 2}\,W_n$, obtenue par une intégration par parties.
2. **Les indices impairs** : on part de $W_1 = 1$ ; $W_3 = \dfrac{2}{3}\,W_1 = \dfrac{2}{3}$, puis $W_5 = \dfrac{4}{5}\,W_3$ (figure).
3. **Le calcul** : $W_5 = \dfrac{4}{5} \times \dfrac{2}{3} = \dfrac{8}{15}$. Contrôle avec $(n + 1)\,W_{n+1}W_n = \dfrac{\pi}{2}$ pour $n = 4$ : $5 \times \dfrac{8}{15} \times \dfrac{3\pi}{16} = \dfrac{\pi}{2}$.

::: resultat
$W_5 = \dfrac{8}{15}$.
:::

::: attention Erreur fréquente
Partir de $W_0 = \dfrac{\pi}{2}$ : la relation relie $W_n$ à $W_{n+2}$, donc les indices impairs se déduisent de $W_1 = 1$, sans $\pi$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Vitesse de convergence",
        "partie": _P[4],
        "enonce": r"Chaque suite converge vers la limite $\ell$ indiquée, avec $u_n \ne \ell$ pour tout $n$ ; on note $e_n = u_n - \ell$. Associer chaque suite à un équivalent de $e_{n+1}$.",
        "gauche": [
            r"$u_{n+1} = \dfrac{u_n}{2} + \dfrac{2}{u_n}$, $\ell = 2$",
            r"$u_{n+1} = \dfrac{2}{1 + u_n}$, $\ell = 1$",
            r"$u_{n+1} = \sqrt{2 + u_n}$, $\ell = 2$",
            r"$u_{n+1} = 3 - \dfrac{2}{u_n}$, $\ell = 2$",
        ],
        "droite": [r"$\dfrac{e_n^2}{4}$", r"$-\dfrac{e_n}{2}$", r"$\dfrac{e_n}{4}$", r"$\dfrac{e_n}{2}$"],
        "explication": r"""1. **Le théorème** : si $f'(\ell) \ne 0$, $e_{n+1} \sim f'(\ell)\,e_n$ ; si $f'(\ell) = 0$ et $f''(\ell) \ne 0$, $e_{n+1} \sim \dfrac{f''(\ell)}{2}\,e_n^2$.
2. **Les dérivées en $\ell$** : pour $\dfrac{2}{1 + x}$, $f'(1) = -\dfrac{2}{4} = -\dfrac{1}{2}$ ; pour $\sqrt{2 + x}$, $f'(2) = \dfrac{1}{2\sqrt{4}} = \dfrac{1}{4}$ ; pour $3 - \dfrac{2}{x}$, $f'(2) = \dfrac{2}{4} = \dfrac{1}{2}$ (figure).
3. **Le cas quadratique** : pour $\dfrac{x}{2} + \dfrac{2}{x}$ (méthode de Newton appliquée à $x^2 - 4$), $f'(2) = \dfrac{1}{2} - \dfrac{2}{4} = 0$ et $f''(2) = \dfrac{4}{8} = \dfrac{1}{2}$, d'où $e_{n+1} \sim \dfrac{e_n^2}{4}$.

::: resultat
$\dfrac{u_n}{2} + \dfrac{2}{u_n} \to \dfrac{e_n^2}{4}$ ; $\dfrac{2}{1 + u_n} \to -\dfrac{e_n}{2}$ ; $\sqrt{2 + u_n} \to \dfrac{e_n}{4}$ ; $3 - \dfrac{2}{u_n} \to \dfrac{e_n}{2}$.
:::

::: attention Erreur fréquente
Oublier le signe de $f'(\ell)$ : pour $\dfrac{2}{1 + u_n}$, $f'(1) \lt 0$, et les erreurs changent de signe à chaque itération (convergence en escargot).
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Stirling, réciproque et vitesse",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"$\ln(n!) = n\ln n - n + O(\ln n)$.",
            r"$n! \sim \left(\dfrac{n}{\mathrm{e}}\right)^n$.",
            r"La réciproque $g$ de $x \mapsto x - x^3$ au voisinage de $0$ vérifie $g(y) = y + y^3 + o\left(y^3\right)$.",
            r"$\dfrac{n^n}{n!} \sim \dfrac{\mathrm{e}^n}{\sqrt{2\pi n}}$.",
            r"Si $u_{n+1} = f(u_n) \longrightarrow \ell$ avec $f'(\ell) = \dfrac{1}{10}$, on gagne environ deux décimales exactes par itération.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Stirling** : $n! \sim \sqrt{2\pi n}\left(\dfrac{n}{\mathrm{e}}\right)^n$ ; le facteur $\sqrt{2\pi n}$ tend vers $+\infty$, on ne peut pas l'omettre (figure). En passant à l'inverse, $\dfrac{n^n}{n!} \sim \dfrac{\mathrm{e}^n}{\sqrt{2\pi n}}$ ; et $\ln(n!) = n\ln n - n + \dfrac{1}{2}\ln n + O(1) = n\ln n - n + O(\ln n)$.
2. **Réciproque** : $x \mapsto x - x^3$ a pour dérivée $1$ en $0$ ; sa réciproque locale $g$ est de classe $\mathcal{C}^\infty$ et impaire : $g(y) = y + by^3 + o\left(y^3\right)$. L'égalité $g(y) - g(y)^3 = y$ donne $y + (b - 1)\,y^3 + o\left(y^3\right) = y$, donc $b = 1$.
3. **Vitesse** : $e_{n+1} \sim \dfrac{e_n}{10}$ ; chaque itération divise l'erreur par $10$ environ : on gagne **une** décimale, car $-\log_{10}\dfrac{1}{10} = 1$.

::: resultat
Justes : $\ln(n!) = n\ln n - n + O(\ln n)$ ; $g(y) = y + y^3 + o\left(y^3\right)$ ; $\dfrac{n^n}{n!} \sim \dfrac{\mathrm{e}^n}{\sqrt{2\pi n}}$.
:::

::: attention Erreur fréquente
Écrire $n! \sim \left(\dfrac{n}{\mathrm{e}}\right)^n$ : le quotient $n! \Big/ \left(\dfrac{n}{\mathrm{e}}\right)^n$ est équivalent à $\sqrt{2\pi n}$, qui tend vers $+\infty$, et non vers $1$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer des fonctions : o, O et équivalents",
        "intro": "Limites par équivalents, croissances comparées, se ramener en 0, substitution, encadrement et pièges des équivalents.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Développements limités et étude locale",
        "intro": "Produit de développements, Taylor-Young, compensation, asymptote et position, tangentes et extremums.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Suites et développements asymptotiques",
        "intro": "Croissances comparées des suites, quantité conjuguée, intégrales de Wallis, vitesse de convergence, Stirling et réciproques.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
