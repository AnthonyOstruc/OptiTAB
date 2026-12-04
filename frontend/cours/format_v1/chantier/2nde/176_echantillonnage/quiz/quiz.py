# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Échantillonnage » (mathématiques Seconde, notion 176).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (barres d'échantillon, lancers indépendants, tableaux de fréquences, schéma
population → échantillon, droites graduées avec intervalles de fluctuation et d'estimation, segment [0 ; 1[ de
random(), tableaux de tailles, tableaux de verdicts). Vérifications : verif_quiz.py. Parties = sections I à VII du
cours (cours_216.txt) ; 7 parties → quiz _P[0:2], _P[2:4], _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : 24 nageurs sur 75
adhérents, six « pile » de suite, le gobelet (30, 300, 3 000, 12 000 lancers), les bouchons (4 % ; 250 ; 13), 64
lancers, 96 cyclistes sur 256, l'enseigne (30 % ; 625 clients ; 160), 448 pièces défectueuses sur 6 400, la
fonction essai, l'écart divisé par 3, la précision 0,035, les situations à 64 et 6 400 ; épreuve : les graines.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_176", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 176,
    "titre": "Échantillonnage",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : fréquence, loi des grands nombres
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Calculer une fréquence",
        "partie": _P[0],
        "enonce": r"Dans un club de sport, on interroge $75$ adhérents choisis au hasard : $24$ d'entre eux pratiquent la natation. Quelle est la fréquence des nageurs dans cet échantillon ?",
        "choix": [r"$0{,}32$", r"$0{,}47$", r"$0{,}24$", r"$3{,}125$"],
        "bonne": 0,
        "explication": r"""1. **L'échantillon** : sa taille est $n = 75$ et le nombre de succès (« pratique la natation ») est $k = 24$.
2. **La formule** : $f = \dfrac{k}{n}$, le nombre de succès divisé par le nombre **total** d'observations.
3. **Le calcul** : $f = \dfrac{24}{75} = 0{,}32$, soit $32\,\%$ (figure).

::: resultat
$f = \dfrac{24}{75} = 0{,}32$.
:::

::: attention Erreur fréquente
Diviser par le nombre d'échecs ($\dfrac{24}{51} \approx 0{,}47$) ou inverser la fraction ($\dfrac{75}{24} = 3{,}125$) : une fréquence est toujours comprise entre $0$ et $1$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des lancers indépendants",
        "partie": _P[1],
        "enonce": r"Une pièce équilibrée vient de tomber six fois de suite sur « pile ». Au septième lancer, « face » a plus de chances de sortir que « pile ».",
        "reponse": False,
        "explication": r"""1. **Indépendance** : la pièce n'a pas de mémoire ; chaque lancer se fait dans les mêmes conditions que les précédents.
2. **Le septième lancer** : « pile » et « face » ont toujours chacun la probabilité $0{,}5$ (figure).
3. **La loi des grands nombres** décrit ce qui se passe quand le nombre de lancers devient grand ; elle ne « compense » pas les résultats passés.

::: resultat
Faux : au septième lancer, $P(\text{face}) = P(\text{pile}) = 0{,}5$.
:::

