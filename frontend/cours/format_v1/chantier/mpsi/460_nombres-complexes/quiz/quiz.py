# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Nombres complexes » (MPSI, notion 460).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (plan complexe, chemin des puissances de i, modules par Pythagore, cercles, disque et
médiatrice, distances au disque |z| ≤ 2, forme trigonométrique, rotation sur le cercle, courbes d'une
linéarisation, arguments principaux, racines du second degré, hexagone des racines sixièmes, solutions de
e^z = −3i, racines cubiques de 8i, similitude z ↦ (1 − i)z + 2i).
Vérifications : verif_quiz.py (sympy et calculs en nombres complexes de Python). Parties = sections I à VIII du
cours (cours_461.txt) ; quiz _P[0:2], _P[2:4], _P[4:8].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : (1 + 3i)/(1 + i),
Σ iᵏ jusqu'à i¹⁰, (5 − 12i)²/(1 + i)⁶, |z + 1 − 3i| = 2, |z + 2i| < 3, |z − 2i| = |z + 2|, |3z − 6| = 6, |z| ≤ 2,
√3 − 3i, e^{5iπ/12}e^{iπ/4}, cos t sin² t, (1 − i)³, −3e^{iπ/5}, i/(1 − i), 1 + e^{iπ/3}, e^{it} + e^{3it},
sin 4t − sin 2t, z² + 4z + 8, z⁶ = 1, e^z = −3i, z³ = 8i, (1 − i)z + 2i ; épreuve : z³ + 6z + 20.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_460", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 460,
    "titre": "Nombres complexes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : forme algébrique, conjugué, module
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Forme algébrique d'un quotient",
        "partie": _P[0],
        "enonce": r"Quelle est la forme algébrique de $\dfrac{1 + 3\mathrm{i}}{1 + \mathrm{i}}$ ?",
        "choix": [r"$2 + \mathrm{i}$", r"$-1 + 2\mathrm{i}$", r"$4 + 2\mathrm{i}$", r"$4$"],
        "bonne": 0,
        "explication": r"""1. **Multiplier par le conjugué du dénominateur** : $\dfrac{(1 + 3\mathrm{i})(1 - \mathrm{i})}{(1 + \mathrm{i})(1 - \mathrm{i})}$ ; le dénominateur devient le réel $1^2 + 1^2 = 2$.
2. **Développer le numérateur** : $(1 + 3\mathrm{i})(1 - \mathrm{i}) = 1 - \mathrm{i} + 3\mathrm{i} - 3\mathrm{i}^2 = 4 + 2\mathrm{i}$, d'où le quotient $\frac{4 + 2\mathrm{i}}{2} = 2 + \mathrm{i}$.
3. **Contrôle** : $(2 + \mathrm{i})(1 + \mathrm{i}) = 2 + 2\mathrm{i} + \mathrm{i} - 1 = 1 + 3\mathrm{i}$ ; et les modules concordent : $\frac{\sqrt{10}}{\sqrt{2}} = \sqrt{5} = |2 + \mathrm{i}|$ (figure).

::: resultat
$\dfrac{1 + 3\mathrm{i}}{1 + \mathrm{i}} = 2 + \mathrm{i}$.
:::

::: attention Erreur fréquente
Diviser les parties réelles entre elles et les parties imaginaires entre elles : $\frac{1}{1} + \frac{3\mathrm{i}}{\mathrm{i}} = 4$. Un quotient ne se calcule pas terme à terme : on multiplie par le conjugué du dénominateur.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Somme géométrique dans ℂ",
        "partie": _P[0],
        "enonce": r"$1 + \mathrm{i} + \mathrm{i}^2 + \mathrm{i}^3 + \dots + \mathrm{i}^{10} = \mathrm{i}$.",
        "reponse": True,
        "explication": r"""1. **Une somme géométrique** de raison $\mathrm{i} \ne 1$ : $\displaystyle\sum_{k=0}^{10} \mathrm{i}^k = \frac{1 - \mathrm{i}^{11}}{1 - \mathrm{i}}$.
