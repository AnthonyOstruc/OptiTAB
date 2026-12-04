# -*- coding: utf-8 -*-
"""Quiz du chapitre « Mouvement dans un champ uniforme » (physique-chimie Terminale, notion 446).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (trajectoires calculées, falaise, jet d'eau, condensateurs, déviation d'un électron,
accélérateur linéaire, énergies). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_447.txt) ; données différentes du cours et des exercices.
"""

_CHAPITRE = {
    "notion": 446,
    "titre": "Mouvement dans un champ uniforme",
    "parties": [
        "Mouvement dans un champ de pesanteur uniforme",
        "Le champ électrique d’un condensateur plan",
        "Particule chargée dans un champ électrique uniforme",
        "Aspects énergétiques",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : champ de pesanteur
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'accélération d'un projectile",
        "partie": "Mouvement dans un champ de pesanteur uniforme",
        "enonce": r"Un ballon est lancé obliquement ; on néglige l'action de l'air (figure). Au sommet S de sa trajectoire, son accélération est nulle.",
        "figure": "a1_enonce",
        "reponse": False,
        "explication": r"""Le ballon n'est soumis qu'à son poids : la deuxième loi de Newton donne $m\,\vec{a} = m\,\vec{g}$, donc $\vec{a} = \vec{g}$ **en tout point** de la trajectoire, sommet compris. Au sommet, c'est la composante verticale de la **vitesse** qui s'annule ($v_z = 0$) ; la vitesse est alors horizontale, mais elle n'est pas nulle, et l'accélération non plus (figure).

::: resultat
Faux : au sommet, $\vec{a} = \vec{g}$, verticale vers le bas, de valeur $9{,}81\ \mathrm{m\cdot s^{-2}}$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Établir une équation horaire",
        "partie": "Mouvement dans un champ de pesanteur uniforme",
        "enonce": r"Du haut d'une falaise de hauteur $h = 20\ \mathrm{m}$, on lance une pierre avec une vitesse $v_0 = 15\ \mathrm{m\cdot s^{-1}}$ inclinée de $\alpha = 30^\circ$ au-dessus de l'horizontale (figure). L'origine $O$ est au pied de la falaise, l'axe $Oz$ vertical vers le haut ; $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$, air négligé. Quelle est l'équation horaire $z(t)$ ($z$ en mètres, $t$ en secondes) ?",
        "figure": "a2_enonce",
        "choix": [
            r"$z(t) = -4{,}9\,t^2 + 7{,}5\,t + 20$",
            r"$z(t) = -4{,}9\,t^2 + 13\,t + 20$",
            r"$z(t) = 4{,}9\,t^2 + 7{,}5\,t + 20$",
            r"$z(t) = -4{,}9\,t^2 + 7{,}5\,t$",
        ],
        "bonne": 0,
        "explication": r"""1. **Accélération** : $a_z = -g$ (l'axe est orienté vers le haut).
2. **Vitesse** : une primitive donne $v_z(t) = -g\,t + v_{0z}$, avec $v_{0z} = v_0\sin\alpha = 15 \times 0{,}5 = 7{,}5\ \mathrm{m\cdot s^{-1}}$.
3. **Position** : $z(t) = -\tfrac{1}{2}\,g\,t^2 + v_{0z}\,t + h$, avec $\tfrac{1}{2}\,g \approx 4{,}9$ et $z(0) = h = 20\ \mathrm{m}$.
4. **Contrôle** : pour $t = 0$, on retrouve bien $z = 20\ \mathrm{m}$, le haut de la falaise (figure).

::: resultat
$z(t) = -4{,}9\,t^2 + 7{,}5\,t + 20$.
:::

::: attention Erreur fréquente
Prendre $v_0\cos\alpha \approx 13\ \mathrm{m\cdot s^{-1}}$ : c'est la composante **horizontale**. Oublier la hauteur de départ $h$ ou le signe $-$ devant $g$ donne aussi une équation fausse.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Portée d'un tir",
        "partie": "Mouvement dans un champ de pesanteur uniforme",
        "enonce": r"Un footballeur frappe le ballon posé au sol : $v_0 = 12\ \mathrm{m\cdot s^{-1}}$, $\alpha = 35^\circ$ au-dessus de l'horizontale (figure). On néglige l'action de l'air ; $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$. À quelle distance du point de frappe le ballon retombe-t-il au sol, en mètres ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["13.8"],
        "placeholder": "en m",
        "tolerance": 0.15,
        "acceptees": ["13,8", "13.79", "144*0,9397/9,81"],
        "refusees": ["8.4", "14.7", "6.9"],
        "explication": r"""1. **Retour au sol** : $z = -\tfrac{1}{2}\,g\,t^2 + (v_0\sin\alpha)\,t = 0$ pour $t = \dfrac{2\,v_0\sin\alpha}{g}$.
2. **Portée** : $x_{\mathrm{P}} = (v_0\cos\alpha)\,t = \dfrac{2\,v_0^2\sin\alpha\cos\alpha}{g} = \dfrac{v_0^2\sin 2\alpha}{g}$.
3. **Calcul** : $x_{\mathrm{P}} = \dfrac{12^2 \times \sin 70^\circ}{9{,}81} \approx 13{,}8\ \mathrm{m}$ (figure).

::: resultat
Le ballon retombe à environ $13{,}8\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Écrire $\sin\alpha$ au lieu de $\sin 2\alpha$ ($8{,}4\ \mathrm{m}$), ou s'arrêter au sommet, atteint à mi-parcours ($6{,}9\ \mathrm{m}$).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Mouvements horizontal et vertical",
        "partie": "Mouvement dans un champ de pesanteur uniforme",
        "enonce": r"Un projectile est lancé depuis le sol avec une vitesse $\vec{v}_0$ inclinée d'un angle $\alpha$ ; axe $Ox$ horizontal, axe $Oz$ vertical vers le haut, air négligé. Associer chaque grandeur à sa description.",
        "gauche": [r"$v_x$", r"$v_z$", r"$a_z$", r"$z$ au point de chute"],
        "droite": [
            r"constante, égale à $v_0\cos\alpha$",
            r"diminue de $9{,}81\ \mathrm{m\cdot s^{-1}}$ chaque seconde et s'annule au sommet",
            r"constante, égale à $-g$",
            r"égale à $0$",
        ],
        "explication": r"""- Horizontalement, aucune force : $a_x = 0$, donc $v_x = v_0\cos\alpha$ reste constante (mouvement uniforme).
- Verticalement : $a_z = -g$ à chaque instant, donc $v_z = -g\,t + v_0\sin\alpha$ diminue de $9{,}81\ \mathrm{m\cdot s^{-1}}$ par seconde ; elle s'annule au sommet puis devient négative.
- Au point de chute, le projectile revient au sol : $z = 0$.

::: resultat
$v_x$ : constante ; $v_z$ : diminue et s'annule au sommet ; $a_z = -g$ ; $z = 0$ au point de chute.
:::

::: attention Erreur fréquente
Croire que $v_x$ diminue aussi : le poids est vertical, il ne change pas la vitesse horizontale. Les deux mouvements sont indépendants.
:::""",
    },
    {
        "id": "a5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "De la trajectoire aux conditions initiales",
        "partie": "Mouvement dans un champ de pesanteur uniforme",
        "enonce": r"La trajectoire d'un jet d'eau a pour équation $z = -0{,}20\,x^2 + 1{,}0\,x + 0{,}50$ ($x$ et $z$ en mètres, axe $Oz$ vers le haut, figure). L'équation de la trajectoire d'un projectile est $z = -\dfrac{g}{2\,v_0^2\cos^2\alpha}\,x^2 + x\tan\alpha + h$. Que valent l'angle de tir $\alpha$ et la vitesse $v_0$ à la sortie de la buse ($g = 9{,}81\ \mathrm{m\cdot s^{-2}}$) ?",
        "figure": "a5_enonce",
        "choix": [
            r"$\alpha = 45^\circ$ et $v_0 \approx 7{,}0\ \mathrm{m\cdot s^{-1}}$",
            r"$\alpha = 45^\circ$ et $v_0 \approx 4{,}9\ \mathrm{m\cdot s^{-1}}$",
            r"$\alpha = 45^\circ$ et $v_0 \approx 49\ \mathrm{m\cdot s^{-1}}$",
            r"$\alpha \approx 27^\circ$ et $v_0 \approx 7{,}0\ \mathrm{m\cdot s^{-1}}$",
        ],
        "bonne": 0,
        "explication": r"""On identifie les coefficients des deux équations.
1. **Terme en $x$** : $\tan\alpha = 1{,}0$, donc $\alpha = 45^\circ$ : la tangente au départ fait $45^\circ$ avec l'horizontale (figure).
2. **Terme en $x^2$** : $\dfrac{g}{2\,v_0^2\cos^2\alpha} = 0{,}20$, avec $\cos^2 45^\circ = 0{,}50$ :
$$v_0^2 = \frac{9{,}81}{2 \times 0{,}20 \times 0{,}50} \approx 49 \quad\text{donc}\quad v_0 \approx 7{,}0\ \mathrm{m\cdot s^{-1}}$$
3. **Terme constant** : $h = 0{,}50\ \mathrm{m}$, la hauteur de la buse.

::: resultat
$\alpha = 45^\circ$ et $v_0 \approx 7{,}0\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Oublier le $\cos^2\alpha$ ($4{,}9\ \mathrm{m\cdot s^{-1}}$), ou s'arrêter à $v_0^2 \approx 49$ sans prendre la racine. Le terme constant $0{,}50$ est la hauteur de départ, pas $\tan\alpha$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : champ électrique et particules chargées
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Champ d'un condensateur plan",
        "partie": "Le champ électrique d’un condensateur plan",
        "enonce": r"Deux plaques parallèles, distantes de $d = 1{,}5\ \mathrm{cm}$, sont soumises à une tension $U = 300\ \mathrm{V}$ (figure). Quelle est la valeur du champ électrique entre les plaques ?",
        "figure": "b1_enonce",
        "choix": [
            r"$2{,}0 \times 10^{4}\ \mathrm{V\cdot m^{-1}}$",
            r"$2{,}0 \times 10^{2}\ \mathrm{V\cdot m^{-1}}$",
            r"$4{,}5\ \mathrm{V\cdot m^{-1}}$",
            r"$5{,}0 \times 10^{-5}\ \mathrm{V\cdot m^{-1}}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Conversion** : $d = 1{,}5\ \mathrm{cm} = 0{,}015\ \mathrm{m}$.
2. **Champ uniforme** : $E = \dfrac{U}{d} = \dfrac{300}{0{,}015} = 2{,}0 \times 10^{4}\ \mathrm{V\cdot m^{-1}}$, perpendiculaire aux plaques, de la plaque $+$ vers la plaque $-$ (figure).

::: resultat
$E = 2{,}0 \times 10^{4}\ \mathrm{V\cdot m^{-1}}$.
:::

::: attention Erreur fréquente
Garder $d$ en centimètres : on trouve un champ cent fois trop faible ($2{,}0 \times 10^{2}$). Multiplier $U$ par $d$ au lieu de diviser donne $4{,}5$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "multi",
        "niveau": "Découverte",
        "theme": "Sens et valeur de la force électrique",
        "partie": "Le champ électrique d’un condensateur plan",
        "enonce": r"Un proton et un électron sont placés sans vitesse entre les plaques d'un condensateur chargé (figure). On néglige leur poids. Quelles affirmations sont justes ?",
        "figure": "b2_enonce",
        "choix": [
            r"Le proton se met en mouvement vers la plaque négative.",
            r"L'électron se met en mouvement vers la plaque positive.",
            r"Les forces électriques qu'ils subissent ont la même valeur.",
            r"Ils ont la même accélération, en valeur.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Champ** : $\vec{E}$ va de la plaque $+$ vers la plaque $-$, ici vers le bas.
2. **Proton**, $q = +e$ : $\vec{F} = e\,\vec{E}$ a le sens de $\vec{E}$, il part vers la plaque **négative**.
3. **Électron**, $q = -e$ : $\vec{F}' = -e\,\vec{E}$ est opposée à $\vec{E}$, il part vers la plaque **positive** (figure).
4. **Valeurs** : les deux forces valent $e\,E$. Mais $a = \dfrac{e\,E}{m}$ et le proton est environ $1\,800$ fois plus lourd : l'électron accélère $1\,800$ fois plus.

::: resultat
Justes : le proton part vers la plaque négative ; l'électron part vers la plaque positive ; les deux forces électriques ont la même valeur.
:::

::: attention Erreur fréquente
Confondre force et accélération : à force égale, la particule la plus légère accélère le plus.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Déviation d'un électron",
        "partie": "Particule chargée dans un champ électrique uniforme",
        "enonce": r"Un électron entre entre deux plaques horizontales avec une vitesse horizontale $\vec{v}_0$ ; la plaque du haut est positive. On néglige son poids. Quelle trajectoire est correcte ?",
        "choix_figures": ["b3_a", "b3_b", "b3_c", "b3_d"],
        "bonne": 0,
        "explication": r"""1. **Entre les plaques** : $\vec{E}$ est dirigé vers le bas (de $+$ vers $-$) ; l'électron, de charge $-e$, subit $\vec{F} = -e\,\vec{E}$, vers le **haut**. Cette force est constante et perpendiculaire à $\vec{v}_0$ : la trajectoire est une parabole tournée vers la plaque $+$.
2. **Après les plaques** : plus de champ, donc plus de force. D'après le principe d'inertie, l'électron continue en **ligne droite**, à vitesse constante, dans la direction qu'il avait à la sortie (figure).

::: resultat
La trajectoire qui monte vers la plaque $+$ entre les plaques, puis devient rectiligne.
:::

::: attention Erreur fréquente
Prolonger la parabole après les plaques : la courbure ne vient que de la force, qui disparaît hors du condensateur. Dévier l'électron vers la plaque $-$, c'est oublier le signe de sa charge.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Accélération d'un électron",
        "partie": "Particule chargée dans un champ électrique uniforme",
        "enonce": r"Un électron se trouve entre deux plaques où règne un champ uniforme $E = 2{,}0 \times 10^{4}\ \mathrm{V\cdot m^{-1}}$, dirigé vers le bas (figure). Quelle est son accélération ? Données : $e = 1{,}6 \times 10^{-19}\ \mathrm{C}$, $m_e = 9{,}11 \times 10^{-31}\ \mathrm{kg}$ ; poids négligeable.",
        "figure": "b4_enonce",
        "choix": [
            r"$3{,}5 \times 10^{15}\ \mathrm{m\cdot s^{-2}}$, vers le haut",
            r"$3{,}5 \times 10^{15}\ \mathrm{m\cdot s^{-2}}$, vers le bas",
            r"$9{,}81\ \mathrm{m\cdot s^{-2}}$, vers le bas",
            r"$1{,}9 \times 10^{12}\ \mathrm{m\cdot s^{-2}}$, vers le haut",
        ],
        "bonne": 0,
        "explication": r"""1. **Deuxième loi de Newton** : la seule force est $\vec{F} = q\,\vec{E} = -e\,\vec{E}$, donc $\vec{a} = \dfrac{-e\,\vec{E}}{m_e}$ : vecteur constant, **opposé** à $\vec{E}$, donc vers le haut.
2. **Valeur** : $a = \dfrac{e\,E}{m_e} = \dfrac{1{,}6 \times 10^{-19} \times 2{,}0 \times 10^{4}}{9{,}11 \times 10^{-31}} \approx 3{,}5 \times 10^{15}\ \mathrm{m\cdot s^{-2}}$ (figure).

::: resultat
$a \approx 3{,}5 \times 10^{15}\ \mathrm{m\cdot s^{-2}}$, vers le haut (vers la plaque $+$).
:::

::: attention Erreur fréquente
Oublier le signe de la charge (accélération vers le bas) ou prendre la masse du proton ($1{,}9 \times 10^{12}$). Le poids donnerait $9{,}81\ \mathrm{m\cdot s^{-2}}$, plus de $10^{14}$ fois moins : il est négligeable.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Déviation à la sortie des plaques",
        "partie": "Particule chargée dans un champ électrique uniforme",
        "enonce": r"Un électron entre en $O$ entre deux plaques de longueur $L = 5{,}0\ \mathrm{cm}$, avec une vitesse horizontale $v_0 = 2{,}0 \times 10^{7}\ \mathrm{m\cdot s^{-1}}$ ; le champ, vertical vers le bas, vaut $E = 1{,}0 \times 10^{4}\ \mathrm{V\cdot m^{-1}}$ (figure). Les équations horaires sont $x = v_0\,t$ et $y = \dfrac{e\,E}{2\,m_e}\,t^2$ (axe $Oy$ vers le haut). De combien l'électron est-il dévié à la sortie des plaques, en millimètres ? Données : $e = 1{,}6 \times 10^{-19}\ \mathrm{C}$, $m_e = 9{,}11 \times 10^{-31}\ \mathrm{kg}$.",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["5.5"],
        "placeholder": "en mm",
        "tolerance": 0.1,
        "acceptees": ["5,5", "5.49"],
        "refusees": ["11", "0.0055", "2.7"],
        "explication": r"""1. **Durée de la traversée** : $x = L$ pour $t_1 = \dfrac{L}{v_0} = \dfrac{0{,}050}{2{,}0 \times 10^{7}} = 2{,}5 \times 10^{-9}\ \mathrm{s}$.
2. **Déviation** : on remplace dans $y$, ou dans l'équation de la trajectoire $y = \dfrac{e\,E}{2\,m_e\,v_0^2}\,x^2$ :
$$y(L) = \frac{1{,}6 \times 10^{-19} \times 1{,}0 \times 10^{4} \times (2{,}5 \times 10^{-9})^2}{2 \times 9{,}11 \times 10^{-31}} \approx 5{,}5 \times 10^{-3}\ \mathrm{m}$$
3. **Conversion** : $5{,}5 \times 10^{-3}\ \mathrm{m} = 5{,}5\ \mathrm{mm}$ (figure).

::: resultat
L'électron est dévié d'environ $5{,}5\ \mathrm{mm}$ vers la plaque positive.
:::

::: attention Erreur fréquente
Oublier le facteur $\tfrac{1}{2}$ ($11\ \mathrm{mm}$), garder $L$ en centimètres, ou donner le résultat en mètres alors que la question demande des millimètres.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : aspects énergétiques
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Conservation de l'énergie mécanique",
        "partie": "Aspects énergétiques",
        "enonce": r"On lance une balle verticalement vers le haut ; on néglige l'action de l'air. Quand elle repasse à sa hauteur de départ, sa vitesse a la même valeur qu'au lancer.",
        "reponse": True,
        "explication": r"""Seul le poids travaille : l'énergie mécanique $E_{\mathrm{m}} = \tfrac{1}{2}\,m\,v^2 + m\,g\,z$ se conserve. À la même altitude $z$, l'énergie potentielle est la même, donc l'énergie cinétique aussi : la vitesse a la même **valeur**. Seul son sens a changé : elle est maintenant dirigée vers le bas.

::: resultat
Vrai : même altitude, même énergie cinétique, donc même valeur de la vitesse.
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Vitesse par l'énergie",
        "partie": "Aspects énergétiques",
        "enonce": r"Du haut d'un pont, à $h = 12\ \mathrm{m}$ au-dessus de la rivière, on lance une pierre à $v_0 = 5{,}0\ \mathrm{m\cdot s^{-1}}$ (figure). On néglige l'action de l'air. Avec quelle vitesse arrive-t-elle dans l'eau, en $\mathrm{m\cdot s^{-1}}$ ($g = 9{,}81\ \mathrm{m\cdot s^{-2}}$) ?",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["16.1"],
        "placeholder": "en m/s",
        "tolerance": 0.15,
        "acceptees": ["16,1", "sqrt(5^2+2*9,81*12)"],
        "refusees": ["15.3", "20.3", "260"],
        "explication": r"""1. **Méthode** : on cherche une vitesse à une altitude donnée : l'énergie suffit, sans calculer la durée.
2. **Conservation de l'énergie mécanique** entre le lancer ($z = h$) et l'eau ($z = 0$) :
$$\tfrac{1}{2}\,m\,v^2 = \tfrac{1}{2}\,m\,v_0^2 + m\,g\,h \quad\text{donc}\quad v = \sqrt{v_0^2 + 2\,g\,h}$$
3. **Calcul** : $v = \sqrt{5{,}0^2 + 2 \times 9{,}81 \times 12} = \sqrt{260} \approx 16{,}1\ \mathrm{m\cdot s^{-1}}$ (figure). La direction du lancer n'intervient pas.

::: resultat
$v \approx 16{,}1\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Oublier la vitesse initiale ($\sqrt{2\,g\,h} \approx 15{,}3$) ou additionner les vitesses ($5{,}0 + 15{,}3$) : ce sont les **énergies** qui s'ajoutent, pas les vitesses.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Accélérateur linéaire",
        "partie": "Particule chargée dans un champ électrique uniforme",
        "enonce": r"Dans un accélérateur linéaire, des noyaux d'hélium $\mathrm{He^{2+}}$ (charge $q = 2e$), partis d'une vitesse négligeable, franchissent $6$ intervalles entre des tubes ; dans chaque intervalle, la tension vaut $U = 40\ \mathrm{kV}$ (figure). Quelle est leur énergie cinétique à la sortie ($e = 1{,}6 \times 10^{-19}\ \mathrm{C}$) ?",
        "figure": "c3_enonce",
        "choix": [
            r"$7{,}7 \times 10^{-14}\ \mathrm{J}$",
            r"$3{,}8 \times 10^{-14}\ \mathrm{J}$",
            r"$1{,}3 \times 10^{-14}\ \mathrm{J}$",
            r"$2{,}4 \times 10^{5}\ \mathrm{J}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Un intervalle** : le théorème de l'énergie cinétique donne $\Delta E_{\mathrm{c}} = |q|\,U = 2 \times 1{,}6 \times 10^{-19} \times 4{,}0 \times 10^{4} = 1{,}28 \times 10^{-14}\ \mathrm{J}$. Dans les tubes, le champ est nul : la vitesse ne change pas.
2. **Six intervalles** : $E_{\mathrm{c}} = 6 \times 1{,}28 \times 10^{-14} \approx 7{,}7 \times 10^{-14}\ \mathrm{J}$ (figure).

::: resultat
$E_{\mathrm{c}} \approx 7{,}7 \times 10^{-14}\ \mathrm{J}$.
:::

::: attention Erreur fréquente
Prendre la charge $e$ au lieu de $2e$ ($3{,}8 \times 10^{-14}\ \mathrm{J}$), ne compter qu'un intervalle, ou oublier la charge : $n\,U = 2{,}4 \times 10^{5}$ est en volts, pas en joules.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Énergie cinétique au sommet avec Python",
        "partie": "Aspects énergétiques",
        "enonce": r"""Une balle de $200\ \mathrm{g}$ est lancée avec $v_{0x} = 4{,}0\ \mathrm{m\cdot s^{-1}}$ et $v_{0z} = 6{,}0\ \mathrm{m\cdot s^{-1}}$ (axe $Oz$ vers le haut, air négligé). Qu'affiche le programme suivant ?

```python
m, g = 0.20, 9.81
vx, v0z = 4.0, 6.0
t = 0.0
while v0z - g * t > 0:
    t = t + 0.01
vz = v0z - g * t
Ec = m * (vx**2 + vz**2) / 2
print(round(t, 2), round(Ec, 1))
```""",
        "choix": [r"`0.62 1.6`", r"`0.62 0.0`", r"`0.62 5.2`", r"`1.22 1.6`"],
        "bonne": 0,
        "explication": r"""1. **La boucle** avance le temps par pas de $0{,}01\ \mathrm{s}$ tant que $v_z = v_{0z} - g\,t$ est positive : elle s'arrête au premier pas après le sommet, $t \approx 0{,}62\ \mathrm{s}$ (le sommet exact est à $\dfrac{6{,}0}{9{,}81} \approx 0{,}61\ \mathrm{s}$).
2. **Énergie cinétique** : $v_z$ est alors presque nulle, mais $v_x = 4{,}0\ \mathrm{m\cdot s^{-1}}$ reste : $E_{\mathrm{c}} \approx \tfrac{1}{2} \times 0{,}20 \times 4{,}0^2 = 1{,}6\ \mathrm{J}$ (figure).

::: resultat
Le programme affiche `0.62 1.6`.
:::

::: attention Erreur fréquente
Croire que l'énergie cinétique est nulle au sommet : seule la vitesse **verticale** s'annule. $5{,}2\ \mathrm{J}$ est l'énergie cinétique au lancer, et $1{,}22\ \mathrm{s}$ la date du retour au niveau de départ.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Travail des frottements",
        "partie": "Aspects énergétiques",
        "enonce": r"Un ballon de $0{,}60\ \mathrm{kg}$ est lancé du point A, à $h = 2{,}0\ \mathrm{m}$ du sol, à $v_0 = 9{,}0\ \mathrm{m\cdot s^{-1}}$. Il touche le sol en B à $v_{\mathrm{B}} = 10{,}0\ \mathrm{m\cdot s^{-1}}$ (figure). Calculer le travail des frottements de l'air entre A et B, en joules ($g = 9{,}81\ \mathrm{m\cdot s^{-2}}$ ; altitudes comptées depuis le sol).",
        "figure": "c5_enonce",
        "nature": "nombre",
        "reponses": ["-6.1"],
        "placeholder": "en J",
        "tolerance": 0.1,
        "acceptees": ["-6,07", "−6,1"],
        "refusees": ["6.1", "5.7", "17.5"],
        "explication": r"""1. **En A** : $E_{\mathrm{m,A}} = \tfrac{1}{2} \times 0{,}60 \times 9{,}0^2 + 0{,}60 \times 9{,}81 \times 2{,}0 = 24{,}3 + 11{,}8 \approx 36{,}1\ \mathrm{J}$.
2. **En B**, au sol : $E_{\mathrm{m,B}} = \tfrac{1}{2} \times 0{,}60 \times 10{,}0^2 = 30{,}0\ \mathrm{J}$.
3. **Travail des frottements** : c'est la variation d'énergie mécanique, $W(\vec{f}) = E_{\mathrm{m,B}} - E_{\mathrm{m,A}} \approx -6{,}1\ \mathrm{J}$ (figure).

::: resultat
$W(\vec{f}) \approx -6{,}1\ \mathrm{J}$ : travail négatif, les frottements freinent le ballon.
:::

::: attention Erreur fréquente
Oublier l'énergie potentielle en A ($30{,}0 - 24{,}3 = 5{,}7\ \mathrm{J}$, positif, absurde pour des frottements) ou faire la différence dans le mauvais sens ($+6{,}1\ \mathrm{J}$).
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice446", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Mouvement dans le champ de pesanteur",
        "intro": "Accélération d'un projectile, équations horaires, portée, mouvements indépendants, trajectoire d'un jet d'eau.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Champ électrique et particules chargées",
        "intro": "Champ d'un condensateur plan, sens de la force électrique, déviation et accélération d'un électron.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Aspects énergétiques",
        "intro": "Conservation de l'énergie mécanique, vitesse par l'énergie, accélérateur linéaire, programme Python, travail des frottements.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