::: attention Erreur fréquente
Croire que la loi des grands nombres « rattrape » les écarts : les résultats déjà obtenus ne changent pas les probabilités du lancer suivant.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Estimer une probabilité inconnue",
        "partie": _P[1],
        "enonce": r"On lance un gobelet en plastique et l'on note s'il retombe sur le côté. Le tableau (figure) donne le nombre $k$ de « côté » obtenus au fil de $n$ lancers. Quelle estimation de la probabilité de retomber sur le côté est la plus fiable ? Arrondir au centième.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["0,69"],
        "acceptees": ["0,69", "8280/12000"],
        "refusees": ["0,63", "0,71", "0,7", "0,68", "0,5"],
        "tolerance": 0,
        "placeholder": "probabilité estimée",
        "explication": r"""1. **Les fréquences** : $\dfrac{19}{30} \approx 0{,}63$ ; $\dfrac{213}{300} = 0{,}71$ ; $\dfrac{2\,103}{3\,000} \approx 0{,}70$ ; $\dfrac{8\,280}{12\,000} = 0{,}69$ (figure).
2. **La loi des grands nombres** : plus $n$ est grand, plus la fréquence est proche de la probabilité ; on retient donc la fréquence du plus grand nombre de lancers.
3. **L'estimation** : $p \approx 0{,}69$.

::: resultat
La probabilité de retomber sur le côté est estimée à $0{,}69$.
:::

::: attention Erreur fréquente
Faire la moyenne des fréquences ($\approx 0{,}68$) : les petits échantillons, qui fluctuent beaucoup, pèseraient autant que le grand.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Fréquence observée et probabilité",
        "partie": _P[0],
        "enonce": r"Un fabricant annonce que $4\,\%$ de ses bouchons sont défectueux. On contrôle $250$ bouchons pris au hasard : $13$ sont défectueux. Associer chaque grandeur à sa valeur.",
        "gauche": [r"Taille $n$ de l'échantillon", r"Nombre $k$ de succès", r"Fréquence observée $f$", r"Probabilité $p$ du modèle"],
        "droite": [r"$250$", r"$13$", r"$0{,}052$", r"$0{,}04$"],
        "explication": r"""1. **L'échantillon** : $n = 250$ bouchons contrôlés ; le succès est « défectueux », obtenu $k = 13$ fois.
2. **La fréquence observée** : $f = \dfrac{13}{250} = 0{,}052$ ; elle changerait avec un autre échantillon (figure).
3. **La probabilité du modèle** : c'est la proportion annoncée par le fabricant, $p = 4\,\% = 0{,}04$ ; elle est fixe.

::: resultat
$n = 250$ ; $k = 13$ ; $f = 0{,}052$ ; $p = 0{,}04$.
:::

::: attention Erreur fréquente
Confondre $f$ et $p$ : la fréquence est **observée** sur l'échantillon, la probabilité est **théorique** (ici, annoncée).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fluctuation et loi des grands nombres",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Quand la taille de l'échantillon augmente, la fréquence se rapproche de la probabilité",
            r"Sur $10\,000$ lancers d'une pièce équilibrée, on obtient exactement $5\,000$ « pile »",
            r"Deux échantillons de même taille peuvent donner des fréquences différentes",
            r"Après une série de « face », la loi des grands nombres rend « pile » plus probable",
            r"Pour estimer la probabilité qu'un dé truqué donne $6$, on peut le lancer un grand nombre de fois",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Loi des grands nombres** : la fréquence se rapproche de la probabilité quand $n$ grandit : vrai ; mais elle n'est pas forcément égale à $0{,}5$, donc pas exactement $5\,000$ « pile » : faux (figure).
2. **Fluctuation** : deux échantillons de même taille donnent en général des fréquences différentes : vrai ; les lancers étant indépendants, une série de « face » ne rend pas « pile » plus probable : faux.
3. **Estimer** : quand la probabilité est inconnue, la fréquence observée sur un grand nombre de lancers en donne une estimation : vrai.

::: resultat
Vraies : la fréquence se rapproche de la probabilité ; deux échantillons peuvent différer ; on estime une probabilité inconnue par une fréquence sur un grand nombre d'essais.
:::

