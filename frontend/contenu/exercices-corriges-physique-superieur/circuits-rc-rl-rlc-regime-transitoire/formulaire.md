---
{
  "slug": "circuits-rc-rl-rlc-regime-transitoire",
  "titre": "Exercices corrigés de circuits RC, RL et RLC : régime transitoire",
  "titreCourt": "Circuits RC, RL et RLC : régime transitoire",
  "titreSeo": "Exercices corrigés circuits RC, RL et RLC : régime transitoire",
  "description": "4 exercices corrigés d’électrocinétique pour la prépa, le BUT et le BTS : charge d’un condensateur, bobine et circuit RL, oscillations amorties d’un RLC série.",
  "chapo": "Charge d’un condensateur et constante de temps, établissement et rupture du courant dans une bobine, oscillations libres amorties d’un circuit RLC, puis la réponse d’un RLC série à un échelon de tension : 4 exercices d’électrocinétique corrigés pas à pas, avec des schémas, pour la prépa, le BUT et le BTS.",
  "resume": "4 exercices : circuit RC, circuit RL, oscillations RLC, échelon de tension",
  "vignette": "carte-exercices-circuits-rc-rl-rlc-regime-transitoire",
  "theme": "Circuits RC, RL et RLC : régime transitoire",
  "section": "electricite",
  "niveaux": [
    "Supérieur"
  ],
  "cursus": [
    "MPSI",
    "PCSI",
    "PTSI",
    "MP2I",
    "BUT",
    "BTS"
  ],
  "ordre": 1,
  "publie": "2026-12-14",
  "modifie": "2026-12-14",
  "motsCles": [
    "exercices corrigés circuit RC",
    "charge d’un condensateur exercice corrigé",
    "constante de temps tau = RC",
    "circuit RL bobine exercice corrigé",
    "établissement du courant dans une bobine",
    "circuit RLC série régime transitoire",
    "oscillations libres amorties RLC",
    "régime pseudo-périodique critique apériodique",
    "facteur de qualité et pulsation propre",
    "réponse indicielle d’un circuit RLC",
    "énergie stockée dans un condensateur et une bobine",
    "électrocinétique PCSI MPSI exercices"
  ],
  "figures": [
    {
      "nom": "circuit-rc-serie-charge-d-un-condensateur",
      "alt": "Circuit série : un générateur de tension E = 12 V, un interrupteur K ouvert, un conducteur ohmique R = 10 kΩ et un condensateur C = 100 µF, d’abord déchargé ; le courant i est orienté dans le sens du circuit, les tensions u_R et u_C en convention récepteur"
    },
    {
      "nom": "loi-des-mailles-circuit-rc-equation-differentielle",
      "alt": "Le circuit RC, interrupteur fermé, avec la loi des mailles E = u_R + u_C, où u_R = Ri et i = C du_C/dt : la tension du condensateur vérifie RC du_C/dt + u_C = E"
    },
    {
      "nom": "charge-du-condensateur-u-c-de-t-constante-de-temps-tau",
      "alt": "Courbe de charge u_C(t) = E(1 − e^(−t/τ)) avec τ = RC = 1,0 s : elle part de 0 et tend vers E = 12 V, en pointillés rouges ; la tangente à l’origine, en orange, atteint E à t = τ ; points rouges à t = τ (7,6 V, soit 63 % de E) et à t = 3 s (95 % de E)"
    },
    {
      "nom": "courant-de-charge-i-de-t-discontinu-a-la-fermeture",
      "alt": "Intensité i(t) : nulle avant la fermeture, elle saute à E/R = 1,2 mA à t = 0, puis décroît en (E/R) e^(−t/τ) ; la tangente à l’origine, en orange, coupe l’axe des temps à t = τ = 1,0 s"
    },
    {
      "nom": "bilan-energetique-charge-condensateur-moitie-perdue",
      "alt": "Diagramme en barres du bilan d’énergie de la charge : le générateur fournit CE² = 14,4 mJ, le condensateur en stocke 7,2 mJ et la résistance en dissipe 7,2 mJ, soit la moitié, quelle que soit la valeur de R"
    },
    {
      "nom": "circuit-rl-bobine-commutateur-deux-positions",
      "alt": "Circuit RL : un générateur E = 10 V relié par un commutateur K à deux positions à un conducteur ohmique R = 100 Ω et à une bobine idéale L = 0,50 H ; en position 1, le générateur alimente le circuit ; en position 2, la résistance et la bobine sont refermées sur un fil ; K passe en position 1 à t = 0, puis en position 2 à t₀ = 50 ms"
    },
    {
      "nom": "loi-des-mailles-circuit-rl-equation-du-courant",
      "alt": "Le circuit RL, commutateur en position 1, avec la loi des mailles E = u_R + u_L, où u_R = Ri et u_L = L di/dt"
    },
    {
      "nom": "etablissement-du-courant-dans-une-bobine-tau-l-sur-r",
      "alt": "Établissement du courant i(t) = (E/R)(1 − e^(−t/τ)), avec τ = L/R = 5,0 ms : i part de 0, sans saut, et tend vers E/R = 100 mA ; il vaut 63 mA à t = τ (point rouge), instant où la tangente à l’origine, en orange, atteint 100 mA"
    },
    {
      "nom": "tensions-aux-bornes-de-la-bobine-et-de-la-resistance",
      "alt": "Tensions du circuit RL : u_L = E e^(−t/τ), en bleu, part de 10 V et tend vers 0 ; u_R = E − u_L, en vert, part de 0 et tend vers E = 10 V ; elles se croisent à t = τ ln 2 ≈ 3,5 ms, où chacune vaut 5 V"
    },
    {
      "nom": "rupture-du-courant-decroissance-exponentielle",
      "alt": "Courant sur 85 ms : établissement jusqu’à 100 mA, puis, après le basculement de K en position 2 à t₀ = 50 ms, décroissance exponentielle i = (E/R) e^(−(t − t₀)/τ), sans saut ; la tangente orange coupe l’axe 5 ms après t₀ ; l’énergie ½LI² = 2,5 mJ est dissipée dans R"
    },
    {
      "nom": "circuit-rlc-serie-libre-condensateur-charge",
      "alt": "Circuit RLC série libre : une bobine idéale L = 0,10 H, un interrupteur K, un conducteur ohmique R réglable et un condensateur C = 10 µF chargé sous U₀ = 10 V, la charge +q étant sur l’armature reliée à R ; le courant i et les tensions u_L, u_R et u_C sont orientés en convention récepteur"
    },
    {
      "nom": "loi-des-mailles-rlc-equation-du-second-ordre",
      "alt": "Le circuit RLC, interrupteur fermé, avec la loi des mailles u_R + u_C + u_L = 0, où u_R = Ri, u_L = L di/dt et i = dq/dt = C du_C/dt"
    },
    {
      "nom": "regimes-pseudo-periodique-critique-aperiodique",
      "alt": "Tension u_C(t) sur 30 ms pour trois résistances, en partant de 10 V : R = 20 Ω, en bleu, oscillations amorties (régime pseudo-périodique, Q = 5) ; R = 200 Ω, en vert, régime critique (Q = 1/2), le retour à 0 le plus rapide sans oscillation ; R = 400 Ω, en orange, régime apériodique (Q = 1/4), plus lent"
    },
    {
      "nom": "pseudo-periode-et-enveloppe-exponentielle",
      "alt": "Oscillations amorties de u_C pour R = 20 Ω sur 40 ms : pseudo-période T ≈ 6,3 ms, flèche noire ; enveloppe ±U₀ e^(−t/τ) en pointillés rouges, avec τ = 2L/R = 10 ms ; les maximums, points rouges à t = 0, T et 2T, sont multipliés par e^(−T/τ) ≈ 0,53 d’une pseudo-période à la suivante"
    },
    {
      "nom": "circuit-rlc-serie-echelon-de-tension",
      "alt": "Circuit RLC série : un générateur E = 5,0 V, un interrupteur K ouvert, un conducteur ohmique R = 40 Ω, une bobine idéale L = 10 mH et un condensateur C = 1,0 µF déchargé ; le courant i et les tensions u_R, u_L et u_C sont orientés en convention récepteur"
    },
    {
      "nom": "conditions-initiales-bobine-et-condensateur-a-t-0-plus",
      "alt": "Le circuit à t = 0⁺ : la bobine est remplacée par un interrupteur ouvert, car i(0⁺) = 0, et le condensateur par un fil, car u_C(0⁺) = 0 ; donc u_R = Ri = 0 et toute la tension E se retrouve aux bornes de la bobine, u_L = E"
    },
    {
      "nom": "racines-de-l-equation-caracteristique-plan-complexe",
      "alt": "Plan complexe, partie réelle Re et partie imaginaire Im : les deux racines r₊ et r₋ = −λ ± jω de l’équation caractéristique, points rouges conjugués sur le cercle de rayon ω₀ en pointillés, avec λ = 2,0 × 10³ s⁻¹ et ω ≈ 9,8 × 10³ rad/s"
    },
    {
      "nom": "reponse-indicielle-rlc-depassement-premier-maximum",
      "alt": "Réponse u_C(t) à l’échelon sur 3 ms : elle part de 0 avec une tangente horizontale, dépasse E = 5 V, en pointillés rouges, atteint son premier maximum, 7,6 V, à t₁ = π/ω ≈ 0,32 ms (point rouge), puis oscille autour de E en s’amortissant"
    },
    {
      "nom": "energies-generateur-stockee-et-dissipee-rlc",
      "alt": "Énergies au cours du temps, sur 3 ms : en orange, l’énergie fournie par le générateur, qui monte jusqu’à 38 µJ puis tend vers CE² = 25 µJ ; en bleu, l’énergie stockée dans L et C, qui passe par 29 µJ puis tend vers ½CE² = 12,5 µJ ; en rouge, l’énergie dissipée par effet Joule, qui croît vers 12,5 µJ"
    },
    {
      "nom": "carte-exercices-circuits-rc-rl-rlc-regime-transitoire",
      "alt": "Aperçu : exercices corrigés de circuits RC, RL et RLC du supérieur, avec quatre thèmes (charge d’un condensateur, bobine et circuit RL, oscillations amorties, sujet type concours) et une oscillation amortie sous son enveloppe exponentielle",
      "carte": true
    }
  ],
  "liees": [
    "physique-chimie/electrocinetique",
    "formulaires/equations-differentielles",
    "physique-chimie/lois-de-l-electricite",
    "exercices-corriges-physique-chimie/circuit-rc-condensateur-terminale"
  ],
  "faq": [
    [
      "Comment établir l’équation différentielle d’un circuit RC ?",
      "On écrit la loi des mailles, E = u_R + u_C, puis on remplace u_R par Ri et i par C du_C/dt, en convention récepteur. On obtient τ du_C/dt + u_C = E, avec τ = RC. Exemple : avec R = 2,2 kΩ et C = 470 µF, la constante de temps vaut τ = 2 200 × 470 × 10⁻⁶ ≈ 1,03 s."
    ],
    [
      "Comment lire la constante de temps sur une courbe de charge ?",
      "Deux méthodes : τ est l’instant où la tangente à l’origine coupe l’asymptote horizontale, ou l’instant où la grandeur a parcouru 63 % de sa variation totale, car 1 − e^(−1) ≈ 0,63. Exemple : si un condensateur chargé sous 10 V atteint 6,3 V au bout de 0,20 s, alors τ = 0,20 s."
    ],
    [
      "Pourquoi le courant dans une bobine ne peut-il pas varier brusquement ?",
      "Une bobine stocke l’énergie ½Li², qui ne peut pas varier instantanément : il faudrait une puissance infinie, et la tension u_L = L di/dt deviendrait infinie. Le courant est donc continu, alors que la tension aux bornes de la bobine peut sauter. Exemple : une bobine de 0,20 H parcourue par 2,0 A stocke ½ × 0,20 × 2,0² = 0,40 J, qu’il faut évacuer avant d’annuler le courant."
    ],
    [
      "Comment savoir si un circuit RLC série va osciller ?",
      "On compare son facteur de qualité Q = (1/R)√(L/C) à 1/2 : le circuit oscille, en régime pseudo-périodique, si Q > 1/2, c’est-à-dire si R est inférieure à la résistance critique R_c = 2√(L/C). Exemple : pour L = 1,0 H et C = 1,0 µF, R_c = 2√(10⁶) = 2 000 Ω ; avec R = 500 Ω, le circuit oscille."
    ],
    [
      "Comment trouver les conditions initiales d’un circuit à t = 0⁺ ?",
      "On part des deux grandeurs continues : la tension aux bornes de chaque condensateur et le courant dans chaque bobine gardent à t = 0⁺ leur valeur de t = 0⁻. On en déduit toutes les autres par la loi des mailles et la loi des nœuds. Exemple : un condensateur chargé sous 9 V, relié par la fermeture d’un interrupteur à une résistance de 1 kΩ, garde 9 V à t = 0⁺, et le courant saute à 9/1 000 = 9 mA."
    ],
    [
      "Quelle énergie est perdue pendant la charge d’un condensateur ?",
      "Quand un générateur de tension constante E charge un condensateur à travers une résistance, il fournit CE² ; le condensateur en stocke ½CE², et l’autre moitié est dissipée par effet Joule, quelle que soit la résistance. Exemple : pour C = 2,0 mF et E = 10 V, le générateur fournit 0,20 J, dont 0,10 J sont perdus."
    ]
  ]
}
---
<!-- optitab:1 -->

