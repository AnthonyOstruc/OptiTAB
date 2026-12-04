# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Transformations physiques » (physique-chimie Seconde, notion 504).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La neige de culture : un enneigeur pulvérise 6,0 kg d'eau à 0 °C par seconde ; neige = solide ordonné ;
solidification (pas condensation) ; H2O(l) → H2O(s) ; exothermique, énergie cédée à l'air ; Q = 6,0 × 3,34e5 = 2,0 MJ
par seconde ; courbe de refroidissement d'une gouttelette (palier à 0 °C) ; 1,5e6 J par seconde → 4,5 kg ;
programme Python (masse et énergie pour 1, 2 et 8 h). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Les trois états de la matière",
    "Les changements d’état",
    "L’écriture symbolique d’un changement d’état",
    "Énergie et changements d’état",
    "L’énergie massique de changement d’état",
    "La courbe de chauffage",
    "Calculer des énergies avec Python",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la neige de culture",
    "intro": "Une épreuve en 8 questions : états de la matière, changement d'état, équation, énergie, courbe de refroidissement et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V, _VI, _VII],
    "contexte": r"""Quand la neige manque, les stations de ski utilisent des enneigeurs, appelés aussi canons à neige. Ils pulvérisent de fines gouttelettes d'eau dans l'air très froid : les gouttelettes gèlent avant de toucher le sol et forment de la neige de culture (figure). On suppose que l'eau pulvérisée est déjà à $0$ °C. Un enneigeur pulvérise $6{,}0$ kg d'eau par seconde.

Donnée : énergie massique de fusion de la glace $L_{\text{fus}} = 3{,}34 \times 10^{5}$ J/kg.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La neige à l'échelle des molécules",
            "partie": _I,
            "enonce": r"Comment les molécules d'eau sont-elles disposées dans les cristaux de neige ?",
            "choix": [
                "rapprochées et ordonnées",
                "rapprochées et désordonnées",
                "éloignées et désordonnées",
                "éloignées et ordonnées",
            ],
            "bonne": 0,
            "explication": r"""1. **L'état de la neige** : la neige est faite de cristaux de glace ; c'est de l'eau à l'état solide.
2. **Le modèle du solide** : à l'état solide, les entités sont rapprochées et rangées régulièrement ; elles vibrent sur place (figure).
3. **Conclure** : dans la neige, les molécules d'eau sont rapprochées et ordonnées ; ce sont les mêmes molécules que dans l'eau liquide.

::: resultat
Dans les cristaux de neige, les molécules d'eau sont rapprochées et ordonnées.
:::

::: attention Erreur fréquente
Croire que la neige, légère et aérée, est faite de molécules éloignées : l'air est entre les cristaux ; dans chaque cristal, les molécules sont serrées et rangées.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Nommer le changement d'état",
            "partie": _II,
            "enonce": r"Le passage des gouttelettes d'eau liquide à la neige est une condensation.",
            "reponse": False,
            "explication": r"""1. **État initial et état final** : les gouttelettes sont liquides ; la neige est solide.
2. **Nommer** : le passage de l'état liquide à l'état solide est une **solidification** (figure).
3. **Comparer** : la condensation est le passage direct de l'état gazeux à l'état solide, comme la vapeur d'eau des nuages qui forme la neige naturelle.

::: resultat
Faux : c'est une solidification (liquide → solide), pas une condensation.
:::

::: attention Erreur fréquente
Appeler « condensation » toute apparition d'eau ou de glace : en physique-chimie, la condensation désigne uniquement le passage gaz → solide.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'équation du changement d'état",
            "partie": _III,
            "enonce": r"Quelle équation traduit la formation de la neige de culture ?",
            "choix": [
                r"$\mathrm{H_2O(l) \rightarrow H_2O(s)}$",
                r"$\mathrm{H_2O(g) \rightarrow H_2O(s)}$",
                r"$\mathrm{H_2O(s) \rightarrow H_2O(l)}$",
                r"$\mathrm{H_2O(l) \rightarrow H_2O(g)}$",
            ],
            "bonne": 0,
            "explication": r"""1. **L'espèce** : de l'eau, de formule $\mathrm{H_2O}$, des deux côtés de la flèche : la transformation est physique.
