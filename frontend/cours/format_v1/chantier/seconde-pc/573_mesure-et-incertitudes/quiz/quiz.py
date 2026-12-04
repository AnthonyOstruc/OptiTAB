# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Mesure et incertitudes » (physique-chimie Seconde, notion 573).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les six sections du cours ; quiz _P[0:2] (variabilité, série de mesures), _P[2:4] (incertitude-type,
écriture du résultat), _P[4:6] (comparaison, Python).
Données différentes du cours, des exercices et de la fiche : table mesurée au mètre ruban (160,2 à 159,8 cm) ;
course de 60 m chronométrée à la main ; bouchon pesé par cinq groupes (12,70 g) ; hauteur d'une porte, 25 mesures,
histogramme 2-6-9-5-3 (204,2 cm, 0,55 cm) ; 6 puis 24 mesures ; 0,0480 m ; bain-marie, neuf élèves, σ = 0,36 °C
(u = 0,12 °C) ; 25,4372 g et 0,0618 g ; écritures 12,46 cm, 1,9 s, 3,205 kg, 98,7 mL, 21,30 °C ; g = 9,74 ± 0,05 N/kg ;
masse marquée de 200,0 g, balances A (200,8 ± 0,1 g) et B (199,8 ± 0,3 g) ; sablier de 180 s (173,6 ± 0,8 s) ;
hauteur de rebond, huit mesures (62,3 cm ; 0,39 cm ; 0,14 cm).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_573", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 573,
    "titre": "Mesure et incertitudes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

PORTE = [203.2, 203.4, 203.6, 203.7, 203.8, 203.8, 203.9, 203.9, 204.0, 204.0, 204.1, 204.1, 204.2,
         204.2, 204.3, 204.4, 204.4, 204.5, 204.6, 204.7, 204.8, 204.9, 205.0, 205.2, 205.4]
REBOND = [62.4, 61.8, 62.9, 62.1, 62.7, 61.9, 62.5, 62.1]

