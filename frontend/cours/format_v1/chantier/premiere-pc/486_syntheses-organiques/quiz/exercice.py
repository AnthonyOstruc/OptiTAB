# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Synthèses organiques » (notion 486).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
L'arôme d'ananas : le butanoate d'éthyle C6H12O2, obtenu à partir de 9,2 mL d'acide butanoïque (ρ = 0,96 g/mL,
M = 88,0 g/mol) et de 17,5 mL d'éthanol (ρ = 0,79 g/mL, M = 46,0 g/mol), acide sulfurique, reflux ; relargage
dans l'eau salée (d = 1,1) ; lavage à l'hydrogénocarbonate de sodium ; séchage ; spectre infrarouge ;
9,0 mL d'ester obtenus (ρ = 0,88 g/mL, M = 116 g/mol). Vérifications : verif_quiz.py.
"""

_ET = "Les quatre étapes d’une synthèse"
_RE = "La transformation : le chauffage à reflux"
_IS = "Isoler le produit brut"
_PU = "Purifier le produit"
_AN = "Analyser le produit"
_RD = "Le rendement d’une synthèse"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'arôme d'ananas",
    "intro": "Une épreuve en 8 questions : étapes du protocole, catalyseur, quantités, décantation, purification, spectre infrarouge et rendement.",
    "duree": 30,
    "parties": [_ET, _RE, _IS, _PU, _AN, _RD],
    "contexte": r"""Le **butanoate d'éthyle** donne son odeur à l'ananas. On le synthétise à partir d'acide butanoïque et d'éthanol :
$$\ce{C4H8O2 + C2H6O -> C6H12O2 + H2O}$$
On introduit $9{,}2$ mL d'acide butanoïque et $17{,}5$ mL d'éthanol, puis on suit le protocole résumé dans la figure. On obtient finalement $V_{\text{exp}} = 9{,}0$ mL d'ester.

Données :
- acide butanoïque : $M = 88{,}0$ g/mol, $\rho = 0{,}96$ g/mL ; éthanol : $M = 46{,}0$ g/mol, $\rho = 0{,}79$ g/mL ; l'éthanol et l'acide sulfurique sont très solubles dans l'eau ;
- butanoate d'éthyle : $M = 116$ g/mol, $\rho = 0{,}88$ g/mL, très peu soluble dans l'eau salée ; eau salée : densité $1{,}1$ ;
- bandes infrarouges : O–H d'alcool $3\,200$–$3\,400\ \mathrm{cm^{-1}}$ (large) ; O–H d'acide $2\,500$–$3\,200\ \mathrm{cm^{-1}}$ (très large) ; C–H $2\,800$–$3\,100\ \mathrm{cm^{-1}}$ ; C=O $1\,650$–$1\,750\ \mathrm{cm^{-1}}$ (fine et intense).""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Après la décantation",
            "partie": _ET,
            "enonce": r"À la fin de l'étape b, le liquide recueilli est le produit purifié.",
            "reponse": False,
            "explication": r"""1. **Rôle de l'étape b** : la décantation sépare l'ester du reste du mélange réactionnel : c'est l'isolement.
2. **Ce qui reste mêlé à l'ester** : un peu d'acide butanoïque, des traces d'éthanol et d'eau.
3. **Suite du protocole** : l'étape c (lavage, séchage) élimine ces impuretés : c'est la purification (figure).

::: resultat
Faux : à la fin de l'étape b, on a le **produit brut** ; il n'est purifié qu'après l'étape c.
:::

::: attention Erreur fréquente
Confondre produit brut et produit purifié : le produit isolé contient encore des impuretés, que la purification élimine.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'acide sulfurique",
            "partie": _RE,
            "enonce": r"À l'étape a, l'acide sulfurique joue le rôle :",
            "choix": [
                "de réactif limitant",
                "de catalyseur : il accélère la transformation sans être consommé",
                "de solvant de l'ester",
                "de desséchant : il fixe l'eau formée",
            ],
            "bonne": 1,
            "explication": r"""1. **L'équation** : $\ce{C4H8O2 + C2H6O -> C6H12O2 + H2O}$ ; l'acide sulfurique n'y figure pas : ce n'est ni un réactif ni un produit.
2. **Quelques gouttes** : on en met très peu, il est présent au début et à la fin.
3. **Son effet** : il accélère la transformation, comme le chauffage à reflux : c'est un catalyseur (figure).

