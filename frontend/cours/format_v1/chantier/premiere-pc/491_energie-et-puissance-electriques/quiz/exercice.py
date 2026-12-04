# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Énergie et puissance électriques » (notion 491).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Un robot tondeuse : batterie E = 24 V, r = 0,25 Ω, capacité 5,0 Ah ; moteur de lame traversé par 8,0 A, puissance
mécanique 132 W ; recharge par un chargeur de rendement 0,80 ; programme Python du coût annuel.
Vérifications : verif_quiz.py.
"""

_CO = "Le courant électrique"
_SR = "Modéliser une source réelle de tension"
_PE = "Puissance et énergie électriques"
_EJ = "L’effet Joule"
_BR = "Bilan de puissance et rendement"
_PY = "Calculer une consommation avec Python"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un robot tondeuse",
    "intro": "Une épreuve en 8 questions : porteurs de charge, capacité de la batterie, tension aux bornes, puissance et énergie, bilan de puissance, rendement, programme Python.",
    "duree": 30,
    "parties": [_CO, _SR, _PE, _EJ, _BR, _PY],
    "contexte": r"""Un robot tondeuse est alimenté par une batterie modélisée par une source idéale de tension $E = 24$ V en série avec une résistance interne $r = 0{,}25\ \Omega$ (figure). Sa capacité vaut $5{,}0$ Ah.

Pendant la tonte, le moteur de la lame est traversé par un courant d'intensité constante $I = 8{,}0$ A et fournit une puissance mécanique de $132$ W. Données : $e = 1{,}6 \times 10^{-19}\ \mathrm{C}$ ; $1\ \mathrm{Ah} = 3\,600\ \mathrm{C}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les porteurs de charge dans les câbles",
            "partie": _CO,
            "enonce": r"Les câbles en cuivre qui relient la batterie au moteur sont parcourus par le courant. Quels porteurs de charge s'y déplacent, et dans quel sens ?",
            "choix": [
                r"Des ions positifs, de la borne $+$ vers la borne $-$",
                r"Des électrons libres, de la borne $+$ vers la borne $-$ à l'extérieur de la batterie",
                r"Des électrons libres, de la borne $-$ vers la borne $+$ à l'extérieur de la batterie",
                "Des protons, dans le sens conventionnel du courant",
            ],
            "bonne": 2,
            "explication": r"""1. **Porteurs** : dans un métal comme le cuivre, ce sont des électrons libres, de charge $-e$.
2. **Sens conventionnel** : à l'extérieur de la batterie, le courant va de la borne $+$ vers la borne $-$.
3. **Électrons** : négatifs, ils vont en sens inverse, de la borne $-$ vers la borne $+$ en passant par le moteur (figure).

::: resultat
Des électrons libres, qui vont de la borne $-$ vers la borne $+$ à l'extérieur de la batterie.
:::

::: attention Erreur fréquente
Penser que des ions circulent dans un fil métallique : les ions sont les porteurs de charge des solutions, pas des métaux.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "La charge de la batterie",
            "partie": _CO,
            "enonce": r"Quelle charge électrique la batterie pleine peut-elle faire circuler ? Donner le résultat en $10^{4}$ C.",
            "nature": "nombre",
            "reponses": ["1,8"],
            "acceptees": ["1,8", "1,80"],
            "refusees": ["0,03", "0,5", "0,0005"],
            "tolerance": 0.02,
            "unite": "× 10^4 C",
            "placeholder": "charge",
            "explication": r"""1. **Capacité** : $5{,}0$ Ah, c'est-à-dire $5{,}0$ A pendant une heure.
2. **Conversion** : $1\ \mathrm{Ah} = 3\,600$ C.
3. **Calcul** : $Q = 5{,}0 \times 3\,600 = 18\,000$ C $= 1{,}8 \times 10^{4}$ C, soit $\dfrac{Q}{e} \approx 1{,}1 \times 10^{23}$ électrons (figure).

