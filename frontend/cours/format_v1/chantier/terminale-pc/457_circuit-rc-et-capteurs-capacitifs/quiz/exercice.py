# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Circuit RC et capteurs capacitifs » (notion 457).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Minuterie d'escalier : C = 680 µF chargé sous U0 = 15 V par un appui sur K, puis décharge dans R = 100 kΩ ; lampe
allumée tant que u > 3,0 V. q = 1,0e-2 C ; τ = 68 s ; u(τ) ≈ 5,5 V ; i(0) = 0,15 mA ; extinction à τ ln 5 ≈ 109 s ;
durée doublée avec R = 200 kΩ ; Δq = 8,2 mC, intensité moyenne ≈ 75 µA ; seuil 7,5 V : 47 s (rapport 2,3, pas 2,5) ;
capacité doublée : τ = 136 s, 219 s, charge doublée, tension et intensité initiales inchangées.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la minuterie d'escalier",
    "intro": "Une épreuve type bac en 8 questions : charge stockée, temps caractéristique, allure de la décharge, durée d'éclairage, réglage de la durée, courant moyen, changement de seuil et de capacité.",
    "duree": 25,
    "parties": [
        "Intensité d’un courant variable",
        "Le condensateur",
        "Le circuit RC série",
    ],
    "contexte": r"""Dans un immeuble, l'éclairage de l'escalier est commandé par une minuterie électronique (figure).

- **Appui sur le bouton $K$** : le condensateur est relié directement au générateur de tension $U_0 = 15\ \mathrm{V}$ et se charge presque instantanément.
- **Relâchement du bouton**, pris comme instant $t = 0$ : le condensateur, de capacité $C = 680\ \mu\mathrm{F}$, se décharge dans la résistance $R = 100\ \mathrm{k\Omega}$ placée à ses bornes.
- **Module de commande** : il ne consomme aucun courant et maintient la lampe allumée tant que la tension $u$ aux bornes du condensateur reste supérieure au seuil $U_s = 3{,}0\ \mathrm{V}$.
- **Décharge** : $u(t) = U_0\,\mathrm{e}^{-t/\tau}$, avec $\tau = RC$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Charge stockée",
            "partie": "Le condensateur",
            "enonce": r"Quelle charge porte l'armature positive du condensateur à la fin de l'appui sur le bouton ?",
            "choix": [
                r"$1{,}0 \times 10^{-2}\ \mathrm{C}$",
                r"$10\ \mathrm{C}$",
                r"$4{,}5 \times 10^{-5}\ \mathrm{C}$",
                r"$2{,}2 \times 10^{4}\ \mathrm{C}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Fin de l'appui** : le condensateur est chargé sous la tension du générateur, $u = U_0 = 15\ \mathrm{V}$.
2. **Relation** : $q = C\,u$, avec $C$ en farads : $C = 680\ \mu\mathrm{F} = 6{,}80 \times 10^{-4}\ \mathrm{F}$.
3. **Calcul** : $q = 6{,}80 \times 10^{-4} \times 15 = 1{,}02 \times 10^{-2}\ \mathrm{C}$, soit environ $10\ \mathrm{mC}$.
4. **Les autres valeurs** : $10\ \mathrm{C}$ vient de $\mu$ lu comme « milli », $4{,}5 \times 10^{-5}\ \mathrm{C}$ de $\dfrac{C}{U_0}$, $2{,}2 \times 10^{4}\ \mathrm{C}$ de $\dfrac{U_0}{C}$.

::: resultat
$q = C\,U_0 \approx 1{,}0 \times 10^{-2}\ \mathrm{C}$ ; l'autre armature porte $-q$.
:::

::: attention Erreur fréquente
Confondre micro ($10^{-6}$) et milli ($10^{-3}$) : $680\ \mu\mathrm{F} = 6{,}80 \times 10^{-4}\ \mathrm{F}$, et non $0{,}68\ \mathrm{F}$.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Temps caractéristique",
            "partie": "Le circuit RC série",
            "enonce": r"Calculer le temps caractéristique $\tau$ de la décharge, en secondes.",
            "nature": "nombre",
            "reponses": ["68"],
            "placeholder": "en s",
            "tolerance": 0.5,
            "acceptees": ["68", "68,0", "68.0"],
            "refusees": ["0.068", "68000", "147", "6.8"],
            "explication": r"""1. **Relation** : $\tau = RC$, en secondes si $R$ est en ohms et $C$ en farads.
