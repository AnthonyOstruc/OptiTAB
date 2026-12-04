# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Échantillonnage » (notion 176).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Les graines du semencier : p = 0,85 annoncé ; lot 1 : 261 graines germées sur 324 (f ≈ 0,806, 1/√n = 1/18,
compatible) ; lot 2 : 2 952 sur 3 600 (f = 0,82, 1/√n = 1/60, on peut douter) ; estimation [0,803 ; 0,837] ;
taille pour une précision 0,015 : 4 445 ; simulation Python (1 000 lots, 0,994) ; bilan. Vérifications : verif_quiz.py.
"""

PARTIES = [
    "Échantillon et fréquence",
    "Loi des grands nombres",
    "Écart entre fréquence et probabilité",
    "Estimer une proportion inconnue",
    "Simuler en Python",
    "Choisir la taille d’un échantillon",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les graines du semencier",
    "intro": "Une épreuve en 8 questions : fréquence, loi des grands nombres, écart entre fréquence et probabilité, juger une annonce, estimer une proportion, simuler en Python, choisir la taille d'un échantillon, bilan.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V, _VI, _VII],
    "contexte": r"""Un semencier annonce que $85\,\%$ de ses graines de tomate germent. Pour le vérifier, une association de jardiniers sème deux lots de graines prises au hasard (figure) : un premier lot de $324$ graines, dont $261$ germent, puis un second lot de $3\,600$ graines, dont $2\,952$ germent. On note $p = 0{,}85$ la proportion annoncée et $f$ la fréquence de germination observée dans un lot. Les résultats sont arrondis au millième.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La fréquence d'un échantillon",
            "partie": _I,
            "enonce": r"Quelle est la fréquence de germination $f$ du premier lot ?",
            "choix": [r"$0{,}806$", r"$0{,}194$", r"$0{,}85$", r"$1{,}241$"],
            "bonne": 0,
            "explication": r"""1. **L'échantillon** : le premier lot compte $n = 324$ graines, dont $k = 261$ germent (figure).
2. **La formule** : $f = \dfrac{k}{n}$, le nombre de succès divisé par la taille de l'échantillon.
3. **Le calcul** : $f = \dfrac{261}{324} \approx 0{,}806$.

::: resultat
$f = \dfrac{261}{324} \approx 0{,}806$.
:::

::: attention Erreur fréquente
Diviser par le nombre de graines qui n'ont pas germé, ou répondre $0{,}85$ : $0{,}85$ est la proportion **annoncée**, pas la fréquence **observée**.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La loi des grands nombres",
            "partie": _II,
            "enonce": r"Si l'on semait un très grand nombre de ces graines, la fréquence de germination observée se rapprocherait de la proportion réelle de graines qui germent.",
            "reponse": True,
            "explication": r"""1. **La loi des grands nombres** : quand la taille $n$ de l'échantillon devient grande, la fréquence se rapproche de la probabilité.
2. **L'écart typique** : il est de l'ordre de $\dfrac{1}{\sqrt{n}}$ : $\approx 0{,}056$ pour $324$ graines, $\approx 0{,}017$ pour $3\,600$ et $0{,}005$ pour $40\,000$ (figure).
3. **Conclusion** : plus le lot est grand, plus la fréquence observée est proche de la proportion réelle.

::: resultat
Vrai : c'est la loi des grands nombres.
:::

