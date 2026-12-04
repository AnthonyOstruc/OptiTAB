# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Interactions fondamentales et champs » (physique-chimie Première, notion 488).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (charges et nombres d'électrons, forces de Coulomb et de
gravitation, champs d'un astre, d'une charge et d'un condensateur recalculés ; sens des forces déduit du signe des
charges ; lignes de champ calculées).
Parties = sections I à V du cours (cours_490.txt) ; 5 parties → quiz _P[0:2], _P[2:4], _P[3:5].
Situations différentes du cours et des exercices : règle frottée, feuille d'aluminium, électroscope, Mars et Phobos,
rover sur Mars, imprimante à jet d'encre ; épreuve : la sphère d'un générateur électrostatique.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_488", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 488,
    "titre": "Interactions fondamentales et champs",
    "parties": [
        "La charge électrique",
        "La loi de Coulomb",
        "L’interaction gravitationnelle",
        "La notion de champ",
        "Cartographier un champ",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : charges et loi de Coulomb
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une règle frottée",
        "partie": _P[0],
        "enonce": r"On frotte une règle en plastique avec un chiffon de laine : la règle se charge négativement. Que s'est-il passé ?",
        "choix": [
            "Des protons sont passés de la règle au chiffon",
            "Des électrons sont passés du chiffon à la règle",
            "Des électrons sont passés de la règle au chiffon",
            "Le frottement a créé des charges négatives sur la règle",
        ],
        "bonne": 1,
        "explication": r"""1. **Ce qui bouge** : les protons restent dans les noyaux ; seuls des électrons passent d'un corps à l'autre.
2. **Le sens** : la règle devient négative, elle a donc **gagné** des électrons, pris au chiffon.
3. **Le chiffon** : il a perdu autant d'électrons ; il porte une charge positive de même valeur absolue (figure).

::: resultat
Des **électrons** sont passés du chiffon à la règle.
:::

::: attention Erreur fréquente
Croire que le frottement crée des charges : il ne fait que les déplacer ; la charge totale de la règle et du chiffon reste nulle.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une feuille d'aluminium attirée",
        "partie": _P[0],
        "enonce": r"On approche une tige de verre frottée, chargée positivement, d'une petite feuille d'aluminium neutre suspendue à un fil isolant. La feuille ne peut pas être attirée, puisqu'elle n'est pas chargée.",
        "reponse": False,
        "explication": r"""1. **Influence** : l'aluminium est un conducteur ; ses électrons libres sont attirés vers la tige et s'accumulent sur le côté le plus proche.
2. **Répartition** : le côté proche devient négatif, le côté éloigné positif ; la feuille reste neutre au total.
3. **Bilan** : l'attraction sur le côté proche l'emporte sur la répulsion du côté éloigné, plus loin de la tige : la feuille est attirée (figure).

::: resultat
Faux : la feuille neutre est **attirée**, par électrisation par influence.
:::

::: attention Erreur fréquente
Penser qu'un corps neutre ne subit aucune force : un corps chargé déplace les charges du corps neutre, ce qui crée une attraction.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La boule d'un électroscope",
        "partie": _P[0],
        "enonce": r"La boule métallique d'un électroscope a perdu $5{,}0 \times 10^{9}$ électrons. Donnée : $e = 1{,}60 \times 10^{-19}$ C. Quelle est sa charge, en nC ?",
        "nature": "nombre",
        "reponses": ["0,80"],
        "acceptees": ["0,80", "0,8", "0,800"],
        "refusees": ["-0,80", "8", "0,08", "3,1", "800"],
        "tolerance": 0.005,
        "unite": "nC",
        "placeholder": "charge",
        "explication": r"""1. **Signe** : la boule a **perdu** des électrons ; elle a plus de protons que d'électrons : sa charge est positive.
2. **Valeur** : $q = N e = 5{,}0 \times 10^{9} \times 1{,}60 \times 10^{-19} = 8{,}0 \times 10^{-10}$ C.
3. **Conversion** : $1$ nC $= 10^{-9}$ C, donc $q = 0{,}80$ nC (figure).

::: resultat
$q = +0{,}80$ nC.
:::

::: attention Erreur fréquente
Donner une charge négative parce qu'il est question d'électrons : perdre des électrons, de charge $-e$, rend le corps **positif**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Faire varier la force de Coulomb",
        "partie": _P[1],
        "enonce": r"Deux charges ponctuelles exercent l'une sur l'autre des forces de valeur $F$. Associer chaque modification à la nouvelle valeur de la force.",
        "gauche": [
            "La distance est doublée",
            "Une des deux charges est triplée",
            "La distance est divisée par 3",
            "Les deux charges et la distance sont doublées",
        ],
        "droite": [r"$\dfrac{F}{4}$", r"$3F$", r"$9F$", r"$F$"],
        "explication": r"""1. **Loi de Coulomb** : $F = k\,\dfrac{|q_A q_B|}{d^2}$ : proportionnelle au produit des charges, inversement proportionnelle à $d^2$.
2. **Distance doublée** : $d^2$ est multiplié par $4$ : la force est divisée par $4$.
3. **Charge triplée** : le produit des charges est multiplié par $3$ : la force aussi.
4. **Distance divisée par $3$** : $d^2$ est divisé par $9$ : la force est multipliée par $9$.
5. **Tout doublé** : le produit des charges est multiplié par $4$, $d^2$ aussi : la force ne change pas (figure).

::: resultat
Distance doublée : $\dfrac{F}{4}$ ; charge triplée : $3F$ ; distance divisée par $3$ : $9F$ ; tout doublé : $F$.
:::

::: attention Erreur fréquente
Oublier le carré : doubler la distance divise la force par $4$, pas par $2$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux charges de signes contraires",
        "partie": _P[1],
        "enonce": r"Deux petites sphères $A$ et $B$, assimilées à des charges ponctuelles $q_A = +3{,}0$ nC et $q_B = -4{,}0$ nC, sont distantes de $d = 3{,}0$ cm (figure). Donnée : $k = 9{,}0 \times 10^{9}\ \mathrm{N\cdot m^2\cdot C^{-2}}$. Quelles affirmations sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            "Les deux sphères s'attirent",
            "B, dont la charge est la plus grande en valeur absolue, exerce sur A une force plus grande que celle que A exerce sur B",
            r"La valeur commune des forces est $F = 1{,}2 \times 10^{-4}$ N",
            r"La valeur commune des forces est $F = 1{,}2 \times 10^{-8}$ N",
            r"$\vec F_{A/B}$ est de sens opposé à $\vec u_{AB}$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Sens** : les charges sont de signes contraires : les sphères s'attirent : juste.
2. **Actions réciproques** : $\vec F_{B/A} = -\vec F_{A/B}$ : les deux forces ont toujours la même valeur : faux.
3. **Valeur** : $F = 9{,}0 \times 10^{9} \times \dfrac{3{,}0 \times 10^{-9} \times 4{,}0 \times 10^{-9}}{0{,}030^2} = 1{,}2 \times 10^{-4}$ N : juste ; $1{,}2 \times 10^{-8}$ N correspond à $d$ laissée en centimètres : faux.
4. **Forme vectorielle** : $q_A q_B < 0$ : $\vec F_{A/B} = k\,\dfrac{q_A q_B}{d^2}\,\vec u_{AB}$ est de sens opposé à $\vec u_{AB}$ ; $B$ est attirée vers $A$ : juste (figure).

::: resultat
Justes : attraction, $F = 1{,}2 \times 10^{-4}$ N, $\vec F_{A/B}$ de sens opposé à $\vec u_{AB}$.
:::

::: attention Erreur fréquente
Laisser $d$ en centimètres : avec $d = 3{,}0$ au lieu de $0{,}030$ m, on trouve une force $10\,000$ fois trop faible.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : gravitation et champ de gravitation
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le satellite attire la Terre",
        "partie": _P[2],
        "enonce": r"À $1\,000$ km d'altitude, la Terre attire un satellite d'observation avec une force de valeur $7{,}3 \times 10^{3}$ N. Le satellite exerce sur la Terre une force :",
        "choix": [
            "nulle, car sa masse est négligeable devant celle de la Terre",
            r"de valeur $7{,}3 \times 10^{3}$ N, dirigée vers le satellite",
            r"de valeur $7{,}3 \times 10^{3}$ N, dirigée vers le centre de la Terre",
            r"bien plus faible que $7{,}3 \times 10^{3}$ N",
        ],
        "bonne": 1,
        "explication": r"""1. **Interaction** : la gravitation est une interaction : chaque corps attire l'autre.
2. **Actions réciproques** : $\vec F_{S/T} = -\vec F_{T/S}$ : même valeur, même droite, sens opposés.
3. **Sens** : la force exercée par le satellite sur la Terre est dirigée vers le satellite ; elle s'applique au centre de la Terre (figure).

::: resultat
Une force de valeur $7{,}3 \times 10^{3}$ N, **dirigée vers le satellite**.
:::

::: attention Erreur fréquente
Croire que le corps le plus massif attire plus fort : les deux forces ont la même valeur ; c'est leur **effet** qui diffère, la Terre étant bien plus difficile à mettre en mouvement.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Mars et Phobos",
        "partie": _P[2],
        "enonce": r"Pour calculer la force de gravitation entre Mars et son satellite Phobos, on prend pour $d$ l'altitude de Phobos au-dessus de la surface de Mars.",
        "reponse": False,
        "explication": r"""1. **Loi** : $F = G\,\dfrac{m_A m_B}{d^2}$ vaut pour des corps à répartition sphérique de masse.
2. **Distance** : $d$ est la distance entre les **centres** des deux corps.
3. **Lien avec l'altitude** : $d = R_{\text{Mars}} + h$ ; l'altitude seule est bien plus petite que $d$ (figure).

::: resultat
Faux : $d$ est la distance **entre les centres** de Mars et de Phobos, soit $R + h$.
:::

::: attention Erreur fréquente
Utiliser l'altitude à la place de la distance au centre : la force calculée est alors bien trop grande.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La force entre Mars et Phobos",
        "partie": _P[2],
        "enonce": r"Données : masse de Mars, $M = 6{,}42 \times 10^{23}$ kg ; masse de Phobos, $m = 1{,}07 \times 10^{16}$ kg ; distance entre leurs centres, $d = 9{,}38 \times 10^{6}$ m ; $G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}$. Calculer la valeur de la force d'attraction gravitationnelle entre Mars et Phobos, en $10^{15}$ N.",
        "nature": "nombre",
        "reponses": ["5,2"],
        "acceptees": ["5,2", "5,21", "5,208"],
        "refusees": ["0,52", "52", "-5,2", "12,8"],
        "tolerance": 0.05,
        "unite": "× 10^15 N",
        "placeholder": "force",
        "explication": r"""1. **Formule** : $F = G\,\dfrac{M m}{d^2}$, avec $d$ en mètres, entre les centres.
2. **Produit des masses** : $M m = 6{,}42 \times 10^{23} \times 1{,}07 \times 10^{16} = 6{,}87 \times 10^{39}\ \mathrm{kg^2}$.
3. **Calcul** : $F = \dfrac{6{,}67 \times 10^{-11} \times 6{,}87 \times 10^{39}}{(9{,}38 \times 10^{6})^2} = 5{,}2 \times 10^{15}$ N (figure).

::: resultat
$F \approx 5{,}2 \times 10^{15}$ N.
:::

::: attention Erreur fréquente
Oublier d'élever $d$ au carré, ou prendre l'altitude de Phobos ($5{,}99 \times 10^{6}$ m) : on trouve $1{,}28 \times 10^{16}$ N, une force bien trop grande.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une sonde au-dessus de Mars",
        "partie": _P[3],
        "enonce": r"Une sonde tourne à l'altitude $h$ au-dessus de Mars. Remettre dans l'ordre les étapes du calcul de la force de gravitation qu'elle subit, selon la méthode du cours.",
        "etapes": [
            r"Calculer la distance au centre de Mars : $d = R + h$",
            r"Calculer la valeur du champ en ce point : $g = \dfrac{G M}{d^2}$",
            r"Multiplier par la masse de la sonde : $F = m g$",
            "Donner le sens : vers le centre de Mars",
        ],
        "explication": r"""1. **Distance** : le champ dépend de la distance au **centre** de l'astre, pas de l'altitude seule.
2. **Champ** : $g = \dfrac{G M}{d^2}$, en $\mathrm{N\cdot kg^{-1}}$.
3. **Force** : un corps de masse $m$ placé en ce point subit $\vec F = m\,\vec g$.
4. **Sens** : $\vec F$ a le sens de $\vec g$, dirigé vers le centre de Mars (figure).

::: resultat
Distance au centre, champ, force $F = m g$, sens vers le centre.
:::

::: attention Erreur fréquente
Calculer le champ avec l'altitude $h$ au lieu de $d = R + h$ : le champ obtenu est bien trop grand.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un rover sur Mars",
        "partie": _P[3],
        "enonce": r"Données : masse de Mars, $M = 6{,}42 \times 10^{23}$ kg ; rayon, $R = 3\,390$ km ; $G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}$. Un rover de masse $1\,025$ kg roule sur le sol martien. Quelles affirmations sont justes ?",
        "choix": [
            r"À la surface de Mars, le champ de gravitation vaut environ $3{,}7\ \mathrm{N\cdot kg^{-1}}$",
            r"Le rover y subit une force de gravitation d'environ $3{,}8 \times 10^{3}$ N",
            "Sur Mars, la masse du rover est plus petite que sur Terre",
            "Le champ de gravitation de Mars est dirigé vers l'extérieur de la planète",
            r"À $300$ km d'altitude, le champ vaut encore plus de $80\ \%$ de sa valeur au sol",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Champ au sol** : $g = \dfrac{G M}{R^2} = \dfrac{6{,}67 \times 10^{-11} \times 6{,}42 \times 10^{23}}{(3{,}39 \times 10^{6})^2} = 3{,}7\ \mathrm{N\cdot kg^{-1}}$ : juste.
2. **Force** : $F = m g = 1\,025 \times 3{,}73 = 3{,}8 \times 10^{3}$ N : juste.
3. **Masse** : elle mesure la quantité de matière et ne dépend pas du lieu ; seule la force change : faux.
4. **Sens** : le champ de gravitation est dirigé vers le **centre** de l'astre : faux.
5. **En altitude** : $d = 3\,690$ km ; $\dfrac{g}{g_0} = \left(\dfrac{3\,390}{3\,690}\right)^2 = 0{,}84$, soit $84\ \%$ : juste (figure).

::: resultat
Justes : $g \approx 3{,}7\ \mathrm{N\cdot kg^{-1}}$, $F \approx 3{,}8 \times 10^{3}$ N, $84\ \%$ du champ au sol à $300$ km.
:::

::: attention Erreur fréquente
Confondre masse et poids : sur Mars, le rover a la même masse, $1\,025$ kg, mais subit une force $2{,}6$ fois plus faible que sur Terre.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : champ électrostatique et cartes de champ
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un électron dans un champ",
        "partie": _P[3],
        "enonce": r"Un électron se trouve en un point où le champ électrostatique $\vec E$ est vertical et dirigé vers le haut. La force électrique qu'il subit est :",
        "choix": [
            "verticale, dirigée vers le haut",
            "verticale, dirigée vers le bas",
            "horizontale",
            "nulle, car l'électron est très léger",
        ],
        "bonne": 1,
        "explication": r"""1. **Relation** : $\vec F = q\,\vec E$, avec $q = -e$ pour un électron.
2. **Signe** : $q < 0$ : $\vec F$ a la direction de $\vec E$ mais le sens opposé.
3. **Conclusion** : la force est verticale, dirigée vers le bas ; sa valeur $F = e E$ ne dépend pas de la masse (figure).

::: resultat
La force est **verticale, dirigée vers le bas**.
:::

::: attention Erreur fréquente
Donner à la force le sens du champ dans tous les cas : c'est vrai pour une charge positive seulement.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des lignes qui se croisent ?",
        "partie": _P[4],
        "enonce": r"Entre deux charges, deux lignes de champ peuvent se croiser au point où les champs créés par chacune des charges se superposent.",
        "reponse": False,
        "explication": r"""1. **Superposition** : en un point $M$, les champs créés par les deux charges s'additionnent en **un seul** vecteur champ.
2. **Une seule direction** : en chaque point, le champ total n'a qu'une direction, donc une seule ligne de champ passe par $M$.
3. **Conclusion** : deux lignes de champ ne se coupent jamais (figure).

::: resultat
Faux : en chaque point, le champ n'a qu'une direction ; deux lignes de champ ne se croisent **jamais**.
:::

::: attention Erreur fréquente
Tracer une ligne pour chaque charge : une ligne de champ suit le champ **total**, somme des champs créés par toutes les charges.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une imprimante à jet d'encre",
        "partie": _P[3],
        "enonce": r"Dans une imprimante à jet d'encre, les gouttes chargées passent entre deux plaques parallèles distantes de $5{,}0$ mm, entre lesquelles la tension vaut $1\,500$ V. Calculer la valeur du champ électrostatique entre les plaques, en $\mathrm{V\cdot m^{-1}}$.",
        "nature": "nombre",
        "reponses": ["300000"],
        "acceptees": ["300000", "3*10^5", "3,0*10^5", "1500/0,005"],
        "refusees": ["300", "3000", "7,5", "-300000"],
        "tolerance": 1000,
        "unite": "V/m",
        "placeholder": "champ",
        "explication": r"""1. **Modèle** : deux plaques parallèles soumises à une tension forment un condensateur plan ; le champ y est uniforme.
2. **Conversion** : $d = 5{,}0$ mm $= 5{,}0 \times 10^{-3}$ m.
3. **Calcul** : $E = \dfrac{U}{d} = \dfrac{1\,500}{5{,}0 \times 10^{-3}} = 3{,}0 \times 10^{5}\ \mathrm{V\cdot m^{-1}}$ (figure).

::: resultat
$E = 3{,}0 \times 10^{5}\ \mathrm{V\cdot m^{-1}}$.
:::

::: attention Erreur fréquente
Laisser $d$ en millimètres : on trouve $300\ \mathrm{V\cdot m^{-1}}$, $1\,000$ fois trop peu.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Reconnaître une carte de champ",
        "partie": _P[4],
        "enonce": r"Associer chaque carte de lignes de champ au corps, ou aux corps, qui crée ce champ.",
        "gauche": [
            "Segments parallèles, également espacés, allant d'une plaque à l'autre",
            "Demi-droites issues d'un point, orientées vers l'extérieur",
            "Courbes partant d'une charge et aboutissant à l'autre",
            "Verticales parallèles, dirigées vers le sol, sur quelques kilomètres",
        ],
        "droite": [
            "un condensateur plan",
            "une charge ponctuelle positive",
            "deux charges de signes contraires",
            "la Terre, au voisinage du sol",
        ],
        "explication": r"""1. **Condensateur plan** : champ uniforme ; lignes parallèles et également espacées, de la plaque positive vers la plaque négative.
2. **Charge positive** : champ radial, qui s'éloigne de la charge.
3. **Deux charges opposées** : les lignes partent de la charge positive et aboutissent à la charge négative.
4. **Pesanteur** : près du sol, le champ est pratiquement uniforme, vertical et dirigé vers le bas (figure).

::: resultat
Lignes parallèles entre plaques : condensateur ; demi-droites sortantes : charge positive ; courbes d'une charge à l'autre : deux charges opposées ; verticales vers le sol : la Terre.
:::

::: attention Erreur fréquente
Croire que des lignes parallèles n'existent que pour un condensateur : près du sol, le champ de pesanteur est lui aussi uniforme.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La carte d'un condensateur",
        "partie": _P[4],
        "enonce": r"La figure représente les lignes de champ d'un condensateur plan : tension $U = 600$ V, distance entre les plaques $d = 3{,}0$ cm. Quelles affirmations sont justes ?",
        "figure": "c5_enonce",
        "choix": [
            r"Le champ a la même valeur en $M$ et en $N$",
            "Le champ est dirigé de la plaque négative vers la plaque positive",
            r"Entre les plaques, $E = 2{,}0 \times 10^{4}\ \mathrm{V\cdot m^{-1}}$",
            r"En $P$, près du bord des plaques, le champ a la même valeur qu'en $M$",
            r"Un électron placé en $M$ subit une force dirigée vers la plaque positive",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Champ uniforme** : entre les plaques, les lignes sont parallèles et également espacées : même valeur en $M$ et en $N$ : juste.
2. **Sens** : le champ va de la plaque **positive** vers la plaque négative : faux.
3. **Valeur** : $E = \dfrac{U}{d} = \dfrac{600}{0{,}030} = 2{,}0 \times 10^{4}\ \mathrm{V\cdot m^{-1}}$ : juste.
4. **Près du bord** : les lignes s'incurvent et s'écartent ; le champ n'y est plus uniforme, il est plus faible en $P$ : faux.
5. **Électron** : $q < 0$ : la force est de sens opposé au champ, vers la plaque positive : juste (figure).

::: resultat
Justes : même valeur en $M$ et $N$, $E = 2{,}0 \times 10^{4}\ \mathrm{V\cdot m^{-1}}$, force sur l'électron vers la plaque positive.
:::

::: attention Erreur fréquente
Appliquer $E = \dfrac{U}{d}$ près des bords : la formule ne vaut qu'entre les plaques, loin des bords, là où le champ est uniforme.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Charges et loi de Coulomb",
        "intro": "Une règle frottée, une feuille d'aluminium, un électroscope, la loi de Coulomb dans tous ses états.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Gravitation et champ de gravitation",
        "intro": "Un satellite qui attire la Terre, Mars et Phobos, une sonde et un rover sur Mars.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Champ électrostatique et cartes de champ",
        "intro": "Un électron dans un champ, des lignes qui ne se croisent pas, une imprimante, quatre cartes, un condensateur.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
