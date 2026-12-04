# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Forces et variation de la vitesse » (notion 490).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Un avion de ligne (70 t) accélère sur la piste : positions relevées toutes les 2,0 s, x = 20 t + t² (a = 2,0 m/s²),
poussée 1,6e5 N, frottements 2,0e4 N ; simulation Python de la course au décollage. Vérifications : verif_quiz.py.
"""

_VI = "Le vecteur vitesse"
_DV = "Le vecteur variation de vitesse"
_FO = "Forces et variation de vitesse"
_SI = "Simuler un mouvement"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un avion au décollage",
    "intro": "Une épreuve en 8 questions : vitesses sur la piste, vecteur variation de vitesse, somme des forces, bilan des forces, durée de la course, simulation Python.",
    "duree": 30,
    "parties": [_VI, _DV, _FO, _SI],
    "contexte": r"""Un avion de ligne de masse $m = 7{,}0 \times 10^{4}$ kg accélère en ligne droite sur la piste. Une caméra relève la position de son nez toutes les $\tau = 2{,}0$ s, à partir du point $M_0$ où sa vitesse vaut $20\ \mathrm{m\cdot s^{-1}}$ (figure) :

$x_0 = 0$ ; $x_1 = 44\ \mathrm{m}$ ; $x_2 = 96\ \mathrm{m}$ ; $x_3 = 156\ \mathrm{m}$ ; $x_4 = 224\ \mathrm{m}$ ; $x_5 = 300\ \mathrm{m}$ ; $x_6 = 384\ \mathrm{m}$.

Les moteurs exercent une poussée totale horizontale de valeur $F_p = 1{,}6 \times 10^{5}$ N. On étudie l'avion, modélisé par un point, dans le référentiel terrestre ; $g = 9{,}8\ \mathrm{N\cdot kg^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La vitesse au point M2",
            "partie": _VI,
            "enonce": r"Quelle est la valeur de la vitesse de l'avion au point $M_2$ ?",
            "choix": [
                r"$56\ \mathrm{m\cdot s^{-1}}$",
                r"$26\ \mathrm{m\cdot s^{-1}}$",
                r"$28\ \mathrm{m\cdot s^{-1}}$",
                r"$48\ \mathrm{m\cdot s^{-1}}$",
            ],
            "bonne": 2,
            "explication": r"""1. **Formule** : $v_2 = \dfrac{M_1M_3}{2\tau}$.
2. **Distance** : $M_1M_3 = x_3 - x_1 = 156 - 44 = 112$ m, parcourue en $2\tau = 4{,}0$ s.
3. **Calcul** : $v_2 = \dfrac{112}{4{,}0} = 28\ \mathrm{m\cdot s^{-1}}$ ; $\vec v_2$ part de $M_2$, horizontal, dans le sens du mouvement (figure).

::: resultat
$v_2 = 28\ \mathrm{m\cdot s^{-1}}$, soit environ $100$ km/h.
:::

::: attention Erreur fréquente
Diviser $M_1M_3$ par $\tau$ : on trouve $56\ \mathrm{m\cdot s^{-1}}$, deux fois trop.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Des vecteurs vitesse alignés",
            "partie": _VI,
            "enonce": r"Les vecteurs vitesse de l'avion aux points $M_1$ à $M_5$ ont tous la même direction et le même sens, mais leur valeur augmente.",
            "reponse": True,
            "explication": r"""1. **Direction** : la trajectoire est rectiligne : les vecteurs vitesse, tangents à la trajectoire, sont tous horizontaux, le long de la piste.
2. **Sens** : l'avion avance toujours dans le même sens.
3. **Valeur** : les distances parcourues pendant chaque intervalle $\tau$ augmentent ($44$, $52$, $60$, $68$… m) : la vitesse augmente (figure).

::: resultat
Vrai : même direction, même sens, valeur croissante : mouvement rectiligne accéléré.
:::