::: attention Erreur fréquente
Croire que la fréquence devient **égale** à la proportion réelle : elle s'en rapproche et fluctue de moins en moins, sans l'atteindre forcément.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Juger le premier lot",
            "partie": _III,
            "enonce": r"Pour le premier lot ($n = 324$), associer chaque grandeur à sa valeur.",
            "gauche": [r"$\dfrac{1}{\sqrt{n}}$", r"$|f - p|$", r"Intervalle $\left[p - \dfrac{1}{\sqrt{n}}\,;\,p + \dfrac{1}{\sqrt{n}}\right]$", r"Conclusion"],
            "droite": [r"$\approx 0{,}056$", r"$\approx 0{,}044$", r"$[0{,}794\,;0{,}906]$", r"Compatible avec l'annonce"],
            "explication": r"""1. **L'écart du cours** : $\sqrt{324} = 18$, donc $\dfrac{1}{\sqrt{324}} = \dfrac{1}{18} \approx 0{,}056$.
2. **L'écart observé** : $|f - p| = \left|\dfrac{261}{324} - 0{,}85\right| \approx 0{,}044$ ; l'intervalle autour de $p$ va de $0{,}85 - \dfrac{1}{18} \approx 0{,}794$ à $0{,}85 + \dfrac{1}{18} \approx 0{,}906$ (figure).
3. **Conclusion** : $0{,}044 \le 0{,}056$, la fréquence $0{,}806$ est dans l'intervalle : le premier lot est compatible avec l'annonce.

::: resultat
$\dfrac{1}{\sqrt{n}} \approx 0{,}056$ ; $|f - p| \approx 0{,}044$ ; intervalle $[0{,}794\,;0{,}906]$ ; compatible avec l'annonce.
:::

::: attention Erreur fréquente
Oublier la racine carrée : $\dfrac{1}{324} \approx 0{,}003$ donnerait un intervalle beaucoup trop étroit et une conclusion fausse.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Juger le second lot",
            "partie": _III,
            "enonce": r"Que peut-on conclure du second lot ?",
            "choix": [
                r"L'écart $0{,}03$ dépasse $\dfrac{1}{\sqrt{3\,600}} \approx 0{,}017$ : on peut douter de l'annonce, avec un risque d'erreur d'environ $5\,\%$",
                r"L'écart $0{,}03$ est inférieur à $0{,}05$ : le résultat est compatible avec l'annonce",
                r"Il est prouvé que l'annonce du semencier est fausse",
                r"On ne peut rien conclure, car le premier lot était compatible avec l'annonce",
            ],
            "bonne": 0,
            "explication": r"""1. **La fréquence** : $f = \dfrac{2\,952}{3\,600} = 0{,}82$, donc $|f - p| = |0{,}82 - 0{,}85| = 0{,}03$.
2. **L'écart du cours** : $\sqrt{3\,600} = 60$, donc $\dfrac{1}{\sqrt{3\,600}} = \dfrac{1}{60} \approx 0{,}017$ ; l'intervalle autour de $p$ est environ $[0{,}833\,;0{,}867]$ (figure).
3. **Conclusion** : $0{,}03 \gt 0{,}017$, la fréquence $0{,}82$ est hors de l'intervalle : on peut douter de l'annonce, sans certitude (risque d'erreur d'environ $5\,\%$).

::: resultat
On peut douter de l'annonce du semencier, avec un risque d'erreur d'environ $5\,\%$.
:::

::: attention Erreur fréquente
Garder l'écart d'un autre échantillon : l'écart $\dfrac{1}{\sqrt{n}}$ dépend de la taille du lot ; ici $n = 3\,600$, pas $324$ ni $400$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Estimer la proportion",
            "partie": _IV,
            "enonce": r"À partir du second lot, on estime la proportion inconnue de graines qui germent. Remettre les étapes dans l'ordre.",
            "etapes": [
                r"$f = \dfrac{2\,952}{3\,600} = 0{,}82$",
                r"$\dfrac{1}{\sqrt{3\,600}} = \dfrac{1}{60} \approx 0{,}0167$",
                r"Bornes : $0{,}82 - \dfrac{1}{60} \approx 0{,}8033$ et $0{,}82 + \dfrac{1}{60} \approx 0{,}8367$",
                r"Intervalle d'estimation : $[0{,}803\,;0{,}837]$",
                r"$0{,}85$ n'appartient pas à l'intervalle : l'annonce est peu plausible",
            ],
            "explication": r"""1. **La fréquence et l'écart** : $f = 0{,}82$ et $\dfrac{1}{\sqrt{3\,600}} = \dfrac{1}{60} \approx 0{,}0167$.
2. **L'intervalle, centré sur $f$** : de $0{,}82 - \dfrac{1}{60} \approx 0{,}8033$ à $0{,}82 + \dfrac{1}{60} \approx 0{,}8367$ ; on arrondit la borne de gauche par défaut et celle de droite par excès : $[0{,}803\,;0{,}837]$ (figure).
3. **Conclusion** : dans au moins $95\,\%$ des cas environ, la proportion réelle est dans cet intervalle ; $0{,}85$ n'y est pas, l'annonce est peu plausible.

::: resultat
Intervalle d'estimation : $[0{,}803\,;0{,}837]$ ; l'annonce de $85\,\%$ est peu plausible.
:::

::: attention Erreur fréquente
Centrer l'intervalle d'estimation sur $p = 0{,}85$ : pour **estimer** une proportion inconnue, on le centre sur la fréquence observée $f$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Choisir la taille d'un lot",
            "partie": _VI,
            "enonce": r"Le semencier veut estimer la proportion de graines qui germent à $0{,}015$ près, c'est-à-dire avec $\dfrac{1}{\sqrt{n}} \le 0{,}015$. Combien de graines doit-il semer au minimum ?",
            "nature": "nombre",
            "reponses": ["4445"],
            "acceptees": ["4445", "4 445"],
            "refusees": ["4444", "67", "66", "225"],
            "tolerance": 0,
            "placeholder": "nombre de graines",
            "explication": r"""1. **L'inéquation** : $\dfrac{1}{\sqrt{n}} \le 0{,}015$ équivaut à $\sqrt{n} \ge \dfrac{1}{0{,}015}$, puis à $n \ge \dfrac{1}{0{,}015^2}$.
