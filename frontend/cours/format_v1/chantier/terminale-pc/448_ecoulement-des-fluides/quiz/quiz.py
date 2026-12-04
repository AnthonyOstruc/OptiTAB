# -*- coding: utf-8 -*-
"""Quiz du chapitre « Écoulement des fluides » (physique-chimie Terminale, notion 448).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (forces à l'échelle, vecteurs vitesse dans le rapport des sections, tranches S v Δt).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_449.txt).
Données différentes du cours (bloc de 1,0 L, rocher, couronne, iceberg, seringue, immeuble de 12 m, Venturi
10 → 2,5 cm², réservoir de 1,25 m) et des exercices (cube de 10 cm, couronne, tuyau d'arrosage, Venturi 4,0 → 1,0 cm²,
tonneau, ballon-sonde, artère, vidange, débitmètre 12 → 3,0 cm², château d'eau, Pitot, montgolfière) : cubes à deux
profondeurs, bouée, pièce d'aluminium, œuf, densimètre, canal d'irrigation, canalisation à quatre départs, plongeuse,
cuve de récupération d'eau de pluie, vaporisateur, Venturi 6,0 → 2,0 cm², bateau-pompe.
"""

_CHAPITRE = {
    "notion": 448,
    "titre": "Écoulement des fluides",
    "parties": [
        "La poussée d’Archimède",
        "Écoulement d’un fluide et débit",
        "La relation de Bernoulli",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : poussée d'Archimède
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Poussée et profondeur",
        "partie": "La poussée d’Archimède",
        "enonce": r"Deux cubes identiques, A et B, sont entièrement immergés dans l'eau d'une cuve ; B est beaucoup plus profond que A (figure). La poussée d'Archimède est plus intense sur B que sur A.",
        "figure": "a1_enonce",
        "reponse": False,
        "explication": r"""1. **Expression** : $\Pi = \rho_{\mathrm{f}}\,V\,g$ ne dépend que de la masse volumique du liquide et du volume immergé, pas de la profondeur.
2. **Origine** : plus bas, les forces pressantes sur toutes les faces sont plus intenses, mais l'écart de pression entre la face du dessous et celle du dessus reste $\rho_{\mathrm{f}}\,g\,a$ ($a$ : arête du cube). Leur résultante ne change donc pas.
3. **Ici** : même liquide, même volume immergé : $\Pi_{\mathrm{A}} = \Pi_{\mathrm{B}}$ (figure).

::: resultat
Faux : les deux cubes, entièrement immergés, subissent la **même** poussée d'Archimède.
:::

::: attention Erreur fréquente
Confondre pression et poussée : la pression augmente avec la profondeur, mais la poussée vient de la **différence** de pression entre le bas et le haut de l'objet, qui ne dépend pas de la profondeur dans un liquide.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Calculer une poussée d'Archimède",
        "partie": "La poussée d’Archimède",
        "enonce": r"Une bouée sphérique de volume $V = 0{,}30\ \mathrm{m^3}$ est maintenue entièrement immergée dans l'eau de mer par une chaîne (figure). Calculer la poussée d'Archimède qu'elle subit, en newtons. Données : $\rho_{\mathrm{mer}} = 1\,025\ \mathrm{kg\cdot m^{-3}}$ ; $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$.",
        "figure": "a2_enonce",
        "nature": "nombre",
        "reponses": ["3017"],
        "placeholder": "en N",
        "tolerance": 20,
        "acceptees": ["3020", "3016,6", "3000"],
        "refusees": ["2943", "308", "0.30"],
        "explication": r"""1. **Formule** : $\Pi = \rho_{\mathrm{mer}}\,V\,g$, où $V$ est le volume immergé, ici tout le volume de la bouée.
2. **Calcul** : $\Pi = 1\,025 \times 0{,}30 \times 9{,}81 \approx 3{,}02 \times 10^{3}\ \mathrm{N}$.
3. **Sens physique** : c'est le poids de l'eau de mer déplacée, soit environ $308\ \mathrm{kg}$ d'eau. La force est verticale, vers le haut, appliquée au centre de la bouée (figure).

::: resultat
$\Pi \approx 3{,}02 \times 10^{3}\ \mathrm{N}$, verticale, vers le haut.
:::

::: attention Erreur fréquente
Prendre la masse volumique de la bouée au lieu de celle du **fluide** déplacé, ou oublier $g$ : on trouve alors une masse ($308\ \mathrm{kg}$), pas une force.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Poids apparent au dynamomètre",
        "partie": "La poussée d’Archimède",
        "enonce": r"Une pièce d'aluminium de masse $m = 1{,}62\ \mathrm{kg}$, suspendue à un dynamomètre, est entièrement plongée dans l'eau (figure). Que lit-on sur le dynamomètre ? Données : $\rho_{\mathrm{Al}} = 2\,700\ \mathrm{kg\cdot m^{-3}}$ ; $\rho_{\mathrm{eau}} = 1\,000\ \mathrm{kg\cdot m^{-3}}$ ; $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$.",
        "figure": "a3_enonce",
        "choix": [
            r"$10{,}0\ \mathrm{N}$",
            r"$15{,}9\ \mathrm{N}$",
            r"$5{,}9\ \mathrm{N}$",
            r"$21{,}8\ \mathrm{N}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Volume** de la pièce : $V = \dfrac{m}{\rho_{\mathrm{Al}}} = \dfrac{1{,}62}{2\,700} = 6{,}0 \times 10^{-4}\ \mathrm{m^3}$, soit $0{,}60\ \mathrm{L}$.
2. **Forces** sur la pièce immobile (figure, à l'échelle) : le poids $P = m\,g = 15{,}9\ \mathrm{N}$, vers le bas ; la poussée $\Pi = \rho_{\mathrm{eau}}\,V\,g = 5{,}9\ \mathrm{N}$ et la tension du fil $T$, vers le haut.
3. **Équilibre** : $T + \Pi = P$, donc $T = P - \Pi = 15{,}9 - 5{,}9 = 10{,}0\ \mathrm{N}$. Le dynamomètre mesure la tension du fil.

::: resultat
Le dynamomètre indique $10{,}0\ \mathrm{N}$ : c'est le poids apparent de la pièce dans l'eau.
:::

::: attention Erreur fréquente
Lire le poids réel ($15{,}9\ \mathrm{N}$) comme si l'eau ne poussait pas, ou ajouter la poussée au poids ($21{,}8\ \mathrm{N}$) : la poussée est dirigée vers le **haut**, elle allège la pièce.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Flotter ou couler",
        "partie": "La poussée d’Archimède",
        "enonce": r"Un œuf frais a une masse volumique moyenne de $1\,030\ \mathrm{kg\cdot m^{-3}}$. On le dépose dans différents liquides. Dans lesquels flotte-t-il ?",
        "choix": [
            r"L'eau douce ($1\,000\ \mathrm{kg\cdot m^{-3}}$)",
            r"L'eau de mer ($1\,025\ \mathrm{kg\cdot m^{-3}}$)",
            r"Une eau très salée ($1\,100\ \mathrm{kg\cdot m^{-3}}$)",
            r"La glycérine ($1\,260\ \mathrm{kg\cdot m^{-3}}$)",
            r"L'huile de tournesol ($920\ \mathrm{kg\cdot m^{-3}}$)",
        ],
        "bonnes": [2, 3],
        "explication": r"""1. **Forces** sur l'œuf entièrement immergé : son poids $\rho_{\mathrm{œuf}}\,V\,g$ et la poussée $\rho_{\mathrm{liq}}\,V\,g$. Le volume $V$ et $g$ sont les mêmes : seule compte la comparaison des masses volumiques.
2. **Critère** : si $\rho_{\mathrm{liq}} > \rho_{\mathrm{œuf}}$, la poussée l'emporte, l'œuf remonte et flotte ; sinon, il coule.
3. **Comparaison** avec $1\,030\ \mathrm{kg\cdot m^{-3}}$ (figure) : l'eau très salée et la glycérine sont plus denses que l'œuf ; l'eau douce, l'eau de mer (à peine moins dense) et l'huile le sont moins.

::: resultat
L'œuf flotte dans l'eau très salée et dans la glycérine ; il coule dans les trois autres liquides.
:::

::: attention Erreur fréquente
Penser que l'eau de mer suffit toujours à faire flotter : avec $1\,025\ \mathrm{kg\cdot m^{-3}}$, elle reste ici un peu **moins** dense que l'œuf. Il faut comparer les valeurs, pas se fier à l'intuition.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le densimètre",
        "partie": "La poussée d’Archimède",
        "enonce": r"Un densimètre de masse $m = 16\ \mathrm{g}$ flotte verticalement dans l'eau ($1\,000\ \mathrm{kg\cdot m^{-3}}$) : la surface affleure le repère « 1,000 » de sa tige, de section $s = 0{,}40\ \mathrm{cm^2}$ (figure). On le place dans de l'alcool ($800\ \mathrm{kg\cdot m^{-3}}$). De combien de centimètres s'enfonce-t-il de plus ?",
        "figure": "a5_enonce",
        "nature": "nombre",
        "reponses": ["10"],
        "placeholder": "en cm",
        "tolerance": 0.2,
        "acceptees": ["10,0", "10.0"],
        "refusees": ["4", "8", "40"],
        "explication": r"""1. **Flottaison** : à l'équilibre, $\Pi = P$, soit $\rho_{\mathrm{liq}}\,V_{\mathrm{imm}}\,g = m\,g$, donc $V_{\mathrm{imm}} = \dfrac{m}{\rho_{\mathrm{liq}}}$.
2. **Volumes immergés** ($1\,000\ \mathrm{kg\cdot m^{-3}} = 1{,}000\ \mathrm{g\cdot cm^{-3}}$) : dans l'eau, $V_{\mathrm{eau}} = \dfrac{16}{1{,}000} = 16\ \mathrm{cm^3}$ ; dans l'alcool, $V_{\mathrm{alc}} = \dfrac{16}{0{,}800} = 20\ \mathrm{cm^3}$.
3. **Enfoncement supplémentaire** : les $4{,}0\ \mathrm{cm^3}$ de plus sont pris dans la tige : $\Delta\ell = \dfrac{4{,}0\ \mathrm{cm^3}}{0{,}40\ \mathrm{cm^2}} = 10\ \mathrm{cm}$ (figure).

::: resultat
Le densimètre s'enfonce de $10\ \mathrm{cm}$ de plus dans l'alcool : moins le liquide est dense, plus il s'enfonce.
:::

::: attention Erreur fréquente
Croire qu'il s'enfonce moins dans un liquide moins dense, ou diviser le volume immergé total ($16\ \mathrm{cm^3}$) par la section : seule la **différence** de volume, $4{,}0\ \mathrm{cm^3}$, se loge dans la tige.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : débit
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le débit dans un tuyau de section variable",
        "partie": "Écoulement d’un fluide et débit",
        "enonce": r"De l'eau s'écoule en régime permanent dans un tuyau dont la section passe de $S_1$ à $S_2$, plus petite (figure). Le débit volumique est le même à travers $S_1$ et à travers $S_2$.",
        "figure": "b1_enonce",
        "reponse": True,
        "explication": r"""1. **Fluide incompressible** en régime permanent : l'eau ne peut ni se comprimer ni s'accumuler entre les deux sections.
2. **Conséquence** : pendant $\Delta t$, le volume qui traverse $S_1$, $S_1\,v_1\,\Delta t$, est égal à celui qui traverse $S_2$, $S_2\,v_2\,\Delta t$ (figure) : $D_{\mathrm{v}} = S_1\,v_1 = S_2\,v_2$.
3. **Vitesses** : comme $S_2 < S_1$, l'eau va plus vite dans la partie étroite, mais le volume qui passe chaque seconde est le même.

::: resultat
Vrai : le débit volumique se conserve, $S_1\,v_1 = S_2\,v_2$.
:::

::: attention Erreur fréquente
Penser qu'un rétrécissement « freine » le débit : il augmente la vitesse sans changer le volume qui passe chaque seconde.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Le débit d'un canal",
        "partie": "Écoulement d’un fluide et débit",
        "enonce": r"Dans un canal d'irrigation, l'eau occupe une section rectangulaire de $3{,}0\ \mathrm{m}$ de large sur $1{,}2\ \mathrm{m}$ de profondeur (figure). Elle avance à la vitesse moyenne $v = 0{,}75\ \mathrm{m\cdot s^{-1}}$. Calculer le débit volumique, en $\mathrm{m^3\cdot s^{-1}}$.",
        "figure": "b2_enonce",
        "nature": "nombre",
        "reponses": ["2.7"],
        "placeholder": "en m³/s",
        "tolerance": 0.03,
        "acceptees": ["2,7", "2.70"],
        "refusees": ["3.6", "4.8", "0.27"],
        "explication": r"""1. **Section** traversée par l'eau : $S = 3{,}0 \times 1{,}2 = 3{,}6\ \mathrm{m^2}$.
2. **Débit** : $D_{\mathrm{v}} = S\,v = 3{,}6 \times 0{,}75 = 2{,}7\ \mathrm{m^3\cdot s^{-1}}$ (figure).
3. **Sens physique** : chaque seconde, $2{,}7\ \mathrm{m^3}$ d'eau, soit $2\,700\ \mathrm{L}$, traversent la section du canal.

::: resultat
$D_{\mathrm{v}} = 2{,}7\ \mathrm{m^3\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Diviser la section par la vitesse ($4{,}8$) ou donner la seule section ($3{,}6\ \mathrm{m^2}$) : le débit est le **produit** $S\,v$, en $\mathrm{m^3\cdot s^{-1}}$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Section, diamètre et vitesse",
        "partie": "Écoulement d’un fluide et débit",
        "enonce": r"Le débit d'un fluide incompressible est conservé dans un tuyau circulaire. Associer chaque modification du tuyau à son effet sur la vitesse du fluide.",
        "gauche": [
            r"Le diamètre est divisé par $3$",
            r"La section est divisée par $3$",
            r"Le diamètre est multiplié par $2$",
            r"La section est multipliée par $2$",
        ],
        "droite": [
            r"La vitesse est multipliée par $9$",
            r"La vitesse est multipliée par $3$",
            r"La vitesse est divisée par $4$",
            r"La vitesse est divisée par $2$",
        ],
        "explication": r"""1. **Conservation du débit** : $S_1\,v_1 = S_2\,v_2$, donc $\dfrac{v_2}{v_1} = \dfrac{S_1}{S_2}$ : la vitesse varie à l'inverse de la section.
2. **Tuyau circulaire** : $S = \dfrac{\pi\,d^2}{4}$ varie comme le carré du diamètre. Diamètre divisé par $3$ : section divisée par $9$, vitesse multipliée par $9$. Diamètre multiplié par $2$ : section multipliée par $4$, vitesse divisée par $4$ (figure).
3. **Section donnée directement** : section divisée par $3$, vitesse multipliée par $3$ ; section multipliée par $2$, vitesse divisée par $2$.

::: resultat
Diamètre $\div\,3$ : vitesse $\times\,9$ ; section $\div\,3$ : vitesse $\times\,3$ ; diamètre $\times\,2$ : vitesse $\div\,4$ ; section $\times\,2$ : vitesse $\div\,2$.
:::

::: attention Erreur fréquente
Utiliser le rapport des diamètres comme celui des sections : la section varie comme le **carré** du diamètre.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Vecteurs vitesse dans un rétrécissement",
        "partie": "Écoulement d’un fluide et débit",
        "enonce": r"De l'eau s'écoule en régime permanent dans un tuyau circulaire dont le diamètre est divisé par $2$ entre le point A et le point B. Quelle figure représente correctement les vecteurs vitesse en A et en B ?",
        "choix_figures": ["b4_a", "b4_b", "b4_c", "b4_d"],
        "bonne": 0,
        "explication": r"""1. **Sections** : le diamètre est divisé par $2$, donc la section est divisée par $2^2 = 4$.
2. **Conservation du débit** : $S_{\mathrm{A}}\,v_{\mathrm{A}} = S_{\mathrm{B}}\,v_{\mathrm{B}}$, donc $v_{\mathrm{B}} = 4\,v_{\mathrm{A}}$ : le vecteur en B est quatre fois plus long qu'en A.
3. **Direction** : chaque vecteur vitesse est tangent à la ligne de courant, ici parallèle à l'axe du tuyau, dans le sens de l'écoulement.

::: resultat
La bonne figure montre $\vec{v}_{\mathrm{B}}$ quatre fois plus long que $\vec{v}_{\mathrm{A}}$, tous deux le long de l'axe (figure).
:::

::: attention Erreur fréquente
Prendre $v_{\mathrm{B}} = 2\,v_{\mathrm{A}}$ en raisonnant sur les diamètres, ou croire que le fluide ralentit dans la partie étroite.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Une canalisation qui se divise",
        "partie": "Écoulement d’un fluide et débit",
        "enonce": r"Une canalisation de diamètre $d_1 = 10\ \mathrm{cm}$, où l'eau circule à $v_1 = 1{,}2\ \mathrm{m\cdot s^{-1}}$, alimente quatre tuyaux identiques de diamètre $d_2 = 2{,}5\ \mathrm{cm}$ qui se partagent le débit (figure). Calculer la vitesse de l'eau dans chacun des quatre tuyaux, en $\mathrm{m\cdot s^{-1}}$.",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["4.8"],
        "placeholder": "en m/s",
        "tolerance": 0.05,
        "acceptees": ["4,8", "4.80"],
        "refusees": ["19.2", "1.2", "0.3"],
        "explication": r"""1. **Débit total** : $D_{\mathrm{v}} = S_1\,v_1 = \dfrac{\pi \times 0{,}10^2}{4} \times 1{,}2$, soit $D_{\mathrm{v}} \approx 9{,}4 \times 10^{-3}\ \mathrm{m^3\cdot s^{-1}}$ ($9{,}4\ \mathrm{L\cdot s^{-1}}$).
2. **Partage** : l'eau ne s'accumule pas, le débit total se répartit entre les quatre tuyaux : $D_{\mathrm{v}} = 4\,S_2\,v_2$, soit $2{,}36\ \mathrm{L\cdot s^{-1}}$ par tuyau (figure).
3. **Vitesse** : $v_2 = \dfrac{S_1\,v_1}{4\,S_2} = \dfrac{1}{4}\left(\dfrac{d_1}{d_2}\right)^2 v_1$, avec $\left(\dfrac{d_1}{d_2}\right)^2 = 16$ : $v_2 = \dfrac{16}{4} \times 1{,}2 = 4{,}8\ \mathrm{m\cdot s^{-1}}$.

::: resultat
$v_2 = 4{,}8\ \mathrm{m\cdot s^{-1}}$ dans chacun des quatre tuyaux.
:::

::: attention Erreur fréquente
Oublier que le débit se **partage** : $19{,}2\ \mathrm{m\cdot s^{-1}}$ serait la vitesse si un seul tuyau recevait tout le débit. Utiliser le rapport des diamètres sans l'élever au carré donne $1{,}2\ \mathrm{m\cdot s^{-1}}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : relation de Bernoulli
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La pression dans un Venturi",
        "partie": "La relation de Bernoulli",
        "enonce": r"De l'eau s'écoule dans un tube de Venturi horizontal (figure). Dans la partie étroite (point 2), la pression est plus élevée qu'au point 1, car l'eau y est « serrée ».",
        "figure": "c1_enonce",
        "reponse": False,
        "explication": r"""1. **Débit** : la section est plus petite en 2, donc $v_2 > v_1$.
2. **Bernoulli** entre 1 et 2, sur une même ligne de courant horizontale : $p_1 + \tfrac{1}{2}\rho\,v_1^2 = p_2 + \tfrac{1}{2}\rho\,v_2^2$, donc $p_1 - p_2 = \tfrac{1}{2}\rho\,(v_2^2 - v_1^2) > 0$.
3. **Observation** : deux tubes verticaux ouverts le montrent, l'eau monte moins haut au-dessus de la partie étroite (figure).

::: resultat
Faux : la pression est plus **faible** là où l'eau va le plus vite, dans la partie étroite (effet Venturi).
:::

::: attention Erreur fréquente
Croire qu'un liquide « serré » dans un rétrécissement y est comprimé : il est incompressible, il accélère et sa pression baisse.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "La pression sous l'eau",
        "partie": "La relation de Bernoulli",
        "enonce": r"Une plongeuse est immobile à $h = 18\ \mathrm{m}$ sous la surface de la mer (figure). Calculer la pression de l'eau à cette profondeur, en $10^{5}\ \mathrm{Pa}$. Données : $\rho_{\mathrm{mer}} = 1\,025\ \mathrm{kg\cdot m^{-3}}$ ; $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$ ; $p_{\mathrm{atm}} = 1{,}013 \times 10^{5}\ \mathrm{Pa}$.",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["2.82"],
        "placeholder": "en 10⁵ Pa",
        "tolerance": 0.025,
        "acceptees": ["2,82", "2,8", "2.823"],
        "refusees": ["1.81", "1.013", "2.78"],
        "explication": r"""1. **Fluide immobile** : avec $v = 0$, la relation de Bernoulli redonne la statique des fluides : $p_{\mathrm{A}} + \rho\,g\,z_{\mathrm{A}} = p_{\mathrm{P}} + \rho\,g\,z_{\mathrm{P}}$.
2. **Points** : A à la surface, où $p_{\mathrm{A}} = p_{\mathrm{atm}}$ ; P à la plongeuse, avec $z_{\mathrm{A}} - z_{\mathrm{P}} = h = 18\ \mathrm{m}$ (figure).
3. **Calcul** : $p_{\mathrm{P}} = p_{\mathrm{atm}} + \rho\,g\,h$, avec $\rho\,g\,h = 1\,025 \times 9{,}81 \times 18$, soit $1{,}81 \times 10^{5}\ \mathrm{Pa}$ ; donc $p_{\mathrm{P}} = 1{,}013 \times 10^{5} + 1{,}81 \times 10^{5}$.

::: resultat
$p_{\mathrm{P}} \approx 2{,}82 \times 10^{5}\ \mathrm{Pa}$, près de trois fois la pression atmosphérique.
:::

::: attention Erreur fréquente
Oublier la pression atmosphérique qui s'exerce sur la surface : $\rho\,g\,h \approx 1{,}81 \times 10^{5}\ \mathrm{Pa}$ n'est que la **surpression** due à l'eau.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La formule de Torricelli",
        "partie": "La relation de Bernoulli",
        "enonce": r"Le robinet d'une cuve de récupération d'eau de pluie est situé $h = 45\ \mathrm{cm}$ sous la surface libre (figure). La cuve est large et ouverte ; on néglige les frottements. Avec quelle vitesse l'eau sort-elle du robinet grand ouvert ? ($g = 9{,}81\ \mathrm{m\cdot s^{-2}}$)",
        "figure": "c3_enonce",
        "choix": [
            r"$3{,}0\ \mathrm{m\cdot s^{-1}}$",
            r"$8{,}8\ \mathrm{m\cdot s^{-1}}$",
            r"$2{,}1\ \mathrm{m\cdot s^{-1}}$",
            r"$0{,}94\ \mathrm{m\cdot s^{-1}}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Points** d'une même ligne de courant : A à la surface libre, B à la sortie du robinet. En A et en B, l'eau est à l'air libre : $p_{\mathrm{A}} = p_{\mathrm{B}} = p_{\mathrm{atm}}$. La cuve est large : $v_{\mathrm{A}} \approx 0$.
2. **Bernoulli** : $\rho\,g\,z_{\mathrm{A}} = \tfrac{1}{2}\rho\,v_{\mathrm{B}}^2 + \rho\,g\,z_{\mathrm{B}}$, d'où la formule de Torricelli $v_{\mathrm{B}} = \sqrt{2\,g\,h}$.
3. **Calcul**, avec $h$ en mètres : $v_{\mathrm{B}} = \sqrt{2 \times 9{,}81 \times 0{,}45} \approx 3{,}0\ \mathrm{m\cdot s^{-1}}$ (figure).

::: resultat
$v_{\mathrm{B}} \approx 3{,}0\ \mathrm{m\cdot s^{-1}}$ : la vitesse d'un objet tombé en chute libre d'une hauteur de $45\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Oublier la racine carrée ($8{,}8$), oublier le facteur $2$ ($2{,}1$) ou se tromper dans la conversion de $h$ : $0{,}94\ \mathrm{m\cdot s^{-1}}$ correspond à $h = 4{,}5\ \mathrm{cm}$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Bernoulli ou Archimède ?",
        "partie": "La relation de Bernoulli",
        "enonce": r"Parmi ces phénomènes, lesquels s'expliquent par la relation de Bernoulli ?",
        "choix": [
            r"Le parfum monte dans le tube d'un vaporisateur quand on souffle de l'air au-dessus",
            r"Une toiture peut être soulevée par un vent violent",
            r"Un glaçon flotte sur l'eau",
            r"L'eau jaillit plus vite d'un trou percé bas dans un réservoir que d'un trou percé haut",
            r"Une montgolfière s'élève quand on chauffe l'air de son enveloppe",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Vitesse et pression** : au-dessus du tube du vaporisateur, l'air rapide est à une pression inférieure à $p_{\mathrm{atm}}$ ; la pression atmosphérique qui s'exerce sur le parfum le pousse dans le tube (figure). De même, le vent rapide au-dessus d'un toit y abaisse la pression, alors que l'air sous le toit est presque immobile : le toit est poussé vers le haut.
2. **Torricelli** : $v = \sqrt{2\,g\,h}$ découle de la relation de Bernoulli ; plus le trou est profond sous la surface, plus le jet est rapide.
3. **Archimède** : le glaçon (moins dense que l'eau) et la montgolfière (air chaud moins dense que l'air extérieur) s'expliquent par la poussée d'Archimède, dans un fluide au repos.

::: resultat
La relation de Bernoulli explique le vaporisateur, la toiture soulevée et le jet plus rapide d'un trou profond ; le glaçon et la montgolfière relèvent de la poussée d'Archimède.
:::

::: attention Erreur fréquente
Attribuer à Bernoulli tout ce qui « monte » : la flottaison et l'ascension d'une montgolfière se produisent dans un fluide **au repos**, c'est la poussée d'Archimède.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Mesurer avec un tube de Venturi",
        "partie": "La relation de Bernoulli",
        "enonce": r"Dans un tube de Venturi horizontal, la section passe de $S_1 = 6{,}0\ \mathrm{cm^2}$ à $S_2 = 2{,}0\ \mathrm{cm^2}$ ; l'eau arrive à $v_1 = 0{,}60\ \mathrm{m\cdot s^{-1}}$. Deux tubes verticaux ouverts indiquent la pression en 1 et en 2 (figure). Calculer la différence de hauteur d'eau $\Delta h$ entre les deux tubes, en centimètres. Données : $\rho = 1\,000\ \mathrm{kg\cdot m^{-3}}$ ; $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$ ; frottements négligés.",
        "figure": "c5_enonce",
        "nature": "nombre",
        "reponses": ["14.7"],
        "placeholder": "en cm",
        "tolerance": 0.35,
        "acceptees": ["14,7", "15", "14.68"],
        "refusees": ["16.5", "7.3", "1.47"],
        "explication": r"""1. **Débit** : $v_2 = v_1\,\dfrac{S_1}{S_2} = 0{,}60 \times 3 = 1{,}8\ \mathrm{m\cdot s^{-1}}$.
2. **Bernoulli** (tube horizontal) : $p_1 - p_2 = \tfrac{1}{2}\rho\,(v_2^2 - v_1^2)$, soit $500 \times (3{,}24 - 0{,}36) = 1{,}44 \times 10^{3}\ \mathrm{Pa}$.
3. **Tubes verticaux** : l'eau y est immobile, donc $p_1 - p_2 = \rho\,g\,\Delta h$ et $\Delta h = \dfrac{1\,440}{1\,000 \times 9{,}81} \approx 0{,}147\ \mathrm{m}$ (figure).

::: resultat
$\Delta h \approx 14{,}7\ \mathrm{cm}$, l'eau étant plus basse dans le tube placé au-dessus de la partie étroite.
:::

::: attention Erreur fréquente
Écrire $\tfrac{1}{2}\rho\,(v_2 - v_1)^2$ au lieu de $\tfrac{1}{2}\rho\,(v_2^2 - v_1^2)$ ($7{,}3\ \mathrm{cm}$), ou oublier le terme $\tfrac{1}{2}\rho\,v_1^2$ ($16{,}5\ \mathrm{cm}$).
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice448", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La poussée d'Archimède",
        "intro": "Origine de la poussée, calcul, poids apparent au dynamomètre, flotter ou couler, densimètre.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Débit et conservation du débit",
        "intro": "Débit volumique, conservation dans un rétrécissement, section et diamètre, canalisation qui se divise.",
        "duree": 8,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "La relation de Bernoulli",
        "intro": "Effet Venturi, pression sous l'eau, formule de Torricelli, applications et mesure avec un tube de Venturi.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
