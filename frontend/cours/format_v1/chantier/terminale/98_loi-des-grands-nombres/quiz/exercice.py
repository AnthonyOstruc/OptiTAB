# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Concentration, loi des grands nombres » (notion 98) : paquets de café.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Masse X d'un paquet : espérance 250 g, écart type 4 g (autre contexte que les pièces mécaniques du cours).
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la masse des paquets de café",
    "intro": "Une épreuve type bac en 8 questions : Bienaymé-Tchebychev, intervalle non centré, moyenne d'un échantillon et taille suffisante.",
    "duree": 25,
    "parties": [
        "Inégalité de Bienaymé-Tchebychev",
        "Échantillon et variable moyenne",
        "Inégalité de concentration",
        "Taille d'échantillon et méthodes du bac",
    ],
    "contexte": r"""Une machine remplit des paquets de café. La masse $X$ d'un paquet, en grammes, a pour espérance $\mu = 250$ et pour écart type $\sigma = 4$.

Pour contrôler la machine, on pèse $n$ paquets pris au hasard ; leurs masses forment un échantillon de la loi de $X$, de moyenne $M_n$.""",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Variance",
            "partie": "Inégalité de Bienaymé-Tchebychev",
            "enonce": r"Donner la variance $V(X)$.",
            "nature": "nombre",
            "reponses": ["16"],
            "placeholder": "un nombre",
            "acceptees": ["16", "4^2"],
            "refusees": ["4", "2", "8", "250"],
            "explication": r"""$V(X) = \sigma^{2} = 4^{2}$.

::: resultat
$V(X) = 16$
:::

::: attention Erreur fréquente
Utiliser l'écart type dans les inégalités : elles s'écrivent avec la **variance**.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Majorer un écart",
            "partie": "Inégalité de Bienaymé-Tchebychev",
            "enonce": r"L'inégalité de Bienaymé-Tchebychev donne $P\big(|X - 250| \ge 10\big) \le$ :",
            "choix": [r"$0{,}16$", r"$0{,}4$", r"$0{,}016$", r"$0{,}84$"],
            "bonne": 0,
            "explication": r"""$$P\big(|X - 250| \ge 10\big) \le \frac{16}{10^{2}} = 0{,}16$$

::: resultat
Au plus $16\,\%$ des paquets s'écartent de $10$ g ou plus de la masse visée.
:::

::: attention Erreur fréquente
Calculer $\frac{\sigma}{\delta} = 0{,}4$ : la formule est $\frac{V}{\delta^{2}}$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Minorer un encadrement",
            "partie": "Inégalité de Bienaymé-Tchebychev",
            "enonce": r"$P(240 \lt X \lt 260) \ge 0{,}84$.",
            "reponse": True,
            "explication": r"""$240 \lt X \lt 260 \iff |X - 250| \lt 10$, l'événement contraire de la question précédente :

$$P\big(|X - 250| \lt 10\big) \ge 1 - 0{,}16$$

::: resultat
Vrai : au moins $84\,\%$ des paquets pèsent entre $240$ g et $260$ g.
:::""",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Paquets trop légers",
            "partie": "Taille d'échantillon et méthodes du bac",
            "enonce": r"Un paquet de moins de $238$ g est refusé. L'inégalité de Bienaymé-Tchebychev permet d'écrire $P(X \le 238) \le$ :",
            "choix": [r"$\dfrac{1}{9}$", r"$\dfrac{1}{18}$", r"$\dfrac{4}{3}$", r"$\dfrac{1}{3}$"],
            "bonne": 0,
            "explication": r"""$X \le 238$ implique $|X - 250| \ge 12$ : l'événement est inclus dans $\{|X - 250| \ge 12\}$.

$$P(X \le 238) \le \frac{16}{12^{2}} = \frac{16}{144}$$

::: resultat
$P(X \le 238) \le \dfrac{1}{9} \approx 0{,}11$.
:::

::: attention Erreur fréquente
Diviser par $2$ pour « un seul côté » ($\frac{1}{18}$) : la loi n'est pas supposée symétrique.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Écart type de la moyenne",
            "partie": "Échantillon et variable moyenne",
            "enonce": r"On pèse $64$ paquets. Calculer l'écart type de la masse moyenne $M_{64}$, en grammes.",
            "nature": "nombre",
            "reponses": ["0.5"],
            "placeholder": "un nombre",
            "acceptees": ["0,5", "0.5", "4/8", "1/2"],
            "refusees": ["0,25", "4", "0,0625", "2"],
            "explication": r"""$\sigma(M_n) = \dfrac{\sigma}{\sqrt{n}} = \dfrac{4}{\sqrt{64}} = \dfrac{4}{8}$.

