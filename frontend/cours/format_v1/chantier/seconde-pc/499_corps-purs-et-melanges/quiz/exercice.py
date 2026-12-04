# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Corps purs et mélanges » (physique-chimie Seconde, notion 499).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Un sirop de menthe vert : mélange homogène ; test au sulfate de cuivre anhydre (présence d'eau, pas pureté) ;
15,0 mL pèsent 19,8 g → ρ = 1,32 g/mL ; chromatographie (D = 7,5 cm ; E102 à 1,8 cm, E131 à 4,5 cm → Rf = 0,60) ;
bouteille de 70 cL à 62 % de sucre en masse → 924 g de sirop, 573 g de sucre ; boisson 40 mL de sirop + 280 mL
d'eau → 32,7 g de sucre dans 332,8 g, soit 9,8 % ; programme Python de la composition de la boisson.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Espèces chimiques, corps purs et mélanges",
    "Identifier une espèce chimique",
    "Composition d’un mélange",
    "Calculer une composition avec Python",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le sirop de menthe",
    "intro": "Une épreuve en 8 questions : nature du sirop, test de l'eau, masse volumique, chromatographie, pourcentages en masse et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV],
    "contexte": r"""Une élève étudie un sirop de menthe vert et limpide. L'étiquette indique : « sucre ($62\ \%$ en masse), eau, arôme naturel de menthe, colorants : E102 (jaune) et E131 (bleu) ». La bouteille contient $70$ cL de sirop.

Elle réalise une chromatographie sur couche mince : dépôt S de sirop, dépôts des colorants purs E102 et E131 (figure). L'éluant a parcouru $D = 7{,}5$ cm depuis la ligne de dépôt.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Corps pur ou mélange",
            "partie": _I,
            "enonce": r"Le sirop de menthe est :",
            "choix": ["un mélange homogène", "un corps pur", "un mélange hétérogène", "une espèce chimique"],
            "bonne": 0,
            "explication": r"""1. **Combien d'espèces ?** L'étiquette en cite plusieurs : eau, sucre, arôme, deux colorants. Ce n'est donc ni une espèce chimique ni un corps pur.
2. **Homogène ou hétérogène ?** Le sirop est limpide : on n'y distingue pas ses constituants à l'œil nu (figure).
3. **Conclure** : c'est un mélange homogène.

::: resultat
Le sirop de menthe est un mélange homogène.
:::

::: attention Erreur fréquente
Conclure « corps pur » parce que le liquide est limpide et d'une seule couleur : un mélange homogène ressemble à un corps pur ; seule la composition (ou une mesure) permet de trancher.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Ce que prouve un test",
            "partie": _II,
            "enonce": r"Une goutte de sirop fait bleuir le sulfate de cuivre anhydre. On peut en conclure que le sirop est de l'eau pure.",
            "reponse": False,
            "explication": r"""1. **Ce que montre le test** : le sulfate de cuivre anhydre, blanc, devient bleu au contact de l'eau ; le sirop **contient** donc de l'eau (figure).
2. **Ce qu'il ne montre pas** : un test positif indique la présence d'une espèce, pas qu'elle est seule.
3. **Conclure** : le sirop contient aussi du sucre et des colorants ; ce n'est pas de l'eau pure.

::: resultat
Faux : le test prouve la présence d'eau, pas que le sirop est de l'eau pure.
:::

::: attention Erreur fréquente
Confondre « contient de l'eau » et « est de l'eau » : pour juger de la pureté, il faut une mesure (température d'ébullition, masse volumique, chromatographie).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Masse volumique",
            "partie": _II,
            "enonce": r"L'élève mesure $15{,}0$ mL de sirop à l'éprouvette graduée ; leur masse vaut $19{,}8$ g (balance tarée). Calculer la masse volumique du sirop, en g/mL.",
            "nature": "nombre",
            "reponses": ["1,32"],
            "acceptees": ["1,32", "1,320", "19,8/15"],
            "refusees": ["0,758", "0,76", "297", "1", "4,8"],
            "tolerance": 0.005,
            "unite": "g/mL",
            "placeholder": "masse volumique",
            "explication": r"""1. **La relation** : $\rho = \dfrac{m}{V}$, avec la masse en grammes et le volume en millilitres pour obtenir des g/mL.
