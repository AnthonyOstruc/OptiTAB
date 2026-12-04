# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Notion de fonction » (3e, notion 240).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (fonction, image, antécédent), _P[2:4] (tableau de valeurs,
courbe), _P[4:5] (modéliser).
Données différentes du cours, des exercices et de la fiche : g(6) = −1 ; f(x) = 3x² − 5 et f(−2) ; g(x) = 4x − 7
et l'antécédent de 13 ; h(4) = 9, h(9) = 4, k(4) = 1, k(1) = 4 ; f(x) = x² + 4 ; tableau de x² + 2x − 5 ;
A(−1 ; 4) et 2x² − x + 1 ; courbe de 0,2x³ − 1,8x + 1 sur [−3,5 ; 3,5] ; roses à 2,50 € et vase à 8 € ;
train à 120 km/h sur 360 km ; carré de côté x, aire et périmètre.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_240", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 240,
    "titre": "Notion de fonction",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : fonction, image, antécédent
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Image ou antécédent ?",
        "partie": _P[0],
        "enonce": r"On sait que $g(6) = -1$. Quelle phrase est juste ?",
        "choix": [
            r"$-1$ est l'image de $6$ par $g$.",
            r"$6$ est l'image de $-1$ par $g$.",
            r"$-1$ est un antécédent de $6$ par $g$.",
            r"$g(-1) = 6$.",
        ],
        "bonne": 0,
        "explication": r"""1. **Lire l'égalité** : dans $g(6) = -1$, le nombre de départ est $6$ et le résultat est $-1$ (figure).
2. **Nommer** : le résultat $-1$ est **l'image** de $6$ ; le nombre de départ $6$ est **un antécédent** de $-1$.
3. **Écarter les inversions** : « $6$ est l'image de $-1$ » et « $g(-1) = 6$ » échangent les rôles ; l'égalité ne dit rien de $g(-1)$.

::: resultat
$-1$ est l'image de $6$ par $g$, et $6$ est un antécédent de $-1$.
:::

::: attention Erreur fréquente
Inverser image et antécédent : l'image est le résultat, écrit après le signe $=$ ; le nombre entre parenthèses est le nombre de départ.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'image d'un nombre négatif",
        "partie": _P[1],
        "enonce": r"Affirmation : « Si $f(x) = 3x^2 - 5$, alors $f(-2) = -17$. »",
        "reponse": False,
        "explication": r"""1. **Remplacer $x$ par $(-2)$, entre parenthèses** : $f(-2) = 3 \times (-2)^2 - 5$ (figure).
2. **La puissance d'abord** : $(-2)^2 = 4$, donc $f(-2) = 3 \times 4 - 5 = 12 - 5 = 7$.
3. **Conclure** : $f(-2) = 7$, et non $-17$ ; l'affirmation est fausse.

::: resultat
Faux : $f(-2) = 7$.
:::