::: attention Erreur fréquente
Lire « se rapproche » comme « devient égale » : même sur $10\,000$ lancers, la fréquence fluctue un peu autour de la probabilité.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : écart 1/√n, juger, estimer
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'écart entre fréquence et probabilité",
        "partie": _P[2],
        "enonce": r"On lance $64$ fois une pièce équilibrée. Dans au moins $95\,\%$ des cas environ, entre quelles valeurs se trouve la fréquence de « pile » ?",
        "choix": [r"$[0{,}375\,;0{,}625]$", r"$[0{,}484\,;0{,}516]$", r"$[0{,}42\,;0{,}58]$", r"$[0{,}5\,;0{,}625]$"],
        "bonne": 0,
        "explication": r"""1. **Le modèle** : la pièce est équilibrée, donc $p = 0{,}5$ ; la taille de l'échantillon est $n = 64$.
2. **L'écart** : $\sqrt{64} = 8$, donc $\dfrac{1}{\sqrt{64}} = \dfrac{1}{8} = 0{,}125$.
3. **L'intervalle** : de $0{,}5 - 0{,}125 = 0{,}375$ à $0{,}5 + 0{,}125 = 0{,}625$ (figure).

::: resultat
Dans au moins $95\,\%$ des cas environ, la fréquence est dans $[0{,}375\,;0{,}625]$.
:::

::: attention Erreur fréquente
Utiliser $\dfrac{1}{n} = \dfrac{1}{64} \approx 0{,}016$ au lieu de $\dfrac{1}{\sqrt{n}}$, ou ne prendre l'écart que d'un côté de $p$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un intervalle d'estimation",
        "partie": _P[3],
        "enonce": r"Sur $256$ habitants d'une ville interrogés au hasard, $96$ vont au travail à vélo. L'intervalle d'estimation de la proportion $p$ de cyclistes dans la ville est $[0{,}3125\,;0{,}4375]$.",
        "reponse": True,
        "explication": r"""1. **La fréquence** : $f = \dfrac{96}{256} = 0{,}375$.
2. **L'écart** : $\sqrt{256} = 16$, donc $\dfrac{1}{\sqrt{256}} = \dfrac{1}{16} = 0{,}0625$.
3. **L'intervalle, centré sur $f$** : de $0{,}375 - 0{,}0625 = 0{,}3125$ à $0{,}375 + 0{,}0625 = 0{,}4375$ (figure).

::: resultat
Vrai : l'intervalle d'estimation est $[0{,}3125\,;0{,}4375]$.
:::

::: attention Erreur fréquente
Centrer l'intervalle sur $0{,}5$ : la proportion $p$ est inconnue, on centre l'intervalle d'estimation sur la fréquence observée.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'intervalle autour de p",
        "partie": _P[2],
        "enonce": r"Une enseigne annonce que $30\,\%$ de ses clients ont sa carte de fidélité. On interroge $625$ clients choisis au hasard. Dans au moins $95\,\%$ des cas environ, la fréquence des clients qui ont la carte est dans l'intervalle $\left[p - \dfrac{1}{\sqrt{n}}\,;\,p + \dfrac{1}{\sqrt{n}}\right]$. Donner la borne inférieure de cet intervalle.",
        "nature": "nombre",
        "reponses": ["0,26"],
        "acceptees": ["0,26", "0,3-0,04", "0,3-1/25"],
        "refusees": ["0,34", "0,2984", "0,3", "0,22", "0,25"],
        "tolerance": 0,
        "placeholder": "borne inférieure",
        "explication": r"""1. **Les données** : $p = 0{,}3$ (annoncé) et $n = 625$.
2. **L'écart** : $\sqrt{625} = 25$, donc $\dfrac{1}{\sqrt{625}} = \dfrac{1}{25} = 0{,}04$.
3. **Les bornes** : $0{,}3 - 0{,}04 = 0{,}26$ et $0{,}3 + 0{,}04 = 0{,}34$ (figure).

::: resultat
La borne inférieure est $0{,}26$ ; l'intervalle est $[0{,}26\,;0{,}34]$.
:::

::: attention Erreur fréquente
Retrancher $\dfrac{1}{625} = 0{,}0016$ (borne $0{,}2984$) : l'écart est $\dfrac{1}{\sqrt{n}}$, avec la racine carrée.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Construire un intervalle d'estimation",
        "partie": _P[3],
        "enonce": r"Sur $6\,400$ pièces prélevées au hasard dans une production, $448$ sont défectueuses. Remettre dans l'ordre les étapes de l'estimation de la proportion $p$ de pièces défectueuses.",
        "etapes": [
            r"$f = \dfrac{448}{6\,400} = 0{,}07$",
            r"$\dfrac{1}{\sqrt{6\,400}} = \dfrac{1}{80} = 0{,}0125$",
            r"$0{,}07 - 0{,}0125 = 0{,}0575$ et $0{,}07 + 0{,}0125 = 0{,}0825$",
            r"Intervalle d'estimation : $[0{,}0575\,;0{,}0825]$",
            r"Dans au moins $95\,\%$ des cas environ, $p$ est entre $5{,}75\,\%$ et $8{,}25\,\%$",
        ],
        "explication": r"""1. **La fréquence observée** : $f = \dfrac{448}{6\,400} = 0{,}07$.
