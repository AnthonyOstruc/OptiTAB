# -*- coding: utf-8 -*-
"""Quiz du chapitre « Circuit RC et capteurs capacitifs » (physique-chimie Terminale, notion 457).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbes q(t), u(t) de charge et de décharge CALCULÉES, rampe de tension, droite
d'étalonnage, circuit RC en convention récepteur, condensateur plan, capteurs capacitifs, minuterie).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_458.txt).
Données différentes du cours (2,0 mA et 5,0 s, 2,0 mC en 4,0 s, plaques de 1,0 cm² à 0,10 mm, 100 µF et 2,0 V/s,
10 kΩ-100 µF-5,0 V, 220 µF-12 V-47 kΩ, 5,0 V et 4,0 V à 0,80 s, écran 2,0/3,0 pF, humidité 180/200 pF) et des
exercices (470 µF, 0,50 mA, 2,2 kΩ-10 µF-6,0 V, 1,0 kΩ, 1 000 µF-9,0 V-4,7 kΩ, défibrillateur, bouton 10 pF,
12 V-100 Ω, jauge 50/250 pF, accéléromètre 2,0 µm, flash 100 µF-300 V) : 25 mA pendant 2,0 min, 4,5 mC en 3,0 s,
plaques de 4,0 cm² à 0,050 mm, 82 µF et 4,8 V en 1,2 s, 33 kΩ-47 µF-24 V, 68 kΩ-22 µF-4,5 V, décharge 10 V avec
1,5 µF (τ = 18 ms), 7,2 V et 5,4 V à 2,1 s, 4,5 V et 1,5 kΩ, capteur de pression 120/148 pF (2,0 MΩ, 272 µs),
capteur de déplacement 2,0 cm² à 0,40 mm (4,0 MΩ, 22,1 µs), minuterie 680 µF-15 V-100 kΩ, seuils 3,0 V et 7,5 V.
"""

