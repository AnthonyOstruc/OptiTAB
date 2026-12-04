# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Énergie potentielle et énergie mécanique » (notion 493).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le vol d'une fusée à eau : à la fin de la propulsion, m = 250 g, z0 = 2,0 m, v0 = 20 m/s vers le haut ; sommet mesuré
à 20,6 m ; parachute ouvert au sommet, arrivée au sol à 4,0 m/s ; programme Python de la montée avec un frottement
k v² pour trois valeurs de k. Vérifications : verif_quiz.py.
"""

_EP = "L’énergie potentielle de pesanteur"
_EM = "L’énergie mécanique"
_NC = "Quand l’énergie mécanique ne se conserve pas"
_PY = "Bilan énergétique avec Python"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le vol d'une fusée à eau",
    "intro": "Une épreuve en 8 questions : énergie potentielle, énergie mécanique, altitude maximale, énergie dissipée par l'air puis par le parachute, programme Python.",
    "duree": 30,
    "parties": [_EP, _EM, _NC, _PY],
    "contexte": r"""Des élèves lancent une fusée à eau verticalement (figure). À la fin de la propulsion, la fusée, vidée de son eau, a une masse $m = 250$ g ; elle se trouve alors à $2{,}0$ m du sol et monte à $20\ \mathrm{m \cdot s^{-1}}$. Ensuite, elle n'est soumise qu'à son poids et aux frottements de l'air. Une vidéo montre qu'elle atteint son point le plus haut $S$ à $20{,}6$ m du sol.

Données : $g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$ ; axe $(Oz)$ vertical, vers le haut, origine au sol.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'énergie potentielle au départ",
            "partie": _EP,
            "enonce": r"Quelle est l'énergie potentielle de pesanteur de la fusée à la fin de la propulsion ?",
            "choix": [r"$0{,}50$ J", r"$4{,}9$ J", r"$4{,}9 \times 10^{3}$ J", r"$2{,}5$ J"],
            "bonne": 1,
            "explication": r"""1. **Conversion** : $m = 250$ g $= 0{,}250$ kg.
2. **Altitude** : avec l'origine au sol, $z_0 = 2{,}0$ m.
3. **Calcul** : $E_{pp} = m g z_0 = 0{,}250 \times 9{,}8 \times 2{,}0 = 4{,}9$ J (figure).

::: resultat
$E_{pp} = 4{,}9$ J.
:::

::: attention Erreur fréquente
Garder la masse en grammes : $250 \times 9{,}8 \times 2{,}0 = 4\,900$, mille fois trop.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une montée sans frottements",
            "partie": _EM,
            "enonce": r"Si l'on négligeait les frottements de l'air, toute l'énergie cinétique perdue par la fusée pendant la montée serait gagnée sous forme d'énergie potentielle.",
            "reponse": True,
            "explication": r"""1. **Forces** : sans frottements, la fusée n'est soumise qu'à son poids, une force conservative.
2. **Conservation** : son énergie mécanique $E_m = E_c + E_{pp}$ reste alors constante.
3. **Échange** : ce que $E_c$ perd, $E_{pp}$ le gagne ; au sommet, $E_c = 0$ et toute l'énergie mécanique est potentielle (figure).

::: resultat
Vrai : sans frottements, l'énergie cinétique se convertit entièrement en énergie potentielle.
:::

