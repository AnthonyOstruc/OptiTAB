# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Raisonnement et vocabulaire ensembliste » (MPSI, notion 114).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
La moitié entière : f : N → N, n ↦ ⌊n/2⌋ (quotient de la division euclidienne par 2) ; relation n R m ⇔ f(n) = f(m) ;
g(n) = nombre d'applications de f pour aller de n à 0.
Image réciproque, surjectivité, cardinal d'une image réciproque, quantificateurs et négations, classe d'équivalence,
récurrence forte (ordre des étapes), conséquence (plus petit n tel que g(n) = 10), bilan des raisonnements.
Tous les nombres sont recalculés par verif_quiz.py (f, g et les classes calculées sur de grands intervalles).
"""
PARTIES = [
    "Rudiments de logique",
    "Les modes de raisonnement",
    "Raisonnement par récurrence",
    "Ensembles",
    "Applications",
    "Relations binaires",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la moitié entière",
    "intro": "Une épreuve en 8 questions : image réciproque, surjectivité, quantificateurs, classes d'équivalence, récurrence forte et bilan des raisonnements.",
    "duree": 25,
    "parties": [_I, _II, _III, _V, _VI],
    "contexte": r"""On note $f : \mathbb{N} \to \mathbb{N}$ l'application qui à $n$ associe le quotient de la division euclidienne de $n$ par $2$ : $f(n) = \left\lfloor \dfrac{n}{2} \right\rfloor$. Par exemple, $f(11) = 5$ et $f(12) = 6$.

On note $\mathcal{R}$ la relation définie sur $\mathbb{N}$ par : $n\,\mathcal{R}\,m \iff f(n) = f(m)$.

Pour tout entier $n \ge 1$, on note $g(n)$ le nombre de fois qu'il faut appliquer $f$, en partant de $n$, pour obtenir $0$ pour la première fois. Par exemple, $g(11) = 4$ (figure).""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Image réciproque",
            "partie": _V,
            "enonce": r"Que vaut l'image réciproque $f^{-1}\big(\{3\}\big)$ ?",
            "choix": [r"$\{6, 7\}$", r"$\{6\}$", r"$\{1\}$", r"$\varnothing$, car $f$ n'est pas bijective"],
            "bonne": 0,
            "explication": r"""1. **La définition** : $f^{-1}\big(\{3\}\big) = \{n \in \mathbb{N} \mid f(n) = 3\}$ est l'ensemble de **tous** les antécédents de $3$. Cette notation a un sens pour toute application, bijective ou non.
2. **Résoudre** : $\left\lfloor \dfrac{n}{2} \right\rfloor = 3 \iff 3 \le \dfrac{n}{2} \lt 4 \iff 6 \le n \lt 8$, soit $n = 6$ ou $n = 7$ (figure).
3. **Contrôle** : $f(6) = 3$ et $f(7) = \lfloor 3{,}5 \rfloor = 3$, tandis que $f(5) = 2$ et $f(8) = 4$.

::: resultat
$f^{-1}\big(\{3\}\big) = \{6, 7\}$.
:::

::: attention Erreur fréquente
« Inverser » $n \mapsto \dfrac{n}{2}$ et ne garder que $6 = 2 \times 3$ : on oublie l'antécédent impair $7$, dont le reste $1$ disparaît dans le quotient. Calculer $f\big(\{3\}\big) = \{1\}$ revient à confondre image réciproque et image directe.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Surjectivité",
            "partie": _V,
            "enonce": r"L'application $f$ est surjective.",
            "reponse": True,
            "explication": r"""1. **La définition** : $f$ est surjective si tout entier $p \in \mathbb{N}$ a **au moins** un antécédent par $f$.
2. **Exhiber un antécédent** : soit $p \in \mathbb{N}$. Alors $f(2p) = \left\lfloor \dfrac{2p}{2} \right\rfloor = p$, donc $2p$ est un antécédent de $p$ (figure, flèches vertes).
3. **Conclure** : tout entier naturel est atteint, $f(\mathbb{N}) = \mathbb{N}$. Chaque $p$ a même exactement deux antécédents, $2p$ et $2p + 1$.

::: resultat
Vrai : $f$ est surjective.
:::

