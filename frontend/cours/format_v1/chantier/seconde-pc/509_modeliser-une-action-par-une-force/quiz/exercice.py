# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Modéliser une action par une force » (physique-chimie Seconde, notion 509).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Une sonde de 450 kg descend sous parachute puis se pose sur Titan (M = 1,35e23 kg ; R = 2,57e6 m) :
F = G M m / R² ≈ 613 N ; g ≈ 1,36 N/kg ; actions réciproques ; suspentes et sol ; échelle 1 cm pour 200 N ;
d = 2R → F / 4 ; programme Python (g puis poids de 450 et 900 kg). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les actions mécaniques",
    "Modéliser une action par une force",
    "Le principe des actions réciproques",
    "L’interaction gravitationnelle",
    "Le poids",
    "La force exercée par un support ou par un fil",
]
_I, _II, _III, _IV, _V, _VI = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une sonde se pose sur Titan",
    "intro": "Une épreuve en 8 questions : actions, forces, actions réciproques, gravitation, poids, actions d'un fil et du sol, et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V, _VI],
    "contexte": r"""Une sonde de $450$ kg doit se poser sur Titan, la plus grosse lune de Saturne. Elle traverse d'abord l'atmosphère de Titan, suspendue à un parachute par des suspentes, puis se pose sur un sol horizontal, où elle reste immobile (figure).

Données : $G = 6{,}67 \times 10^{-11}$ N·m²·kg⁻² ; masse de Titan : $M = 1{,}35 \times 10^{23}$ kg ; rayon de Titan : $R = 2{,}57 \times 10^{6}$ m ; sur Terre, $g = 9{,}8$ N/kg.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une action à distance",
            "partie": _I,
            "enonce": r"Pendant la descente sous le parachute, plusieurs actions s'exercent sur la sonde. Laquelle est une action à distance ?",
            "choix": [
                "l'attraction de Titan",
                "l'action des suspentes du parachute",
                "l'action de l'atmosphère de Titan",
                "l'action du sol, après l'atterrissage",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer les contacts** : les suspentes et l'atmosphère touchent la sonde pendant la descente ; le sol la touche après l'atterrissage : ce sont des actions de contact (figure).
2. **Sans contact** : Titan attire la sonde bien avant qu'elle touche le sol : c'est une action à distance.
3. **Conclure** : dans le diagramme objet-interactions, seul le trait vers Titan est en tirets.

::: resultat
L'attraction de Titan.
:::

::: attention Erreur fréquente
Croire que l'atmosphère agit à distance parce qu'on ne la voit pas : le gaz touche la sonde sur toute sa surface ; son action est une action de contact.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Où s'applique le poids ?",
            "partie": _II,
            "enonce": r"Une fois posée, la sonde subit son poids. Cette force s'applique au point de contact entre les pieds de la sonde et le sol.",
            "reponse": False,
            "explication": r"""1. **Le point d'application** : le poids s'exerce sur toute la matière de la sonde ; on le modélise par une force appliquée en son centre de gravité G (figure).
2. **Les pieds** : au contact entre les pieds et le sol s'applique une autre force, celle exercée par le sol.
3. **Conclure** : l'affirmation est fausse ; le poids part de G, verticalement, vers le bas.

::: resultat
Faux : le poids s'applique au centre de gravité G de la sonde, pas au contact avec le sol.
:::

