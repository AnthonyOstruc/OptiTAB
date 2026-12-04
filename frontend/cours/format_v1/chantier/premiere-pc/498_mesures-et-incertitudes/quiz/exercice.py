# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Mesures et incertitudes » (notion 498).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Une statuette en argent massif ? Six pesées (125,3 ; 125,6 ; 125,4 ; 125,8 ; 125,5 ; 125,4 g), volume par
déplacement d'eau dans une éprouvette graduée de 0,5 mL en 0,5 mL (50,0 → 62,0 mL). Bulle d'air (erreur
systématique), moyenne 125,5 g, u(m) = 0,07 g (type A), u(V) = 0,2 mL (type B puis différence), incertitudes
relatives et u(ρ), écriture ρ = 10,5 ± 0,2 g/cm³, comparaison à l'argent (10,5) et au maillechort (8,7),
programme Python et valeur aberrante. Vérifications : verif_quiz.py.
"""

_I = "Pourquoi une mesure varie"
_II = "Exploiter une série de mesures"
_III = "L’incertitude-type"
_IV = "Écrire un résultat de mesure"
_V = "Comparer à une valeur de référence"
_VI = "Exploiter une série avec Python"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une statuette en argent massif ?",
    "intro": "Une épreuve en 8 questions : erreur systématique, moyenne, incertitudes de type A et B, incertitude composée, écriture du résultat, comparaison à deux références, programme Python.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _V, _VI],
    "contexte": r"""Un antiquaire veut savoir si une petite statuette est en argent massif. Six groupes d'élèves la pèsent, chacun avec une balance différente ; ils trouvent, en grammes : $125{,}3$ ; $125{,}6$ ; $125{,}4$ ; $125{,}8$ ; $125{,}5$ ; $125{,}4$. Pour mesurer son volume, on la plonge dans une éprouvette graduée de $0{,}5$ mL en $0{,}5$ mL, contenant de l'eau : le niveau passe de $V_1 = 50{,}0$ mL à $V_2 = 62{,}0$ mL (figure). La masse volumique de la statuette est $\rho = \dfrac{m}{V}$.

