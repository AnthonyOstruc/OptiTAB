# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Molécules organiques et spectroscopie infrarouge » (notion 485).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Du pentan-1-ol à l'acide pentanoïque : un laboratoire oxyde le pentan-1-ol ; le produit P est identifié par son
spectre infrarouge (bande très large 2 500–3 200 cm⁻¹ et bande fine et intense vers 1 705 cm⁻¹) ; pentanal,
pentan-3-one, isomère ramifié (acide 3-méthylbutanoïque). Vérifications : verif_quiz.py.
"""

_FO = "Écrire la formule d’une molécule organique"
_AL = "Nommer les alcanes"
_GR = "Groupes caractéristiques et familles"
_IR = "La spectroscopie infrarouge"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : du pentan-1-ol à l'acide pentanoïque",
    "intro": "Une épreuve en 8 questions : formules, familles, noms, isomères et lecture d'un spectre infrarouge.",
    "duree": 30,
    "parties": [_FO, _GR, _IR],
    "contexte": r"""Un laboratoire oxyde le **pentan-1-ol** $\ce{CH3-CH2-CH2-CH2-CH2-OH}$. Selon les conditions, on peut obtenir le pentanal ou l'acide pentanoïque. Pour savoir ce qui s'est formé, on isole le produit P, on le sèche, puis on enregistre son spectre infrarouge (figure).

Valeurs de référence : O–H d'un alcool : $3\,200$ à $3\,400\ \mathrm{cm^{-1}}$, bande large ; O–H d'un acide : $2\,500$ à $3\,200\ \mathrm{cm^{-1}}$, bande très large ; C–H : $2\,800$ à $3\,100\ \mathrm{cm^{-1}}$ ; C=O : $1\,650$ à $1\,750\ \mathrm{cm^{-1}}$, bande fine et intense.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La formule brute de départ",
            "partie": _FO,
            "enonce": r"Quelle est la formule brute du pentan-1-ol ?",
            "choix": [r"$\ce{C5H12O}$", r"$\ce{C5H11O}$", r"$\ce{C5H10O}$", r"$\ce{C5H12O2}$"],
            "bonne": 0,
            "explication": r"""1. **Carbones** : $5$ (« pent- »).
2. **Hydrogènes** : $3$ pour $\ce{CH3}$, $4 \times 2 = 8$ pour les $\ce{CH2}$, $1$ pour $\ce{OH}$ : $12$.
3. **Oxygène** : $1$, celui du groupe hydroxyle : $\ce{C5H12O}$ (figure).

::: resultat
La formule brute du pentan-1-ol est $\ce{C5H12O}$.
:::

::: attention Erreur fréquente
Oublier l'hydrogène du groupe $-\ce{OH}$ ($\ce{C5H11O}$) : il fait partie de la molécule comme les autres.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le nom du réactif",
            "partie": _GR,
            "enonce": r"Dans le nom « pentan-1-ol », le « 1 » indique que le groupe hydroxyle est porté par le premier carbone de la chaîne.",
            "reponse": True,
            "explication": r"""1. **« pentan- »** : chaîne principale de $5$ carbones.
2. **« -ol »** : groupe hydroxyle, famille des alcools.
3. **« 1 »** : en numérotant depuis le bout le plus proche du groupe, le carbone qui porte $-\ce{OH}$ est le carbone $1$ (figure).

::: resultat
Vrai : le groupe $-\ce{OH}$ est sur le carbone $1$, en bout de chaîne.
:::

