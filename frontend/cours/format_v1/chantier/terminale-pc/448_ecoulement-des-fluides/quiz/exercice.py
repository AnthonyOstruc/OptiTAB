# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Écoulement des fluides » (notion 448) : le bateau-pompe.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Bateau de 18 t dans l'eau de mer (1 025 kg/m³) : V_imm = 17,6 m³ ; 2,5 t embarquées, flottaison 40 m² : Δh = 6,1 cm.
Pompe : 3 000 L/min = 0,050 m³/s ; tuyau de 10 cm : v_A = 6,37 m/s ; lance de 4,0 cm : v_B = 39,8 m/s ;
jet vertical : h = v_B²/(2g) ≈ 81 m ; surpression à l'entrée de la lance : ½ρ(v_B² − v_A²) ≈ 7,9 × 10⁵ Pa.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le bateau-pompe des pompiers",
    "intro": "Une épreuve type bac en 8 questions : flottaison, débit et vitesses, relation de Bernoulli, hauteur du jet et limites du modèle.",
    "duree": 25,
    "parties": [
        "La poussée d’Archimède",
        "Écoulement d’un fluide et débit",
        "La relation de Bernoulli",
    ],
    "contexte": r"""Dans un port, les pompiers disposent d'un bateau-pompe de masse $m = 18\ \mathrm{t}$. Sa pompe aspire l'eau de mer et l'envoie, par un tuyau de diamètre $d_{\mathrm{A}} = 10\ \mathrm{cm}$, jusqu'à une lance fixée sur le pont, dont l'orifice de sortie a un diamètre $d_{\mathrm{B}} = 4{,}0\ \mathrm{cm}$ (figure). Le débit de la pompe vaut $D_{\mathrm{v}} = 3\,000\ \mathrm{L\cdot min^{-1}}$.

- Eau de mer : $\rho = 1\,025\ \mathrm{kg\cdot m^{-3}}$, supposée incompressible ; $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$ ; $p_{\mathrm{atm}} = 1{,}013 \times 10^{5}\ \mathrm{Pa}$.
- Sauf mention contraire, l'écoulement est permanent et on néglige tous les frottements.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Volume immergé de la coque",
            "partie": "La poussée d’Archimède",
            "enonce": r"Le bateau flotte à l'équilibre dans le port. Quel est le volume de sa partie immergée ?",
            "choix": [
                r"$17{,}6\ \mathrm{m^3}$",
                r"$18{,}0\ \mathrm{m^3}$",
                r"$18{,}5\ \mathrm{m^3}$",
                r"$172\ \mathrm{m^3}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Forces** : le bateau est soumis à son poids $P = m\,g$ et à la poussée d'Archimède $\Pi = \rho\,V_{\mathrm{imm}}\,g$ exercée par l'eau de mer.
2. **Équilibre** : $\Pi = P$, soit $\rho\,V_{\mathrm{imm}}\,g = m\,g$ ; $g$ se simplifie : $V_{\mathrm{imm}} = \dfrac{m}{\rho}$.
3. **Calcul** : $V_{\mathrm{imm}} = \dfrac{18 \times 10^{3}}{1\,025} \approx 17{,}6\ \mathrm{m^3}$ (figure).

::: resultat
$V_{\mathrm{imm}} \approx 17{,}6\ \mathrm{m^3}$ : le bateau déplace $18\ \mathrm{t}$ d'eau de mer, sa propre masse.
:::

::: attention Erreur fréquente
Prendre la masse volumique de l'eau douce ($18{,}0\ \mathrm{m^3}$), multiplier par $1{,}025$ au lieu de diviser ($18{,}5$), ou garder $g$ d'un seul côté ($172\ \mathrm{m^3}$) : $g$ apparaît dans les deux forces et se simplifie.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Embarquer une charge",
            "partie": "La poussée d’Archimède",
            "enonce": r"On embarque $2{,}5\ \mathrm{t}$ d'émulseur, un produit qui sert à faire de la mousse. La surface de flottaison de la coque vaut $S_{\mathrm{f}} = 40\ \mathrm{m^2}$ ; on la suppose constante sur quelques centimètres. De combien de centimètres le bateau s'enfonce-t-il ?",
            "nature": "nombre",
            "reponses": ["6.1"],
            "placeholder": "en cm",
            "tolerance": 0.1,
            "acceptees": ["6,1", "6.10", "6"],
            "refusees": ["6.25", "0.061", "62.5"],
            "explication": r"""1. **Volume immergé supplémentaire** : à l'équilibre, la poussée supplémentaire compense le poids ajouté : $\rho\,\Delta V\,g = \Delta m\,g$, donc $\Delta V = \dfrac{\Delta m}{\rho} = \dfrac{2\,500}{1\,025} \approx 2{,}44\ \mathrm{m^3}$.