::: conseil Comment travailler avec ces exercices
- Les exercices vont du plus simple au **type concours** : circuit RC, circuit RL, oscillations libres d’un circuit RLC, puis la réponse d’un RLC série à un échelon de tension.
- Cherchez chaque exercice **seul, au brouillon**, puis ouvrez la correction détaillée : elle donne la méthode, chaque étape du calcul, le résultat et l’erreur fréquente à éviter.
- Commencez toujours par les **conditions initiales** : la tension aux bornes d’un condensateur et le courant dans une bobine sont continus, et beaucoup d’erreurs viennent de là.
:::

| Exercice | Thème | Niveau |
|---|---|---|
| 1 | Charge d’un condensateur (circuit RC) | Facile |
| 2 | Établissement et rupture du courant (circuit RL) | Moyen |
| 3 | Oscillations libres amorties (circuit RLC) | Moyen |
| 4 | Échelon de tension sur un RLC série | Type concours |

::: rappel Les lois et les conventions utilisées
- **Conventions** : $i$ est orienté dans le sens du circuit, et chaque dipôle passif est en convention récepteur : $u_R = Ri$, $i = C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t}$ et $u_L = L\,\dfrac{\mathrm{d}i}{\mathrm{d}t}$.
- **Continuité** : la tension $u_C$ aux bornes d’un condensateur et l’intensité $i$ du courant dans une bobine ne subissent jamais de saut, car les énergies $\dfrac{1}{2}Cu_C^2$ et $\dfrac{1}{2}Li^2$ varient sans discontinuité. En revanche, le courant dans un condensateur et la tension aux bornes d’une bobine peuvent sauter.
- **Premier ordre** : l’équation $\tau\,\dfrac{\mathrm{d}y}{\mathrm{d}t} + y = y_\infty$ a pour solution $y(t) = y_\infty + \left(y(0^+) - y_\infty\right)e^{-t/\tau}$, avec $\tau = RC$ ou $\tau = \dfrac{L}{R}$ ; $y$ a parcouru $63\,\%$ de sa variation totale à l’instant $\tau$.
- **Second ordre** : $\dfrac{\mathrm{d}^2y}{\mathrm{d}t^2} + \dfrac{\omega_0}{Q}\,\dfrac{\mathrm{d}y}{\mathrm{d}t} + \omega_0^2\,y = \omega_0^2\,y_\infty$ ; pour un RLC série, $\omega_0 = \dfrac{1}{\sqrt{LC}}$ et $Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}}$.
- **Régimes** : pseudo-périodique si $Q > \dfrac{1}{2}$, critique si $Q = \dfrac{1}{2}$, apériodique si $Q < \dfrac{1}{2}$. En régime pseudo-périodique, $y$ oscille à la pseudo-pulsation $\omega = \omega_0\sqrt{1 - \dfrac{1}{4Q^2}}$ sous une enveloppe en $e^{-\lambda t}$, avec $\lambda = \dfrac{\omega_0}{2Q}$.
- **Énergie** : un condensateur stocke $\dfrac{1}{2}Cu_C^2$, une bobine $\dfrac{1}{2}Li^2$, et un conducteur ohmique dissipe la puissance $Ri^2$ par effet Joule.
:::

