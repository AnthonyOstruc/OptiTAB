# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Effet Doppler » (notion 454).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Drone de livraison : f_a = 714 Hz à l'approche, f_e = 658 Hz à l'éloignement ; avec v = 343 m/s (20 °C),
v_E = v (f_a − f_e)/(f_a + f_e) = 343 × 56/1 372 = 14,0 m/s ; f_E = 2 f_a f_e/(f_a + f_e) ≈ 684,9 Hz (indépendante
de v) ; radar à 10,525 GHz, Δf = 1 010 Hz : u = Δf c/(2 f) ≈ 14,39 m/s ; à 35 °C (v = 352 m/s) : v_E ≈ 14,37 m/s,
écart au radar 0,2 % au lieu de 2,7 % ; vitesse doublée : écart 60,9 Hz et non 2 × 29,1 = 58,3 Hz.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le drone de livraison",
    "intro": "Une épreuve type bac en 8 questions : interprétation par les fronts d'onde, expression de la vitesse à partir de deux fréquences, fréquence émise, radar, précautions de mesure, effet de la température et limites de la proportionnalité.",
    "duree": 25,
    "parties": [
        "Le constat",
        "Établir l’expression du décalage",
        "Des applications variées",
        "Mesurer un décalage Doppler au lycée",
    ],
    "contexte": r"""Une entreprise teste un drone de livraison sur une piste d'essai rectiligne. Le drone vole en ligne droite, à vitesse constante $v_{\mathrm{E}}$, et passe au-dessus d'un micro fixe ; au bout de la piste, un radar mesure aussi sa vitesse (figure).

- **Enregistrement** : quand le drone est encore loin du micro, son bourdonnement est perçu à $f_{\mathrm{a}} = 714\ \mathrm{Hz}$ ; quand il s'en est déjà bien éloigné, à $f_{\mathrm{e}} = 658\ \mathrm{Hz}$. À ces distances, il se déplace pratiquement dans l'axe drone-micro.
- **Expressions** : émetteur qui s'approche, $f_{\mathrm{a}} = f_{\mathrm{E}}\,\dfrac{v}{v - v_{\mathrm{E}}}$ ; émetteur qui s'éloigne, $f_{\mathrm{e}} = f_{\mathrm{E}}\,\dfrac{v}{v + v_{\mathrm{E}}}$, où $f_{\mathrm{E}}$ est la fréquence émise, inconnue.
- **Données** : vitesse du son $v = 343\ \mathrm{m\cdot s^{-1}}$ (valeur usuelle, à $20\ \mathrm{^\circ C}$) ; vitesse de la lumière $c = 3{,}00 \times 10^{8}\ \mathrm{m\cdot s^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Pourquoi deux fréquences ?",
            "partie": "Le constat",
            "enonce": r"Pourquoi le bourdonnement est-il perçu plus aigu à l'approche ($714\ \mathrm{Hz}$) qu'à l'éloignement ($658\ \mathrm{Hz}$) ?",
            "choix": [
                r"Devant le drone, les crêtes émises sont plus rapprochées ; derrière lui, elles sont plus espacées.",
                r"Le son se propage plus vite devant le drone, car la vitesse du drone s'ajoute à la sienne.",
                r"Le son est plus intense à l'approche, ce qui le rend plus aigu.",
                r"Le moteur du drone tourne plus vite pendant l'approche.",
            ],
            "bonne": 0,
            "explication": r"""1. **Fronts d'onde** : le drone émet chaque crête un peu plus loin que la précédente ; devant lui, les crêtes se resserrent, derrière lui, elles s'espacent (figure, à l'échelle).
2. **Longueurs d'onde** : devant, $\lambda_{\mathrm{a}} = \dfrac{v}{f_{\mathrm{a}}} = \dfrac{343}{714} \approx 0{,}480\ \mathrm{m}$ ; derrière, $\lambda_{\mathrm{e}} = \dfrac{343}{658} \approx 0{,}521\ \mathrm{m}$.
3. **Fréquence** : les crêtes avancent toujours à la vitesse $v$ ; plus rapprochées, elles arrivent plus souvent : la fréquence perçue est plus grande.
4. **Les autres réponses** : la vitesse du son dans l'air ne dépend pas du mouvement de la source ; l'intensité n'agit pas sur la fréquence ; le drone vole à vitesse constante, son moteur garde le même régime.

::: resultat
Les crêtes sont resserrées devant le drone et espacées derrière lui.
:::

::: attention Erreur fréquente
Croire que la vitesse du drone « s'ajoute » à celle du son : l'onde se propage dans l'air à $v$, quelle que soit la vitesse de la source ; c'est l'espacement des crêtes qui change.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Établir l'expression de la vitesse",
            "partie": "Établir l’expression du décalage",
            "enonce": r"Remettre dans l'ordre les étapes qui donnent $v_{\mathrm{E}}$ à partir des deux fréquences mesurées, sans connaître $f_{\mathrm{E}}$.",
            "etapes": [
                r"Écrire le produit $f_{\mathrm{E}}\,v$ de deux façons : $f_{\mathrm{a}}\,(v - v_{\mathrm{E}})$ et $f_{\mathrm{e}}\,(v + v_{\mathrm{E}})$",
                r"Égaler les deux expressions : $f_{\mathrm{a}}\,(v - v_{\mathrm{E}}) = f_{\mathrm{e}}\,(v + v_{\mathrm{E}})$",
                r"Regrouper les termes en $v_{\mathrm{E}}$ : $v\,(f_{\mathrm{a}} - f_{\mathrm{e}}) = v_{\mathrm{E}}\,(f_{\mathrm{a}} + f_{\mathrm{e}})$",
                r"Diviser par $f_{\mathrm{a}} + f_{\mathrm{e}}$ : $v_{\mathrm{E}} = v\,\dfrac{f_{\mathrm{a}} - f_{\mathrm{e}}}{f_{\mathrm{a}} + f_{\mathrm{e}}}$",
            ],
            "explication": r"""1. **Éliminer l'inconnue $f_{\mathrm{E}}$** : les deux expressions du contexte donnent chacune le produit $f_{\mathrm{E}}\,v$ ; on les égale.
2. **Développer et regrouper** : $f_{\mathrm{a}}\,v - f_{\mathrm{a}}\,v_{\mathrm{E}} = f_{\mathrm{e}}\,v + f_{\mathrm{e}}\,v_{\mathrm{E}}$, d'où $v\,(f_{\mathrm{a}} - f_{\mathrm{e}}) = v_{\mathrm{E}}\,(f_{\mathrm{a}} + f_{\mathrm{e}})$.
3. **Isoler** $v_{\mathrm{E}}$ en divisant par $f_{\mathrm{a}} + f_{\mathrm{e}}$.

::: resultat
$v_{\mathrm{E}} = v\,\dfrac{f_{\mathrm{a}} - f_{\mathrm{e}}}{f_{\mathrm{a}} + f_{\mathrm{e}}}$.
:::

::: attention Erreur fréquente
Mettre $f_{\mathrm{a}} - f_{\mathrm{e}}$ au dénominateur ou oublier de factoriser $v_{\mathrm{E}}$. Contrôle simple : si $f_{\mathrm{a}} = f_{\mathrm{e}}$ (aucun décalage), l'expression doit donner une vitesse nulle.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La vitesse du drone",
            "partie": "Établir l’expression du décalage",
            "enonce": r"Calculer $v_{\mathrm{E}}$, en $\mathrm{m\cdot s^{-1}}$, avec $v = 343\ \mathrm{m\cdot s^{-1}}$.",
            "nature": "nombre",
            "reponses": ["14"],
            "placeholder": "en m/s",
            "tolerance": 0.1,
            "acceptees": ["14", "14,0", "14.0"],
            "refusees": ["29.2", "50.4", "7"],
            "explication": r"""1. **Expression** (question précédente) : $v_{\mathrm{E}} = v\,\dfrac{f_{\mathrm{a}} - f_{\mathrm{e}}}{f_{\mathrm{a}} + f_{\mathrm{e}}}$.
2. **Calcul** : $f_{\mathrm{a}} - f_{\mathrm{e}} = 56\ \mathrm{Hz}$ et $f_{\mathrm{a}} + f_{\mathrm{e}} = 1\,372\ \mathrm{Hz}$, donc $v_{\mathrm{E}} = 343 \times \dfrac{56}{1\,372} = 14{,}0\ \mathrm{m\cdot s^{-1}}$ (figure).
3. **Ordre de grandeur** : $14{,}0 \times 3{,}6 \approx 50\ \mathrm{km\cdot h^{-1}}$, une vitesse plausible pour un drone de livraison.

::: resultat
$v_{\mathrm{E}} = 14{,}0\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Diviser par une seule fréquence : $343 \times \dfrac{56}{658} \approx 29{,}2\ \mathrm{m\cdot s^{-1}}$. Le dénominateur est la **somme** des deux fréquences.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La fréquence émise",
            "partie": "Établir l’expression du décalage",
            "enonce": r"En déduire la fréquence $f_{\mathrm{E}}$ du bourdonnement émis par le drone, en hertz.",
            "nature": "nombre",
            "reponses": ["684.9"],
            "placeholder": "en Hz",
            "tolerance": 1,
            "acceptees": ["685", "684,9", "684.86"],
            "refusees": ["686", "714", "658"],
            "explication": r"""1. **Expression de l'approche** : $f_{\mathrm{E}} = f_{\mathrm{a}}\,\dfrac{v - v_{\mathrm{E}}}{v}$.
2. **Calcul** : $f_{\mathrm{E}} = 714 \times \dfrac{343 - 14{,}0}{343} \approx 684{,}9\ \mathrm{Hz}$.
3. **Contrôle avec l'éloignement** : $658 \times \dfrac{343 + 14{,}0}{343} \approx 684{,}9\ \mathrm{Hz}$ : même résultat.
4. **Forme générale** : en remplaçant $v_{\mathrm{E}}$, on obtient $f_{\mathrm{E}} = \dfrac{2\,f_{\mathrm{a}}\,f_{\mathrm{e}}}{f_{\mathrm{a}} + f_{\mathrm{e}}}$, qui ne dépend pas de $v$ ; $f_{\mathrm{E}}$ est un peu plus proche de $f_{\mathrm{e}}$ que de $f_{\mathrm{a}}$ (figure).

::: resultat
$f_{\mathrm{E}} \approx 685\ \mathrm{Hz}$.
:::

::: attention Erreur fréquente
Prendre la moyenne $\dfrac{714 + 658}{2} = 686\ \mathrm{Hz}$ : les décalages à l'approche ($+29\ \mathrm{Hz}$) et à l'éloignement ($-27\ \mathrm{Hz}$) ne sont pas symétriques.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le contrôle au radar",
            "partie": "Des applications variées",
            "enonce": r"Le radar émet une onde de fréquence $f_{\mathrm{radar}} = 10{,}525\ \mathrm{GHz}$ ; l'onde réfléchie par le drone, qui s'approche, revient décalée de $\Delta f = 1\,010\ \mathrm{Hz}$, avec $\Delta f = \dfrac{2\,f_{\mathrm{radar}}\,u}{c}$. Calculer la vitesse $u$ du drone mesurée par le radar, en $\mathrm{m\cdot s^{-1}}$.",
            "nature": "nombre",
            "reponses": ["14.4"],
            "placeholder": "en m/s",
            "tolerance": 0.1,
            "acceptees": ["14,4", "14.39", "14.4"],
            "refusees": ["28.8", "7.2", "14"],
            "explication": r"""1. **Isoler** $u$ : $u = \dfrac{\Delta f\,c}{2\,f_{\mathrm{radar}}}$.
2. **Calcul** : $u = \dfrac{1\,010 \times 3{,}00 \times 10^{8}}{2 \times 10{,}525 \times 10^{9}} \approx 14{,}4\ \mathrm{m\cdot s^{-1}}$ (figure).
3. **Double effet Doppler** : le drone reçoit l'onde en s'approchant du radar (récepteur mobile), puis la renvoie en s'approchant (émetteur mobile) : d'où le facteur $2$.
4. **Comparaison** : la mesure acoustique donnait $14{,}0\ \mathrm{m\cdot s^{-1}}$ ; l'écart, près de $3\ \%$, reste à expliquer.

::: resultat
$u \approx 14{,}4\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ : on trouve $28{,}8\ \mathrm{m\cdot s^{-1}}$. Autre piège : s'étonner d'un décalage de $1\ \mathrm{kHz}$ sur $10\ \mathrm{GHz}$ ; il est normal qu'il soit minuscule ($10^{-7}$ en valeur relative), car $u$ est très petite devant $c$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Des mesures fiables",
            "partie": "Mesurer un décalage Doppler au lycée",
            "enonce": r"Quelles précautions rendent la mesure acoustique de la vitesse plus fiable ?",
            "choix": [
                r"Relever les fréquences quand le drone vole à vitesse constante.",
                r"Utiliser la vitesse du son à la température de l'air le jour de l'essai.",
                r"Relever $f_{\mathrm{a}}$ et $f_{\mathrm{e}}$ quand le drone est loin du micro, presque dans l'axe drone-micro.",
                r"Relever $f_{\mathrm{a}}$ juste au moment où le drone passe au-dessus du micro.",
                r"Arrondir $f_{\mathrm{a}}$ et $f_{\mathrm{e}}$ à la dizaine de hertz pour simplifier les calculs.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Vitesse constante** : les expressions supposent $v_{\mathrm{E}}$ constante pendant la mesure ; pendant une accélération, la fréquence perçue varie.
2. **Température** : $v$ intervient directement dans $v_{\mathrm{E}} = v\,\dfrac{f_{\mathrm{a}} - f_{\mathrm{e}}}{f_{\mathrm{a}} + f_{\mathrm{e}}}$, et la vitesse du son augmente avec la température de l'air.
3. **Dans l'axe** : les expressions du cours sont établies pour un mouvement sur la droite émetteur-récepteur ; au-dessus du micro, le drone se déplace perpendiculairement à cette droite et la fréquence perçue passe progressivement de $f_{\mathrm{a}}$ à $f_{\mathrm{e}}$.
4. **Arrondis** : avec $710$ et $660\ \mathrm{Hz}$, on trouverait $343 \times \dfrac{50}{1\,370} \approx 12{,}5\ \mathrm{m\cdot s^{-1}}$ au lieu de $14{,}0$.

::: resultat
Vitesse constante, vitesse du son à la bonne température, mesures loin du micro, dans l'axe drone-micro.
:::

::: attention Erreur fréquente
Arrondir les fréquences comme des données ordinaires : l'information utile est la **différence** $f_{\mathrm{a}} - f_{\mathrm{e}}$, quelques dizaines de hertz seulement, très sensible aux arrondis.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La température de l'air",
            "partie": "Mesurer un décalage Doppler au lycée",
            "enonce": r"Le technicien signale que l'air était à $35\ \mathrm{^\circ C}$ le jour de l'essai ; la vitesse du son valait alors $v = 352\ \mathrm{m\cdot s^{-1}}$. Recalculer $v_{\mathrm{E}}$ à partir des fréquences mesurées, en $\mathrm{m\cdot s^{-1}}$.",
            "nature": "nombre",
            "reponses": ["14.4"],
            "placeholder": "en m/s",
            "tolerance": 0.1,
            "acceptees": ["14,4", "14.37", "14.4"],
            "refusees": ["14", "29.9", "13.6"],
            "explication": r"""1. **Même expression, nouvelle valeur de $v$** : $v_{\mathrm{E}} = 352 \times \dfrac{56}{1\,372} \approx 14{,}4\ \mathrm{m\cdot s^{-1}}$.
2. **Proportionnalité** : à fréquences fixées, $v_{\mathrm{E}}$ est proportionnelle à $v$ ; $\dfrac{352}{343} \approx 1{,}026$ : la vitesse calculée augmente de $2{,}6\ \%$.
3. **Comparaison au radar** (figure) : $14{,}4\ \mathrm{m\cdot s^{-1}}$ des deux côtés ; l'écart passe de $2{,}7\ \%$ à $0{,}2\ \%$ : il venait de la valeur de $v$.

::: resultat
$v_{\mathrm{E}} \approx 14{,}4\ \mathrm{m\cdot s^{-1}}$, en accord avec le radar.
:::

::: attention Erreur fréquente
Corriger dans le mauvais sens ($14{,}0 \times \dfrac{343}{352} \approx 13{,}6\ \mathrm{m\cdot s^{-1}}$) : pour les mêmes fréquences, un son plus rapide correspond à un drone plus rapide.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Deux fois plus vite",
            "partie": "Établir l’expression du décalage",
            "enonce": r"Si le drone volait deux fois plus vite (toujours avec $v = 352\ \mathrm{m\cdot s^{-1}}$), l'écart $f_{\mathrm{a}} - f_{\mathrm{E}}$ à l'approche serait exactement deux fois plus grand.",
            "reponse": False,
            "explication": r"""1. **Écart à l'approche** : $f_{\mathrm{a}} - f_{\mathrm{E}} = f_{\mathrm{E}}\left(\dfrac{v}{v - v_{\mathrm{E}}} - 1\right) = f_{\mathrm{E}}\,\dfrac{v_{\mathrm{E}}}{v - v_{\mathrm{E}}}$ : $v_{\mathrm{E}}$ figure aussi au dénominateur.
2. **Valeurs** : pour $v_{\mathrm{E}} = 14{,}37\ \mathrm{m\cdot s^{-1}}$, $684{,}9 \times \dfrac{14{,}37}{352 - 14{,}37} \approx 29{,}1\ \mathrm{Hz}$ ; pour $28{,}73\ \mathrm{m\cdot s^{-1}}$, $684{,}9 \times \dfrac{28{,}73}{352 - 28{,}73} \approx 60{,}9\ \mathrm{Hz}$.
3. **Comparaison** (figure) : $60{,}9\ \mathrm{Hz} \gt 2 \times 29{,}1 = 58{,}3\ \mathrm{Hz}$ : l'écart grandit plus vite que la vitesse.

::: resultat
Faux : l'écart serait d'environ $60{,}9\ \mathrm{Hz}$, un peu plus du double ; la proportionnalité $|\Delta f| \approx f_{\mathrm{E}}\,\dfrac{v_{\mathrm{E}}}{v}$ n'est qu'une approximation, valable quand $v_{\mathrm{E}} \ll v$.
:::

::: attention Erreur fréquente
Appliquer la proportionnalité comme une loi exacte. Elle donne un bon ordre de grandeur, mais l'expression exacte n'est pas linéaire : à l'approche, l'écart augmente de plus en plus vite et deviendrait infini si $v_{\mathrm{E}}$ atteignait $v$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
