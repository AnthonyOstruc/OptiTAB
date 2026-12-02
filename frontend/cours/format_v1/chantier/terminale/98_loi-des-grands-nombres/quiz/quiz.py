# -*- coding: utf-8 -*-
"""Quiz du chapitre « Concentration, loi des grands nombres » (Terminale, notion 98) : 3 quiz de 5 questions + épreuve.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>
Parties = sections du cours (cours_98.txt) : I, II, III, IV + VI, V + VII + VIII. Autres valeurs que le cours.
"""

_CHAPITRE = {
    "notion": 98,
    "titre": "Concentration, loi des grands nombres",
    "parties": [
        "Inégalité de Bienaymé-Tchebychev",
        "Échantillon et variable moyenne",
        "Inégalité de concentration",
        "Loi des grands nombres",
        "Taille d'échantillon et méthodes du bac",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : Bienaymé-Tchebychev, moyenne
    {
        "id": "a1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Appliquer l'inégalité",
        "partie": "Inégalité de Bienaymé-Tchebychev",
        "enonce": r"$X$ a pour espérance $\mu$ et pour variance $4$. Donner le majorant de $P\big(|X - \mu| \ge 5\big)$ fourni par l'inégalité de Bienaymé-Tchebychev.",
        "nature": "nombre",
        "reponses": ["0.16"],
        "placeholder": "un nombre",
        "acceptees": ["0,16", "0.16", "4/25"],
        "refusees": ["0,8", "0,4", "0,84", "1,25"],
        "explication": r"""$$P\big(|X - \mu| \ge \delta\big) \le \frac{V}{\delta^{2}} = \frac{4}{5^{2}} = \frac{4}{25}$$

::: resultat
$P\big(|X - \mu| \ge 5\big) \le 0{,}16$
:::

::: attention Erreur fréquente
Diviser par $\delta$ au lieu de $\delta^{2}$ ($\frac{4}{5} = 0{,}8$) : l'écart est **au carré** au dénominateur.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Écarts en écarts types",
        "partie": "Inégalité de Bienaymé-Tchebychev",
        "enonce": r"Pour toute variable aléatoire $X$ d'espérance $\mu$ et d'écart type $\sigma \gt 0$ : $P\big(|X - \mu| \ge 3\sigma\big) \le \dfrac{1}{9}$.",
        "reponse": True,
        "explication": r"""Avec $\delta = 3\sigma$ : $\dfrac{V}{\delta^{2}} = \dfrac{\sigma^{2}}{9\sigma^{2}} = \dfrac{1}{9}$.

::: resultat
Vrai : un écart d'au moins $3$ écarts types a une probabilité d'au plus $\frac{1}{9} \approx 0{,}11$, quelle que soit la loi.
:::""",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Minorer la probabilité d'un encadrement",
        "partie": "Inégalité de Bienaymé-Tchebychev",
        "enonce": r"$X$ a pour espérance $30$ et pour écart type $2$. L'inégalité de Bienaymé-Tchebychev donne $P(24 \lt X \lt 36) \ge$ :",
        "choix": [r"$\dfrac{8}{9}$", r"$\dfrac{1}{9}$", r"$\dfrac{2}{3}$", r"$0{,}95$"],
        "bonne": 0,
        "explication": r"""$24 \lt X \lt 36 \iff |X - 30| \lt 6$. Avec $V = 2^{2} = 4$ et l'événement contraire :

$$P\big(|X - 30| \lt 6\big) \ge 1 - \frac{4}{6^{2}} = 1 - \frac{1}{9}$$

::: resultat
$P(24 \lt X \lt 36) \ge \dfrac{8}{9}$
:::

::: attention Erreur fréquente
Utiliser l'écart type $2$ au lieu de la variance $4$ (on trouverait $1 - \frac{2}{36}$, ou $\frac{2}{3}$ avec $\frac{2}{6}$).
:::""",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Variance de la moyenne",
        "partie": "Échantillon et variable moyenne",
        "enonce": r"Une loi a pour variance $12$. Calculer la variance de la moyenne $M_{48}$ d'un échantillon de taille $48$ de cette loi.",
        "nature": "nombre",
        "reponses": ["0.25"],
        "placeholder": "un nombre",
        "acceptees": ["0,25", "0.25", "12/48", "1/4"],
        "refusees": ["12", "576", "0,5", "4"],
        "explication": r"""$V(M_n) = \dfrac{V}{n} = \dfrac{12}{48}$.

::: resultat
$V(M_{48}) = 0{,}25$, soit $\sigma(M_{48}) = 0{,}5$.
:::

::: attention Erreur fréquente
Diviser par $n^{2}$ : c'est la variance de la **somme** qui vaut $nV$, et celle de la moyenne $\frac{V}{n}$.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Propriétés",
        "partie": "Échantillon et variable moyenne",
        "enonce": r"Cocher les affirmations **vraies** ($M_n$ moyenne d'un échantillon de taille $n$ d'une loi d'espérance $\mu$ et d'écart type $\sigma$).",
        "choix": [
            r"$E(M_n) = \mu$.",
            r"$\sigma(M_n) = \dfrac{\sigma}{n}$.",
            r"Pour une fréquence $F_n$ de succès de paramètre $p$ : $V(F_n) = \dfrac{p(1 - p)}{n}$.",
            r"L'inégalité de Bienaymé-Tchebychev donne la valeur exacte de $P\big(|X - \mu| \ge \delta\big)$.",
            r"L'inégalité de Bienaymé-Tchebychev s'applique à toute loi qui a une variance.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- $E(M_n) = \mu$ par linéarité.
- $\sigma(M_n) = \dfrac{\sigma}{\sqrt{n}}$ (la variance est divisée par $n$).
- $F_n$ est la moyenne de variables de Bernoulli de variance $p(1 - p)$.
- L'inégalité ne fournit qu'un **majorant**, souvent grossier.
- Elle n'utilise que l'espérance et la variance : c'est sa force.

::: resultat
Vraies : $E(M_n) = \mu$, $V(F_n) = \frac{p(1 - p)}{n}$, et l'inégalité vaut pour toute loi qui a une variance.
:::

::: attention Erreur fréquente
Oublier la racine : c'est par $\sqrt{n}$ que l'écart type est divisé.
:::""",
    },

    # ================================================================ quiz 2 : concentration, loi des grands nombres
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Inégalité de concentration",
        "partie": "Inégalité de concentration",
        "enonce": r"On lance $100$ fois une pièce équilibrée ; $F$ est la fréquence de « pile ». L'inégalité de concentration donne $P\big(|F - 0{,}5| \ge 0{,}1\big) \le$ :",
        "choix": [r"$0{,}25$", r"$0{,}025$", r"$2{,}5$", r"$0{,}0025$"],
        "bonne": 0,
        "explication": r"""$\mu = 0{,}5$ et $V = 0{,}5 \times 0{,}5 = 0{,}25$ ; avec $n = 100$ et $\delta = 0{,}1$ :

$$\frac{V}{n\delta^{2}} = \frac{0{,}25}{100 \times 0{,}01} = 0{,}25$$

::: resultat
$P\big(|F - 0{,}5| \ge 0{,}1\big) \le 0{,}25$ (la valeur exacte est environ $0{,}057$).
:::

::: attention Erreur fréquente
Oublier le carré de $\delta$ ($0{,}025$) : $0{,}1^{2} = 0{,}01$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ce que dit la loi des grands nombres",
        "partie": "Loi des grands nombres",
        "enonce": r"D'après la loi des grands nombres, si l'on lance une pièce équilibrée assez longtemps, la fréquence de « pile » finit par être égale à $0{,}5$.",
        "reponse": False,
        "explication": r"""La loi des grands nombres dit que la **probabilité** d'un écart d'au moins $\delta$ (fixé) tend vers $0$ quand $n$ augmente. La fréquence se rapproche de $0{,}5$, mais n'a aucune raison d'être exactement égale (par exemple, pour $n$ impair, c'est impossible).

::: resultat
Faux : la fréquence se **stabilise** autour de $0{,}5$, sans lui devenir égale.
:::""",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Démonstration de la loi des grands nombres",
        "partie": "Loi des grands nombres",
        "enonce": r"Remettre dans l'ordre la démonstration de la loi des grands nombres.",
        "etapes": [
            r"$M_n$ a pour espérance $\mu$ et pour variance $\dfrac{V}{n}$.",
            r"Bienaymé-Tchebychev appliquée à $M_n$ : $P\big(|M_n - \mu| \ge \delta\big) \le \dfrac{V}{n\delta^{2}}$.",
            r"Donc $0 \le P\big(|M_n - \mu| \ge \delta\big) \le \dfrac{V}{n\delta^{2}}$, et $\dfrac{V}{n\delta^{2}}$ tend vers $0$.",
            r"Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} P\big(|M_n - \mu| \ge \delta\big) = 0$.",
        ],
        "explication": r"""On calcule l'espérance et la variance de la moyenne, on applique Bienaymé-Tchebychev (inégalité de concentration), puis on encadre et on passe à la limite.

::: resultat
Moyenne → concentration → encadrement → gendarmes.
:::

::: attention Erreur fréquente
Appliquer l'inégalité avec la variance $V$ de $X$ au lieu de celle de $M_n$, $\frac{V}{n}$ : sans le $n$, rien ne tend vers $0$.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Taille avec la concentration",
        "partie": "Inégalité de concentration",
        "enonce": r"Une loi a pour variance $4$. Quelle taille $n$ suffit pour que l'inégalité de concentration garantisse $P\big(|M_n - \mu| \ge 0{,}5\big) \le 0{,}1$ ?",
        "nature": "nombre",
        "reponses": ["160"],
        "placeholder": "un entier",
        "acceptees": ["160"],
        "refusees": ["80", "16", "40", "800"],
        "explication": r"""$$
\begin{aligned}
\frac{4}{n \times 0{,}5^{2}} \le 0{,}1 &\iff \frac{16}{n} \le 0{,}1 \\
&\iff n \ge 160
\end{aligned}
$$

::: resultat
Une taille de $160$ suffit.
:::

::: attention Erreur fréquente
Oublier le carré : $0{,}5^{2} = 0{,}25$, et $\frac{4}{0{,}25} = 16$.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Interpréter",
        "partie": "Loi des grands nombres",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Après $5$ « face » de suite avec une pièce équilibrée, « pile » est plus probable au lancer suivant.",
            r"Pour tout $\delta \gt 0$, $P\big(|F_n - p| \ge \delta\big)$ tend vers $0$ quand $n$ tend vers $+\infty$.",
            r"On peut estimer une probabilité inconnue par la fréquence observée sur un grand nombre d'essais.",
            r"Pour $100$ lancers d'une pièce équilibrée, $P\big(|F - 0{,}5| \ge 0{,}1\big) \le 0{,}25$.",
            r"La largeur de la bande garantie par l'inégalité de concentration ne dépend pas de $n$.",
        ],
        "bonnes": [1, 2, 3],
        "explication": r"""- Les lancers sont **indépendants** : la probabilité reste $0{,}5$, il n'y a pas de « compensation ».
- C'est l'énoncé de la loi des grands nombres pour une fréquence.
- C'est ce qui justifie l'estimation d'une probabilité par une fréquence.
- $\frac{0{,}25}{100 \times 0{,}01} = 0{,}25$.
- Pour un risque fixé, la demi-largeur vaut $\sqrt{\frac{V}{n\alpha}}$ : elle diminue quand $n$ augmente.

::: resultat
Vraies : la limite nulle, l'estimation par une fréquence, et le majorant $0{,}25$.
:::

::: attention Erreur fréquente
Croire que le hasard « se rattrape » : c'est la **moyenne** qui se stabilise, pas les résultats individuels.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : tailles d'échantillon, méthodes du bac
    {
        "id": "c1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Choisir la bonne formule",
        "partie": "Taille d'échantillon et méthodes du bac",
        "enonce": r"Associer chaque situation à la formule à utiliser ($V$ variance, $\delta$ précision, $\alpha$ risque, $n$ taille).",
        "gauche": [
            "majorer un écart pour une seule variable",
            "majorer un écart pour une moyenne",
            "taille suffisante pour une moyenne",
            "taille suffisante pour une fréquence (p inconnu)",
        ],
        "droite": [r"$\dfrac{V}{\delta^{2}}$", r"$\dfrac{V}{n\delta^{2}}$", r"$n \ge \dfrac{V}{\alpha\delta^{2}}$", r"$n \ge \dfrac{1}{4\alpha\delta^{2}}$"],
        "explication": r"""- Une variable : Bienaymé-Tchebychev, $\frac{V}{\delta^{2}}$.
- Une moyenne : concentration, la variance est divisée par $n$.
- Taille pour une moyenne : on résout $\frac{V}{n\delta^{2}} \le \alpha$.
- Fréquence de paramètre inconnu : $V = p(1 - p) \le \frac{1}{4}$.

::: resultat
$\frac{V}{\delta^{2}}$ ; $\frac{V}{n\delta^{2}}$ ; $n \ge \frac{V}{\alpha\delta^{2}}$ ; $n \ge \frac{1}{4\alpha\delta^{2}}$.
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Taille d'un sondage",
        "partie": "Taille d'échantillon et méthodes du bac",
        "enonce": r"On veut estimer une proportion inconnue à $0{,}05$ près avec un risque d'au plus $0{,}1$. Quelle taille d'échantillon suffit, d'après l'inégalité de concentration ?",
        "nature": "nombre",
        "reponses": ["1000"],
        "placeholder": "un entier",
        "acceptees": ["1000", "1 000"],
        "refusees": ["100", "500", "2000", "250"],
        "explication": r"""$$n \ge \frac{1}{4\alpha\delta^{2}} = \frac{1}{4 \times 0{,}1 \times 0{,}05^{2}} = \frac{1}{0{,}001}$$

::: resultat
Un échantillon de $1\,000$ personnes suffit.
:::

::: attention Erreur fréquente
Oublier le facteur $4$ ($250$) : il vient de $p(1 - p) \le \frac{1}{4}$.
:::""",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Événement d'un seul côté",
        "partie": "Taille d'échantillon et méthodes du bac",
        "enonce": r"$X$ a pour espérance $50$ et pour variance $16$. Quel majorant de $P(X \le 42)$ l'inégalité de Bienaymé-Tchebychev permet-elle d'écrire ?",
        "choix": [r"$0{,}25$", r"$0{,}125$", r"$0{,}5$", r"$2$"],
        "bonne": 0,
        "explication": r"""$X \le 42$ implique $X - 50 \le -8$, donc $|X - 50| \ge 8$ : l'événement est inclus dans $\{|X - 50| \ge 8\}$.

$$P(X \le 42) \le P\big(|X - 50| \ge 8\big) \le \frac{16}{64}$$

::: resultat
$P(X \le 42) \le 0{,}25$
:::

::: attention Erreur fréquente
Diviser par $2$ « parce qu'on ne prend qu'un côté » ($0{,}125$) : rien ne garantit que la loi est symétrique.
:::""",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Taille pour une moyenne",
        "partie": "Taille d'échantillon et méthodes du bac",
        "enonce": r"Une loi a pour variance $9$. Quelle taille $n$ suffit pour que $P\big(|M_n - \mu| \ge 0{,}2\big) \le 0{,}05$ ?",
        "nature": "nombre",
        "reponses": ["4500"],
        "placeholder": "un entier",
        "acceptees": ["4500", "4 500"],
        "refusees": ["900", "225", "45000", "180"],
        "explication": r"""$$n \ge \frac{V}{\alpha\delta^{2}} = \frac{9}{0{,}05 \times 0{,}04} = \frac{9}{0{,}002}$$

::: resultat
Une taille de $4\,500$ suffit.
:::

::: attention Erreur fréquente
Prendre l'écart type $3$ au lieu de la variance $9$ (on trouverait $1\,500$).
:::""",
    },
    {
        "id": "c5",
        "type": "vf",
        "niveau": "Approfondissement",
        "theme": "Précision et taille",
        "partie": "Taille d'échantillon et méthodes du bac",
        "enonce": r"Pour un risque fixé, diviser la précision $\delta$ par $2$ multiplie par $4$ la taille d'échantillon suffisante.",
        "reponse": True,
        "explication": r"""La taille suffisante est proportionnelle à $\dfrac{1}{\delta^{2}}$ : remplacer $\delta$ par $\frac{\delta}{2}$ multiplie $\frac{1}{\delta^{2}}$ par $4$.

::: resultat
Vrai : deux fois plus précis demande quatre fois plus de données.
:::

::: attention Erreur fréquente
Croire que la taille double : le carré de $\delta$ multiplie l'effet par $4$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice98", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Bienaymé-Tchebychev et moyenne",
        "intro": "Majorer un écart, minorer un encadrement, variance d'une moyenne d'échantillon.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Concentration et loi des grands nombres",
        "intro": "Inégalité de concentration, démonstration et interprétation de la loi des grands nombres.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Tailles d'échantillon",
        "intro": "Choisir la formule, taille d'un sondage ou d'une moyenne, événement d'un seul côté.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