2. **Tranche immergée** : ce volume est une tranche de surface $S_{\mathrm{f}}$ et d'épaisseur $\Delta h$ (figure) : $\Delta V = S_{\mathrm{f}}\,\Delta h$.
3. **Calcul** : $\Delta h = \dfrac{2{,}44}{40} \approx 0{,}061\ \mathrm{m}$.

::: resultat
Le bateau s'enfonce d'environ $6{,}1\ \mathrm{cm}$.
:::

::: attention Erreur fréquente
Prendre l'eau douce ($6{,}25\ \mathrm{cm}$) alors que le bateau est en mer, ou répondre en mètres ($0{,}061$) quand on demande des centimètres.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Vitesse dans le tuyau",
            "partie": "Écoulement d’un fluide et débit",
            "enonce": r"Quelle est la vitesse de l'eau dans le tuyau de diamètre $d_{\mathrm{A}} = 10\ \mathrm{cm}$ ?",
            "choix": [
                r"$6{,}4\ \mathrm{m\cdot s^{-1}}$",
                r"$1{,}6\ \mathrm{m\cdot s^{-1}}$",
                r"$382\ \mathrm{m\cdot s^{-1}}$",
                r"$0{,}50\ \mathrm{m\cdot s^{-1}}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Débit en unités SI** : $D_{\mathrm{v}} = \dfrac{3\,000 \times 10^{-3}\ \mathrm{m^3}}{60\ \mathrm{s}}$, soit $D_{\mathrm{v}} = 5{,}0 \times 10^{-2}\ \mathrm{m^3\cdot s^{-1}}$.
2. **Section** : $S_{\mathrm{A}} = \dfrac{\pi\,d_{\mathrm{A}}^2}{4} = \dfrac{\pi \times 0{,}10^2}{4}$, soit $S_{\mathrm{A}} \approx 7{,}85 \times 10^{-3}\ \mathrm{m^2}$ (figure).
3. **Vitesse** : $v_{\mathrm{A}} = \dfrac{D_{\mathrm{v}}}{S_{\mathrm{A}}} = \dfrac{5{,}0 \times 10^{-2}}{7{,}85 \times 10^{-3}}$, soit $v_{\mathrm{A}} \approx 6{,}4\ \mathrm{m\cdot s^{-1}}$.

::: resultat
$v_{\mathrm{A}} \approx 6{,}4\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Prendre le diamètre pour le rayon dans $\pi\,r^2$ ($1{,}6\ \mathrm{m\cdot s^{-1}}$), oublier de convertir les minutes en secondes ($382\ \mathrm{m\cdot s^{-1}}$) ou diviser le débit par le diamètre ($0{,}50$).
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Vitesse à la sortie de la lance",
            "partie": "Écoulement d’un fluide et débit",
            "enonce": r"En déduire la vitesse $v_{\mathrm{B}}$ de l'eau à la sortie de la lance, en $\mathrm{m\cdot s^{-1}}$.",
            "nature": "nombre",
            "reponses": ["39.8"],
            "placeholder": "en m/s",
            "tolerance": 0.5,
            "acceptees": ["39,8", "40", "39.79"],
            "refusees": ["15.9", "6.4", "2.5"],
            "explication": r"""1. **Conservation du débit** entre A et B : $S_{\mathrm{A}}\,v_{\mathrm{A}} = S_{\mathrm{B}}\,v_{\mathrm{B}}$.
2. **Rapport des sections** : $\dfrac{S_{\mathrm{A}}}{S_{\mathrm{B}}} = \left(\dfrac{d_{\mathrm{A}}}{d_{\mathrm{B}}}\right)^2$, soit $\left(\dfrac{10}{4{,}0}\right)^2 = 6{,}25$.
3. **Calcul** : $v_{\mathrm{B}} = 6{,}25 \times 6{,}37 \approx 39{,}8\ \mathrm{m\cdot s^{-1}}$, environ $143\ \mathrm{km\cdot h^{-1}}$ (figure).

::: resultat
$v_{\mathrm{B}} \approx 39{,}8\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Multiplier par le rapport des diamètres ($2{,}5$) au lieu du rapport des sections ($6{,}25$) : on trouve $15{,}9\ \mathrm{m\cdot s^{-1}}$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Hauteur du jet",
            "partie": "La relation de Bernoulli",
            "enonce": r"On dirige le jet verticalement vers le haut. D'après la relation de Bernoulli, jusqu'à quelle hauteur au-dessus de la lance l'eau peut-elle monter ?",
            "choix": [
                r"$81\ \mathrm{m}$",
                r"$161\ \mathrm{m}$",
                r"$2{,}0\ \mathrm{m}$",
                r"$1{,}0 \times 10^{3}\ \mathrm{m}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Points** d'une même ligne de courant : B à la sortie de la lance, C au sommet du jet. En B et en C, l'eau est à l'air libre : $p_{\mathrm{B}} = p_{\mathrm{C}} = p_{\mathrm{atm}}$ ; au sommet, $v_{\mathrm{C}} = 0$.
2. **Bernoulli** : $\tfrac{1}{2}\rho\,v_{\mathrm{B}}^2 + \rho\,g\,z_{\mathrm{B}} = \rho\,g\,z_{\mathrm{C}}$, donc $h = z_{\mathrm{C}} - z_{\mathrm{B}} = \dfrac{v_{\mathrm{B}}^2}{2\,g}$.
3. **Calcul** : $h = \dfrac{39{,}8^2}{2 \times 9{,}81} \approx 81\ \mathrm{m}$ (figure).

::: resultat
$h \approx 81\ \mathrm{m}$ au-dessus de la lance, en l'absence de frottements.
:::

::: attention Erreur fréquente
Oublier le facteur $\tfrac{1}{2}$ ($161\ \mathrm{m}$), oublier le carré de la vitesse ($2{,}0\ \mathrm{m}$) ou garder la vitesse en $\mathrm{km\cdot h^{-1}}$, ce qui donne une hauteur absurde d'environ $1\ \mathrm{km}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Démarche : pression à l'entrée de la lance",
            "partie": "La relation de Bernoulli",
            "enonce": r"Le jet est maintenant horizontal. On cherche la pression $p_{\mathrm{A}}$ de l'eau dans le tuyau, à l'entrée de la lance, au point A situé à la même altitude que la sortie B. Remettre les étapes de la démarche dans l'ordre.",
            "etapes": [
                r"Vérifier les conditions : eau incompressible, régime permanent, frottements négligés",
                r"Choisir A et B sur une même ligne de courant, à la même altitude",
                r"Recenser : $v_{\mathrm{A}}$ et $v_{\mathrm{B}}$ par le débit, $p_{\mathrm{B}} = p_{\mathrm{atm}}$ à l'air libre",
                r"Écrire $p_{\mathrm{A}} + \tfrac{1}{2}\rho\,v_{\mathrm{A}}^2 = p_{\mathrm{B}} + \tfrac{1}{2}\rho\,v_{\mathrm{B}}^2$",
                r"Isoler $p_{\mathrm{A}} - p_{\mathrm{atm}} = \tfrac{1}{2}\rho\,(v_{\mathrm{B}}^2 - v_{\mathrm{A}}^2)$ et calculer",
            ],
            "explication": r"""1. **Conditions** : on s'assure d'abord que la relation de Bernoulli s'applique (liquide, régime permanent, frottements négligés dans la lance, qui est courte).
2. **Points** : A et B sur une même ligne de courant ; à la même altitude, les termes $\rho\,g\,z$ se simplifient.
3. **Recensement** : les vitesses viennent de la conservation du débit ($6{,}4$ et $39{,}8\ \mathrm{m\cdot s^{-1}}$) ; en B, le jet est à l'air libre.
4. **Relation**, puis **calcul** : $p_{\mathrm{A}} - p_{\mathrm{atm}} = \tfrac{1}{2}\rho\,(v_{\mathrm{B}}^2 - v_{\mathrm{A}}^2)$.

::: resultat
Conditions, choix des points, recensement des grandeurs, relation de Bernoulli, puis calcul.
:::

::: attention Erreur fréquente
Écrire la relation avant d'avoir vérifié qu'elle s'applique, ou oublier que la pression en B, à l'air libre, vaut $p_{\mathrm{atm}}$.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Pression à l'entrée de la lance",
            "partie": "La relation de Bernoulli",
            "enonce": r"Calculer la surpression $p_{\mathrm{A}} - p_{\mathrm{atm}}$ de l'eau à l'entrée de la lance, en $10^{5}\ \mathrm{Pa}$.",
            "nature": "nombre",
            "reponses": ["7.9"],
            "placeholder": "en 10⁵ Pa",
            "tolerance": 0.06,
            "acceptees": ["7,9", "7.91"],
            "refusees": ["8.1", "8.9", "7.7"],
            "explication": r"""1. **Bernoulli** entre A et B, à la même altitude : $p_{\mathrm{A}} - p_{\mathrm{B}} = \tfrac{1}{2}\rho\,(v_{\mathrm{B}}^2 - v_{\mathrm{A}}^2)$, avec $p_{\mathrm{B}} = p_{\mathrm{atm}}$.
2. **Calcul** : $p_{\mathrm{A}} - p_{\mathrm{atm}}$ vaut $\tfrac{1}{2} \times 1\,025 \times (39{,}8^2 - 6{,}37^2)$, soit $512{,}5 \times 1\,543 \approx 7{,}9 \times 10^{5}\ \mathrm{Pa}$.
3. **Sens physique** : la pompe doit fournir près de huit fois la pression atmosphérique en plus ; dans la lance, cette énergie de pression devient énergie cinétique (figure).

::: resultat
$p_{\mathrm{A}} - p_{\mathrm{atm}} \approx 7{,}9 \times 10^{5}\ \mathrm{Pa}$, soit $p_{\mathrm{A}} \approx 8{,}9 \times 10^{5}\ \mathrm{Pa}$.
:::

::: attention Erreur fréquente
Négliger $v_{\mathrm{A}}$ sans le justifier ($8{,}1 \times 10^{5}\ \mathrm{Pa}$), prendre $\rho = 1\,000$ au lieu de l'eau de mer ($7{,}7$), ou répondre par la pression absolue ($8{,}9$) quand on demande la surpression.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les limites du modèle",
            "partie": "La relation de Bernoulli",
            "enonce": r"En réalité, le jet vertical ne dépasse pas $55\ \mathrm{m}$ et la pompe doit fournir une surpression plus grande que celle calculée. Quelles explications sont correctes ?",
            "choix": [
                r"L'air freine le jet par frottement",
                r"Les frottements de l'eau sur la paroi du long tuyau dissipent de l'énergie (perte de charge)",
                r"La poussée d'Archimède de l'air empêche le jet de monter",
                r"Le débit diminue le long du tuyau parce que l'eau se comprime",
                r"Le jet se fragmente en gouttes, elles aussi freinées par l'air",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Frottements de l'air** : le jet et les gouttes qui s'en détachent sont freinés ; une partie de leur énergie cinétique est dissipée, le jet monte moins haut que $\dfrac{v_{\mathrm{B}}^2}{2\,g}$.
2. **Perte de charge** : dans un fluide réel, la viscosité dissipe de l'énergie le long du tuyau, $p + \tfrac{1}{2}\rho\,v^2 + \rho\,g\,z$ diminue ; la pompe doit fournir davantage de pression pour le compenser.
3. **Fausses pistes** : la poussée d'Archimède de l'air sur l'eau est environ $850$ fois plus faible que son poids ($1{,}2$ contre $1\,025\ \mathrm{kg\cdot m^{-3}}$), elle est négligeable ; l'eau est incompressible et le débit se conserve.

::: resultat
Les frottements de l'air sur le jet et sur les gouttes, et la perte de charge dans le tuyau, expliquent les écarts.
:::

::: attention Erreur fréquente
Remettre en cause la conservation du débit : elle reste vraie avec des frottements ; c'est la quantité $p + \tfrac{1}{2}\rho\,v^2 + \rho\,g\,z$ de la relation de Bernoulli qui ne se conserve plus.
:::""",
        },
    ],
}