::: resultat
L'acide sulfurique est un **catalyseur**.
:::

::: attention Erreur fréquente
Le prendre pour un réactif parce qu'on l'introduit dans le ballon : il n'apparaît pas dans l'équation et n'est pas consommé.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La quantité d'acide",
            "partie": _RD,
            "enonce": r"Calculer la quantité de matière initiale d'acide butanoïque $n_1$, en mol.",
            "nature": "nombre",
            "reponses": ["0,100"],
            "acceptees": ["0,100", "0,1", "0,1004", "0,96*9,2/88"],
            "refusees": ["8,83", "0,105", "0,300", "0,0100", "1,00"],
            "tolerance": 0.001,
            "unite": "mol",
            "placeholder": "quantité de matière",
            "explication": r"""1. **Masse du liquide** : $m_1 = \rho V = 0{,}96 \times 9{,}2 = 8{,}83$ g.
2. **Quantité de matière** : $n_1 = \dfrac{m_1}{M} = \dfrac{8{,}83}{88{,}0}$.
3. **Résultat** : $n_1 = 0{,}100$ mol (figure).

::: resultat
$n_1 \approx 0{,}100$ mol d'acide butanoïque.
:::

::: attention Erreur fréquente
Diviser directement le volume par la masse molaire : $\dfrac{9{,}2}{88{,}0}$ n'a pas de sens ; il faut d'abord la masse, $m = \rho V$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Quelle phase garder ?",
            "partie": _IS,
            "enonce": r"À l'étape b, l'ampoule à décanter contient deux phases (figure). Dans quelle phase se trouve l'ester ?",
            "figure": "x4_enonce",
            "choix": [
                "dans la phase 1, au-dessus",
                "dans la phase 2, en dessous",
                "pour moitié dans chaque phase",
                "dans aucune : il s'est dissous dans l'eau salée",
            ],
            "bonne": 0,
            "explication": r"""1. **Solubilité** : l'ester est très peu soluble dans l'eau salée : il forme sa propre phase.
2. **Densités** : ester, $0{,}88$ ; eau salée, $1{,}1$ ; le liquide le moins dense est au-dessus.
3. **Conclusion** : l'ester forme la phase 1, la phase 2 est l'eau salée, qui contient l'éthanol et l'acide sulfurique (figure).

::: resultat
L'ester est dans la **phase 1**, au-dessus.
:::