::: attention Erreur fréquente
Penser que l'énergie cinétique « disparaît » au sommet : elle a été convertie en énergie potentielle.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'énergie mécanique au départ",
            "partie": _EM,
            "enonce": r"Quelle est l'énergie mécanique de la fusée à la fin de la propulsion ?",
            "choix": [r"$50$ J", r"$4{,}9$ J", r"$105$ J", r"$54{,}9$ J"],
            "bonne": 3,
            "explication": r"""1. **Énergie cinétique** : $E_c = \dfrac{1}{2} \times 0{,}250 \times 20^2 = 50$ J.
2. **Énergie potentielle** : $E_{pp} = 4{,}9$ J (question 1).
3. **Somme** : $E_m = E_c + E_{pp} = 50 + 4{,}9 = 54{,}9$ J (figure).

::: resultat
$E_m = 54{,}9$ J.
:::

::: attention Erreur fréquente
Oublier le facteur $\dfrac{1}{2}$ : $0{,}250 \times 20^2 + 4{,}9 \approx 105$ J, presque deux fois trop.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'altitude maximale sans frottements",
            "partie": _EM,
            "enonce": r"Sans frottements, quelle altitude maximale la fusée atteindrait-elle ?",
            "nature": "nombre",
            "reponses": ["22,4"],
            "acceptees": ["22,4", "22,41"],
            "refusees": ["20,4", "40,8", "42,8"],
            "tolerance": 0.05,
            "unite": "m",
            "placeholder": "altitude",
            "explication": r"""1. **Conservation** : au sommet, $v = 0$, donc $E_m = m g z_{max}$, égale aux $54{,}9$ J du départ.
2. **Altitude** : $z_{max} = \dfrac{E_m}{m g} = \dfrac{54{,}9}{0{,}250 \times 9{,}8} \approx 22{,}4$ m.
3. **Autre écriture** : $z_{max} = z_0 + \dfrac{v_0^2}{2 g} = 2{,}0 + 20{,}4 = 22{,}4$ m (figure).

::: resultat
$z_{max} \approx 22{,}4$ m sans frottements.
:::

::: attention Erreur fréquente
Oublier l'altitude de départ : $\dfrac{v_0^2}{2 g} \approx 20{,}4$ m est la hauteur gagnée au-dessus du point de départ, pas l'altitude atteinte.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'énergie dissipée pendant la montée",
            "partie": _NC,
            "enonce": r"En réalité, la fusée culmine à $20{,}6$ m. Quelle énergie mécanique les frottements de l'air ont-ils dissipée pendant la montée ?",
            "nature": "nombre",
            "reponses": ["4,4"],
            "acceptees": ["4,4", "4,43"],
            "refusees": ["50,5", "1,8", "54,9"],
            "tolerance": 0.05,
            "unite": "J",
            "placeholder": "énergie",
            "explication": r"""1. **Au sommet** : $v = 0$, donc $E_m(S) = m g z_S = 0{,}250 \times 9{,}8 \times 20{,}6 \approx 50{,}5$ J.
2. **Variation** : $\Delta E_m = E_m(S) - E_m(0) = 50{,}5 - 54{,}9 \approx -4{,}4$ J.
3. **Énergie dissipée** : les frottements ont dissipé environ $4{,}4$ J, transférés à l'air sous forme d'énergie thermique (figure).

::: resultat
Environ $4{,}4$ J dissipés pendant la montée.
:::

::: attention Erreur fréquente
Répondre par l'écart d'altitude, $22{,}4 - 20{,}6 = 1{,}8$ m : c'est une longueur ; l'énergie dissipée vaut $m g \times 1{,}8 \approx 4{,}4$ J.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La force de frottement de l'air",
            "partie": _NC,
            "enonce": r"On modélise les frottements de l'air pendant la montée par une force de valeur moyenne $f$, opposée au mouvement. Quelles affirmations sont justes ?",
            "choix": [
                r"Pour calculer $f$, on divise l'énergie dissipée par $20{,}6$ m",
                r"La force de frottement moyenne vaut environ $0{,}24$ N",
                "L'énergie dissipée s'est transformée en énergie potentielle",
                "Cette force vaut environ un dixième du poids de la fusée",
                "Pendant la montée, le poids et la force de frottement sont tous deux dirigés vers le bas",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **Distance** : pendant la montée, la fusée parcourt $20{,}6 - 2{,}0 = 18{,}6$ m, et non $20{,}6$ m : faux.
2. **Force moyenne** : $\Delta E_m = -f \times d$, donc $f = \dfrac{4{,}43}{18{,}6} \approx 0{,}24$ N : juste.
3. **Comparaison** : $P = m g = 0{,}250 \times 9{,}8 \approx 2{,}5$ N ; $f$ en vaut environ un dixième : juste.
4. **Sens et devenir** : à la montée, le frottement s'oppose au mouvement : il est dirigé vers le bas, comme le poids : juste ; l'énergie dissipée devient de l'énergie thermique, pas potentielle : faux (figure).

::: resultat
Justes : $f \approx 0{,}24$ N, environ un dixième du poids, poids et frottement dirigés vers le bas.
:::

::: attention Erreur fréquente
Diviser par l'altitude du sommet au lieu de la distance parcourue : la fusée est partie de $2{,}0$ m.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La descente sous parachute",
            "partie": _NC,
            "enonce": r"Au sommet, un parachute s'ouvre : la fusée redescend et touche le sol à $4{,}0\ \mathrm{m \cdot s^{-1}}$. Quelle énergie mécanique a été dissipée pendant la descente ?",
            "choix": [
                r"$0$ J, car le poids est la seule force qui travaille",
                r"$2{,}0$ J",
                r"$50{,}5$ J",
                r"Environ $48$ J",
            ],
            "bonne": 3,
            "explication": r"""1. **Au sommet** : $E_m(S) \approx 50{,}5$ J (question 5).
