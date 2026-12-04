# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Transformations nucléaires » (physique-chimie Seconde, notion 507).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à V du cours (cours_509.txt) ; quiz _P[0:2], _P[1:3], _P[3:5].
Données différentes du cours, des exercices et de la fiche : lithium 7 ; argon 40 et calcium 40 ; iode 131 (électron) ;
sodium 23, magnésium 24, cuivre 63 et 65 ; sodium 22 (positon) ; américium 241 ; fission du plutonium 239 (Xe 134,
Zr 103) ; réaction en chaîne maîtrisée ; He 3 + He 3 ; centrale ; propane ; fusion D + He 3 (2,9e-12 J) contre
combustion d'un atome de carbone (6,5e-19 J) ; bougie, magnésium, carbone 12 des étoiles ; programme sur les éléments.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_507", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 507,
    "titre": "Transformations nucléaires",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : noyaux, isotopes, désintégrations
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un noyau de lithium",
        "partie": _P[0],
        "enonce": r"Le schéma représente, nucléon par nucléon, un noyau de lithium. Quelle est son écriture symbolique ?",
        "figure": "a1_enonce",
        "choix": [
            r"${}^{7}_{3}\text{Li}$",
            r"${}^{3}_{7}\text{Li}$",
            r"${}^{4}_{3}\text{Li}$",
            r"${}^{7}_{4}\text{Li}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Compter les protons** : $3$ protons, en rouge : $Z = 3$ (figure).
2. **Compter les nucléons** : $3$ protons et $4$ neutrons, soit $A = 3 + 4 = 7$.
3. **Écrire** : le nombre de masse en haut, le nombre de charge en bas : ${}^{7}_{3}\text{Li}$.

::: resultat
${}^{7}_{3}\text{Li}$.
:::

::: attention Erreur fréquente
Écrire le nombre de neutrons à la place du nombre de masse (${}^{4}_{3}\text{Li}$) : $A$ compte tous les nucléons, protons compris.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Argon 40 et calcium 40",
        "partie": _P[0],
        "enonce": r"Les noyaux ${}^{40}_{18}\text{Ar}$ (argon 40) et ${}^{40}_{20}\text{Ca}$ (calcium 40) sont des isotopes, puisqu'ils ont le même nombre de masse.",
        "reponse": False,
        "explication": r"""1. **Lire les nombres de charge** : $18$ pour l'argon, $20$ pour le calcium (figure).
2. **Comparer** : les nombres de protons diffèrent, les nombres de neutrons aussi ($22$ et $20$).
3. **Conclure** : des isotopes ont le même $Z$ ; ces deux noyaux appartiennent à deux éléments différents.

::: resultat
Faux : l'argon 40 et le calcium 40 n'ont pas le même nombre de protons ; ce ne sont pas des isotopes.
:::

::: attention Erreur fréquente
Se fier au nombre de masse : deux isotopes ont au contraire le même $Z$ et des $A$ différents.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'iode 131",
        "partie": _P[1],
        "enonce": r"L'iode 131, ${}^{131}_{53}\text{I}$, utilisé pour soigner certaines maladies de la thyroïde, se désintègre en émettant un électron ${}^{0}_{-1}\text{e}$. Quel est le nombre de charge $Z$ du noyau formé ? Données : tellure $52$ ; iode $53$ ; xénon $54$.",
        "nature": "nombre",
        "reponses": ["54"],
        "acceptees": ["54"],
        "refusees": ["52", "53", "131"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "Z",
        "explication": r"""1. **Écrire la conservation du nombre de charge** : $53 = Z + (-1)$ (figure).
2. **Calculer** : $Z = 53 + 1 = 54$.
3. **Identifier** : $Z = 54$ est le xénon ; $A$ ne change pas ($131 = A + 0$) : le noyau formé est ${}^{131}_{54}\text{Xe}$.

::: resultat
$Z = 54$ : le noyau formé est le xénon 131.
:::

::: attention Erreur fréquente
Compter la charge de l'électron comme $+1$ : on trouverait $Z = 52$ ; l'électron a un nombre de charge $-1$, le noyau formé a donc un proton de plus.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Protons et neutrons",
        "partie": _P[0],
        "enonce": r"Associer chaque noyau à sa composition.",
        "gauche": [r"${}^{23}_{11}\text{Na}$", r"${}^{24}_{12}\text{Mg}$", r"${}^{63}_{29}\text{Cu}$", r"${}^{65}_{29}\text{Cu}$"],
        "droite": [
            r"$11$ protons et $12$ neutrons",
            r"$12$ protons et $12$ neutrons",
            r"$29$ protons et $34$ neutrons",
            r"$29$ protons et $36$ neutrons",
        ],
        "explication": r"""1. **Le nombre de protons** : c'est $Z$, le nombre du bas : $11$, $12$, $29$ et $29$.
2. **Le nombre de neutrons** : $N = A - Z$ : $23 - 11 = 12$ ; $24 - 12 = 12$ ; $63 - 29 = 34$ ; $65 - 29 = 36$ (figure).
3. **Remarquer** : le cuivre 63 et le cuivre 65 ont le même $Z$ : ce sont deux isotopes du cuivre.

::: resultat
${}^{23}_{11}\text{Na}$ → $11$ protons et $12$ neutrons ; ${}^{24}_{12}\text{Mg}$ → $12$ protons et $12$ neutrons ; ${}^{63}_{29}\text{Cu}$ → $29$ protons et $34$ neutrons ; ${}^{65}_{29}\text{Cu}$ → $29$ protons et $36$ neutrons.
:::

::: attention Erreur fréquente
Prendre $A$ pour le nombre de neutrons : $A$ compte tous les nucléons ; le nombre de neutrons est $A - Z$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le sodium 22",
        "partie": _P[1],
        "enonce": r"Le sodium 22, ${}^{22}_{11}\text{Na}$, se désintègre en émettant un positon ${}^{0}_{1}\text{e}$. Données : néon $10$ ; sodium $11$ ; magnésium $12$. Cocher les affirmations vraies.",
        "choix": [
            r"Le noyau formé a pour nombre de masse $22$.",
            r"Le noyau formé contient $12$ protons.",
            "Le noyau formé est un noyau de néon.",
            "Le noyau formé est un isotope du sodium 22.",
            "Dans le noyau, un proton s'est transformé en neutron.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le nombre de masse** : $22 = A + 0$, donc $A = 22$ (vrai) (figure).
2. **Le nombre de charge** : $11 = Z + 1$, donc $Z = 10$ : c'est le néon (vrai) ; il n'a pas $12$ protons (faux) et, son $Z$ étant différent, ce n'est pas un isotope du sodium (faux).
3. **Dans le noyau** : un proton de moins et un neutron de plus ($12$ au lieu de $11$), pour le même nombre de nucléons : un proton s'est transformé en neutron (vrai).

::: resultat
Vraies : le noyau formé a pour nombre de masse $22$ ; c'est un noyau de néon ; un proton s'est transformé en neutron.
:::

::: attention Erreur fréquente
Confondre le positon et l'électron : le positon a un nombre de charge $+1$ ; le nombre de charge du noyau diminue, il n'augmente pas.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : désintégrations, fission, fusion
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Qu'est-ce qu'une fusion ?",
        "partie": _P[2],
        "enonce": r"Lors d'une fusion nucléaire :",
        "choix": [
            "deux noyaux légers s'unissent pour former un noyau plus lourd",
            "un noyau lourd se casse en deux noyaux plus légers",
            "un solide devient liquide",
            "un noyau émet spontanément un électron",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : la fusion unit deux noyaux légers en un noyau plus lourd, en libérant beaucoup d'énergie (figure).
2. **Ne pas confondre** : un noyau lourd qui se casse, c'est une fission ; un noyau qui émet spontanément une particule, c'est la radioactivité.
3. **Le changement d'état** : le passage de l'état solide à l'état liquide s'appelle aussi « fusion », mais c'est une transformation physique, sans rapport avec les noyaux.

::: resultat
Lors d'une fusion nucléaire, deux noyaux légers s'unissent pour former un noyau plus lourd.
:::

::: attention Erreur fréquente
Confondre fusion et fission : dans une fission, le noyau se fend en deux ; dans une fusion, les noyaux se réunissent.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'élément après une désintégration",
        "partie": _P[1],
        "enonce": r"Lors d'une désintégration radioactive, le noyau formé appartient toujours au même élément que le noyau de départ.",
        "reponse": False,
        "explication": r"""1. **Ce qui change** : le noyau émet une particule chargée et son nombre de protons $Z$ change (figure).
2. **Un exemple** : l'américium 241 des détecteurs de fumée, ${}^{241}_{95}\text{Am}$, émet un noyau d'hélium et devient du neptunium, ${}^{237}_{93}\text{Np}$ : $Z$ passe de $95$ à $93$.
3. **Conclure** : $Z$ fixe l'élément ; un nouvel élément apparaît.

::: resultat
Faux : le nombre de protons change, le noyau formé appartient à un autre élément.
:::

::: attention Erreur fréquente
Croire qu'une équation nucléaire conserve les éléments, comme une équation chimique : elle conserve le nombre de masse et le nombre de charge, pas les éléments.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La fission du plutonium 239",
        "partie": _P[2],
        "enonce": r"""Dans certains réacteurs, le plutonium 239 subit la fission :
$$ {}^{239}_{94}\text{Pu} + {}^{1}_{0}\text{n} \rightarrow $$
$$ {}^{134}_{54}\text{Xe} + {}^{A}_{40}\text{Zr} + 3\,{}^{1}_{0}\text{n} $$
Déterminer le nombre de masse $A$ du noyau de zirconium formé.""",
        "nature": "nombre",
        "reponses": ["103"],
        "acceptees": ["103"],
        "refusees": ["105", "102", "106"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "A",
        "explication": r"""1. **Avant** : $239 + 1 = 240$ nucléons.
2. **Après** : $134 + A + 3 \times 1 = 137 + A$ ; la conservation donne $240 = 137 + A$, donc $A = 103$ (figure).
3. **Contrôler le nombre de charge** : $94 + 0 = 94$ et $54 + 40 + 3 \times 0 = 94$ : il est conservé.

::: resultat
$A = 103$ : il se forme du zirconium 103, ${}^{103}_{40}\text{Zr}$.
:::

::: attention Erreur fréquente
Compter un seul neutron libéré au lieu de trois : on trouverait $105$ ; le coefficient $3$ multiplie le nombre de masse du neutron.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une réaction en chaîne maîtrisée",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes de la réaction en chaîne maîtrisée dans le réacteur d'une centrale.",
        "etapes": [
            "Un neutron frappe un noyau d'uranium 235.",
            "Le noyau se casse en deux noyaux plus légers.",
            "Deux ou trois neutrons sont libérés.",
            "Les barres de contrôle absorbent une partie de ces neutrons.",
            "Un seul neutron, en moyenne, provoque une nouvelle fission.",
        ],
        "explication": r"""1. **La fission** : un neutron frappe un noyau d'uranium 235, qui se casse en deux noyaux plus légers en libérant deux ou trois neutrons (figure).
2. **Le contrôle** : les barres de contrôle absorbent une partie de ces neutrons.
3. **La suite** : un seul neutron, en moyenne, provoque une nouvelle fission ; la puissance libérée reste constante.

::: resultat
Neutron incident, fission en deux noyaux, neutrons libérés, absorption par les barres, une seule nouvelle fission.
:::

::: attention Erreur fréquente
Placer l'absorption par les barres avant la fission : les barres captent les neutrons libérés par une fission, pour qu'elle n'en provoque qu'une seule autre.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une fusion dans le Soleil",
        "partie": _P[2],
        "enonce": r"""Au cœur du Soleil, l'une des réactions de fusion s'écrit :
$$ {}^{3}_{2}\text{He} + {}^{3}_{2}\text{He} \rightarrow {}^{4}_{2}\text{He} + 2\,{}^{1}_{1}\text{H} $$
Cocher les affirmations vraies.""",
        "choix": [
            r"Le nombre de masse est conservé : $3 + 3 = 4 + 2 \times 1$.",
            r"Le nombre de charge est conservé : $2 + 2 = 2 + 2 \times 1$.",
            "C'est une fission, puisque des noyaux d'hydrogène sont libérés.",
            "Les deux noyaux d'hélium 3 se repoussent : la réaction exige une température de plusieurs millions de degrés.",
            "L'hélium 3 et l'hélium 4 ont le même nombre de neutrons.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La conservation** : $A$ : $3 + 3 = 6$ et $4 + 2 \times 1 = 6$ (vrai) ; $Z$ : $2 + 2 = 4$ et $2 + 2 \times 1 = 4$ (vrai) (figure).
2. **Fusion ou fission** : deux noyaux légers s'unissent en un noyau plus lourd, l'hélium 4 : c'est une fusion, même si des protons sont libérés (faux pour la fission).
3. **Les conditions** : les noyaux, chargés positivement, se repoussent ; il faut des millions de degrés (vrai). L'hélium 3 a $1$ neutron, l'hélium 4 en a $2$ (faux).

::: resultat
Vraies : le nombre de masse est conservé ; le nombre de charge est conservé ; il faut une température de plusieurs millions de degrés.
:::

::: attention Erreur fréquente
Conclure à une fission dès que la réaction libère plusieurs particules : on regarde si le noyau principal formé est plus lourd (fusion) ou plus léger (fission) que les noyaux de départ.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : énergie, nature des transformations
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le rôle des fissions dans une centrale",
        "partie": _P[3],
        "enonce": r"Dans une centrale nucléaire, l'énergie libérée par les fissions sert d'abord à :",
        "choix": [
            "chauffer de l'eau",
            "faire tourner directement l'alternateur",
            "produire directement l'électricité dans le réacteur",
            "refroidir le condenseur",
        ],
        "bonne": 0,
        "explication": r"""1. **Dans le réacteur** : les fissions libèrent de l'énergie qui chauffe l'eau du circuit primaire (figure).
2. **Ensuite** : la vapeur produite fait tourner la turbine, qui entraîne l'alternateur.
3. **Conclure** : l'électricité est produite par l'alternateur, au bout de la chaîne ; la fission sert d'abord à chauffer de l'eau.

::: resultat
L'énergie libérée par les fissions sert d'abord à chauffer de l'eau.
:::

::: attention Erreur fréquente
Croire que le réacteur produit directement l'électricité : une centrale nucléaire est une centrale thermique, dont la chaleur vient des fissions.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La combustion du propane",
        "partie": _P[4],
        "enonce": r"La combustion du propane d'un réchaud, $\mathrm{C_3H_8 + 5\,O_2 \rightarrow 3\,CO_2 + 4\,H_2O}$, est une transformation nucléaire, puisqu'elle libère de l'énergie.",
        "reponse": False,
        "explication": r"""1. **Les éléments** : C, H et O avant comme après ; aucun élément n'apparaît ni ne disparaît (figure).
2. **Les espèces** : de nouvelles espèces se forment, $\mathrm{CO_2}$ et $\mathrm{H_2O}$ : les atomes se réarrangent.
3. **Conclure** : c'est une transformation chimique ; libérer de l'énergie ne suffit pas à rendre une transformation nucléaire.

::: resultat
Faux : la combustion du propane est une transformation chimique.
:::

::: attention Erreur fréquente
Classer une transformation d'après l'énergie libérée : seule la modification des noyaux, avec l'apparition de nouveaux éléments, signe une transformation nucléaire.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Fusion contre combustion",
        "partie": _P[3],
        "enonce": r"La fusion d'un noyau de deutérium et d'un noyau d'hélium 3 libère $2{,}9 \times 10^{-12}$ J. La combustion d'un atome de carbone du charbon libère $6{,}5 \times 10^{-19}$ J. Combien de fois plus d'énergie la fusion libère-t-elle ?",
        "nature": "nombre",
        "reponses": ["4,5×10^6"],
        "acceptees": ["4,5×10^6", "4,46×10^6"],
        "refusees": ["2,2×10^-7", "1,9×10^-30", "4,5×10^-6"],
        "tolerance": 6e4,
        "unite": "",
        "placeholder": "nombre de fois",
        "explication": r"""1. **Même unité** : les deux énergies sont en joules.
2. **Le quotient** : $\dfrac{2{,}9 \times 10^{-12}}{6{,}5 \times 10^{-19}} \approx 4{,}5 \times 10^{6}$ (figure).
3. **Conclure** : une seule fusion libère environ $4{,}5$ millions de fois plus d'énergie que la combustion d'un atome de carbone.

::: resultat
Environ $4{,}5 \times 10^{6}$ fois plus d'énergie.
:::

::: attention Erreur fréquente
Diviser la plus petite énergie par la plus grande : on trouverait $2{,}2 \times 10^{-7}$, un nombre inférieur à $1$, alors que la fusion libère bien plus d'énergie.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre transformations",
        "partie": _P[4],
        "enonce": r"Associer chaque transformation à sa nature.",
        "gauche": [
            "La cire d'une bougie fond.",
            r"Le magnésium brûle dans le dioxygène : $\mathrm{2\,Mg + O_2 \rightarrow 2\,MgO}$.",
            "Au cœur d'une étoile, trois noyaux d'hélium 4 forment un noyau de carbone 12.",
            "Un noyau de plutonium 239, frappé par un neutron, se casse en deux noyaux plus légers.",
        ],
        "droite": [
            "transformation physique",
            "transformation chimique",
            "transformation nucléaire : fusion",
            "transformation nucléaire : fission",
        ],
        "explication": r"""1. **La cire** : elle change d'état, l'espèce reste la même : transformation physique (figure).
2. **Le magnésium** : une nouvelle espèce, l'oxyde de magnésium, avec les mêmes éléments Mg et O : transformation chimique.
3. **Les noyaux** : trois noyaux légers s'unissent en un plus lourd, c'est une fusion ; un noyau lourd se casse, c'est une fission ; dans les deux cas, de nouveaux éléments apparaissent.

::: resultat
Bougie → physique ; magnésium → chimique ; étoile → nucléaire, fusion ; plutonium 239 → nucléaire, fission.
:::

::: attention Erreur fréquente
Classer la cire qui fond parmi les fusions nucléaires à cause du mot « fusion » : c'est un simple changement d'état.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparer les éléments en Python",
        "partie": _P[4],
        "enonce": r"""Le programme suivant compare les éléments présents avant et après la fission du plutonium 239 en xénon et en zirconium (les neutrons ne sont pas des éléments).

```python
avant = {"Pu"}
apres = {"Xe", "Zr"}
if avant == apres:
    print("mêmes éléments")
else:
    print("nouveaux éléments")
```

Cocher les affirmations vraies.""",
        "choix": [
            "Le programme affiche « nouveaux éléments ».",
            "Cet affichage indique une transformation nucléaire.",
            r'Avec `avant = {"C", "O"}` et `apres = {"C", "O"}`, pour la combustion du carbone, le programme afficherait « nouveaux éléments ».',
            "Ce programme ne permet pas de distinguer une transformation physique d'une transformation chimique.",
            "Ce programme vérifie la conservation du nombre de masse.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L'affichage** : les ensembles `{"Pu"}` et `{"Xe", "Zr"}` sont différents : le programme affiche « nouveaux éléments » (vrai) ; l'apparition de nouveaux éléments signe une transformation nucléaire (vrai) (figure).
2. **La combustion du carbone** : les mêmes éléments C et O avant et après : le programme afficherait « mêmes éléments » (faux).
3. **Les limites** : une transformation physique et une transformation chimique conservent toutes deux les éléments ; le programme affiche « mêmes éléments » dans les deux cas et ne les distingue pas (vrai) ; il ne manipule aucun nombre de masse (faux).

::: resultat
Vraies : le programme affiche « nouveaux éléments » ; cet affichage indique une transformation nucléaire ; il ne distingue pas une transformation physique d'une transformation chimique.
:::

::: attention Erreur fréquente
Croire que « mêmes éléments » désigne toujours une transformation chimique : une transformation physique conserve aussi les éléments ; il faut encore regarder si de nouvelles espèces se forment.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Noyaux, isotopes et désintégrations",
        "intro": "Écriture symbolique, composition d'un noyau, isotopes et équations de désintégration.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Désintégrations, fission et fusion",
        "intro": "Nouveaux éléments, équation d'une fission, réaction en chaîne et fusion dans le Soleil.",
        "duree": 7,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Énergie et nature des transformations",
        "intro": "Centrale nucléaire, comparaison d'énergies, physique, chimique ou nucléaire, et un programme Python.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