::: attention Erreur fréquente
Faire partir le poids du sol parce que la sonde « appuie » sur lui : c'est la force exercée par la sonde sur le sol qui s'applique là, et elle s'exerce sur le sol, pas sur la sonde.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'attraction de Titan",
            "partie": _IV,
            "enonce": r"Calculer la norme de la force gravitationnelle exercée par Titan sur la sonde posée à sa surface, en N.",
            "nature": "nombre",
            "reponses": ["613"],
            "acceptees": ["613", "614", "610", "6,1×10^2"],
            "refusees": ["1,6×10^9", "4410", "1,36"],
            "tolerance": 5,
            "unite": "N",
            "placeholder": "force",
            "explication": r"""1. **La distance** : la sonde est posée à la surface ; la distance entre les centres vaut le rayon de Titan, $d = R = 2{,}57 \times 10^{6}$ m (figure).
2. **Calculer** : $F = G\,\dfrac{M\,m}{R^2} = 6{,}67 \times 10^{-11} \times \dfrac{1{,}35 \times 10^{23} \times 450}{(2{,}57 \times 10^{6})^2}$.
3. **Le résultat** : $R^2 \approx 6{,}60 \times 10^{12}$ m², d'où $F \approx 613$ N.

::: resultat
$F \approx 613$ N, soit environ $6{,}1 \times 10^{2}$ N.
:::

::: attention Erreur fréquente
Oublier d'élever le rayon au carré : on trouverait $1{,}6 \times 10^{9}$ N, des millions de fois trop ; la distance est toujours au carré dans la loi de gravitation.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La pesanteur sur Titan",
            "partie": _V,
            "enonce": r"À la surface, le poids de la sonde est égal à la force gravitationnelle exercée par Titan. En déduire l'intensité de la pesanteur $g$ sur Titan, en N/kg.",
            "nature": "nombre",
            "reponses": ["1,36"],
            "acceptees": ["1,36", "1,4", "1,363"],
            "refusees": ["9,8", "0,73", "613"],
            "tolerance": 0.05,
            "unite": "N/kg",
            "placeholder": "intensité",
            "explication": r"""1. **L'égalité** : $P = m\,g$ et $P = F \approx 613$ N (figure).
2. **Calculer** : $g = \dfrac{P}{m} = \dfrac{613}{450} \approx 1{,}36$ N/kg.
3. **Comparer** : $\dfrac{9{,}8}{1{,}36} \approx 7$ : sur Titan, la sonde pèse environ $7$ fois moins que sur Terre, mais sa masse reste $450$ kg.

::: resultat
$g \approx 1{,}36$ N/kg.
:::

