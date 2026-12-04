# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Le modèle de l'atome » (physique-chimie Seconde, notion 501).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à VI du cours (cours_503.txt) ; quiz _P[0:2], _P[2:4], _P[4:6].
Données différentes du cours, des exercices et de la fiche : phosphore 31 ; noyau de charge 2,88e-18 C (argon) ;
ordres de grandeur ; bore 11 (1,0 g, bille de 1 cm) ; soufre 32, 34 et 36, argon 36 ; ion magnésium ; azote
(5 électrons de valence) ; sous-couches du soufre ; atome X en 3p1 (aluminium) ; colonne 17 ; période et famille ;
case (période 2, colonne 17) ; quatre configurations et leurs familles ; programme de configuration pour Z = 12.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_501", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 501,
    "titre": "Le modèle de l’atome",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : constitution, masse et taille
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nombre de neutrons",
        "partie": _P[0],
        "enonce": r"Le noyau d'un atome de phosphore est noté $^{31}_{15}\text{P}$. Combien contient-il de neutrons ?",
        "choix": ["$16$", "$15$", "$31$", "$46$"],
        "bonne": 0,
        "explication": r"""1. **Lire l'écriture** : en haut, $A = 31$ nucléons ; en bas, $Z = 15$ protons.
2. **Les neutrons** : ce sont les nucléons qui ne sont pas des protons : $N = A - Z$ (figure).
3. **Le calcul** : $N = 31 - 15 = 16$ neutrons.

::: resultat
Le noyau contient $16$ neutrons.
:::

::: attention Erreur fréquente
Additionner $A$ et $Z$ ($46$) ou prendre $A$ pour le nombre de neutrons : $A$ compte déjà tous les nucléons, protons compris.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Charge du noyau",
        "partie": _P[0],
        "enonce": r"Le noyau d'un atome est électriquement neutre.",
        "reponse": False,
        "explication": r"""1. **Les charges du noyau** : il contient $Z$ protons, de charge $+e$, et des neutrons, de charge nulle ; sa charge vaut $+Ze$, elle est positive.
2. **Les électrons** : les $Z$ électrons du cortège portent en tout la charge $-Ze$ (figure).
3. **Conclure** : c'est l'**atome** qui est neutre, $+Ze - Ze = 0$ ; son noyau, lui, est chargé positivement.

::: resultat
Faux : le noyau est chargé positivement ; c'est l'atome entier qui est neutre.
:::

::: attention Erreur fréquente
Confondre noyau et atome : la neutralité vient de la compensation entre le noyau ($+Ze$) et les électrons ($-Ze$).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Numéro atomique et charge",
        "partie": _P[0],
        "enonce": r"Le noyau d'un atome porte une charge électrique $q = 2{,}88 \times 10^{-18}$ C. Sachant que $e = 1{,}60 \times 10^{-19}$ C, calculer son numéro atomique $Z$.",
        "nature": "nombre",
        "reponses": ["18"],
        "acceptees": ["18"],
        "refusees": ["1,8", "180", "4,6", "0,056", "36"],
        "tolerance": 0,
        "placeholder": "numéro atomique Z",
        "explication": r"""1. **La relation** : le noyau contient $Z$ protons de charge $e$ chacun, donc $q = Z \times e$ et $Z = \dfrac{q}{e}$.
2. **Le calcul** : $Z = \dfrac{2{,}88 \times 10^{-18}}{1{,}60 \times 10^{-19}} = 1{,}8 \times 10^{1} = 18$ (figure).
3. **Interpréter** : $Z = 18$, c'est l'argon ; l'atome possède aussi $18$ électrons.

::: resultat
$Z = 18$ : c'est un atome d'argon.
:::

::: attention Erreur fréquente
Mal diviser les puissances de $10$ : $\dfrac{10^{-18}}{10^{-19}} = 10^{1}$ ; on obtient $1{,}8 \times 10 = 18$, et non $1{,}8$ ni $180$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Ordres de grandeur",
        "partie": _P[1],
        "enonce": r"Associer chaque grandeur à sa valeur.",
        "gauche": [
            "le rayon d'un atome",
            "le rayon d'un noyau",
            "la masse d'un nucléon",
            "la masse d'un électron",
        ],
        "droite": [
            "environ $10^{-10}$ m",
            "environ $10^{-15}$ m",
            "$1{,}67 \\times 10^{-27}$ kg",
            "$9{,}11 \\times 10^{-31}$ kg",
        ],
        "explication": r"""1. **Les tailles** : un atome mesure environ $10^{-10}$ m de rayon ; son noyau, environ $10^{-15}$ m, est $10^{5}$ fois plus petit (figure).