Les lois de base sont rassemblées dans la page [électricité : toutes les lois et formules](/ressources-gratuites/physique-chimie/lois-de-l-electricite/), les formules de prépa (impédances, facteur de qualité, filtres) dans le [formulaire d’électrocinétique](/ressources-gratuites/physique-chimie/electrocinetique/), et la résolution des équations du premier et du second ordre dans le [formulaire des équations différentielles](/ressources-gratuites/formulaires/equations-differentielles/).

## Exercice 1 : Charge d’un condensateur dans un circuit RC {Supérieur}

*Constante de temps, continuité de la tension, bilan d’énergie · Facile · 25 minutes*

Un générateur idéal de tension continue, de force électromotrice $E = 12\,\mathrm{V}$, alimente à travers un interrupteur $K$ un conducteur ohmique de résistance $R = 10\,\mathrm{k\Omega}$ en série avec un condensateur de capacité $C = 100\,\mu\mathrm{F}$. Le condensateur est d’abord déchargé ; on ferme $K$ à l’instant $t = 0$. Les tensions sont orientées comme sur le schéma.

[IMAGE_1]

1. Établir l’équation différentielle vérifiée par la tension $u_C$ aux bornes du condensateur, l’écrire sous la forme $\tau\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + u_C = E$ et calculer la constante de temps $\tau$. Que vaut $u_C(0^+)$ ?
2. Résoudre cette équation. Calculer $u_C(\tau)$, puis la durée $t_{95}$ au bout de laquelle le condensateur est chargé à $95\,\%$.
3. En déduire l’intensité $i(t)$ du courant. Comparer $i(0^-)$ et $i(0^+)$ : le courant est-il continu ?
4. Calculer l’énergie fournie par le générateur pendant toute la charge, l’énergie stockée dans le condensateur et l’énergie dissipée par effet Joule dans le conducteur ohmique. Commenter.

[CORRECTION]

#### Question 1 : L’équation différentielle

::: methode
On écrit la loi des mailles, puis on exprime chaque tension en fonction de $u_C$ grâce aux relations des dipôles en convention récepteur : $u_R = Ri$ et $i = C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t}$. La condition initiale vient de la continuité de la tension aux bornes d’un condensateur.
:::

::: etape La loi des mailles
$$
\begin{aligned}
E &= u_R + u_C \\
&= Ri + u_C \\
&= RC\,\frac{\mathrm{d}u_C}{\mathrm{d}t} + u_C
\end{aligned}
$$
C’est la forme demandée, avec $\tau = RC$.
:::

::: etape La constante de temps
$$
\begin{aligned}
\tau &= RC \\
&= 10 \times 10^3 \times 100 \times 10^{-6} \\
&= 1{,}0\,\mathrm{s}
\end{aligned}
$$
Le produit d’une résistance par une capacité est bien une durée : $1\,\Omega \times 1\,\mathrm{F} = 1\,\mathrm{s}$.
:::

::: etape La condition initiale
L’énergie $\dfrac{1}{2}Cu_C^2$ du condensateur ne peut pas varier instantanément, sinon la puissance reçue serait infinie : la tension $u_C$ est continue. Comme le condensateur est déchargé avant la fermeture, $u_C(0^+) = u_C(0^-) = 0$.
:::

[IMAGE_2]

::: resultat
$\tau\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + u_C = E$, avec $\tau = RC = 1{,}0\,\mathrm{s}$, et $u_C(0^+) = 0$.
:::

::: attention Erreur fréquente
Écrire $\tau = \dfrac{R}{C}$ : on trouverait $10^8$, un nombre qui n’est même pas une durée. Pour retrouver la bonne formule, il suffit de vérifier l’unité : seul le produit $RC$ s’exprime en secondes.
:::

#### Question 2 : La charge du condensateur

::: methode
La solution d’une équation du premier ordre à coefficients constants est la somme de la solution générale de l’équation homogène, $A\,e^{-t/\tau}$, et d’une solution particulière constante. La constante $A$ se trouve avec la condition initiale, appliquée à la solution complète.
:::

::: etape La solution générale
L’équation homogène $\tau\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + u_C = 0$ a pour solutions $A\,e^{-t/\tau}$, et la constante $E$ est une solution particulière. Donc $u_C(t) = A\,e^{-t/\tau} + E$.
:::

::: etape La condition initiale
$u_C(0^+) = A + E = 0$, donc $A = -E$ et :
$$
u_C(t) = E\left(1 - e^{-t/\tau}\right)
$$
:::

::: etape Les valeurs numériques
$$
\begin{aligned}
u_C(\tau) &= E\left(1 - e^{-1}\right) \\
&= 12 \times 0{,}632 \\
&\approx 7{,}6\,\mathrm{V}
\end{aligned}
$$
soit $63\,\%$ de $E$. Le condensateur est chargé à $95\,\%$ quand $e^{-t/\tau} = 0{,}05$ :
$$
\begin{aligned}
t_{95} &= \tau \ln 20 \\
&\approx 3{,}0\,\mathrm{s}
\end{aligned}
$$
:::

[IMAGE_3]