2. **Le calcul** : $\rho = \dfrac{19{,}8}{15{,}0} = 1{,}32$ g/mL (figure).
3. **Contrôle** : le sirop est plus dense que l'eau ($1{,}00$ g/mL), ce qui est logique pour un liquide très sucré.

::: resultat
$\rho = 1{,}32$ g/mL.
:::

::: attention Erreur fréquente
Diviser le volume par la masse ($\frac{15{,}0}{19{,}8} \approx 0{,}758$) : la masse volumique est une **masse** divisée par un **volume**, comme son nom l'indique.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Rapport frontal",
            "partie": _II,
            "enonce": r"Sur le chromatogramme, la tache du colorant E131 se trouve à $d = 4{,}5$ cm de la ligne de dépôt. Que vaut son rapport frontal $R_f$ ?",
            "choix": [r"$R_f = 0{,}60$", r"$R_f = 1{,}7$", r"$R_f = 0{,}45$", r"$R_f = 3{,}0$"],
            "bonne": 0,
            "explication": r"""1. **La définition** : $R_f = \dfrac{d}{D}$, où $d$ est la distance parcourue par la tache et $D$ celle parcourue par l'éluant, toutes deux mesurées **depuis la ligne de dépôt**.
2. **Le calcul** : $R_f = \dfrac{4{,}5}{7{,}5} = 0{,}60$ (figure).
3. **Contrôle** : une tache est toujours sous le front de l'éluant, donc $R_f$ est compris entre $0$ et $1$.

::: resultat
$R_f = 0{,}60$.
:::

::: attention Erreur fréquente
Calculer $\frac{D}{d} = \frac{7{,}5}{4{,}5} \approx 1{,}7$ : un rapport frontal supérieur à $1$ voudrait dire que la tache est montée plus haut que l'éluant, ce qui est impossible.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Observations et conclusions",
            "partie": _II,
            "enonce": r"Associer chaque observation de l'élève à la conclusion qu'elle permet.",
            "gauche": [
                "Le sulfate de cuivre anhydre bleuit.",
                "Le dépôt S donne deux taches.",
                "Les taches de S sont aux hauteurs de celles de E102 et de E131.",
                "Le sirop bout sans palier de température.",
            ],
            "droite": [
                "Le sirop contient de l'eau.",
                "Le sirop contient au moins deux espèces colorées.",
                "Les colorants du sirop sont E102 et E131.",
                "Le sirop est un mélange.",
            ],
            "explication": r"""1. **Les tests et les taches** : le sulfate de cuivre anhydre détecte l'eau ; chaque tache d'un chromatogramme correspond à une espèce, donc deux taches signalent au moins deux espèces (colorées ici).
2. **La comparaison** : deux taches à la même hauteur sur la même plaque correspondent à la même espèce ; les taches de S sont celles de E102 et de E131 (figure).
3. **Le palier** : un corps pur change d'état à température constante ; une ébullition sans palier signale un mélange.

::: resultat
Eau ← sulfate de cuivre ; deux taches ← au moins deux espèces colorées ; hauteurs ← E102 et E131 ; pas de palier ← mélange.
:::

