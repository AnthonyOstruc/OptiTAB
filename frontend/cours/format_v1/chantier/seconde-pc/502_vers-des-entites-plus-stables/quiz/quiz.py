# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Vers des entités plus stables » (physique-chimie Seconde, notion 502).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à V du cours (cours_504.txt) ; quiz _P[0:2], _P[1:3], _P[3:5] (la partie II, la plus longue,
est partagée entre les deux premiers quiz).
Données différentes du cours, des exercices et de la fiche : configuration 1s2 2s2 2p6 3s2 3p6 ; duet de l'hélium ;
ion béryllium 9 ; quatre numéros atomiques et leurs charges ; hydroxyde d'aluminium (antiacide), nitrate
d'aluminium ; ion nitrate parmi des ions monoatomiques ; liaison covalente ; sulfate d'aluminium (piscines) ;
chlorométhane ; eau oxygénée H2O2 ; liaison C–O (3,7 eV) ; C–N et C≡N (3,2 et 9,2 eV) ; CO2 avec C=O à 8,3 eV ;
conversions eV → J (2,0 ; 5,0 ; 0,50 ; 10 eV) ; programme des liaisons avec la règle du duet.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_502", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 502,
    "titre": "Vers des entités plus stables",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : gaz nobles et ions
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une couche externe saturée",
        "partie": _P[0],
        "enonce": r"Un atome a pour configuration électronique $1s^2\,2s^2\,2p^6\,3s^2\,3p^6$. Que peut-on dire de lui ?",
        "choix": [
            "Sa couche externe porte $8$ électrons : il est chimiquement stable, comme les gaz nobles.",
            "Il doit gagner $2$ électrons pour devenir stable.",
            "Il doit perdre ses $8$ électrons externes pour devenir stable.",
            "Il forme $2$ liaisons covalentes pour compléter sa couche externe.",
        ],
        "bonne": 0,
        "explication": r"""1. **La couche externe** : c'est la couche $n = 3$, qui regroupe $3s^2$ et $3p^6$ : $2 + 6 = 8$ électrons (figure).
2. **Comparer à l'octet** : $8$ électrons sur la couche externe, c'est l'octet ; les sous-couches $3s$ et $3p$ sont pleines.
3. **Conclure** : l'atome n'a rien à gagner, à perdre ni à partager ; il a $2 + 8 + 8 = 18$ électrons : c'est l'argon, un gaz noble.

::: resultat
Sa couche externe est saturée ($8$ électrons) : il est chimiquement stable.
:::

::: attention Erreur fréquente
Ne regarder que la dernière sous-couche, $3p^6$ : la couche externe comprend aussi $3s^2$ ; elle porte bien $8$ électrons, et non $6$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le duet de l'hélium",
        "partie": _P[0],
        "enonce": r"L'hélium n'a que $2$ électrons sur sa couche externe : il ne respecte pas l'octet, il est donc chimiquement instable.",
        "reponse": False,
        "explication": r"""1. **La configuration** : l'hélium ($Z = 2$) a pour configuration $1s^2$ ; sa seule couche, $n = 1$, ne peut contenir que $2$ électrons.
2. **Une couche pleine** : avec $2$ électrons, la couche $n = 1$ est saturée : c'est le **duet** (figure).
3. **Conclure** : comme le néon et l'argon (octet), l'hélium a une couche externe pleine ; il est stable et ne forme ni ion ni molécule.

::: resultat
Faux : l'hélium respecte le duet ; sa couche externe est pleine, il est stable.
:::

::: attention Erreur fréquente
Croire qu'il faut toujours $8$ électrons : la couche $n = 1$ n'a que $2$ places ; pour elle, la saturation, c'est le duet.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Composition d'un ion",
        "partie": _P[1],
        "enonce": r"Combien d'électrons possède l'ion béryllium $^{9}_{4}\text{Be}^{2+}$ ?",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["6", "4", "5", "9", "7"],
        "tolerance": 0,
        "placeholder": "électrons",
        "explication": r"""1. **L'atome** : $Z = 4$, donc $4$ protons et, pour l'atome neutre, $4$ électrons ($1s^2\,2s^2$).
2. **La charge $2+$** : l'atome a perdu $2$ électrons ; il lui en reste $4 - 2 = 2$ (figure).
3. **Vérifier** : charge $(4 - 2) \times e = +2e$ ; configuration $1s^2$, celle de l'hélium, le gaz noble le plus proche ($Z = 2$).

::: resultat
L'ion $\text{Be}^{2+}$ possède $2$ électrons.
:::

::: attention Erreur fréquente
Ajouter $2$ électrons à cause du signe « $2+$ » : un ion positif a **perdu** des électrons ; on trouverait $6$ au lieu de $2$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Prévoir la charge d'un ion",
        "partie": _P[1],
        "enonce": r"Associer chaque atome, repéré par son numéro atomique, à l'ion monoatomique qu'il forme.",
        "gauche": ["$Z = 12$", "$Z = 11$", "$Z = 8$", "$Z = 17$"],
        "droite": [
            "cation de charge $+2e$",
            "cation de charge $+e$",
            "anion de charge $-2e$",
            "anion de charge $-e$",
        ],
        "explication": r"""1. **Le gaz noble le plus proche** : le néon ($Z = 10$) pour $Z = 12$, $11$ et $8$ ; l'argon ($Z = 18$) pour $Z = 17$ (figure).