::: resultat
$u_C(t) = E\left(1 - e^{-t/\tau}\right)$ ; $u_C(\tau) \approx 7{,}6\,\mathrm{V}$ et $t_{95} = \tau \ln 20 \approx 3{,}0\,\mathrm{s}$ : en pratique, on considère que la charge est terminée au bout de $3\tau$ à $5\tau$.
:::

::: attention Erreur fréquente
Écrire $u_C(t) = E\,e^{-t/\tau}$ : c’est la loi d’une décharge. Elle donnerait $u_C(0) = 12\,\mathrm{V}$, alors que le condensateur est déchargé ; il faut toujours vérifier la condition initiale sur la solution trouvée.
:::

#### Question 3 : Le courant de charge

::: methode
Le courant se déduit de la tension du condensateur par $i = C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t}$. Pour savoir si une grandeur est continue, on compare sa valeur juste avant et juste après la fermeture.
:::

::: etape L’expression du courant
$$
\begin{aligned}
i(t) &= C\,\frac{\mathrm{d}u_C}{\mathrm{d}t} \\
&= C \times \frac{E}{\tau}\,e^{-t/\tau} \\
&= \frac{E}{R}\,e^{-t/\tau}
\end{aligned}
$$
La tangente à l’origine de cette courbe coupe l’axe des temps à l’instant $\tau$ : c’est une façon de lire $\tau$ sur un enregistrement.
:::

::: etape Avant et après la fermeture
Avant la fermeture, le circuit est ouvert : $i(0^-) = 0$. Juste après, $u_C(0^+) = 0$, donc toute la tension $E$ est aux bornes du conducteur ohmique :
$$
\begin{aligned}
i(0^+) &= \frac{E}{R} = \frac{12}{10 \times 10^3} \\
&= 1{,}2 \times 10^{-3}\,\mathrm{A}
\end{aligned}
$$
:::

[IMAGE_4]

::: resultat
$i(t) = \dfrac{E}{R}\,e^{-t/\tau}$ ; $i(0^-) = 0$ et $i(0^+) = 1{,}2\,\mathrm{mA}$ : le courant est discontinu à la fermeture, alors que la tension $u_C$ est continue.
:::

::: attention Erreur fréquente
Croire que le courant est nul juste après la fermeture parce que le condensateur est déchargé : c’est la tension $u_C$ qui est nulle à $t = 0^+$. C’est justement pour cela que toute la tension $E = 12\,\mathrm{V}$ se retrouve aux bornes de $R$, et que le courant démarre à sa valeur maximale.
:::

#### Question 4 : Le bilan d’énergie

::: methode
L’énergie fournie par le générateur est l’intégrale de sa puissance $Ei$ ; celle stockée dans le condensateur vaut $\dfrac{1}{2}Cu_C^2$ ; l’énergie dissipée par effet Joule est l’intégrale de $Ri^2$. On intègre de $0$ à l’infini, c’est-à-dire sur toute la durée de la charge.
:::

::: etape L’énergie fournie par le générateur
La charge totale qui a traversé le circuit est celle du condensateur chargé, $q = CE$ :
$$
\begin{aligned}
W_g &= \int_0^{\infty} E\,i\,\mathrm{d}t \\
&= E \times CE = CE^2 \\
&= 100 \times 10^{-6} \times 12^2 \\
&= 14{,}4\,\mathrm{mJ}
\end{aligned}
$$
:::

::: etape L’énergie stockée et l’énergie dissipée
$$
\begin{aligned}
W_C &= \frac{1}{2}CE^2 = 7{,}2\,\mathrm{mJ} \\
W_J &= \int_0^{\infty} R\,\frac{E^2}{R^2}\,e^{-2t/\tau}\,\mathrm{d}t \\
&= \frac{E^2}{R} \times \frac{\tau}{2} = \frac{1}{2}CE^2 \\
&= 7{,}2\,\mathrm{mJ}
\end{aligned}
$$
On vérifie que $W_g = W_C + W_J$ : l’énergie se conserve.
:::

[IMAGE_5]

::: resultat
Le générateur fournit $CE^2 = 14{,}4\,\mathrm{mJ}$ ; le condensateur en stocke la moitié, $7{,}2\,\mathrm{mJ}$, et l’autre moitié, $7{,}2\,\mathrm{mJ}$, est dissipée par effet Joule, quelle que soit la valeur de $R$.
:::

::: attention Erreur fréquente
Penser qu’une résistance plus faible réduit les pertes : $W_J = \dfrac{1}{2}CE^2$ ne dépend pas de $R$. Avec $R = 1\,\mathrm{k\Omega}$, la charge serait dix fois plus rapide, avec $\tau = 0{,}10\,\mathrm{s}$, mais elle dissiperait toujours $7{,}2\,\mathrm{mJ}$.
:::

[FIN_CORRECTION]

## Exercice 2 : Établissement et rupture du courant dans une bobine {Supérieur}

*Circuit RL, continuité du courant, énergie magnétique · Moyen · 30 minutes*

Une bobine idéale, d’inductance $L = 0{,}50\,\mathrm{H}$ et de résistance négligeable, est placée en série avec un conducteur ohmique de résistance $R = 100\,\Omega$. Un commutateur $K$ relie cette association soit à un générateur idéal de force électromotrice $E = 10\,\mathrm{V}$, en position 1, soit à un simple fil, en position 2. Aucun courant ne circule avant $t = 0$. À l’instant $t = 0$, on place $K$ en position 1 ; à l’instant $t_0 = 50\,\mathrm{ms}$, on le bascule en position 2.

[IMAGE_6]

1. Établir l’équation différentielle vérifiée par l’intensité $i$ pour $0 < t < t_0$, et faire apparaître une constante de temps $\tau$ que l’on calculera. Que vaut $i(0^+)$ ?
2. Exprimer $i(t)$ pour $0 < t < t_0$. Calculer l’intensité $I$ du régime permanent, puis la durée au bout de laquelle $i$ atteint $99\,\%$ de $I$.
3. Exprimer la tension $u_L(t)$ aux bornes de la bobine. Que vaut-elle juste après la fermeture, puis en régime permanent ?
4. Établir l’expression de $i(t)$ pour $t \geqslant t_0$, puis calculer l’énergie dissipée dans le conducteur ohmique après le basculement. Pourquoi ne faut-il pas simplement ouvrir le circuit à l’instant $t_0$ ?

[CORRECTION]

#### Question 1 : L’équation du circuit RL

::: methode
On écrit la loi des mailles en position 1, avec les relations des dipôles en convention récepteur : $u_R = Ri$ et $u_L = L\,\dfrac{\mathrm{d}i}{\mathrm{d}t}$. La condition initiale vient de la continuité du courant dans une bobine.
:::

::: etape La loi des mailles
$$
\begin{aligned}
E &= u_R + u_L \\
&= Ri + L\,\frac{\mathrm{d}i}{\mathrm{d}t}
\end{aligned}
$$
En divisant par $R$ : $\tau\,\dfrac{\mathrm{d}i}{\mathrm{d}t} + i = \dfrac{E}{R}$, avec $\tau = \dfrac{L}{R}$.
:::

