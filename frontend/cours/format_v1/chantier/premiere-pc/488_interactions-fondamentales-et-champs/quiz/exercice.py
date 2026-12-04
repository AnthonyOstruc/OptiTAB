# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Interactions fondamentales et champs » (notion 488).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
La sphère d'un générateur électrostatique (Q = +6,0 µC, rayon 20 cm, masse 1,5 kg) et une petite boule chargée
(q = +2,0 nC, m = 0,40 g) placée à 60 cm de son centre. Vérifications : verif_quiz.py.
"""

_CH = "La charge électrique"
_CO = "La loi de Coulomb"
_GR = "L’interaction gravitationnelle"
_CP = "La notion de champ"
_CA = "Cartographier un champ"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la sphère du générateur électrostatique",
    "intro": "Une épreuve en 8 questions : électrisation, nombre d'électrons, loi de Coulomb, poids et gravitation, champ, force sur un électron, carte de champ, distance.",
    "duree": 30,
    "parties": [_CH, _CO, _GR, _CP, _CA],
    "contexte": r"""Dans un musée des sciences, un générateur électrostatique charge une sphère métallique creuse, posée sur une colonne isolante. La sphère, de rayon $R = 20$ cm et de masse $M_s = 1{,}5$ kg, porte la charge $Q = +6{,}0\ \mathrm{\mu C}$. Une petite boule légère recouverte d'aluminium, de masse $m = 0{,}40$ g et de charge $q = +2{,}0$ nC, est maintenue à la distance $d = 60$ cm du centre de la sphère (figure).

À l'extérieur, la sphère se comporte comme une charge ponctuelle placée en son centre.