::: attention Erreur fréquente
Croire que le numéro compte les groupes $-\ce{OH}$ : il indique la **position** du groupe sur la chaîne principale.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le pentanal",
            "partie": _GR,
            "enonce": r"Quelle est la formule semi-développée du pentanal ?",
            "choix": [
                r"$\ce{CH3-CH2-CH2-CH2-CHO}$",
                r"$\ce{CH3-CH2-CH2-CO-CH3}$",
                r"$\ce{CH3-CH2-CH2-CH2-CH2-CHO}$",
                r"$\ce{CH3-CH2-CH2-CH2-COOH}$",
            ],
            "bonne": 0,
            "explication": r"""1. **« pent- »** : $5$ carbones en tout, celui du groupe compris.
2. **« -al »** : aldéhyde : groupe $-\ce{CHO}$ en bout de chaîne.
3. **Formule** : quatre carbones puis le $-\ce{CHO}$ : $\ce{CH3-CH2-CH2-CH2-CHO}$ (figure).

::: resultat
Le pentanal est $\ce{CH3-CH2-CH2-CH2-CHO}$.
:::

::: attention Erreur fréquente
Ajouter le carbone du groupe $-\ce{CHO}$ aux cinq carbones du nom (six carbones) : il fait partie de la chaîne de cinq.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Une famille par nom",
            "partie": _GR,
            "enonce": r"Associer chaque espèce à sa famille.",
            "gauche": ["pentan-1-ol", "pentanal", "pentan-3-one", "acide pentanoïque"],
            "droite": ["alcool", "aldéhyde", "cétone", "acide carboxylique"],
            "explication": r"""1. **pentan-1-ol** : terminaison « -ol » : groupe $-\ce{OH}$ : alcool.
2. **pentanal** : terminaison « -al » : groupe $-\ce{CHO}$ : aldéhyde.
3. **pentan-3-one** : terminaison « -one » : $\ce{C=O}$ dans la chaîne : cétone.
4. **acide pentanoïque** : « acide …-oïque » : groupe $-\ce{COOH}$ : acide carboxylique (figure).

::: resultat
Alcool, aldéhyde, cétone, acide carboxylique.
:::