2. **Conversions** : $R = 100\ \mathrm{k\Omega} = 1{,}00 \times 10^{5}\ \Omega$ et $C = 6{,}80 \times 10^{-4}\ \mathrm{F}$.
3. **Calcul** : $\tau = 1{,}00 \times 10^{5} \times 6{,}80 \times 10^{-4} = 68\ \mathrm{s}$.
4. **Contrôle d'unité** : $\Omega \times \mathrm{F} = \dfrac{\mathrm{V}}{\mathrm{A}} \times \dfrac{\mathrm{C}}{\mathrm{V}} = \dfrac{\mathrm{C}}{\mathrm{A}} = \mathrm{s}$.

::: resultat
$\tau = RC = 68\ \mathrm{s}$.
:::

::: attention Erreur fréquente
Oublier les préfixes (kilo, micro) : le produit $100 \times 680$ ne donne pas des secondes. Convertir **avant** de multiplier.
:::""",
        },
        {
            "id": "x3",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Allure de la décharge",
            "partie": "Le circuit RC série",
            "enonce": r"Parmi les affirmations suivantes sur la décharge du condensateur après le relâchement du bouton, lesquelles sont exactes ?",
            "choix": [
                r"La tension $u$ décroît de façon exponentielle, de $15\ \mathrm{V}$ vers $0$.",
                r"À $t = \tau$, la tension vaut $63\ \%$ de $U_0$, soit environ $9{,}5\ \mathrm{V}$.",
                r"La tangente à la courbe $u(t)$ à $t = 0$ coupe l'axe des temps à $t = \tau$.",
                r"Le condensateur est complètement déchargé au bout de $68\ \mathrm{s}$.",
                r"L'intensité du courant dans $R$ est maximale au début de la décharge : $0{,}15\ \mathrm{mA}$.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Exponentielle** : exact ; $u(t) = 15\,\mathrm{e}^{-t/68}$ décroît de $15\ \mathrm{V}$ vers $0$ (figure).
2. **Tension à $t = \tau$** : faux ; pendant une décharge, $u(\tau) = U_0\,\mathrm{e}^{-1} \approx 0{,}37 \times 15 \approx 5{,}5\ \mathrm{V}$. Les $63\ \%$ concernent la charge.
3. **Tangente à l'origine** : exact ; sa pente vaut $-\dfrac{U_0}{\tau}$, elle atteint $0$ à $t = \tau$.
4. **Durée de la décharge** : faux ; à $68\ \mathrm{s}$, il reste $37\ \%$ de la tension. La décharge est pratiquement terminée vers $5\,\tau = 340\ \mathrm{s}$.
5. **Intensité** : exact ; $i = \dfrac{u}{R}$ est maximale quand $u$ l'est : $i(0) = \dfrac{15}{1{,}00 \times 10^{5}} = 1{,}5 \times 10^{-4}\ \mathrm{A} = 0{,}15\ \mathrm{mA}$.

::: resultat
Affirmations exactes : décroissance exponentielle ; tangente à l'origine qui coupe l'axe en $\tau$ ; intensité maximale de $0{,}15\ \mathrm{mA}$ au début.
:::

::: attention Erreur fréquente
Appliquer les $63\ \%$ de la charge à une décharge : à $t = \tau$, une décharge a **perdu** $63\ \%$ de la tension ; il en **reste** $37\ \%$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Durée d'éclairage",
            "partie": "Le circuit RC série",
            "enonce": r"Combien de temps la lampe reste-t-elle allumée après le relâchement du bouton ? Réponse en secondes.",
            "nature": "nombre",
            "reponses": ["109"],
            "placeholder": "en s",
            "tolerance": 2,
            "acceptees": ["109", "110", "109,4"],
            "refusees": ["68", "340", "47", "15"],
            "explication": r"""1. **Condition d'extinction** : la lampe s'éteint quand $u(t) = U_s$, soit $U_0\,\mathrm{e}^{-t/\tau} = U_s$.