2. **L'écart et les bornes** : $\sqrt{6\,400} = 80$, donc l'écart vaut $\dfrac{1}{80} = 0{,}0125$ ; bornes $0{,}0575$ et $0{,}0825$ (figure).
3. **Conclure** : dans au moins $95\,\%$ des cas environ, la proportion de pièces défectueuses est entre $5{,}75\,\%$ et $8{,}25\,\%$.

::: resultat
Intervalle d'estimation : $[0{,}0575\,;0{,}0825]$.
:::

::: attention Erreur fréquente
Conclure « $p = 0{,}07$ » : la fréquence observée n'est qu'une estimation ; on donne un intervalle, avec son niveau de confiance.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Juger une annonce",
        "partie": _P[2],
        "enonce": r"Dans la situation de l'enseigne ($p = 0{,}3$ annoncé, $625$ clients interrogés), $160$ clients ont la carte de fidélité. Cocher les affirmations vraies.",
        "choix": [
            r"La fréquence observée est $0{,}256$",
            r"L'écart $|f - p|$ est inférieur à $\dfrac{1}{\sqrt{625}}$",
            r"On peut douter de l'annonce de l'enseigne, avec un risque d'erreur d'environ $5\,\%$",
            r"Il est prouvé que l'enseigne a menti",
            r"Avec $6\,400$ clients interrogés et la même fréquence, l'écart dépasserait encore plus nettement $\dfrac{1}{\sqrt{n}}$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La fréquence et l'écart** : $f = \dfrac{160}{625} = 0{,}256$ (vrai) et $|f - p| = 0{,}044 \gt 0{,}04$ : l'écart n'est pas inférieur (faux).
2. **Conclusion** : $0{,}256$ est hors de $[0{,}26\,;0{,}34]$ ; on peut douter de l'annonce (vrai), sans certitude : rien n'est prouvé (faux, figure).
3. **Un échantillon plus grand** : avec $n = 6\,400$, l'écart du cours tombe à $\dfrac{1}{80} = 0{,}0125$, bien moins que $0{,}044$ : le doute serait encore plus net (vrai).

::: resultat
Vraies : $f = 0{,}256$ ; on peut douter de l'annonce ; avec $6\,400$ clients, l'écart dépasserait encore plus nettement $\dfrac{1}{\sqrt{n}}$.
:::

::: attention Erreur fréquente
Présenter la conclusion comme une preuve : même si l'annonce est juste, environ $5\,\%$ des échantillons tombent hors de l'intervalle.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : simulation, taille, réflexes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Simuler un succès",
        "partie": _P[4],
        "enonce": r"""On considère la fonction suivante, où `random()` renvoie un nombre au hasard dans $[0\,;1[$.

```python
from random import random

def essai(p):
    if random() < p:
        return 1
    return 0
```

Que renvoie l'appel `essai(0.2)` ?""",
        "choix": [
            r"$1$ avec la probabilité $0{,}2$, et $0$ sinon",
            r"Toujours $0{,}2$",
            r"$1$ avec la probabilité $0{,}8$, et $0$ sinon",
            r"Un nombre au hasard entre $0$ et $1$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le tirage** : `random()` donne un nombre au hasard dans $[0\,;1[$, toutes les positions étant équiprobables.
2. **Le test** : `random() < 0.2` est vrai quand le nombre tombe dans $[0\,;0{,}2[$, une partie de longueur $0{,}2$ (figure).
3. **Ce qui est renvoyé** : $1$ (un succès) avec la probabilité $0{,}2$, et $0$ sinon, avec la probabilité $0{,}8$.

::: resultat
`essai(0.2)` renvoie $1$ avec la probabilité $0{,}2$, et $0$ sinon.
:::

::: attention Erreur fréquente
Penser que la fonction renvoie `p` : elle renvoie $0$ ou $1$, et c'est la **fréquence** des $1$ sur beaucoup d'appels qui est proche de $0{,}2$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le prix de la précision",
        "partie": _P[5],
        "enonce": r"Pour diviser l'écart $\dfrac{1}{\sqrt{n}}$ par $3$, il faut multiplier la taille de l'échantillon par $9$.",
        "reponse": True,
        "explication": r"""1. **La racine carrée** : $\sqrt{9n} = \sqrt{9} \times \sqrt{n} = 3\sqrt{n}$.
2. **L'écart** : $\dfrac{1}{\sqrt{9n}} = \dfrac{1}{3\sqrt{n}}$, c'est l'écart de départ divisé par $3$.
3. **Exemple** : $n = 64$ donne $0{,}125$ ; $n = 576$ donne $\dfrac{1}{24} \approx 0{,}042$, trois fois moins (figure).

::: resultat
Vrai : multiplier $n$ par $9$ divise l'écart $\dfrac{1}{\sqrt{n}}$ par $3$.
:::

::: attention Erreur fréquente
Multiplier $n$ par $3$ : l'écart n'est alors divisé que par $\sqrt{3} \approx 1{,}7$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Choisir la taille d'un échantillon",
        "partie": _P[5],
        "enonce": r"Un institut veut que l'écart $\dfrac{1}{\sqrt{n}}$ soit au plus égal à $0{,}035$. Quelle est la plus petite taille d'échantillon $n$ qui convient ?",
        "nature": "nombre",
        "reponses": ["817"],
        "acceptees": ["817"],
        "refusees": ["816", "29", "28", "1225"],
        "tolerance": 0,
        "placeholder": "taille de l'échantillon",
        "explication": r"""1. **L'inéquation** : $\dfrac{1}{\sqrt{n}} \le 0{,}035$ équivaut à $n \ge \dfrac{1}{0{,}035^2}$.
2. **Le calcul** : $\dfrac{1}{0{,}001\,225} \approx 816{,}3$ ; $n$ est entier, donc $n \ge 817$.
3. **Contrôle** : $\dfrac{1}{\sqrt{816}} \approx 0{,}035\,01 \gt 0{,}035$ et $\dfrac{1}{\sqrt{817}} \approx 0{,}034\,99 \le 0{,}035$ (figure).

::: resultat
La plus petite taille qui convient est $n = 817$.
:::

::: attention Erreur fréquente
Oublier le carré ($\dfrac{1}{0{,}035} \approx 29$) ou arrondir $816{,}3$ à $816$ : une taille trop petite ne donne pas la précision voulue.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Juger ou estimer",
        "partie": _P[6],
        "enonce": r"Associer chaque situation à sa conclusion.",
        "gauche": [
            r"$p = 0{,}5$ annoncé ; $n = 64$ ; $f = 0{,}6$",
            r"$p = 0{,}5$ annoncé ; $n = 6\,400$ ; $f = 0{,}53$",
            r"$p$ inconnue ; $n = 64$ ; $f = 0{,}25$",
            r"$p$ inconnue ; $n = 6\,400$ ; $f = 0{,}25$",
        ],
        "droite": [
            r"Compatible avec le modèle",
            r"On peut douter du modèle",
            r"$p \in [0{,}125\,;0{,}375]$",
            r"$p \in [0{,}2375\,;0{,}2625]$",
        ],
        "explication": r"""1. **$p$ connue : on juge** : pour $n = 64$, $|0{,}6 - 0{,}5| = 0{,}1 \le 0{,}125$ : compatible ; pour $n = 6\,400$, $|0{,}53 - 0{,}5| = 0{,}03 \gt 0{,}0125$ : on peut douter (figure).
2. **$p$ inconnue : on estime** : l'intervalle est centré sur $f = 0{,}25$ ; avec $n = 64$, $0{,}25 \pm 0{,}125$ donne $[0{,}125\,;0{,}375]$.
3. **Taille et précision** : avec $n = 6\,400$, $0{,}25 \pm 0{,}0125$ donne $[0{,}2375\,;0{,}2625]$, dix fois plus étroit… mais un écart de $0{,}03$ suffit alors à faire douter d'un modèle.

::: resultat
$n = 64$, $f = 0{,}6$ : compatible ; $n = 6\,400$, $f = 0{,}53$ : on peut douter ; estimations $[0{,}125\,;0{,}375]$ et $[0{,}2375\,;0{,}2625]$.
:::

::: attention Erreur fréquente
Juger un écart sans tenir compte de la taille de l'échantillon : $0{,}1$ est normal sur $64$ lancers, $0{,}03$ ne l'est plus sur $6\,400$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les réflexes du chapitre",
        "partie": _P[6],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $|f - p| \le \dfrac{1}{\sqrt{n}}$, le modèle est prouvé",
            r"Avec $n = 64$, l'intervalle d'estimation a une amplitude de $0{,}25$",
            r"Avec $n = 64$ et $f = 0{,}085$, l'intervalle calculé $[-0{,}04\,;0{,}21]$ se ramène à $[0\,;0{,}21]$",
            r"Si l'on quadruple la taille de l'échantillon, l'amplitude de l'intervalle est divisée par $4$",
            r"Obtenir $42$ « pile » sur $64$ lancers permet de douter que la pièce soit équilibrée",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Compatible n'est pas prouvé** : faux ; **amplitude** : $\dfrac{2}{\sqrt{64}} = \dfrac{2}{8} = 0{,}25$ : vrai ; $4n$ donne $\dfrac{2}{\sqrt{4n}} = \dfrac{1}{\sqrt{n}}$, l'amplitude est divisée par $2$, pas par $4$ : faux.
2. **Une proportion est entre $0$ et $1$** : $0{,}085 - 0{,}125 = -0{,}04$ et $0{,}085 + 0{,}125 = 0{,}21$ ; on ramène l'intervalle à $[0\,;0{,}21]$ : vrai.
3. **$42$ « pile » sur $64$** : $f = \dfrac{42}{64} \approx 0{,}656$ et $|f - 0{,}5| \approx 0{,}156 \gt 0{,}125$ : on peut douter : vrai (figure).

::: resultat
Vraies : l'amplitude $0{,}25$ pour $n = 64$ ; l'intervalle ramené à $[0\,;0{,}21]$ ; le doute sur la pièce avec $42$ « pile » sur $64$.
:::

::: attention Erreur fréquente
Garder une borne négative ou supérieure à $1$, ou croire que l'amplitude est proportionnelle à $\dfrac{1}{n}$ : elle l'est à $\dfrac{1}{\sqrt{n}}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Échantillon, fréquence et loi des grands nombres",
        "intro": "Calculer une fréquence, distinguer fréquence observée et probabilité, utiliser la loi des grands nombres pour estimer.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Juger un modèle, estimer une proportion",
        "intro": "Utiliser l'écart 1/√n, juger si une fréquence est compatible avec un modèle, construire un intervalle d'estimation.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Simulation, taille d'un échantillon et réflexes",
        "intro": "Lire une simulation en Python, choisir la taille d'un échantillon, distinguer juger et estimer, éviter les pièges.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