::: resultat
$\sigma(M_{64}) = 0{,}5$ g : la moyenne de $64$ paquets est $8$ fois moins dispersée qu'un paquet seul.
:::

::: attention Erreur fréquente
Répondre $0{,}25$ : c'est la variance $\frac{16}{64}$, l'écart type en est la racine.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Taille suffisante",
            "partie": "Taille d'échantillon et méthodes du bac",
            "enonce": r"Quelle taille $n$ suffit pour que $P\big(|M_n - 250| \ge 1\big) \le 0{,}05$ ?",
            "nature": "nombre",
            "reponses": ["320"],
            "placeholder": "un entier",
            "acceptees": ["320"],
            "refusees": ["16", "80", "400", "160"],
            "explication": r"""Il suffit que $\dfrac{16}{n \times 1^{2}} \le 0{,}05$, c'est-à-dire $n \ge \dfrac{16}{0{,}05} = 320$.

::: resultat
Un échantillon de $320$ paquets suffit.
:::

::: attention Erreur fréquente
Prendre l'écart type $4$ au lieu de la variance $16$ (on trouverait $80$).
:::""",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Rédiger",
            "partie": "Inégalité de concentration",
            "enonce": r"Remettre dans l'ordre la justification de la taille $n = 320$.",
            "etapes": [
                r"D'après l'inégalité de concentration, $P\big(|M_n - 250| \ge 1\big) \le \dfrac{16}{n \times 1^{2}}$.",
                r"Il suffit donc que $\dfrac{16}{n} \le 0{,}05$.",
                r"C'est-à-dire $n \ge \dfrac{16}{0{,}05} = 320$.",
                r"Un échantillon de $320$ paquets suffit ; une taille plus petite peut convenir, mais l'inégalité ne le garantit pas.",
            ],
            "explication": r"""Rédaction type : on écrit l'inégalité de concentration, on impose que le majorant soit au plus égal au risque, on résout, puis on conclut par « suffit » (condition suffisante).

::: resultat
Inégalité → condition sur le majorant → résolution → conclusion.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Interpréter",
            "partie": "Inégalité de concentration",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Avec $320$ paquets, la masse moyenne est comprise entre $249$ g et $251$ g avec une probabilité d'au moins $0{,}95$.",
                r"Avec $320$ paquets, chaque paquet pèse entre $249$ g et $251$ g.",
                r"Pour une précision de $0{,}5$ g avec le même risque, il faut $4$ fois plus de paquets.",
                r"La loi des grands nombres garantit qu'avec beaucoup de paquets, la moyenne vaut exactement $250$ g.",
            ],
            "bonnes": [0, 2],
            "explication": r"""- C'est l'événement contraire de $|M_{320} - 250| \ge 1$.
- La garantie porte sur la **moyenne**, pas sur chaque paquet (un paquet seul a un écart type de $4$ g).
- $n \ge \frac{16}{0{,}05 \times 0{,}25} = 1\,280 = 4 \times 320$.
- La moyenne se rapproche de $250$ avec une probabilité proche de $1$, sans être exactement égale.

::: resultat
Vraies : l'encadrement de la moyenne avec une probabilité d'au moins $0{,}95$, et le facteur $4$ pour une précision deux fois plus fine.
:::

::: attention Erreur fréquente
Transférer à chaque paquet une propriété de la **moyenne** : c'est la moyenne qui se concentre.
:::""",
        },
    ],
}