::: resultat
$Q = 1{,}8 \times 10^{4}$ C.
:::

::: attention Erreur fréquente
Multiplier par $60$ au lieu de $3\,600$ : une heure compte $3\,600$ secondes.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La tension aux bornes de la batterie",
            "partie": _SR,
            "enonce": r"Pendant la tonte, quelle est la tension $U$ aux bornes de la batterie ?",
            "choix": [r"$24$ V", r"$16$ V", r"$22$ V", r"$26$ V"],
            "bonne": 2,
            "explication": r"""1. **Modèle** : $U = E - r I$.
2. **Tension perdue** : $r I = 0{,}25 \times 8{,}0 = 2{,}0$ V.
3. **Calcul** : $U = 24 - 2{,}0 = 22$ V (figure).

::: resultat
$U = 22$ V.
:::

::: attention Erreur fréquente
Retrancher l'intensité au lieu de $r I$ ($24 - 8 = 16$) ou ajouter la tension perdue : une source réelle débite sous une tension **inférieure** à $E$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La puissance reçue par le moteur",
            "partie": _PE,
            "enonce": r"Quelle puissance électrique le moteur reçoit-il, en W ?",
            "nature": "nombre",
            "reponses": ["176"],
            "acceptees": ["176", "176,0"],
            "refusees": ["192", "2,75", "16"],
            "tolerance": 1,
            "unite": "W",
            "placeholder": "puissance",
            "explication": r"""1. **Relation** : le moteur reçoit $P = U \times I$, où $U$ est la tension à ses bornes, celle de la batterie.
2. **Valeurs** : $U = 22$ V et $I = 8{,}0$ A.
3. **Calcul** : $P = 22 \times 8{,}0 = 176$ W (figure).

::: resultat
$P = 176$ W.
:::

::: attention Erreur fréquente
Utiliser $E$ au lieu de $U$ : $E I = 192$ W est la puissance convertie par la batterie, pas celle que reçoit le moteur.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'énergie d'une tonte",
            "partie": _PE,
            "enonce": r"La batterie, pleine au départ, alimente le moteur jusqu'à ce que toute sa charge ait circulé. Quelle énergie électrique le moteur a-t-il alors reçue, en Wh ?",
            "nature": "nombre",
            "reponses": ["110"],
            "acceptees": ["110", "110,0"],
            "refusees": ["120", "880", "1408"],
            "tolerance": 1,
            "unite": "Wh",
            "placeholder": "énergie",
            "explication": r"""1. **Durée** : $Q = I \Delta t$, donc $\Delta t = \dfrac{5{,}0\ \mathrm{Ah}}{8{,}0\ \mathrm{A}} = 0{,}625$ h, soit $37{,}5$ min.
2. **Relation** : $\mathcal{E} = P \times \Delta t$, avec $P = 176$ W.
3. **Calcul** : $\mathcal{E} = 176 \times 0{,}625 = 110$ Wh, soit $4{,}0 \times 10^{5}$ J (figure).

::: resultat
$\mathcal{E} = 110$ Wh.
:::

::: attention Erreur fréquente
Multiplier la puissance par la capacité ($176 \times 5{,}0$) : des ampères-heures ne sont pas des heures ; il faut d'abord calculer la durée.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le bilan de puissance de la batterie",
            "partie": _EJ,
            "enonce": r"Pendant la tonte, on fait le bilan de puissance de la batterie. Quelles affirmations sont justes ?",
            "choix": [
                r"La batterie convertit une puissance $E I = 192$ W",
                r"La puissance dissipée par effet Joule dans la batterie vaut $2{,}0$ W",
                r"Les pertes par effet Joule dans la batterie valent $16$ W",
                r"Si la lame se bloquait et que l'intensité passait à $16$ A, ces pertes doubleraient",
                r"La puissance fournie au moteur vaut $E I - r I^2$",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Puissance convertie** : $E I = 24 \times 8{,}0 = 192$ W : juste.
2. **Effet Joule** : $r I^2 = 0{,}25 \times 8{,}0^2 = 16$ W : juste ; $2{,}0$ est la tension perdue $r I$, en volts : faux.
3. **Bilan** : $E I = U I + r I^2$, donc $U I = 192 - 16 = 176$ W $= E I - r I^2$ : juste (figure).
4. **Intensité doublée** : $r I^2$ est multipliée par $2^2 = 4$ : $64$ W, pas le double : faux.

::: resultat
Justes : $E I = 192$ W, pertes de $16$ W, puissance fournie $E I - r I^2 = 176$ W.
:::

::: attention Erreur fréquente
Oublier le carré de l'intensité : doubler $I$ multiplie les pertes par effet Joule par $4$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le rendement de l'ensemble",
            "partie": _BR,
            "enonce": r"Quel est le rendement de l'ensemble batterie et moteur, de la puissance convertie par la batterie à la puissance mécanique de la lame, en % ?",
            "nature": "nombre",
            "reponses": ["69"],
            "acceptees": ["69", "68,75", "68,8", "68,7"],
            "refusees": ["75", "92", "145"],
            "tolerance": 0.6,
            "unite": "%",
            "placeholder": "rendement",
            "explication": r"""1. **Puissance reçue par l'ensemble** : la batterie convertit $E I = 192$ W.