::: attention Erreur fréquente
Confondre surjectivité et injectivité : $f$ n'est **pas** injective, car $f(2p) = f(2p + 1)$, mais cela n'empêche pas tout entier d'avoir un antécédent.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Cardinal d'une image réciproque",
            "partie": _V,
            "enonce": r"Combien d'éléments compte l'image réciproque $f^{-1}\big(\{0, 1, \dots, 9\}\big)$ ?",
            "nature": "nombre",
            "reponses": ["20"],
            "acceptees": ["20"],
            "refusees": ["10", "18", "19", "21"],
            "tolerance": 0,
            "placeholder": "nombre d'éléments",
            "explication": r"""1. **Traduire** : $n \in f^{-1}\big(\{0, 1, \dots, 9\}\big) \iff f(n) \le 9$, car $f(n)$ est toujours un entier positif ou nul.
2. **Résoudre** : $\left\lfloor \dfrac{n}{2} \right\rfloor \le 9 \iff \dfrac{n}{2} \lt 10 \iff n \lt 20$ ; l'image réciproque est $\{0, 1, \dots, 19\}$.
3. **Compter** : chacune des $10$ valeurs $p$ de $0$ à $9$ a exactement $2$ antécédents, $2p$ et $2p + 1$ : $10 \times 2 = 20$ éléments (figure).

::: resultat
$f^{-1}\big(\{0, 1, \dots, 9\}\big) = \{0, 1, \dots, 19\}$ compte $20$ éléments.
:::

::: attention Erreur fréquente
Répondre $10$ comme si chaque valeur avait un seul antécédent, ou s'arrêter à $18 = 2 \times 9$ en oubliant $19$ : $f(19) = \lfloor 9{,}5 \rfloor = 9$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Quantificateurs et négations",
            "partie": _I,
            "enonce": r"Associer chaque phrase à son écriture avec des quantificateurs.",
            "gauche": [
                r"$f$ est injective",
                r"$f$ est surjective",
                r"$f$ n'est pas injective",
                r"$f$ n'est pas surjective",
            ],
            "droite": [
                r"$\forall (n, m) \in \mathbb{N}^2,\ f(n) = f(m) \Rightarrow n = m$",
                r"$\forall p \in \mathbb{N},\ \exists n \in \mathbb{N},\ f(n) = p$",
                r"$\exists (n, m) \in \mathbb{N}^2,\ f(n) = f(m) \text{ et } n \ne m$",
                r"$\exists p \in \mathbb{N},\ \forall n \in \mathbb{N},\ f(n) \ne p$",
            ],
            "explication": r"""1. **Les définitions** : injective, « deux éléments de même image sont égaux » ; surjective, « toute valeur $p$ a un antécédent ».
2. **Nier** : on échange $\forall$ et $\exists$ sans toucher aux ensembles, et on nie la propriété ; la négation de l'implication « $f(n) = f(m) \Rightarrow n = m$ » est « $f(n) = f(m)$ et $n \ne m$ » (figure).
3. **Pour notre $f$** : l'écriture « $\exists (n, m)$, $f(n) = f(m)$ et $n \ne m$ » est vraie, avec $n = 6$ et $m = 7$ ; « $\exists p$, $\forall n$, $f(n) \ne p$ » est fausse (question 2).

::: resultat
Injective : $\forall (n, m)$, $f(n) = f(m) \Rightarrow n = m$ ; surjective : $\forall p$, $\exists n$, $f(n) = p$ ; non injective : $\exists (n, m)$, $f(n) = f(m)$ et $n \ne m$ ; non surjective : $\exists p$, $\forall n$, $f(n) \ne p$.
:::

::: attention Erreur fréquente
Écrire la négation d'une implication sous forme d'implication, « $f(n) = f(m) \Rightarrow n \ne m$ » : la négation de $P \Rightarrow Q$ est « $P$ et $\text{non}(Q)$ ».
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Classe d'équivalence",
            "partie": _VI,
            "enonce": r"La relation $\mathcal{R}$ est une relation d'équivalence sur $\mathbb{N}$. Quelle est la classe d'équivalence de $9$ ?",
            "choix": [r"$\{8, 9\}$", r"$\{9, 10\}$", r"$\{9\}$", r"$\{4, 9\}$"],
            "bonne": 0,
            "explication": r"""1. **La définition** : $\mathrm{cl}(9) = \{m \in \mathbb{N} \mid 9\,\mathcal{R}\,m\} = \{m \in \mathbb{N} \mid f(m) = f(9)\}$.
2. **Le calcul** : $f(9) = \lfloor 4{,}5 \rfloor = 4$, et $f(m) = 4 \iff 8 \le m \lt 10$ : $\mathrm{cl}(9) = \{8, 9\} = f^{-1}\big(\{4\}\big)$.
3. **La partition** : les classes sont les paires $\{2p, 2p + 1\}$ ; elles sont deux à deux disjointes et recouvrent $\mathbb{N}$ (figure).

::: resultat
$\mathrm{cl}(9) = \{8, 9\}$.
:::

::: attention Erreur fréquente
Grouper $9$ avec son successeur $10$ : $f(10) = 5 \ne 4$. Mettre l'image $4$ dans la classe est aussi faux : une classe réunit des éléments **de même image**, pas l'image elle-même.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Récurrence forte",
            "partie": _III,
            "enonce": r"On veut démontrer que, pour tout entier $n \ge 1$, $2^{g(n) - 1} \le n \lt 2^{g(n)}$. Remettre les étapes de la démonstration dans l'ordre.",
            "etapes": [
                r"Poser $P(n)$ : $2^{g(n) - 1} \le n \lt 2^{g(n)}$, pour $n \ge 1$",
                r"Initialisation : $g(1) = 1$ et $2^0 \le 1 \lt 2^1$",
                r"Fixer $n \ge 1$ et supposer $P(k)$ vraie pour tout $k$ compris entre $1$ et $n$",
                r"Poser $m = f(n + 1)$ : $1 \le m \le n$, donc $P(m)$ est vraie, et $g(n + 1) = 1 + g(m)$",
                r"Encadrer $n + 1$ par $2m$ et $2m + 1$, puis utiliser $P(m)$ : on obtient $P(n + 1)$",
            ],
            "explication": r"""1. **Pourquoi une récurrence forte** : $g(n + 1) = 1 + g(m)$ avec $m = f(n + 1) \approx \dfrac{n}{2}$ ; l'hérédité utilise $P(m)$, pas $P(n)$. On suppose donc $P(k)$ pour **tous** les rangs $k$ de $1$ à $n$ (figure).