::: attention Erreur fréquente
Éliminer la phase supérieure par habitude : on repère d'abord la phase qui contient le produit grâce aux densités, et l'on garde toutes les phases jusqu'à la fin.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Où partent les impuretés ?",
            "partie": _PU,
            "enonce": r"Associer chaque impureté du produit brut à l'opération qui l'élimine.",
            "gauche": [
                "L'éthanol en excès et l'acide sulfurique",
                "L'acide butanoïque qui n'a pas réagi",
                "Les traces d'eau dans la phase organique",
            ],
            "droite": [
                "passent dans l'eau salée, éliminée à l'étape b",
                "réagit avec les ions hydrogénocarbonate lors du lavage",
                "sont fixées par le sulfate de magnésium anhydre",
            ],
            "explication": r"""1. **Éthanol et acide sulfurique** : très solubles dans l'eau, ils restent dans la phase aqueuse salée, que l'on élimine.
2. **Acide butanoïque** : il réagit avec $\ce{HCO3^-}$ ; l'ion butanoate formé passe dans l'eau, et du $\ce{CO2}$ se dégage.
3. **Traces d'eau** : le desséchant les fixe, puis on filtre (figure).

::: resultat
Éthanol et acide sulfurique : eau salée ; acide butanoïque : lavage à l'hydrogénocarbonate ; eau : sulfate de magnésium anhydre.
:::

::: attention Erreur fréquente
Croire que le séchage retire aussi l'acide restant : le desséchant ne fixe que l'eau ; c'est le lavage qui élimine l'acide.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le spectre du produit",
            "partie": _AN,
            "enonce": r"La figure donne le spectre infrarouge du liquide obtenu à l'étape d. Quelles affirmations sont justes ?",
            "figure": "x6_enonce",
            "choix": [
                r"La bande fine et intense vers $1\,735\ \mathrm{cm^{-1}}$ révèle la liaison C=O de l'ester",
                r"Aucune bande très large entre $2\,500$ et $3\,200\ \mathrm{cm^{-1}}$ : il ne reste pas d'acide butanoïque",
                r"Aucune bande large entre $3\,200$ et $3\,400\ \mathrm{cm^{-1}}$ : il ne reste ni éthanol ni eau",
                r"Les bandes vers $2\,900\ \mathrm{cm^{-1}}$ révèlent des liaisons O–H",
                "Ce spectre permet de calculer le rendement de la synthèse",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **C=O** : bande fine et intense vers $1\,735$, dans le domaine $1\,650$–$1\,750$ : juste.
2. **O–H d'acide** : rien de très large entre $2\,500$ et $3\,200$ ; les seules bandes y sont fines (C–H) : plus d'acide, juste.
3. **O–H d'alcool ou de l'eau** : aucune bande large vers $3\,300$ : ni éthanol ni eau, juste.
4. **Vers $2\,900$** : bandes fines dans le domaine $2\,800$–$3\,100$ : ce sont des C–H, faux.
5. **Rendement** : le spectre identifie le produit et contrôle sa pureté ; il ne donne pas sa masse : faux (figure).

::: resultat
Justes : la bande C=O de l'ester, l'absence de bande O–H d'acide, l'absence de bande O–H d'alcool ou d'eau.
:::

::: attention Erreur fréquente
Prendre les bandes C–H, vers $2\,900$, pour une bande O–H d'acide : celle-ci est très large et descend jusqu'à $2\,500$ ; ici les bandes sont fines.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le rendement",
            "partie": _RD,
            "enonce": r"L'éthanol introduit vaut $n_2 = 0{,}300$ mol. Calculer le rendement $\eta$ de la synthèse, en %.",
            "nature": "nombre",
            "reponses": ["68"],
            "acceptees": ["68", "68,0", "68,03", "7,92/11,64*100"],
            "refusees": ["0,68", "77", "100", "23", "8,8"],
            "tolerance": 1,
            "unite": "%",
            "placeholder": "rendement",
            "explication": r"""1. **Réactif limitant** : coefficients égaux à $1$ ; $n_1 = 0{,}100$ mol $< n_2 = 0{,}300$ mol : l'acide butanoïque est limitant, $n_{\max} = 0{,}100$ mol.
2. **Masse maximale** : $m_{\max} = n_{\max} \times M = 0{,}1004 \times 116 = 11{,}64$ g.
3. **Masse obtenue** : $m_{\text{exp}} = \rho V_{\text{exp}} = 0{,}88 \times 9{,}0 = 7{,}92$ g.
4. **Rendement** : $\eta = \dfrac{7{,}92}{11{,}64} = 0{,}68$, soit $68\ \%$ (figure).

::: resultat
$\eta \approx 68\ \%$.
:::

::: attention Erreur fréquente
Comparer les volumes, $\dfrac{9{,}0}{9{,}2}$, ou prendre l'éthanol comme limitant : on compare des **masses du même produit**, et le limitant est l'acide ($0{,}100 < 0{,}300$ mol).
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Pourquoi pas 100 % ?",
            "partie": _RD,
            "enonce": r"Le rendement obtenu est inférieur à $100\ \%$. Parmi ces causes, laquelle ne peut **pas** l'expliquer ?",
            "choix": [
                "Une partie de l'ester est restée dissoute dans les eaux de lavage",
                "Des gouttes d'ester se sont perdues lors des transvasements",
                "L'ester recueilli n'était pas parfaitement sec",
                "La transformation n'était pas terminée à la fin du chauffage",
            ],
            "bonne": 2,
            "explication": r"""1. **Eaux de lavage** : de l'ester perdu, donc une masse obtenue plus faible : cela abaisse $\eta$.
2. **Transvasements** : même effet, de l'ester perdu.
3. **Transformation non terminée** : moins d'ester formé que le maximum : cela abaisse aussi $\eta$.
4. **Ester mal séché** : on pèse en plus de l'eau ; la masse mesurée est **trop grande**, ce qui augmente $\eta$ au lieu de l'abaisser (figure).

::: resultat
Un ester **mal séché** ne peut pas expliquer un rendement trop faible : il ferait au contraire surestimer le rendement.
:::

::: attention Erreur fréquente
Penser que toute erreur de manipulation diminue le rendement : un produit humide ou impur pèse trop lourd et peut même donner plus de $100\ \%$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