Données : $e = 1{,}60 \times 10^{-19}$ C ; $k = 9{,}0 \times 10^{9}\ \mathrm{N\cdot m^2\cdot C^{-2}}$ ; $G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}$ ; $g_0 = 9{,}8\ \mathrm{N\cdot kg^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une sphère chargée positivement",
            "partie": _CH,
            "enonce": r"La sphère, d'abord neutre, porte maintenant une charge positive. Le générateur :",
            "choix": [
                "lui a apporté des protons",
                "lui a apporté des électrons",
                "lui a retiré des électrons",
                "a créé des charges positives à sa surface",
            ],
            "bonne": 2,
            "explication": r"""1. **Ce qui bouge** : les protons restent dans les noyaux ; seuls des électrons se déplacent.
2. **Signe** : une charge positive signifie moins d'électrons que de protons.
3. **Conclusion** : le générateur a **retiré** des électrons à la sphère (figure).

::: resultat
Le générateur a retiré des électrons à la sphère.
:::

::: attention Erreur fréquente
Imaginer que des charges positives arrivent sur la sphère : un corps devient positif en **perdant** des électrons.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le nombre d'électrons retirés",
            "partie": _CH,
            "enonce": r"Combien d'électrons ont été retirés à la sphère ? Donner le résultat en $10^{13}$ électrons.",
            "nature": "nombre",
            "reponses": ["3,75"],
            "acceptees": ["3,75", "3,8", "6/1,6"],
            "refusees": ["9,6", "0,27", "37,5", "-3,75"],
            "tolerance": 0.05,
            "unite": "× 10^13",
            "placeholder": "nombre",
            "explication": r"""1. **Relation** : $N = \dfrac{|Q|}{e}$.
2. **Conversion** : $Q = 6{,}0\ \mathrm{\mu C} = 6{,}0 \times 10^{-6}$ C.
3. **Calcul** : $N = \dfrac{6{,}0 \times 10^{-6}}{1{,}60 \times 10^{-19}} = 3{,}75 \times 10^{13}$ électrons (figure).

::: resultat
$N \approx 3{,}8 \times 10^{13}$ électrons retirés.
:::

::: attention Erreur fréquente
Oublier de convertir les microcoulombs : $1\ \mathrm{\mu C} = 10^{-6}$ C.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La force exercée sur la boule",
            "partie": _CO,
            "enonce": r"Calculer la valeur de la force électrique exercée par la sphère sur la boule, en $10^{-4}$ N.",
            "nature": "nombre",
            "reponses": ["3,0"],
            "acceptees": ["3,0", "3", "3,00"],
            "refusees": ["1,8", "0,0003", "6,75", "-3,0"],
            "tolerance": 0.05,
            "unite": "× 10^-4 N",
            "placeholder": "force",
            "explication": r"""1. **Loi de Coulomb** : $F = k\,\dfrac{|Q q|}{d^2}$, avec $d$ mesurée depuis le **centre** de la sphère.
2. **Conversions** : $Q = 6{,}0 \times 10^{-6}$ C, $q = 2{,}0 \times 10^{-9}$ C, $d = 0{,}60$ m.
3. **Calcul** : $F = 9{,}0 \times 10^{9} \times \dfrac{6{,}0 \times 10^{-6} \times 2{,}0 \times 10^{-9}}{0{,}60^2} = 3{,}0 \times 10^{-4}$ N.
4. **Sens** : charges de même signe : la boule est repoussée par la sphère (figure).

::: resultat
$F = 3{,}0 \times 10^{-4}$ N, force de répulsion.
:::

::: attention Erreur fréquente
Mesurer la distance depuis la surface de la sphère ($0{,}40$ m) : on trouve $6{,}75 \times 10^{-4}$ N ; la loi s'applique avec la distance au centre.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Poids, gravitation et force électrique",
            "partie": _GR,
            "enonce": r"On compare les forces qui s'exercent sur la boule. Quelles affirmations sont justes ?",
            "choix": [
                r"Le poids de la boule vaut environ $3{,}9 \times 10^{-3}$ N",
                "La force électrique exercée par la sphère est plus grande que le poids de la boule",
                r"La force de gravitation exercée par la sphère sur la boule vaut environ $1 \times 10^{-13}$ N",
                "Comme la gravitation, la force électrique entre la sphère et la boule est attractive",
                "Entre la sphère et la boule, la force de gravitation est négligeable devant la force électrique",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Poids** : c'est la force de gravitation exercée par la Terre : $P = m g_0 = 0{,}40 \times 10^{-3} \times 9{,}8 = 3{,}9 \times 10^{-3}$ N : juste.
2. **Comparaison** : $F_e = 3{,}0 \times 10^{-4}$ N est environ $13$ fois plus faible que le poids : faux.
3. **Gravitation entre la sphère et la boule** : $F_g = G\,\dfrac{M_s m}{d^2} = 6{,}67 \times 10^{-11} \times \dfrac{1{,}5 \times 4{,}0 \times 10^{-4}}{0{,}60^2} = 1{,}1 \times 10^{-13}$ N : juste.
4. **Sens** : charges de même signe : la force électrique est **répulsive** : faux.
5. **Rapport** : $\dfrac{F_e}{F_g} \approx 3 \times 10^{9}$ : la gravitation entre les deux objets est négligeable : juste (figure).

::: resultat
Justes : $P \approx 3{,}9 \times 10^{-3}$ N ; $F_g \approx 1 \times 10^{-13}$ N ; $F_g$ négligeable devant $F_e$.
:::

::: attention Erreur fréquente
Confondre le poids, attraction exercée par la Terre entière, avec la gravitation entre la sphère et la boule, minuscule car leurs masses sont petites.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le champ à l'endroit de la boule",
            "partie": _CP,
            "enonce": r"Calculer la valeur du champ électrostatique créé par la sphère à l'endroit où se trouve la boule, en $10^{5}\ \mathrm{V\cdot m^{-1}}$.",
            "nature": "nombre",
            "reponses": ["1,5"],
            "acceptees": ["1,5", "1,50", "3/2"],
            "refusees": ["0,9", "0,15", "13,5", "-1,5"],
            "tolerance": 0.02,
            "unite": "× 10^5 V/m",
            "placeholder": "champ",
            "explication": r"""1. **Formule** : charge ponctuelle au centre : $E = k\,\dfrac{|Q|}{d^2}$.
2. **Calcul** : $E = 9{,}0 \times 10^{9} \times \dfrac{6{,}0 \times 10^{-6}}{0{,}60^2} = 1{,}5 \times 10^{5}\ \mathrm{V\cdot m^{-1}}$.
3. **Contrôle** : $F = q E = 2{,}0 \times 10^{-9} \times 1{,}5 \times 10^{5} = 3{,}0 \times 10^{-4}$ N, comme à la question 3 (figure).

::: resultat
$E = 1{,}5 \times 10^{5}\ \mathrm{V\cdot m^{-1}}$, dirigé en s'éloignant de la sphère.
:::

::: attention Erreur fréquente
Mettre la charge $q$ de la boule dans le calcul du champ : le champ est créé par la sphère ; il ne dépend que de $Q$ et de $d$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un électron près de la sphère",
            "partie": _CP,
            "enonce": r"On retire la boule. Un électron arraché à l'air se trouve à l'endroit où elle était. La force électrique qu'il subit est dirigée :",
            "choix": [
                "dans le sens du champ, en s'éloignant de la sphère",
                "vers le centre de la sphère, en sens opposé au champ",
                "perpendiculairement à la droite qui le joint au centre de la sphère",
                "vers le sol, comme son poids",
            ],
            "bonne": 1,
            "explication": r"""1. **Champ** : la sphère est positive : en ce point, $\vec E$ s'éloigne de son centre.
2. **Force** : $\vec F = -e\,\vec E$ : même direction que le champ, sens opposé.
3. **Valeur** : $F = e E = 1{,}60 \times 10^{-19} \times 1{,}5 \times 10^{5} = 2{,}4 \times 10^{-14}$ N ; l'électron est attiré vers la sphère (figure).

::: resultat
La force est dirigée **vers le centre de la sphère**, en sens opposé au champ.
:::

::: attention Erreur fréquente
Donner à la force le sens du champ : pour une charge négative, $\vec F = q\vec E$ est de sens opposé à $\vec E$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "La carte du champ autour de la sphère",
            "partie": _CA,
            "enonce": r"La figure représente des lignes du champ créé par la sphère. D'après cette carte, le champ est plus intense en $B$ qu'en $A$.",
            "figure": "x7_enonce",
            "reponse": False,
            "explication": r"""1. **Lecture** : les lignes sont des demi-droites issues du centre ; elles s'écartent quand on s'éloigne de la sphère.
2. **Règle** : le champ est intense là où les lignes sont resserrées : plus intense en $A$, près de la sphère.
3. **Calcul** : $E$ varie comme $\dfrac{1}{d^2}$ ; $B$ est deux fois plus loin du centre que $A$, le champ y est $4$ fois plus faible (figure).

::: resultat
Faux : le champ est plus intense en $A$, où les lignes sont plus resserrées.
:::

::: attention Erreur fréquente
Croire que le champ est le même partout le long d'une ligne : la valeur du champ se lit à l'écartement des lignes, pas à leur présence.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une force quatre fois plus faible",
            "partie": _CO,
            "enonce": r"À quelle distance du centre de la sphère faut-il placer la boule pour que la force électrique soit $4$ fois plus faible qu'à $60$ cm ?",
            "choix": [r"$30$ cm", r"$2{,}40$ m", r"$80$ cm", r"$1{,}20$ m"],
            "bonne": 3,
            "explication": r"""1. **Loi** : $F$ est inversement proportionnelle à $d^2$.
2. **Raisonnement** : pour diviser $F$ par $4 = 2^2$, il faut multiplier $d$ par $2$.
3. **Résultat** : $d' = 2 \times 0{,}60 = 1{,}20$ m ; on vérifie : $F' = 9{,}0 \times 10^{9} \times \dfrac{1{,}2 \times 10^{-14}}{1{,}20^2} = 7{,}5 \times 10^{-5}$ N $= \dfrac{3{,}0 \times 10^{-4}}{4}$ (figure).

::: resultat
Il faut placer la boule à $d' = 1{,}20$ m du centre.
:::

::: attention Erreur fréquente
Multiplier la distance par $4$ : la force serait alors divisée par $16$, à cause du carré.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
