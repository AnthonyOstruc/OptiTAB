# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Schémas de Lewis, géométrie et polarité » (physique-chimie Première, notion 483).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (chaque schéma de Lewis contrôlé atome par atome : total
d'électrons, duet / octet, charge portée ; géométries déduites du nombre de directions ; polarités recalculées par la
somme vectorielle des liaisons polarisées dans l'espace ; programme Python exécuté).
Parties = sections I à IV du cours (cours_485.txt).
Espèces différentes du cours et des exercices : HF, SiH4, N2H4, C2H2, CS2, OF2, NCl3, NH2⁻, NF3, COCl2, HOCl, CH3NH2,
CF4, CHF3, F2 ; liaison S–H ; épreuve : l'eau oxygénée H2O2 et l'ion HO2⁻.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_483", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 483,
    "titre": "Schémas de Lewis, géométrie et polarité",
    "parties": [
        "Électrons de valence et liaison covalente",
        "Schémas de Lewis des molécules et des ions",
        "Géométrie des molécules",
        "Électronégativité et polarité",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : valence et schémas de Lewis
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le fluor",
        "partie": _P[0],
        "enonce": r"Le fluor F est dans la même colonne que le chlore (figure). Dans la molécule de fluorure d'hydrogène $\ce{HF}$, l'atome de fluor :",
        "figure": "a1_enonce",
        "choix": [
            "forme 1 liaison et porte 3 doublets non liants",
            "forme 1 liaison et porte 2 doublets non liants",
            "forme 7 liaisons, une par électron de valence",
            "forme 2 liaisons et porte 2 doublets non liants",
        ],
        "bonne": 0,
        "explication": r"""1. **Électrons de valence** : colonne 17, comme le chlore : $7$ électrons de valence.
2. **Liaisons** : il en manque $1$ pour l'octet : le fluor forme $1$ liaison.
3. **Doublets non liants** : il reste $7 - 1 = 6$ électrons, soit $3$ doublets non liants ; total $2 + 6 = 8$ électrons (figure).

::: resultat
Le fluor forme **1 liaison** et porte **3 doublets non liants**.
:::

::: attention Erreur fréquente
Faire une liaison par électron de valence : un atome forme autant de liaisons qu'il lui **manque** d'électrons pour l'octet.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le silane",
        "partie": _P[0],
        "enonce": r"Le silicium Si est placé sous le carbone (figure). Dans le silane $\ce{SiH4}$, l'atome de silicium respecte la règle de l'octet et chaque atome d'hydrogène celle du duet.",
        "figure": "a1_enonce",
        "reponse": True,
        "explication": r"""1. **Silicium** : même colonne que le carbone, $4$ électrons de valence ; il forme $4$ liaisons Si–H.
2. **Autour du silicium** : $4$ doublets liants, soit $8$ électrons : octet respecté.
3. **Autour de chaque hydrogène** : $1$ doublet liant, soit $2$ électrons : duet respecté (figure).

::: resultat
Vrai : $\ce{SiH4}$ est construit comme le méthane $\ce{CH4}$.
:::

::: attention Erreur fréquente
Compter un seul électron par liaison autour du silicium ($4$ au lieu de $8$) : pour l'octet, chaque doublet liant compte pour **deux** électrons.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les doublets",
        "partie": _P[1],
        "enonce": r"Dans l'hydrazine $\ce{N2H4}$, les deux atomes d'azote sont liés entre eux et chacun porte deux atomes d'hydrogène. Combien de doublets, liants et non liants, compte son schéma de Lewis ?",
        "nature": "nombre",
        "reponses": ["7"],
        "acceptees": ["7", "14/2"],
        "refusees": ["14", "5", "2", "9", "6"],
        "tolerance": 0,
        "unite": "doublets",
        "placeholder": "nombre de doublets",
        "explication": r"""1. **Électrons de valence** : $2 \times 5 + 4 \times 1 = 14$, soit $\dfrac{14}{2} = 7$ doublets.
2. **Doublets liants** : une liaison N–N et quatre liaisons N–H : $5$ doublets liants.
3. **Doublets non liants** : il en reste $7 - 5 = 2$, un sur chaque azote, qui atteint ainsi $3 \times 2 + 2 = 8$ électrons (figure).

::: resultat
Le schéma compte $7$ doublets : $5$ liants et $2$ non liants.
:::

::: attention Erreur fréquente
Répondre $14$ : c'est le nombre d'**électrons** de valence ; un doublet en contient deux.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Liaisons multiples et doublets",
        "partie": _P[1],
        "enonce": r"Associer chaque molécule à une particularité de son schéma de Lewis.",
        "gauche": [
            r"éthyne $\ce{C2H2}$ (atomes enchaînés H, C, C, H)",
            r"sulfure de carbone $\ce{CS2}$ (carbone central)",
            r"difluorure d'oxygène $\ce{OF2}$ (oxygène central)",
            r"trichlorure d'azote $\ce{NCl3}$ (azote central)",
        ],
        "droite": [
            "une liaison triple entre les deux carbones",
            "deux doubles liaisons",
            "deux doublets non liants sur l'atome central",
            "un seul doublet non liant sur l'atome central",
        ],
        "explication": r"""1. **$\ce{C2H2}$** : chaque carbone est lié à un seul hydrogène ; pour former $4$ liaisons, les deux carbones partagent **trois** doublets.
2. **$\ce{CS2}$** : le soufre, dans la colonne de l'oxygène, forme $2$ liaisons ; comme dans $\ce{CO2}$, on obtient deux **doubles** liaisons.
3. **$\ce{OF2}$** : l'oxygène forme $2$ liaisons simples et garde **deux** doublets non liants.
4. **$\ce{NCl3}$** : l'azote forme $3$ liaisons simples et garde **un** doublet non liant (figure).

::: resultat
$\ce{C2H2}$ : liaison triple ; $\ce{CS2}$ : deux doubles liaisons ; $\ce{OF2}$ : deux doublets non liants sur O ; $\ce{NCl3}$ : un doublet non liant sur N.
:::

::: attention Erreur fréquente
Écrire H–C–C–H avec des liaisons simples : chaque carbone n'aurait que $2$ liaisons, soit $4$ électrons au lieu de $8$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'ion amidure",
        "partie": _P[1],
        "enonce": r"L'ion amidure $\ce{NH2-}$ est formé d'un atome d'azote central lié à deux atomes d'hydrogène. Quelles affirmations sur son schéma de Lewis sont justes ?",
        "choix": [
            r"L'ion compte $8$ électrons de valence",
            r"L'azote porte un seul doublet non liant",
            r"Le schéma compte $4$ doublets, dont $2$ liants",
            r"La charge $-$ est portée par l'azote",
            r"L'azote n'est entouré que de $6$ électrons : il présente une lacune",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Électrons** : $5 + 2 \times 1 + 1 = 8$ (on **ajoute** un électron pour la charge $-$) : juste.
2. **Doublets** : $8 / 2 = 4$ doublets ; $2$ liants (N–H), donc $2$ non liants, tous deux sur l'azote : « un seul » est faux, « $4$ dont $2$ liants » est juste.
3. **Charge** : l'azote compte $2 \times 1 + 2 \times 2 = 6$ électrons au lieu de $5$ : il porte la charge $-$ : juste (figure).
4. **Octet** : autour de l'azote, $4$ doublets, soit $8$ électrons : pas de lacune : faux.

::: resultat
Justes : $8$ électrons de valence ; $4$ doublets dont $2$ liants ; charge $-$ sur l'azote.
:::

::: attention Erreur fréquente
Retirer un électron pour une charge négative ($5 + 2 - 1 = 6$) : une charge $-$ signale un électron **en plus**.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : schémas de Lewis et géométrie
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le trifluorure d'azote",
        "partie": _P[2],
        "enonce": r"Dans le trifluorure d'azote $\ce{NF3}$, l'azote central forme trois liaisons N–F et porte un doublet non liant. La géométrie de la molécule est :",
        "choix": ["pyramidale", "tétraédrique", "coudée", "linéaire"],
        "bonne": 0,
        "explication": r"""1. **Directions** : $3$ liaisons et $1$ doublet non liant : $4$ directions autour de l'azote, vers les sommets d'un tétraèdre.
2. **Atomes** : trois sommets sont occupés par des atomes de fluor, le quatrième par le doublet non liant.
3. **Forme** : en ne regardant que les atomes, on obtient une pyramide de sommet N (figure).

::: resultat
$\ce{NF3}$ est **pyramidale**, comme l'ammoniac.
:::

::: attention Erreur fréquente
Répondre « tétraédrique » : le doublet non liant oriente les liaisons, mais la forme se décrit avec les **atomes** seulement.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'éthyne",
        "partie": _P[2],
        "enonce": r"La molécule d'éthyne H–C≡C–H est coudée, comme la molécule d'eau.",
        "reponse": False,
        "explication": r"""1. **Autour de chaque carbone** : une liaison simple C–H et une liaison triple C≡C, sans doublet non liant.
2. **Directions** : une liaison triple compte pour une seule direction : $2$ directions, opposées.
3. **Forme** : angle de $180°$ autour de chaque carbone : les quatre atomes sont alignés (figure).

::: resultat
Faux : l'éthyne est **linéaire**.
:::

::: attention Erreur fréquente
Compter trois directions pour une liaison triple : une liaison multiple, quel que soit son ordre, compte pour **une** direction.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le phosgène",
        "partie": _P[1],
        "enonce": r"Le phosgène $\ce{COCl2}$, gaz très toxique, a un atome de carbone central lié à l'atome d'oxygène et aux deux atomes de chlore. Combien de doublets non liants compte son schéma de Lewis ?",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["12", "4", "6", "9", "24"],
        "tolerance": 0,
        "unite": "doublets non liants",
        "placeholder": "nombre",
        "explication": r"""1. **Électrons de valence** : $4 + 6 + 2 \times 7 = 24$, soit $12$ doublets.
2. **Doublets liants** : le carbone forme $4$ liaisons : une double avec O, une simple avec chaque Cl : $4$ doublets liants.
3. **Doublets non liants** : $12 - 4 = 8$ : $2$ sur l'oxygène et $3$ sur chaque chlore (figure).

::: resultat
Le phosgène compte $8$ doublets non liants.
:::

::: attention Erreur fréquente
Mettre des liaisons simples partout : le carbone n'aurait que $3$ liaisons, soit $6$ électrons ; il faut une **double** liaison C=O.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "De Lewis à la géométrie",
        "partie": _P[2],
        "enonce": r"On cherche la géométrie de l'acide hypochloreux $\ce{HOCl}$ (oxygène central). Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Compter les électrons de valence : $1 + 6 + 7 = 14$, soit $7$ doublets",
            "Relier les atomes : H–O–Cl, deux liaisons simples",
            r"Compléter : $2$ doublets non liants sur O, $3$ sur Cl",
            r"Compter les directions autour de l'oxygène : $4$",
            "Décrire la forme avec les seuls atomes : coudée",
        ],
        "explication": r"""1. **Compter** : $14$ électrons, $7$ doublets.
2. **Relier** : l'oxygène, central, est lié à H et à Cl.
3. **Compléter** : $2$ liants ; il reste $5$ doublets : $2$ sur O (octet), $3$ sur Cl (octet).
4. **Directions** : autour de O, $2$ liaisons et $2$ doublets non liants : $4$ directions en tétraèdre.
5. **Forme** : deux directions seulement portent un atome : molécule coudée, comme l'eau (figure).

::: resultat
Électrons, liaisons, doublets non liants, directions autour de O, forme coudée.
:::

::: attention Erreur fréquente
Déduire la forme du schéma de Lewis dessiné à plat (« H–O–Cl en ligne ») : le schéma de Lewis n'est pas la forme ; il faut compter les **directions**.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La méthylamine",
        "partie": _P[2],
        "enonce": r"Dans la méthylamine $\ce{CH3NH2}$, le carbone est lié à trois atomes d'hydrogène et à l'azote, lui-même lié à deux atomes d'hydrogène. Quelles affirmations sont justes ?",
        "choix": [
            "L'azote ne porte aucun doublet non liant",
            r"Le carbone est entouré de $4$ directions de doublets",
            "Autour de l'azote, la géométrie est pyramidale",
            "La molécule est plane",
            r"Les angles autour du carbone valent environ $109{,}5°$",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Lewis** : $4 + 5 \times 1 + 5 = 14$ électrons, $7$ doublets ; $6$ liants (3 C–H, C–N, 2 N–H) : il reste $1$ doublet non liant, sur l'azote : l'affirmation « l'azote ne porte aucun doublet non liant » est fausse.
2. **Carbone** : $4$ liaisons simples : $4$ directions en tétraèdre, angles d'environ $109{,}5°$ : juste.
3. **Azote** : $3$ liaisons et $1$ doublet non liant : pyramidale, comme $\ce{NH3}$ : juste (figure).
4. **Plane ?** Deux centres en tétraèdre placent les atomes dans l'espace : faux.

::: resultat
Justes : $4$ directions autour du carbone ; pyramidale autour de l'azote ; angles d'environ $109{,}5°$ autour du carbone.
:::

::: attention Erreur fréquente
Croire la molécule plane parce que son schéma de Lewis est dessiné à plat : seule la représentation de Cram montre la forme dans l'espace.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : géométrie et polarité
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La liaison H–F",
        "partie": _P[3],
        "enonce": r"Données : $\chi(\mathrm{H}) = 2{,}20$ ; $\chi(\mathrm{F}) = 3{,}98$. La liaison H–F est :",
        "choix": [
            r"polarisée, avec $\delta-$ sur le fluor",
            r"polarisée, avec $\delta-$ sur l'hydrogène",
            r"non polarisée, car $\Delta\chi \lt 0{,}4$",
            "non polarisée, car c'est une liaison simple",
        ],
        "bonne": 0,
        "explication": r"""1. **Différence** : $\Delta\chi = 3{,}98 - 2{,}20 = 1{,}78 \geq 0{,}4$ : liaison polarisée.
2. **Doublet liant** : il est attiré par l'atome le plus électronégatif, le fluor.
3. **Charges partielles** : $\delta-$ sur F, $\delta+$ sur H (figure).

::: resultat
La liaison H–F est polarisée, avec $\delta-$ sur le fluor.
:::

::: attention Erreur fréquente
Placer $\delta-$ sur l'atome le moins électronégatif : la charge partielle négative va du côté qui **attire** le doublet.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "La liaison S–H",
        "partie": _P[3],
        "enonce": r"Données : $\chi(\mathrm{S}) = 2{,}58$ ; $\chi(\mathrm{H}) = 2{,}20$. Calculer la différence d'électronégativité $\Delta\chi$ de la liaison S–H.",
        "nature": "nombre",
        "reponses": ["0,38"],
        "acceptees": ["0,38", "2,58-2,20", "2,58-2,2"],
        "refusees": ["4,78", "0,4", "1,17", "0,04"],
        "tolerance": 0.005,
        "unite": "",
        "placeholder": "Δχ",
        "explication": r"""1. **Formule** : $\Delta\chi = |\chi(\mathrm{S}) - \chi(\mathrm{H})|$.
2. **Calcul** : $\Delta\chi = 2{,}58 - 2{,}20 = 0{,}38$.
3. **Critère** : $0{,}38 \lt 0{,}4$ : la liaison S–H est considérée comme non polarisée (figure).

::: resultat
$\Delta\chi = 0{,}38$ : la liaison S–H est considérée comme non polarisée.
:::

::: attention Erreur fréquente
Additionner les électronégativités ($4{,}78$) : c'est leur **différence** qui mesure la polarisation.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le difluorure d'oxygène",
        "partie": _P[2],
        "enonce": r"Données : $\chi(\mathrm{O}) = 3{,}44$ ; $\chi(\mathrm{F}) = 3{,}98$. Le difluorure d'oxygène $\ce{OF2}$, de géométrie coudée, est apolaire, car ses deux liaisons O–F sont identiques.",
        "reponse": False,
        "explication": r"""1. **Liaisons** : $\Delta\chi = 3{,}98 - 3{,}44 = 0{,}54 \geq 0{,}4$ : chaque liaison O–F est polarisée, $\delta-$ sur F.
2. **Barycentres** : $G_-$ est au milieu des deux fluors ; $G_+$ est sur l'oxygène.
3. **Géométrie** : la molécule est coudée : l'oxygène n'est pas au milieu des fluors ; $G_+$ et $G_-$ sont distincts (figure).

::: resultat
Faux : $\ce{OF2}$ est **polaire**.
:::

::: attention Erreur fréquente
Conclure « apolaire » parce que les liaisons sont identiques : les polarisations ne se compensent que si la molécule est **symétrique**, comme $\ce{CO2}$, linéaire.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Polaire ou apolaire ?",
        "partie": _P[3],
        "enonce": r"Données : $\chi(\mathrm{H}) = 2{,}20$ ; $\chi(\mathrm{C}) = 2{,}55$ ; $\chi(\mathrm{F}) = 3{,}98$. Associer chaque molécule (figure) à sa polarité.",
        "figure": "c4_enonce",
        "gauche": [r"$\ce{CF4}$", r"$\ce{CHF3}$", r"$\ce{HF}$", r"$\ce{F2}$"],
        "droite": [
            "apolaire : quatre liaisons polarisées identiques, en tétraèdre",
            "polaire : les sommets du tétraèdre ne sont pas tous identiques",
            "polaire : deux atomes différents, liaison polarisée",
            "apolaire : deux atomes identiques",
        ],
        "explication": r"""1. **$\ce{CF4}$** : quatre liaisons C–F polarisées ($\Delta\chi = 1{,}43$) vers les sommets d'un tétraèdre régulier : $G_-$ au centre, sur C, comme $G_+$ : apolaire.
2. **$\ce{CHF3}$** : C–H n'est pas polarisée ($0{,}35$) ; $G_-$ est au centre des trois fluors, hors du carbone : polaire.
3. **$\ce{HF}$** : liaison polarisée ($1{,}78$) entre deux atomes : $G_+$ sur H, $G_-$ sur F : polaire.
4. **$\ce{F2}$** : $\Delta\chi = 0$ : aucune liaison polarisée : apolaire (figure).

::: resultat
$\ce{CF4}$ et $\ce{F2}$ : apolaires ; $\ce{CHF3}$ et $\ce{HF}$ : polaires.
:::

::: attention Erreur fréquente
Croire qu'une forme tétraédrique rend toujours une molécule apolaire : il faut que ses quatre sommets portent des atomes **identiques**.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un programme sans valeur absolue",
        "partie": _P[3],
        "enonce": r"""Un élève écrit ce programme. Quelles affirmations sont justes ?

```python
chi = {'H': 2.20, 'Si': 1.90,
       'S': 2.58, 'F': 3.98}
paires = [('Si', 'H'), ('S', 'H'),
          ('H', 'F')]
for a, b in paires:
    d = round(chi[a] - chi[b], 2)
    print(a + '-' + b, d)
```""",
        "choix": [
            r"La première ligne affichée est `Si-H -0.3`",
            "Un résultat négatif signifie que le second atome de la paire est le plus électronégatif",
            "Le programme indique si chaque liaison est polarisée",
            "Parmi ces trois liaisons, seule la liaison H–F est polarisée",
            r"La liaison S–H est polarisée, car `d` y est positif",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Première paire** : $1{,}90 - 2{,}20 = -0{,}30$ ; `round` donne `-0.3` : juste.
2. **Signe** : `d` vaut $\chi_a - \chi_b$ ; il est négatif quand $b$ attire plus le doublet que $a$ : juste.
3. **Polarisation** : le programme n'affiche que `d` ; aucun test `d >= 0.4` n'est écrit : faux.
4. **Seuil** : $|d|$ vaut $0{,}30$, $0{,}38$ et $1{,}78$ : seule H–F dépasse $0{,}4$ : juste (figure).
5. **S–H** : `d` est positif, mais $0{,}38 \lt 0{,}4$ : non polarisée ; le signe indique le côté $\delta-$, pas la polarisation : faux.

::: resultat
Justes : l'affichage `Si-H -0.3` ; le sens du signe ; seule H–F est polarisée.
:::

::: attention Erreur fréquente
Comparer `d` à $0{,}4$ sans valeur absolue : la liaison H–F, avec `d = -1.78`, serait déclarée non polarisée ; il faut tester `abs(d) >= 0.4`.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Électrons de valence et schémas de Lewis",
        "intro": "Le fluor, le silane, compter les doublets, liaisons multiples, un ion négatif.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Du schéma de Lewis à la géométrie",
        "intro": "Une molécule pyramidale, une molécule linéaire, le phosgène, la méthode pas à pas, la méthylamine.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Géométrie, électronégativité et polarité",
        "intro": "Liaisons polarisées ou non, une molécule coudée, polaire ou apolaire, un programme Python.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
