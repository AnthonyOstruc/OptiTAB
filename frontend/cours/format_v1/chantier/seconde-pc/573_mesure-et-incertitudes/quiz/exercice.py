# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Mesure et incertitudes » (physique-chimie Seconde, notion 573).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La période d'un pendule de démonstration : dix élèves chronomètrent à la main dix oscillations ; moyenne 15,59 s,
étendue 0,57 s, σ = 0,182 s, u = 0,058 s ; période T = 1,559 ± 0,006 s, en accord avec la valeur du fabricant
1,55 s (écart 0,009 s, soit 1,5 u) ; programme Python ; effet du nombre de mesures et du protocole.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Pourquoi une mesure varie",
    "Exploiter une série de mesures",
    "L’incertitude-type",
    "Écrire un résultat de mesure",
    "Comparer à une valeur de référence",
    "Exploiter une série avec Python",
]
_VAR, _SERIE, _INC, _ECR, _COMP, _PY = PARTIES

DUREES = [15.65, 15.35, 15.86, 15.49, 15.74, 15.60, 15.29, 15.79, 15.54, 15.59]

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la période d'un pendule",
    "intro": "Une épreuve en 8 questions : protocole, étendue et moyenne, incertitude-type, écriture du résultat, comparaison à la valeur du fabricant et programme Python.",
    "duree": 25,
    "parties": [_VAR, _SERIE, _INC, _ECR, _COMP, _PY],
    "contexte": r"""Le fabricant d'un pendule de démonstration annonce une période $T = 1{,}55$ s : c'est la durée d'une oscillation complète, un aller et un retour (figure).

Pour la vérifier, dix élèves chronomètrent chacun, à la main, la durée de dix oscillations successives. Ils obtiennent, en secondes :

$15{,}65$ ; $15{,}35$ ; $15{,}86$ ; $15{,}49$ ; $15{,}74$ ; $15{,}60$ ; $15{,}29$ ; $15{,}79$ ; $15{,}54$ ; $15{,}59$.

Pour cette série, la calculatrice donne un écart-type $\sigma = 0{,}182$ s.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le protocole",
            "partie": _VAR,
            "enonce": r"Pourquoi les élèves chronomètrent-ils dix oscillations plutôt qu'une seule ?",
            "choix": [
                "l'erreur due au temps de réaction, au départ et à l'arrivée, est partagée entre dix périodes",
                "le pendule oscille plus régulièrement après plusieurs oscillations",
                "une seule oscillation dure trop longtemps pour un chronomètre",
                "la période change à chaque oscillation, il faut donc en faire la moyenne",
            ],
            "bonne": 0,
            "explication": r"""1. **Le temps de réaction** : à chaque mesure, l'élève déclenche puis arrête le chronomètre avec un léger retard, qui change d'un essai à l'autre (figure).
2. **Sur dix oscillations** : ce retard pèse sur une durée dix fois plus longue ; une fois la durée divisée par dix, son effet sur la période est dix fois plus petit.
3. **Un meilleur protocole** : comme peser cent grains plutôt qu'un seul, on gagne en précision sans changer d'instrument.

::: resultat
L'erreur due au temps de réaction est partagée entre dix périodes.
:::

::: attention Erreur fréquente
Croire qu'une seule mesure soignée suffit : le temps de réaction, de l'ordre du dixième de seconde, n'est pas négligeable devant une période de $1{,}55$ s.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'étendue de la série",
            "partie": _SERIE,
            "enonce": r"L'étendue de la série des dix durées vaut $0{,}57$ s.",
            "reponse": True,
            "explication": r"""1. **L'étendue** : c'est l'écart entre la plus grande et la plus petite valeur de la série (figure).
2. **Repérer** : la plus grande durée est $15{,}86$ s, la plus petite $15{,}29$ s.
3. **Calculer** : $15{,}86 - 15{,}29 = 0{,}57$ s : l'affirmation est vraie.

::: resultat
Vrai : l'étendue vaut $0{,}57$ s.
:::

::: attention Erreur fréquente
Prendre la première et la dernière valeur de la liste : il faut chercher la plus grande et la plus petite valeur.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La durée moyenne",
            "partie": _SERIE,
            "enonce": r"Calculer la durée moyenne $\bar{d}$ des dix chronométrages, en secondes.",
            "nature": "nombre",
            "reponses": ["15,59"],
            "acceptees": ["15,59", "15,590"],
            "refusees": ["155,9", "1,559", "0,57"],
            "tolerance": 0.005,
            "unite": "s",
            "placeholder": "durée moyenne",
            "explication": r"""1. **Additionner** : la somme des dix durées vaut $155{,}90$ s (figure).
