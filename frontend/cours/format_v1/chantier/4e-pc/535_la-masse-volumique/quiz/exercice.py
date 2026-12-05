# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « La masse volumique » (PC 4e, notion 535).

Consigne du 2026-12-02 : un vrai exercice (une situation, questions enchaînées), 25 min.
La cire d'abeille : Maëlys a acheté un bloc de 1 kg vendu comme « cire d'abeille pure » pour fabriquer des bougies.
Elle en coupe un morceau de 24,0 g ; volume par déplacement d'eau, morceau enfoncé avec une tige très fine :
60 mL → 85 mL, soit 25 cm³ ; 24,0 ÷ 25 = 0,96 g/cm³ (cire d'abeille ; la paraffine fait 0,90 g/cm³). Il reste 976 g ;
moules de 150 cm³ (144 g chacun) : 6 bougies entières. Bougie flottante : disque de 2,5 cm d'épaisseur, 2,4 cm sous
l'eau douce, 0,1 cm au-dessus. Tableau du contexte : cire d'abeille 0,96 ; paraffine 0,90 ; huile de lin 0,93 ;
eau douce 1,00 ; eau de mer 1,03 g/cm³.
Les cinq parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Même volume, masses différentes",
    "Les unités",
    "Mesurer une masse volumique",
    "Calculer une masse ou un volume",
    "Flotter ou couler",
]
_DEF, _UNITES, _MESURE, _CALCUL, _FLOTTER = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la cire d’abeille",
    "intro": "Une épreuve en 8 questions : grandeur caractéristique, unités, mesure par déplacement d’eau, identification, calcul de masse, flottaison.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Maëlys veut fabriquer des bougies. Elle a acheté un bloc de cire de $1$ kg, vendu comme « cire d’abeille pure ». Une cire moins chère, la paraffine, lui ressemble beaucoup : pour vérifier, elle en coupe un petit morceau, qu’elle étudie au laboratoire du collège avec une balance et une éprouvette graduée.

