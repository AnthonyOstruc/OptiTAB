# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Mesures et incertitudes » (physique-chimie Première, notion 498).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (moyennes, écarts-types, u = σ/√n, type B,
incertitudes composées, écritures, écarts normalisés et programmes Python EXÉCUTÉS). Parties = sections I à VI du
cours (cours_500.txt) ; 6 parties → quiz _P[0:2], _P[2:4], _P[4:6].
Situations différentes du cours et des exercices : règle cassée, GPS de randonnée, tension d'une pile, histogramme
de 40 mesures d'une résistance, deux méthodes pour la vitesse d'un chariot, balance de cuisine graduée de 5 g en
5 g, hausse de température, vidange d'une bouteille, masse volumique de l'huile d'olive, cinq écritures de
résultats, masse volumique de l'eau, capacité thermique massique de l'eau, distance focale d'une lentille,
expressions Python, quatre groupes et le cuivre ; épreuve : une statuette en argent massif ?
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_498", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 498,
    "titre": "Mesures et incertitudes",
    "parties": [
        "Pourquoi une mesure varie",
        "Exploiter une série de mesures",
        "L’incertitude-type",
        "Écrire un résultat de mesure",
        "Comparer à une valeur de référence",
        "Exploiter une série avec Python",
    ],
}
_P = _CHAPITRE["parties"]

_Z = r"Donnée : écart normalisé $z = \dfrac{|x - x_{\text{réf}}|}{u(x)}$ ; le résultat est compatible avec la référence si $z \leq 2$."