_CHAPITRE = {
    "notion": 457,
    "titre": "Circuit RC et capteurs capacitifs",
    "parties": [
        "Intensité d’un courant variable",
        "Le condensateur",
        "Le circuit RC série",
        "Les capteurs capacitifs",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : intensité et condensateur
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Charge transportée par un courant",
        "partie": "Intensité d’un courant variable",
        "enonce": r"Un courant d'intensité constante $I = 25\ \mathrm{mA}$ circule pendant $2{,}0\ \mathrm{min}$. Il transporte une charge électrique de $50\ \mathrm{mC}$.",
        "reponse": False,
        "explication": r"""1. **Relation** : à intensité constante, la charge transportée vaut $q = I\,\Delta t$, avec $I$ en ampères et $\Delta t$ en secondes.
2. **Conversions** : $I = 25\ \mathrm{mA} = 0{,}025\ \mathrm{A}$ et $\Delta t = 2{,}0\ \mathrm{min} = 120\ \mathrm{s}$.
3. **Calcul** : $q = 0{,}025 \times 120 = 3{,}0\ \mathrm{C}$ (figure : $q$ croît linéairement avec $t$).
4. **Origine de l'erreur** : $50\ \mathrm{mC}$ correspond à $0{,}025 \times 2{,}0$, c'est-à-dire à une durée laissée en minutes.

::: resultat
Faux : $q = I\,\Delta t = 0{,}025 \times 120 = 3{,}0\ \mathrm{C}$.
:::

::: attention Erreur fréquente
Laisser la durée en minutes : dans $q = I\,\Delta t$, la charge est en coulombs si $I$ est en ampères et $\Delta t$ en **secondes**.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une intensité sur q(t)",
        "partie": "Intensité d’un courant variable",
        "enonce": r"La courbe donne la charge $q$ portée par l'armature positive d'un condensateur au cours du temps (figure). Déterminer l'intensité du courant entre $t = 0$ et $t = 3{,}0\ \mathrm{s}$, en milliampères.",
        "figure": "a2_enonce",
        "nature": "nombre",
        "reponses": ["1.5"],
        "placeholder": "en mA",
        "tolerance": 0.05,
        "acceptees": ["1,5", "1.5", "1,50"],
        "refusees": ["4.5", "0.67", "0.0015", "13.5"],
        "explication": r"""1. **Relation** : $i = \dfrac{\mathrm{d}q}{\mathrm{d}t}$ ; sur une portion rectiligne, l'intensité est la pente $\dfrac{\Delta q}{\Delta t}$.
2. **Lecture** : entre $0$ et $3{,}0\ \mathrm{s}$, $q$ passe de $0$ à $4{,}5\ \mathrm{mC}$, soit $\Delta q = 4{,}5 \times 10^{-3}\ \mathrm{C}$ (figure).
3. **Calcul** : $i = \dfrac{4{,}5 \times 10^{-3}}{3{,}0} = 1{,}5 \times 10^{-3}\ \mathrm{A}$, soit $1{,}5\ \mathrm{mA}$.
4. **Après $3{,}0\ \mathrm{s}$** : $q$ reste constante, la pente est nulle : plus aucun courant ne circule.

::: resultat
$i = 1{,}5\ \mathrm{mA}$ entre $0$ et $3{,}0\ \mathrm{s}$.
:::

::: attention Erreur fréquente
Répondre $4{,}5$ (la charge lue, pas l'intensité) ou inverser le rapport ($\dfrac{\Delta t}{\Delta q}$) : l'intensité est un **débit** de charges, en coulombs par seconde.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Capacité d'un condensateur plan",
        "partie": "Le condensateur",
        "enonce": r"Un condensateur plan est formé de deux armatures de surface $S = 4{,}0\ \mathrm{cm^2}$, séparées par une épaisseur $e = 0{,}050\ \mathrm{mm}$ d'air (figure). Sa capacité vaut $C = \dfrac{\varepsilon_0\,S}{e}$, avec $\varepsilon_0 = 8{,}85 \times 10^{-12}\ \mathrm{F\cdot m^{-1}}$. Quelle est sa capacité ?",
        "figure": "a3_enonce",
        "choix": [
            r"$71\ \mathrm{pF}$",
            r"$0{,}71\ \mu\mathrm{F}$",
            r"$0{,}071\ \mathrm{pF}$",
            r"$1{,}1\ \mathrm{pF}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Conversions** : $S = 4{,}0\ \mathrm{cm^2} = 4{,}0 \times 10^{-4}\ \mathrm{m^2}$ ($1\ \mathrm{cm^2} = 10^{-4}\ \mathrm{m^2}$) et $e = 0{,}050\ \mathrm{mm} = 5{,}0 \times 10^{-5}\ \mathrm{m}$.
2. **Calcul** : $C = \dfrac{8{,}85 \times 10^{-12} \times 4{,}0 \times 10^{-4}}{5{,}0 \times 10^{-5}} \approx 7{,}1 \times 10^{-11}\ \mathrm{F}$.
3. **Avec un préfixe** : $7{,}1 \times 10^{-11}\ \mathrm{F} = 71\ \mathrm{pF}$, un ordre de grandeur typique des petits condensateurs.
4. **Les autres valeurs** : $0{,}71\ \mu\mathrm{F}$ vient de $S$ laissée en $\mathrm{cm^2}$, $0{,}071\ \mathrm{pF}$ de $e$ laissée en millimètres, $1{,}1\ \mathrm{pF}$ du rapport inversé $\dfrac{\varepsilon_0\,e}{S}$.

::: resultat
$C \approx 7{,}1 \times 10^{-11}\ \mathrm{F} = 71\ \mathrm{pF}$.
:::

::: attention Erreur fréquente
Convertir les $\mathrm{cm^2}$ comme des $\mathrm{cm}$ : $1\ \mathrm{cm^2} = 10^{-4}\ \mathrm{m^2}$, et non $10^{-2}$. La capacité augmente avec la surface et **diminue** quand l'épaisseur augmente.
:::""",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Le condensateur en charge",
        "partie": "Le condensateur",
        "enonce": r"Parmi les affirmations suivantes sur un condensateur, lesquelles sont exactes ?",
        "choix": [
            r"Pendant la charge, des électrons traversent l'isolant d'une armature à l'autre.",
            r"Les deux armatures portent des charges opposées, $q$ et $-q$.",
            r"La tension aux bornes d'un condensateur peut passer brutalement d'une valeur à une autre.",
            r"Sous une tension constante, un condensateur chargé n'est traversé par aucun courant.",
            r"Doubler la tension aux bornes d'un condensateur double la charge qu'il stocke.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Isolant** : faux ; aucun électron ne traverse l'isolant. Pendant la charge, des électrons quittent l'armature reliée au pôle $+$ et s'accumulent sur l'autre, en passant par le circuit extérieur (figure).
2. **Charges opposées** : exact ; une armature porte $q$, l'autre $-q$.
3. **Continuité** : faux ; $i = C\,\dfrac{\mathrm{d}u}{\mathrm{d}t}$ : un saut de tension exigerait une intensité infinie.
4. **Régime permanent** : exact ; si $u$ est constante, $\dfrac{\mathrm{d}u}{\mathrm{d}t} = 0$ donc $i = 0$.
5. **Proportionnalité** : exact ; $q = C\,u$ : si $u$ double, $q$ double.

::: resultat
Affirmations exactes : charges $q$ et $-q$ ; aucun courant sous tension constante ; $q$ proportionnelle à $u$.
:::

::: attention Erreur fréquente
Imaginer un courant qui « traverse » le condensateur. Le courant circule dans les fils ; les charges s'**accumulent** sur les armatures, de part et d'autre de l'isolant.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Intensité et pente de u(t)",
        "partie": "Le condensateur",
        "enonce": r"La tension aux bornes d'un condensateur de capacité $C = 82\ \mu\mathrm{F}$, en convention récepteur, évolue comme sur la figure. Calculer l'intensité du courant qui le traverse entre $t = 0$ et $t = 1{,}2\ \mathrm{s}$, en microampères.",
        "figure": "a5_enonce",
        "nature": "nombre",
        "reponses": ["328"],
        "placeholder": "en µA",
        "tolerance": 4,
        "acceptees": ["328", "330", "328,0"],
        "refusees": ["0.328", "394", "20.5"],
        "explication": r"""1. **Relation** : $i = C\,\dfrac{\mathrm{d}u}{\mathrm{d}t}$ ; sur la portion rectiligne, $\dfrac{\mathrm{d}u}{\mathrm{d}t}$ est la pente de la droite.
2. **Pente** : $\dfrac{\Delta u}{\Delta t} = \dfrac{4{,}8 - 0}{1{,}2 - 0} = 4{,}0\ \mathrm{V\cdot s^{-1}}$ (figure).
3. **Intensité** : $i = 82 \times 10^{-6} \times 4{,}0 = 3{,}28 \times 10^{-4}\ \mathrm{A}$, soit $328\ \mu\mathrm{A}$.
4. **Ensuite** : la tension reste égale à $4{,}8\ \mathrm{V}$ ; la pente est nulle, donc $i = 0$.

::: resultat
$i \approx 328\ \mu\mathrm{A}$ (soit $0{,}33\ \mathrm{mA}$) entre $0$ et $1{,}2\ \mathrm{s}$.
:::

::: attention Erreur fréquente
Multiplier la capacité par la **tension** ($C\,u = 394\ \mu\mathrm{C}$, une charge) au lieu de la **pente** $\dfrac{\mathrm{d}u}{\mathrm{d}t}$ : l'intensité dépend de la rapidité de variation de $u$, pas de sa valeur.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : le circuit RC série
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Charge à t = τ",
        "partie": "Le circuit RC série",
        "enonce": r"Un condensateur de $47\ \mu\mathrm{F}$, initialement déchargé, se charge sous $E = 24\ \mathrm{V}$ à travers une résistance de $33\ \mathrm{k\Omega}$. Au bout d'une durée égale à $\tau = RC \approx 1{,}55\ \mathrm{s}$, la tension à ses bornes vaut $24\ \mathrm{V}$ : il est complètement chargé.",
        "reponse": False,
        "explication": r"""1. **Temps caractéristique** : $\tau = RC = 33 \times 10^{3} \times 47 \times 10^{-6} \approx 1{,}55\ \mathrm{s}$.
2. **Tension à $t = \tau$** : $u(\tau) = E\left(1 - \mathrm{e}^{-1}\right) \approx 0{,}63\,E = 0{,}63 \times 24 \approx 15{,}2\ \mathrm{V}$ (figure).
3. **Fin de la charge** : $u$ tend vers $E$ sans jamais l'atteindre exactement ; on considère la charge terminée vers $5\,\tau \approx 7{,}8\ \mathrm{s}$.

::: resultat
Faux : à $t = \tau$, $u \approx 15{,}2\ \mathrm{V}$, soit $63\ \%$ de $E$ ; la charge est pratiquement terminée vers $5\,\tau \approx 7{,}8\ \mathrm{s}$.
:::

::: attention Erreur fréquente
Croire que $\tau$ est la durée de la charge. C'est le temps pour atteindre $63\ \%$ de la valeur finale ; il faut environ $5\,\tau$ pour une charge complète.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Établir et résoudre l'équation",
        "partie": "Le circuit RC série",
        "enonce": r"On ferme l'interrupteur $K$ à $t = 0$ ; le condensateur est initialement déchargé (figure). Remettre dans l'ordre les étapes qui conduisent à l'expression de $u(t)$.",
        "figure": "b2_enonce",
        "etapes": [
            r"Écrire la loi des mailles : $E = u_R + u$",
            r"Dans cette relation, remplacer $u_R$ par $R\,i$ (loi d'Ohm)",
            r"Remplacer ensuite $i$ par $C\,\dfrac{\mathrm{d}u}{\mathrm{d}t}$, relation du condensateur",
            r"Obtenir l'équation $RC\,\dfrac{\mathrm{d}u}{\mathrm{d}t} + u = E$, du type $y' = a\,y + b$",
            r"Résoudre avec la condition initiale $u(0) = 0$ : $u(t) = E\left(1 - \mathrm{e}^{-t/\tau}\right)$, où $\tau = RC$",
        ],
        "explication": r"""1. **Loi des mailles** : la tension $E$ du générateur se partage entre la résistance et le condensateur, $E = u_R + u$ (figure).
2. **Loi d'Ohm** : en convention récepteur, $u_R = R\,i$.
3. **Condensateur** : $i = \dfrac{\mathrm{d}q}{\mathrm{d}t} = C\,\dfrac{\mathrm{d}u}{\mathrm{d}t}$, donc $u_R = RC\,\dfrac{\mathrm{d}u}{\mathrm{d}t}$.
4. **Équation différentielle** : $RC\,\dfrac{\mathrm{d}u}{\mathrm{d}t} + u = E$, soit $\dfrac{\mathrm{d}u}{\mathrm{d}t} = -\dfrac{1}{RC}\,u + \dfrac{E}{RC}$.
5. **Résolution** : $u(t) = K\,\mathrm{e}^{-t/\tau} + E$ ; $u(0) = 0$ impose $K = -E$, d'où $u(t) = E\left(1 - \mathrm{e}^{-t/\tau}\right)$.

::: resultat
Loi des mailles → loi d'Ohm → $i = C\,\dfrac{\mathrm{d}u}{\mathrm{d}t}$ → $RC\,\dfrac{\mathrm{d}u}{\mathrm{d}t} + u = E$ → $u(t) = E\left(1 - \mathrm{e}^{-t/\tau}\right)$.
:::

::: attention Erreur fréquente
Oublier la condition initiale et garder une constante $K$ inconnue, ou écrire $K = E$ : à $t = 0$, $u(0) = K + E = 0$ impose $K = -E$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Calculer u(t) en Python",
        "partie": "Le circuit RC série",
        "enonce": r"""Le programme calcule la tension aux bornes d'un condensateur qui se charge à travers une résistance, aux instants $\tau$, $2\tau$ et $3\tau$. Quelle est la dernière ligne affichée ?

```python
from math import exp
E, R, C = 4.5, 68e3, 22e-6
tau = R * C
for k in [1, 2, 3]:
    t = k * tau
    u = E * (1 - exp(-t / tau))
    print(round(t, 2), round(u, 1))
```""",
        "choix": [
            r"`4.49 4.3`",
            r"`4.49 0.2`",
            r"`3 4.3`",
            r"`4.49 4.5`",
        ],
        "bonne": 0,
        "explication": r"""1. **Temps caractéristique** : `tau = 68e3 * 22e-6`, soit $\tau = 1{,}496\ \mathrm{s}$.
2. **Dernier passage** : `k = 3`, donc `t = 3 * tau` $= 4{,}488$, arrondi à `4.49`.
3. **Tension** : $u = 4{,}5\left(1 - \mathrm{e}^{-3}\right) = 4{,}5 \times 0{,}950 \approx 4{,}28$, arrondi à `4.3`.
4. **Affichage complet** : `1.5 2.8`, puis `2.99 3.9`, puis `4.49 4.3` : $63\ \%$, $86\ \%$ puis $95\ \%$ de $E$.

::: resultat
`4.49 4.3`
:::

::: attention Erreur fréquente
Utiliser la formule de la décharge, $E\,\mathrm{e}^{-t/\tau}$ (`0.2`), ou croire le condensateur chargé à $100\ \%$ à $3\,\tau$ (`4.5`) : il n'en est qu'à $95\ \%$. La boucle affiche `t`, pas `k`.
:::""",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Exploiter une courbe de décharge",
        "partie": "Le circuit RC série",
        "enonce": r"Un condensateur de capacité $C = 1{,}5\ \mu\mathrm{F}$, chargé sous $U_0 = 10\ \mathrm{V}$, se décharge à partir de $t = 0$ dans une résistance $R$ inconnue (figure). Déterminer graphiquement le temps caractéristique, puis en déduire $R$, en kilohms.",
        "figure": "b4_enonce",
        "nature": "nombre",
        "reponses": ["12"],
        "placeholder": "en kΩ",
        "tolerance": 0.7,
        "acceptees": ["12", "12,0", "11,8", "12,2"],
        "refusees": ["0.012", "27", "18", "0.083"],
        "explication": r"""1. **Méthode des 37 %** : pendant la décharge, à $t = \tau$, $u = U_0\,\mathrm{e}^{-1} \approx 0{,}37 \times 10 = 3{,}7\ \mathrm{V}$.
2. **Lecture** : la courbe passe par $3{,}7\ \mathrm{V}$ à $t \approx 18\ \mathrm{ms}$ ; la tangente à l'origine coupe l'axe des temps au même instant (figure). Donc $\tau \approx 18\ \mathrm{ms}$.
3. **Résistance** : $\tau = RC$ donne $R = \dfrac{\tau}{C} = \dfrac{18 \times 10^{-3}}{1{,}5 \times 10^{-6}} = 1{,}2 \times 10^{4}\ \Omega$, soit $12\ \mathrm{k\Omega}$.

::: resultat
$\tau \approx 18\ \mathrm{ms}$ et $R \approx 12\ \mathrm{k\Omega}$.
:::

::: attention Erreur fréquente
Chercher $0{,}63\,U_0$ sur une courbe de **décharge** : à $t = \tau$, il **reste** $37\ \%$ de la tension initiale. Ne pas oublier de convertir les millisecondes et les microfarads.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "τ à partir d'un seul point",
        "partie": "Le circuit RC série",
        "enonce": r"Sous $E = 7{,}2\ \mathrm{V}$, un condensateur initialement déchargé atteint $u = 5{,}4\ \mathrm{V}$ à l'instant $t = 2{,}1\ \mathrm{s}$. En utilisant $u(t) = E\left(1 - \mathrm{e}^{-t/\tau}\right)$, calculer le temps caractéristique $\tau$, en secondes.",
        "nature": "nombre",
        "reponses": ["1.51"],
        "placeholder": "en s",
        "tolerance": 0.02,
        "acceptees": ["1,51", "1.51", "1,515", "1,5"],
        "refusees": ["2.8", "2.91", "3.33", "7.3"],
        "explication": r"""1. **Isoler l'exponentielle** : $1 - \mathrm{e}^{-t/\tau} = \dfrac{u}{E} = \dfrac{5{,}4}{7{,}2} = 0{,}75$, donc $\mathrm{e}^{-t/\tau} = 0{,}25$.
2. **Logarithme** : $\dfrac{t}{\tau} = -\ln 0{,}25 = \ln 4 \approx 1{,}386$.
3. **Calcul** : $\tau = \dfrac{2{,}1}{1{,}386} \approx 1{,}51\ \mathrm{s}$.
4. **Contrôle** : à $t = \tau$, $u = 0{,}63 \times 7{,}2 \approx 4{,}55\ \mathrm{V} < 5{,}4\ \mathrm{V}$ ; la mesure, prise plus tard ($2{,}1\ \mathrm{s} \approx 1{,}4\,\tau$), est cohérente (figure).

::: resultat
$\tau \approx 1{,}51\ \mathrm{s}$.
:::

::: attention Erreur fréquente
Écrire $\mathrm{e}^{-t/\tau} = 0{,}75$ au lieu de $0{,}25$ ($\tau \approx 7{,}3\ \mathrm{s}$, impossible puisque $u$ dépasse déjà $63\ \%$ de $E$), ou multiplier par $\ln 4$ au lieu de diviser.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : intensité de charge et capteurs capacitifs
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'intensité à la fermeture",
        "partie": "Le circuit RC série",
        "enonce": r"Un condensateur déchargé est relié, à $t = 0$, à une source $E = 4{,}5\ \mathrm{V}$ à travers une résistance $R = 1{,}5\ \mathrm{k\Omega}$. Juste après la fermeture, l'intensité du courant vaut $3{,}0\ \mathrm{mA}$, alors que la tension aux bornes du condensateur est encore nulle.",
        "reponse": True,
        "explication": r"""1. **Tension continue** : la tension aux bornes d'un condensateur ne peut pas sauter ; juste après la fermeture, $u = 0$.
2. **Loi des mailles** : $E = R\,i + u$ avec $u = 0$, donc $i = \dfrac{E}{R} = \dfrac{4{,}5}{1{,}5 \times 10^{3}} = 3{,}0 \times 10^{-3}\ \mathrm{A}$.
3. **Saut d'intensité** : $i$ passe brutalement de $0$ à $3{,}0\ \mathrm{mA}$, puis décroît comme $\dfrac{E}{R}\,\mathrm{e}^{-t/\tau}$ (figure).
4. **Interprétation** : le condensateur déchargé se comporte d'abord comme un fil, puis, chargé, comme un interrupteur ouvert.

::: resultat
Vrai : $i(0) = \dfrac{E}{R} = 3{,}0\ \mathrm{mA}$ et $u(0) = 0$.
:::

::: attention Erreur fréquente
Croire que l'intensité part de zéro comme la tension. C'est l'inverse : la tension est continue, l'intensité peut sauter ; elle est **maximale** à la fermeture.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Ce qui varie dans un capteur",
        "partie": "Les capteurs capacitifs",
        "enonce": r"Dans un condensateur plan, $C = \dfrac{\varepsilon\,S}{e}$. Associer chaque capteur (ou étape de mesure) à la grandeur qui varie ou qui est mesurée.",
        "gauche": [
            r"Accéléromètre : une armature mobile, montée sur ressorts, face à une armature fixe",
            r"Capteur d'humidité : un isolant en polymère qui absorbe la vapeur d'eau",
            r"Capteur de déplacement : une armature glisse parallèlement à l'autre",
            r"Électronique de mesure, à travers une résistance $R$ connue",
        ],
        "droite": [
            r"La distance $e$ entre les armatures",
            r"La permittivité $\varepsilon$ de l'isolant",
            r"La surface $S$ des armatures en regard",
            r"Le temps caractéristique $\tau$, d'où $C = \dfrac{\tau}{R}$",
        ],
        "explication": r"""1. **Accéléromètre** : par inertie, l'armature mobile se rapproche ou s'éloigne : $e$ varie (figure).
2. **Humidité** : le polymère absorbe la vapeur d'eau, ce qui modifie son $\varepsilon$.
3. **Déplacement** : quand une armature glisse, la partie des armatures face à face, donc $S$, change.
4. **Mesure** : l'électronique charge le capteur à travers $R$, mesure $\tau = RC$ et en déduit $C = \dfrac{\tau}{R}$, puis la grandeur grâce à l'étalonnage.

::: resultat
Accéléromètre → $e$ ; humidité → $\varepsilon$ ; déplacement → $S$ ; mesure → $\tau$, puis $C = \dfrac{\tau}{R}$.
:::

::: attention Erreur fréquente
Penser que le capteur mesure directement la grandeur physique. Il ne fournit qu'une capacité, qu'il faut **étalonner** pour remonter à l'accélération, à l'humidité ou à la position.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Utiliser une loi d'étalonnage",
        "partie": "Les capteurs capacitifs",
        "enonce": r"La capacité d'un capteur de pression varie avec la pression $P$ selon la droite d'étalonnage de la figure. Le capteur est chargé à travers une résistance $R = 2{,}0\ \mathrm{M\Omega}$ ; on mesure un temps caractéristique $\tau = 272\ \mu\mathrm{s}$. Déterminer la pression, en bars.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["4.0"],
        "placeholder": "en bar",
        "tolerance": 0.1,
        "acceptees": ["4", "4,0", "4.0"],
        "refusees": ["136", "16", "34", "8.0"],
        "explication": r"""1. **Capacité** : $\tau = RC$ donne $C = \dfrac{\tau}{R} = \dfrac{272 \times 10^{-6}}{2{,}0 \times 10^{6}} = 1{,}36 \times 10^{-10}\ \mathrm{F}$, soit $136\ \mathrm{pF}$.
2. **Loi d'étalonnage** : la droite passe par $120\ \mathrm{pF}$ à $0\ \mathrm{bar}$ et $148\ \mathrm{pF}$ à $7\ \mathrm{bar}$ : $C = 120 + 4{,}0\,P$ ($C$ en pF, $P$ en bar).
3. **Pression** : $P = \dfrac{136 - 120}{4{,}0} = 4{,}0\ \mathrm{bar}$, ce que confirme la lecture graphique (figure).

::: resultat
$C = 136\ \mathrm{pF}$, donc $P \approx 4{,}0\ \mathrm{bar}$.
:::

::: attention Erreur fréquente
S'arrêter à la capacité ($136$) ou oublier l'ordonnée à l'origine de la loi d'étalonnage ($\dfrac{136}{4{,}0} = 34$) : la loi est **affine**, pas linéaire.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Influence de R et de C",
        "partie": "Le circuit RC série",
        "enonce": r"Dans un circuit RC qui charge un condensateur sous une tension $E$, on double la résistance et on divise la capacité par $4$. Que devient la charge du condensateur ?",
        "choix": [
            r"Elle est deux fois plus rapide, et la tension finale reste $E$.",
            r"Elle est deux fois plus lente, et la tension finale reste $E$.",
            r"Elle est deux fois plus rapide, et la tension finale vaut $\dfrac{E}{2}$.",
            r"Elle est huit fois plus rapide, et la tension finale reste $E$.",
        ],
        "bonne": 0,
        "explication": r"""1. **Nouveau temps caractéristique** : $\tau' = (2R) \times \dfrac{C}{4} = \dfrac{RC}{2} = \dfrac{\tau}{2}$.
2. **Rapidité** : $\tau$ est divisé par $2$ : la charge est deux fois plus rapide ($63\ \%$ atteints en $\dfrac{\tau}{2}$).
3. **Valeur finale** : en fin de charge $i = 0$, donc $u_R = 0$ et $u = E$ : la tension finale ne dépend ni de $R$ ni de $C$ (figure).

::: resultat
Deux fois plus rapide ($\tau' = \dfrac{\tau}{2}$), avec la même tension finale $E$.
:::

::: attention Erreur fréquente
Penser que $R$ ou $C$ modifient la tension finale : ils ne fixent que la **rapidité** de la charge. Autre piège : multiplier les facteurs ($2 \times 4 = 8$) au lieu de faire le produit $2 \times \dfrac{1}{4}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Remonter à un déplacement",
        "partie": "Les capteurs capacitifs",
        "enonce": r"Un capteur de position est un condensateur plan à air : armatures de surface $S = 2{,}0\ \mathrm{cm^2}$, distantes de $e = 0{,}40\ \mathrm{mm}$ au repos (figure). On le charge à travers une résistance $R = 4{,}0\ \mathrm{M\Omega}$. L'armature mobile se déplace et le temps caractéristique mesuré devient $\tau' = 22{,}1\ \mu\mathrm{s}$. Calculer la nouvelle distance $e'$ entre les armatures, en millimètres. Donnée : $C = \dfrac{\varepsilon_0\,S}{e}$ avec $\varepsilon_0 = 8{,}85 \times 10^{-12}\ \mathrm{F\cdot m^{-1}}$.",
        "figure": "c5_enonce",
        "nature": "nombre",
        "reponses": ["0.32"],
        "placeholder": "en mm",
        "tolerance": 0.01,
        "acceptees": ["0,32", "0.32", "0,320"],
        "refusees": ["0.40", "0.08", "3.2", "0.50"],
        "explication": r"""1. **Au repos** : $C = \dfrac{8{,}85 \times 10^{-12} \times 2{,}0 \times 10^{-4}}{4{,}0 \times 10^{-4}} \approx 4{,}43\ \mathrm{pF}$, et $\tau = RC \approx 17{,}7\ \mu\mathrm{s}$.
2. **Nouvelle capacité** : $C' = \dfrac{\tau'}{R} = \dfrac{22{,}1 \times 10^{-6}}{4{,}0 \times 10^{6}} \approx 5{,}53 \times 10^{-12}\ \mathrm{F}$ : la capacité a augmenté.
3. **Nouvelle distance** : $e' = \dfrac{\varepsilon_0\,S}{C'} = \dfrac{8{,}85 \times 10^{-12} \times 2{,}0 \times 10^{-4}}{5{,}53 \times 10^{-12}} \approx 3{,}2 \times 10^{-4}\ \mathrm{m}$, soit $0{,}32\ \mathrm{mm}$.
4. **Interprétation** : l'armature s'est rapprochée de $0{,}08\ \mathrm{mm}$ ; une capacité plus grande correspond à une distance plus petite (figure).

::: resultat
$e' \approx 0{,}32\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Croire que la distance augmente avec la capacité : $C$ est **inversement** proportionnelle à $e$. Ne pas répondre $0{,}08\ \mathrm{mm}$, qui est le déplacement et non la nouvelle distance.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# ------------------------------------------------------------------ quiz 4 : l'épreuve de synthèse (exercice.py)
import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_457", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Intensité et condensateur",
        "intro": "Charge transportée, intensité lue sur une courbe, capacité d'un condensateur plan, charges des armatures et relation i = C du/dt.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le circuit RC série",
        "intro": "Temps caractéristique, équation de la charge, calcul en Python, lecture d'une décharge et τ à partir d'un seul point.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Intensité de charge et capteurs capacitifs",
        "intro": "Saut d'intensité à la fermeture, influence de R et de C, principe des capteurs capacitifs, étalonnage et mesure d'un déplacement.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