2. **L'écart** : $12 - 10 = 2$ et $11 - 10 = 1$ électrons à perdre ; $10 - 8 = 2$ et $18 - 17 = 1$ électrons à gagner.
3. **Écrire les ions** : $\text{Mg}^{2+}$ ($+2e$), $\text{Na}^{+}$ ($+e$), $\text{O}^{2-}$ ($-2e$) et $\text{Cl}^{-}$ ($-e$).

::: resultat
$Z = 12$ → $+2e$ ; $Z = 11$ → $+e$ ; $Z = 8$ → $-2e$ ; $Z = 17$ → $-e$.
:::

::: attention Erreur fréquente
Pour $Z = 17$, viser le néon et perdre $7$ électrons : l'argon est bien plus proche ; il suffit d'en gagner $1$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un antiacide",
        "partie": _P[1],
        "enonce": r"Certains médicaments contre les brûlures d'estomac contiennent de l'hydroxyde d'aluminium, un solide ionique formé d'ions aluminium $\text{Al}^{3+}$ et d'ions hydroxyde $\text{HO}^{-}$. Cocher les affirmations vraies.",
        "choix": [
            r"Sa formule est $\text{Al(OH)}_3$.",
            "Il faut deux ions hydroxyde pour un ion aluminium.",
            r"Dans $\text{Al(OH)}_3$, la charge totale vaut $+3e + 3 \times (-e) = 0$.",
            r"L'ion $\text{Al}^{3+}$ possède $13$ électrons.",
            r"Le nitrate d'aluminium, formé d'ions $\text{Al}^{3+}$ et $\text{NO}_3^{-}$, a pour formule $\text{Al(NO}_3)_3$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L'électroneutralité** : un ion $\text{Al}^{3+}$ ($+3e$) est compensé par trois ions $\text{HO}^{-}$ ($3 \times (-e)$) : $+3 - 3 = 0$ (vrai) ; deux ions hydroxyde ne suffiraient pas (faux) (figure).
2. **La formule** : cation en premier ; l'ion hydroxyde est répété trois fois, entre parenthèses : $\text{Al(OH)}_3$ (vrai). De même, trois ions nitrate $\text{NO}_3^{-}$ compensent un $\text{Al}^{3+}$ : $\text{Al(NO}_3)_3$ (vrai).
3. **L'ion aluminium** : l'atome ($Z = 13$) a perdu $3$ électrons ; il lui en reste $13 - 3 = 10$, et non $13$ (faux).

::: resultat
Vraies : la formule $\text{Al(OH)}_3$ ; la charge totale $+3e + 3 \times (-e) = 0$ ; la formule $\text{Al(NO}_3)_3$ du nitrate d'aluminium.
:::

::: attention Erreur fréquente
Oublier les parenthèses : $\text{AlOH}_3$ signifierait un seul oxygène et trois hydrogènes ; c'est le groupe $\text{OH}$ entier qui est répété trois fois.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : ions polyatomiques, solides et molécules
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ion polyatomique",
        "partie": _P[1],
        "enonce": r"Lequel de ces ions est un ion polyatomique ?",
        "choix": [r"$\text{NO}_3^{-}$", r"$\text{F}^{-}$", r"$\text{Mg}^{2+}$", r"$\text{O}^{2-}$"],
        "bonne": 0,
        "explication": r"""1. **La définition** : un ion polyatomique est un groupe de **plusieurs atomes** liés qui porte une charge.
2. **Compter les atomes** : $\text{NO}_3^{-}$ contient $1$ atome d'azote et $3$ atomes d'oxygène, soit $4$ atomes ; les trois autres ions ne contiennent qu'un atome (figure).
3. **Nommer** : $\text{NO}_3^{-}$ est l'ion nitrate ; $\text{F}^{-}$, $\text{Mg}^{2+}$ et $\text{O}^{2-}$ sont des ions monoatomiques.

::: resultat
L'ion nitrate $\text{NO}_3^{-}$ est polyatomique.
:::

::: attention Erreur fréquente
Prendre l'exposant « $2-$ » ou « $2+$ » pour un nombre d'atomes : il indique la charge ; seuls les indices et les symboles disent combien d'atomes forment l'ion.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La liaison covalente",
        "partie": _P[2],
        "enonce": r"Dans une liaison covalente, les deux électrons du doublet liant sont apportés par le même atome.",
        "reponse": False,
        "explication": r"""1. **La définition** : une liaison covalente est la mise en commun de deux électrons, **un apporté par chaque atome**.
2. **Un exemple** : dans $\text{HF}$, l'hydrogène apporte son unique électron et le fluor un de ses $7$ électrons de valence (figure).
3. **Le résultat** : le doublet liant appartient aux deux atomes : l'hydrogène obtient le duet et le fluor l'octet.

::: resultat
Faux : chaque atome apporte un électron au doublet liant.
:::

::: attention Erreur fréquente
Confondre liaison covalente et formation d'un ion : il n'y a ici ni électron gagné ni électron perdu, mais deux électrons partagés.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Électroneutralité",
        "partie": _P[1],
        "enonce": r"Le sulfate d'aluminium, utilisé pour clarifier l'eau des piscines, est formé d'ions $\text{Al}^{3+}$ et $\text{SO}_4^{2-}$. Combien d'ions sulfate faut-il associer à deux ions aluminium pour que le solide soit électriquement neutre ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["2", "1", "6", "4"],
        "tolerance": 0,
        "placeholder": "ions sulfate",
        "explication": r"""1. **Les charges positives** : deux ions $\text{Al}^{3+}$ apportent $2 \times (+3e) = +6e$.
2. **Les compenser** : chaque ion sulfate apporte $-2e$ ; il en faut $6 \div 2 = 3$ pour obtenir $-6e$ (figure).
3. **La formule** : $\text{Al}_2(\text{SO}_4)_3$ ; charge totale $+6e - 6e = 0$.

::: resultat
Il faut $3$ ions sulfate : $\text{Al}_2(\text{SO}_4)_3$.
:::

::: attention Erreur fréquente
Associer autant d'anions que de cations ($2$) : il faut égaler les **charges**, et non les nombres d'ions.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Méthode de Lewis",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes qui permettent d'établir le schéma de Lewis du chlorométhane $\text{CH}_3\text{Cl}$.",
        "etapes": [
            "Compter les électrons de valence : C $4$, H $1$, Cl $7$",
            "En déduire les liaisons de chaque atome : C $4$, H $1$, Cl $1$",
            "Placer le carbone au centre et le relier aux trois H et au Cl",
            "Ajouter $3$ doublets non liants sur l'atome de chlore",
            "Vérifier : $8$ électrons autour de C et de Cl, $2$ autour de chaque H",
        ],
        "explication": r"""1. **Compter, puis déduire** : avec $4$, $1$ et $7$ électrons de valence, il manque $4$ électrons au carbone, $1$ à l'hydrogène et $1$ au chlore pour le duet ou l'octet : ils forment $4$, $1$ et $1$ liaisons.
2. **Relier** : seul le carbone forme $4$ liaisons ; il se place au centre, lié aux trois hydrogènes et au chlore (figure).
3. **Compléter et vérifier** : le chlore garde $7 - 1 = 6$ électrons, soit $3$ doublets non liants ; on contrôle enfin $8$ électrons autour de C et de Cl et $2$ autour de chaque H.

::: resultat
Compter, déduire les liaisons, relier autour du carbone, ajouter les doublets non liants, vérifier.
:::

::: attention Erreur fréquente
Oublier les doublets non liants du chlore : il n'aurait alors que $2$ électrons autour de lui, loin de l'octet.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'eau oxygénée",
        "partie": _P[2],
        "enonce": r"L'eau oxygénée, utilisée pour désinfecter les plaies, contient des molécules de peroxyde d'hydrogène $\text{H}_2\text{O}_2$, dont les atomes sont enchaînés dans l'ordre H–O–O–H. Cocher les affirmations vraies.",
        "choix": [
            "La molécule compte $3$ doublets liants.",
            "Chaque atome d'oxygène porte $2$ doublets non liants.",
            "Les deux atomes d'oxygène sont unis par une liaison double.",
            "Le schéma de Lewis compte $7$ doublets en tout.",
            "Chaque atome d'hydrogène est entouré de $8$ électrons.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les liaisons** : chaque oxygène ($6$ électrons de valence) forme $2$ liaisons : une avec un hydrogène, une avec l'autre oxygène. D'où $3$ liaisons simples, H–O, O–O et O–H (vrai), et pas de liaison double (faux) (figure).
2. **Les doublets non liants** : chaque oxygène garde $6 - 2 = 4$ électrons, soit $2$ doublets non liants (vrai) ; en tout, $3 + 4 = 7$ doublets (vrai), soit $14$ électrons $= 2 \times 1 + 2 \times 6$.
3. **Vérifier** : $8$ électrons autour de chaque oxygène ; un hydrogène n'a qu'une liaison, donc $2$ électrons (duet), et non $8$ (faux).

::: resultat
Vraies : $3$ doublets liants ; $2$ doublets non liants sur chaque oxygène ; $7$ doublets en tout.
:::

::: attention Erreur fréquente
Appliquer l'octet à l'hydrogène : sa couche externe, $n = 1$, est pleine avec $2$ électrons (duet).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : énergie de liaison et Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Énergie de liaison",
        "partie": _P[3],
        "enonce": r"L'énergie de la liaison $\text{C–O}$ vaut environ $3{,}7$ eV. Qu'est-ce que cela signifie ?",
        "choix": [
            "Il faut fournir $3{,}7$ eV pour séparer les deux atomes liés.",
            "La rupture de cette liaison libère $3{,}7$ eV.",
            "Cette liaison met en commun $3{,}7$ électrons.",
            "Il faut fournir $3{,}7$ eV pour former cette liaison.",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : l'énergie de liaison est l'énergie qu'il faut **fournir** pour rompre la liaison, c'est-à-dire séparer les deux atomes (figure).
2. **Le sens inverse** : quand la liaison se forme, la même énergie, $3{,}7$ eV, est **libérée**.
3. **Écarter les autres** : une liaison simple met en commun $2$ électrons ; l'électronvolt est une unité d'énergie, pas un nombre d'électrons.

::: resultat
Il faut fournir $3{,}7$ eV pour rompre la liaison $\text{C–O}$.
:::

::: attention Erreur fréquente
Inverser les deux sens : rompre une liaison **demande** de l'énergie ; la former en **libère**.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Simple ou triple",
        "partie": _P[3],
        "enonce": r"Entre un atome de carbone et un atome d'azote, une liaison triple $\text{C}\equiv\text{N}$ est plus facile à rompre qu'une liaison simple $\text{C–N}$.",
        "reponse": False,
        "explication": r"""1. **La règle** : entre deux mêmes atomes, une liaison double est plus solide qu'une simple, et une triple encore plus.
2. **Les valeurs** : environ $3{,}2$ eV pour $\text{C–N}$ et $9{,}2$ eV pour $\text{C}\equiv\text{N}$ (figure).
3. **Conclure** : il faut près de trois fois plus d'énergie pour rompre la liaison triple ; elle est plus **difficile** à rompre.

::: resultat
Faux : la liaison triple $\text{C}\equiv\text{N}$ ($9{,}2$ eV) est bien plus difficile à rompre que $\text{C–N}$ ($3{,}2$ eV).
:::

::: attention Erreur fréquente
Croire qu'une liaison avec plus de traits est plus fragile : chaque trait est un doublet partagé de plus, qui renforce la liaison.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Séparer tous les atomes",
        "partie": _P[3],
        "enonce": r"Le schéma de Lewis du dioxyde de carbone est représenté ci-dessous. L'énergie d'une liaison double $\text{C=O}$ vaut $8{,}3$ eV. Calculer, en eV, l'énergie à fournir pour séparer les trois atomes d'une molécule de $\text{CO}_2$.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["16,6"],
        "acceptees": ["16,6"],
        "refusees": ["8,3", "33,2", "24,9", "4,15"],
        "tolerance": 0.05,
        "unite": "eV",
        "placeholder": "énergie",
        "explication": r"""1. **Repérer les liaisons** : le schéma $\text{O=C=O}$ compte **deux** liaisons doubles $\text{C=O}$ (figure).
2. **Additionner** : chaque liaison double se rompt avec $8{,}3$ eV ; pour les deux : $2 \times 8{,}3 = 16{,}6$ eV.
3. **Contrôler** : l'énergie d'une liaison double est donnée pour toute la liaison ; on ne la compte pas une fois par trait.

::: resultat
Il faut fournir $16{,}6$ eV pour séparer les trois atomes.
:::

::: attention Erreur fréquente
Compter quatre liaisons parce que le schéma montre quatre traits entre les atomes : on trouverait $33{,}2$ eV ; une liaison double est une seule liaison.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Électronvolts et joules",
        "partie": _P[3],
        "enonce": r"Sachant que $1$ eV $= 1{,}60 \times 10^{-19}$ J, associer chaque énergie à sa valeur en joules.",
        "gauche": ["$2{,}0$ eV", "$5{,}0$ eV", "$0{,}50$ eV", "$10$ eV"],
        "droite": [
            r"$3{,}2 \times 10^{-19}$ J",
            r"$8{,}0 \times 10^{-19}$ J",
            r"$8{,}0 \times 10^{-20}$ J",
            r"$1{,}6 \times 10^{-18}$ J",
        ],
        "explication": r"""1. **La méthode** : pour passer des eV aux joules, on multiplie par $1{,}60 \times 10^{-19}$ (figure).
2. **Les calculs** : $2{,}0 \times 1{,}60 = 3{,}2$ ; $5{,}0 \times 1{,}60 = 8{,}0$ ; $0{,}50 \times 1{,}60 = 0{,}80$ ; $10 \times 1{,}60 = 16$.
3. **Écrire en notation scientifique** : $0{,}80 \times 10^{-19} = 8{,}0 \times 10^{-20}$ J et $16 \times 10^{-19} = 1{,}6 \times 10^{-18}$ J.

::: resultat
$2{,}0$ eV → $3{,}2 \times 10^{-19}$ J ; $5{,}0$ eV → $8{,}0 \times 10^{-19}$ J ; $0{,}50$ eV → $8{,}0 \times 10^{-20}$ J ; $10$ eV → $1{,}6 \times 10^{-18}$ J.
:::

::: attention Erreur fréquente
Confondre $5{,}0$ eV et $0{,}50$ eV, qui donnent tous deux « $8{,}0$ » : seule la puissance de dix les distingue, $10^{-19}$ ou $10^{-20}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le duet dans le programme",
        "partie": _P[4],
        "enonce": r"""On complète le programme du cours pour traiter aussi l'hydrogène.

```python
atomes = {"H": 1, "C": 4, "N": 5,
          "O": 6, "Cl": 7}
for nom in atomes:
    v = atomes[nom]
    if nom == "H":
        cible = 2
    else:
        cible = 8
    liaisons = cible - v
    doublets = (v - liaisons) // 2
    print(nom, liaisons, doublets)
```

Cocher les affirmations vraies.""",
        "choix": [
            "Le programme affiche cinq lignes.",
            "Pour l'hydrogène, il affiche `H 1 0`.",
            "Sans le test `if`, avec toujours `cible = 8`, la ligne de l'hydrogène serait `H 7 -3`.",
            "La dernière ligne affichée est `Cl 7 3`.",
            "La variable `doublets` compte les doublets liants de l'atome.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Suivre la boucle** : cinq atomes, cinq lignes (vrai) : `H 1 0`, `C 4 0`, `N 3 1`, `O 2 2` et `Cl 1 3` (figure). Pour l'hydrogène, `cible = 2` : `2 - 1 = 1` liaison et `(1 - 1) // 2 = 0` doublet (vrai).
2. **Sans le test** : `liaisons = 8 - 1 = 7` et `doublets = (1 - 7) // 2 = -6 // 2 = -3` : la ligne serait `H 7 -3` (vrai), absurde : c'est pourquoi l'hydrogène suit la règle du duet.
3. **Les autres affirmations** : pour le chlore, `liaisons = 8 - 7 = 1`, la ligne est `Cl 1 3`, et non `Cl 7 3` (faux) ; `doublets` regroupe par deux les électrons qui ne servent pas aux liaisons : ce sont les doublets **non liants** (faux).

::: resultat
Vraies : cinq lignes affichées ; la ligne `H 1 0` ; la ligne `H 7 -3` sans le test.
:::

::: attention Erreur fréquente
Confondre `liaisons` et le nombre d'électrons de valence `v` : le chlore a $7$ électrons de valence, mais ne forme qu'$1$ liaison.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Gaz nobles et ions monoatomiques",
        "intro": "Duet et octet, charge et composition d'un ion, formule d'un solide ionique.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Solides ioniques et molécules",
        "intro": "Ions polyatomiques, électroneutralité, liaison covalente et schémas de Lewis.",
        "duree": 7,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Énergie de liaison et Python",
        "intro": "Rompre ou former une liaison, électronvolts et joules, un programme qui compte les liaisons.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
