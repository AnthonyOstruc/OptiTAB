# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Mouvement dans un champ uniforme » (notion 446) : l'imprimante à jet d'encre.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Goutte m = 1,0 × 10⁻¹⁰ kg, q = −2,0 × 10⁻¹³ C, v0 = 20 m/s ; plaques L = 1,0 cm, d = 2,0 mm, U = 1,0 kV
(E = 5,0 × 10⁵ V/m, F = 1,0 × 10⁻⁷ N ≈ 100 P, a = 1,0 × 10³ m/s²) ; t1 = 5,0 × 10⁻⁴ s ; y(L) = 0,125 mm ;
papier à D = 1,5 cm : Y = 0,50 mm ; ΔEc = ½ m vy² = 1,25 × 10⁻¹¹ J. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'imprimante à jet d'encre",
    "intro": "Une épreuve type bac en 8 questions : champ d'un condensateur, poids négligeable, équations horaires, déviation, point d'impact, énergie.",
    "duree": 25,
    "parties": [
        "Le champ électrique d’un condensateur plan",
        "Particule chargée dans un champ électrique uniforme",
        "Aspects énergétiques",
    ],
    "contexte": r"""Dans une imprimante à jet d'encre « à déviation », une buse projette horizontalement des gouttes d'encre identiques, à la vitesse $v_0 = 20\ \mathrm{m\cdot s^{-1}}$. Une électrode donne à chaque goutte une charge négative $q = -2{,}0 \times 10^{-13}\ \mathrm{C}$. La goutte passe ensuite entre deux plaques horizontales A (en haut) et B (en bas), de longueur $L = 1{,}0\ \mathrm{cm}$, distantes de $d = 2{,}0\ \mathrm{mm}$, entre lesquelles on applique une tension $U = 1{,}0\ \mathrm{kV}$. Elle parcourt enfin $D = 1{,}5\ \mathrm{cm}$ jusqu'au papier (figure, sans échelle).

- Masse d'une goutte : $m = 1{,}0 \times 10^{-10}\ \mathrm{kg}$ ; $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$.
- Repère : origine $O$ à l'entrée des plaques, sur l'axe de la buse ; axe $Ox$ selon $\vec{v}_0$, axe $Oy$ vertical vers A.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Sens du champ",
            "partie": "Le champ électrique d’un condensateur plan",
            "enonce": r"La goutte doit être déviée vers le haut, vers la plaque A. Quelle plaque faut-il relier à la borne $+$ du générateur, et quel est alors le sens de $\vec{E}$ ?",
            "choix": [
                r"la plaque A ; $\vec{E}$ est dirigé de A vers B, vers le bas",
                r"la plaque A ; $\vec{E}$ est dirigé de B vers A, vers le haut",
                r"la plaque B ; $\vec{E}$ est dirigé de B vers A, vers le haut",
                r"la plaque B ; $\vec{E}$ est dirigé de A vers B, vers le bas",
            ],
            "bonne": 0,
            "explication": r"""1. **Force voulue** : vers le haut. Or $\vec{F} = q\,\vec{E}$ avec $q \lt 0$ : $\vec{F}$ est opposée à $\vec{E}$. Il faut donc $\vec{E}$ vers le bas.
2. **Plaques** : $\vec{E}$ va de la plaque $+$ vers la plaque $-$ ; vers le bas, cela impose A positive et B négative (figure).

On le retrouve plus simplement : la goutte négative est attirée par la plaque positive.

::: resultat
La plaque A, et $\vec{E}$ est dirigé de A vers B, vers le bas.
:::

::: attention Erreur fréquente
Oublier que la charge est négative : on prend alors $\vec{F}$ dans le sens de $\vec{E}$ et l'on inverse tout.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Valeur du champ",
            "partie": "Le champ électrique d’un condensateur plan",
            "enonce": r"Calculer la valeur $E$ du champ électrique entre les plaques, en $\mathrm{V\cdot m^{-1}}$.",
            "nature": "nombre",
            "reponses": ["500000"],
            "placeholder": "en V/m",
            "tolerance": 1000,
            "acceptees": ["5*10^5", "5,0*10^5", "1000/0,002"],
            "refusees": ["500", "2"],
            "explication": r"""1. **Unités** : $U = 1{,}0\ \mathrm{kV} = 1{,}0 \times 10^{3}\ \mathrm{V}$ et $d = 2{,}0\ \mathrm{mm} = 2{,}0 \times 10^{-3}\ \mathrm{m}$.
2. **Champ uniforme** : $E = \dfrac{U}{d} = \dfrac{1{,}0 \times 10^{3}}{2{,}0 \times 10^{-3}}$.

::: resultat
$E = 5{,}0 \times 10^{5}\ \mathrm{V\cdot m^{-1}}$.
:::

::: attention Erreur fréquente
Garder $d$ en millimètres : on trouve $500$, mille fois trop peu.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Poids négligeable ?",
            "partie": "Particule chargée dans un champ électrique uniforme",
            "enonce": r"Peut-on négliger le poids de la goutte devant la force électrique ?",
            "choix": [
                r"Oui : $F = 1{,}0 \times 10^{-7}\ \mathrm{N}$ et $P \approx 9{,}8 \times 10^{-10}\ \mathrm{N}$, le poids est environ $100$ fois plus faible.",
                r"Non : $F = 2{,}0 \times 10^{-10}\ \mathrm{N}$ et $P \approx 9{,}8 \times 10^{-10}\ \mathrm{N}$, le poids l'emporte.",
                r"Oui : $F = 1{,}0 \times 10^{-7}\ \mathrm{N}$ et $P = 1{,}0 \times 10^{-10}\ \mathrm{N}$, le poids est $1\,000$ fois plus faible.",
                r"On ne peut pas comparer une force électrique et un poids.",
            ],
            "bonne": 0,
            "explication": r"""1. **Force électrique** : $F = |q|\,E = 2{,}0 \times 10^{-13} \times 5{,}0 \times 10^{5} = 1{,}0 \times 10^{-7}\ \mathrm{N}$.
