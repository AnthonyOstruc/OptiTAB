# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Nombres réels et suites numériques » (MPSI, notion 462).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (ensembles de nombres emboîtés, borne supérieure non atteinte, valeur décimale
approchée, bornes supérieures de quatre parties, densité ; monotonie de 3ⁿ/n!, bande autour d'une limite, rang
explicite, tableau de limites, suites adjacentes ; suites extraites, rationnels qui tendent vers √3, escalier,
récurrence d'ordre 2, suite géométrique complexe).
Vérifications : verif_quiz.py (fractions exactes et sympy). Parties = sections I à X du cours (cours_463.txt) ;
quiz _P[0:3], _P[3:6], _P[6:10].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : 2/9 + √3, √48 − 4√3,
√45/√20, (2 + √7)(2 − √7), {3n/(n + 4)}, 5/13, {x ∈ ℚ, x² < 6}, {(−1)ⁿ/n}, ℤ ∩ ]−∞ ; 5/2[, {1 − 3⁻ⁿ},
]0,001 ; 0,002[, 3ⁿ/n!, limite 3 et 2,9, (4n − 1)/(n + 2), √(4n² + n) − 2n, (1 + 2/n)ⁿ, ⌊n√3⌋/n,
(n² + 2ⁿ)/3ⁿ, Σ1/k³ et 1/(2n²), sin(nπ/2) + 1/(n + 1), u_{n+1} = 2u_n/3 + 1, u_{n+2} = 5u_{n+1} − 6u_n,
((1 + i)/3)ⁿ ; épreuve : méthode de Héron pour √11.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_462", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 462,
    "titre": "Nombres réels et suites numériques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : nombres réels, borne supérieure, densité
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Rationnel ou irrationnel",
        "partie": _P[0],
        "enonce": r"Lequel de ces réels est irrationnel ?",
        "choix": [
            r"$\dfrac{2}{9} + \sqrt{3}$",
            r"$\sqrt{48} - 4\sqrt{3}$",
            r"$\dfrac{\sqrt{45}}{\sqrt{20}}$",
            r"$\left(2 + \sqrt{7}\right)\left(2 - \sqrt{7}\right)$",
        ],
        "bonne": 0,
        "explication": r"""1. **Simplifier les trois autres** : $\sqrt{48} = 4\sqrt{3}$, donc $\sqrt{48} - 4\sqrt{3} = 0$ ; $\dfrac{\sqrt{45}}{\sqrt{20}} = \sqrt{\dfrac{9}{4}} = \dfrac{3}{2}$ ; $\left(2 + \sqrt{7}\right)\left(2 - \sqrt{7}\right) = 4 - 7 = -3$.
2. **Rationnel plus irrationnel** : si $\frac{2}{9} + \sqrt{3} = r$ était rationnel, alors $\sqrt{3} = r - \frac{2}{9}$ le serait aussi ; or $\sqrt{3}$ est irrationnel, comme $\sqrt{p}$ pour tout nombre premier $p$.
3. **Ranger les nombres** : $0 \in \mathbb{N}$, $-3 \in \mathbb{Z}$, $\frac{3}{2} \in \mathbb{D}$, et $\frac{2}{9} + \sqrt{3} \in \mathbb{R} \setminus \mathbb{Q}$ (figure).

::: resultat
$\dfrac{2}{9} + \sqrt{3}$ est irrationnel ; les trois autres valent $0$, $\dfrac{3}{2}$ et $-3$.
:::

::: attention Erreur fréquente
Juger sur l'écriture : une expression qui contient des radicaux peut être rationnelle, comme $\sqrt{48} - 4\sqrt{3} = 0$. On simplifie avant de conclure.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Borne supérieure et plus grand élément",
        "partie": _P[1],
        "enonce": r"La partie $A = \left\{\dfrac{3n}{n + 4},\ n \in \mathbb{N}\right\}$ de $\mathbb{R}$ admet un plus grand élément.",
        "reponse": False,
        "explication": r"""1. **Un majorant** : $\dfrac{3n}{n + 4} = 3 - \dfrac{12}{n + 4} \lt 3$ pour tout $n$ : $3$ majore $A$, sans appartenir à $A$.
2. **Le plus petit des majorants** : si $M \lt 3$, alors $3 - \frac{12}{n + 4} \gt M$ dès que $n + 4 \gt \frac{12}{3 - M}$, ce qui arrive (propriété d'Archimède) : $M$ ne majore pas $A$. Donc $\sup A = 3$.
3. **Pas de maximum** : un plus grand élément serait égal à $\sup A = 3$, qui n'est pas dans $A$ ; les points montent vers la droite $y = 3$ sans jamais l'atteindre (figure).

::: resultat
Faux : $\sup A = 3$, mais $3 \notin A$, donc $A$ n'a pas de plus grand élément.
:::

::: attention Erreur fréquente
Confondre borne supérieure et plus grand élément : toute partie non vide et majorée de $\mathbb{R}$ a une borne supérieure, mais celle-ci n'est un maximum que si elle appartient à la partie.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Valeur décimale approchée",
        "partie": _P[2],
        "enonce": r"Quelle est la valeur décimale approchée par défaut de $\dfrac{5}{13}$ à $10^{-3}$ près ?",
        "nature": "nombre",
        "reponses": ["0,384"],
        "acceptees": ["0,384", "384/1000"],
        "refusees": ["0,385", "0,38", "0,3846", "0,4"],
        "tolerance": 0,
        "placeholder": "valeur par défaut",
        "explication": r"""1. **La définition** : la valeur approchée par défaut à $10^{-3}$ près de $x$ est $d_3 = \dfrac{\lfloor 10^3 x \rfloor}{10^3}$ ; elle vérifie $d_3 \le x \lt d_3 + 10^{-3}$.
2. **Le calcul** : $10^3 \times \dfrac{5}{13} = \dfrac{5\,000}{13} = 384 + \dfrac{8}{13}$, car $13 \times 384 = 4\,992$ ; donc $\lfloor 10^3 x \rfloor = 384$.
3. **Conclure** : $0{,}384 \le \frac{5}{13} \lt 0{,}385$ ; le réel $\frac{5}{13} \approx 0{,}384\,6$ est dans l'intervalle $[0{,}384\,;0{,}385[$ (figure).

::: resultat
$d_3 = 0{,}384$ (la valeur par excès est $0{,}385$).
:::

::: attention Erreur fréquente
Arrondir au plus proche : $0{,}384\,6$ s'arrondit à $0{,}385$, qui est la valeur par **excès**. La valeur par défaut tronque : elle ne dépasse jamais le réel.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Calculer des bornes supérieures",
        "partie": _P[1],
        "enonce": r"Associer chaque partie de $\mathbb{R}$ à sa borne supérieure.",
        "gauche": [
            r"$\left\{x \in \mathbb{Q},\ x^2 \lt 6\right\}$",
            r"$\left\{\dfrac{(-1)^n}{n},\ n \in \mathbb{N}^*\right\}$",
            r"$\mathbb{Z} \cap \left]-\infty\,;\dfrac{5}{2}\right[$",
            r"$\left\{1 - 3^{-n},\ n \in \mathbb{N}\right\}$",
        ],
        "droite": [r"$\sqrt{6}$", r"$\dfrac{1}{2}$", r"$2$", r"$1$"],
        "explication": r"""1. **Deux maximums** : $\frac{(-1)^n}{n}$ est négatif pour $n$ impair et vaut au plus $\frac{1}{2}$ pour $n$ pair, valeur atteinte en $n = 2$ ; les entiers strictement inférieurs à $\frac{5}{2}$ sont $\dots, 0, 1, 2$ : le plus grand est $2$.
2. **Deux bornes non atteintes** : $1 - 3^{-n} \lt 1$ et $3^{-n} \to 0$, donc la borne supérieure vaut $1$ ; les rationnels de $\left]-\sqrt{6}\,;\sqrt{6}\right[$ s'approchent de $\sqrt{6}$ par densité, donc la borne supérieure vaut $\sqrt{6}$, qui n'est pas rationnel.
3. **Sur la figure** : un point vert plein marque une borne supérieure atteinte (un maximum), un cercle vert une borne non atteinte (figure).

::: resultat
$\sqrt{6}$ ; $\dfrac{1}{2}$ ; $2$ ; $1$.
:::

::: attention Erreur fréquente
Répondre $1$ pour $\left\{\frac{(-1)^n}{n}\right\}$, en regardant le premier terme : pour $n = 1$, $\frac{(-1)^1}{1} = -1$. Le plus grand terme est obtenu pour le plus petit $n$ **pair**.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Densité et irrationnels",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Entre deux réels distincts, il existe une infinité de nombres rationnels.",
            r"L'ensemble $\mathbb{D}$ des nombres décimaux est dense dans $\mathbb{R}$.",
            r"La somme de deux irrationnels est toujours irrationnelle.",
            r"Le produit d'un rationnel non nul et d'un irrationnel est irrationnel.",
            r"L'intervalle $\left]0{,}001\,;0{,}002\right[$ ne contient aucun irrationnel.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Densité** : tout intervalle ouvert non vide contient un décimal, donc un rationnel : $\mathbb{D}$ est dense (vrai). Entre $a \lt b$, on trouve un rationnel $c$, puis un autre dans $]a\,;c[$, et ainsi de suite : il y en a une infinité (vrai).
2. **Opérations** : si $r \ne 0$ est rationnel et si $rx = s$ était rationnel, alors $x = \frac{s}{r}$ le serait ; donc $rx$ est irrationnel dès que $x$ l'est (vrai). En revanche, $\sqrt{3}$ et $1 - \sqrt{3}$ sont irrationnels et leur somme vaut $1$ (faux).
3. **Un petit intervalle** : $0{,}001 + \frac{\sqrt{2}}{10\,000} \approx 0{,}001\,141$ est irrationnel et appartient à $\left]0{,}001\,;0{,}002\right[$ (faux), qui contient aussi le décimal $0{,}001\,5$ (figure).

::: resultat
Justes : entre deux réels distincts, il y a une infinité de rationnels ; $\mathbb{D}$ est dense dans $\mathbb{R}$ ; le produit d'un rationnel non nul et d'un irrationnel est irrationnel.
:::

::: attention Erreur fréquente
Croire que « irrationnel $+$ irrationnel $=$ irrationnel » : seul le cas « rationnel $+$ irrationnel » est sûr ; les parties irrationnelles de deux nombres peuvent se compenser.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : suites, limites, monotonie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Monotonie par le quotient",
        "partie": _P[3],
        "enonce": r"On pose $u_n = \dfrac{3^n}{n!}$ pour $n \in \mathbb{N}$. Quel est le plus petit entier $n_0$ tel que $u_{n+1} \le u_n$ pour tout $n \ge n_0$ ?",
        "choix": [r"$n_0 = 2$", r"$n_0 = 3$", r"$n_0 = 0$", r"Un tel entier n'existe pas."],
        "bonne": 0,
        "explication": r"""1. **Le quotient** (les termes sont strictement positifs) : $\dfrac{u_{n+1}}{u_n} = \dfrac{3^{n+1}}{(n + 1)!} \times \dfrac{n!}{3^n} = \dfrac{3}{n + 1}$.
2. **Le comparer à $1$** : $\frac{3}{n + 1} \le 1$ équivaut à $n \ge 2$ ; pour $n = 1$, le quotient vaut $\frac{3}{2} \gt 1$, donc $u_2 \gt u_1$.
3. **Conclure** : $u_3 = u_2 = \frac{9}{2}$, puis la suite décroît : $n_0 = 2$ (figure).

::: resultat
$n_0 = 2$ : la suite $(u_n)$ est décroissante à partir du rang $2$.
:::

::: attention Erreur fréquente
Répondre $n_0 = 3$ en exigeant une décroissance stricte : l'inégalité demandée, $u_{n+1} \le u_n$, est **large**, et elle est vraie pour $n = 2$ puisque $u_3 = u_2$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Définition de la limite",
        "partie": _P[4],
        "enonce": r"Si la suite $(u_n)$ converge vers $3$, alors $u_n \gt 2{,}9$ à partir d'un certain rang.",
        "reponse": True,
        "explication": r"""1. **La définition avec $\varepsilon = 0{,}05$** : il existe un rang $N$ tel que, pour tout $n \ge N$, $|u_n - 3| \le 0{,}05$.
2. **En déduire l'inégalité** : $|u_n - 3| \le 0{,}05$ donne $u_n \ge 3 - 0{,}05 = 2{,}95 \gt 2{,}9$ pour tout $n \ge N$.
3. **Sur la figure** : à partir du rang $N$, tous les termes restent dans la bande verte autour de $3$, au-dessus de la droite $y = 2{,}9$ ; les premiers termes, eux, peuvent être plus petits (figure).

::: resultat
Vrai : à partir d'un certain rang, $u_n \ge 2{,}95 \gt 2{,}9$.
:::

::: attention Erreur fréquente
Croire que **tous** les termes vérifient $u_n \gt 2{,}9$ : la limite ne dit rien des premiers termes, elle ne contrôle la suite qu'à partir d'un certain rang.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un rang explicite",
        "partie": _P[4],
        "enonce": r"On pose $u_n = \dfrac{4n - 1}{n + 2}$ ; cette suite tend vers $4$. Quel est le plus petit entier $N$ tel que $|u_n - 4| \le 10^{-1}$ pour tout $n \ge N$ ?",
        "nature": "nombre",
        "reponses": ["88"],
        "acceptees": ["88"],
        "refusees": ["89", "90", "87", "9"],
        "tolerance": 0,
        "placeholder": "N",
        "explication": r"""1. **Calculer l'écart** : $u_n - 4 = \dfrac{4n - 1 - 4(n + 2)}{n + 2} = -\dfrac{9}{n + 2}$, donc $|u_n - 4| = \dfrac{9}{n + 2}$, qui décroît quand $n$ augmente.
2. **Résoudre** : $\dfrac{9}{n + 2} \le \dfrac{1}{10}$ équivaut à $n + 2 \ge 90$, soit $n \ge 88$.
3. **Le plus petit rang** : $|u_{87} - 4| = \frac{9}{89} \gt 0{,}1$ et $|u_{88} - 4| = \frac{9}{90} = 0{,}1$ ; comme l'écart décroît, l'inégalité vaut pour tout $n \ge 88$ (figure).

::: resultat
$N = 88$.
:::

::: attention Erreur fréquente
Répondre $90$ : on a obtenu $n + 2 \ge 90$, il reste à retrancher $2$. Exiger une inégalité stricte, $\frac{9}{n + 2} \lt 0{,}1$, conduirait à $89$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lever une forme indéterminée",
        "partie": _P[4],
        "enonce": r"Associer chaque suite à sa limite.",
        "gauche": [
            r"$\sqrt{4n^2 + n} - 2n$",
            r"$\left(1 + \dfrac{2}{n}\right)^n$",
            r"$\dfrac{\lfloor n\sqrt{3}\rfloor}{n}$",
            r"$\dfrac{n^2 + 2^n}{3^n}$",
        ],
        "droite": [r"$\dfrac{1}{4}$", r"$\mathrm{e}^2$", r"$\sqrt{3}$", r"$0$"],
        "explication": r"""1. **Quantité conjuguée et terme dominant** : $\sqrt{4n^2 + n} - 2n = \dfrac{n}{\sqrt{4n^2 + n} + 2n} = \dfrac{1}{\sqrt{4 + \frac{1}{n}} + 2} \to \dfrac{1}{4}$ ; $\dfrac{n^2 + 2^n}{3^n} = \dfrac{n^2}{3^n} + \left(\dfrac{2}{3}\right)^n \to 0$.
2. **La forme $1^\infty$** : $\left(1 + \frac{2}{n}\right)^n = \exp\left(n\ln\left(1 + \frac{2}{n}\right)\right)$, et $n\ln\left(1 + \frac{2}{n}\right) = 2 \times \dfrac{\ln(1 + h)}{h}$ avec $h = \frac{2}{n} \to 0$ : l'exposant tend vers $2$.
3. **Encadrement** : $n\sqrt{3} - 1 \lt \lfloor n\sqrt{3}\rfloor \le n\sqrt{3}$ donne $\sqrt{3} - \frac{1}{n} \lt \frac{\lfloor n\sqrt{3}\rfloor}{n} \le \sqrt{3}$ ; le tableau résume les quatre méthodes (figure).

::: resultat
$\dfrac{1}{4}$ ; $\mathrm{e}^2$ ; $\sqrt{3}$ ; $0$.
:::

::: attention Erreur fréquente
Écrire $\left(1 + \frac{2}{n}\right)^n \to 1$ parce que $1 + \frac{2}{n} \to 1$ : $1^\infty$ est une forme indéterminée ; on passe par l'exponentielle.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Suites adjacentes",
        "partie": _P[5],
        "enonce": r"On pose, pour $n \ge 1$, $a_n = \displaystyle\sum_{k=1}^{n} \dfrac{1}{k^3}$ et $b_n = a_n + \dfrac{1}{2n^2}$. Cocher les affirmations vraies.",
        "choix": [
            r"La suite $(a_n)$ est croissante.",
            r"La suite $(b_n)$ est croissante.",
            r"Les deux suites convergent vers une même limite $\ell$, et $a_n \le \ell \le b_n$ pour tout $n \ge 1$.",
            r"$\dfrac{9}{8} \le \ell \le \dfrac{5}{4}$.",
            r"$\ell = \dfrac{3}{2}$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Monotonie** : $a_{n+1} - a_n = \frac{1}{(n + 1)^3} \gt 0$ (vrai) ; au dénominateur commun, $b_{n+1} - b_n = \dfrac{1}{(n + 1)^3} + \dfrac{1}{2(n + 1)^2} - \dfrac{1}{2n^2} = -\dfrac{3n + 1}{2n^2(n + 1)^3} \lt 0$ : $(b_n)$ est décroissante (faux).
2. **Suites adjacentes** : $(a_n)$ croît, $(b_n)$ décroît et $b_n - a_n = \frac{1}{2n^2} \to 0$ : elles convergent vers une même limite $\ell$, avec $a_n \le \ell \le b_n$ pour tout $n$ (vrai).
3. **Encadrer $\ell$** : $a_2 = 1 + \frac{1}{8} = \frac{9}{8}$ et $b_2 = \frac{9}{8} + \frac{1}{8} = \frac{5}{4}$ (vrai) ; donc $\ell \le \frac{5}{4} \lt \frac{3}{2}$ (faux) ; en fait $\ell \approx 1{,}202$ (figure).

::: resultat
Justes : $(a_n)$ est croissante ; les deux suites convergent vers une même limite $\ell$, avec $a_n \le \ell \le b_n$ ; $\dfrac{9}{8} \le \ell \le \dfrac{5}{4}$.
:::

::: attention Erreur fréquente
Prendre pour limite l'un des termes, ici $b_1 = \frac{3}{2}$ : $(b_n)$ décroît strictement, donc $\ell \lt b_n$ pour tout $n$ ; la limite d'une suite strictement monotone n'est jamais l'un de ses termes.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : suites extraites, complexes, particulières
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Suites extraites",
        "partie": _P[6],
        "enonce": r"Que peut-on dire de la suite définie par $u_n = \sin\dfrac{n\pi}{2} + \dfrac{1}{n + 1}$ ?",
        "choix": [
            r"Elle n'a pas de limite.",
            r"Elle converge vers $0$.",
            r"Elle converge vers $1$.",
            r"Elle converge, car elle est bornée.",
        ],
        "bonne": 0,
        "explication": r"""1. **Des suites extraites** : $\sin\frac{n\pi}{2}$ vaut $0$, $1$, $0$, $-1$ selon le reste de la division de $n$ par $4$ ; donc $u_{2n} = \frac{1}{2n + 1} \to 0$, $u_{4n+1} = 1 + \frac{1}{4n + 2} \to 1$ et $u_{4n+3} = -1 + \frac{1}{4n + 4} \to -1$.
2. **Des limites différentes** : si $(u_n)$ avait une limite, toutes ses suites extraites auraient cette même limite ; ici, elles tendent vers $0$, $1$ et $-1$.
3. **Conclure** : la suite n'a pas de limite ; ses termes s'accumulent près de trois droites horizontales, d'équations $y = 1$, $y = 0$ et $y = -1$ (figure).

::: resultat
La suite $(u_n)$ n'a pas de limite.
:::

::: attention Erreur fréquente
Conclure $u_n \to 0$ parce que $\frac{1}{n + 1} \to 0$ : il reste le terme $\sin\frac{n\pi}{2}$, qui n'a pas de limite. Et une suite bornée ne converge pas forcément : Bolzano-Weierstrass donne seulement **une suite extraite** convergente.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Densité et continuité",
        "partie": _P[7],
        "enonce": r"Si $f : \mathbb{R} \to \mathbb{R}$ est continue et vérifie $f(r) = 0$ pour tout rationnel $r$, alors $f$ est la fonction nulle.",
        "reponse": True,
        "explication": r"""1. **Approcher par des rationnels** : $\mathbb{Q}$ est dense dans $\mathbb{R}$, donc tout réel $x$ est limite d'une suite de rationnels, par exemple $r_n = \dfrac{\lfloor 10^n x\rfloor}{10^n}$.
2. **Caractérisation séquentielle** : $f$ est continue en $x$ et $r_n \to x$, donc $f(r_n) \to f(x)$.
3. **Conclure** : $f(r_n) = 0$ pour tout $n$, donc $f(x) = 0$ ; pour $x = \sqrt{3}$, par exemple, les rationnels $1$ ; $1{,}7$ ; $1{,}73$ ; $1{,}732$… tendent vers $\sqrt{3}$ (figure).

::: resultat
Vrai : pour tout réel $x$, $f(x) = \lim f(r_n) = 0$.
:::

::: attention Erreur fréquente
Oublier le rôle de la continuité : sans elle, c'est faux ; la fonction qui vaut $0$ sur $\mathbb{Q}$ et $1$ ailleurs est nulle en tout rationnel sans être la fonction nulle.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Suite arithmético-géométrique",
        "partie": _P[9],
        "enonce": r"On pose $u_0 = 5$ et $u_{n+1} = \dfrac{2}{3}u_n + 1$ pour tout $n \in \mathbb{N}$. Quel est le plus petit entier $n$ tel que $|u_n - 3| \le 10^{-2}$ ?",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14"],
        "refusees": ["13", "15", "12", "3"],
        "tolerance": 0,
        "placeholder": "n",
        "explication": r"""1. **Le point fixe** : $\omega = \frac{2}{3}\omega + 1$ donne $\omega = 3$ ; la suite $v_n = u_n - 3$ vérifie $v_{n+1} = \frac{2}{3}v_n$ : elle est géométrique de raison $\frac{2}{3}$.
2. **La forme explicite** : $u_n = 3 + 2\left(\frac{2}{3}\right)^n$, donc $|u_n - 3| = 2\left(\frac{2}{3}\right)^n$, qui décroît.
3. **Résoudre** : $2\left(\frac{2}{3}\right)^n \le 10^{-2}$ équivaut à $n \ge \dfrac{\ln 200}{\ln(3/2)} \approx 13{,}07$ ; en effet $2\left(\frac{2}{3}\right)^{13} \approx 0{,}0103$ et $2\left(\frac{2}{3}\right)^{14} \approx 0{,}0069$ ; l'escalier se resserre vers $3$ (figure).

::: resultat
$n = 14$.
:::

::: attention Erreur fréquente
Arrondir $13{,}07$ au plus proche : $n$ doit être **au moins** égal à $13{,}07$, on prend donc $14$. Attention aussi au signe : en divisant par $\ln\frac{2}{3} \lt 0$, l'inégalité change de sens.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Récurrence linéaire d'ordre 2",
        "partie": _P[9],
        "enonce": r"On pose $u_0 = 2$, $u_1 = 7$ et $u_{n+2} = 5u_{n+1} - 6u_n$ pour tout $n \in \mathbb{N}$. Remettre dans l'ordre les étapes du calcul de $u_n$.",
        "etapes": [
            r"Écrire l'équation caractéristique : $r^2 - 5r + 6 = 0.$",
            r"Ses racines sont $2$ et $3$ : il existe deux réels $\lambda$ et $\mu$ tels que $u_n = \lambda\,2^n + \mu\,3^n.$",
            r"Traduire $u_0 = 2$ et $u_1 = 7$ : $\lambda + \mu = 2$ et $2\lambda + 3\mu = 7.$",
            r"Résoudre : $\mu = 3$ et $\lambda = -1$, donc $u_n = 3^{n+1} - 2^n.$",
            r"Contrôler : $u_2 = 5 \times 7 - 6 \times 2 = 23$, et $3^3 - 2^2 = 23.$",
        ],
        "explication": r"""1. **L'équation caractéristique** : on cherche des solutions de la forme $r^n$ ; $r^{n+2} = 5r^{n+1} - 6r^n$ donne $r^2 - 5r + 6 = (r - 2)(r - 3) = 0$.
2. **Les constantes à la fin** : $\lambda + \mu = 2$ et $2\lambda + 3\mu = 7$ ; en retranchant le double de la première équation, $\mu = 3$, puis $\lambda = -1$.
3. **Contrôle** : la formule $3^{n+1} - 2^n$ redonne $2$, $7$, $23$, $73$, $227$, exactement les termes calculés par la relation de récurrence (figure).

::: resultat
$u_n = 3^{n+1} - 2^n$ pour tout $n \in \mathbb{N}$.
:::

::: attention Erreur fréquente
Prendre les racines de $r^2 + 5r + 6$, c'est-à-dire $-2$ et $-3$ : l'équation caractéristique de $u_{n+2} = au_{n+1} + bu_n$ est $r^2 = ar + b$, soit ici $r^2 - 5r + 6 = 0$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Suite géométrique complexe",
        "partie": _P[8],
        "enonce": r"On pose $q = \dfrac{1 + \mathrm{i}}{3}$ et, pour tout $n \in \mathbb{N}$, $z_n = q^n$. Cocher les affirmations vraies.",
        "choix": [
            r"Pour tout $n$, $|z_n| = \left(\dfrac{\sqrt{2}}{3}\right)^n$.",
            r"$z_4 = \dfrac{4}{81}$.",
            r"$\displaystyle\sum_{k=0}^{n} z_k$ tend vers $\dfrac{6 + 3\mathrm{i}}{5}$ quand $n$ tend vers $+\infty$.",
            r"La suite $\big(\operatorname{Re} z_n\big)$ est monotone.",
            r"La suite $(z_n)$ converge vers $0$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Module** : $|q| = \frac{|1 + \mathrm{i}|}{3} = \frac{\sqrt{2}}{3} \lt 1$, donc $|z_n| = \left(\frac{\sqrt{2}}{3}\right)^n$ (vrai) ; comme $|z_n - 0| \to 0$, $z_n \to 0$ (vrai).
2. **Forme exponentielle** : $q = \frac{\sqrt{2}}{3}\,\mathrm{e}^{\mathrm{i}\pi/4}$, donc $z_4 = \frac{4}{81}\,\mathrm{e}^{\mathrm{i}\pi} = -\frac{4}{81}$ (faux) ; $\operatorname{Re} z_n = \left(\frac{\sqrt{2}}{3}\right)^n\cos\frac{n\pi}{4}$ vaut $1$, $\frac{1}{3}$, $0$, $-\frac{2}{27}$, $-\frac{4}{81}$… : elle décroît puis croît (faux).
3. **Somme géométrique** : $\displaystyle\sum_{k=0}^{n} q^k = \frac{1 - q^{n+1}}{1 - q} \to \frac{1}{1 - q} = \frac{3}{2 - \mathrm{i}} = \frac{3(2 + \mathrm{i})}{5} = \frac{6 + 3\mathrm{i}}{5}$ (vrai) : la ligne brisée verte des sommes s'enroule autour de ce point (figure).

::: resultat
Justes : $|z_n| = \left(\dfrac{\sqrt{2}}{3}\right)^n$ ; $\displaystyle\sum_{k=0}^{n} z_k$ tend vers $\dfrac{6 + 3\mathrm{i}}{5}$ ; $(z_n)$ converge vers $0$.
:::

::: attention Erreur fréquente
Calculer $q^2$ en oubliant d'élever le dénominateur au carré : $q^2 = \frac{(1 + \mathrm{i})^2}{9} = \frac{2\mathrm{i}}{9}$, puis $q^4 = \left(\frac{2\mathrm{i}}{9}\right)^2 = -\frac{4}{81}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Nombres réels, borne supérieure, densité",
        "intro": "Irrationnels, borne supérieure et plus grand élément, valeur décimale approchée, bornes supérieures usuelles, densité.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Suites, limites et monotonie",
        "intro": "Monotonie, définition de la limite, rang explicite, formes indéterminées, suites adjacentes.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Suites extraites, complexes et récurrentes",
        "intro": "Suites extraites, caractérisation séquentielle, suite arithmético-géométrique, récurrence linéaire d'ordre 2, suite géométrique complexe.",
        "duree": 9,
        "parties": _P[6:10],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