::: attention Erreur fréquente
Conclure qu'il n'y a que deux espèces dans le sirop parce qu'il y a deux taches : la plaque ne montre que les espèces colorées (ou révélées) ; le sucre et l'eau n'y apparaissent pas.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Masse de sucre dans la bouteille",
            "partie": _III,
            "enonce": r"Calculer la masse de sucre contenue dans la bouteille de $70$ cL de sirop, en grammes (arrondie à l'unité).",
            "nature": "nombre",
            "reponses": ["573"],
            "acceptees": ["573", "572,9", "700*1,32*0,62"],
            "refusees": ["434", "1490", "924", "62", "43,4"],
            "tolerance": 1,
            "unite": "g",
            "placeholder": "masse de sucre",
            "explication": r"""1. **La masse du sirop** : $V = 70$ cL $= 700$ mL, donc $m_{\text{sirop}} = \rho \times V = 1{,}32 \times 700 = 924$ g.
2. **La masse de sucre** : le pourcentage en masse s'applique à la masse du sirop, $m_{\text{sucre}} = 924 \times \dfrac{62}{100} \approx 573$ g (figure).
3. **Contrôle** : $573$ g sur $924$ g, c'est bien un peu plus de la moitié de la masse du sirop.

::: resultat
$m_{\text{sucre}} \approx 573$ g.
:::

::: attention Erreur fréquente
Appliquer les $62\ \%$ au volume ($700 \times 0{,}62 = 434$) : un pourcentage **en masse** se calcule sur une masse ; il faut d'abord passer du volume à la masse avec $\rho$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Pourcentage en masse dans la boisson",
            "partie": _III,
            "enonce": r"L'élève prépare une boisson avec $40$ mL de sirop et $280$ mL d'eau ($1{,}00$ g/mL). Quel est le pourcentage en masse de sucre dans la boisson ?",
            "choix": [r"environ $9{,}8\ \%$", r"environ $7{,}8\ \%$", r"$62\ \%$", r"environ $11{,}7\ \%$"],
            "bonne": 0,
            "explication": r"""1. **Le sucre apporté** : $40$ mL de sirop ont une masse de $1{,}32 \times 40 = 52{,}8$ g, dont $52{,}8 \times 0{,}62 \approx 32{,}7$ g de sucre.
2. **La masse de la boisson** : $52{,}8 + 280 = 332{,}8$ g (l'eau ajoutée pèse $280$ g).
3. **Le pourcentage** : $w = \dfrac{32{,}7}{332{,}8} \times 100 \approx 9{,}8\ \%$ (figure).

::: resultat
La boisson contient environ $9{,}8\ \%$ de sucre en masse.
:::

::: attention Erreur fréquente
Diviser la masse de sucre par la seule masse d'eau ajoutée ($\frac{32{,}7}{280} \approx 11{,}7\ \%$) : le pourcentage se calcule sur la masse de **tout** le mélange, sirop compris.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan avec Python",
            "partie": _IV,
            "enonce": r"""L'élève vérifie la composition de la boisson avec ce programme.

```python
masses = {"eau": 280.0,
          "sucre": 32.7,
          "autres": 20.1}
total = sum(masses.values())
for nom in masses:
    w = masses[nom] / total * 100
    print(nom, round(w, 1))
```

Cocher les affirmations vraies.""",
            "choix": [
                r"La variable `total` vaut $332{,}8$ : c'est la masse de la boisson, en grammes.",
                r"Le programme affiche `sucre 9.8`.",
                r"Le programme affiche `eau 100.0`.",
                r"La boisson est un corps pur.",
                r"Le pourcentage en masse de sucre est plus faible dans la boisson que dans le sirop.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Le total** : `sum(masses.values())` additionne $280{,}0 + 32{,}7 + 20{,}1 = 332{,}8$ : la masse de la boisson (vrai). Les $20{,}1$ g « autres » sont l'eau et les arômes apportés par le sirop.
2. **Les affichages** : pour le sucre, $\frac{32{,}7}{332{,}8} \times 100 \approx 9{,}8$, d'où `sucre 9.8` (vrai) ; pour l'eau ajoutée, $\frac{280{,}0}{332{,}8} \times 100 \approx 84{,}1$, et non $100$ (faux) (figure).
3. **Le bilan** : la boisson contient plusieurs espèces, c'est un mélange (faux) ; elle est moins sucrée que le sirop, $9{,}8\ \%$ contre $62\ \%$ (vrai).

::: resultat
Vraies : `total` vaut $332{,}8$, la masse de la boisson en grammes ; le programme affiche `sucre 9.8` ; le pourcentage en masse de sucre est plus faible dans la boisson que dans le sirop.
:::

::: attention Erreur fréquente
Croire que la boucle divise chaque masse par elle-même : `masses[nom]` est la masse d'**un** constituant, `total` celle du mélange entier ; leur quotient, multiplié par $100$, est le pourcentage en masse.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