2. **Poids** : $P = m\,g = 1{,}0 \times 10^{-10} \times 9{,}81 \approx 9{,}8 \times 10^{-10}\ \mathrm{N}$.
3. **Comparaison** : $\dfrac{F}{P} \approx 100$ ; le poids ne représente qu'environ $1\ \%$ de la force électrique : on le néglige.

::: resultat
Oui : la force électrique est environ $100$ fois plus grande que le poids.
:::

::: attention Erreur fréquente
Calculer $F = |q|\,U$ au lieu de $|q|\,E$, ou oublier $g$ dans le poids. Ce sont deux forces, en newtons : on peut toujours les comparer.
:::""",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Équations horaires",
            "partie": "Particule chargée dans un champ électrique uniforme",
            "enonce": r"Le poids étant négligé, quelles sont les équations horaires de la goutte entre les plaques ($x$ et $y$ en mètres, $t$ en secondes) ?",
            "choix": [
                r"$x = 20\,t$ et $y = 5{,}0 \times 10^{2}\,t^2$",
                r"$x = 20\,t$ et $y = -5{,}0 \times 10^{2}\,t^2$",
                r"$x = 20\,t$ et $y = 1{,}0 \times 10^{3}\,t^2$",
                r"$x = 20\,t + 5{,}0 \times 10^{2}\,t^2$ et $y = 0$",
            ],
            "bonne": 0,
            "explication": r"""1. **Deuxième loi** : $\vec{a} = \dfrac{q\,\vec{E}}{m}$, vers le haut (vers A), de valeur $a = \dfrac{|q|\,E}{m} = \dfrac{1{,}0 \times 10^{-7}}{1{,}0 \times 10^{-10}} = 1{,}0 \times 10^{3}\ \mathrm{m\cdot s^{-2}}$ : $a_x = 0$, $a_y = +a$.
2. **Vitesse** : $v_x = v_0 = 20$ et $v_y = a\,t$ (vitesse initiale horizontale).
3. **Position**, avec $x(0) = y(0) = 0$ : $x = 20\,t$ et $y = \tfrac{1}{2}\,a\,t^2 = 5{,}0 \times 10^{2}\,t^2$.

::: resultat
$x = 20\,t$ et $y = 5{,}0 \times 10^{2}\,t^2$.
:::

::: attention Erreur fréquente
Oublier le $\tfrac{1}{2}$ en intégrant ($1{,}0 \times 10^{3}\,t^2$), ou mettre un signe $-$ alors que la goutte est déviée vers le haut, dans le sens de l'axe $Oy$.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Déviation à la sortie",
            "partie": "Particule chargée dans un champ électrique uniforme",
            "enonce": r"Calculer la déviation $y(L)$ de la goutte à la sortie des plaques, en millimètres.",
            "nature": "nombre",
            "reponses": ["0.125"],
            "placeholder": "en mm",
            "tolerance": 0.006,
            "acceptees": ["0,13", "0.13", "500*(5*10^-4)^2*1000"],
            "refusees": ["0.25", "125"],
            "explication": r"""1. **Durée de la traversée** : $x = L$ pour $t_1 = \dfrac{L}{v_0} = \dfrac{1{,}0 \times 10^{-2}}{20} = 5{,}0 \times 10^{-4}\ \mathrm{s}$.
2. **Déviation** : $y(L) = 5{,}0 \times 10^{2} \times (5{,}0 \times 10^{-4})^2 = 1{,}25 \times 10^{-4}\ \mathrm{m}$ (figure).
3. **Conversion** : $1{,}25 \times 10^{-4}\ \mathrm{m} = 0{,}125\ \mathrm{mm}$.

::: resultat
$y(L) \approx 0{,}13\ \mathrm{mm}$, vers la plaque A.
:::

::: attention Erreur fréquente
Oublier le carré de $t_1$ ou le facteur $\tfrac{1}{2}$ ($0{,}25\ \mathrm{mm}$), ou se tromper de puissance de dix en passant des mètres aux millimètres.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Méthode jusqu'au papier",
            "partie": "Particule chargée dans un champ électrique uniforme",
            "enonce": r"Pour prévoir où la goutte frappe le papier, remettre les étapes du calcul dans l'ordre.",
            "etapes": [
                r"Écrire la deuxième loi de Newton : $\vec{a} = \dfrac{q\,\vec{E}}{m}$",
                r"Intégrer deux fois : équations horaires $x(t)$ et $y(t)$",
                r"Calculer la date de sortie des plaques : $t_1 = \dfrac{L}{v_0}$",
                r"En déduire la déviation $y(L)$ et la vitesse verticale $v_y(t_1)$",
                r"Prolonger en ligne droite jusqu'au papier : $Y = y(L) + D\,\dfrac{v_y}{v_0}$",
            ],
            "explication": r"""On part des forces (deuxième loi) pour obtenir les équations horaires ; la date de sortie permet d'évaluer la position et la vitesse au bout des plaques. Ensuite, hors du champ, la goutte n'est plus soumise qu'à son poids, négligeable : d'après le principe d'inertie, elle va en **ligne droite** jusqu'au papier, dans la direction de sa vitesse de sortie.