2. **Diviser par le nombre de mesures** : $\bar{d} = \dfrac{155{,}90}{10} = 15{,}59$ s.
3. **Contrôler** : la moyenne est bien au milieu des valeurs, entre $15{,}29$ s et $15{,}86$ s.

::: resultat
$\bar{d} = 15{,}59$ s.
:::

::: attention Erreur fréquente
Diviser une seconde fois par dix : $1{,}559$ s est la période, alors qu'on demande ici la durée moyenne de dix oscillations.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'incertitude-type",
            "partie": _INC,
            "enonce": r"Avec $\sigma = 0{,}182$ s, l'incertitude-type sur la durée moyenne de dix oscillations vaut :",
            "choix": [
                r"$0{,}058$ s",
                r"$0{,}0182$ s",
                r"$0{,}182$ s",
                r"$0{,}57$ s",
            ],
            "bonne": 0,
            "explication": r"""1. **La formule** : pour $n$ mesures indépendantes d'écart-type $\sigma$, $u = \dfrac{\sigma}{\sqrt{n}}$ (figure).
2. **Calculer** : $u = \dfrac{0{,}182}{\sqrt{10}} \approx 0{,}058$ s.
3. **Interpréter** : une mesure isolée s'écarte typiquement de $0{,}182$ s de la moyenne ; la moyenne des dix est connue environ trois fois mieux, car $\sqrt{10} \approx 3{,}2$.

::: resultat
$u \approx 0{,}058$ s.
:::

::: attention Erreur fréquente
Diviser par $n = 10$ au lieu de $\sqrt{10}$ ($0{,}0182$ s), oublier de diviser ($0{,}182$ s), ou confondre l'incertitude-type avec l'étendue ($0{,}57$ s).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Écrire la période",
            "partie": _ECR,
            "enonce": r"Ranger dans l'ordre les étapes qui mènent au résultat de la mesure de la période $T$.",
            "etapes": [
                r"lire la moyenne et l'incertitude-type des dix durées : $15{,}59$ s et $0{,}058$ s",
                r"diviser les deux par dix : $\bar{T} = 1{,}559$ s et $u = 0{,}0058$ s",
                r"arrondir $u$ à un chiffre significatif : $0{,}006$ s",
                r"arrondir $\bar{T}$ à la même position, le millième",
                r"écrire $T = 1{,}559 \pm 0{,}006$ s",
            ],
            "explication": r"""1. **Passer à une période** : la durée de dix oscillations et son incertitude-type se divisent toutes les deux par dix : $\bar{T} = 1{,}559$ s et $u = 0{,}0058$ s (figure).
2. **Arrondir l'incertitude** : un seul chiffre significatif, $u = 0{,}006$ s, au millième.
3. **Arrondir la valeur à la même position** puis écrire avec l'unité : $T = 1{,}559 \pm 0{,}006$ s.

::: resultat
Lire → diviser par dix → arrondir $u$ → arrondir $\bar{T}$ au millième → écrire $T = 1{,}559 \pm 0{,}006$ s.
:::

