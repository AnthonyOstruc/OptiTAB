# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Techniques fondamentales de calcul différentiel et intégral » (MPSI, notion 461).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (intervalles d'un ensemble de définition, courbe d'une fonction impaire, tangente,
pente −1 de ln(cos x) en π/4, courbes symétriques d'une bijection et de sa réciproque, cercle et Arccos, courbe
de x^{ln 2}, échelle des puissances de 10, courbe de Arccos(2x), spirale t ↦ e^{(1+2i)t}, aires sous des
courbes, familles de solutions d'équations différentielles, solution d'un problème de Cauchy).
Vérifications : verif_quiz.py (sympy). Parties = sections I à VII du cours (cours_462.txt) ; quiz _P[0:2],
_P[2:4], _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : ln(4 − x²)/√(x + 1),
ln((3 − x)/(3 + x)), ln(2 + x²), √(x² + 4), ln(cos x), e^{√x}, 1/(1 + eˣ), x + eˣ, Arccos(cos(4π/3)),
x^{ln 2}, 3⁵⁰, Arccos(2x), Arctan √x, ln(ch x), 2^{3x}, e^{(1+2i)t}, sin x cos² x, y' − 3y = 6, x ln x sur
[1 ; e], y' + y = x e^{−x}, y'' − 6y' + 9y = 18 ; épreuve : e^{−x} sin(4x), y'' + 2y' + 17y = 0.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_461", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 461,
    "titre": "Techniques fondamentales de calcul différentiel et intégral",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : généralités, dérivation
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ensemble de définition",
        "partie": _P[0],
        "enonce": r"Quel est l'ensemble de définition de la fonction $f : x \mapsto \dfrac{\ln\left(4 - x^2\right)}{\sqrt{x + 1}}$ ?",
        "choix": [r"$\left]-1\,;2\right[$", r"$\left]-2\,;2\right[$", r"$\left[-1\,;2\right[$", r"$\left]-1\,;+\infty\right[$"],
        "bonne": 0,
        "explication": r"""1. **Le logarithme** : $\ln\left(4 - x^2\right)$ existe si et seulement si $4 - x^2 \gt 0$, c'est-à-dire $-2 \lt x \lt 2$.
2. **La racine au dénominateur** : $\sqrt{x + 1}$ doit exister **et** être non nulle, donc $x + 1 \gt 0$, soit $x \gt -1$ (inégalité stricte).
3. **Les deux conditions à la fois** : $\left]-2\,;2\right[ \cap \left]-1\,;+\infty\right[ = \left]-1\,;2\right[$ (figure).

::: resultat
$\mathcal{D}_f = \left]-1\,;2\right[$.
:::

::: attention Erreur fréquente
Garder $-1$ : $\sqrt{x + 1}$ existe bien en $-1$, mais elle y vaut $0$, et elle est au dénominateur. Une racine au dénominateur impose une inégalité **stricte**.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Parité",
        "partie": _P[0],
        "enonce": r"La fonction $f : x \mapsto \ln\left(\dfrac{3 - x}{3 + x}\right)$ est impaire sur $\left]-3\,;3\right[$.",
        "reponse": True,
        "explication": r"""1. **Un domaine symétrique** : sur $\left]-3\,;3\right[$, $3 - x \gt 0$ et $3 + x \gt 0$, donc $f$ est définie, et $-x$ appartient à l'intervalle dès que $x$ y appartient.
2. **Calculer $f(-x)$** : $f(-x) = \ln\left(\dfrac{3 + x}{3 - x}\right) = -\ln\left(\dfrac{3 - x}{3 + x}\right) = -f(x)$, car $\ln\frac{1}{a} = -\ln a$.
3. **Lecture graphique** : la courbe est symétrique par rapport à l'origine ; par exemple $f(2{,}4) = \ln\frac{0{,}6}{5{,}4} = \ln\frac{1}{9} = -\ln 9$ et $f(-2{,}4) = \ln 9$ (figure).

::: resultat
Vrai : $f(-x) = -f(x)$ pour tout $x \in \left]-3\,;3\right[$.
:::

::: attention Erreur fréquente
Conclure sans comparer $f(-x)$ à $-f(x)$, ou oublier de vérifier que le domaine est symétrique : une fonction définie sur $\left]-3\,;4\right[$, par exemple, ne peut être ni paire ni impaire.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Équation d'une tangente",
        "partie": _P[1],
        "enonce": r"La tangente à la courbe de $f : x \mapsto \ln\left(2 + x^2\right)$ au point d'abscisse $1$ a pour équation $y = ax + b$. Que vaut $b$ ? (Valeur exacte, ou approchée à $10^{-3}$ près.)",
        "nature": "nombre",
        "reponses": ["ln(3)-2/3"],
        "acceptees": ["ln(3)-2/3", "ln3-2/3", "0,432"],
        "refusees": ["ln(3)", "ln(3)-1/3", "ln(3)+2/3", "2/3"],
        "tolerance": 0.001,
        "placeholder": "b",
        "explication": r"""1. **Dériver une composée** (forme $\frac{u'}{u}$) : $f'(x) = \dfrac{2x}{2 + x^2}$, donc $f'(1) = \frac{2}{3}$ ; et $f(1) = \ln 3$.
2. **L'équation de la tangente** : $y = f'(1)(x - 1) + f(1) = \frac{2}{3}x - \frac{2}{3} + \ln 3$.
3. **Lire $b$** : c'est l'ordonnée du point où la tangente coupe l'axe des ordonnées, $b = \ln 3 - \frac{2}{3} \approx 0{,}432$ (figure).

::: resultat
$b = \ln 3 - \dfrac{2}{3} \approx 0{,}432$.
:::

::: attention Erreur fréquente
Dériver $\ln\left(2 + x^2\right)$ en $\dfrac{1}{2 + x^2}$, sans le facteur $u'(x) = 2x$ : on trouve une pente $\frac{1}{3}$ et $b = \ln 3 - \frac{1}{3}$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Dériver une composée",
        "partie": _P[1],
        "enonce": r"Associer chaque fonction à sa dérivée (sur un intervalle où elle est dérivable).",
        "gauche": [
            r"$x \mapsto \sqrt{x^2 + 4}$",
            r"$x \mapsto \ln(\cos x)$",
            r"$x \mapsto \mathrm{e}^{\sqrt{x}}$",
            r"$x \mapsto \dfrac{1}{1 + \mathrm{e}^x}$",
        ],
        "droite": [
            r"$x \mapsto \dfrac{x}{\sqrt{x^2 + 4}}$",
            r"$x \mapsto -\tan x$",
            r"$x \mapsto \dfrac{\mathrm{e}^{\sqrt{x}}}{2\sqrt{x}}$",
            r"$x \mapsto -\dfrac{\mathrm{e}^x}{\left(1 + \mathrm{e}^x\right)^2}$",
        ],
        "explication": r"""1. **Racine et logarithme** : $\left(\sqrt{u}\right)' = \dfrac{u'}{2\sqrt{u}}$ donne $\dfrac{2x}{2\sqrt{x^2 + 4}} = \dfrac{x}{\sqrt{x^2 + 4}}$ ; $(\ln u)' = \dfrac{u'}{u}$ donne $\dfrac{-\sin x}{\cos x} = -\tan x$.