::: attention Erreur fréquente
Confondre « -al » et « -ol » : une seule lettre sépare l'aldéhyde de l'alcool, mais les groupes sont différents ($-\ce{CHO}$ et $-\ce{OH}$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Lire le spectre de P",
            "partie": _IR,
            "enonce": r"D'après son spectre (figure du contexte), le produit P est :",
            "choix": ["l'acide pentanoïque", "le pentanal", "le pentan-1-ol qui n'a pas réagi", "de l'eau"],
            "bonne": 0,
            "explication": r"""1. **Bande fine et intense vers $1\,705\ \mathrm{cm^{-1}}$** : liaison C=O : ce n'est plus l'alcool.
2. **Bande très large de $2\,500$ à $3\,200\ \mathrm{cm^{-1}}$** : O–H d'un acide.
3. **Conclusion** : C=O et O–H d'acide : groupe carboxyle : P est l'acide pentanoïque (figure).

::: resultat
P est l'**acide pentanoïque**.
:::

::: attention Erreur fréquente
Répondre « pentanal » à la vue de la seule bande C=O : le pentanal n'a pas de liaison O–H, donc pas de bande très large au-dessus de $2\,500\ \mathrm{cm^{-1}}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La bande C=O en micromètres",
            "partie": _IR,
            "enonce": r"La bande C=O de P est à $\sigma = 1\,705\ \mathrm{cm^{-1}}$. Calculer la longueur d'onde $\lambda$ correspondante, en $\mathrm{\mu m}$ (deux chiffres après la virgule). Rappel : $1\ \mathrm{\mu m} = 10^{-4}\ \mathrm{cm}$.",
            "nature": "nombre",
            "reponses": ["5,87"],
            "acceptees": ["5,87", "5,865", "10000/1705"],
            "refusees": ["0,000587", "1705", "587", "0,587", "58,7"],
            "tolerance": 0.01,
            "unite": "µm",
            "placeholder": "longueur d'onde",
            "explication": r"""1. **Relation** : $\lambda = \dfrac{1}{\sigma} = \dfrac{1}{1\,705} = 5{,}87 \times 10^{-4}\ \mathrm{cm}$.
2. **Conversion** : $1\ \mathrm{\mu m} = 10^{-4}\ \mathrm{cm}$, donc $\lambda = 5{,}87\ \mathrm{\mu m}$.
3. **Contrôle** : $5{,}87\ \mathrm{\mu m} > 0{,}8\ \mathrm{\mu m}$ : c'est bien un rayonnement infrarouge (figure).

::: resultat
$\lambda \approx 5{,}87\ \mathrm{\mu m}$.
:::

::: attention Erreur fréquente
Donner $5{,}87 \times 10^{-4}$ en oubliant que ce résultat est en **centimètres** : il faut le convertir en micromètres.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Écarter les autres espèces",
            "partie": _IR,
            "enonce": r"Pourquoi le spectre de P permet-il d'écarter le pentan-1-ol et le pentanal ? Quelles affirmations sont justes ?",
            "choix": [
                r"Le pentan-1-ol n'a pas de liaison C=O : il n'aurait pas de bande vers $1\,705\ \mathrm{cm^{-1}}$",
                r"Le pentanal présenterait lui aussi une bande C=O vers $1\,700\ \mathrm{cm^{-1}}$",
                r"La bande très large de $2\,500$ à $3\,200\ \mathrm{cm^{-1}}$ est due à une liaison O–H que le pentanal ne possède pas",
                r"La bande vers $2\,900\ \mathrm{cm^{-1}}$ prouve à elle seule que P est un acide",
                "Une trace d'eau dans l'échantillon ferait disparaître la bande O–H",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Pentan-1-ol** : pas de C=O, donc pas de bande fine et intense vers $1\,700\ \mathrm{cm^{-1}}$ : juste.
2. **Pentanal** : il a un groupe carbonyle : bande C=O présente aussi : juste ; elle ne suffit donc pas à le distinguer de l'acide.
3. **Bande très large** : O–H d'acide, absent du pentanal ($-\ce{CHO}$ n'a pas de liaison O–H) : juste.
4. **Vers $2\,900\ \mathrm{cm^{-1}}$** : liaisons C–H, présentes dans les trois espèces : faux.
5. **Eau** : elle **ajoute** une bande O–H vers $3\,400\ \mathrm{cm^{-1}}$, d'où l'échantillon séché : faux (figure).

::: resultat
Justes : pas de C=O dans l'alcool ; C=O aussi dans le pentanal ; la bande O–H d'acide écarte le pentanal.
:::

::: attention Erreur fréquente
S'appuyer sur une bande commune à toutes les espèces (C–H) : seules les bandes qui diffèrent d'une espèce à l'autre permettent de trancher.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un isomère à l'odeur de fromage",
            "partie": _FO,
            "enonce": r"L'acide 3-méthylbutanoïque $\ce{CH3-CH(CH3)-CH2-COOH}$, à l'odeur de fromage, est, par rapport à l'acide pentanoïque $\ce{CH3-CH2-CH2-CH2-COOH}$ :",
            "choix": [
                r"un isomère : même formule brute $\ce{C5H10O2}$, mais squelette ramifié",
                "la même espèce chimique, écrite autrement",
                r"une espèce de formule brute $\ce{C4H8O2}$, puisque sa chaîne principale compte 4 carbones",
                "un isomère qui appartient à la famille des cétones",
            ],
            "bonne": 0,
            "explication": r"""1. **Acide pentanoïque** : $5$ carbones, $3 + 6 + 1 = 10$ hydrogènes, $2$ oxygènes : $\ce{C5H10O2}$.
2. **Acide 3-méthylbutanoïque** : $4$ carbones dans la chaîne principale **plus** celui du méthyl : $5$ carbones ; $3 + 1 + 3 + 2 + 1 = 10$ hydrogènes : $\ce{C5H10O2}$.
3. **Comparaison** : même formule brute, enchaînement différent (un carbone lié à trois carbones) : isomères, tous deux acides carboxyliques (figure).

::: resultat
C'est un **isomère** : même formule brute $\ce{C5H10O2}$, squelette ramifié.
:::

::: attention Erreur fréquente
Compter seulement les carbones de la chaîne principale : les carbones des groupes alkyle font aussi partie de la formule brute.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