::: etape La constante de temps
$$
\begin{aligned}
\tau &= \frac{L}{R} = \frac{0{,}50}{100} \\
&= 5{,}0 \times 10^{-3}\,\mathrm{s}
\end{aligned}
$$
soit $5{,}0\,\mathrm{ms}$ : un henry divisé par un ohm donne bien des secondes.
:::

::: etape La condition initiale
L’énergie $\dfrac{1}{2}Li^2$ de la bobine ne peut pas varier instantanément : l’intensité du courant qui traverse une bobine est continue. Comme aucun courant ne circule avant la fermeture, $i(0^+) = i(0^-) = 0$.
:::

[IMAGE_7]

::: resultat
$\tau\,\dfrac{\mathrm{d}i}{\mathrm{d}t} + i = \dfrac{E}{R}$, avec $\tau = \dfrac{L}{R} = 5{,}0\,\mathrm{ms}$, et $i(0^+) = 0$.
:::

::: attention Erreur fréquente
Écrire $\tau = \dfrac{R}{L}$ : on obtiendrait $200$, qui s’exprime en $\mathrm{s^{-1}}$ et non en secondes. Pour une bobine, la constante de temps est $\dfrac{L}{R}$ : plus l’inductance est grande, plus le courant met de temps à s’établir.
:::

#### Question 2 : L’établissement du courant

::: methode
Même méthode que pour le condensateur : solution générale de l’équation homogène, plus une solution particulière constante, puis la condition initiale. Le régime permanent est atteint quand $i$ ne varie plus : la bobine se comporte alors comme un fil.
:::

::: etape La solution
$i(t) = A\,e^{-t/\tau} + \dfrac{E}{R}$ et $i(0^+) = 0$, donc $A = -\dfrac{E}{R}$ :
$$
i(t) = \frac{E}{R}\left(1 - e^{-t/\tau}\right)
$$
:::

::: etape Le régime permanent
$$
\begin{aligned}
I &= \frac{E}{R} = \frac{10}{100} \\
&= 0{,}10\,\mathrm{A} = 100\,\mathrm{mA}
\end{aligned}
$$
:::

::: etape La durée d’établissement
$i$ atteint $99\,\%$ de $I$ quand $e^{-t/\tau} = 0{,}01$, c’est-à-dire pour $t = \tau \ln 100 \approx 23\,\mathrm{ms}$, soit environ $4{,}6\,\tau$. À l’instant $t_0 = 50\,\mathrm{ms} = 10\,\tau$, le régime permanent est donc atteint : $i(t_0) \approx 100\,\mathrm{mA}$.
:::

[IMAGE_8]

::: resultat
$i(t) = \dfrac{E}{R}\left(1 - e^{-t/\tau}\right)$, avec $I = \dfrac{E}{R} = 100\,\mathrm{mA}$ ; $i$ atteint $99\,\%$ de $I$ au bout de $\tau \ln 100 \approx 23\,\mathrm{ms}$.
:::

::: attention Erreur fréquente
Croire que le courant s’établit instantanément, comme dans un conducteur ohmique seul : la bobine s’oppose aux variations du courant. Ici, il faut $23\,\mathrm{ms}$ pour atteindre $99\,\%$ de la valeur finale, et le courant ne vaut que $63\,\mathrm{mA}$ à l’instant $\tau$.
:::

#### Question 3 : La tension aux bornes de la bobine

::: methode
On dérive l’expression de $i(t)$ et on applique $u_L = L\,\dfrac{\mathrm{d}i}{\mathrm{d}t}$. On contrôle ensuite le résultat avec la loi des mailles : $u_R + u_L = E$ à chaque instant.
:::

::: etape Le calcul
$$
\begin{aligned}
u_L(t) &= L\,\frac{\mathrm{d}i}{\mathrm{d}t} \\
&= L \times \frac{E}{R\tau}\,e^{-t/\tau} \\
&= E\,e^{-t/\tau}
\end{aligned}
$$
car $R\tau = L$.
:::

::: etape Les valeurs particulières
Juste après la fermeture, $u_L(0^+) = E = 10\,\mathrm{V}$ : comme $i(0^+) = 0$, la tension aux bornes de $R$ est nulle, et toute la tension du générateur se retrouve aux bornes de la bobine. En régime permanent, $u_L$ tend vers $0$ : la bobine idéale se comporte comme un fil. Les deux tensions valent $\dfrac{E}{2}$ à l’instant $\tau \ln 2 \approx 3{,}5\,\mathrm{ms}$.
:::

[IMAGE_9]

::: resultat
$u_L(t) = E\,e^{-t/\tau}$ : $u_L(0^+) = 10\,\mathrm{V}$, puis $u_L$ tend vers $0$ ; en régime permanent, la bobine se comporte comme un fil.
:::

::: attention Erreur fréquente
Croire que la tension aux bornes d’une bobine est continue : c’est l’intensité du courant qui l’est. Ici, $u_L$ passe brusquement de $0$ à $10\,\mathrm{V}$ à la fermeture, pendant que $i$ part de $0$ sans saut.
:::

#### Question 4 : La rupture du courant

::: methode
En position 2, le générateur est hors circuit : la loi des mailles s’écrit $u_R + u_L = 0$. La condition initiale, à l’instant $t_0$, vient encore de la continuité du courant dans la bobine ; l’énergie magnétique $\dfrac{1}{2}Li^2$ est ensuite dissipée dans le conducteur ohmique.
:::

::: etape L’équation et sa solution
$L\,\dfrac{\mathrm{d}i}{\mathrm{d}t} + Ri = 0$, donc $i(t) = B\,e^{-(t - t_0)/\tau}$, avec la même constante de temps $\tau = \dfrac{L}{R}$. Par continuité, $i(t_0^+) = i(t_0^-) \approx I$, d’où :
$$
i(t) = I\,e^{-(t - t_0)/\tau} \quad \text{pour } t \geqslant t_0
$$
:::

::: etape L’énergie dissipée
$$
\begin{aligned}
W_J &= \frac{1}{2}LI^2 \\
&= \frac{1}{2} \times 0{,}50 \times 0{,}10^2 \\
&= 2{,}5 \times 10^{-3}\,\mathrm{J}
\end{aligned}
$$
Toute l’énergie stockée dans la bobine à l’instant $t_0$ est dissipée par effet Joule dans $R$ : en intégrant $Ri^2$ de $t_0$ à l’infini, on trouve bien $RI^2 \times \dfrac{\tau}{2} = \dfrac{1}{2}LI^2$.
:::

::: etape Pourquoi ne pas ouvrir le circuit
Si l’on ouvrait simplement le circuit, le courant devrait passer de $100\,\mathrm{mA}$ à $0$ en un temps très court, et la tension $L\,\dfrac{\mathrm{d}i}{\mathrm{d}t}$ deviendrait énorme : s’il s’annulait en une microseconde, on aurait $|u_L| \approx 0{,}50 \times \dfrac{0{,}10}{10^{-6}} = 5 \times 10^4\,\mathrm{V}$, et une étincelle jaillirait entre les contacts. La position 2 offre au courant un chemin pour décroître sans à-coup : c’est le rôle de la diode de roue libre placée aux bornes des bobines des relais et des moteurs.
:::

[IMAGE_10]

::: resultat
$i(t) = I\,e^{-(t - t_0)/\tau}$ pour $t \geqslant t_0$, sans discontinuité ; l’énergie $\dfrac{1}{2}LI^2 = 2{,}5\,\mathrm{mJ}$ stockée dans la bobine est dissipée dans $R$.
:::