2. **Réduire l'exposant modulo $4$** : $11 = 4 \times 2 + 3$, donc $\mathrm{i}^{11} = \mathrm{i}^3 = -\mathrm{i}$, et la somme vaut $\frac{1 + \mathrm{i}}{1 - \mathrm{i}} = \frac{(1 + \mathrm{i})^2}{(1 - \mathrm{i})(1 + \mathrm{i})} = \frac{2\mathrm{i}}{2} = \mathrm{i}$.
3. **Lecture géométrique** : on met bout à bout des pas de longueur $1$ qui tournent chaque fois d'un quart de tour ; les huit premiers ramènent en $O$, et les trois derniers ($1$, $\mathrm{i}$, $-1$) mènent au point d'affixe $\mathrm{i}$ (figure).

::: resultat
Vrai : la somme vaut $\mathrm{i}$.
:::

::: attention Erreur fréquente
Compter $10$ termes au lieu de $11$ : de $\mathrm{i}^0 = 1$ à $\mathrm{i}^{10}$, il y en a $11$, d'où $\mathrm{i}^{11}$ dans la formule. Avec $\mathrm{i}^{10}$ au numérateur, on trouverait $1 + \mathrm{i}$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Module d'un quotient",
        "partie": _P[1],
        "enonce": r"Que vaut le module $\left|\dfrac{(5 - 12\mathrm{i})^2}{(1 + \mathrm{i})^6}\right|$ ? (Une fraction s'écrit avec « / ».)",
        "nature": "nombre",
        "reponses": ["169/8"],
        "acceptees": ["169/8", "21,125", "21.125"],
        "refusees": ["169/64", "289/8", "13/8", "169/6"],
        "tolerance": 0.001,
        "placeholder": "module",
        "explication": r"""1. **Ne rien développer** : le module d'un quotient est le quotient des modules, et le module d'une puissance est la puissance du module.
2. **Les deux modules** : $|5 - 12\mathrm{i}| = \sqrt{25 + 144} = 13$ et $|1 + \mathrm{i}| = \sqrt{1 + 1} = \sqrt{2}$ (figure).
3. **Le calcul** : $\dfrac{13^2}{\sqrt{2}^{\,6}} = \dfrac{169}{8} = 21{,}125$.

::: resultat
$\left|\dfrac{(5 - 12\mathrm{i})^2}{(1 + \mathrm{i})^6}\right| = \dfrac{169}{8}$.
:::

::: attention Erreur fréquente
Prendre $|1 + \mathrm{i}| = 1 + 1 = 2$ : on trouve $\frac{169}{64}$. Le module de $x + \mathrm{i}y$ est $\sqrt{x^2 + y^2}$, jamais $|x| + |y|$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Cercles, disques, médiatrices",
        "partie": _P[1],
        "enonce": r"Associer chaque condition sur le complexe $z$ à l'ensemble des points $M(z)$ qu'elle décrit.",
        "gauche": [
            r"$|z + 1 - 3\mathrm{i}| = 2$",
            r"$|z + 2\mathrm{i}| \lt 3$",
            r"$|z - 2\mathrm{i}| = |z + 2|$",
            r"$|3z - 6| = 6$",
        ],
        "droite": [
            r"le cercle de centre $\Omega(-1 + 3\mathrm{i})$ et de rayon $2$",
            r"le disque ouvert de centre $\Omega(-2\mathrm{i})$ et de rayon $3$",
            r"la droite d'équation $y = -x$",
            r"le cercle de centre $\Omega(2)$ et de rayon $2$",
        ],
        "explication": r"""1. **Écrire $|z - a|$** : $|z + 1 - 3\mathrm{i}| = |z - (-1 + 3\mathrm{i})|$ est la distance de $M$ au point d'affixe $-1 + 3\mathrm{i}$ ; de même $|z + 2\mathrm{i}| = |z - (-2\mathrm{i})|$, et l'inégalité **stricte** donne un disque ouvert.
2. **Deux distances égales** : $|z - 2\mathrm{i}| = |z - (-2)|$ décrit la médiatrice du segment qui joint les points d'affixes $2\mathrm{i}$ et $-2$ ; elle passe par $O$ (à la distance $2$ des deux) et par leur milieu $-1 + \mathrm{i}$ : c'est la droite $y = -x$ (figure).
3. **Mettre le coefficient de $z$ en facteur** : $|3z - 6| = 3\,|z - 2|$, donc la condition s'écrit $|z - 2| = 2$ : cercle de centre $\Omega(2)$ et de rayon $2$.