_LISTE = [
    # ================================================================ quiz 1 : variabilité et série de mesures
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des mesures qui varient",
        "partie": _P[0],
        "enonce": r"Cinq élèves mesurent la longueur d'une même table avec le même mètre ruban. Ils trouvent $160{,}2$ cm, $159{,}8$ cm, $160{,}0$ cm, $160{,}3$ cm et $159{,}9$ cm. Que peut-on en conclure ?",
        "choix": [
            "c'est normal : la position du ruban et la lecture changent un peu d'une mesure à l'autre",
            "au moins quatre élèves se sont trompés",
            "le mètre ruban est défectueux",
            "la longueur de la table change d'une mesure à l'autre",
        ],
        "bonne": 0,
        "explication": r"""1. **Comparer les valeurs** : elles sont toutes proches, entre $159{,}8$ cm et $160{,}3$ cm (figure).
2. **Chercher les causes** : le point de départ du ruban, sa tension et la lecture de la graduation changent légèrement à chaque mesure.
3. **Conclure** : cette variabilité est normale ; on ne cherche pas « la bonne » valeur, on exploite toute la série.

::: resultat
C'est normal : une mesure répétée ne donne pas toujours la même valeur.
:::

::: attention Erreur fréquente
Croire qu'une seule des valeurs est juste et que les autres sont des erreurs : la dispersion fait partie de toute mesure.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'influence de l'instrument",
        "partie": _P[0],
        "enonce": r"Dix chronométreurs mesurent à la main la durée d'une même course de $60$ m. Avec des cellules photoélectriques au départ et à l'arrivée, les mesures seraient tout aussi dispersées.",
        "reponse": False,
        "explication": r"""1. **La source de la dispersion** : à la main, chaque chronométreur déclenche puis arrête son chronomètre avec son propre temps de réaction (figure).
2. **Avec des cellules** : le départ et l'arrivée sont détectés automatiquement, sans temps de réaction.
3. **Conclure** : la dispersion diminue fortement ; l'affirmation est fausse.

::: resultat
Faux : des cellules photoélectriques réduisent fortement la dispersion des mesures.
:::

::: attention Erreur fréquente
Penser que la dispersion vient seulement de la grandeur mesurée : elle dépend aussi de l'instrument et du protocole.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse moyenne",
        "partie": _P[1],
        "enonce": r"Cinq groupes pèsent le même bouchon, chacun avec la balance de sa paillasse. Ils trouvent $12{,}6$ g, $12{,}9$ g, $12{,}7$ g, $12{,}8$ g et $12{,}5$ g. Calculer la masse moyenne $\bar{m}$, en grammes.",
        "nature": "nombre",
        "reponses": ["12,7"],
        "acceptees": ["12,7", "12,70"],
        "refusees": ["63,5", "0,4", "12,9"],
        "tolerance": 0.005,
        "unite": "g",
        "placeholder": "masse moyenne",
        "explication": r"""1. **Additionner** : $12{,}6 + 12{,}9 + 12{,}7 + 12{,}8 + 12{,}5 = 63{,}5$ g (figure).
2. **Diviser par le nombre de mesures** : $\bar{m} = \dfrac{63{,}5}{5} = 12{,}70$ g.
3. **Contrôler** : la moyenne est bien comprise entre la plus petite valeur, $12{,}5$ g, et la plus grande, $12{,}9$ g.

::: resultat
$\bar{m} = 12{,}70$ g.
:::

::: attention Erreur fréquente
Oublier de diviser par le nombre de mesures ($63{,}5$ g) ou confondre la moyenne avec l'étendue ($0{,}4$ g).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le vocabulaire d'une série",
        "partie": _P[1],
        "enonce": r"Associer chaque outil d'exploitation d'une série de mesures à sa définition.",
        "gauche": [
            "l'étendue",
            "l'histogramme",
            "la moyenne",
            "l'écart-type",
        ],
        "droite": [
            "l'écart entre la plus grande et la plus petite valeur",
            "un diagramme qui donne le nombre de mesures dans chaque classe",
            "la somme des valeurs divisée par leur nombre",
            "l'écart typique d'une mesure à la moyenne",
        ],
        "explication": r"""1. **Décrire la position** : la moyenne est la somme des valeurs divisée par leur nombre ; elle donne la valeur centrale de la série (figure).
2. **Décrire la dispersion** : l'étendue est l'écart entre la plus grande et la plus petite valeur ; l'écart-type $\sigma$ est l'écart typique d'une mesure à la moyenne.
3. **Représenter la série** : l'histogramme donne, pour chaque classe de même largeur, l'effectif, c'est-à-dire le nombre de mesures qui y tombent.

::: resultat
Étendue : plus grande moins plus petite valeur ; histogramme : effectif de chaque classe ; moyenne : somme divisée par le nombre de valeurs ; écart-type : écart typique à la moyenne.
:::

::: attention Erreur fréquente
Confondre l'étendue et l'écart-type : l'étendue ne dépend que des deux valeurs extrêmes, l'écart-type tient compte de toutes les mesures.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire un histogramme",
        "partie": _P[1],
        "enonce": r"Vingt-cinq élèves mesurent chacun la hauteur d'une même porte. L'histogramme regroupe leurs valeurs en classes de $0{,}5$ cm (figure). La calculatrice donne $\bar{h} = 204{,}2$ cm et $\sigma = 0{,}55$ cm. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"La somme des effectifs de l'histogramme vaut $25$.",
            r"La classe la plus fréquente va de $204{,}0$ cm à $204{,}5$ cm.",
            r"Environ deux tiers des mesures sont comprises entre $203{,}7$ cm et $204{,}8$ cm.",
            "L'écart-type est plus grand que l'étendue de la série.",
            r"Une mesure isolée de $208{,}0$ cm peut être retirée de la série sans explication.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lire l'histogramme** : les effectifs $2$, $6$, $9$, $5$ et $3$ ont pour somme $25$, une par élève (vrai) ; la plus haute colonne, $9$ mesures, est la classe de $204{,}0$ cm à $204{,}5$ cm (vrai) (figure).
2. **Utiliser l'écart-type** : de $\bar{h} - \sigma \approx 203{,}7$ cm à $\bar{h} + \sigma \approx 204{,}8$ cm, on trouve habituellement environ deux tiers des mesures (vrai). L'étendue dépasse $1{,}5$ cm, car les classes extrêmes vont de $203{,}0$ cm à $205{,}5$ cm : elle est bien plus grande que $\sigma$ (faux).
3. **Une valeur isolée** : une mesure très éloignée peut être une erreur, mais on ne la retire qu'après en avoir trouvé la cause (faux).

::: resultat
Vraies : la somme des effectifs vaut $25$ ; la classe la plus fréquente va de $204{,}0$ cm à $204{,}5$ cm ; environ deux tiers des mesures sont entre $203{,}7$ cm et $204{,}8$ cm.
:::

::: attention Erreur fréquente
Retirer une valeur gênante sans explication : une valeur aberrante n'est écartée que si l'on sait pourquoi elle est fausse.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : incertitude-type et écriture du résultat
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le nombre de mesures",
        "partie": _P[2],
        "enonce": r"Un groupe fait d'abord $6$ mesures d'une durée, puis $24$, avec le même écart-type. L'incertitude-type sur la moyenne est :",
        "choix": [
            "divisée par 2",
            "divisée par 4",
            "multipliée par 4",
            "inchangée",
        ],
        "bonne": 0,
        "explication": r"""1. **La formule** : $u = \dfrac{\sigma}{\sqrt{n}}$, avec $\sigma$ inchangé (figure).
2. **Comparer** : le nombre de mesures est multiplié par $4$, donc $\sqrt{n}$ est multiplié par $\sqrt{4} = 2$.
3. **Conclure** : $u$ est divisée par $2$.

::: resultat
L'incertitude-type est divisée par $2$.
:::

::: attention Erreur fréquente
Diviser par $4$ : l'incertitude-type diminue comme $\sqrt{n}$, pas comme $n$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les chiffres significatifs",
        "partie": _P[3],
        "enonce": r"La valeur $0{,}0480$ m a trois chiffres significatifs.",
        "reponse": True,
        "explication": r"""1. **Les zéros placés devant** : on compte à partir du premier chiffre non nul ; les deux zéros de gauche ne servent qu'à placer la virgule (figure).
2. **Le zéro final** : il compte, car il indique que la mesure est connue au dix-millième de mètre.
3. **Compter** : $4$, $8$ et le $0$ final, soit trois chiffres significatifs ; l'affirmation est vraie.

::: resultat
Vrai : $0{,}0480$ m a trois chiffres significatifs.
:::

::: attention Erreur fréquente
Compter les zéros placés devant, ou oublier le zéro final : seul le zéro final est significatif.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une incertitude-type",
        "partie": _P[2],
        "enonce": r"Neuf élèves mesurent la température d'un même bain-marie. La moyenne vaut $45{,}1$ °C et l'écart-type $\sigma = 0{,}36$ °C. Calculer l'incertitude-type $u$ sur la moyenne, en °C, avec deux décimales.",
        "nature": "nombre",
        "reponses": ["0,12"],
        "acceptees": ["0,12", "0,120"],
        "refusees": ["0,04", "1,08", "0,36"],
        "tolerance": 0.005,
        "unite": "°C",
        "placeholder": "incertitude-type",
        "explication": r"""1. **La formule** : pour $n$ mesures, $u = \dfrac{\sigma}{\sqrt{n}}$ (figure).
2. **Calculer** : $n = 9$, donc $\sqrt{n} = 3$ et $u = \dfrac{0{,}36}{3} = 0{,}12$ °C.
3. **Pour écrire le résultat** : on arrondit $u$ à un chiffre significatif, $u \approx 0{,}1$ °C.

::: resultat
$u = 0{,}12$ °C, soit $0{,}1$ °C avec un chiffre significatif.
:::

::: attention Erreur fréquente
Diviser par $n = 9$ ($0{,}04$ °C) au lieu de $\sqrt{9} = 3$, ou multiplier par $3$ ($1{,}08$ °C).
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écrire un résultat de mesure",
        "partie": _P[3],
        "enonce": r"Un groupe pèse plusieurs fois un même échantillon. Il obtient une masse moyenne $\bar{m} = 25{,}4372$ g et une incertitude-type $u = 0{,}0618$ g. Ranger dans l'ordre les étapes pour écrire le résultat.",
        "etapes": [
            r"lire $\bar{m} = 25{,}4372$ g et $u = 0{,}0618$ g",
            r"arrondir $u$ à un chiffre significatif : $0{,}06$ g",
            "repérer la position de ce chiffre : le centième",
            r"arrondir $\bar{m}$ au centième : $25{,}44$ g",
            r"écrire $m = 25{,}44 \pm 0{,}06$ g",
        ],
        "explication": r"""1. **Arrondir l'incertitude** : un seul chiffre significatif, $u = 0{,}06$ g (figure).
2. **Repérer sa position** : le $6$ est au centième ; la valeur s'arrête donc au centième : $25{,}4372 \to 25{,}44$ g.
3. **Écrire** la valeur, l'incertitude-type et l'unité : $m = 25{,}44 \pm 0{,}06$ g.

::: resultat
Lire → arrondir $u$ → repérer le centième → arrondir $\bar{m}$ → écrire $m = 25{,}44 \pm 0{,}06$ g.
:::

::: attention Erreur fréquente
Garder tous les chiffres de la calculatrice : $25{,}4372$ g laisse croire à une précision au dix-millième de gramme.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des résultats bien écrits",
        "partie": _P[3],
        "enonce": r"Cocher les résultats de mesure correctement écrits.",
        "choix": [
            r"$\ell = 12{,}46 \pm 0{,}03$ cm",
            r"$T = 1{,}9 \pm 0{,}04$ s",
            r"$m = 3{,}205 \pm 0{,}0062$ kg",
            r"$V = 98{,}7 \pm 0{,}2$ mL",
            r"$\theta = 21{,}30 \pm 0{,}05$ °C",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **La règle** : l'incertitude-type a un seul chiffre significatif, et la valeur s'arrête à la même position (figure).
2. **Les bonnes écritures** : $12{,}46 \pm 0{,}03$ cm s'arrête au centième, $98{,}7 \pm 0{,}2$ mL au dixième et $21{,}30 \pm 0{,}05$ °C au centième, avec un zéro final qui compte.
3. **Les erreurs** : $1{,}9 \pm 0{,}04$ s s'arrête au dixième alors que $u$ est au centième ; il faut $1{,}90 \pm 0{,}04$ s. Et $0{,}0062$ kg a deux chiffres significatifs ; il faut $3{,}205 \pm 0{,}006$ kg.

::: resultat
Vraies : $\ell = 12{,}46 \pm 0{,}03$ cm ; $V = 98{,}7 \pm 0{,}2$ mL ; $\theta = 21{,}30 \pm 0{,}05$ °C.
:::

::: attention Erreur fréquente
Supprimer le zéro final de la valeur : $1{,}90$ s et $1{,}9$ s ne disent pas la même chose sur la précision.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : comparer à une référence, Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Comparer à une référence",
        "partie": _P[4],
        "enonce": r"Un groupe mesure l'intensité de la pesanteur et trouve $g = 9{,}74 \pm 0{,}05$ N/kg. La valeur de référence au laboratoire est $9{,}81$ N/kg. Que conclure ?",
        "choix": [
            "le résultat est en accord : l'écart vaut moins de deux incertitudes-types",
            r"le résultat est en désaccord, car $9{,}74$ n'est pas égal à $9{,}81$",
            "le résultat est en désaccord : l'écart vaut plus de deux incertitudes-types",
            "on ne peut pas conclure sans connaître le nombre de mesures",
        ],
        "bonne": 0,
        "explication": r"""1. **Calculer l'écart** : $9{,}81 - 9{,}74 = 0{,}07$ N/kg (figure).
2. **Le comparer à $u$** : $\dfrac{0{,}07}{0{,}05} = 1{,}4$ : la référence est à moins de deux incertitudes-types.
3. **Conclure** : le résultat est en accord avec la valeur de référence ; $u$ tient déjà compte du nombre de mesures.

::: resultat
En accord : l'écart vaut $1{,}4$ incertitude-type.
:::

::: attention Erreur fréquente
Exiger l'égalité exacte : une mesure n'est jamais exactement égale à la référence, on compare l'écart à $u$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Précis ou juste",
        "partie": _P[4],
        "enonce": r"On pèse une masse marquée de $200{,}0$ g sur deux balances. Balance A : $m = 200{,}8 \pm 0{,}1$ g. Balance B : $m = 199{,}8 \pm 0{,}3$ g. La balance A, la plus précise, donne un résultat en accord avec la masse marquée.",
        "reponse": False,
        "explication": r"""1. **Balance A** : écart $200{,}8 - 200{,}0 = 0{,}8$ g, soit $\dfrac{0{,}8}{0{,}1} = 8$ incertitudes-types : désaccord (figure).
2. **Balance B** : écart $200{,}0 - 199{,}8 = 0{,}2$ g, moins d'une incertitude-type : accord.
3. **Conclure** : la balance A est précise mais déréglée, elle décale toutes ses mesures ; l'affirmation est fausse.

::: resultat
Faux : la balance A est en désaccord, la balance B est en accord.
:::

::: attention Erreur fréquente
Confondre précis et juste : une petite incertitude-type ne garantit pas l'absence d'erreur systématique.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'écart en incertitudes-types",
        "partie": _P[4],
        "enonce": r"Un sablier est vendu pour durer $180$ s. Un élève mesure plusieurs fois sa durée et trouve $t = 173{,}6 \pm 0{,}8$ s. À combien d'incertitudes-types la durée annoncée se trouve-t-elle du résultat ?",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8", "8,0"],
        "refusees": ["6,4", "0,125", "0,8"],
        "tolerance": 0.2,
        "unite": "",
        "placeholder": "nombre d'incertitudes-types",
        "explication": r"""1. **Calculer l'écart** : $180 - 173{,}6 = 6{,}4$ s (figure).
2. **Le diviser par l'incertitude-type** : $\dfrac{6{,}4}{0{,}8} = 8$.
3. **Conclure** : la durée annoncée est à $8$ incertitudes-types, bien plus que deux : désaccord. Le sablier ne dure pas $180$ s.

::: resultat
$8$ incertitudes-types : le résultat est en désaccord avec la durée annoncée.
:::

::: attention Erreur fréquente
S'arrêter à l'écart de $6{,}4$ s : seul le rapport de l'écart à l'incertitude-type permet de conclure.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire un programme Python",
        "partie": _P[5],
        "enonce": r"Dans un programme qui exploite une liste t de mesures, associer chaque ligne à la grandeur qu'elle calcule.",
        "gauche": [
            "n = len(t)",
            "m = sum(t) / n",
            "s = sqrt(somme / (n - 1))",
            "u = s / sqrt(n)",
        ],
        "droite": [
            "le nombre de mesures",
            "la moyenne",
            "l'écart-type",
            "l'incertitude-type sur la moyenne",
        ],
        "explication": r"""1. **Compter et moyenner** : `len(t)` donne le nombre de mesures ; `sum(t) / n` divise la somme par ce nombre : c'est la moyenne (figure).
2. **L'écart-type** : la boucle a additionné les carrés des écarts à la moyenne dans `somme` ; on divise par `n - 1`, puis on prend la racine carrée.
3. **L'incertitude-type** : on divise l'écart-type par la racine carrée du nombre de mesures.

::: resultat
len(t) : nombre de mesures ; sum(t) / n : moyenne ; sqrt(somme / (n - 1)) : écart-type ; s / sqrt(n) : incertitude-type sur la moyenne.
:::

::: attention Erreur fréquente
Confondre s et u : s décrit la dispersion d'une mesure, u la précision de la moyenne, plus petite d'un facteur $\sqrt{n}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La hauteur d'un rebond",
        "partie": _P[5],
        "enonce": r"""Huit élèves lâchent une même balle de la même hauteur et mesurent la hauteur de son premier rebond, en centimètres. Un élève exploite la série avec ce programme.

```python
from math import sqrt
h = [62.4, 61.8, 62.9, 62.1,
     62.7, 61.9, 62.5, 62.1]
n = len(h)
m = sum(h) / n
somme = 0
for x in h:
    somme = somme + (x - m)**2
s = sqrt(somme / (n - 1))
u = s / sqrt(n)
print(round(m, 2), round(s, 2),
      round(u, 2))
```

Cocher les affirmations vraies.""",
        "choix": [
            "La variable n vaut 8.",
            "Le programme affiche 62.3 0.39 0.14.",
            r"L'incertitude-type est environ $2{,}8$ fois plus petite que l'écart-type, car $\sqrt{8} \approx 2{,}8$.",
            r"On écrit le résultat $h = 62{,}30 \pm 0{,}14$ cm.",
            "La variable s est l'incertitude-type sur la moyenne.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les variables** : `n = len(h)` vaut $8$ (vrai) ; `s` est l'écart-type et `u` l'incertitude-type (faux) (figure).
2. **L'affichage** : la moyenne vaut $62{,}3$ cm, l'écart-type $0{,}39$ cm et $u = \dfrac{0{,}39}{\sqrt{8}} \approx 0{,}14$ cm : le programme affiche `62.3 0.39 0.14` (vrai) ; $\sqrt{8} \approx 2{,}8$ (vrai).
3. **Écrire le résultat** : $u$ arrondie à un chiffre significatif vaut $0{,}1$ cm, au dixième ; on écrit $h = 62{,}3 \pm 0{,}1$ cm, et non $62{,}30 \pm 0{,}14$ cm (faux).

::: resultat
Vraies : n vaut 8 ; le programme affiche 62.3 0.39 0.14 ; l'incertitude-type est environ $2{,}8$ fois plus petite que l'écart-type.
:::

::: attention Erreur fréquente
Recopier l'affichage de Python : l'incertitude-type garde un seul chiffre significatif, et la valeur s'arrête à la même position.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Variabilité et série de mesures",
        "intro": "Comprendre pourquoi une mesure varie, calculer une moyenne et lire un histogramme avec l'écart-type.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Incertitude-type et écriture du résultat",
        "intro": "Calculer une incertitude-type, compter les chiffres significatifs et écrire correctement un résultat de mesure.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Comparer et exploiter avec Python",
        "intro": "Comparer un résultat à une valeur de référence et lire un programme Python qui exploite une série de mesures.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