2. **Puissance utile** : la lame reçoit $132$ W de puissance mécanique.
3. **Rendement** : $\eta = \dfrac{132}{192} \approx 0{,}69$, soit $69\ \%$ ; c'est le produit des rendements de la batterie, $\dfrac{176}{192} \approx 0{,}92$, et du moteur, $\dfrac{132}{176} = 0{,}75$ (figure).

::: resultat
$\eta \approx 69\ \%$ : $60$ W sont perdus, $16$ W dans la batterie et $44$ W dans le moteur.
:::

::: attention Erreur fréquente
Ne garder que le rendement du moteur ($75\ \%$) : les pertes dans la batterie font aussi partie de la chaîne.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le coût annuel des recharges",
            "partie": _PY,
            "enonce": r"""La batterie stocke environ $0{,}12$ kWh ; son chargeur a un rendement de $0{,}80$ ; le robot est rechargé $120$ fois par an et le kilowattheure coûte $0{,}20$ €.

```python
E_bat, eta = 0.12, 0.80
prix, n = 0.20, 120
E_r = E_bat / eta
c = E_r * prix * n
print(round(E_r, 2), round(c, 1))
```

Le programme affiche `0.15 3.6`. Quelle interprétation est juste ?""",
            "choix": [
                r"Chaque recharge coûte $0{,}15$ €",
                r"Chaque recharge prend $0{,}15$ kWh au réseau, et les $120$ recharges de l'année coûtent environ $3{,}60$ €",
                r"Le chargeur perd $0{,}15$ kWh à chaque recharge",
                "Le réseau fournit moins d'énergie que la batterie n'en stocke",
            ],
            "bonne": 1,
            "explication": r"""1. **Énergie prise au réseau** : `E_r = E_bat / eta` : $\dfrac{0{,}12}{0{,}80} = 0{,}15$ kWh par recharge, plus que l'énergie stockée, à cause des pertes.
2. **Pertes du chargeur** : $0{,}15 - 0{,}12 = 0{,}03$ kWh par recharge, et non $0{,}15$.
3. **Coût** : `c = E_r * prix * n` : $0{,}15 \times 0{,}20 \times 120 = 3{,}6$ € pour l'année (figure).

::: resultat
$0{,}15$ kWh pris au réseau par recharge ; environ $3{,}60$ € par an.
:::

::: attention Erreur fréquente
Multiplier par le rendement au lieu de diviser : l'énergie prise au réseau est toujours **plus grande** que l'énergie utile stockée.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