::: resultat
Deuxième loi, équations horaires, date de sortie, $y(L)$ et $v_y$, trajet rectiligne jusqu'au papier.
:::

::: attention Erreur fréquente
Utiliser les équations horaires de la parabole jusqu'au papier : elles ne valent qu'entre les plaques, là où règne le champ.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Point d'impact sur le papier",
            "partie": "Particule chargée dans un champ électrique uniforme",
            "enonce": r"À quelle distance de l'axe de la buse la goutte frappe-t-elle le papier, placé à $D = 1{,}5\ \mathrm{cm}$ après les plaques ?",
            "choix": [r"$0{,}50\ \mathrm{mm}$", r"$0{,}13\ \mathrm{mm}$", r"$0{,}78\ \mathrm{mm}$", r"$0{,}38\ \mathrm{mm}$"],
            "bonne": 0,
            "explication": r"""1. **Vitesse à la sortie** : $v_x = 20\ \mathrm{m\cdot s^{-1}}$ et $v_y = a\,t_1 = 1{,}0 \times 10^{3} \times 5{,}0 \times 10^{-4} = 0{,}50\ \mathrm{m\cdot s^{-1}}$.
2. **Trajet rectiligne** jusqu'au papier : il dure $\dfrac{D}{v_0} = 7{,}5 \times 10^{-4}\ \mathrm{s}$ ; la goutte monte encore de $0{,}50 \times 7{,}5 \times 10^{-4} = 3{,}75 \times 10^{-4}\ \mathrm{m}$, soit $0{,}375\ \mathrm{mm}$.
3. **Total** : $Y = 0{,}125 + 0{,}375 = 0{,}50\ \mathrm{mm}$ (figure). La droite prolongée vers l'arrière passe par le milieu des plaques.

::: resultat
$Y = 0{,}50\ \mathrm{mm}$.
:::

::: attention Erreur fréquente
Prolonger la parabole jusqu'au papier ($0{,}78\ \mathrm{mm}$), oublier la déviation dans les plaques ($0{,}38\ \mathrm{mm}$) ou s'arrêter à la sortie ($0{,}13\ \mathrm{mm}$).
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Gain d'énergie cinétique",
            "partie": "Aspects énergétiques",
            "enonce": r"De combien l'énergie cinétique de la goutte augmente-t-elle entre l'entrée et la sortie des plaques ?",
            "choix": [
                r"$1{,}3 \times 10^{-11}\ \mathrm{J}$",
                r"$2{,}0 \times 10^{-10}\ \mathrm{J}$",
                r"$0\ \mathrm{J}$, car la force est perpendiculaire à $\vec{v}_0$",
                r"$2{,}0 \times 10^{-8}\ \mathrm{J}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Par les vitesses** : $v_x$ ne change pas ; $v_y$ passe de $0$ à $0{,}50\ \mathrm{m\cdot s^{-1}}$. Donc $\Delta E_{\mathrm{c}} = \tfrac{1}{2}\,m\,v_y^2 = \tfrac{1}{2} \times 1{,}0 \times 10^{-10} \times 0{,}50^2 = 1{,}25 \times 10^{-11}\ \mathrm{J}$.
2. **Contrôle par le travail** : la force électrique, verticale, travaille sur le déplacement vertical $y(L)$ : $W = F\,y(L) = 1{,}0 \times 10^{-7} \times 1{,}25 \times 10^{-4} = 1{,}25 \times 10^{-11}\ \mathrm{J}$. Le théorème de l'énergie cinétique donne le même résultat.

::: resultat
$\Delta E_{\mathrm{c}} \approx 1{,}3 \times 10^{-11}\ \mathrm{J}$.
:::

::: attention Erreur fréquente
Prendre toute la tension, $|q|\,U = 2{,}0 \times 10^{-10}\ \mathrm{J}$ : la goutte ne va pas d'une plaque à l'autre. La force n'est perpendiculaire à la vitesse qu'à l'entrée ; ensuite, la goutte se déplace dans son sens et elle travaille. $2{,}0 \times 10^{-8}\ \mathrm{J}$ est l'énergie cinétique initiale.
:::""",
        },
    ],
}