::: attention Erreur fréquente
Arrondir la valeur avant l'incertitude : c'est le chiffre significatif de $u$ qui fixe la position où s'arrête la valeur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Comparer à la valeur du fabricant",
            "partie": _COMP,
            "enonce": r"On compare le résultat $T = 1{,}559 \pm 0{,}006$ s à la valeur annoncée par le fabricant, $1{,}55$ s. Cocher les affirmations vraies.",
            "choix": [
                r"L'écart entre le résultat et la valeur du fabricant vaut $0{,}009$ s.",
                "Cet écart vaut une fois et demie l'incertitude-type : le résultat est en accord avec la valeur du fabricant.",
                r"Le résultat est en désaccord, car $1{,}559$ s n'est pas égal à $1{,}55$ s.",
                "Un élève qui arrêterait toujours son chronomètre en retard obtiendrait des durées décalées, même en multipliant les mesures.",
                "Plus l'incertitude-type est petite, plus le résultat est forcément proche de la valeur de référence.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **L'écart** : $1{,}559 - 1{,}55 = 0{,}009$ s (vrai) (figure).
2. **Le comparer à $u$** : $\dfrac{0{,}009}{0{,}006} = 1{,}5$ : la référence est à moins de deux incertitudes-types, le résultat est en accord (vrai) ; un résultat n'est jamais exactement égal à la référence (faux).
3. **Précis n'est pas juste** : une erreur toujours dans le même sens décale toutes les durées, et la répétition ne la corrige pas (vrai) ; une petite incertitude-type ne garantit donc pas d'être proche de la référence (faux).

::: resultat
Vraies : l'écart vaut $0{,}009$ s ; il vaut une fois et demie l'incertitude-type, le résultat est en accord ; un retard toujours dans le même sens décale les durées, même avec plus de mesures.
:::

::: attention Erreur fréquente
Exiger l'égalité exacte avec la référence : on juge l'accord en comparant l'écart à l'incertitude-type.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le programme Python",
            "partie": _PY,
            "enonce": r"""Un élève exploite les dix durées avec le programme suivant.

```python
from math import sqrt
d = [15.65, 15.35, 15.86, 15.49,
     15.74, 15.60, 15.29, 15.79,
     15.54, 15.59]
n = len(d)
m = sum(d) / n
somme = 0
for x in d:
    somme = somme + (x - m)**2
s = sqrt(somme / (n - 1))
u = s / sqrt(n)
T = m / 10
uT = u / 10
print(round(T, 4), round(uT, 4))
```

Cocher les affirmations vraies.""",
            "choix": [
                "La variable n vaut 10.",
                "Le programme affiche 1.559 0.0058.",
                r"Le programme divise la somme des carrés des écarts par $n$, et non par $n - 1$.",
                "La variable u est l'incertitude-type sur la moyenne des dix durées.",
                r"On peut recopier tel quel le résultat affiché : $T = 1{,}559 \pm 0{,}0058$ s.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Les variables** : `n = len(d)` vaut $10$ (vrai) ; `s` est l'écart-type, calculé en divisant par `n - 1` (faux) ; `u = s / sqrt(n)` est l'incertitude-type sur la moyenne (vrai) (figure).
2. **L'affichage** : `T` et `uT` sont la moyenne et l'incertitude-type divisées par dix ; le programme affiche `1.559 0.0058` (vrai).
3. **Écrire le résultat** : Python n'arrondit pas comme le physicien ; on garde un seul chiffre significatif pour $u$ : $T = 1{,}559 \pm 0{,}006$ s, et non $\pm\,0{,}0058$ s (faux).

::: resultat
Vraies : n vaut 10 ; le programme affiche 1.559 0.0058 ; u est l'incertitude-type sur la moyenne des dix durées.
:::

::: attention Erreur fréquente
Recopier tous les chiffres affichés par Python : l'incertitude-type ne garde qu'un chiffre significatif, et la valeur s'arrête à la même position.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une incertitude deux fois plus petite",
            "partie": _INC,
            "enonce": r"La classe veut obtenir une incertitude-type deux fois plus petite sur la période. Cocher les affirmations vraies.",
            "choix": [
                r"Il faut environ $40$ mesures au lieu de $10$.",
                "Il suffit de doubler le nombre de mesures.",
                r"Chronométrer $20$ oscillations au lieu de $10$ à chaque mesure diviserait l'incertitude-type sur la période par environ deux.",
                "Une fourche optique reliée à un chronomètre électronique réduirait la dispersion des mesures.",
                "Faire plus de mesures corrige aussi une erreur toujours commise dans le même sens.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Le nombre de mesures** : $u = \dfrac{\sigma}{\sqrt{n}}$ ; pour diviser $u$ par $2$, il faut multiplier $\sqrt{n}$ par $2$, donc $n$ par $4$ : $40$ mesures (vrai) ; doubler $n$ ne divise $u$ que par $\sqrt{2} \approx 1{,}4$ (faux) (figure).
2. **Le protocole et l'instrument** : la dispersion vient surtout du temps de réaction, à peu près le même pour $10$ ou $20$ oscillations ; divisée par $20$ au lieu de $10$, l'incertitude sur une période est environ deux fois plus petite (vrai). Une fourche optique supprime le temps de réaction (vrai).
3. **Les limites** : une erreur toujours dans le même sens n'est pas corrigée par la répétition ; il faut changer le protocole ou l'instrument (faux).

::: resultat
Vraies : il faut environ $40$ mesures au lieu de $10$ ; chronométrer $20$ oscillations divise l'incertitude-type sur la période par environ deux ; une fourche optique réduit la dispersion.
:::

::: attention Erreur fréquente
Croire que deux fois plus de mesures divisent l'incertitude-type par deux : il en faut quatre fois plus, car $\sqrt{4} = 2$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