2. **Isoler l'exponentielle** : $\mathrm{e}^{-t/\tau} = \dfrac{U_s}{U_0} = \dfrac{3{,}0}{15} = 0{,}20$.
3. **Logarithme** : $-\dfrac{t}{\tau} = \ln 0{,}20$, donc $t = \tau \ln \dfrac{U_0}{U_s} = 68 \ln 5$.
4. **Calcul** : $t = 68 \times 1{,}609 \approx 109\ \mathrm{s}$, soit environ $1\ \mathrm{min}\ 49\ \mathrm{s}$ (figure).

::: resultat
La lampe reste allumée $t = \tau \ln 5 \approx 109\ \mathrm{s}$.
:::

::: attention Erreur fréquente
Répondre $\tau = 68\ \mathrm{s}$ ou $5\,\tau = 340\ \mathrm{s}$ : la durée d'éclairage dépend du **seuil** de la commande ; il faut résoudre $u(t) = U_s$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Régler la durée",
            "partie": "Le circuit RC série",
            "enonce": r"Le syndic de l'immeuble souhaite un éclairage deux fois plus long, sans changer le condensateur, le générateur ni la commande. Quelle résistance faut-il utiliser ?",
            "choix": [
                r"$200\ \mathrm{k\Omega}$",
                r"$50\ \mathrm{k\Omega}$",
                r"$141\ \mathrm{k\Omega}$",
                r"$400\ \mathrm{k\Omega}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Durée d'éclairage** : $t = RC \ln \dfrac{U_0}{U_s}$ ; avec $C$, $U_0$ et $U_s$ fixés, elle est proportionnelle à $R$.
2. **Conséquence** : pour doubler la durée, il faut doubler $R$ : $R' = 2 \times 100 = 200\ \mathrm{k\Omega}$.
3. **Contrôle** : $\tau' = 2{,}00 \times 10^{5} \times 6{,}80 \times 10^{-4} = 136\ \mathrm{s}$ et $t' = 136 \ln 5 \approx 219\ \mathrm{s}$, bien le double de $109\ \mathrm{s}$.

::: resultat
$R' = 200\ \mathrm{k\Omega}$ : la lampe reste allumée environ $219\ \mathrm{s}$.
:::

::: attention Erreur fréquente
Diminuer $R$ en pensant « laisser passer plus de courant pour éclairer plus longtemps » : une résistance plus **faible** vide le condensateur plus **vite**.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Courant moyen de décharge",
            "partie": "Intensité d’un courant variable",
            "enonce": r"Pendant que la lampe est allumée, la charge du condensateur diminue. Calculer l'intensité moyenne du courant de décharge sur cette durée, en microampères.",
            "nature": "nombre",
            "reponses": ["75"],
            "placeholder": "en µA",
            "tolerance": 1.5,
            "acceptees": ["75", "74,6", "74.6", "74,5"],
            "refusees": ["93", "150", "30", "0.075"],
            "explication": r"""1. **Charge perdue** : de $q_0 = C\,U_0$ à $q_s = C\,U_s$, donc $\Delta q = C\,(U_0 - U_s) = 6{,}80 \times 10^{-4} \times 12 \approx 8{,}2 \times 10^{-3}\ \mathrm{C}$ (figure).
2. **Durée** : la lampe reste allumée $\Delta t \approx 109\ \mathrm{s}$ (question précédente).
3. **Intensité moyenne** : $i_{\text{moy}} = \dfrac{\Delta q}{\Delta t} = \dfrac{8{,}16 \times 10^{-3}}{109{,}4} \approx 7{,}5 \times 10^{-5}\ \mathrm{A}$, soit $75\ \mu\mathrm{A}$.
4. **Cohérence** : l'intensité instantanée $\dfrac{u}{R}$ passe de $150\ \mu\mathrm{A}$ à $30\ \mu\mathrm{A}$ ; la moyenne est bien entre les deux.

::: resultat
$i_{\text{moy}} = \dfrac{C\,(U_0 - U_s)}{\Delta t} \approx 75\ \mu\mathrm{A}$.
:::

::: attention Erreur fréquente
Prendre toute la charge initiale ($\dfrac{C\,U_0}{\Delta t} \approx 93\ \mu\mathrm{A}$) : à l'extinction, le condensateur n'est pas vide ; il porte encore $C\,U_s$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Changer de seuil",
            "partie": "Le circuit RC série",
            "enonce": r"On remplace la commande par un modèle dont le seuil vaut $7{,}5\ \mathrm{V}$, soit $2{,}5$ fois plus que $3{,}0\ \mathrm{V}$. La lampe reste alors allumée $2{,}5$ fois moins longtemps.",
            "reponse": False,
            "explication": r"""1. **Nouvelle durée** : $t' = \tau \ln \dfrac{U_0}{U'_s} = 68 \ln \dfrac{15}{7{,}5} = 68 \ln 2 \approx 47\ \mathrm{s}$.