::: attention Erreur fréquente
Croire que des vecteurs de même direction sont égaux : deux vecteurs ne sont égaux que s'ils ont aussi la même valeur.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La vitesse au point M4",
            "partie": _VI,
            "enonce": r"Calculer la valeur de la vitesse de l'avion au point $M_4$, en $\mathrm{m\cdot s^{-1}}$.",
            "nature": "nombre",
            "reponses": ["36"],
            "acceptees": ["36", "36,0"],
            "refusees": ["72", "38", "34"],
            "tolerance": 0.1,
            "unite": "m/s",
            "placeholder": "vitesse",
            "explication": r"""1. **Formule** : $v_4 = \dfrac{M_3M_5}{2\tau}$.
2. **Distance** : $M_3M_5 = x_5 - x_3 = 300 - 156 = 144$ m, en $2\tau = 4{,}0$ s.
3. **Calcul** : $v_4 = \dfrac{144}{4{,}0} = 36\ \mathrm{m\cdot s^{-1}}$ (figure).

::: resultat
$v_4 = 36\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Utiliser $x_5$ seul, ou $x_4$ : la vitesse en $M_4$ s'obtient avec les deux positions qui encadrent $M_4$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le vecteur variation de vitesse",
            "partie": _DV,
            "enonce": r"Comment est le vecteur variation de vitesse $\Delta \vec v_3 = \vec v_4 - \vec v_2$ ?",
            "choix": [
                r"Nul, puisque le mouvement est rectiligne",
                r"De valeur $8{,}0\ \mathrm{m\cdot s^{-1}}$, vers l'arrière",
                r"De valeur $64\ \mathrm{m\cdot s^{-1}}$, vers l'avant",
                r"De valeur $8{,}0\ \mathrm{m\cdot s^{-1}}$, vers l'avant",
            ],
            "bonne": 3,
            "explication": r"""1. **Construction** : $\vec v_2$ et $\vec v_4$ ont la même direction et le même sens ; $\Delta \vec v_3$ va de l'extrémité de $\vec v_2$ à celle de $\vec v_4$.
2. **Valeur** : $\Delta v_3 = 36 - 28 = 8{,}0\ \mathrm{m\cdot s^{-1}}$, pendant $\Delta t = 2\tau = 4{,}0$ s.
3. **Sens** : $\vec v_4$ est plus long que $\vec v_2$ : $\Delta \vec v_3$ est dirigé vers l'avant (figure).

::: resultat
$\Delta \vec v_3$ : horizontal, vers l'avant, de valeur $8{,}0\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Additionner les deux vitesses ($64\ \mathrm{m\cdot s^{-1}}$) : $\Delta \vec v$ est une **différence**, $\vec v_4 - \vec v_2$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La somme des forces",
            "partie": _FO,
            "enonce": r"Calculer la valeur de la somme des forces subies par l'avion entre $M_2$ et $M_4$, en $10^{5}$ N.",
            "nature": "nombre",
            "reponses": ["1,4"],
            "acceptees": ["1,4", "1,40"],
            "refusees": ["2,8", "5,6", "1,6", "0,2"],
            "tolerance": 0.02,
            "unite": "× 10^5 N",
            "placeholder": "force",
            "explication": r"""1. **Rapport** : $\dfrac{\Delta v}{\Delta t} = \dfrac{8{,}0}{4{,}0} = 2{,}0\ \mathrm{m\cdot s^{-2}}$.
2. **Relation** : $\sum F \approx m\,\dfrac{\Delta v}{\Delta t} = 7{,}0 \times 10^{4} \times 2{,}0 = 1{,}4 \times 10^{5}$ N.
3. **Direction** : la somme des forces a la direction et le sens de $\Delta \vec v_3$ : horizontale, vers l'avant (figure).

::: resultat
$\sum F = 1{,}4 \times 10^{5}$ N, vers l'avant.
:::

::: attention Erreur fréquente
Prendre $\Delta t = \tau = 2{,}0$ s : on trouverait $2{,}8 \times 10^{5}$ N ; entre $M_2$ et $M_4$, il s'écoule $2\tau$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le bilan des forces sur la piste",
            "partie": _FO,
            "enonce": r"L'avion subit son poids, la réaction de la piste, la poussée des moteurs et des frottements (air et roues) opposés au mouvement. Quelles affirmations sont justes ?",
            "choix": [
                "Le poids et la réaction de la piste se compensent",
                r"La poussée des moteurs est égale à la somme des forces, $1{,}4 \times 10^{5}$ N",
                r"Les frottements valent $2{,}0 \times 10^{4}$ N",
                r"Avec la même poussée et les mêmes frottements, un avion de $1{,}4 \times 10^{5}$ kg aurait un $\Delta v$ deux fois plus petit",
                "Si les moteurs s'arrêtaient d'un coup, l'avion s'arrêterait aussitôt",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Verticale** : l'avion reste sur la piste ; poids, $m g = 6{,}9 \times 10^{5}$ N, et réaction se compensent : juste.
2. **Horizontale** : $\sum F = F_p - f$ ; la poussée, $1{,}6 \times 10^{5}$ N, est plus grande que la somme des forces : faux ; $f = 1{,}6 \times 10^{5} - 1{,}4 \times 10^{5} = 2{,}0 \times 10^{4}$ N : juste (figure).
3. **Masse** : $\Delta v = \dfrac{\sum F\,\Delta t}{m}$ : masse doublée, $\Delta v$ divisé par $2$ : juste.
4. **Moteurs coupés** : il ne resterait que les frottements : $\Delta \vec v$ vers l'arrière, la vitesse diminuerait progressivement, sans s'annuler aussitôt : faux.

::: resultat
Justes : poids et réaction se compensent, $f = 2{,}0 \times 10^{4}$ N, $\Delta v$ deux fois plus petit pour une masse double.
:::

::: attention Erreur fréquente
Confondre une force avec la somme des forces : la somme des forces est la poussée **moins** les frottements.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La durée de la course au décollage",
            "partie": _FO,
            "enonce": r"L'avion décolle à $74\ \mathrm{m\cdot s^{-1}}$. La somme des forces restant la même, combien de temps après le passage en $M_0$ atteint-il cette vitesse, en s ?",
            "nature": "nombre",
            "reponses": ["27"],
            "acceptees": ["27", "27,0"],
            "refusees": ["37", "54", "23"],
            "tolerance": 0.1,
            "unite": "s",
            "placeholder": "durée",
            "explication": r"""1. **Relation** : $\dfrac{\Delta v}{\Delta t} = \dfrac{\sum F}{m} = 2{,}0\ \mathrm{m\cdot s^{-2}}$ : la vitesse augmente de $2{,}0\ \mathrm{m\cdot s^{-1}}$ chaque seconde.