2. **Les états** : à gauche l'état initial, liquide $(l)$ ; à droite l'état final, solide $(s)$ (figure).
3. **Écrire** : $\mathrm{H_2O(l) \rightarrow H_2O(s)}$.

::: resultat
$\mathrm{H_2O(l) \rightarrow H_2O(s)}$.
:::

::: attention Erreur fréquente
Inverser les deux membres : $\mathrm{H_2O(s) \rightarrow H_2O(l)}$ décrit la fusion de la neige au printemps, la transformation inverse.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Qui reçoit l'énergie ?",
            "partie": _IV,
            "enonce": r"En gelant, les gouttelettes cèdent de l'énergie à l'air froid qui les entoure.",
            "reponse": True,
            "explication": r"""1. **Le changement d'état** : solidification, liquide → solide.
2. **Les entités** : les molécules d'eau se rapprochent et s'ordonnent ; l'eau cède de l'énergie au milieu extérieur : la solidification est exothermique (figure).
3. **Conclure** : l'énergie cédée par les gouttelettes est reçue par l'air froid ; c'est pourquoi un enneigeur ne fonctionne que si l'air est assez froid pour l'absorber.

::: resultat
Vrai : la solidification est exothermique ; les gouttelettes cèdent de l'énergie à l'air.
:::

::: attention Erreur fréquente
Penser que l'eau doit recevoir du « froid » pour geler : le froid n'est pas une énergie ; l'eau gèle en **cédant** de l'énergie à un milieu plus froid.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Énergie cédée en une seconde",
            "partie": _V,
            "enonce": r"Calculer l'énergie cédée par les $6{,}0$ kg d'eau qui gèlent en une seconde. Donner le résultat en mégajoules ($1$ MJ $= 10^{6}$ J).",
            "nature": "nombre",
            "reponses": ["2,0"],
            "acceptees": ["2,0", "2", "2,004"],
            "refusees": ["2000", "0,056", "0,334", "20"],
            "tolerance": 0.05,
            "unite": "MJ",
            "placeholder": "énergie",
            "explication": r"""1. **La relation** : $Q = m \times L_{\text{fus}}$, avec $m$ en kg ; la solidification met en jeu la même énergie massique que la fusion.
2. **Calculer** : $Q = 6{,}0 \times 3{,}34 \times 10^{5} = 2{,}0 \times 10^{6}$ J (figure).
3. **Convertir** : $2{,}0 \times 10^{6}$ J $= 2{,}0$ MJ, cédés à l'air chaque seconde.

::: resultat
$Q = 2{,}0 \times 10^{6}$ J, soit $2{,}0$ MJ cédés à l'air chaque seconde.
:::