::: attention Erreur fréquente
Diviser la masse par le poids : $\dfrac{450}{613} \approx 0{,}73$ ; l'intensité de la pesanteur est un poids par kilogramme, $g = \dfrac{P}{m}$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La sonde attire Titan",
            "partie": _III,
            "enonce": r"La sonde exerce-t-elle, elle aussi, une force sur Titan ?",
            "choix": [
                r"Oui : une force d'environ $613$ N, appliquée au centre de Titan, dirigée vers la sonde.",
                "Non : un objet aussi petit ne peut pas attirer une lune.",
                "Oui, mais beaucoup plus faible que celle exercée par Titan sur la sonde.",
                r"Oui : une force d'environ $613$ N, appliquée à la sonde, dirigée vers le centre de Titan.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le principe des actions réciproques** : si Titan exerce une force sur la sonde, la sonde exerce sur Titan une force de même direction, de même norme et de sens opposé (figure).
2. **Les caractéristiques** : norme $613$ N ; appliquée au centre de Titan ; dirigée de Titan vers la sonde.
3. **L'effet** : la masse de Titan est immense ; cette force ne modifie pas son mouvement de façon mesurable, mais elle existe.

::: resultat
Oui : une force d'environ $613$ N, appliquée au centre de Titan, dirigée vers la sonde.
:::

::: attention Erreur fréquente
Placer cette force sur la sonde : la force exercée par la sonde sur Titan s'applique à Titan ; celle qui s'applique à la sonde est la force exercée par Titan.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Suspentes, sol et poids",
            "partie": _VI,
            "enonce": r"On étudie les forces exercées sur la sonde pendant la descente, puis une fois posée et immobile. Le poids est représenté avec l'échelle $1$ cm pour $200$ N. Cocher les affirmations vraies.",
            "choix": [
                "Pendant la descente, chaque suspente exerce sur la sonde une force dirigée le long de la suspente, vers le parachute.",
                r"Posée et immobile, la sonde subit de la part du sol une force verticale, vers le haut, d'environ $613$ N.",
                "La force exercée par le sol et le poids de la sonde sont deux forces réciproques.",
                r"La flèche du poids mesure environ $3{,}1$ cm.",
                "La force exercée par une suspente s'applique au centre de gravité de la sonde.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Les suspentes** : un fil tendu tire l'objet le long du fil, depuis le point d'attache, vers le fil : vers le parachute (vrai) ; pas depuis G (faux) (figure).
2. **Le sol** : la sonde immobile subit son poids et la force du sol ; cette force est verticale, vers le haut, de même norme que le poids, environ $613$ N (vrai) ; la flèche du poids mesure $\dfrac{613}{200} \approx 3{,}1$ cm (vrai).
3. **Pas réciproques** : le poids est exercé par Titan, la force du sol par le sol ; deux forces réciproques sont exercées par deux objets l'un sur l'autre (faux).

::: resultat
Vraies : chaque suspente tire le long de la suspente, vers le parachute ; le sol exerce une force verticale, vers le haut, d'environ $613$ N ; la flèche du poids mesure environ $3{,}1$ cm.
:::

::: attention Erreur fréquente
Croire que le poids et la force du sol sont réciproques parce qu'ils sont opposés : ils s'exercent sur le même objet, la sonde ; la force réciproque de la force du sol est la force exercée par la sonde sur le sol.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Pendant la descente",
            "partie": _IV,
            "enonce": r"Cocher les affirmations vraies sur la force gravitationnelle exercée par Titan sur la sonde.",
            "choix": [
                r"À une altitude égale au rayon de Titan, cette force serait divisée par $4$.",
                "Cette force ne dépend pas de la masse de la sonde.",
                "Une sonde deux fois plus massive subirait une force deux fois plus grande.",
                r"Dans le calcul, $d$ est la distance entre la sonde et la surface de Titan.",
                r"L'intensité $g$ de la pesanteur sur Titan ne dépend pas de la masse de la sonde.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La distance** : à une altitude égale à $R$, la sonde est à $d = 2R$ du centre ; la force est divisée par $2^2 = 4$ (vrai) ; $d$ se mesure toujours entre les centres (faux) (figure).
2. **La masse** : $F = G\,\dfrac{M\,m}{d^2}$ est proportionnelle à $m$ : elle double si la masse double (vrai), elle dépend donc de $m$ (faux).
3. **L'intensité de la pesanteur** : $g = \dfrac{F}{m} = G\,\dfrac{M}{R^2}$ : la masse de la sonde disparaît (vrai).

::: resultat
Vraies : la force serait divisée par $4$ à une altitude égale au rayon ; elle double pour une sonde deux fois plus massive ; $g$ ne dépend pas de la masse de la sonde.
:::

::: attention Erreur fréquente
Diviser la force par $2$ quand la distance double : la distance est au carré dans la loi ; doubler $d$ divise la force par $4$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le poids sur Titan en Python",
            "partie": _V,
            "enonce": r"""Le programme suivant calcule $g$ sur Titan, puis le poids, en N, de deux objets de $450$ kg et $900$ kg.

```python
G = 6.67e-11
M, R = 1.35e23, 2.57e6
g = G * M / R**2
for m in [450, 900]:
    print(m, round(m * g, 1))
```

Cocher les affirmations vraies.""",
            "choix": [
                "Le programme calcule $g$ une seule fois, avant la boucle.",
                "La première ligne affichée est `450 613.5`.",
                "Le poids affiché pour $900$ kg est le double de celui affiché pour $450$ kg.",
                "Les nombres `613.5` et `1227.0` sont des masses en kilogrammes.",
                "En remplaçant `R**2` par `R`, on obtiendrait la même valeur de $g$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Le calcul de $g$** : la ligne `g = G * M / R**2` est écrite avant la boucle : $g \approx 1{,}36$ N/kg est calculé une seule fois (vrai) ; sans le carré, on trouverait une valeur fausse, environ $3{,}5 \times 10^{6}$ (faux) (figure).
2. **Les affichages** : `450 613.5`, puis `900 1227.0` (vrai) ; $1\,227{,}0 = 2 \times 613{,}5$ : le poids est proportionnel à la masse (vrai).
3. **Les unités** : `m * g` est un poids, en newtons, pas une masse (faux).

::: resultat
Vraies : $g$ est calculé une seule fois, avant la boucle ; la première ligne affichée est `450 613.5` ; le poids affiché pour $900$ kg est le double de celui pour $450$ kg.
:::

::: attention Erreur fréquente
Écrire `R**2` en oubliant les parenthèses dans une expression comme `G * M / R + h**2` : la puissance ne porte que sur le nombre qui la précède ; pour une altitude, il faut `(R + h)**2`.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
