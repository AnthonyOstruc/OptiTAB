# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Réactions d'oxydoréduction » (physique-chimie Première, notion 480).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (équations contrôlées élément par élément et charge par
charge avec outils/quiz_chimie.py, quantités en fractions exactes). Parties = sections I à IV du cours (cours_482.txt).
Données différentes du cours (Zn/Cu²⁺, Al/Cu²⁺ 0,54 g, MnO4⁻/Fe²⁺, O2/Fe²⁺, Fe + H⁺, rouille) et des exercices
(Ag⁺/Ag, Cr2O7²⁻, NO3⁻/NO, H2O2, SO4²⁻/SO2, éthanol, I2/S2O3²⁻, zinc 0,654 g dans l'acide, Javel, acier zingué,
complément en fer) : argent déposé sur le cuivre (0,127 g → 0,432 g) ; lithium ; BrO3⁻/Br⁻ ; Sn²⁺, Au³⁺, Br2, Co³⁺ ;
IO3⁻/I2 ; ozone ; Al + Ag⁺ ; MnO2 + HCl (8,7 g) ; précipité bleu ; Cl2 + Fe²⁺ (0,050 mol → 0,60 L) ; cuivre dans
le sulfate de zinc ; tests ; magnésium 0,243 g dans l'acide ; épreuve : cémentation du cuivre par le fer.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_480", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 480,
    "titre": "Réactions d'oxydoréduction",
    "parties": [
        "Oxydants et réducteurs",
        "Demi-équations en milieu acide",
        "L’équation d’une réaction d’oxydoréduction",
        "Reconnaître une oxydoréduction",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : oxydants, réducteurs, demi-équations
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Oxydant et réduction",
        "partie": _P[0],
        "enonce": r"Un fil de cuivre plongé dans une solution de nitrate d'argent se couvre d'aiguilles d'argent : les ions $\ce{Ag+}$ deviennent des atomes $\ce{Ag}$. Au cours de cette transformation, l'ion argent :",
        "choix": [
            "capte un électron : c'est un oxydant, il est réduit",
            "cède un électron : c'est un réducteur, il est oxydé",
            "capte un électron : c'est un réducteur, il est oxydé",
            "cède un électron : c'est un oxydant, il est réduit",
        ],
        "bonne": 0,
        "explication": r"""1. **Charges** : $\ce{Ag+}$ porte une charge $+1$, l'atome $\ce{Ag}$ est neutre : l'ion a **gagné** un électron, $\ce{Ag+ + e- = Ag}$ (figure).
2. **Rôle** : une espèce qui capte des électrons est un **oxydant**.
3. **Ce qu'il subit** : un gain d'électrons est une **réduction** : l'oxydant est réduit.

::: resultat
L'ion argent capte un électron : c'est un oxydant, et il est **réduit**.
:::

::: attention Erreur fréquente
Confondre « oxydant » et « oxydé » : l'oxydant **subit une réduction** ; c'est le réducteur, ici le cuivre, qui est oxydé.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les métaux sont réducteurs",
        "partie": _P[0],
        "enonce": r"Le lithium $\ce{Li}$, métal de la première colonne du tableau périodique, est un oxydant : ses atomes captent facilement un électron.",
        "reponse": False,
        "explication": r"""1. **Position** : le lithium est un métal de la première colonne ; son atome n'a qu'**un** électron de valence.
2. **Ce qu'il fait** : en le **cédant**, il prend la structure électronique de l'hélium et forme l'ion $\ce{Li+}$ : $\ce{Li = Li+ + e-}$ (figure).
3. **Rôle** : une espèce qui cède des électrons est un réducteur.

::: resultat
Faux : le lithium, comme tous les métaux, est un **réducteur** ; il cède un électron.
:::

::: attention Erreur fréquente
Penser qu'un atome « veut » gagner des électrons pour se stabiliser : les atomes de la gauche du tableau en ont peu sur leur couche externe et les **cèdent**.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les électrons",
        "partie": _P[1],
        "enonce": r"En milieu acide, on écrit la demi-équation du couple ion bromate / ion bromure $\ce{BrO3-}/\ce{Br-}$. Combien d'électrons y figurent ?",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["1", "3", "5", "7"],
        "placeholder": "nombre d'électrons",
        "explication": r"""1. **Brome et oxygène** : un brome de chaque côté ; trois oxygènes à gauche, donc $\ce{3 H2O}$ à droite.
2. **Hydrogène** : six hydrogènes à droite, donc $\ce{6 H+}$ à gauche.
3. **Charges** : à gauche $-1 + 6 = +5$, à droite $-1$ ; il faut $6$ électrons à gauche : $\ce{BrO3- + 6 H+ + 6 e- = Br- + 3 H2O}$ (figure).

::: resultat
La demi-équation compte $6$ électrons.
:::

::: attention Erreur fréquente
Compter les électrons avant d'avoir placé $\ce{H2O}$ et $\ce{H+}$ : la charge ne peut s'équilibrer qu'une fois les ions $\ce{H+}$ écrits.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Demi-équations simples",
        "partie": _P[0],
        "enonce": r"Associer chaque couple oxydant/réducteur à sa demi-équation électronique.",
        "gauche": [r"$\ce{Sn^2+}/\ce{Sn}$", r"$\ce{Au^3+}/\ce{Au}$", r"$\ce{Br2}/\ce{Br-}$", r"$\ce{Co^3+}/\ce{Co^2+}$"],
        "droite": [r"$\ce{Sn^2+ + 2 e- = Sn}$", r"$\ce{Au^3+ + 3 e- = Au}$", r"$\ce{Br2 + 2 e- = 2 Br-}$", r"$\ce{Co^3+ + e- = Co^2+}$"],
        "explication": r"""1. **Méthode** : oxydant à gauche, réducteur à droite, électrons du côté de l'oxydant.
2. **Ions métalliques** : autant d'électrons que de charges : $2$ pour $\ce{Sn^2+}$, $3$ pour $\ce{Au^3+}$ ; un seul pour passer de $\ce{Co^3+}$ à $\ce{Co^2+}$.
3. **Dibrome** : il faut **deux** ions bromure pour conserver le brome, donc deux électrons (figure).

::: resultat
$\ce{Sn^2+ + 2 e- = Sn}$ ; $\ce{Au^3+ + 3 e- = Au}$ ; $\ce{Br2 + 2 e- = 2 Br-}$ ; $\ce{Co^3+ + e- = Co^2+}$.
:::

::: attention Erreur fréquente
Écrire $\ce{Br2 + e- = Br-}$ : le brome n'est pas conservé ; on place d'abord le coefficient $2$ devant $\ce{Br-}$, puis on équilibre la charge.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une demi-équation en milieu acide",
        "partie": _P[1],
        "enonce": r"On écrit en milieu acide la demi-équation du couple ion iodate / diiode $\ce{IO3-}/\ce{I2}$. Cocher les affirmations justes.",
        "choix": [
            r"Il faut deux ions iodate pour conserver l'iode",
            r"On ajoute $\ce{6 H2O}$ du côté du diiode",
            r"On ajoute $\ce{6 H+}$ du côté des ions iodate",
            r"On peut équilibrer l'oxygène avec des molécules $\ce{O2}$",
            r"La demi-équation compte $10$ électrons, du côté des ions iodate",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Iode** : $\ce{I2}$ contient deux atomes d'iode, il faut donc $\ce{2 IO3-}$ pour un $\ce{I2}$ : juste.
2. **Oxygène** : six oxygènes à gauche, donc $\ce{6 H2O}$ à droite : juste.
3. **Hydrogène** : $6 \times 2 = 12$ hydrogènes à droite, donc $\ce{12 H+}$ à gauche, pas $6$ : faux.
4. **Règle** : en solution, on équilibre seulement avec $\ce{H2O}$, $\ce{H+}$ et $\ce{e-}$ : faux.
5. **Charges** : à gauche $2 \times (-1) + 12 = +10$, à droite $0$ : $10$ électrons à gauche : juste. $\ce{2 IO3- + 12 H+ + 10 e- = I2 + 6 H2O}$ (figure).

::: resultat
Justes : deux ions iodate ; $\ce{6 H2O}$ côté diiode ; $10$ électrons côté iodate.
:::

::: attention Erreur fréquente
Oublier que $\ce{6 H2O}$ apporte $12$ hydrogènes : on compte les atomes **dans** chaque molécule, coefficient compris.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : équations de réaction
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les électrons dans l'équation",
        "partie": _P[2],
        "enonce": r"Dans l'équation d'une réaction d'oxydoréduction, les électrons échangés :",
        "choix": [
            "n'apparaissent pas : ceux que cède le réducteur sont tous captés par l'oxydant",
            "apparaissent du côté des réactifs",
            "apparaissent du côté des produits",
            "apparaissent des deux côtés, en nombres différents",
        ],
        "bonne": 0,
        "explication": r"""1. **Transfert** : les électrons passent directement du réducteur d'un couple à l'oxydant de l'autre ; il n'y a pas d'électrons libres en solution.
2. **Égalité** : on multiplie les demi-équations pour que les électrons cédés soient en même nombre que les électrons captés (figure).
3. **Addition** : les électrons sont alors en même nombre de chaque côté et se simplifient.

::: resultat
Les électrons n'apparaissent **jamais** dans l'équation de la réaction.
:::

::: attention Erreur fréquente
Additionner les demi-équations sans égaliser le nombre d'électrons : il reste alors des électrons dans l'équation, signe d'une erreur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Contrôler une demi-équation",
        "partie": _P[1],
        "enonce": r"L'ozone, utilisé pour désinfecter l'eau, appartient au couple $\ce{O3}/\ce{O2}$. La demi-équation $\ce{O3 + 2 H+ + 2 e- = O2 + H2O}$ est correctement équilibrée.",
        "reponse": True,
        "explication": r"""1. **Oxygène** : $3$ à gauche ; $2 + 1 = 3$ à droite.
2. **Hydrogène** : $2$ de chaque côté.
3. **Charges** : à gauche $+2 - 2 = 0$ ; à droite $0$ (figure).

::: resultat
Vrai : éléments et charges sont conservés.
:::

::: attention Erreur fréquente
Ne vérifier que les atomes : une demi-équation doit aussi conserver la **charge** ; c'est le nombre d'électrons qui l'assure.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Utiliser les coefficients",
        "partie": _P[2],
        "enonce": r"Le cuivre réduit les ions argent : $\ce{Cu + 2 Ag+ -> Cu^2+ + 2 Ag}$. Un fil de cuivre perd $0{,}127\ \mathrm{g}$ dans une solution d'ions argent en excès. Quelle masse d'argent se dépose ? Données : $M(\ce{Cu}) = 63{,}5$ ; $M(\ce{Ag}) = 107{,}9\ \mathrm{g\cdot mol^{-1}}$.",
        "nature": "nombre",
        "reponses": ["0,432"],
        "acceptees": ["0,432", "0,43", "0,127/63,5*2*107,9"],
        "refusees": ["0,216", "0,254", "0,0864", "4"],
        "tolerance": 0.005,
        "unite": "g",
        "placeholder": "masse",
        "explication": r"""1. **Cuivre consommé** : $n(\ce{Cu}) = \dfrac{0{,}127}{63{,}5} = 2{,}00 \times 10^{-3}\ \mathrm{mol}$.
2. **Coefficients** : $2$ atomes d'argent pour $1$ atome de cuivre : $n(\ce{Ag}) = 2 \times 2{,}00 \times 10^{-3} = 4{,}00 \times 10^{-3}\ \mathrm{mol}$ (figure).
3. **Masse** : $m = 4{,}00 \times 10^{-3} \times 107{,}9 \approx 0{,}432\ \mathrm{g}$.

::: resultat
$m(\ce{Ag}) \approx 0{,}432\ \mathrm{g}$.
:::

::: attention Erreur fréquente
Oublier le coefficient $2$ ($0{,}216\ \mathrm{g}$) : chaque atome de cuivre cède deux électrons, il réduit donc **deux** ions argent.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écrire une équation pas à pas",
        "partie": _P[2],
        "enonce": r"On écrit l'équation de la réaction entre l'aluminium $\ce{Al}$ et les ions argent $\ce{Ag+}$. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Écrire l'oxydation : $\ce{Al = Al^3+ + 3 e-}$",
            r"Écrire la réduction : $\ce{Ag+ + e- = Ag}$",
            r"Multiplier la réduction par $3$ pour échanger $3$ électrons",
            r"Additionner : $\ce{Al + 3 Ag+ -> Al^3+ + 3 Ag}$",
            r"Vérifier la charge : $+3$ de chaque côté",
        ],
        "explication": r"""1. **Demi-équations** : l'aluminium cède $3$ électrons, l'ion argent en capte $1$.
2. **Égaliser** : il faut trois ions argent par atome d'aluminium (figure).
3. **Additionner puis vérifier** : $\ce{Al + 3 Ag+ -> Al^3+ + 3 Ag}$ ; charges $3 \times (+1) = +3$ et $+3$.

::: resultat
Oxydation, réduction, multiplication par $3$, addition, vérification.
:::

::: attention Erreur fréquente
Écrire $\ce{Al + Ag+ -> Al^3+ + Ag}$ : les éléments sont conservés mais pas la charge ($+1$ contre $+3$).
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le dichlore de Scheele",
        "partie": _P[2],
        "enonce": r"En 1774, Scheele obtient du dichlore en versant de l'acide chlorhydrique sur du dioxyde de manganèse. Demi-équations : $\ce{MnO2 + 4 H+ + 2 e- = Mn^2+ + 2 H2O}$ et $\ce{Cl2 + 2 e- = 2 Cl-}$. Donnée : $M(\ce{MnO2}) = 87{,}0\ \mathrm{g\cdot mol^{-1}}$. Cocher les affirmations justes.",
        "choix": [
            r"Les ions chlorure $\ce{Cl-}$ sont oxydés en dichlore",
            r"L'équation est $\ce{MnO2 + 4 H+ + 2 Cl- -> Mn^2+ + Cl2 + 2 H2O}$",
            r"Le dioxyde de manganèse est le réducteur",
            r"Il faut multiplier la demi-équation du chlore par $2$",
            r"$8{,}7\ \mathrm{g}$ de dioxyde de manganèse donnent au plus $0{,}10\ \mathrm{mol}$ de dichlore",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Chlorure** : $\ce{2 Cl- = Cl2 + 2 e-}$ : les ions chlorure cèdent des électrons, ils sont oxydés : juste.
2. **Équation** : les deux demi-équations échangent déjà $2$ électrons ; on les additionne (figure) : juste.
3. **Rôle de $\ce{MnO2}$** : il capte les électrons, c'est l'**oxydant** : faux.
4. **Multiplier** : inutile, les nombres d'électrons sont déjà égaux : faux.
5. **Quantité** : $n(\ce{MnO2}) = \dfrac{8{,}7}{87{,}0} = 0{,}10\ \mathrm{mol}$, et l'équation donne $1$ $\ce{Cl2}$ pour $1$ $\ce{MnO2}$ : juste.

::: resultat
Justes : $\ce{Cl-}$ oxydé ; $\ce{MnO2 + 4 H+ + 2 Cl- -> Mn^2+ + Cl2 + 2 H2O}$ ; au plus $0{,}10\ \mathrm{mol}$ de $\ce{Cl2}$.
:::

::: attention Erreur fréquente
Multiplier une demi-équation « par réflexe » : on ne multiplie que si les nombres d'électrons cédés et captés sont différents.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : reconnaître et exploiter
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Test à la soude",
        "partie": _P[3],
        "enonce": r"Quelques gouttes de soude versées dans une solution font apparaître un précipité **bleu**. La solution contient des ions :",
        "choix": [r"cuivre(II) $\ce{Cu^2+}$", r"fer(II) $\ce{Fe^2+}$", r"fer(III) $\ce{Fe^3+}$", r"zinc $\ce{Zn^2+}$"],
        "bonne": 0,
        "explication": r"""1. **Tests à la soude** : $\ce{Cu^2+}$ donne un précipité bleu, $\ce{Fe^2+}$ vert, $\ce{Fe^3+}$ rouille, $\ce{Zn^2+}$ blanc (figure).
2. **Lecture** : le précipité est bleu.
3. **Conclusion** : la solution contient des ions cuivre(II).

::: resultat
Des ions cuivre(II) $\ce{Cu^2+}$.
:::

::: attention Erreur fréquente
Confondre précipité vert (fer(II)) et précipité bleu (cuivre(II)) : on observe sur fond blanc, juste après l'ajout, car le précipité vert de fer(II) brunit à l'air.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Coefficients et volume de gaz",
        "partie": _P[2],
        "enonce": r"Le dichlore oxyde les ions fer(II) : $\ce{Cl2 + 2 Fe^2+ -> 2 Cl- + 2 Fe^3+}$. Quel volume de dichlore faut-il pour oxyder $0{,}050\ \mathrm{mol}$ d'ions fer(II) ? Donnée : $V_{\mathrm{m}} = 24{,}0\ \mathrm{L\cdot mol^{-1}}$.",
        "nature": "nombre",
        "reponses": ["0,6"],
        "acceptees": ["0,6", "0,60", "0,05/2*24"],
        "refusees": ["1,2", "2,4", "0,3", "0,00104"],
        "tolerance": 0.005,
        "unite": "L",
        "placeholder": "volume",
        "explication": r"""1. **Coefficients** : $1$ molécule de dichlore pour $2$ ions fer(II) : $n(\ce{Cl2}) = \dfrac{0{,}050}{2} = 0{,}025\ \mathrm{mol}$ (figure).
2. **Volume** : $V = n \times V_{\mathrm{m}} = 0{,}025 \times 24{,}0 = 0{,}60\ \mathrm{L}$.
3. **Contrôle** : chaque $\ce{Cl2}$ capte deux électrons, chaque $\ce{Fe^2+}$ en cède un : il faut deux fois moins de dichlore que d'ions fer(II).

::: resultat
$V = 0{,}60\ \mathrm{L}$ de dichlore.
:::

::: attention Erreur fréquente
Prendre autant de dichlore que d'ions fer(II) ($1{,}2\ \mathrm{L}$) : les coefficients de l'équation donnent les proportions, ici $1$ pour $2$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une réaction qui n'a pas lieu",
        "partie": _P[3],
        "enonce": r"On sait que le zinc réduit les ions cuivre(II). Donc une lame de cuivre plongée dans une solution de sulfate de zinc se couvre de zinc.",
        "reponse": False,
        "explication": r"""1. **Réaction connue** : $\ce{Zn + Cu^2+ -> Zn^2+ + Cu}$ : le zinc, réducteur plus fort, cède ses électrons aux ions cuivre(II).
2. **Réaction inverse** : le cuivre devrait céder ses électrons aux ions zinc ; il est trop peu réducteur pour cela (figure).
3. **Observation** : aucun dépôt ; la solution reste incolore et un test à la soude ne révèle pas d'ions cuivre(II).

::: resultat
Faux : le cuivre ne réduit pas les ions zinc ; la lame reste intacte.
:::

::: attention Erreur fréquente
Croire qu'une réaction d'oxydoréduction se fait dans les deux sens : c'est le réducteur le plus fort qui cède ses électrons à l'oxydant le plus fort.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Interpréter un test",
        "partie": _P[3],
        "enonce": r"Associer chaque observation à l'espèce qu'elle révèle.",
        "gauche": [
            "Avec la soude, un précipité couleur rouille",
            "Une légère détonation à l'approche d'une flamme",
            "L'empois d'amidon devient bleu foncé",
            "Avec la soude, un précipité blanc",
        ],
        "droite": [r"des ions fer(III) $\ce{Fe^3+}$", r"du dihydrogène $\ce{H2}$", r"du diiode $\ce{I2}$", r"des ions zinc $\ce{Zn^2+}$"],
        "explication": r"""1. **Ions métalliques** : avec la soude, $\ce{Fe^3+}$ donne un précipité rouille et $\ce{Zn^2+}$ un précipité blanc.
2. **Gaz** : le dihydrogène brûle avec une légère détonation (figure).
3. **Diiode** : il colore l'empois d'amidon en bleu foncé.

::: resultat
Rouille : $\ce{Fe^3+}$ ; détonation : $\ce{H2}$ ; amidon bleu foncé : $\ce{I2}$ ; précipité blanc : $\ce{Zn^2+}$.
:::

::: attention Erreur fréquente
Confondre la détonation du dihydrogène avec le test du dioxygène, qui **rallume** une bûchette incandescente.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le magnésium dans l'acide",
        "partie": _P[3],
        "enonce": r"On plonge $0{,}243\ \mathrm{g}$ de ruban de magnésium dans de l'acide chlorhydrique en excès. Des bulles se forment ; recueilli, le gaz détone à l'approche d'une flamme. Données : $M(\ce{Mg}) = 24{,}3\ \mathrm{g\cdot mol^{-1}}$ ; $V_{\mathrm{m}} = 24{,}0\ \mathrm{L\cdot mol^{-1}}$. Cocher les affirmations justes.",
        "choix": [
            r"Le gaz est du dihydrogène, formé par réduction des ions $\ce{H+}$",
            r"Le magnésium est oxydé en ions $\ce{Mg^2+}$",
            r"L'équation est $\ce{Mg + H+ -> Mg^2+ + H2}$",
            r"Les ions $\ce{H+}$ sont le réducteur",
            r"Quand tout le magnésium a réagi, il s'est formé $0{,}240\ \mathrm{L}$ de gaz",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Gaz** : la détonation signale le dihydrogène ; $\ce{2 H+ + 2 e- = H2}$ : les ions $\ce{H+}$ sont réduits : juste.
2. **Métal** : $\ce{Mg = Mg^2+ + 2 e-}$ : le magnésium est oxydé : juste.
3. **Équation** : $\ce{Mg + 2 H+ -> Mg^2+ + H2}$ ; sans le $2$, ni l'hydrogène ni la charge ne sont conservés : faux.
4. **Rôles** : les ions $\ce{H+}$ captent les électrons, ce sont les oxydants : faux.
5. **Volume** : $n(\ce{Mg}) = \dfrac{0{,}243}{24{,}3} = 0{,}0100\ \mathrm{mol}$, donc $n(\ce{H2}) = 0{,}0100\ \mathrm{mol}$ et $V = 0{,}0100 \times 24{,}0 = 0{,}240\ \mathrm{L}$ (figure) : juste.

::: resultat
Justes : dihydrogène formé par réduction de $\ce{H+}$ ; magnésium oxydé ; $0{,}240\ \mathrm{L}$ de gaz.
:::

::: attention Erreur fréquente
Écrire $\ce{Mg + H+ -> Mg^2+ + H2}$ sans contrôler la charge : $+1$ à gauche, $+2$ à droite ; il faut **deux** ions $\ce{H+}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Oxydants, réducteurs et demi-équations",
        "intro": "Oxydant ou réducteur, les métaux, compter les électrons, demi-équations simples et en milieu acide.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Écrire l'équation d'une réaction",
        "intro": "Les électrons dans l'équation, contrôler une demi-équation, utiliser les coefficients, écrire pas à pas, le dichlore de Scheele.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Reconnaître et exploiter une oxydoréduction",
        "intro": "Tests d'identification, volume de gaz, une réaction qui n'a pas lieu, interpréter des observations, le magnésium dans l'acide.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