2. **Ancienne durée** : $t = 68 \ln 5 \approx 109\ \mathrm{s}$.
3. **Rapport** : $\dfrac{109}{47} = \dfrac{\ln 5}{\ln 2} \approx 2{,}3$, et non $2{,}5$ (figure).
4. **Raison** : la durée dépend du **logarithme** du rapport $\dfrac{U_0}{U_s}$, pas du seuil de façon proportionnelle.

::: resultat
Faux : la lampe reste allumée environ $47\ \mathrm{s}$ au lieu de $109\ \mathrm{s}$, soit $2{,}3$ fois moins longtemps.
:::

::: attention Erreur fréquente
Raisonner par proportionnalité sur une loi exponentielle : seuls des rapports de **logarithmes** comparent les durées.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Doubler la capacité",
            "partie": "Le circuit RC série",
            "enonce": r"On remplace le condensateur par un modèle de capacité double, $1\,360\ \mu\mathrm{F}$, tout le reste étant inchangé. Quelles affirmations sont exactes ?",
            "choix": [
                r"Le temps caractéristique double : $\tau' = 136\ \mathrm{s}$.",
                r"La lampe reste allumée environ $219\ \mathrm{s}$.",
                r"La charge stockée à la fin de l'appui double : environ $2{,}0 \times 10^{-2}\ \mathrm{C}$.",
                r"Juste après l'appui, la tension aux bornes du condensateur vaut $30\ \mathrm{V}$.",
                r"Au début de la décharge, l'intensité du courant dans $R$ est deux fois plus grande.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Temps caractéristique** : exact ; $\tau' = R \times 2C = 2\,\tau = 136\ \mathrm{s}$.
2. **Durée d'éclairage** : exact ; $t' = 136 \ln 5 \approx 219\ \mathrm{s}$, le double de $109\ \mathrm{s}$ (figure).
3. **Charge** : exact ; $q' = 2C \times U_0 = 1{,}36 \times 10^{-3} \times 15 \approx 2{,}0 \times 10^{-2}\ \mathrm{C}$.
4. **Tension initiale** : faux ; le condensateur se charge sous le générateur : $u = U_0 = 15\ \mathrm{V}$ quelle que soit sa capacité.
5. **Intensité initiale** : faux ; $i(0) = \dfrac{U_0}{R} = 0{,}15\ \mathrm{mA}$ ne dépend pas de $C$. Le courant dure plus longtemps, il n'est pas plus intense.

::: resultat
Exactes : $\tau' = 136\ \mathrm{s}$, éclairage d'environ $219\ \mathrm{s}$, charge doublée. Tension et intensité initiales inchangées.
:::

::: attention Erreur fréquente
Croire qu'un condensateur plus gros « monte plus haut » en tension : il stocke plus de **charge** sous la même tension, ce qui allonge la décharge.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