2. **Exponentielle et inverse** : $\left(\mathrm{e}^{u}\right)' = u'\,\mathrm{e}^{u}$ avec $u = \sqrt{x}$ et $u' = \frac{1}{2\sqrt{x}}$ ; $\left(\frac{1}{u}\right)' = -\dfrac{u'}{u^2}$ avec $u = 1 + \mathrm{e}^x$.
3. **Contrôle graphique** : en $\frac{\pi}{4}$, la tangente à la courbe de $x \mapsto \ln(\cos x)$ a pour pente $-\tan\frac{\pi}{4} = -1$ (figure).

::: resultat
$\dfrac{x}{\sqrt{x^2 + 4}}$ ; $-\tan x$ ; $\dfrac{\mathrm{e}^{\sqrt{x}}}{2\sqrt{x}}$ ; $-\dfrac{\mathrm{e}^x}{\left(1 + \mathrm{e}^x\right)^2}$.
:::

::: attention Erreur fréquente
Oublier la dérivée de la fonction « intérieure » : $\big(\ln(\cos x)\big)' = \dfrac{1}{\cos x}$ est faux. On dérive la fonction extérieure **au point** $u(x)$, puis on multiplie par $u'(x)$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dérivée d'une bijection réciproque",
        "partie": _P[1],
        "enonce": r"La fonction $f : x \mapsto x + \mathrm{e}^x$ est une bijection de $\mathbb{R}$ sur $\mathbb{R}$ ; on note $g$ sa bijection réciproque. Cocher les affirmations vraies.",
        "choix": [
            r"$g(1) = 0$",
            r"$g'(1) = \dfrac{1}{1 + \mathrm{e}}$",
            r"$g'(1) = \dfrac{1}{2}$",
            r"$g$ est strictement croissante sur $\mathbb{R}$",
            r"la courbe de $g$ est la symétrique de celle de $f$ par rapport à l'axe des ordonnées",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **L'antécédent de $1$** : $f(0) = 0 + \mathrm{e}^0 = 1$, donc $g(1) = 0$ (vrai).
2. **Dérivée de la réciproque** : $f'(x) = 1 + \mathrm{e}^x \gt 0$ et $g'(1) = \dfrac{1}{f'\big(g(1)\big)} = \dfrac{1}{f'(0)} = \dfrac{1}{2}$ (vrai) ; la valeur $\frac{1}{f'(1)} = \frac{1}{1 + \mathrm{e}}$ est fausse.
3. **Monotonie et symétrie** : $g' = \frac{1}{f' \circ g} \gt 0$, donc $g$ est strictement croissante (vrai) ; la courbe de $g$ est la symétrique de celle de $f$ par rapport à la droite d'équation $y = x$, pas par rapport à l'axe des ordonnées (faux) ; les tangentes en $(0\,;1)$ et en $(1\,;0)$ ont des pentes inverses, $2$ et $\frac{1}{2}$ (figure).

::: resultat
Justes : $g(1) = 0$ ; $g'(1) = \dfrac{1}{2}$ ; $g$ est strictement croissante sur $\mathbb{R}$.
:::

::: attention Erreur fréquente
Calculer $g'(1) = \frac{1}{f'(1)}$ : la formule est $g'(y) = \dfrac{1}{f'\big(g(y)\big)}$ ; on évalue $f'$ en l'**antécédent** $g(1) = 0$, pas en $1$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : fonctions usuelles, fonctions à valeurs complexes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Arccos(cos t)",
        "partie": _P[2],
        "enonce": r"Que vaut $\operatorname{Arccos}\left(\cos\dfrac{4\pi}{3}\right)$ ?",
        "choix": [r"$\dfrac{2\pi}{3}$", r"$\dfrac{4\pi}{3}$", r"$-\dfrac{2\pi}{3}$", r"$\dfrac{\pi}{3}$"],
        "bonne": 0,
        "explication": r"""1. **L'intervalle des valeurs** : $\operatorname{Arccos}$ prend ses valeurs dans $[0\,;\pi]$, qui ne contient pas $\frac{4\pi}{3}$ : la réponse n'est donc pas $\frac{4\pi}{3}$.
2. **Le même cosinus dans $[0\,;\pi]$** : $\cos\frac{4\pi}{3} = \cos\left(2\pi - \frac{4\pi}{3}\right) = \cos\frac{2\pi}{3} = -\frac{1}{2}$, et $\frac{2\pi}{3} \in [0\,;\pi]$.
3. **Sur le cercle** : les points associés à $\frac{4\pi}{3}$ et à $\frac{2\pi}{3}$ ont la même abscisse $-\frac{1}{2}$ ; $\operatorname{Arccos}$ retient celui du demi-cercle supérieur (figure).

::: resultat
$\operatorname{Arccos}\left(\cos\dfrac{4\pi}{3}\right) = \dfrac{2\pi}{3}$.
:::

::: attention Erreur fréquente
Simplifier $\operatorname{Arccos}(\cos t) = t$ sans regarder $t$ : cette égalité n'est vraie que pour $t \in [0\,;\pi]$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Puissances réelles",
        "partie": _P[2],
        "enonce": r"Pour tout réel $x \gt 0$, $x^{\ln 2} = 2^{\ln x}$.",
        "reponse": True,
        "explication": r"""1. **La définition** : pour $a \gt 0$ et $b$ réel, $a^b = \mathrm{e}^{b\ln a}$.