2. **L'encadrement de $m$** : $n \ge 1$ donne $n + 1 \ge 2$, donc $m \ge 1$ ; et $m \le \dfrac{n + 1}{2} \le n$.
3. **Le calcul final** : $P(m)$ donne $2^{g(m) - 1} \le m \le 2^{g(m)} - 1$. Comme $2m \le n + 1 \le 2m + 1$ : $n + 1 \ge 2^{g(m)} = 2^{g(n + 1) - 1}$ et $n + 1 \le 2^{g(m) + 1} - 1 \lt 2^{g(n + 1)}$.

::: resultat
Ordre : poser $P(n)$, initialiser, supposer $P(1), \dots, P(n)$, poser $m = f(n + 1)$, encadrer $n + 1$ pour conclure.
:::

::: attention Erreur fréquente
Faire une récurrence simple en supposant seulement $P(n)$ : on ne sait alors rien de $P(m)$ pour $m \approx \dfrac{n}{2}$. Autre faute : écrire « supposons $P(n)$ vraie pour tout $n$ », qui suppose ce qu'il faut démontrer.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Exploiter l'encadrement",
            "partie": _III,
            "enonce": r"Quel est le plus petit entier $n \ge 1$ tel que $g(n) = 10$ ?",
            "nature": "nombre",
            "reponses": ["512"],
            "acceptees": ["512"],
            "refusees": ["1024", "1023", "511", "10"],
            "tolerance": 0,
            "placeholder": "n = …",
            "explication": r"""1. **Ce que dit l'encadrement** : pour $n \ge 1$, $g(n) = k \iff 2^{k - 1} \le n \lt 2^k$. Les intervalles d'entiers $[2^{k-1}\,;2^k[$ sont disjoints et recouvrent $\mathbb{N}^*$ ; chaque $n$ est dans un seul d'entre eux.
2. **Le plus petit** : $g(n) = 10 \iff 2^9 \le n \lt 2^{10}$, soit $512 \le n \le 1\,023$ ; le plus petit est $512$ (figure).
3. **Contrôle** : $512 \to 256 \to 128 \to 64 \to 32 \to 16 \to 8 \to 4 \to 2 \to 1 \to 0$ : $10$ applications de $f$ ; et $g(511) = 9$, car $2^8 \le 511 \lt 2^9$.

::: resultat
Le plus petit entier tel que $g(n) = 10$ est $n = 2^9 = 512$.
:::

::: attention Erreur fréquente
Répondre $2^{10} = 1\,024$ : on a alors $g(1\,024) = 11$. Le décalage vient de l'exposant $g(n) - 1$ dans la borne de gauche.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan des raisonnements",
            "partie": _II,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Pour prouver que $f$ n'est pas injective, un contre-exemple explicite suffit",
                r"On prouve la surjectivité de $f$ en exhibant un antécédent de chaque $p$, par exemple $2p$",
                r"$\mathcal{R}$ est une relation d'ordre sur $\mathbb{N}$",
                r"Les classes de $\mathcal{R}$ forment une partition de $\mathbb{N}$",
                r"Une récurrence simple, qui suppose seulement $P(n)$, suffisait à la question 6",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Contre-exemple, exhibition** : « $f$ n'est pas injective » est un énoncé existentiel, $f(6) = f(7)$ avec $6 \ne 7$ le prouve (vrai) ; « $f$ est surjective » demande un antécédent pour chaque $p$, et $2p$ convient (vrai).
2. **La relation** : $\mathcal{R}$ est réflexive, symétrique et transitive, c'est une relation d'**équivalence** ; elle n'est pas antisymétrique ($6\,\mathcal{R}\,7$ et $7\,\mathcal{R}\,6$ avec $6 \ne 7$), donc ce n'est pas un ordre (faux). Ses classes $\{2p, 2p + 1\}$ forment une partition de $\mathbb{N}$ (vrai ; figure).
3. **La récurrence** : l'hérédité de la question 6 utilise $P(m)$ avec $m \approx \dfrac{n}{2}$, il faut une récurrence **forte** (faux).

::: resultat
Justes : un contre-exemple explicite suffit pour prouver que $f$ n'est pas injective ; un antécédent de chaque $p$, par exemple $2p$, prouve la surjectivité ; les classes de $\mathcal{R}$ forment une partition de $\mathbb{N}$.
:::

::: attention Erreur fréquente
Prendre $\mathcal{R}$ pour un ordre parce qu'elle est réflexive et transitive : une relation d'ordre doit être antisymétrique, une relation d'équivalence symétrique.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