Le tableau donne les masses volumiques utiles (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Un petit morceau suffit",
            "partie": _DEF,
            "enonce": r"Maëlys mesure la masse volumique d’un petit morceau seulement, et non du bloc entier. Pourquoi est-ce suffisant ?",
            "choix": [
                r"La masse volumique ne dépend que de la matière, pas de la taille de l’échantillon.",
                r"Un petit morceau a la même masse que le bloc entier.",
                r"La masse volumique d’un petit morceau est plus grande que celle du bloc.",
                r"La masse volumique ne dépend que de la masse de l’objet.",
            ],
            "bonne": 0,
            "explication": r"""1. **La définition** : la masse volumique est la masse d’un volume donné de matière, $\rho = \dfrac{m}{V}$ (figure).
2. **Le morceau et le bloc** : un morceau $27$ fois plus petit en volume a aussi une masse $27$ fois plus petite ; le quotient $\dfrac{m}{V}$ ne change pas.
3. **La conclusion** : à température donnée, la masse volumique est la même pour tout échantillon de la même matière ; elle permet de reconnaître la cire.

::: resultat
La masse volumique ne dépend que de la matière : un petit morceau suffit.
:::

::: attention Erreur fréquente
Confondre masse et masse volumique : la masse dépend de la taille du morceau, la masse volumique non.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La cire en kg/m³",
            "partie": _UNITES,
            "enonce": r"Affirmation : « La masse volumique de la cire d’abeille donnée dans le tableau du contexte peut aussi s’écrire $960$ kg/m³. »",
            "reponse": True,
            "explication": r"""1. **La valeur du tableau** : cire d’abeille, $0{,}96$ g/cm³ (figure).
2. **L’équivalence** : $1$ g/cm³ $= 1\,000$ kg/m³ ; pour passer des g/cm³ aux kg/m³, on multiplie par $1\,000$.
3. **Le calcul** : $0{,}96 \times 1\,000 = 960$ kg/m³ ; l’affirmation est vraie.

::: resultat
Vrai : $0{,}96$ g/cm³ $= 960$ kg/m³.
:::

::: attention Erreur fréquente
Diviser par $1\,000$ au lieu de multiplier : un mètre cube contient un million de cm³, la valeur en kg/m³ est donc plus grande.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le volume du morceau",
            "partie": _MESURE,
            "enonce": r"Maëlys verse de l’eau dans une éprouvette graduée jusqu’à $60$ mL, puis y enfonce entièrement le morceau de cire avec une tige très fine : l’eau monte à $85$ mL (figure). Quel est le volume du morceau ? Donner la réponse en cm³.",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["25"],
            "acceptees": ["25", "25,0", "25.0"],
            "refusees": ["85", "145", "60"],
            "unite": "cm³",
            "placeholder": "volume en cm³",
            "explication": r"""1. **Le principe** : le morceau immergé chasse un volume d’eau égal au sien ; le niveau monte (figure).
2. **La différence** : $V = V_2 - V_1 = 85 - 60 = 25$ mL.
3. **L’unité** : $1$ mL $= 1$ cm³, donc $V = 25$ cm³ ; la tige est si fine que son volume est négligeable.

::: resultat
Le morceau de cire a un volume de $25$ cm³.
:::

::: attention Erreur fréquente
Prendre le volume final, $85$ mL, pour celui du morceau : il contient aussi les $60$ mL d’eau versés au départ.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Pourquoi une tige",
            "partie": _MESURE,
            "enonce": r"Pourquoi Maëlys doit-elle enfoncer le morceau de cire avec une tige fine pour mesurer son volume ?",
            "choix": [
                r"Seule, la cire flotterait : une petite partie du morceau resterait hors de l’eau et le volume mesuré serait trop petit.",
                r"Sans la tige, la cire se dissoudrait dans l’eau.",
                r"La tige rend la cire plus dense que l’eau.",
                r"La tige tasse l’eau pour que la lecture soit plus facile.",
            ],
            "bonne": 0,
            "explication": r"""1. **La comparaison** : la cire, qu’elle soit d’abeille ou de paraffine, est moins dense que l’eau ($1{,}00$ g/cm³) ; seule, elle flotterait (figure).
2. **La mesure** : une partie du morceau dépasserait alors de l’eau ; seule la partie immergée ferait monter le niveau, et le volume mesuré serait trop petit.
3. **La tige** : en enfonçant tout le morceau, on mesure tout son volume ; la tige est très fine pour ne presque rien ajouter.

::: resultat
Seule, la cire flotterait : la tige la maintient entièrement sous l’eau.
:::

::: attention Erreur fréquente
Croire que la tige change la masse volumique de la cire : elle ne fait que la maintenir sous l’eau.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Abeille ou paraffine",
            "partie": _CALCUL,
            "enonce": r"Le morceau de cire a une masse de $24{,}0$ g. Avec le volume trouvé et le tableau du contexte, que peut conclure Maëlys ?",
            "choix": [
                r"$\rho = 0{,}96$ g/cm³ : c’est bien de la cire d’abeille.",
                r"$\rho \approx 1{,}04$ g/cm³ : ce n’est pas de la cire.",
                r"$\rho \approx 0{,}28$ g/cm³ : ce n’est ni de la cire d’abeille ni de la paraffine.",
                r"$24$ g, c’est trop peu pour conclure : il faut peser le bloc entier.",
            ],
            "bonne": 0,
            "explication": r"""1. **Les données** : $m = 24{,}0$ g et $V = 25$ cm³ (figure).
2. **Le calcul** : $\rho = \dfrac{m}{V} = \dfrac{24{,}0}{25} = 0{,}96$ g/cm³.
3. **L’identification** : dans le tableau, $0{,}96$ g/cm³ est la valeur de la cire d’abeille ; la paraffine ferait $0{,}90$ g/cm³.

::: resultat
$\rho = 0{,}96$ g/cm³ : c’est bien de la cire d’abeille.
:::

::: attention Erreur fréquente
Calculer $\dfrac{V}{m} = \dfrac{25}{24} \approx 1{,}04$ : la masse volumique est la masse divisée par le volume, pas l’inverse.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Combien de bougies",
            "partie": _CALCUL,
            "enonce": r"Il reste $976$ g de cire. Chaque moule à bougie a un volume de $150$ cm³. Combien de bougies entières Maëlys peut-elle couler avec cette cire d’abeille ?",
            "nature": "nombre",
            "reponses": ["6"],
            "acceptees": ["6", "6,0"],
            "refusees": ["7", "6,78", "6,8"],
            "unite": "bougies",
            "placeholder": "nombre de bougies",
            "explication": r"""1. **La masse d’une bougie** : $m = \rho \times V = 0{,}96 \times 150 = 144$ g de cire par moule (figure).
2. **Le nombre de moules** : $976 \div 144 \approx 6{,}8$.
3. **Des bougies entières** : $6$ moules utilisent $6 \times 144 = 864$ g ; il en faudrait $7 \times 144 = 1\,008$ g pour $7$ bougies, c’est plus que $976$ g.

::: resultat
Maëlys peut couler $6$ bougies entières.
:::

::: attention Erreur fréquente
Arrondir $6{,}8$ à $7$ : la septième bougie ne pourrait pas être remplie, il manquerait $32$ g de cire.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La bougie dans différents liquides",
            "partie": _FLOTTER,
            "enonce": r"On pose une bougie en cire d’abeille (pleine) dans différents liquides du tableau du contexte. Cocher les affirmations vraies.",
            "choix": [
                r"Elle coule dans l’huile de lin, alors que cette huile flotte sur l’eau.",
                r"Sur l’eau de mer, elle est un peu moins enfoncée que sur l’eau douce.",
                r"Une bougie en paraffine flotterait sur l’eau douce.",
                r"Une bougie deux fois plus grosse coulerait dans l’eau douce.",
                r"Elle flotte sur l’eau douce parce que sa masse est petite.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **La règle** : un objet plein flotte si sa masse volumique est plus petite que celle du liquide ; il coule si elle est plus grande. Huile de lin : $0{,}96 > 0{,}93$, elle coule (vrai), même si l’huile, moins dense que l’eau, flotte sur l’eau (figure).
2. **L’enfoncement** : la partie immergée vaut $\dfrac{0{,}96}{1{,}00} = 96$ % dans l’eau douce et $\dfrac{0{,}96}{1{,}03} \approx 93$ % dans l’eau de mer : un peu moins enfoncée (vrai). Paraffine : $0{,}90 < 1{,}00$, elle flotterait (vrai).
3. **La taille et la masse** : une bougie plus grosse a la même masse volumique, $0{,}96$ g/cm³, elle flotte aussi (faux) ; ce n’est pas la masse qui décide, mais la comparaison des masses volumiques (faux).

::: resultat
Vraies : elle coule dans l’huile de lin ; moins enfoncée sur l’eau de mer ; la paraffine flotterait sur l’eau douce.
:::

::: attention Erreur fréquente
Penser que ce qui flotte sur l’eau flotte sur l’huile : il faut comparer la masse volumique de l’objet à celle de chaque liquide.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La bougie flottante",
            "partie": _FLOTTER,
            "enonce": r"Maëlys fabrique aussi une bougie flottante : un disque plein de cire d’abeille de $2{,}5$ cm d’épaisseur, posé à plat sur de l’eau douce. Quelle épaisseur de cire dépasse de l’eau ? Donner la réponse en cm.",
            "nature": "nombre",
            "reponses": ["0,1"],
            "acceptees": ["0,1", "0.1", "0,10"],
            "refusees": ["2,4", "2,6", "0,04"],
            "unite": "cm",
            "placeholder": "épaisseur en cm",
            "explication": r"""1. **La partie immergée** : pour un objet de section constante qui flotte, elle vaut $\dfrac{\rho_{\text{cire}}}{\rho_{\text{eau}}} = \dfrac{0{,}96}{1{,}00} = 0{,}96$ de son épaisseur (figure).
2. **Sous l’eau** : $0{,}96 \times 2{,}5 = 2{,}4$ cm.
3. **Hors de l’eau** : $2{,}5 - 2{,}4 = 0{,}1$ cm, soit $1$ mm : la bougie flotte presque à ras de l’eau.

::: resultat
Une épaisseur de $0{,}1$ cm (soit $1$ mm) dépasse de l’eau.
:::

::: attention Erreur fréquente
Répondre $2{,}4$ cm : c’est l’épaisseur sous l’eau ; la question porte sur la partie qui dépasse.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