::: attention Erreur fréquente
Diviser $L_{\text{fus}}$ par la masse : on trouverait $5{,}6 \times 10^{4}$ J ; l'énergie est proportionnelle à la masse, on multiplie.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La courbe de refroidissement",
            "partie": _VI,
            "enonce": r"La figure montre l'évolution de la température d'une gouttelette, de sa sortie de l'enneigeur jusqu'au sol. Cocher les affirmations vraies.",
            "figure": "x6_enonce",
            "choix": [
                "Le palier à $0$ °C correspond à la solidification de l'eau.",
                "Pendant le palier, l'eau ne cède pas d'énergie, puisque sa température ne varie pas.",
                "Pendant le palier, de l'eau liquide et de la glace coexistent dans la gouttelette.",
                "Avec de l'eau salée, on observerait un palier encore plus net.",
                "Après le palier, la glace continue de céder de l'énergie à l'air et sa température baisse.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Le palier** : l'eau est un corps pur ; elle gèle à température constante, $0$ °C (vrai). Pendant le palier, la gouttelette contient à la fois de l'eau liquide et de la glace (vrai) (figure).
2. **L'énergie pendant le palier** : l'eau cède de l'énergie à l'air pendant toute la solidification ; cette énergie ne fait pas baisser la température, elle sert au changement d'état (faux).
3. **Après le palier** : la glace, plus chaude que l'air, continue de lui céder de l'énergie et se refroidit (vrai). L'eau salée, un mélange, n'a pas de palier net (faux).

::: resultat
Vraies : le palier à $0$ °C est la solidification ; eau liquide et glace y coexistent ; ensuite, la glace se refroidit en cédant de l'énergie.
:::

::: attention Erreur fréquente
Croire qu'aucune énergie n'est échangée pendant un palier : la température est constante, mais l'énergie échangée sert à changer l'état de l'eau.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Quand l'air se radoucit",
            "partie": _V,
            "enonce": r"La météo se radoucit : l'air ne peut plus prélever que $1{,}5 \times 10^{6}$ J par seconde aux gouttelettes. Quelle masse d'eau peut-il encore faire geler en une seconde, en kilogrammes ?",
            "nature": "nombre",
            "reponses": ["4,5"],
            "acceptees": ["4,5", "4,49"],
            "refusees": ["0,22", "4491", "6,0", "2,0"],
            "tolerance": 0.05,
            "unite": "kg",
            "placeholder": "masse",
            "explication": r"""1. **Isoler la masse** : de $Q = m \times L_{\text{fus}}$, on tire $m = \dfrac{Q}{L_{\text{fus}}}$.
2. **Calculer** : $m = \dfrac{1{,}5 \times 10^{6}}{3{,}34 \times 10^{5}} = 4{,}5$ kg (figure).
3. **Interpréter** : $4{,}5$ kg $< 6{,}0$ kg : l'air ne peut plus geler toute l'eau pulvérisée ; il faut réduire le débit, sinon de l'eau liquide retombe sur la piste.

::: resultat
L'air peut encore faire geler $m = 4{,}5$ kg d'eau par seconde.
:::

::: attention Erreur fréquente
Calculer $\dfrac{L_{\text{fus}}}{Q}$ : on trouverait $0{,}22$, sans signification ; c'est l'énergie que l'on divise par l'énergie massique.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une nuit d'enneigement en Python",
            "partie": _VII,
            "enonce": r"""On calcule la neige produite et l'énergie cédée à l'air pour plusieurs durées de fonctionnement.

```python
L_fus = 3.34e5
debit = 6.0
for h in [1, 2, 8]:
    m = debit * 3600 * h
    MJ = round(m * L_fus / 1e6)
    print(h, m / 1000, MJ)
```

Cocher les affirmations vraies.""",
            "choix": [
                "La variable `m` est la masse d'eau gelée en `h` heures, en kilogrammes.",
                "Pour `h = 1`, le programme affiche `1 21.6 7214` : $21{,}6$ tonnes de neige et $7\\,214$ MJ cédés à l'air.",
                "La variable `MJ` est l'énergie reçue par l'eau pendant qu'elle gèle.",
                "Remplacer `1e6` par `1e3` donnerait l'énergie en mégajoules.",
                "Le programme affiche trois lignes.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **La masse** : `debit * 3600 * h` multiplie $6{,}0$ kg par seconde par le nombre de secondes ; `m` est en kilogrammes (vrai), et `m / 1000` en tonnes.
2. **Les affichages** : trois durées, trois lignes (vrai) : `1 21.6 7214`, `2 43.2 14429` et `8 172.8 57715` (vrai) (figure).
3. **L'énergie** : `m * L_fus` est en joules ; divisée par `1e6`, elle est en mégajoules ; par `1e3`, elle serait en kilojoules (faux). C'est une énergie **cédée** par l'eau qui gèle, pas reçue (faux).

::: resultat
Vraies : `m` est la masse gelée en kilogrammes ; pour `h = 1`, la ligne `1 21.6 7214` ; trois lignes affichées.
:::

::: attention Erreur fréquente
Oublier les $3\,600$ secondes d'une heure : le débit est donné par seconde ; sans ce facteur, la masse serait $3\,600$ fois trop petite.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