::: attention Erreur fréquente
Faire repartir le courant de $0$ après le basculement, comme si l’on fermait un circuit neuf : le courant dans une bobine est continu, donc il vaut toujours $100\,\mathrm{mA}$ juste après $t_0$, puis il décroît avec la même constante de temps $\tau = 5{,}0\,\mathrm{ms}$.
:::

[FIN_CORRECTION]

[ABONNEMENT]

## Exercice 3 : Oscillations libres amorties d’un circuit RLC série {Supérieur}

*Forme canonique, facteur de qualité, régimes, pseudo-période · Moyen · 30 minutes*

Un condensateur de capacité $C = 10\,\mu\mathrm{F}$, chargé sous la tension $U_0 = 10\,\mathrm{V}$, est relié à l’instant $t = 0$, par la fermeture de l’interrupteur $K$, à une bobine idéale d’inductance $L = 0{,}10\,\mathrm{H}$ et à un conducteur ohmique de résistance $R$ réglable. Avant la fermeture, aucun courant ne circule. On note $q$ la charge de l’armature du condensateur reliée à $R$, de sorte que $i = \dfrac{\mathrm{d}q}{\mathrm{d}t}$ et $q = Cu_C$.

[IMAGE_11]

1. Établir l’équation différentielle vérifiée par $u_C$ et la mettre sous la forme canonique $\dfrac{\mathrm{d}^2u_C}{\mathrm{d}t^2} + \dfrac{\omega_0}{Q}\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + \omega_0^2\,u_C = 0$. Exprimer la pulsation propre $\omega_0$ et le facteur de qualité $Q$, calculer $\omega_0$ et donner les conditions initiales.
2. Pour quelle valeur $R_c$ de la résistance le régime est-il critique ? Préciser le régime obtenu pour $R = 20\,\Omega$, $R = 200\,\Omega$ et $R = 400\,\Omega$.
3. On prend $R = 20\,\Omega$. Exprimer $u_C(t)$, calculer la pseudo-période $T$, puis le rapport entre deux maximums successifs de $u_C$.

[CORRECTION]

#### Question 1 : L’équation canonique

::: methode
La loi des mailles, sans générateur, s’écrit $u_R + u_C + u_L = 0$. On exprime tout en fonction de $u_C$ avec $i = C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t}$, puis on divise par $LC$ pour obtenir la forme canonique et identifier $\omega_0$ et $Q$.
:::

::: etape La loi des mailles
$$
\begin{aligned}
0 &= Ri + u_C + L\,\frac{\mathrm{d}i}{\mathrm{d}t} \\
&= RC\,\frac{\mathrm{d}u_C}{\mathrm{d}t} + u_C + LC\,\frac{\mathrm{d}^2u_C}{\mathrm{d}t^2}
\end{aligned}
$$
En divisant par $LC$ :
$$
\frac{\mathrm{d}^2u_C}{\mathrm{d}t^2} + \frac{R}{L}\,\frac{\mathrm{d}u_C}{\mathrm{d}t} + \frac{u_C}{LC} = 0
$$
:::

::: etape L’identification
Par identification, $\omega_0^2 = \dfrac{1}{LC}$ et $\dfrac{\omega_0}{Q} = \dfrac{R}{L}$ :
$$
\begin{aligned}
\omega_0 &= \frac{1}{\sqrt{LC}} \\
&= \frac{1}{\sqrt{0{,}10 \times 10^{-5}}} \\
&= 1{,}0 \times 10^3\,\mathrm{rad\,s^{-1}} \\
Q &= \frac{L\omega_0}{R} = \frac{1}{R}\sqrt{\frac{L}{C}} \\
&= \frac{100\,\Omega}{R}
\end{aligned}
$$
:::

::: etape Les conditions initiales
La tension d’un condensateur est continue : $u_C(0^+) = U_0 = 10\,\mathrm{V}$. Le courant dans la bobine est continu : $i(0^+) = 0$, donc $\dfrac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) = \dfrac{i(0^+)}{C} = 0$.
:::

[IMAGE_12]

::: resultat
$\omega_0 = \dfrac{1}{\sqrt{LC}} = 1{,}0 \times 10^3\,\mathrm{rad\,s^{-1}}$ et $Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}}$ ; les conditions initiales sont $u_C(0^+) = 10\,\mathrm{V}$ et $\dfrac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) = 0$.
:::

::: attention Erreur fréquente
Écrire $Q = R\sqrt{\dfrac{C}{L}}$, qui est le facteur de qualité d’un circuit RLC parallèle : pour $R = 20\,\Omega$, on trouverait $Q = 0{,}2$ au lieu de $5$, et l’on prédirait à tort un régime apériodique. Dans un RLC série, $Q$ diminue quand $R$ augmente.
:::

#### Question 2 : Les trois régimes

::: methode
Les solutions de la forme $e^{rt}$ conduisent à l’équation caractéristique $r^2 + \dfrac{\omega_0}{Q}\,r + \omega_0^2 = 0$. Le signe de son discriminant fixe le régime : il est critique quand le discriminant est nul.
:::

::: etape Le discriminant
$$
\begin{aligned}
\Delta &= \frac{\omega_0^2}{Q^2} - 4\omega_0^2 \\
&= \omega_0^2\left(\frac{1}{Q^2} - 4\right)
\end{aligned}
$$
Il est négatif si $Q > \dfrac{1}{2}$ : les racines sont complexes et le régime est pseudo-périodique. Il est nul pour $Q = \dfrac{1}{2}$, régime critique, et positif si $Q < \dfrac{1}{2}$, régime apériodique.
:::

::: etape La résistance critique
$$
\begin{aligned}
R_c &= 2\sqrt{\frac{L}{C}} \\
&= 2 \times 100 = 200\,\Omega
\end{aligned}
$$
:::

::: etape Les trois valeurs
Avec $Q = \dfrac{100\,\Omega}{R}$ : pour $R = 20\,\Omega$, $Q = 5$ et le régime est pseudo-périodique ; pour $R = 200\,\Omega$, $Q = \dfrac{1}{2}$ et il est critique ; pour $R = 400\,\Omega$, $Q = \dfrac{1}{4}$ et il est apériodique.
:::

[IMAGE_13]

::: resultat
$R_c = 2\sqrt{\dfrac{L}{C}} = 200\,\Omega$ : régime pseudo-périodique pour $R = 20\,\Omega$, critique pour $R = 200\,\Omega$, apériodique pour $R = 400\,\Omega$.
:::

::: attention Erreur fréquente
Croire que le régime critique est le plus lent : c’est au contraire celui qui ramène $u_C$ à $0$ le plus vite sans oscillation. Avec $R = 400\,\Omega$, le retour à l’équilibre est plus lent qu’avec $R_c = 200\,\Omega$ : trop d’amortissement freine aussi le circuit.
:::

#### Question 3 : La pseudo-période et l’amortissement

::: methode
Pour $Q > \dfrac{1}{2}$, les racines s’écrivent $-\lambda \pm j\omega$, avec $\lambda = \dfrac{R}{2L}$ et $\omega = \sqrt{\omega_0^2 - \lambda^2}$ ; en électricité, on note $j$ le nombre complexe de carré $-1$, car $i$ désigne le courant. La solution réelle est $e^{-\lambda t}(A\cos\omega t + B\sin\omega t)$ ; on fixe $A$ et $B$ avec les conditions initiales.
:::