2. **Le calcul** : $\dfrac{1}{0{,}000\,225} \approx 4\,444{,}4$ ; $n$ est un entier, on prend l'entier suivant.
3. **Contrôle** : $\dfrac{1}{\sqrt{4\,444}} \approx 0{,}015\,001 \gt 0{,}015$ mais $\dfrac{1}{\sqrt{4\,445}} \approx 0{,}014\,999 \le 0{,}015$ (figure).

::: resultat
Il faut semer au moins $4\,445$ graines.
:::

::: attention Erreur fréquente
Oublier le carré ($\dfrac{1}{0{,}015} \approx 67$) ou arrondir $4\,444{,}4$ à l'entier inférieur : $4\,444$ graines ne suffisent pas.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Lire une simulation",
            "partie": _V,
            "enonce": r"""On simule des lots de $324$ graines sous l'hypothèse $p = 0{,}85$.

```python
from random import random

def lot(n):
    g = 0
    for i in range(n):
        if random() < 0.85:
            g = g + 1
    return g / n

def proportion(N):
    c = 0
    for j in range(N):
        f = lot(324)
        if abs(f - 0.85) <= 1/18:
            c = c + 1
    return c / N
```

Un appel `proportion(1000)` a renvoyé `0.994`. Que signifie ce résultat ?""",
            "choix": [
                r"Sur $1\,000$ lots simulés de $324$ graines, $994$ ont une fréquence à au plus $\dfrac{1}{18}$ de $0{,}85$",
                r"La probabilité qu'une graine germe vaut $0{,}994$",
                r"$994$ graines ont germé sur $1\,000$",
                r"Le modèle est faux, car $0{,}994 \ne 0{,}95$",
            ],
            "bonne": 0,
            "explication": r"""1. **La fonction `lot`** : `random() < 0.85` est vrai avec la probabilité $0{,}85$ ; `g` compte les graines qui germent et `lot(324)` renvoie la fréquence d'un lot de $324$ graines.
2. **La fonction `proportion`** : la boucle simule `N` lots ; `c` compte ceux pour lesquels $|f - 0{,}85| \le \dfrac{1}{18}$, et la fonction renvoie la proportion `c / N` (figure).
3. **Interprétation** : $0{,}994 \times 1\,000 = 994$ lots sur $1\,000$ sont dans l'intervalle : c'est bien « au moins $95\,\%$ », comme le dit le cours (ici nettement plus, car $0{,}85$ est assez loin de $0{,}5$) ; ce n'est pas une probabilité de germination.

::: resultat
Sur $1\,000$ lots simulés, $994$ ont une fréquence à au plus $\dfrac{1}{18}$ de $0{,}85$.
:::

::: attention Erreur fréquente
Confondre les deux boucles : `proportion` compte des **lots** (des échantillons), pas des graines.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur les deux lots",
            "partie": _VII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Le premier lot est compatible avec l'annonce, mais cela ne prouve pas que $85\,\%$ des graines germent",
                r"Le second lot prouve avec certitude que l'annonce est fausse",
                r"Le second lot, plus grand, donne une estimation plus précise que le premier",
                r"Pour estimer la proportion inconnue, on centre l'intervalle sur $p = 0{,}85$",
                r"Avec le premier lot, l'intervalle d'estimation aurait une amplitude d'environ $0{,}111$",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Compatible n'est pas prouvé** : le premier lot ne contredit pas l'annonce, sans la démontrer : vrai ; le second permet seulement de douter, avec un risque d'erreur : faux.
2. **Précision** : l'amplitude de l'intervalle d'estimation vaut $\dfrac{2}{\sqrt{n}}$ : $\dfrac{2}{18} \approx 0{,}111$ pour $324$ graines (vrai), $\dfrac{2}{60} \approx 0{,}033$ pour $3\,600$ : le second lot est plus précis (vrai, figure).
3. **Centre de l'intervalle** : pour estimer une proportion inconnue, on centre l'intervalle sur la fréquence observée $f$, pas sur $p$ : faux.

::: resultat
Vraies : le premier lot est compatible sans rien prouver ; le second est plus précis ; l'amplitude vaut environ $0{,}111$ avec $324$ graines.
:::

::: attention Erreur fréquente
Présenter une conclusion comme certaine : un échantillon permet de juger un modèle ou d'estimer une proportion, toujours avec un risque d'erreur.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