2. **Au sol** : $z = 0$, donc $E_m = \dfrac{1}{2} \times 0{,}250 \times 4{,}0^2 = 2{,}0$ J.
3. **Énergie dissipée** : $50{,}5 - 2{,}0 \approx 48$ J ; le parachute dissipe plus de $95\ \%$ de l'énergie mécanique, d'où une arrivée en douceur (figure).

::: resultat
Environ $48$ J dissipés pendant la descente.
:::

::: attention Erreur fréquente
Oublier l'énergie cinétique au sol : on trouverait $50{,}5$ J ; la fusée touche le sol à $4{,}0\ \mathrm{m \cdot s^{-1}}$, pas à vitesse nulle.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Modéliser les frottements en Python",
            "partie": _PY,
            "enonce": r"""Pour modéliser les frottements de la montée par une force de valeur $k v^2$, on teste trois valeurs de $k$ avec ce programme.

```python
m, g = 0.25, 9.8
for k in [0.0008, 0.0012, 0.0016]:
    z, v, dt = 2.0, 20.0, 0.001
    while v > 0:
        a = -g - k * v**2 / m
        v = v + a * dt
        z = z + v * dt
    print(k, round(z, 1))
```

Il affiche `0.0008 21.2`, `0.0012 20.6` et `0.0016 20.1`. Quelle affirmation est juste ?""",
            "choix": [
                r"La valeur $k = 0{,}0016$ convient, car plus $k$ est grand, plus la fusée monte haut",
                r"La boucle `while v > 0:` s'arrête quand la fusée touche le sol",
                r"La valeur $k = 0{,}0012$ rend compte de l'altitude mesurée ; le signe `-` devant `k` traduit un frottement dirigé vers le bas pendant la montée",
                r"Avec $k = 0$, le programme afficherait environ $20{,}0$ m",
            ],
            "bonne": 2,
            "explication": r"""1. **Arrêt de la boucle** : `while v > 0:` répète les pas tant que la fusée monte ; la boucle s'arrête au sommet, quand la vitesse s'annule : `z` est alors l'altitude maximale.
2. **Signe** : pendant la montée, `v` est positive ; le frottement, opposé au mouvement, est dirigé vers le bas, comme le poids : d'où `- k * v**2 / m`.
3. **Comparaison** : plus $k$ est grand, moins la fusée monte ; seule $k = 0{,}0012$ redonne les $20{,}6$ m mesurés ; avec $k = 0$, on retrouverait $22{,}4$ m (question 4) (figure).

::: resultat
$k = 0{,}0012$ rend compte de l'altitude mesurée.
:::

::: attention Erreur fréquente
Recopier le signe du programme de chute (`+ k * v**2`) : il vaut pour une descente, où `v` est négative ; à la montée, frottement et poids sont tous deux dirigés vers le bas.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