Données : $1$ mL $= 1$ cm³ ; masses volumiques de référence : argent $10{,}5$ g/cm³, maillechort (alliage d'imitation) $8{,}7$ g/cm³.
Formules : lecture d'une graduation : $u = \dfrac{\text{graduation}}{\sqrt{12}}$ ; différence : $u(V) = \sqrt{u(V_1)^{2} + u(V_2)^{2}}$ ; quotient : $\dfrac{u(\rho)}{\rho} = \sqrt{\left(\dfrac{u(m)}{m}\right)^{2} + \left(\dfrac{u(V)}{V}\right)^{2}}$ ; écart normalisé $z = \dfrac{|x - x_{\text{réf}}|}{u(x)}$, compatible si $z \leq 2$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une bulle d'air",
            "partie": _I,
            "enonce": r"Lors de la mesure du volume, une bulle d'air reste accrochée sous la statuette. Quel est l'effet de cette bulle ?",
            "choix": [
                "Une erreur aléatoire : la masse volumique trouvée est plus dispersée",
                "Une erreur systématique : le volume lu est trop grand, la masse volumique trouvée trop petite",
                "Une erreur systématique : le volume lu est trop petit, la masse volumique trouvée trop grande",
                "Aucun effet, car l'air est très léger",
            ],
            "bonne": 1,
            "explication": r"""1. **Effet sur le niveau** : la bulle occupe un volume sous l'eau ; le niveau monte de la statuette **plus** la bulle : $V_2$ est trop grand (figure).
2. **Effet sur $\rho$** : $\rho = \dfrac{m}{V}$ ; avec un volume trop grand, la masse volumique calculée est trop petite.
3. **Nature de l'erreur** : si la bulle reste à chaque mesure, toutes les mesures sont décalées dans le même sens : erreur systématique.

::: resultat
Erreur systématique : volume trop grand, masse volumique sous-estimée.
:::

::: attention Erreur fréquente
Penser que la légèreté de l'air rend la bulle sans effet : ce n'est pas sa masse qui compte ici, mais le volume d'eau qu'elle déplace.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "La masse moyenne",
            "partie": _II,
            "enonce": r"Calculer, en grammes, la moyenne $\bar{m}$ des six pesées.",
            "nature": "nombre",
            "reponses": ["125,5"],
            "acceptees": ["125,5", "125,50"],
            "refusees": ["150,6", "125,55", "125,4", "753"],
            "tolerance": 0.02,
            "unite": "g",
            "placeholder": "masse moyenne",
            "explication": r"""1. **Somme** : $125{,}3 + 125{,}6 + 125{,}4 + 125{,}8 + 125{,}5 + 125{,}4 = 753{,}0$ g.
2. **Division** par le nombre de pesées, $n = 6$ : $\bar{m} = \dfrac{753{,}0}{6} = 125{,}5$ g (figure).
3. **Contrôle** : la moyenne est bien au milieu des valeurs, entre $125{,}3$ et $125{,}8$ g.

::: resultat
$\bar{m} = 125{,}5$ g.
:::

::: attention Erreur fréquente
Diviser par $5$ (on trouve $150{,}6$ g, hors de la série) ou prendre le milieu des deux valeurs extrêmes ($125{,}55$ g).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'incertitude-type sur la masse",
            "partie": _III,
            "enonce": r"La calculatrice donne, pour les six pesées, un écart-type $\sigma = 0{,}18$ g. Quelle est l'incertitude-type $u(m)$ sur la masse moyenne ?",
            "choix": [r"$0{,}18$ g", r"$0{,}07$ g", r"$0{,}03$ g", r"$0{,}05$ g"],
            "bonne": 1,
            "explication": r"""1. **Type A** : la masse retenue est la moyenne de $n = 6$ pesées indépendantes : $u(\bar{m}) = \dfrac{\sigma}{\sqrt{n}}$.
2. **Calcul** : $u(m) = \dfrac{0{,}18}{\sqrt{6}} = 0{,}073$ g, soit $0{,}07$ g avec un chiffre significatif (figure).
3. **Les autres valeurs** : $0{,}18$ g est l'écart-type lui-même ; $0{,}03$ g vient d'une division par $6$ ; $0{,}05$ g de la formule de lecture d'une graduation, qui ne s'applique pas à une série.

::: resultat
$u(m) \approx 0{,}07$ g.
:::

::: attention Erreur fréquente
Prendre l'écart-type pour l'incertitude sur la moyenne : $\sigma$ décrit la dispersion d'une pesée isolée, la moyenne de six pesées est plus précise.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'incertitude-type sur le volume",
            "partie": _III,
            "enonce": r"Le volume de la statuette est $V = V_2 - V_1 = 12{,}0$ mL. Calculer, en millilitres, son incertitude-type $u(V)$.",
            "nature": "nombre",
            "reponses": ["0,2"],
            "acceptees": ["0,2", "0,20", "0,204"],
            "refusees": ["0,29", "0,14", "0,5", "0,3"],
            "tolerance": 0.01,
            "unite": "mL",
            "placeholder": "incertitude-type",
            "explication": r"""1. **Chaque lecture (type B)** : une graduation vaut $0{,}5$ mL : $u(V_1) = u(V_2) = \dfrac{0{,}5}{\sqrt{12}} = 0{,}144$ mL.
2. **Différence** : $u(V) = \sqrt{0{,}144^{2} + 0{,}144^{2}} = 0{,}204$ mL (figure).
3. **Arrondi** : un chiffre significatif : $u(V) = 0{,}2$ mL.

::: resultat
$u(V) \approx 0{,}2$ mL.
:::

::: attention Erreur fréquente
Additionner les deux incertitudes ($0{,}29$ mL) ou n'en compter qu'une ($0{,}14$ mL) : le volume vient de **deux** lectures, dont on ajoute les carrés.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Incertitudes relatives",
            "partie": _III,
            "enonce": r"On retient $m = 125{,}5$ g avec $u(m) = 0{,}07$ g, et $V = 12{,}0$ mL avec $u(V) = 0{,}2$ mL ; d'où $\rho = 10{,}46$ g/cm³. Cocher les affirmations justes.",
            "choix": [
                r"L'incertitude relative sur la masse vaut environ $0{,}06\ \%$",
                r"L'incertitude relative sur le volume vaut environ $1{,}7\ \%$",
                "Pour mesurer la masse volumique plus précisément, il faut d'abord une balance plus précise",
                r"L'incertitude-type $u(\rho)$ vaut environ $0{,}2$ g/cm³",
                r"$\dfrac{u(\rho)}{\rho}$ s'obtient en additionnant les deux incertitudes relatives",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Incertitudes relatives** : $\dfrac{0{,}07}{125{,}5} = 0{,}056\ \%$ pour la masse ; $\dfrac{0{,}2}{12{,}0} = 1{,}7\ \%$ pour le volume (figure).
2. **Quotient** : on ajoute les **carrés** : $\dfrac{u(\rho)}{\rho} = \sqrt{0{,}00056^{2} + 0{,}017^{2}} = 1{,}7\ \%$, d'où $u(\rho) = 0{,}017 \times 10{,}46 = 0{,}18$ g/cm³, environ $0{,}2$ g/cm³.
3. **Ce qui limite la précision** : c'est le volume, trente fois moins précis que la masse ; une meilleure balance ne changerait presque rien, une éprouvette plus fine, si.

::: resultat
Justes : $0{,}06\ \%$ sur la masse, $1{,}7\ \%$ sur le volume, $u(\rho) \approx 0{,}2$ g/cm³.
:::

::: attention Erreur fréquente
Additionner les incertitudes relatives : la formule fournie ajoute leurs carrés ; et le terme le plus grand impose presque seul le résultat.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Écrire la masse volumique",
            "partie": _IV,
            "enonce": r"La calculatrice affiche $\rho = 10{,}458333$ g/cm³ et $u(\rho) = 0{,}1780$ g/cm³. Quelle écriture du résultat est correcte ?",
            "choix": [
                r"$\rho = 10{,}458333 \pm 0{,}1780$ g/cm³",
                r"$\rho = 10{,}5 \pm 0{,}2$ g/cm³",
                r"$\rho = 10{,}46 \pm 0{,}2$ g/cm³",
                r"$\rho = 10 \pm 0{,}2$ g/cm³",
            ],
            "bonne": 1,
            "explication": r"""1. **Incertitude** : un chiffre significatif : $0{,}1780 \to 0{,}2$ g/cm³, chiffre des dixièmes.
2. **Valeur** : arrondie au dixième, comme l'incertitude : $10{,}458333 \to 10{,}5$ g/cm³ (figure).
3. **Écriture** : $\rho = 10{,}5 \pm 0{,}2$ g/cm³ ; les autres écritures gardent trop de chiffres ($10{,}46$, $10{,}458333$) ou en perdent ($10$).

::: resultat
$\rho = 10{,}5 \pm 0{,}2$ g/cm³.
:::

::: attention Erreur fréquente
Recopier tous les chiffres de la calculatrice : au-delà du dixième, ils sont noyés dans l'incertitude et n'ont aucun sens.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Argent ou imitation ?",
            "partie": _V,
            "enonce": r"On compare le résultat aux masses volumiques de l'argent ($10{,}5$ g/cm³) et du maillechort ($8{,}7$ g/cm³). Que conclure ?",
            "choix": [
                r"Compatible avec l'argent ($z < 1$), pas avec le maillechort ($z > 2$)",
                "Compatible avec l'argent et avec le maillechort",
                "Compatible avec le maillechort seulement",
                "Compatible avec aucun des deux : un écart non nul suffit pour conclure",
            ],
            "bonne": 0,
            "explication": r"""1. **Argent** : $z = \dfrac{|10{,}46 - 10{,}5|}{0{,}18} = 0{,}2$ : bien inférieur à $2$, compatible.
2. **Maillechort** : $z = \dfrac{|10{,}46 - 8{,}7|}{0{,}18} = 9{,}8$ : très supérieur à $2$, non compatible (figure).
3. **Conclusion** : la mesure est en accord avec une statuette en argent massif et écarte le maillechort ; avec les valeurs arrondies ($10{,}5 \pm 0{,}2$), on trouve $z = 0$ et $z = 9$ : même conclusion.

::: resultat
Compatible avec l'argent, pas avec le maillechort.
:::

::: attention Erreur fréquente
Exiger une égalité parfaite avec la référence : une mesure n'est jamais exacte, on juge l'écart en le comparant à l'incertitude-type.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une septième pesée",
            "partie": _VI,
            "enonce": r"""Un septième groupe pèse la statuette sur une balance mal tarée et trouve $127{,}5$ g. On exploite la série avec et sans cette valeur.

```python
from math import sqrt
def bilan(L):
    n = len(L)
    m = sum(L) / n
    s = 0
    for x in L:
        s = s + (x - m)**2
    u = sqrt(s / (n - 1)) / sqrt(n)
    print(round(m, 2), round(u, 2))
M = [125.3, 125.6, 125.4,
     125.8, 125.5, 125.4]
bilan(M)
bilan(M + [127.5])
```

Il affiche `125.5 0.07` puis `125.79 0.29`. Quelle conclusion est juste ?""",
            "choix": [
                "La valeur aberrante ne change rien, car la moyenne varie de moins de 1 g",
                "La valeur aberrante déplace un peu la moyenne et multiplie l'incertitude-type par 4 environ",
                "Ajouter une mesure diminue toujours l'incertitude-type",
                "Le programme affiche l'écart-type de la série, pas l'incertitude-type",
            ],
            "bonne": 1,
            "explication": r"""1. **Le programme** : `sqrt(s / (n - 1))` est l'écart-type, divisé ensuite par `sqrt(n)` : `u` est bien l'incertitude-type de type A.
2. **Effet de $127{,}5$ g** : la moyenne passe de $125{,}5$ à $125{,}79$ g, et l'incertitude-type de $0{,}07$ à $0{,}29$ g, environ $4$ fois plus (figure).
3. **Que faire** : on ne supprime pas cette valeur sans raison ; ici la cause est connue (balance mal tarée), on peut l'écarter ou refaire la pesée.

::: resultat
La valeur aberrante déplace la moyenne et multiplie l'incertitude-type par $4$ environ.
:::

::: attention Erreur fréquente
Croire qu'une mesure de plus améliore toujours le résultat : une seule valeur aberrante augmente fortement l'écart-type, donc l'incertitude.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