2. **Les masses** : un nucléon (proton ou neutron) a une masse de $1{,}67 \times 10^{-27}$ kg ; un électron, $9{,}11 \times 10^{-31}$ kg.
3. **Contrôle** : l'électron est environ $1\,800$ fois plus léger qu'un nucléon, et $10^{-31}$ est bien beaucoup plus petit que $10^{-27}$.

::: resultat
Atome : $10^{-10}$ m ; noyau : $10^{-15}$ m ; nucléon : $1{,}67 \times 10^{-27}$ kg ; électron : $9{,}11 \times 10^{-31}$ kg.
:::

::: attention Erreur fréquente
Inverser les tailles de l'atome et du noyau en comparant les exposants : $10^{-15}$ est **plus petit** que $10^{-10}$, car l'exposant négatif est plus grand en valeur absolue.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'atome de bore 11",
        "partie": _P[1],
        "enonce": r"On étudie l'atome de bore $^{11}_{5}\text{B}$. Données : $m_{\text{n}} = 1{,}67 \times 10^{-27}$ kg ; $m_{\text{e}} = 9{,}11 \times 10^{-31}$ kg. Cocher les affirmations vraies.",
        "choix": [
            "Son noyau contient $5$ protons et $6$ neutrons.",
            "La masse de l'atome vaut environ $1{,}84 \\times 10^{-26}$ kg.",
            "Ses $5$ électrons représentent environ la moitié de la masse de l'atome.",
            "Un échantillon de $1{,}0$ g de bore 11 contient environ $5{,}4 \\times 10^{22}$ atomes.",
            "Si son noyau avait la taille d'une bille de $1$ cm, l'atome serait $10$ fois plus grand.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Composition et masse** : $Z = 5$ protons, $N = 11 - 5 = 6$ neutrons (vrai) ; $m \approx 11 \times 1{,}67 \times 10^{-27} = 1{,}84 \times 10^{-26}$ kg (vrai) ; les électrons pèsent $5 \times 9{,}11 \times 10^{-31} = 4{,}6 \times 10^{-30}$ kg, environ $4\,000$ fois moins que le noyau (faux) (figure).
2. **Compter les atomes** : $1{,}0$ g $= 1{,}0 \times 10^{-3}$ kg, donc $N = \dfrac{1{,}0 \times 10^{-3}}{1{,}84 \times 10^{-26}} \approx 5{,}4 \times 10^{22}$ atomes (vrai).
3. **La taille** : l'atome est environ $10^{5}$ fois plus grand que son noyau ; avec une bille de $1$ cm, il ferait environ $100\,000$ cm, soit $1$ km, et non $10$ cm (faux).

::: resultat
Vraies : $5$ protons et $6$ neutrons ; une masse d'environ $1{,}84 \times 10^{-26}$ kg ; environ $5{,}4 \times 10^{22}$ atomes dans $1{,}0$ g.
:::

::: attention Erreur fréquente
Croire que les électrons pèsent autant que le noyau parce qu'ils sont aussi nombreux que les protons : chaque électron est environ $1\,800$ fois plus léger qu'un nucléon.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : élément chimique et cortège électronique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître des isotopes",
        "partie": _P[2],
        "enonce": r"Quels noyaux sont des isotopes ?",
        "choix": [
            "$^{32}_{16}\\text{S}$ et $^{34}_{16}\\text{S}$",
            "$^{36}_{16}\\text{S}$ et $^{36}_{18}\\text{Ar}$",
            "$^{23}_{11}\\text{Na}$ et $^{24}_{12}\\text{Mg}$",
            "$^{12}_{6}\\text{C}$ et $^{24}_{12}\\text{Mg}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Le critère** : des isotopes ont le même numéro atomique $Z$ et des nombres de masse $A$ différents.
2. **Les deux soufres** : $Z = 16$ pour les deux, avec $A = 32$ et $A = 34$, soit $16$ et $18$ neutrons : ce sont des isotopes (figure).
3. **Les autres paires** : soufre 36 et argon 36 ont le même $A$ mais des $Z$ différents ; sodium 23 et magnésium 24 ont le même nombre de neutrons ($12$) mais des $Z$ différents ; carbone 12 et magnésium 24 n'ont rien en commun.

::: resultat
$^{32}_{16}\text{S}$ et $^{34}_{16}\text{S}$ sont des isotopes.
:::

::: attention Erreur fréquente
Choisir deux noyaux de même nombre de masse $A$ : ce qui définit l'élément, et donc des isotopes, c'est le même $Z$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ion et élément",
        "partie": _P[2],
        "enonce": r"L'ion magnésium $\text{Mg}^{2+}$ et l'atome de magnésium $\text{Mg}$ appartiennent au même élément chimique.",
        "reponse": True,
        "explication": r"""1. **L'atome** : le magnésium a $Z = 12$ : $12$ protons et $12$ électrons.
2. **L'ion** : $\text{Mg}^{2+}$ a perdu $2$ électrons ; il garde ses $12$ protons et n'a plus que $10$ électrons (figure).
3. **Conclure** : l'élément est défini par le nombre de protons, $Z = 12$, inchangé : c'est toujours l'élément magnésium.

::: resultat
Vrai : l'atome et l'ion ont le même numéro atomique, $Z = 12$.
:::

::: attention Erreur fréquente
Penser qu'en perdant des électrons l'atome change d'élément : seul un changement du nombre de **protons** changerait l'élément, ce qui n'arrive pas dans une transformation chimique.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Électrons de valence",
        "partie": _P[3],
        "enonce": r"Combien l'atome de bore ($Z = 5$) possède-t-il d'électrons de valence ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["1", "5", "2", "11"],
        "tolerance": 0,
        "placeholder": "électrons de valence",
        "explication": r"""1. **La configuration** : $5$ électrons, $2$ dans $1s$, $2$ dans $2s$ et $1$ dans $2p$ : $1s^2\,2s^2\,2p^1$.
2. **La couche externe** : c'est la couche $n = 2$, qui regroupe $2s$ et $2p$ (figure).
3. **Compter** : $2 + 1 = 3$ électrons de valence.

::: resultat
L'atome de bore a $3$ électrons de valence.
:::

::: attention Erreur fréquente
Ne compter que l'électron de la dernière sous-couche $2p$ : la couche externe comprend aussi $2s$, soit $3$ électrons et non $1$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ordre de remplissage",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre de remplissage les sous-couches de la configuration électronique du soufre ($Z = 16$).",
        "etapes": [
            "$1s^2$",
            "$2s^2$",
            "$2p^6$",
            "$3s^2$",
            "$3p^4$",
        ],
        "explication": r"""1. **L'ordre** : à l'état fondamental, on remplit $1s$, $2s$, $2p$, $3s$ puis $3p$, en passant à la suivante seulement quand la précédente est pleine.
2. **Remplir** : $2$ électrons dans $1s$, $2$ dans $2s$, $6$ dans $2p$, $2$ dans $3s$ ; il reste $16 - 12 = 4$ électrons pour $3p$ (figure).
3. **Vérifier** : $2 + 2 + 6 + 2 + 4 = 16$.

::: resultat
$1s^2\,2s^2\,2p^6\,3s^2\,3p^4$.
:::

::: attention Erreur fréquente
Commencer $3p$ avant d'avoir rempli $3s$, ou mettre plus de $6$ électrons dans une sous-couche $p$ : chaque sous-couche se remplit à son tour, dans la limite de ses places.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Analyser une configuration",
        "partie": _P[3],
        "enonce": r"Un atome X a pour configuration électronique $1s^2\,2s^2\,2p^6\,3s^2\,3p^1$. Cocher les affirmations vraies.",
        "choix": [
            "Son numéro atomique vaut $Z = 13$.",
            "Il possède $1$ électron de valence.",
            "Sa couche externe est la couche $n = 3$.",
            "Sa sous-couche $2p$ est pleine.",
            "On pourrait aussi écrire $1s^2\\,2s^2\\,2p^6\\,3p^3$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le numéro atomique** : la somme des exposants donne le nombre d'électrons : $2 + 2 + 6 + 2 + 1 = 13$, donc $Z = 13$ (vrai) ; c'est l'aluminium.
2. **La couche externe** : la plus grande valeur de $n$ est $3$ (vrai) ; elle porte $2 + 1 = 3$ électrons de valence, et non $1$ (faux) (figure).
3. **Les sous-couches** : $2p^6$ contient les $6$ électrons possibles, elle est pleine (vrai) ; écrire $3p^3$ sans remplir $3s$ ne respecte pas l'ordre de remplissage (faux).

::: resultat
Vraies : $Z = 13$ ; la couche externe est la couche $n = 3$ ; la sous-couche $2p$ est pleine.
:::

::: attention Erreur fréquente
Prendre l'exposant de la dernière sous-couche pour le nombre d'électrons de valence : il faut additionner tous les électrons de la couche externe, ici $3s^2$ et $3p^1$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : tableau périodique et Python
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Colonne et électrons de valence",
        "partie": _P[4],
        "enonce": r"Dans quelle colonne du tableau périodique se trouve un élément dont la couche externe porte $7$ électrons ?",
        "choix": ["la colonne $17$", "la colonne $7$", "la colonne $1$", "la colonne $18$"],
        "bonne": 0,
        "explication": r"""1. **La règle** : $1$ ou $2$ électrons de valence donnent les colonnes $1$ ou $2$ ; de $3$ à $8$, la colonne vaut ce nombre plus $10$.
2. **Le calcul** : $7 + 10 = 17$ (figure).
3. **La famille** : la colonne $17$ est celle des halogènes, comme le fluor et le chlore.

::: resultat
L'élément est dans la colonne $17$.
:::

::: attention Erreur fréquente
Répondre « colonne $7$ » : dans les trois premières périodes, les colonnes sont numérotées $1$, $2$, puis $13$ à $18$ ; il n'y a pas de colonne $7$ représentée.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Période ou famille",
        "partie": _P[4],
        "enonce": r"Les éléments d'une même période (ligne) du tableau ont des propriétés chimiques voisines.",
        "reponse": False,
        "explication": r"""1. **Une période** : ses éléments ont la même couche externe $n$, mais des nombres d'électrons de valence différents, de $1$ à $8$.
2. **Une colonne** : ses éléments ont le même nombre d'électrons de valence ; ce sont eux qui forment une famille chimique (figure).
3. **Conclure** : les propriétés chimiques voisines se lisent dans une même **colonne**, pas dans une même ligne ; le sodium et le chlore, dans la même période, sont très différents.

::: resultat
Faux : ce sont les éléments d'une même colonne qui ont des propriétés voisines.
:::

::: attention Erreur fréquente
Confondre période et colonne : la période donne le numéro de la couche externe ; la colonne, le nombre d'électrons de valence, qui fixe les propriétés chimiques.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Retrouver un élément",
        "partie": _P[4],
        "enonce": r"Un élément est situé dans la deuxième période et la colonne $17$. Quel est son numéro atomique $Z$ ?",
        "nature": "nombre",
        "reponses": ["9"],
        "acceptees": ["9"],
        "refusees": ["17", "7", "10", "8", "27"],
        "tolerance": 0,
        "placeholder": "numéro atomique Z",
        "explication": r"""1. **La couche externe** : deuxième période, donc $n = 2$ ; colonne $17$, donc $17 - 10 = 7$ électrons de valence : $2s^2\,2p^5$.
2. **La configuration complète** : on ajoute la couche $n = 1$, pleine : $1s^2\,2s^2\,2p^5$ (figure).
3. **Compter** : $2 + 2 + 5 = 9$ électrons, donc $Z = 9$ : c'est le fluor.

::: resultat
$Z = 9$ : c'est le fluor.
:::

::: attention Erreur fréquente
Oublier les $2$ électrons de la couche $n = 1$ et répondre $Z = 7$ : la configuration complète contient toutes les couches, pas seulement la couche externe.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Configurations et colonnes",
        "partie": _P[4],
        "enonce": r"Associer chaque configuration électronique à la colonne de l'élément dans le tableau périodique.",
        "gauche": [
            "$1s^2\\,2s^2\\,2p^6\\,3s^2\\,3p^4$",
            "$1s^2\\,2s^2\\,2p^1$",
            "$1s^2\\,2s^2\\,2p^3$",
            "$1s^2\\,2s^2\\,2p^2$",
        ],
        "droite": [
            "colonne $16$",
            "colonne $13$",
            "colonne $15$",
            "colonne $14$",
        ],
        "explication": r"""1. **Repérer la couche externe** : $n = 3$ avec $2 + 4 = 6$ électrons ($3s^2\,3p^4$) ; puis $n = 2$ avec $2 + 1 = 3$, $2 + 3 = 5$ et $2 + 2 = 4$ électrons ($2s$ et $2p$).
2. **En déduire la colonne** : de $3$ à $8$ électrons de valence, la colonne vaut ce nombre plus $10$ : $6 + 10 = 16$, $3 + 10 = 13$, $5 + 10 = 15$ et $4 + 10 = 14$ (figure).
3. **Contrôler avec $Z$** : la somme des exposants donne $Z = 16$ (soufre), $5$ (bore), $7$ (azote) et $6$ (carbone), dont les cases sont bien dans ces colonnes.

::: resultat
$3p^4$ → colonne $16$ ; $2p^1$ → colonne $13$ ; $2p^3$ → colonne $15$ ; $2p^2$ → colonne $14$.
:::

::: attention Erreur fréquente
Ne compter que les électrons de la sous-couche $p$ : avec $2p^1$, on trouverait $1$ électron et la colonne $1$ ; il faut ajouter les $2$ électrons de $2s$, soit $3$ électrons et la colonne $13$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La configuration avec Python",
        "partie": _P[5],
        "enonce": r"""On considère le programme suivant.

```python
s = ["1s", "2s", "2p", "3s", "3p"]
places = [2, 2, 6, 2, 6]
Z = 12
conf = []
for i in range(5):
    n = min(Z, places[i])
    if n > 0:
        conf.append(s[i] + str(n))
    Z = Z - n
print(" ".join(conf))
print(len(conf))
```

Cocher les affirmations vraies.""",
        "choix": [
            "Le nombre `4` affiché sur la deuxième ligne est le nombre d'électrons de valence.",
            "La première ligne affichée est `1s2 2s2 2p6 3s2`.",
            "Avec `Z = 20`, le programme placerait les $20$ électrons dans les cinq sous-couches.",
            "À la fin du programme, la variable `Z` vaut `0`.",
            "Pour la sous-couche `3p`, `n` vaut `0` : rien n'est ajouté à la liste `conf`.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Suivre la boucle** : `Z` vaut $12$, puis $10$, $8$, $2$ et $0$ ; on place $2$, $2$, $6$, $2$ électrons, puis `n = min(0, 6) = 0` pour `3p`, qui n'est pas ajoutée (vrai) ; à la fin, `Z` vaut `0` (vrai) (figure).
2. **Les affichages** : la première ligne est `1s2 2s2 2p6 3s2` (vrai) ; la seconde, `4`, est le nombre de sous-couches occupées ; le magnésium n'a que $2$ électrons de valence, ceux de $3s$ (faux).
3. **La limite** : les cinq sous-couches n'offrent que $2 + 2 + 6 + 2 + 6 = 18$ places ; avec `Z = 20`, il resterait $2$ électrons non placés (faux) : le programme ne vaut que pour $Z \leqslant 18$.

::: resultat
Vraies : la première ligne affichée est `1s2 2s2 2p6 3s2` ; `Z` vaut `0` à la fin ; pour `3p`, `n` vaut `0` et rien n'est ajouté.
:::

::: attention Erreur fréquente
Confondre le nombre de sous-couches occupées (`len(conf)`) et le nombre d'électrons de valence : ces derniers se comptent sur la seule couche externe, ici $3s^2$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Constitution, masse et taille de l'atome",
        "intro": "Écriture conventionnelle, charge du noyau, ordres de grandeur, masse d'un atome et structure lacunaire.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Élément chimique et cortège électronique",
        "intro": "Isotopes, ions, configurations électroniques et électrons de valence.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Tableau périodique et configuration avec Python",
        "intro": "Période, colonne, familles chimiques et un programme qui écrit une configuration.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
