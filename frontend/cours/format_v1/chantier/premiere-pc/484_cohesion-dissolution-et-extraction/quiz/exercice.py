# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Cohésion, dissolution et extraction » (notion 484).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
L'arôme d'orange : le limonène C10H16 (C et H seulement, apolaire, d = 0,84, s = 0,014 g/L dans l'eau à 20 °C),
obtenu dans un distillat trouble de 80 mL ; relargage au chlorure de sodium ; choix du solvant parmi propan-2-ol
(miscible), heptane (d = 0,68, inflammable) et chloroforme (d = 1,48, toxique) ; décantation ; lavage au savon.
Vérifications : verif_quiz.py.
"""

_CO = "La cohésion des solides"
_DI = "Dissoudre un solide ionique dans l’eau"
_SO = "Solubilité et choix d’un solvant"
_EX = "L’extraction liquide-liquide"
_SA = "Savons et espèces amphiphiles"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'arôme d'orange",
    "intro": "Une épreuve en 8 questions : interactions, solubilité, dissolution d'un sel, choix d'un solvant, ampoule à décanter et savon.",
    "duree": 30,
    "parties": [_CO, _DI, _SO, _EX, _SA],
    "contexte": r"""Le zeste d'orange contient du **limonène** $\ce{C10H16}$, responsable de son odeur. Par hydrodistillation, on obtient $80\ \mathrm{mL}$ d'un distillat trouble : de fines gouttelettes de limonène dispersées dans l'eau. On veut récupérer le limonène par une extraction liquide-liquide.

Données sur le limonène : molécule formée uniquement d'atomes de carbone et d'hydrogène, apolaire ; liquide à $20$ °C ; densité $d = 0{,}84$ ; solubilité dans l'eau à $20$ °C : $s = 0{,}014\ \mathrm{g\cdot L^{-1}}$. Il est très soluble dans les trois solvants du tableau (figure).""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Entre les molécules de limonène",
            "partie": _CO,
            "enonce": r"Entre les molécules de limonène liquide s'exercent :",
            "choix": [
                "seulement des interactions de van der Waals",
                "des ponts hydrogène et des interactions de van der Waals",
                "des interactions électrostatiques entre ions",
                "des liaisons covalentes entre molécules voisines",
            ],
            "bonne": 0,
            "explication": r"""1. **Ions ?** Le limonène est formé de molécules, pas d'ions : pas d'interaction électrostatique entre ions.
2. **Ponts hydrogène ?** Il ne contient ni O, ni N, ni F : aucun H lié à l'un d'eux, donc pas de pont hydrogène.
3. **Reste** : les interactions de van der Waals, qui existent entre toutes les molécules (figure).

::: resultat
Seules des **interactions de van der Waals** s'exercent entre les molécules de limonène.
:::

::: attention Erreur fréquente
Voir des ponts hydrogène dès qu'une molécule contient de l'hydrogène : il faut un H lié à O, N ou F.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Pourquoi le distillat est trouble",
            "partie": _SO,
            "enonce": r"Le limonène est très soluble dans l'eau, car l'eau dissout la plupart des espèces.",
            "reponse": False,
            "explication": r"""1. **Le limonène** : apolaire, sans possibilité de pont hydrogène.
2. **L'eau** : polaire, liée par des ponts hydrogène.
3. **Conclusion** : « qui se ressemble s'assemble » : le limonène est très peu soluble dans l'eau ($0{,}014\ \mathrm{g\cdot L^{-1}}$), d'où les gouttelettes du distillat ; il est très soluble dans les solvants apolaires comme l'heptane (figure).

::: resultat
Faux : le limonène, apolaire, est **très peu soluble** dans l'eau, solvant polaire.
:::

::: attention Erreur fréquente
Croire que l'eau est un solvant universel : elle dissout bien les espèces ioniques et polaires, très mal les espèces apolaires.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Combien de limonène dissous ?",
            "partie": _SO,
            "enonce": r"Quelle masse maximale de limonène peut être dissoute dans les $80\ \mathrm{mL}$ de distillat à $20$ °C ? Réponse en milligrammes.",
            "nature": "nombre",
            "reponses": ["1,1"],
            "acceptees": ["1,1", "1,12", "0,014*80"],
            "refusees": ["0,0011", "1120", "11", "0,18", "0,175"],
            "tolerance": 0.05,
            "unite": "mg",
            "placeholder": "masse",
            "explication": r"""1. **Données** : $s = 0{,}014\ \mathrm{g\cdot L^{-1}}$ et $V = 80\ \mathrm{mL} = 0{,}080\ \mathrm{L}$.
2. **Masse maximale** : $m = s \times V = 0{,}014 \times 0{,}080 = 1{,}1 \times 10^{-3}\ \mathrm{g}$.
3. **Conversion** : $1{,}1 \times 10^{-3}\ \mathrm{g} = 1{,}1\ \mathrm{mg}$ ; le reste du limonène forme les gouttelettes (figure).

::: resultat
On peut dissoudre au plus $1{,}1\ \mathrm{mg}$ de limonène dans le distillat.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier ($0{,}014 / 0{,}080$) : la solubilité est une masse par litre, on la multiplie par le volume.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le sel ajouté",
            "partie": _DI,
            "enonce": r"Avant l'extraction, on dissout du chlorure de sodium dans le distillat : la phase aqueuse devient plus dense et le limonène y est encore moins soluble. Autour d'un ion sodium $\ce{Na+}$ dissous, les molécules d'eau sont tournées vers l'ion :",
            "choix": [
                r"par leur atome d'oxygène, porteur d'une charge partielle $\delta-$",
                r"par leurs atomes d'hydrogène, porteurs d'une charge partielle $\delta+$",
                "au hasard, puisque la molécule d'eau est neutre",
                r"par leur atome d'oxygène, porteur d'une charge partielle $\delta+$",
            ],
            "bonne": 0,
            "explication": r"""1. **Polarité de l'eau** : l'oxygène, plus électronégatif, porte $\delta-$ ; les hydrogènes portent $\delta+$.
2. **Attraction** : le cation $\ce{Na+}$ attire le côté négatif des molécules d'eau.
3. **Solvatation** : chaque ion sodium s'entoure de molécules d'eau tournées vers lui par leur oxygène (figure).

::: resultat
Les molécules d'eau sont tournées vers $\ce{Na+}$ par leur **atome d'oxygène** ($\delta-$).
:::

::: attention Erreur fréquente
Penser qu'une molécule neutre n'est pas attirée par un ion : la molécule d'eau est neutre mais **polaire**, et son côté $\delta-$ est attiré par les cations.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Le choix du solvant",
            "partie": _EX,
            "enonce": r"À l'aide du tableau, associer chaque solvant au jugement qui lui convient pour extraire le limonène.",
            "gauche": ["propan-2-ol", "chloroforme", "heptane"],
            "droite": [
                "écarté : miscible avec l'eau, une seule phase",
                "utilisable, mais toxique : à éviter",
                "retenu : non miscible avec l'eau et moins dangereux",
            ],
            "explication": r"""1. **Propan-2-ol** : miscible avec l'eau : on n'obtiendrait qu'une seule phase : écarté.
2. **Chloroforme** : non miscible, le limonène y est très soluble, mais il est toxique : à éviter s'il existe mieux.
3. **Heptane** : non miscible, très bon solvant du limonène, seulement inflammable : c'est le solvant retenu (figure).

::: resultat
Propan-2-ol : écarté ; chloroforme : utilisable mais toxique ; heptane : retenu.
:::

::: attention Erreur fréquente
Choisir un solvant seulement parce que l'espèce y est très soluble : il doit d'abord être **non miscible** avec l'eau, puis le moins dangereux possible.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Où est le limonène ?",
            "partie": _EX,
            "enonce": r"On agite le distillat salé avec de l'heptane, on dégaze puis on laisse décanter (figure). Où se trouve le limonène ?",
            "figure": "x6_enonce",
            "choix": [
                r"dans la phase 1, celle de l'heptane, moins dense que l'eau",
                r"dans la phase 2, car le limonène ($d = 0{,}84$) est plus dense que l'heptane",
                "dans la phase 2, la phase aqueuse salée",
                "à parts égales dans les deux phases",
            ],
            "bonne": 0,
            "explication": r"""1. **Solubilité** : le limonène est très soluble dans l'heptane et presque pas dans l'eau salée : il passe dans l'heptane.
2. **Densités** : la phase organique (heptane et limonène dissous) a une densité comprise entre $0{,}68$ et $0{,}84$ ; la phase aqueuse salée, plus de $1$.
3. **Position** : la phase organique, la moins dense, est la phase 1, au-dessus (figure).

::: resultat
Le limonène est dans la **phase 1**, la phase organique supérieure.
:::

::: attention Erreur fréquente
Comparer la densité du limonène à celle de l'heptane : le limonène est **dissous** dans l'heptane, il ne forme pas une phase à part ; on compare la phase organique à la phase aqueuse.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Récupérer la phase organique",
            "partie": _EX,
            "enonce": r"Pour récupérer la phase contenant le limonène, il suffit d'ouvrir le robinet : c'est elle qui s'écoule en premier.",
            "reponse": False,
            "explication": r"""1. **Le robinet** : il est en bas de l'ampoule : il laisse d'abord s'écouler la phase **inférieure**.
2. **Ici** : la phase inférieure est la phase aqueuse salée ; la phase organique, avec le limonène, est au-dessus.
3. **Méthode** : on ôte le bouchon, on recueille d'abord la phase aqueuse dans un bécher, puis la phase organique dans un autre récipient (figure).

::: resultat
Faux : le robinet laisse d'abord s'écouler la phase aqueuse, inférieure ; la phase organique sort ensuite.
:::

::: attention Erreur fréquente
Jeter le premier liquide recueilli sans l'avoir identifié : on garde les deux phases jusqu'à la fin de l'expérience.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Laver la verrerie",
            "partie": _SA,
            "enonce": r"La verrerie grasse de limonène est lavée avec un savon, formé d'ions carboxylate. Quelles affirmations sont justes ?",
            "choix": [
                "Les queues lipophiles des ions carboxylate plongent dans les gouttelettes de limonène",
                "Les têtes chargées des ions restent au contact de l'eau",
                "Le savon est efficace parce qu'il est entièrement apolaire",
                "Les micelles formées sont entraînées par l'eau de rinçage",
                "Rincer à l'eau seule suffirait, puisque le limonène se dissout dans l'eau",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Queues** : lipophiles, elles s'enfoncent dans le limonène, apolaire : juste.
2. **Têtes** : $-\ce{COO-}$, chargées et hydrophiles, elles restent côté eau : juste.
3. **Apolaire ?** Le savon est amphiphile, pas entièrement apolaire : c'est ce qui lui permet de relier la graisse à l'eau : faux.
4. **Micelles** : gouttelettes de limonène enveloppées d'ions, dispersées puis emportées au rinçage : juste.
5. **Eau seule** : le limonène y est très peu soluble ($0{,}014\ \mathrm{g\cdot L^{-1}}$) : faux (figure).

::: resultat
Justes : les queues dans le limonène, les têtes côté eau, les micelles emportées au rinçage.
:::

::: attention Erreur fréquente
Dire que le savon « dissout » la graisse : il l'enferme dans des micelles qui, elles, se dispersent dans l'eau.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