_LISTE = [
    # ================================================================ quiz 1 : erreurs et séries de mesures
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une règle cassée",
        "partie": _P[0],
        "enonce": r"Le bout d'une règle est cassé : la règle commence maintenant à la graduation $3$ mm. Pour mesurer des objets, un élève place le bout cassé contre une extrémité de l'objet et lit la graduation en face de l'autre extrémité. Quelle erreur commet-il ?",
        "choix": [
            "Une erreur aléatoire, qui disperse ses mesures",
            "Une erreur systématique, qui décale toutes ses mesures",
            "Aucune erreur, car la règle est graduée en millimètres",
            "Une valeur aberrante, qu'il suffit de supprimer",
        ],
        "bonne": 1,
        "explication": r"""1. **Ce qui se passe** : l'objet commence en face de la graduation $3$ mm et non du zéro ; un objet de $45$ mm se termine en face de la graduation $48$ mm (figure).
2. **Effet sur chaque mesure** : toutes les longueurs lues sont trop grandes de $3$ mm, toujours dans le même sens.
3. **Nature de l'erreur** : une erreur qui décale toutes les mesures dans le même sens est une erreur systématique ; la méthode n'est pas juste.

::: resultat
Une erreur systématique : chaque longueur lue est trop grande de $3$ mm.
:::

::: attention Erreur fréquente
Croire que refaire plusieurs fois la mesure corrige le problème : répéter réduit l'effet des erreurs aléatoires, jamais celui d'un décalage ; il faut retrancher $3$ mm ou partir d'une graduation entière.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un GPS de randonnée",
        "partie": _P[0],
        "enonce": r"Pour un même point d'un sentier, un GPS de randonnée donne cinq positions très proches les unes des autres, mais toutes situées à environ $40$ m au nord de la position exacte. Ce GPS est fidèle mais pas juste.",
        "reponse": True,
        "explication": r"""1. **Dispersion** : les cinq positions sont groupées : les erreurs aléatoires sont faibles, la méthode est **fidèle** (figure).
2. **Décalage** : toutes les positions sont décalées dans la même direction, de $40$ m environ : il y a une erreur systématique, la méthode n'est **pas juste**.
3. **Conclusion** : fidèle (peu de dispersion) mais pas juste (décalage moyen important).

::: resultat
Vrai : le GPS est fidèle mais pas juste.
:::

::: attention Erreur fréquente
Penser qu'un appareil qui donne toujours presque la même valeur est forcément juste : la fidélité concerne la dispersion, la justesse le décalage par rapport à la valeur de référence.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La tension d'une pile",
        "partie": _P[1],
        "enonce": r"Cinq mesures de la tension aux bornes d'une pile donnent, en volts : $1{,}52$ ; $1{,}55$ ; $1{,}53$ ; $1{,}56$ ; $1{,}54$. Calculer l'écart-type expérimental $\sigma$ de cette série, en volts. Donnée : $\sigma = \sqrt{\dfrac{\sum (x_i - \bar{x})^{2}}{n - 1}}$.",
        "nature": "nombre",
        "reponses": ["0,016"],
        "acceptees": ["0,016", "0,0158", "0,01581"],
        "refusees": ["0,014", "0,04", "0,0071", "0,00025"],
        "tolerance": 0.0006,
        "unite": "V",
        "placeholder": "écart-type",
        "explication": r"""1. **Moyenne** : $\bar{U} = \dfrac{1{,}52 + 1{,}55 + 1{,}53 + 1{,}56 + 1{,}54}{5} = 1{,}54$ V.
2. **Écarts au carré** : $(-0{,}02)^{2} + 0{,}01^{2} + (-0{,}01)^{2} + 0{,}02^{2} + 0^{2} = 0{,}0010$ V$^{2}$ (figure).
3. **Écart-type** : on divise par $n - 1 = 4$, puis on prend la racine : $\sigma = \sqrt{\dfrac{0{,}0010}{4}} = 0{,}016$ V ; c'est la ligne $s_x$ de la calculatrice.

::: resultat
$\sigma \approx 0{,}016$ V.
:::

::: attention Erreur fréquente
Diviser par $n = 5$ au lieu de $n - 1 = 4$ : on obtient $0{,}014$ V (ligne $\sigma_x$ de la calculatrice), qui n'est pas l'écart-type expérimental du cours.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "L'histogramme d'une résistance",
        "partie": _P[1],
        "enonce": r"Des élèves ont mesuré $40$ fois la résistance d'un même conducteur ohmique, avec plusieurs ohmmètres. La figure donne l'histogramme de leurs résultats. Associer chaque question à sa réponse.",
        "figure": "a4_enonce",
        "gauche": [
            "Nombre total de mesures",
            "Effectif de la classe la plus fréquente",
            r"Nombre de mesures inférieures à $47{,}0$ $\Omega$",
            r"Nombre de mesures supérieures ou égales à $47{,}2$ $\Omega$",
        ],
        "droite": ["$40$", "$13$", "$7$", "$9$"],
        "explication": r"""1. **Effectifs** : on lit la hauteur de chaque rectangle : $2$, $5$, $11$, $13$, $7$ et $2$ mesures (figure).
2. **Total** : $2 + 5 + 11 + 13 + 7 + 2 = 40$ ; la classe la plus fréquente, de $47{,}1$ à $47{,}2$ $\Omega$, contient $13$ mesures.
3. **Sous $47{,}0$ $\Omega$** : les deux premières classes, $2 + 5 = 7$ mesures ; **à partir de $47{,}2$ $\Omega$** : les deux dernières, $7 + 2 = 9$ mesures.

::: resultat
Total : $40$ ; classe la plus fréquente : $13$ ; sous $47{,}0$ $\Omega$ : $7$ ; à partir de $47{,}2$ $\Omega$ : $9$.
:::

::: attention Erreur fréquente
Lire l'effectif sur l'axe horizontal ou compter les rectangles : l'effectif d'une classe est la **hauteur** de son rectangle, lue sur l'axe vertical.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux méthodes pour la vitesse d'un chariot",
        "partie": _P[0],
        "enonce": r"On mesure $12$ fois la vitesse d'un même chariot avec deux méthodes ; chaque point de la figure est un résultat. La valeur de référence, $1{,}50\ \text{m}\cdot\text{s}^{-1}$, a été obtenue avec un capteur beaucoup plus précis. Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            "La méthode 1 est plus fidèle que la méthode 2",
            "La méthode 1 est juste",
            "Les résultats de la méthode 2 ont un écart-type plus grand que ceux de la méthode 1",
            "Faire plus de mesures avec la méthode 1 la rendrait juste",
            "La méthode 1 présente une erreur systématique",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Méthode 1** : points serrés, donc peu de dispersion : elle est fidèle ; mais ils sont tous autour de $1{,}42\ \text{m}\cdot\text{s}^{-1}$, décalés de la référence : erreur systématique, méthode pas juste (figure).
2. **Méthode 2** : points étalés de part et d'autre de $1{,}50\ \text{m}\cdot\text{s}^{-1}$ : juste en moyenne mais peu fidèle ; sa dispersion, donc son écart-type, est plus grande.
3. **Répéter les mesures** : cela diminue l'effet des erreurs aléatoires, pas le décalage de la méthode 1 : elle resterait fausse en moyenne.

::: resultat
Justes : méthode 1 plus fidèle, écart-type plus grand pour la méthode 2, erreur systématique pour la méthode 1.
:::

::: attention Erreur fréquente
Choisir la méthode 1 parce que ses résultats « se ressemblent » : des résultats très groupés peuvent être tous faux de la même quantité.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : incertitude-type et écriture d'un résultat
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une balance de cuisine",
        "partie": _P[2],
        "enonce": r"Une balance de cuisine à aiguille est graduée de $5$ g en $5$ g. On pèse une seule fois un paquet de farine. Quelle est l'incertitude-type de lecture ? Donnée : lecture sur une échelle graduée : $u = \dfrac{\text{une graduation}}{\sqrt{12}}$.",
        "choix": [r"$5$ g", r"$1{,}4$ g", r"$2{,}9$ g", r"$0{,}42$ g"],
        "bonne": 1,
        "explication": r"""1. **Type d'évaluation** : une seule mesure, donc évaluation de type B, avec la formule fournie.
2. **Calcul** : une graduation vaut $5$ g : $u = \dfrac{5}{\sqrt{12}} = 1{,}4$ g (figure).
3. **Contrôle** : l'incertitude-type est plus petite qu'une graduation, ce qui est cohérent avec une lecture « à la graduation la plus proche ».

::: resultat
$u \approx 1{,}4$ g.
:::

::: attention Erreur fréquente
Prendre la graduation entière ($5$ g) comme incertitude-type, ou diviser par $12$ au lieu de $\sqrt{12}$ ($0{,}42$ g).
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La hausse de température d'une eau",
        "partie": _P[2],
        "enonce": r"On chauffe de l'eau : la température passe de $\theta_1 = 18{,}0$ °C à $\theta_2 = 43{,}0$ °C, chaque lecture ayant une incertitude-type de $0{,}3$ °C. L'incertitude-type sur la hausse $\Delta\theta = \theta_2 - \theta_1$ vaut $0{,}6$ °C. Donnée : pour une différence, $u(\Delta\theta) = \sqrt{u(\theta_1)^{2} + u(\theta_2)^{2}}$.",
        "reponse": False,
        "explication": r"""1. **Formule fournie** : pour une différence, ce sont les **carrés** des incertitudes-types qui s'ajoutent.
2. **Calcul** : $u(\Delta\theta) = \sqrt{0{,}3^{2} + 0{,}3^{2}} = \sqrt{0{,}18} = 0{,}42$ °C, arrondie à $0{,}4$ °C (figure).
3. **Comparaison** : $0{,}6$ °C serait la simple somme $0{,}3 + 0{,}3$ ; le vrai résultat est plus petit, car il est peu probable que les deux erreurs aillent dans le même sens.

::: resultat
Faux : $u(\Delta\theta) \approx 0{,}4$ °C, pas $0{,}6$ °C.
:::

::: attention Erreur fréquente
Additionner les incertitudes-types : la formule ajoute leurs carrés, puis prend la racine.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La vidange d'une bouteille",
        "partie": _P[2],
        "enonce": r"Neuf mesures de la durée de vidange d'une bouteille percée donnent une moyenne de $38{,}6$ s et un écart-type $\sigma = 0{,}27$ s. Quelle est l'incertitude-type sur la durée moyenne, en secondes ?",
        "nature": "nombre",
        "reponses": ["0,09"],
        "acceptees": ["0,09", "0,090"],
        "refusees": ["0,27", "0,03", "0,078", "0,81"],
        "tolerance": 0.004,
        "unite": "s",
        "placeholder": "incertitude-type",
        "explication": r"""1. **Type A** : la durée est la moyenne de $n = 9$ mesures indépendantes : $u(\bar{t}) = \dfrac{\sigma}{\sqrt{n}}$.
2. **Calcul** : $u(\bar{t}) = \dfrac{0{,}27}{\sqrt{9}} = \dfrac{0{,}27}{3} = 0{,}09$ s (figure).
3. **Interprétation** : la moyenne de neuf mesures est trois fois plus précise qu'une mesure isolée ; on écrit $t = 38{,}60 \pm 0{,}09$ s.

::: resultat
$u(\bar{t}) = 0{,}09$ s.
:::

::: attention Erreur fréquente
Diviser par $n = 9$ au lieu de $\sqrt{9} = 3$ : on trouve $0{,}03$ s, une incertitude trois fois trop petite.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La masse volumique de l'huile d'olive",
        "partie": _P[3],
        "enonce": r"Huit mesures de la masse volumique d'une huile d'olive ont été faites. Remettre dans l'ordre les étapes qui mènent à l'écriture du résultat.",
        "etapes": [
            r"Calculer la moyenne et l'écart-type des huit valeurs : $0{,}9137$ et $0{,}0119$ g/mL",
            r"Diviser l'écart-type par $\sqrt{8}$ : $u = 0{,}00421$ g/mL",
            r"Garder un seul chiffre significatif pour l'incertitude : $u = 0{,}004$ g/mL",
            r"Arrondir la moyenne au millième, comme l'incertitude : $0{,}914$ g/mL",
            r"Écrire $\rho = 0{,}914 \pm 0{,}004$ g/mL",
        ],
        "explication": r"""1. **Exploiter la série** : moyenne et écart-type, à la calculatrice ou au tableur.
2. **Incertitude-type de type A** : $u = \dfrac{0{,}0119}{\sqrt{8}} = 0{,}00421$ g/mL.
3. **Arrondis** : un chiffre significatif pour $u$ ($0{,}004$, chiffre des millièmes), puis la valeur à la même position : $0{,}914$ (figure).
4. **Écriture** : valeur, incertitude et unité : $\rho = 0{,}914 \pm 0{,}004$ g/mL.

::: resultat
Moyenne et écart-type, $u = \dfrac{\sigma}{\sqrt{n}}$, arrondi de $u$, arrondi de la valeur, écriture avec l'unité.
:::

::: attention Erreur fréquente
Arrondir la valeur avant de connaître l'incertitude : c'est la position du chiffre de $u$ qui fixe le nombre de décimales de la valeur.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Cinq comptes rendus de TP",
        "partie": _P[3],
        "enonce": r"Voici cinq résultats relevés dans des comptes rendus de travaux pratiques. Cocher ceux qui sont écrits correctement.",
        "choix": [
            r"$v = 12{,}4 \pm 0{,}3\ \text{m}\cdot\text{s}^{-1}$",
            r"$m = 250{,}0 \pm 0{,}2$ g",
            r"$v = 12{,}43 \pm 0{,}3\ \text{m}\cdot\text{s}^{-1}$",
            r"$d = (1{,}52 \pm 0{,}04) \times 10^{3}$ m",
            r"$U = 4{,}51 \pm 0{,}12$ V",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Règle** : l'incertitude a **un** chiffre significatif et la valeur s'arrête à la même position décimale, avec l'unité.
2. **Correctes** : $12{,}4 \pm 0{,}3$ (dixièmes et dixièmes), $250{,}0 \pm 0{,}2$ (le zéro des dixièmes est utile), $(1{,}52 \pm 0{,}04) \times 10^{3}$ (centièmes et centièmes, puissance de dix en facteur commun) (figure).
3. **Incorrectes** : $12{,}43 \pm 0{,}3$ garde un chiffre noyé dans l'incertitude ; $4{,}51 \pm 0{,}12$ donne deux chiffres significatifs à l'incertitude ($4{,}5 \pm 0{,}1$ V).

::: resultat
Correctes : $v = 12{,}4 \pm 0{,}3\ \text{m}\cdot\text{s}^{-1}$, $m = 250{,}0 \pm 0{,}2$ g et $d = (1{,}52 \pm 0{,}04) \times 10^{3}$ m.
:::

::: attention Erreur fréquente
Supprimer le zéro de $250{,}0$ : il indique que la valeur est connue au dixième près, comme l'incertitude.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : comparer et programmer
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La masse volumique de l'eau",
        "partie": _P[4],
        "enonce": r"Un élève mesure la masse volumique de l'eau à $20$ °C : $\rho = 1{,}012$ g/mL avec $u(\rho) = 0{,}006$ g/mL. La valeur de référence est $0{,}998$ g/mL. Que conclure ? " + _Z,
        "choix": [
            r"$z \approx 0{,}43$ : le résultat est compatible avec la référence",
            r"$z \approx 2{,}3$ : le résultat est compatible avec la référence",
            r"$z \approx 2{,}3$ : le résultat n'est pas compatible avec la référence",
            r"$z \approx 0{,}014$ : le résultat est compatible avec la référence",
        ],
        "bonne": 2,
        "explication": r"""1. **Écart** : $|1{,}012 - 0{,}998| = 0{,}014$ g/mL, toujours positif.
2. **Écart normalisé** : $z = \dfrac{0{,}014}{0{,}006} = 2{,}3$, sans unité (figure).
3. **Conclusion** : $z > 2$ : le résultat n'est pas compatible ; il faut chercher une erreur systématique (balance mal tarée, lecture du volume…).

::: resultat
$z \approx 2{,}3 > 2$ : résultat non compatible avec la référence.
:::

::: attention Erreur fréquente
Juger sur l'écart seul ($0{,}014$, « très petit ») ou inverser la fraction ($\dfrac{0{,}006}{0{,}014} = 0{,}43$) : on divise toujours l'écart par l'incertitude-type.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La capacité thermique massique de l'eau",
        "partie": _P[4],
        "enonce": r"Deux groupes mesurent la capacité thermique massique de l'eau, dont la valeur de référence est $4{,}18\ \text{kJ}\cdot\text{kg}^{-1}\cdot\text{°C}^{-1}$. Groupe A : $4{,}05 \pm 0{,}08$ ; groupe B : $4{,}12 \pm 0{,}02$ (même unité). Le résultat du groupe B, plus proche de la référence, est compatible avec elle, contrairement à celui du groupe A. " + _Z,
        "reponse": False,
        "explication": r"""1. **Groupe A** : $z_A = \dfrac{|4{,}05 - 4{,}18|}{0{,}08} = \dfrac{0{,}13}{0{,}08} = 1{,}6 \leq 2$ : compatible.
2. **Groupe B** : $z_B = \dfrac{|4{,}12 - 4{,}18|}{0{,}02} = \dfrac{0{,}06}{0{,}02} = 3{,}0 > 2$ : non compatible (figure).
3. **Conclusion** : c'est l'inverse de l'affirmation ; le groupe B est précis, mais un décalage subsiste, signe probable d'une erreur systématique (pertes thermiques…).

::: resultat
Faux : le groupe A est compatible ($z = 1{,}6$), le groupe B ne l'est pas ($z = 3{,}0$).
:::

::: attention Erreur fréquente
Comparer les écarts sans tenir compte des incertitudes : un écart de $0{,}06$ peut être trop grand pour une mesure très précise.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La distance focale d'une lentille",
        "partie": _P[5],
        "enonce": r"""Huit mesures de la distance focale d'une lentille, en centimètres, sont exploitées par ce programme. Quel nombre affiche-t-il ?

```python
from math import sqrt
f = [25.3, 25.1, 25.6, 25.2,
     25.4, 25.5, 25.2, 25.3]
n = len(f)
m = sum(f) / n
s = 0
for x in f:
    s = s + (x - m)**2
sigma = sqrt(s / (n - 1))
print(round(sigma / sqrt(n), 2))
```""",
        "nature": "nombre",
        "reponses": ["0,06"],
        "acceptees": ["0,06"],
        "refusees": ["0,17", "0,02", "25,33", "0,16"],
        "tolerance": 0.004,
        "unite": "",
        "placeholder": "nombre affiché",
        "explication": r"""1. **Moyenne** : `m` $= \dfrac{202{,}6}{8} = 25{,}325$ cm.
2. **Écart-type** : la boucle additionne les carrés des écarts ($0{,}195$) ; `sigma` $= \sqrt{\dfrac{0{,}195}{7}} = 0{,}167$ cm (figure).
3. **Affichage** : `sigma / sqrt(n)` est l'incertitude-type de type A : $\dfrac{0{,}167}{\sqrt{8}} = 0{,}059$, arrondie par `round` à $0{,}06$.

::: resultat
Le programme affiche $0{,}06$ (incertitude-type sur la moyenne, en cm).
:::

::: attention Erreur fréquente
S'arrêter à l'écart-type ($0{,}17$) : la dernière ligne le divise encore par $\sqrt{n}$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire des expressions Python",
        "partie": _P[5],
        "enonce": r"Dans un programme, `L` est la liste des $n$ mesures, `m` leur moyenne, `s` la somme des carrés des écarts à la moyenne, `sigma` l'écart-type, `u` l'incertitude-type et `ref` la valeur de référence. Associer chaque expression à ce qu'elle calcule.",
        "gauche": ["`sum(L) / len(L)`", "`sqrt(s / (n - 1))`", "`sigma / sqrt(n)`", "`abs(m - ref) / u`"],
        "droite": [
            "La moyenne de la série",
            r"L'écart-type $\sigma$",
            "L'incertitude-type de type A",
            r"L'écart normalisé $z$",
        ],
        "explication": r"""1. **Moyenne** : `sum(L)` additionne les mesures et `len(L)` les compte.
2. **Écart-type** : on divise la somme des carrés des écarts par $n - 1$, puis on prend la racine (figure).
3. **Incertitude-type** : `sigma / sqrt(n)` applique $u(\bar{x}) = \dfrac{\sigma}{\sqrt{n}}$.
4. **Écart normalisé** : `abs` donne la valeur absolue de l'écart, que l'on divise par `u`.

::: resultat
Moyenne : `sum(L) / len(L)` ; écart-type : `sqrt(s / (n - 1))` ; incertitude-type : `sigma / sqrt(n)` ; écart normalisé : `abs(m - ref) / u`.
:::

::: attention Erreur fréquente
Confondre `sqrt(s / (n - 1))` et `sigma / sqrt(n)` : la première mesure la dispersion des mesures, la seconde la précision de leur moyenne.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Quatre groupes et le cuivre",
        "partie": _P[4],
        "enonce": r"""Quatre groupes ont mesuré la masse volumique du cuivre (référence : $8{,}96$ g/cm³). Chaque couple contient un résultat et son incertitude-type.

```python
ref = 8.96
res = [(8.90, 0.04), (9.12, 0.05),
       (8.95, 0.01), (8.70, 0.20)]
for m, u in res:
    z = abs(m - ref) / u
    print(round(z, 1), z <= 2)
```

Il affiche `1.5 True`, `3.2 False`, `1.0 True` et `1.3 True`. Cocher les affirmations justes.""",
        "choix": [
            "Trois groupes sur quatre ont un résultat compatible avec la référence",
            "Le groupe 4, le plus éloigné de la référence, a un résultat non compatible",
            "Le groupe 2 doit chercher une erreur systématique dans son protocole",
            "La variable z n'a pas d'unité",
            "Le programme affiche True quand l'écart dépasse deux incertitudes-types",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le test** : `z <= 2` vaut `True` quand l'écart est **au plus** deux incertitudes-types, c'est-à-dire quand le résultat est compatible : l'affirmation « `True` quand l'écart dépasse deux incertitudes-types » est fausse.
2. **Bilan** : `True` pour les groupes 1, 3 et 4 : trois résultats compatibles ; le groupe 2 ($z = 3{,}2$) doit examiner son protocole (figure).
3. **Groupe 4** : il est le plus loin ($0{,}26$ g/cm³), mais son incertitude est grande : $z = 1{,}3$, compatible.
4. **Unité** : $z$ est le quotient de deux grandeurs de même unité : il n'en a pas.

::: resultat
Justes : trois groupes compatibles, erreur systématique à chercher pour le groupe 2, $z$ sans unité.
:::

::: attention Erreur fréquente
Penser que le résultat le plus éloigné est forcément le « plus faux » : c'est $z$, l'écart rapporté à l'incertitude, qui décide.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Erreurs et séries de mesures",
        "intro": "Une règle cassée, un GPS de randonnée, la tension d'une pile, l'histogramme d'une résistance, deux méthodes pour une vitesse.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Incertitude-type et écriture d'un résultat",
        "intro": "Une balance de cuisine, une hausse de température, la vidange d'une bouteille, l'huile d'olive, cinq comptes rendus.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Comparer et programmer",
        "intro": "La masse volumique de l'eau, deux groupes et une référence, la focale d'une lentille, des expressions Python, quatre groupes et le cuivre.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