2. **Variation nécessaire** : depuis $M_0$, $\Delta v = 74 - 20 = 54\ \mathrm{m\cdot s^{-1}}$.
3. **Durée** : $\Delta t = \dfrac{54}{2{,}0} = 27$ s (figure).

::: resultat
L'avion atteint $74\ \mathrm{m\cdot s^{-1}}$ $27$ s après son passage en $M_0$.
:::

::: attention Erreur fréquente
Partir d'une vitesse nulle : $\dfrac{74}{2{,}0} = 37$ s ; en $M_0$, l'avion roule déjà à $20\ \mathrm{m\cdot s^{-1}}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La simulation de la course",
            "partie": _SI,
            "enonce": r"""On simule la course de l'avion à partir de $M_0$.

```python
m, dt = 70000, 1.0
Fp, f = 1.6e5, 2.0e4
v, x, t = 20.0, 0.0, 0.0
while v < 74:
    v = v + (Fp - f) / m * dt
    x = x + v * dt
    t = t + dt
print(t, x)
```

Le programme affiche `27.0 1296.0`, alors que le calcul exact donne une distance de $1\,269$ m. D'où vient l'écart ?""",
            "choix": [
                "La relation entre forces et variation de vitesse ne s'applique pas à un avion",
                "Le pas dt = 1,0 s est grand : à chaque tour, la position avance avec la vitesse de la fin de l'intervalle, un peu trop grande",
                "Le programme oublie le poids de l'avion",
                "Les frottements sont comptés deux fois",
            ],
            "bonne": 1,
            "explication": r"""1. **Lecture** : chaque tour met d'abord à jour la vitesse, `v = v + (Fp - f) / m * dt`, puis la position avec cette **nouvelle** vitesse.
2. **Écart** : pendant chaque seconde, la vitesse réelle passe de $v$ à $v + 2{,}0$ ; le programme utilise $v + 2{,}0$ pendant toute la seconde : il compte $1$ m de trop par tour, soit $27$ m sur $27$ tours.
3. **Remède** : avec un pas plus petit, cet excès diminue et la distance simulée se rapproche de $1\,269$ m (figure).

::: resultat
L'écart vient du **pas de temps** : la simulation est approchée, d'autant mieux que `dt` est petit.
:::

::: attention Erreur fréquente
Accuser la physique dès qu'une simulation s'écarte du calcul exact : il faut d'abord regarder le pas de temps.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