2. **Les deux membres** : $x^{\ln 2} = \mathrm{e}^{\ln 2 \times \ln x}$ et $2^{\ln x} = \mathrm{e}^{\ln x \times \ln 2}$ : les exposants sont égaux.
3. **Contrôle** : en $x = \mathrm{e}$, les deux valent $\mathrm{e}^{\ln 2} = 2$ ; en $x = \mathrm{e}^2$, les deux valent $4$ (figure).

::: resultat
Vrai : $x^{\ln 2} = 2^{\ln x} = \mathrm{e}^{\ln 2\,\ln x}$.
:::

::: attention Erreur fréquente
Écrire $\ln\left(x^{\ln 2}\right) = (\ln x)^{\ln 2}$ : la règle est $\ln\left(a^b\right) = b\ln a$, l'exposant sort **en facteur**.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Nombre de chiffres",
        "partie": _P[2],
        "enonce": r"Combien de chiffres compte l'écriture décimale de $3^{50}$ ? On donne $\log_{10} 3 \approx 0{,}4771$.",
        "nature": "nombre",
        "reponses": ["24"],
        "acceptees": ["24"],
        "refusees": ["23", "25", "50", "15"],
        "tolerance": 0,
        "placeholder": "nombre de chiffres",
        "explication": r"""1. **Le principe** : un entier $n \ge 1$ a $k$ chiffres si et seulement si $10^{k - 1} \le n \lt 10^k$, c'est-à-dire $k - 1 \le \log_{10} n \lt k$.
2. **Le calcul** : $\log_{10}\left(3^{50}\right) = 50\log_{10} 3 \approx 23{,}86$.
3. **Conclure** : $23 \le \log_{10}\left(3^{50}\right) \lt 24$, donc $10^{23} \le 3^{50} \lt 10^{24}$ et $3^{50}$ a $24$ chiffres (figure).

::: resultat
$3^{50}$ s'écrit avec $24$ chiffres.
:::

::: attention Erreur fréquente
Répondre $23 = \left\lfloor 50\log_{10} 3\right\rfloor$ : le nombre de chiffres est $\left\lfloor \log_{10} n\right\rfloor + 1$. Par exemple, $10$ a deux chiffres, alors que $\log_{10} 10 = 1$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Dérivées des fonctions usuelles",
        "partie": _P[2],
        "enonce": r"Associer chaque fonction à sa dérivée (sur un intervalle où elle est dérivable).",
        "gauche": [
            r"$x \mapsto \operatorname{Arccos}(2x)$",
            r"$x \mapsto \operatorname{Arctan}\sqrt{x}$",
            r"$x \mapsto \ln(\operatorname{ch} x)$",
            r"$x \mapsto 2^{3x}$",
        ],
        "droite": [
            r"$x \mapsto -\dfrac{2}{\sqrt{1 - 4x^2}}$",
            r"$x \mapsto \dfrac{1}{2\sqrt{x}\,(1 + x)}$",
            r"$x \mapsto \operatorname{th} x$",
            r"$x \mapsto 3\ln 2 \times 2^{3x}$",
        ],
        "explication": r"""1. **Fonctions circulaires réciproques** : $\operatorname{Arccos}'(u) = -\dfrac{1}{\sqrt{1 - u^2}}$, avec $u = 2x$ et $u' = 2$, sur $\left]-\frac{1}{2}\,;\frac{1}{2}\right[$ ; $\operatorname{Arctan}'(u) = \dfrac{1}{1 + u^2}$, avec $u = \sqrt{x}$ et $u' = \frac{1}{2\sqrt{x}}$, sur $\left]0\,;+\infty\right[$.
2. **Hyperbolique et exponentielle** : $\big(\ln(\operatorname{ch} x)\big)' = \dfrac{\operatorname{sh} x}{\operatorname{ch} x} = \operatorname{th} x$ ; $2^{3x} = \mathrm{e}^{3x\ln 2}$ a pour dérivée $3\ln 2\,\mathrm{e}^{3x\ln 2}$.
3. **Contrôle graphique** : la courbe de $x \mapsto \operatorname{Arccos}(2x)$ descend de $\pi$ à $0$ sur $\left[-\frac{1}{2}\,;\frac{1}{2}\right]$, avec une pente $-2$ en $0$ et des tangentes verticales aux deux bords (figure).

::: resultat
$-\dfrac{2}{\sqrt{1 - 4x^2}}$ ; $\dfrac{1}{2\sqrt{x}\,(1 + x)}$ ; $\operatorname{th} x$ ; $3\ln 2 \times 2^{3x}$.
:::

::: attention Erreur fréquente
Dériver $2^{3x}$ comme une puissance, en $3x \times 2^{3x - 1}$ : l'exposant est variable ; on revient toujours à l'exponentielle, $2^{3x} = \mathrm{e}^{3x\ln 2}$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dérivée d'une exponentielle complexe",
        "partie": _P[3],
        "enonce": r"Soit $\varphi : \mathbb{R} \to \mathbb{C}$ la fonction définie par $\varphi(t) = \mathrm{e}^{(1 + 2\mathrm{i})t}$. Cocher les affirmations vraies.",
        "choix": [
            r"Pour tout réel $t$, $\varphi'(t) = (1 + 2\mathrm{i})\,\mathrm{e}^{(1 + 2\mathrm{i})t}$.",
            r"Pour tout réel $t$, $|\varphi(t)| = \mathrm{e}^t$.",
            r"La dérivée de $t \mapsto \operatorname{Re}\varphi(t)$ est $t \mapsto \mathrm{e}^t\big(\cos(2t) - 2\sin(2t)\big)$.",
            r"Pour tout réel $t$, $|\varphi'(t)| = \mathrm{e}^t$.",
            r"$\varphi(\pi) = -\mathrm{e}^{\pi}$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Dérivée de $\exp(\psi)$** : avec $\psi(t) = (1 + 2\mathrm{i})t$, $\left(\mathrm{e}^{\psi}\right)' = \psi'\,\mathrm{e}^{\psi}$, d'où $\varphi'(t) = (1 + 2\mathrm{i})\,\varphi(t)$ (vrai).
2. **Module et partie réelle** : $\varphi(t) = \mathrm{e}^t\,\mathrm{e}^{2\mathrm{i}t}$, donc $|\varphi(t)| = \mathrm{e}^t$ (vrai) ; $\operatorname{Re}\varphi(t) = \mathrm{e}^t\cos(2t)$ a pour dérivée $\mathrm{e}^t\cos(2t) - 2\,\mathrm{e}^t\sin(2t)$, qui est bien $\operatorname{Re}\varphi'(t)$ (vrai).
3. **Les deux pièges** : $|\varphi'(t)| = |1 + 2\mathrm{i}|\,|\varphi(t)| = \sqrt{5}\,\mathrm{e}^t$ (faux) ; $\varphi(\pi) = \mathrm{e}^{\pi}\,\mathrm{e}^{2\mathrm{i}\pi} = \mathrm{e}^{\pi}$ (faux). Au point $\varphi(0) = 1$, le vecteur vitesse $\varphi'(0) = 1 + 2\mathrm{i}$ est tangent à la spirale (figure).

::: resultat
Justes : $\varphi'(t) = (1 + 2\mathrm{i})\,\mathrm{e}^{(1 + 2\mathrm{i})t}$ ; $|\varphi(t)| = \mathrm{e}^t$ ; la dérivée de $\operatorname{Re}\varphi$ est $t \mapsto \mathrm{e}^t\big(\cos(2t) - 2\sin(2t)\big)$.
:::

::: attention Erreur fréquente
Croire que la vitesse a le même module que la distance à $O$ : $|\varphi'(t)| = \sqrt{5}\,\mathrm{e}^t \gt \mathrm{e}^t$, car le point s'éloigne de $O$ **et** tourne en même temps.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : primitives, intégrales, équations différentielles
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître une forme u'u²",
        "partie": _P[4],
        "enonce": r"Que vaut $\displaystyle\int_0^{\pi/3} \sin x\,\cos^2 x\,\mathrm{d}x$ ?",
        "choix": [r"$\dfrac{7}{24}$", r"$-\dfrac{7}{24}$", r"$\dfrac{7}{8}$", r"$\dfrac{1}{24}$"],
        "bonne": 0,
        "explication": r"""1. **Reconnaître $u'u^2$** : avec $u = \cos x$, $u' = -\sin x$, donc $\sin x\,\cos^2 x = -u'u^2$, qui a pour primitive $-\dfrac{u^3}{3} = -\dfrac{\cos^3 x}{3}$.
2. **Le calcul** : $\left[-\dfrac{\cos^3 x}{3}\right]_0^{\pi/3} = -\dfrac{1}{3}\left(\dfrac{1}{2}\right)^3 + \dfrac{1}{3} = -\dfrac{1}{24} + \dfrac{8}{24} = \dfrac{7}{24}$.
3. **Contrôle** : la fonction est positive sur $\left[0\,;\frac{\pi}{3}\right]$ et ne dépasse pas $0{,}39$ ; l'intégrale est donc une aire, positive et inférieure à $\frac{\pi}{3} \times 0{,}39 \approx 0{,}41$ (figure).

::: resultat
$\displaystyle\int_0^{\pi/3} \sin x\,\cos^2 x\,\mathrm{d}x = \dfrac{7}{24}$.
:::

::: attention Erreur fréquente
Oublier le signe « $-$ » de $(\cos x)' = -\sin x$ : avec la primitive $\frac{\cos^3 x}{3}$, on trouve $-\frac{7}{24}$, un nombre négatif pour l'intégrale d'une fonction positive.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "y' + ay = b, coefficients constants",
        "partie": _P[5],
        "enonce": r"Les solutions sur $\mathbb{R}$ de l'équation $y' - 3y = 6$ sont les fonctions $x \mapsto C\,\mathrm{e}^{3x} - 2$, avec $C \in \mathbb{R}$.",
        "reponse": True,
        "explication": r"""1. **L'équation homogène** $y' - 3y = 0$, c'est-à-dire $y' = 3y$ : ses solutions sont les $x \mapsto C\,\mathrm{e}^{3x}$.
2. **Une solution particulière constante** : $y = k$ donne $0 - 3k = 6$, soit $k = -2$.
3. **La structure des solutions** : solution particulière + solutions de l'équation homogène, d'où $x \mapsto C\,\mathrm{e}^{3x} - 2$ ; la droite $y = -2$ ($C = 0$) est l'une des courbes, et les autres s'en écartent (figure).

::: resultat
Vrai : les solutions sont les $x \mapsto C\,\mathrm{e}^{3x} - 2$, $C \in \mathbb{R}$.
:::

::: attention Erreur fréquente
Écrire les solutions de $y' - 3y = 0$ sous la forme $C\,\mathrm{e}^{-3x}$ : l'équation $y' = ay$ a pour solutions les $C\,\mathrm{e}^{ax}$ ; ici $a = 3$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Intégration par parties",
        "partie": _P[4],
        "enonce": r"Que vaut $I = \displaystyle\int_1^{\mathrm{e}} x\ln x\,\mathrm{d}x$ ? (Valeur exacte, ou approchée à $10^{-3}$ près.)",
        "nature": "nombre",
        "reponses": ["(e^2+1)/4"],
        "acceptees": ["(e^2+1)/4", "(e²+1)/4", "2,097"],
        "refusees": ["e^2/2", "(e^2-1)/4", "e^2/4", "(e^2+1)/2"],
        "tolerance": 0.001,
        "placeholder": "valeur de I",
        "explication": r"""1. **Choisir les rôles** : $u'(x) = x$ et $v(x) = \ln x$, soit $u(x) = \frac{x^2}{2}$ et $v'(x) = \frac{1}{x}$ : on dérive le logarithme, qui devient une fraction simple.
2. **Intégrer par parties** : $I = \left[\dfrac{x^2}{2}\ln x\right]_1^{\mathrm{e}} - \displaystyle\int_1^{\mathrm{e}} \frac{x^2}{2} \times \frac{1}{x}\,\mathrm{d}x = \frac{\mathrm{e}^2}{2} - \left[\frac{x^2}{4}\right]_1^{\mathrm{e}} = \frac{\mathrm{e}^2}{2} - \frac{\mathrm{e}^2 - 1}{4}$.
3. **Conclure** : $I = \dfrac{\mathrm{e}^2 + 1}{4} \approx 2{,}097$ : c'est l'aire du domaine situé sous la courbe, entre les abscisses $1$ et $\mathrm{e}$ (figure).

::: resultat
$I = \dfrac{\mathrm{e}^2 + 1}{4} \approx 2{,}097$.
:::

::: attention Erreur fréquente
S'arrêter au crochet : $\left[\frac{x^2}{2}\ln x\right]_1^{\mathrm{e}} = \frac{\mathrm{e}^2}{2}$ n'est que la première partie ; il faut encore retrancher l'intégrale de $u v'$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Variation de la constante",
        "partie": _P[5],
        "enonce": r"On résout sur $\mathbb{R}$ l'équation $(E) : y' + y = x\,\mathrm{e}^{-x}$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Résoudre l'équation homogène $y' + y = 0$ : ses solutions sont les $x \mapsto C\,\mathrm{e}^{-x}$.",
            r"Chercher une solution de la forme $y(x) = C(x)\,\mathrm{e}^{-x}$, avec $C$ dérivable.",
            r"Reporter dans $(E)$ : $C'(x)\,\mathrm{e}^{-x} = x\,\mathrm{e}^{-x}$, donc $C'(x) = x$.",
            r"Choisir $C(x) = \dfrac{x^2}{2}$ : $y_p(x) = \dfrac{x^2}{2}\,\mathrm{e}^{-x}$ est une solution particulière.",
            r"Conclure : les solutions sont les $x \mapsto \left(\dfrac{x^2}{2} + K\right)\mathrm{e}^{-x}$, $K \in \mathbb{R}$.",
        ],
        "explication": r"""1. **Pourquoi faire varier la constante** : le second membre contient $\mathrm{e}^{-x}$, qui est déjà solution de l'équation homogène ; un essai $y = (ax + b)\,\mathrm{e}^{-x}$ donne $y' + y = a\,\mathrm{e}^{-x}$ et ne peut pas convenir.
2. **Le report** : $y' = C'(x)\,\mathrm{e}^{-x} - C(x)\,\mathrm{e}^{-x}$, donc $y' + y = C'(x)\,\mathrm{e}^{-x}$ ; les termes en $C(x)$ disparaissent, il ne reste que $C'(x) = x$.
3. **Contrôle** : $y_p'(x) + y_p(x) = x\,\mathrm{e}^{-x} - \frac{x^2}{2}\mathrm{e}^{-x} + \frac{x^2}{2}\mathrm{e}^{-x} = x\,\mathrm{e}^{-x}$ ; toutes les solutions tendent vers $0$ en $+\infty$ (figure).

::: resultat
Les solutions de $(E)$ sont les $x \mapsto \left(\dfrac{x^2}{2} + K\right)\mathrm{e}^{-x}$, $K \in \mathbb{R}$.
:::

::: attention Erreur fréquente
Oublier la constante $K$ à la fin : on n'aurait qu'**une** solution. L'ensemble des solutions s'obtient en ajoutant à $y_p$ toutes les solutions de l'équation homogène.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Racine double et second membre constant",
        "partie": _P[6],
        "enonce": r"On considère l'équation $(E) : y'' - 6y' + 9y = 18$ sur $\mathbb{R}$. Cocher les affirmations vraies.",
        "choix": [
            r"Les solutions de $(E)$ sont les $x \mapsto (Ax + B)\,\mathrm{e}^{3x} + 2$, avec $(A, B) \in \mathbb{R}^2$.",
            r"$x \mapsto 2 + \mathrm{e}^{3x}$ est une solution de $(E)$.",
            r"Les solutions de $(E)$ sont les $x \mapsto A\,\mathrm{e}^{3x} + B\,\mathrm{e}^{-3x} + 2$, avec $(A, B) \in \mathbb{R}^2$.",
            r"La solution de $(E)$ telle que $y(0) = 3$ et $y'(0) = 0$ est $x \mapsto (1 - 3x)\,\mathrm{e}^{3x} + 2$.",
            r"$x \mapsto 18$ est une solution particulière de $(E)$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'équation caractéristique** : $r^2 - 6r + 9 = (r - 3)^2$ a la racine double $3$ ; les solutions de l'équation homogène sont les $x \mapsto (Ax + B)\,\mathrm{e}^{3x}$, et $\mathrm{e}^{-3x}$ n'en fait pas partie (faux).
2. **Une solution particulière constante** : $y = k$ donne $9k = 18$, soit $k = 2$ (et non $18$, car $9 \times 18 \ne 18$ : faux) ; d'où la solution générale (vrai), dont $x \mapsto 2 + \mathrm{e}^{3x}$ ($A = 0$, $B = 1$) (vrai).
3. **Le problème de Cauchy** : $y(0) = B + 2 = 3$ donne $B = 1$ ; $y'(x) = (3Ax + A + 3B)\,\mathrm{e}^{3x}$, et $y'(0) = A + 3B = 0$ donne $A = -3$ : c'est $x \mapsto (1 - 3x)\,\mathrm{e}^{3x} + 2$ (vrai), dont la tangente en $0$ est horizontale (figure).

::: resultat
Justes : les solutions de $(E)$ sont les $x \mapsto (Ax + B)\,\mathrm{e}^{3x} + 2$ ; $x \mapsto 2 + \mathrm{e}^{3x}$ est une solution ; celle qui vérifie $y(0) = 3$ et $y'(0) = 0$ est $x \mapsto (1 - 3x)\,\mathrm{e}^{3x} + 2$.
:::

::: attention Erreur fréquente
Avec une racine double $r$, écrire $A\,\mathrm{e}^{rx} + B\,\mathrm{e}^{-rx}$ : la seconde solution de base est $x\,\mathrm{e}^{rx}$, d'où $(Ax + B)\,\mathrm{e}^{rx}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Étude de fonctions et dérivation",
        "intro": "Ensemble de définition, parité, tangente, dérivée d'une composée, dérivée d'une bijection réciproque.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fonctions usuelles et fonctions à valeurs complexes",
        "intro": "Arccos, puissances réelles, nombre de chiffres d'un entier, dérivées des fonctions usuelles, dérivée d'une exponentielle complexe.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Primitives et équations différentielles",
        "intro": "Primitive d'une forme u'u², intégration par parties, équations du premier ordre, variation de la constante, second ordre à racine double.",
        "duree": 9,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