::: attention Erreur fréquente
Écrire $-2^2 = -4$, ce qui donne $3 \times (-4) - 5 = -17$ : le carré d'un nombre négatif est positif, $(-2)^2 = (-2) \times (-2) = 4$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Chercher un antécédent",
        "partie": _P[1],
        "enonce": r"Soit $g(x) = 4x - 7$. Quel est l'antécédent de $13$ par $g$ ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["45", "1,5", "80"],
        "unite": "",
        "placeholder": "antécédent",
        "explication": r"""1. **Écrire l'équation** : chercher l'antécédent de $13$, c'est résoudre $g(x) = 13$, soit $4x - 7 = 13$ (figure).
2. **Résoudre** : $4x = 13 + 7 = 20$, donc $x = \dfrac{20}{4} = 5$.
3. **Vérifier** : $g(5) = 4 \times 5 - 7 = 20 - 7 = 13$.

::: resultat
L'antécédent de $13$ par $g$ est $5$.
:::

::: attention Erreur fréquente
Calculer l'image de $13$, $g(13) = 45$, au lieu de résoudre $g(x) = 13$ : on cherche le nombre de **départ**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Traduire une phrase par une égalité",
        "partie": _P[0],
        "enonce": r"Associer chaque phrase à l'égalité qui la traduit.",
        "gauche": [
            r"L'image de $4$ par $h$ est $9$.",
            r"$4$ est l'image de $9$ par $h$.",
            r"$4$ est un antécédent de $1$ par $k$.",
            r"Le point de coordonnées $(1\ ;\ 4)$ est sur la courbe de $k$.",
        ],
        "droite": [r"$h(4) = 9$", r"$h(9) = 4$", r"$k(4) = 1$", r"$k(1) = 4$"],
        "explication": r"""1. **Repérer le nombre de départ** : dans $h(a) = b$, $a$ est le nombre de départ (un antécédent) et $b$ le résultat (l'image) (figure).
2. **Traduire** : « l'image de $4$ par $h$ est $9$ » donne $h(4) = 9$ ; « $4$ est l'image de $9$ » donne $h(9) = 4$ ; « $4$ est un antécédent de $1$ par $k$ » donne $k(4) = 1$.
3. **Un point d'une courbe** : $(1\ ;\ 4)$ est sur la courbe de $k$ si et seulement si $k(1) = 4$ : l'abscisse est le nombre de départ, l'ordonnée son image.

::: resultat
L'image de $4$ par $h$ est $9$ : $h(4) = 9$ ; $4$ est l'image de $9$ : $h(9) = 4$ ; $4$ est un antécédent de $1$ par $k$ : $k(4) = 1$ ; le point $(1\ ;\ 4)$ : $k(1) = 4$.
:::

::: attention Erreur fréquente
Confondre $h(4) = 9$ et $h(9) = 4$ : l'ordre compte, le nombre entre parenthèses est toujours le nombre de départ.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Zéro, un ou deux antécédents",
        "partie": _P[1],
        "enonce": r"Soit $f(x) = x^2 + 4$. Cocher les affirmations vraies.",
        "choix": [
            r"$4$ n'a aucun antécédent par $f$.",
            r"L'image de $-3$ par $f$ est $13$.",
            r"$-3$ et $3$ ont la même image par $f$.",
            r"$20$ a un seul antécédent par $f$ : $4$.",
            r"$2$ n'a aucun antécédent par $f$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Images** : $f(-3) = (-3)^2 + 4 = 9 + 4 = 13$ et $f(3) = 9 + 4 = 13$ : l'image de $-3$ est $13$ (vrai), et $-3$ et $3$ ont la même image (vrai) (figure).
2. **Antécédents de $20$ et de $4$** : $x^2 + 4 = 20$ donne $x^2 = 16$, donc $x = 4$ ou $x = -4$ : deux antécédents (faux) ; $x^2 + 4 = 4$ donne $x^2 = 0$, donc $x = 0$ : $4$ a un antécédent (faux).
3. **Antécédents de $2$** : $x^2 + 4 = 2$ donne $x^2 = -2$, impossible car un carré est positif : $2$ n'a aucun antécédent (vrai).

::: resultat
Vraies : l'image de $-3$ par $f$ est $13$ ; $-3$ et $3$ ont la même image ; $2$ n'a aucun antécédent.
:::

::: attention Erreur fréquente
Oublier la solution négative de $x^2 = 16$ : $(-4)^2 = 16$ aussi, donc $20$ a deux antécédents, $4$ et $-4$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : tableau de valeurs, courbe
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Antécédents dans un tableau",
        "partie": _P[2],
        "enonce": r"Voici un tableau de valeurs d'une fonction $f$ (figure). Quels sont les antécédents de $-2$ qui figurent dans ce tableau ?",
        "figure": "b1_enonce",
        "choix": [r"$-3$ et $1$", r"$-3$ seulement", r"$-5$", r"$1$ et $2$"],
        "bonne": 0,
        "explication": r"""1. **Chercher $-2$ dans la ligne des images** : $-2$ apparaît deux fois, sous $x = -3$ et sous $x = 1$ (figure).
2. **Lire les nombres de départ** : $f(-3) = -2$ et $f(1) = -2$, donc $-3$ et $1$ sont des antécédents de $-2$.
3. **Ne pas confondre** : $-5$ est l'**image** de $-2$, car $f(-2) = -5$ ; ce n'est pas un antécédent.

::: resultat
Dans le tableau, $-2$ a deux antécédents : $-3$ et $1$.
:::

::: attention Erreur fréquente
S'arrêter au premier antécédent trouvé : on parcourt toute la ligne des images.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un point sur la courbe ?",
        "partie": _P[3],
        "enonce": r"Affirmation : « Le point $A(-1\ ;\ 4)$ appartient à la courbe représentative de la fonction $f : x \longmapsto 2x^2 - x + 1$. »",
        "reponse": True,
        "explication": r"""1. **La propriété** : $A(-1\ ;\ 4)$ est sur la courbe si et seulement si $f(-1) = 4$ (figure).
2. **Calculer** : $f(-1) = 2 \times (-1)^2 - (-1) + 1 = 2 + 1 + 1 = 4$.
3. **Conclure** : $f(-1)$ est égal à l'ordonnée de $A$ ; l'affirmation est vraie.

::: resultat
Vrai : $f(-1) = 4$, donc $A$ appartient à la courbe.
:::

::: attention Erreur fréquente
Oublier que $-(-1) = +1$ : on trouverait $f(-1) = 2$. On écrit le nombre négatif entre parenthèses avant de calculer.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une image sur une courbe",
        "partie": _P[3],
        "enonce": r"La figure donne la courbe représentative d'une fonction $f$. Lire l'image de $-2$ par $f$.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["-1"],
        "unite": "",
        "placeholder": "f(−2)",
        "explication": r"""1. **Partir de l'axe des abscisses** : on place $-2$ sur l'axe horizontal (figure).
2. **Monter jusqu'à la courbe** : la droite verticale passant par $-2$ rencontre la courbe en un seul point.
3. **Lire l'ordonnée** : en allant horizontalement jusqu'à l'axe vertical, on lit $3$ : $f(-2) = 3$.

::: resultat
L'image de $-2$ par $f$ est $3$.
:::

::: attention Erreur fréquente
Partir de $2$ au lieu de $-2$ (on lit $-1$), ou partir de $-2$ sur l'axe des ordonnées : on chercherait alors des antécédents de $-2$, pas son image.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Lire des antécédents sur une courbe",
        "partie": _P[3],
        "enonce": r"La figure donne la courbe représentative d'une fonction $f$. Ranger dans l'ordre les étapes de la lecture des antécédents de $1$.",
        "figure": "b4_enonce",
        "etapes": [
            r"Repérer le nombre $1$ sur l'axe des ordonnées.",
            r"Tracer la droite horizontale passant par ce point.",
            r"Repérer tous les points où cette droite coupe la courbe.",
            r"Lire leurs abscisses : $-3$, $0$ et $3$.",
            r"Conclure : $1$ a trois antécédents par $f$.",
        ],
        "explication": r"""1. **Placer $1$ sur l'axe vertical** : un antécédent de $1$ est l'abscisse d'un point de la courbe d'ordonnée $1$ (figure).
2. **Tracer l'horizontale** et repérer **tous** les points où elle coupe la courbe : il y en a trois.
3. **Lire les abscisses** : $-3$, $0$ et $3$ ; donc $f(-3) = f(0) = f(3) = 1$.

::: resultat
Ordonnée $1$ → droite horizontale → trois points d'intersection → abscisses $-3$, $0$ et $3$ → trois antécédents.
:::

::: attention Erreur fréquente
S'arrêter au premier point trouvé : ici, l'horizontale coupe la courbe trois fois.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lectures graphiques",
        "partie": _P[3],
        "enonce": r"La figure donne la courbe représentative d'une fonction $f$. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"$f(2) = -1$.",
            r"Le nombre $0$ a un seul antécédent par $f$.",
            r"$f(0) = 1$.",
            r"Le nombre $4$ a un antécédent par $f$.",
            r"$f(3) = f(-3)$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Images lues** : la verticale d'abscisse $2$ coupe la courbe à la hauteur $-1$, donc $f(2) = -1$ (vrai) ; la courbe coupe l'axe des ordonnées à la hauteur $1$, donc $f(0) = 1$ (vrai) (figure).
2. **Images égales** : les points d'abscisses $-3$ et $3$ sont tous deux à la hauteur $1$, donc $f(-3) = f(3) = 1$ (vrai).
3. **Antécédents** : la courbe traverse l'axe des abscisses (hauteur $0$) en trois points, donc $0$ a trois antécédents (faux) ; elle ne monte jamais jusqu'à la hauteur $4$, donc $4$ n'a aucun antécédent (faux).

::: resultat
Vraies : $f(2) = -1$ ; $f(0) = 1$ ; $f(3) = f(-3)$.
:::

::: attention Erreur fréquente
Chercher les antécédents de $0$ sur le mauvais axe : ce sont les abscisses des points où la courbe coupe l'axe des **abscisses**.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : modéliser
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le prix d'un bouquet",
        "partie": _P[4],
        "enonce": r"Chez un fleuriste, une rose coûte $2{,}50$ € et le vase coûte $8$ €. On note $x$ le nombre de roses et $P(x)$ le prix, en €, d'un bouquet de $x$ roses avec son vase. Quelle est l'expression de $P(x)$ ?",
        "choix": [r"$P(x) = 2{,}5x + 8$", r"$P(x) = 8x + 2{,}5$", r"$P(x) = 10{,}5x$", r"$P(x) = 2{,}5(x + 8)$"],
        "bonne": 0,
        "explication": r"""1. **Nommer la variable** : $x$ est le nombre de roses, un nombre entier positif (figure).
2. **Exprimer le prix** : les roses coûtent $2{,}5 \times x$ €, et on ajoute une seule fois le vase : $P(x) = 2{,}5x + 8$.
3. **Contrôler** : pour $4$ roses, $P(4) = 10 + 8 = 18$ €, soit $4$ roses à $2{,}50$ € et un vase à $8$ €.

::: resultat
$P(x) = 2{,}5x + 8$.
:::

::: attention Erreur fréquente
Écrire $10{,}5x$ : le vase est acheté **une seule fois**, son prix ne se multiplie pas par le nombre de roses.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un antécédent en situation",
        "partie": _P[4],
        "enonce": r"Affirmation : « Avec la fonction $P : x \longmapsto 2{,}5x + 8$, le nombre $6$ est un antécédent de $23$. »",
        "reponse": True,
        "explication": r"""1. **Traduire** : « $6$ est un antécédent de $23$ » signifie $P(6) = 23$ (figure).
2. **Calculer** : $P(6) = 2{,}5 \times 6 + 8 = 15 + 8 = 23$.
3. **Conclure** : un bouquet de $6$ roses avec son vase coûte $23$ € ; l'affirmation est vraie.

::: resultat
Vrai : $P(6) = 23$.
:::

::: attention Erreur fréquente
Calculer $P(23) = 65{,}5$ : dans « $6$ est un antécédent de $23$ », c'est $6$ qu'on remplace dans la formule.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Retrouver le nombre de roses",
        "partie": _P[4],
        "enonce": r"Avec $P(x) = 2{,}5x + 8$, un bouquet avec son vase a coûté $35{,}50$ €. Combien de roses contient-il ?",
        "nature": "nombre",
        "reponses": ["11"],
        "acceptees": ["11"],
        "refusees": ["96,75", "14,2", "17,4"],
        "unite": "roses",
        "placeholder": "nombre",
        "explication": r"""1. **Écrire l'équation** : on cherche l'antécédent de $35{,}5$, donc on résout $2{,}5x + 8 = 35{,}5$ (figure).
2. **Résoudre** : $2{,}5x = 35{,}5 - 8 = 27{,}5$, donc $x = \dfrac{27{,}5}{2{,}5} = 11$.
3. **Vérifier** : $P(11) = 27{,}5 + 8 = 35{,}5$, et $11$ est bien un nombre entier de roses.

::: resultat
Le bouquet contient $11$ roses.
:::

::: attention Erreur fréquente
Diviser directement $35{,}5$ par $2{,}5$ ($14{,}2$) en oubliant le vase, ou calculer $P(35{,}5)$ : on cherche un antécédent, pas une image.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La distance parcourue par un train",
        "partie": _P[4],
        "enonce": r"Un train roule à la vitesse constante de $120$ km/h sur un trajet de $360$ km. Ranger dans l'ordre les étapes de la modélisation de la distance parcourue.",
        "etapes": [
            r"On note $t$ la durée écoulée depuis le départ, en heures.",
            r"La distance parcourue, en km, est $d(t) = 120t$.",
            r"Valeurs possibles : $0 \leqslant t \leqslant 3$, car $d(3) = 360$ km, la longueur du trajet.",
            r"$d(1{,}5) = 180$ : au bout de $1$ h $30$ min, le train a parcouru $180$ km.",
            r"Contrôle : $180$ km, c'est la moitié du trajet, parcourue en la moitié du temps.",
        ],
        "explication": r"""1. **Variable et unité** : $t$ en heures, car la vitesse est en km/h (figure).
2. **Expression et valeurs possibles** : $d(t) = 120t$ ; le trajet mesure $360$ km et $360 \div 120 = 3$, donc $0 \leqslant t \leqslant 3$.
3. **Utiliser le modèle** : $d(1{,}5) = 120 \times 1{,}5 = 180$ km, la moitié du trajet en la moitié du temps.

::: resultat
Variable $t$ en heures → $d(t) = 120t$ → $0 \leqslant t \leqslant 3$ → $d(1{,}5) = 180$ → contrôle.
:::

::: attention Erreur fréquente
Oublier les valeurs possibles : $d(4) = 480$ n'a pas de sens, le train est arrivé au bout de $3$ h.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'aire et le périmètre d'un carré",
        "partie": _P[4],
        "enonce": r"Un carré a pour côté $x$ cm. On note $A(x)$ son aire, en cm², et $p(x)$ son périmètre, en cm. Cocher les affirmations vraies.",
        "choix": [
            r"$A(3) = p(3)$.",
            r"$A(x) = x^2$ et $p(x) = 4x$.",
            r"L'aire est proportionnelle à la longueur du côté.",
            r"$A(4) = p(4)$.",
            r"$x$ ne peut prendre que des valeurs strictement positives.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Modéliser** : $A(x) = x \times x = x^2$ et $p(x) = 4 \times x = 4x$ (vrai) ; $x$ est une longueur, donc $x > 0$ (vrai) (figure).
2. **Comparer des images** : $A(3) = 9$ et $p(3) = 12$ sont différents (faux) ; $A(4) = 16$ et $p(4) = 16$ sont égaux (vrai) : les nombres sont égaux, même si l'un est en cm² et l'autre en cm.
3. **Proportionnalité** : $A(2) = 4$ et $A(4) = 16$ ; quand le côté double, l'aire est multipliée par $4$, donc elle n'est pas proportionnelle au côté (faux).

::: resultat
Vraies : $A(x) = x^2$ et $p(x) = 4x$ ; $A(4) = p(4)$ ; $x$ ne prend que des valeurs strictement positives.
:::

::: attention Erreur fréquente
Croire qu'une grandeur qui augmente avec $x$ lui est proportionnelle : la courbe de $A$ n'est pas une droite passant par l'origine.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Image et antécédent",
        "intro": "Utiliser le vocabulaire des fonctions, calculer une image et chercher un antécédent.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Tableau de valeurs et courbe",
        "intro": "Lire un tableau de valeurs, vérifier qu'un point est sur une courbe, lire graphiquement des images et des antécédents.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Modéliser une situation",
        "intro": "Exprimer une grandeur en fonction d'une autre, préciser les valeurs possibles et utiliser la fonction obtenue.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