::: resultat
Cercle de centre $-1 + 3\mathrm{i}$, de rayon $2$ ; disque ouvert de centre $-2\mathrm{i}$, de rayon $3$ ; droite $y = -x$ ; cercle de centre $2$, de rayon $2$.
:::

::: attention Erreur fréquente
Lire le centre sans changer de signe : $|z + 1 - 3\mathrm{i}| = 2$ n'est pas le cercle de centre $1 - 3\mathrm{i}$, car $z + 1 - 3\mathrm{i} = z - (-1 + 3\mathrm{i})$. On écrit toujours $|z - a|$ avant de lire le centre.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Inégalité triangulaire",
        "partie": _P[1],
        "enonce": r"Soit $z$ un complexe tel que $|z| \le 2$ : son image est dans le disque de la figure. Cocher les affirmations vraies pour **tous** ces complexes $z$.",
        "figure": "a5_enonce",
        "choix": [
            r"$\operatorname{Re}(z) \le 1$",
            r"$|z + 3\mathrm{i}| \le 5$",
            r"$|z + 3\mathrm{i}| \ge 3$",
            r"$|z - 4| \ge 2$",
            r"$\left|z^3 - 2\right| \le 10$",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Majorer par l'inégalité triangulaire** : $|z + 3\mathrm{i}| \le |z| + |3\mathrm{i}| \le 2 + 3 = 5$ (vrai) ; $\left|z^3 - 2\right| \le |z|^3 + 2 \le 8 + 2 = 10$ (vrai).
2. **Minorer par la seconde inégalité** : $|z - 4| \ge |4| - |z| \ge 4 - 2 = 2$ (vrai) : le point d'affixe $4$ est à la distance $4$ de $O$, et le disque a pour rayon $2$ (figure).
3. **Contre-exemples** : $z = 2$ donne $\operatorname{Re}(z) = 2 \gt 1$ (faux) ; $z = -2\mathrm{i}$ donne $|z + 3\mathrm{i}| = |\mathrm{i}| = 1 \lt 3$ (faux) : le point d'affixe $-3\mathrm{i}$ n'est qu'à la distance $1$ du disque.

::: resultat
Justes : $|z + 3\mathrm{i}| \le 5$ ; $|z - 4| \ge 2$ ; $\left|z^3 - 2\right| \le 10$.
:::

::: attention Erreur fréquente
Minorer avec l'inégalité triangulaire « à l'envers » : $|z + 3\mathrm{i}| \ge |z| + |3\mathrm{i}|$ est faux. La minoration correcte est $|z + 3\mathrm{i}| \ge |3\mathrm{i}| - |z| \ge 1$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : module 1, trigonométrie, forme trigonométrique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Forme trigonométrique",
        "partie": _P[3],
        "enonce": r"Quelle est la forme trigonométrique de $z = \sqrt{3} - 3\mathrm{i}$ ?",
        "choix": [
            r"$2\sqrt{3}\,\mathrm{e}^{-\mathrm{i}\pi/3}$",
            r"$2\sqrt{3}\,\mathrm{e}^{\mathrm{i}\pi/3}$",
            r"$2\sqrt{3}\,\mathrm{e}^{-\mathrm{i}\pi/6}$",
            r"$12\,\mathrm{e}^{-\mathrm{i}\pi/3}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le module** : $|z| = \sqrt{3 + 9} = \sqrt{12} = 2\sqrt{3}$.
2. **Mettre le module en facteur** : $z = 2\sqrt{3}\left(\dfrac{\sqrt{3}}{2\sqrt{3}} - \dfrac{3}{2\sqrt{3}}\mathrm{i}\right) = 2\sqrt{3}\left(\dfrac{1}{2} - \dfrac{\sqrt{3}}{2}\mathrm{i}\right)$.
3. **Reconnaître l'angle** : $\cos\theta = \frac{1}{2}$ et $\sin\theta = -\frac{\sqrt{3}}{2}$ pour $\theta = -\frac{\pi}{3}$ ; le point est sous l'axe réel, à droite de l'axe imaginaire (figure).

::: resultat
$\sqrt{3} - 3\mathrm{i} = 2\sqrt{3}\,\mathrm{e}^{-\mathrm{i}\pi/3}$.
:::

::: attention Erreur fréquente
Échanger le cosinus et le sinus : $\cos\theta = \frac{\sqrt{3}}{2}$ et $\sin\theta = -\frac{1}{2}$ donnent $-\frac{\pi}{6}$. C'est la partie **réelle** divisée par le module qui donne $\cos\theta$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Exponentielle d'une somme",
        "partie": _P[2],
        "enonce": r"$\mathrm{e}^{5\mathrm{i}\pi/12} \times \mathrm{e}^{\mathrm{i}\pi/4} = -\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}\mathrm{i}$.",
        "reponse": True,
        "explication": r"""1. **Ajouter les angles** : $\mathrm{e}^{\mathrm{i}a}\,\mathrm{e}^{\mathrm{i}b} = \mathrm{e}^{\mathrm{i}(a + b)}$, et $\frac{5\pi}{12} + \frac{\pi}{4} = \frac{5\pi}{12} + \frac{3\pi}{12} = \frac{8\pi}{12} = \frac{2\pi}{3}$.
2. **Valeurs remarquables** : $\mathrm{e}^{2\mathrm{i}\pi/3} = \cos\frac{2\pi}{3} + \mathrm{i}\sin\frac{2\pi}{3} = -\frac{1}{2} + \frac{\sqrt{3}}{2}\mathrm{i}$.
3. **Lecture géométrique** : multiplier par $\mathrm{e}^{\mathrm{i}\pi/4}$ fait tourner le point d'affixe $\mathrm{e}^{5\mathrm{i}\pi/12}$ d'un huitième de tour autour de $O$, sans changer sa distance à $O$ (figure).

::: resultat
Vrai : le produit vaut $\mathrm{e}^{2\mathrm{i}\pi/3} = -\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}\mathrm{i}$.
:::

::: attention Erreur fréquente
Multiplier les angles au lieu de les ajouter : dans un produit d'exponentielles $\mathrm{e}^{\mathrm{i}a}\,\mathrm{e}^{\mathrm{i}b}$, ce sont les arguments qui **s'ajoutent**.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Linéariser",
        "partie": _P[2],
        "enonce": r"Pour tout réel $t$, on écrit $\cos t\,\sin^2 t = \alpha\cos t + \beta\cos(3t)$, avec $\alpha$ et $\beta$ réels. Que vaut $\beta$ ? (Une fraction s'écrit avec « / ».)",
        "nature": "nombre",
        "reponses": ["-1/4"],
        "acceptees": ["-1/4", "−1/4", "-0,25"],
        "refusees": ["1/4", "-1/8", "1/8", "-3/4"],
        "tolerance": 0.001,
        "placeholder": "β",
        "explication": r"""1. **Formules d'Euler** : avec $u = \mathrm{e}^{\mathrm{i}t}$ et $v = \mathrm{e}^{-\mathrm{i}t}$ (donc $uv = 1$), $\cos t\,\sin^2 t = \dfrac{u + v}{2} \times \dfrac{(u - v)^2}{(2\mathrm{i})^2} = -\dfrac{(u + v)(u - v)^2}{8}$.
2. **Développer** : $(u + v)(u - v)^2 = \left(u^2 - v^2\right)(u - v) = u^3 + v^3 - uv(u + v) = 2\cos(3t) - 2\cos t$ (figure).
3. **Conclure** : $\cos t\,\sin^2 t = \dfrac{\cos t - \cos(3t)}{4}$, donc $\alpha = \frac{1}{4}$ et $\beta = -\frac{1}{4}$. Contrôle en $t = \frac{\pi}{3}$ : $\frac{1}{2} \times \frac{3}{4} = \frac{3}{8}$ et $\frac{\frac{1}{2} - \cos\pi}{4} = \frac{3}{8}$.

::: resultat
$\beta = -\dfrac{1}{4}$ : $\cos t\,\sin^2 t = \dfrac{\cos t - \cos(3t)}{4}$.
:::

::: attention Erreur fréquente
Oublier que $(2\mathrm{i})^2 = -4$, et non $4$ : tout le résultat change de signe et l'on trouve $\beta = \frac{1}{4}$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Arguments principaux",
        "partie": _P[3],
        "enonce": r"Associer chaque complexe à son argument principal, c'est-à-dire à son argument dans $\left]-\pi\,;\pi\right]$.",
        "gauche": [
            r"$(1 - \mathrm{i})^3$",
            r"$-3\,\mathrm{e}^{\mathrm{i}\pi/5}$",
            r"$\dfrac{\mathrm{i}}{1 - \mathrm{i}}$",
            r"$1 + \mathrm{e}^{\mathrm{i}\pi/3}$",
        ],
        "droite": [r"$-\dfrac{3\pi}{4}$", r"$-\dfrac{4\pi}{5}$", r"$\dfrac{3\pi}{4}$", r"$\dfrac{\pi}{6}$"],
        "explication": r"""1. **Puissance et quotient** : $1 - \mathrm{i} = \sqrt{2}\,\mathrm{e}^{-\mathrm{i}\pi/4}$, donc $\arg(1 - \mathrm{i})^3 \equiv -\frac{3\pi}{4}$ ; et $\arg\frac{\mathrm{i}}{1 - \mathrm{i}} \equiv \frac{\pi}{2} - \left(-\frac{\pi}{4}\right) = \frac{3\pi}{4}$.
2. **Un facteur négatif** : $-3\,\mathrm{e}^{\mathrm{i}\pi/5} = 3\,\mathrm{e}^{\mathrm{i}\pi}\,\mathrm{e}^{\mathrm{i}\pi/5} = 3\,\mathrm{e}^{6\mathrm{i}\pi/5}$, et $\frac{6\pi}{5} - 2\pi = -\frac{4\pi}{5}$ appartient à $\left]-\pi\,;\pi\right]$.
3. **Angle moitié** : $1 + \mathrm{e}^{\mathrm{i}\pi/3} = 2\cos\frac{\pi}{6}\,\mathrm{e}^{\mathrm{i}\pi/6} = \sqrt{3}\,\mathrm{e}^{\mathrm{i}\pi/6}$, avec $\sqrt{3} \gt 0$ : c'est une forme trigonométrique (figure).

::: resultat
$-\dfrac{3\pi}{4}$ ; $-\dfrac{4\pi}{5}$ ; $\dfrac{3\pi}{4}$ ; $\dfrac{\pi}{6}$.
:::

::: attention Erreur fréquente
Lire $\frac{\pi}{5}$ comme argument de $-3\,\mathrm{e}^{\mathrm{i}\pi/5}$ : dans $r\,\mathrm{e}^{\mathrm{i}\theta}$, il faut $r \gt 0$. Le signe « $-$ » ajoute $\pi$ à l'argument.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Angle moitié, Moivre, sommes",
        "partie": _P[2],
        "enonce": r"Cocher les égalités vraies pour **tout** réel $t$ (et, dans la dernière, pour tout entier $n \ge 1$ et tout réel $t \not\equiv 0\ [2\pi]$).",
        "choix": [
            r"$\mathrm{e}^{\mathrm{i}t} + \mathrm{e}^{3\mathrm{i}t} = 2\cos t\,\mathrm{e}^{2\mathrm{i}t}$",
            r"$\sin(4t) - \sin(2t) = 2\cos(3t)\sin t$",
            r"$\left|1 + \mathrm{e}^{\mathrm{i}t}\right| = 2\cos\dfrac{t}{2}$",
            r"$\cos(3t) = 4\cos^3 t - 3\cos t$",
            r"$\displaystyle\sum_{k=0}^{n} \cos(kt) = \frac{\sin\frac{(n + 1)t}{2}}{\sin\frac{t}{2}}$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'angle moyen** : $\mathrm{e}^{\mathrm{i}t} + \mathrm{e}^{3\mathrm{i}t} = \mathrm{e}^{2\mathrm{i}t}\left(\mathrm{e}^{-\mathrm{i}t} + \mathrm{e}^{\mathrm{i}t}\right) = 2\cos t\,\mathrm{e}^{2\mathrm{i}t}$ (vrai) ; de même $\mathrm{e}^{4\mathrm{i}t} - \mathrm{e}^{2\mathrm{i}t} = 2\mathrm{i}\sin t\,\mathrm{e}^{3\mathrm{i}t}$, dont la partie imaginaire donne $\sin(4t) - \sin(2t) = 2\sin t\cos(3t)$ (vrai).
2. **Module, puis Moivre** : $\left|1 + \mathrm{e}^{\mathrm{i}t}\right| = 2\left|\cos\frac{t}{2}\right|$ ; pour $t = \frac{4\pi}{3}$, $2\cos\frac{2\pi}{3} = -1 \lt 0$ ne peut pas être un module (faux). Avec $c = \cos t$ et $s = \sin t$, $\cos(3t) = \operatorname{Re}(c + \mathrm{i}s)^3 = c^3 - 3cs^2 = 4c^3 - 3c$ (vrai).
3. **La somme** : le cours donne $\displaystyle\sum_{k=0}^{n}\cos(kt) = \frac{\sin\frac{(n + 1)t}{2}\cos\frac{nt}{2}}{\sin\frac{t}{2}}$ ; le facteur $\cos\frac{nt}{2}$ manque. Pour $n = 1$ et $t = \frac{\pi}{2}$ : $1 + 0 = 1$, alors que la formule proposée donne $\frac{1}{\sin\frac{\pi}{4}} = \sqrt{2}$ (faux ; figure).

::: resultat
Justes : $\mathrm{e}^{\mathrm{i}t} + \mathrm{e}^{3\mathrm{i}t} = 2\cos t\,\mathrm{e}^{2\mathrm{i}t}$ ; $\sin(4t) - \sin(2t) = 2\cos(3t)\sin t$ ; $\cos(3t) = 4\cos^3 t - 3\cos t$.
:::

::: attention Erreur fréquente
Oublier la valeur absolue dans $\left|1 + \mathrm{e}^{\mathrm{i}t}\right| = 2\left|\cos\frac{t}{2}\right|$ : $\cos\frac{t}{2}$ est négatif, par exemple, pour $t \in \left]\pi\,;3\pi\right[$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : équations, racines n-ièmes, exponentielle, géométrie
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Second degré à coefficients réels",
        "partie": _P[4],
        "enonce": r"Quelles sont les solutions dans $\mathbb{C}$ de l'équation $z^2 + 4z + 8 = 0$ ?",
        "choix": [
            r"$-2 - 2\mathrm{i}$ et $-2 + 2\mathrm{i}$",
            r"$2 - 2\mathrm{i}$ et $2 + 2\mathrm{i}$",
            r"$-2 - 4\mathrm{i}$ et $-2 + 4\mathrm{i}$",
            r"aucune, car $\Delta \lt 0$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le discriminant** : $\Delta = 4^2 - 4 \times 8 = -16 \lt 0$ : pas de solution réelle, mais deux solutions complexes conjuguées.
2. **Une racine carrée de $\Delta$** : $\delta = 4\mathrm{i}$, car $(4\mathrm{i})^2 = -16$ ; d'où $z = \frac{-4 \pm 4\mathrm{i}}{2} = -2 \pm 2\mathrm{i}$.
3. **Contrôle par la somme et le produit** : la somme vaut $-4 = -\frac{b}{a}$ et le produit $(-2)^2 + 2^2 = 8 = \frac{c}{a}$ ; les deux points sont symétriques par rapport à l'axe réel (figure).

::: resultat
Les solutions sont $-2 - 2\mathrm{i}$ et $-2 + 2\mathrm{i}$.
:::

::: attention Erreur fréquente
Conclure « aucune solution » parce que $\Delta \lt 0$ : c'est vrai dans $\mathbb{R}$, pas dans $\mathbb{C}$, où $-16$ a deux racines carrées, $4\mathrm{i}$ et $-4\mathrm{i}$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Racines de l'unité",
        "partie": _P[5],
        "enonce": r"L'équation $z^6 = 1$ a exactement deux solutions dans $\mathbb{C}$.",
        "reponse": False,
        "explication": r"""1. **Le cours** : pour tout entier $n \ge 1$, $\mathbb{U}_n$ a exactement $n$ éléments, les complexes $\mathrm{e}^{2\mathrm{i}k\pi/n}$ pour $0 \le k \le n - 1$.
2. **Ici, $n = 6$** : les solutions sont les six complexes $\mathrm{e}^{\mathrm{i}k\pi/3}$, $k \in \{0, \dots, 5\}$ : $1$, $\frac{1}{2} \pm \frac{\sqrt{3}}{2}\mathrm{i}$, $-\frac{1}{2} \pm \frac{\sqrt{3}}{2}\mathrm{i}$ et $-1$, sommets d'un hexagone régulier (figure).
3. **Contrôle** : $\left(\mathrm{e}^{\mathrm{i}\pi/3}\right)^6 = \mathrm{e}^{2\mathrm{i}\pi} = 1$, et la somme des six solutions est nulle, comme pour toutes les racines $n$-ièmes de l'unité ($n \ge 2$).

::: resultat
Faux : l'équation $z^6 = 1$ a six solutions dans $\mathbb{C}$ ; seules $1$ et $-1$ sont réelles.
:::

::: attention Erreur fréquente
Raisonner comme dans $\mathbb{R}$, où $x^6 = 1$ n'a que les deux solutions $1$ et $-1$ : dans $\mathbb{C}$, l'équation $z^n = 1$ en a exactement $n$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Équation exp(z) = a",
        "partie": _P[6],
        "enonce": r"Combien l'équation $\mathrm{e}^z = -3\mathrm{i}$ a-t-elle de solutions $z$ dont la partie imaginaire appartient à $[0\,;20]$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["1", "2", "4", "6"],
        "tolerance": 0,
        "placeholder": "nombre de solutions",
        "explication": r"""1. **Forme trigonométrique du second membre** : $-3\mathrm{i} = 3\,\mathrm{e}^{-\mathrm{i}\pi/2}$, avec $3 \gt 0$.
2. **Toutes les solutions** : $z = \ln 3 + \mathrm{i}\left(-\frac{\pi}{2} + 2k\pi\right)$, $k \in \mathbb{Z}$ ; leurs images sont alignées sur la droite verticale d'abscisse $\ln 3$, espacées de $2\pi$ (figure).
3. **Compter** : $0 \le -\frac{\pi}{2} + 2k\pi \le 20$ équivaut à $\frac{1}{4} \le k \le \frac{20}{2\pi} + \frac{1}{4} \approx 3{,}43$, donc $k \in \{1, 2, 3\}$ : parties imaginaires $\frac{3\pi}{2} \approx 4{,}7$, $\frac{7\pi}{2} \approx 11{,}0$ et $\frac{11\pi}{2} \approx 17{,}3$.

::: resultat
$3$ solutions.
:::

::: attention Erreur fréquente
Oublier que l'exponentielle complexe est $2\mathrm{i}\pi$-périodique et ne garder qu'une solution ; ou compter $k = 0$, dont la partie imaginaire $-\frac{\pi}{2}$ est négative.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Racines cubiques",
        "partie": _P[5],
        "enonce": r"On résout l'équation $z^3 = 8\mathrm{i}$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Écrire le second membre sous forme trigonométrique : $8\mathrm{i} = 8\,\mathrm{e}^{\mathrm{i}\pi/2}$.",
            r"Trouver une solution : $z_0 = 2\,\mathrm{e}^{\mathrm{i}\pi/6}$, car $2^3 = 8$ et $3 \times \frac{\pi}{6} = \frac{\pi}{2}$.",
            r"Obtenir les autres en ajoutant $\frac{2\pi}{3}$ à l'argument : $z_k = 2\,\mathrm{e}^{\mathrm{i}\left(\frac{\pi}{6} + \frac{2k\pi}{3}\right)}$, $k \in \{0, 1, 2\}$.",
            r"Passer en forme algébrique : $\sqrt{3} + \mathrm{i}$, $-\sqrt{3} + \mathrm{i}$ et $-2\mathrm{i}$.",
        ],
        "explication": r"""1. **Forme trigonométrique** : $8\mathrm{i}$ a pour module $8$ et pour argument $\frac{\pi}{2}$.
2. **Une solution, puis toutes** : $z_0 = 8^{1/3}\,\mathrm{e}^{\mathrm{i}\pi/6} = 2\,\mathrm{e}^{\mathrm{i}\pi/6}$ ; on obtient les autres en multipliant par les racines cubiques de l'unité, c'est-à-dire en ajoutant $\frac{2\pi}{3}$ puis $\frac{4\pi}{3}$ à l'argument : $\frac{5\pi}{6}$ et $\frac{3\pi}{2}$.
3. **Forme algébrique** : $2\,\mathrm{e}^{\mathrm{i}\pi/6} = \sqrt{3} + \mathrm{i}$, $2\,\mathrm{e}^{5\mathrm{i}\pi/6} = -\sqrt{3} + \mathrm{i}$ et $2\,\mathrm{e}^{3\mathrm{i}\pi/2} = -2\mathrm{i}$ : un triangle équilatéral inscrit dans le cercle de rayon $2$ (figure). Contrôle : $(-2\mathrm{i})^3 = -8\mathrm{i}^3 = 8\mathrm{i}$.

::: resultat
Les solutions sont $\sqrt{3} + \mathrm{i}$, $-\sqrt{3} + \mathrm{i}$ et $-2\mathrm{i}$.
:::

::: attention Erreur fréquente
Écrire les arguments $\frac{\pi}{6} + 2k\pi$ : on ne trouve alors qu'**un** point. L'argument de $z_k$ est $\frac{\frac{\pi}{2} + 2k\pi}{3} = \frac{\pi}{6} + \frac{2k\pi}{3}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Similitude directe",
        "partie": _P[7],
        "enonce": r"Soit $f$ l'application du plan complexe définie par $f(z) = (1 - \mathrm{i})z + 2\mathrm{i}$ ; on note $M'$ l'image du point $M$ d'affixe $z$. Cocher les affirmations vraies.",
        "choix": [
            r"$f$ est la rotation de centre $\Omega(2)$ et d'angle $-\dfrac{\pi}{4}$.",
            r"$f$ a un unique point fixe, d'affixe $2$.",
            r"$f$ est la similitude directe de centre $\Omega(2)$, de rapport $\sqrt{2}$ et d'angle $-\dfrac{\pi}{4}$.",
            r"$f$ transforme le cercle de centre $O$ et de rayon $1$ en le cercle de centre $2\mathrm{i}$ et de rayon $1$.",
            r"Pour tout point $M \ne \Omega$, le triangle $\Omega MM'$ est rectangle isocèle en $M$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le point fixe** : $\omega = (1 - \mathrm{i})\omega + 2\mathrm{i}$ équivaut à $\mathrm{i}\omega = 2\mathrm{i}$, soit $\omega = 2$ (vrai) ; alors $f(z) - 2 = (1 - \mathrm{i})(z - 2)$ pour tout $z$.
2. **Lire $a = 1 - \mathrm{i} = \sqrt{2}\,\mathrm{e}^{-\mathrm{i}\pi/4}$** : rapport $\sqrt{2}$ et angle $-\frac{\pi}{4}$ (vrai) ; ce n'est pas une rotation, car $|a| \ne 1$ (faux) ; l'image du cercle de centre $O$ et de rayon $1$ est le cercle de centre $f(0) = 2\mathrm{i}$ et de rayon $\sqrt{2} \times 1$ (faux).
3. **Le triangle** : avec $z' = f(z)$, $z' - z = (1 - \mathrm{i})(z - 2) - (z - 2) = -\mathrm{i}(z - 2)$, donc $\frac{z' - z}{2 - z} = \mathrm{i}$ : module $1$ et argument $\frac{\pi}{2}$, d'où $MM' = M\Omega$ et un angle droit en $M$ (vrai ; figure).

::: resultat
Justes : $f$ a un unique point fixe, d'affixe $2$ ; $f$ est la similitude directe de centre $\Omega(2)$, de rapport $\sqrt{2}$ et d'angle $-\dfrac{\pi}{4}$ ; pour $M \ne \Omega$, le triangle $\Omega MM'$ est rectangle isocèle en $M$.
:::

::: attention Erreur fréquente
Prendre toute application $z \mapsto az + b$ avec $a$ non réel pour une rotation : c'en est une seulement si $|a| = 1$ ; ici $|1 - \mathrm{i}| = \sqrt{2}$ agrandit les distances.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Forme algébrique, conjugué et module",
        "intro": "Forme algébrique d'un quotient, puissances de i, module d'un quotient, cercles, disques et médiatrices, inégalité triangulaire.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Module 1 et forme trigonométrique",
        "intro": "Forme trigonométrique, exponentielle d'une somme, linéarisation, arguments principaux, angle moitié et formule de Moivre.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Équations, racines n-ièmes et géométrie",
        "intro": "Second degré dans ℂ, racines de l'unité, équation exp(z) = a, racines cubiques et similitude directe.",
        "duree": 9,
        "parties": _P[4:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