::: etape Les constantes
$$
\begin{aligned}
\lambda &= \frac{R}{2L} = \frac{20}{0{,}20} = 100\,\mathrm{s^{-1}} \\
\omega &= \sqrt{10^6 - 10^4} \\
&\approx 995\,\mathrm{rad\,s^{-1}}
\end{aligned}
$$
:::

::: etape La solution
$u_C(0^+) = A = U_0$ et $\dfrac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) = -\lambda A + \omega B = 0$, donc $B = \dfrac{\lambda}{\omega}\,U_0$ :
$$
u_C(t) = U_0\,e^{-\lambda t}\left(\cos\omega t + \frac{\lambda}{\omega}\sin\omega t\right)
$$
:::

::: etape La pseudo-période et le rapport des maximums
$$
\begin{aligned}
T &= \frac{2\pi}{\omega} \approx 6{,}3 \times 10^{-3}\,\mathrm{s} \\
\frac{u_C(t + T)}{u_C(t)} &= e^{-\lambda T} \\
&\approx e^{-0{,}63} \approx 0{,}53
\end{aligned}
$$
Les maximums de $u_C$ sont aux instants $kT$, où $\sin\omega t = 0$. Le décrément logarithmique vaut $\delta = \lambda T \approx 0{,}63$ : l’amplitude est presque divisée par deux à chaque pseudo-période.
:::

[IMAGE_14]

::: resultat
La tension $u_C(t) = U_0\,e^{-\lambda t}\left(\cos\omega t + \dfrac{\lambda}{\omega}\sin\omega t\right)$ oscille avec la pseudo-période $T \approx 6{,}3\,\mathrm{ms}$, et deux maximums successifs sont dans le rapport $e^{-\lambda T} \approx 0{,}53$.
:::

::: attention Erreur fréquente
Confondre la pseudo-période $T = \dfrac{2\pi}{\omega}$ avec la période propre $T_0 = \dfrac{2\pi}{\omega_0} \approx 6{,}28\,\mathrm{ms}$ : elles sont très proches ici, car $Q = 5$, mais pour $Q = 1$ la pseudo-période serait plus longue de $15\,\%$.
:::

[FIN_CORRECTION]

## Exercice 4 : Réponse d’un circuit RLC série à un échelon de tension {Supérieur}

*Conditions initiales, équation caractéristique, dépassement, bilan d’énergie · Type concours · 45 minutes*

Un circuit série comprend un générateur idéal de force électromotrice $E = 5{,}0\,\mathrm{V}$, un interrupteur $K$, un conducteur ohmique de résistance $R = 40\,\Omega$, une bobine idéale d’inductance $L = 10\,\mathrm{mH}$ et un condensateur de capacité $C = 1{,}0\,\mu\mathrm{F}$. Le condensateur est déchargé et aucun courant ne circule quand on ferme $K$, à l’instant $t = 0$.

[IMAGE_15]

1. Déterminer $u_C$, $i$, $u_R$ et $u_L$ juste après la fermeture, puis $\dfrac{\mathrm{d}u_C}{\mathrm{d}t}(0^+)$ et $\dfrac{\mathrm{d}i}{\mathrm{d}t}(0^+)$. Que valent $u_C$ et $i$ en régime permanent ?
2. Établir l’équation différentielle vérifiée par $u_C$. Calculer la pulsation propre $\omega_0$, le facteur de qualité $Q$ et les racines de l’équation caractéristique. Quel est le régime ?
3. Résoudre l’équation. Déterminer l’instant $t_1$ du premier maximum de $u_C$ et la valeur de ce maximum. La tension du condensateur peut-elle dépasser $E$ ?
4. Calculer, sur toute la durée du régime transitoire, l’énergie fournie par le générateur, l’énergie finalement stockée dans le circuit et l’énergie dissipée par effet Joule. Dépendent-elles de $R$ et de $L$ ?

[CORRECTION]

#### Question 1 : Les conditions initiales et finales

::: methode
Deux grandeurs sont continues : la tension aux bornes du condensateur et l’intensité du courant dans la bobine. On en déduit les autres grandeurs à $t = 0^+$ par la loi des mailles et les relations des dipôles. En régime permanent continu, les dérivées sont nulles : le condensateur se comporte comme un interrupteur ouvert et la bobine comme un fil.
:::

::: etape Juste après la fermeture
Par continuité, $u_C(0^+) = 0$ et $i(0^+) = 0$. Donc $u_R(0^+) = Ri(0^+) = 0$, et la loi des mailles $E = u_R + u_L + u_C$ donne $u_L(0^+) = E = 5{,}0\,\mathrm{V}$ : à cet instant, la bobine se comporte comme un interrupteur ouvert et le condensateur comme un fil.
:::

::: etape Les dérivées
$$
\begin{aligned}
\frac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) &= \frac{i(0^+)}{C} = 0 \\
\frac{\mathrm{d}i}{\mathrm{d}t}(0^+) &= \frac{u_L(0^+)}{L} \\
&= \frac{5{,}0}{10 \times 10^{-3}} \\
&= 500\,\mathrm{A\,s^{-1}}
\end{aligned}
$$
:::

::: etape Le régime permanent
Quand tout est stabilisé, $i = C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} = 0$ et $u_L = 0$ ; donc $u_R = 0$ et $u_C = E = 5{,}0\,\mathrm{V}$.
:::

[IMAGE_16]

::: resultat
À $t = 0^+$ : $u_C = 0$, $i = 0$, $u_R = 0$, $u_L = E$, $\dfrac{\mathrm{d}u_C}{\mathrm{d}t} = 0$ et $\dfrac{\mathrm{d}i}{\mathrm{d}t} = \dfrac{E}{L} = 500\,\mathrm{A\,s^{-1}}$. En régime permanent, $u_C = E$ et $i = 0$.
:::

::: attention Erreur fréquente
Remplacer la bobine par un fil à $t = 0^+$ : c’est en régime permanent qu’elle se comporte comme un fil. Juste après la fermeture, elle impose $i(0^+) = 0$ et reçoit toute la tension du générateur, $u_L(0^+) = 5{,}0\,\mathrm{V}$.
:::

#### Question 2 : L’équation et les racines

::: methode
On procède comme pour le circuit libre, mais la loi des mailles contient maintenant $E$ : l’équation a un second membre constant. Les racines de l’équation caractéristique, écrite sans second membre, donnent le régime.
:::

::: etape L’équation différentielle
Avec $E = u_R + u_L + u_C$ et $i = C\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t}$ :
$$
LC\,\frac{\mathrm{d}^2u_C}{\mathrm{d}t^2} + RC\,\frac{\mathrm{d}u_C}{\mathrm{d}t} + u_C = E
$$
soit $\dfrac{\mathrm{d}^2u_C}{\mathrm{d}t^2} + \dfrac{\omega_0}{Q}\,\dfrac{\mathrm{d}u_C}{\mathrm{d}t} + \omega_0^2\,u_C = \omega_0^2\,E$.
:::

::: etape La pulsation propre et le facteur de qualité
$$
\begin{aligned}
\omega_0 &= \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{10^{-8}}} \\
&= 1{,}0 \times 10^4\,\mathrm{rad\,s^{-1}} \\
Q &= \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{100}{40} = 2{,}5
\end{aligned}
$$
:::

::: etape Les racines
Comme $Q > \dfrac{1}{2}$, le discriminant est négatif, et les racines sont complexes conjuguées, $r_\pm = -\lambda \pm j\omega$ :
$$
\begin{aligned}
\lambda &= \frac{\omega_0}{2Q} = \frac{R}{2L} \\
&= 2{,}0 \times 10^3\,\mathrm{s^{-1}} \\
\omega &= \sqrt{\omega_0^2 - \lambda^2} \\
&\approx 9{,}8 \times 10^3\,\mathrm{rad\,s^{-1}}
\end{aligned}
$$
Leur module vaut $\sqrt{\lambda^2 + \omega^2} = \omega_0$ : elles sont sur le cercle de rayon $\omega_0$.
:::

[IMAGE_17]

::: resultat
$\omega_0 = 1{,}0 \times 10^4\,\mathrm{rad\,s^{-1}}$ et $Q = 2{,}5$ : le régime est pseudo-périodique, avec $r_\pm = -\lambda \pm j\omega$, $\lambda = 2{,}0 \times 10^3\,\mathrm{s^{-1}}$ et $\omega \approx 9{,}8 \times 10^3\,\mathrm{rad\,s^{-1}}$.
:::

::: attention Erreur fréquente
Oublier le second membre $\omega_0^2\,E$ : les solutions de l’équation homogène tendent toutes vers $0$, alors que $u_C$ doit tendre vers $E = 5{,}0\,\mathrm{V}$. La solution complète est la somme d’une solution homogène et de la solution particulière constante $E$.
:::

#### Question 3 : La réponse et le dépassement

::: methode
La solution $u_C(t) = E + e^{-\lambda t}(A\cos\omega t + B\sin\omega t)$ dépend de deux constantes, $A$ et $B$, que fixent les deux conditions initiales. Les extremums de $u_C$ sont les instants où sa dérivée, proportionnelle au courant, s’annule.
:::

::: etape Les constantes
$u_C(0^+) = E + A = 0$ donne $A = -E$ ; $\dfrac{\mathrm{d}u_C}{\mathrm{d}t}(0^+) = -\lambda A + \omega B = 0$ donne $B = -\dfrac{\lambda}{\omega}\,E$ :
$$
\begin{aligned}
u_C(t) &= E - E\,e^{-\lambda t}\cos\omega t \\
&\quad - \frac{\lambda E}{\omega}\,e^{-\lambda t}\sin\omega t
\end{aligned}
$$
:::

::: etape Le premier maximum
En dérivant, $\dfrac{\mathrm{d}u_C}{\mathrm{d}t} = \dfrac{E\omega_0^2}{\omega}\,e^{-\lambda t}\sin\omega t$, qui s’annule pour la première fois après la fermeture à l’instant $t_1 = \dfrac{\pi}{\omega}$, où $\cos\omega t_1 = -1$ :
$$
\begin{aligned}
t_1 &= \frac{\pi}{\omega} \approx 3{,}2 \times 10^{-4}\,\mathrm{s} \\
u_C(t_1) &= E\left(1 + e^{-\lambda \pi/\omega}\right) \\
&= 5{,}0 \times (1 + 0{,}527) \\
&\approx 7{,}6\,\mathrm{V}
\end{aligned}
$$
:::

::: etape Le dépassement
Oui : $u_C$ dépasse $E$ de $53\,\%$ au premier maximum. À l’instant où $u_C$ atteint $E$, le courant n’est pas nul : la bobine, qui a emmagasiné de l’énergie, continue de faire circuler le courant et de charger le condensateur au-delà de $E$.
:::

[IMAGE_18]

::: resultat
$$
\begin{aligned}
u_C(t) &= E - E\,e^{-\lambda t}\cos\omega t \\
&\quad - \frac{\lambda E}{\omega}\,e^{-\lambda t}\sin\omega t
\end{aligned}
$$
Le premier maximum a lieu à $t_1 = \dfrac{\pi}{\omega} \approx 0{,}32\,\mathrm{ms}$, où $u_C(t_1) \approx 7{,}6\,\mathrm{V}$ : la tension du condensateur dépasse $E$.
:::

::: attention Erreur fréquente
Croire que la tension du condensateur ne peut pas dépasser celle du générateur, comme dans un circuit RC : ici, $u_C$ monte jusqu’à $7{,}6\,\mathrm{V}$ pour $E = 5{,}0\,\mathrm{V}$. C’est pour cela qu’on choisit des condensateurs qui supportent une tension nettement supérieure à celle de l’alimentation.
:::

#### Question 4 : Le bilan d’énergie

::: methode
Le générateur fournit $\displaystyle\int_0^{\infty} E\,i\,\mathrm{d}t = E\,q_\infty$, où $q_\infty = CE$ est la charge finale du condensateur. L’énergie finalement stockée est $\dfrac{1}{2}Cu_C^2 + \dfrac{1}{2}Li^2$ en régime permanent ; la différence a été dissipée par effet Joule.
:::

::: etape L’énergie fournie
$$
\begin{aligned}
W_g &= E \times CE = CE^2 \\
&= 1{,}0 \times 10^{-6} \times 5{,}0^2 \\
&= 25\,\mu\mathrm{J}
\end{aligned}
$$
:::

::: etape L’énergie stockée et l’énergie dissipée
En régime permanent, $u_C = E$ et $i = 0$ : la bobine ne stocke plus rien, et le condensateur garde $\dfrac{1}{2}CE^2 = 12{,}5\,\mu\mathrm{J}$. Le reste a été dissipé par effet Joule dans $R$ :
$$
\begin{aligned}
W_J &= CE^2 - \frac{1}{2}CE^2 \\
&= \frac{1}{2}CE^2 = 12{,}5\,\mu\mathrm{J}
\end{aligned}
$$
:::

::: etape L’influence de R et de L
Ces trois énergies ne dépendent ni de $R$ ni de $L$, tant que $R$ n’est pas nulle : ces deux grandeurs fixent seulement la façon d’atteindre l’état final, en oscillant plus ou moins longtemps. Comme pour la charge d’un condensateur à travers une résistance, la moitié de l’énergie fournie est perdue.
:::

[IMAGE_19]

::: resultat
$W_g = CE^2 = 25\,\mu\mathrm{J}$, dont $\dfrac{1}{2}CE^2 = 12{,}5\,\mu\mathrm{J}$ stockés dans le condensateur et $12{,}5\,\mu\mathrm{J}$ dissipés par effet Joule, quelles que soient les valeurs de $R$ et de $L$.
:::

::: attention Erreur fréquente
Croire que l’énergie stockée croît régulièrement jusqu’à sa valeur finale : à l’instant $t_1 \approx 0{,}32\,\mathrm{ms}$, le condensateur stocke $\dfrac{1}{2}Cu_C^2 \approx 29\,\mu\mathrm{J}$, plus que les $12{,}5\,\mu\mathrm{J}$ de l’état final. L’excédent repart vers le générateur ou est dissipé pendant les oscillations suivantes.
:::

[FIN_CORRECTION]
