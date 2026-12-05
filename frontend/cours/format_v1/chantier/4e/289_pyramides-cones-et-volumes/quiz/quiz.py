# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Pyramides, cônes et volumes » (4e, notion 289).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les sept sections du cours ; quiz _P[0:2] (solides droits, pyramide), _P[2:4] (cône, perspective et
patrons), _P[4:7] (volumes, unités, repérage).
Données différentes du cours, des exercices et de la fiche (lettres H, I, J, K, N, Q, R, T, U, W, X, Y, Z ;
aucune lettre du cours ni des exercices) : prisme de base 24 cm² et de hauteur 7 cm ; tétraèdre ; pavé 7 × 3 × 2,
prisme 15 cm² × 3, cylindre r = 3 et h = 2, cube de 4 cm ; pyramide à 14 arêtes ; pyramide KHIJN, [KH] hauteur ;
cône KH = 15, HR = 8 (KR = 17) ; patrons W, X, Y, Z ; cône KR = 29, HR = 20 (KH = 21) ; pyramide à base carrée
de 9 cm et de hauteur 10 cm ; cône r = 4, h = 7,5 ; 4,5 m³ ; pavé 4 × 2 × 3 d'origine R ; chapeau r = 9, KR = 41.
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_289", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 289,
    "titre": "Pyramides, cônes et volumes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : solides droits et pyramides
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le volume d'un prisme droit",
        "partie": _P[0],
        "enonce": r"Un prisme droit a pour bases deux triangles d'aire $24$ cm² et pour hauteur $7$ cm (figure). Quel est son volume ?",
        "figure": "a1",
        "choix": [r"$168$ cm³", r"$56$ cm³", r"$84$ cm³", r"$31$ cm³"],
        "bonne": 0,
        "explication": r"""1. **Repérer la base et la hauteur** : une base est un triangle d'aire $\mathcal{B} = 24$ cm² ; la hauteur est la distance entre les deux bases, $h = 7$ cm (figure).
2. **Écrire la formule** : pour un prisme droit, $V = \mathcal{B} \times h$.
3. **Calculer** : $V = 24 \times 7 = 168$ cm³.

::: resultat
Le volume du prisme droit est $168$ cm³.
:::

::: attention Erreur fréquente
Diviser par $3$ ($56$ cm³) : le tiers sert pour la pyramide et le cône, pas pour le prisme droit.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le tétraèdre",
        "partie": _P[1],
        "enonce": r"Un tétraèdre est une pyramide dont les quatre faces sont des triangles.",
        "reponse": True,
        "explication": r"""1. **Regarder la base** : un tétraèdre est une pyramide à base triangulaire (figure).
2. **Compter les faces** : la base a $n = 3$ côtés, donc il y a $n + 1 = 4$ faces : la base et $3$ faces latérales.
3. **Conclure** : les faces latérales d'une pyramide sont toujours des triangles, et ici la base aussi.

::: resultat
Vrai : les quatre faces d'un tétraèdre sont des triangles.
:::

::: attention Erreur fréquente
Donner une base carrée au tétraèdre : une pyramide à base carrée a $5$ faces, dont un carré.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Volumes des solides droits",
        "partie": _P[0],
        "enonce": r"Associer chaque solide à son volume (arrondi au dixième si besoin).",
        "gauche": [r"Pavé droit de $7$ cm, $3$ cm et $2$ cm", r"Prisme droit de base $15$ cm² et de hauteur $3$ cm",
                   r"Cylindre de rayon $3$ cm et de hauteur $2$ cm", r"Cube de $4$ cm d'arête"],
        "droite": [r"$42$ cm³", r"$45$ cm³", r"$56{,}5$ cm³", r"$64$ cm³"],
        "explication": r"""1. **Pavé droit et cube** : $V = L \times \ell \times h$, soit $7 \times 3 \times 2 = 42$ cm³ et $4 \times 4 \times 4 = 64$ cm³ (figure).
2. **Prisme droit** : $V = \mathcal{B} \times h$, soit $15 \times 3 = 45$ cm³.
3. **Cylindre** : $V = \pi \times r^2 \times h$, soit $\pi \times 3^2 \times 2 = 18\pi \approx 56{,}5$ cm³.

::: resultat
Pavé $\to 42$ cm³ ; prisme $\to 45$ cm³ ; cylindre $\to 56{,}5$ cm³ ; cube $\to 64$ cm³.
:::

::: attention Erreur fréquente
Calculer $\pi \times 3 \times 2$ pour le cylindre : le rayon est **au carré**, $3^2 = 9$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des arêtes aux faces",
        "partie": _P[1],
        "enonce": r"Une pyramide possède $14$ arêtes. Combien a-t-elle de faces ?",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["7", "15", "14", "28"],
        "unite": "faces",
        "placeholder": "un nombre de faces",
        "explication": r"""1. **Compter les arêtes** : si la base a $n$ côtés, la pyramide a $n$ arêtes de base et $n$ arêtes latérales, soit $2n$ arêtes (figure).
2. **Trouver $n$** : $2n = 14$, donc $n = 7$ ; la base est un polygone à $7$ côtés.
3. **Compter les faces** : $1$ base et $7$ faces latérales, soit $n + 1 = 8$ faces.

::: resultat
La pyramide a $8$ faces.
:::

::: attention Erreur fréquente
Répondre $7$ : on oublie la base, qui est aussi une face.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une pyramide non régulière",
        "partie": _P[1],
        "enonce": r"La pyramide $KHIJN$ ci-dessous a pour sommet $K$ et pour base le rectangle $HIJN$ ; l'arête $[KH]$ est perpendiculaire à la base. Cocher les affirmations vraies.",
        "figure": "a5",
        "choix": [
            r"$[KH]$ est la hauteur de la pyramide.",
            r"La pyramide est régulière.",
            r"Le triangle $KHI$ est rectangle en $H$.",
            r"La pyramide a $8$ arêtes.",
            r"La face $KIJ$ est la base de la pyramide.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **La hauteur** : elle part du sommet et elle est perpendiculaire à la base ; c'est ici l'arête $[KH]$. Perpendiculaire à la base, elle l'est aussi à $[HI]$ : le triangle $KHI$ est rectangle en $H$ (figure).
2. **Régulière ?** Non : le pied de la hauteur est $H$, un sommet de la base, et non le centre de la base.
3. **Les arêtes et la base** : la base $HIJN$ a $4$ côtés, d'où $4$ arêtes de base et $4$ arêtes latérales, soit $8$ arêtes ; $KIJ$ est une face latérale.

::: resultat
Vraies : $[KH]$ est la hauteur ; $KHI$ est rectangle en $H$ ; la pyramide a $8$ arêtes.
:::

::: attention Erreur fréquente
Croire que la hauteur part toujours du centre de la base : c'est le cas d'une pyramide régulière, pas de celle-ci.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : cône, perspective, patrons
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le vocabulaire du cône",
        "partie": _P[2],
        "enonce": r"Le cône de révolution ci-dessous a pour sommet $K$ ; $H$ est le centre de sa base et $R$ un point du cercle de base. Comment appelle-t-on le segment $[KR]$ ?",
        "figure": "b1",
        "choix": [r"Une génératrice", r"La hauteur", r"Un rayon de la base", r"Un diamètre de la base"],
        "bonne": 0,
        "explication": r"""1. **Repérer les extrémités** : $[KR]$ relie le sommet $K$ à un point $R$ du cercle de base (figure).
2. **Appliquer la définition** : un segment qui va du sommet au cercle de base est une génératrice.
3. **Comparer** : la hauteur est $[KH]$, perpendiculaire à la base ; un rayon est $[HR]$, dans la base.

::: resultat
Le segment $[KR]$ est une génératrice du cône.
:::

::: attention Erreur fréquente
Confondre la génératrice $[KR]$ et la hauteur $[KH]$ : la hauteur arrive au **centre** de la base, à angle droit.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une génératrice",
        "partie": _P[2],
        "enonce": r"Un cône de révolution de sommet $K$ a pour hauteur $KH = 15$ cm et pour rayon $HR = 8$ cm. Calculer la longueur de la génératrice $KR$.",
        "nature": "nombre",
        "reponses": ["17"],
        "acceptees": ["17"],
        "refusees": ["23", "7", "289", "161"],
        "unite": "cm",
        "placeholder": "une longueur en cm",
        "explication": r"""1. **Repérer le triangle rectangle** : $KHR$ est rectangle en $H$ ; son hypoténuse est la génératrice $[KR]$ (figure).
2. **Appliquer le théorème de Pythagore** : $KR^2 = KH^2 + HR^2$, soit $KR^2 = 15^2 + 8^2 = 225 + 64 = 289$.
3. **Prendre la racine carrée** : $KR = \sqrt{289} = 17$ cm.

::: resultat
La génératrice mesure $KR = 17$ cm.
:::

::: attention Erreur fréquente
Additionner les longueurs ($15 + 8 = 23$) : ce sont les **carrés** des longueurs qui s'additionnent.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La base en perspective",
        "partie": _P[3],
        "enonce": r"Dessinée en perspective cavalière, la base carrée d'une pyramide garde la forme d'un carré.",
        "reponse": False,
        "explication": r"""1. **Situer la base** : elle est posée à plat, donc vue de biais ; deux de ses côtés partent en profondeur (figure).
2. **Appliquer la méthode** : ces côtés fuyants sont tracés en oblique et raccourcis ; les côtés opposés restent parallèles.
3. **Conclure** : le carré devient un parallélogramme ; ses angles droits ne sont plus dessinés droits.

::: resultat
Faux : en perspective cavalière, la base carrée est dessinée par un parallélogramme.
:::

::: attention Erreur fréquente
Mesurer le dessin pour trouver une longueur : en perspective, on calcule toujours avec les données de l'énoncé.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Reconnaître un patron",
        "partie": _P[3],
        "enonce": r"Laquelle de ces figures est un patron d'une pyramide régulière à base carrée ?",
        "figure": "b4",
        "choix": [r"La figure $Y$", r"La figure $W$", r"La figure $X$", r"La figure $Z$"],
        "bonne": 0,
        "explication": r"""1. **Compter les faces** : il faut $1$ carré et $4$ triangles ; $W$ n'a que $3$ triangles et $Z$ a une base triangulaire (figure).
2. **Vérifier les longueurs** : deux côtés qui se rejoignent au pliage ont la même longueur ; dans $X$, un triangle est trop petit, ses côtés ne rejoignent pas ceux de ses voisins.
3. **Conclure** : dans $Y$, quatre triangles isocèles superposables sont accolés chacun à un côté du carré.

::: resultat
La figure $Y$ est un patron de la pyramide régulière à base carrée.
:::

::: attention Erreur fréquente
Choisir sans compter les faces : une pyramide à base carrée a $5$ faces, il faut donc $5$ polygones.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "De la génératrice à la hauteur",
        "partie": _P[2],
        "enonce": r"Le cône de révolution ci-dessous a pour sommet $K$ ; $H$ est le centre de sa base et $R$ un point du cercle de base, avec $KR = 29$ cm et $HR = 20$ cm. Cocher les affirmations vraies.",
        "figure": "b5",
        "choix": [
            r"Le triangle $KHR$ est rectangle en $H$.",
            r"$KR^2 = KH^2 + HR^2$.",
            r"La hauteur $KH$ mesure $21$ cm.",
            r"La hauteur $KH$ mesure $9$ cm.",
            r"La hauteur $[KH]$ est plus longue que la génératrice $[KR]$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le triangle** : la hauteur $[KH]$ est perpendiculaire à la base, donc $KHR$ est rectangle en $H$, d'hypoténuse $[KR]$, et $KR^2 = KH^2 + HR^2$ (figure).
2. **Calculer** : $KH^2 = KR^2 - HR^2$, soit $KH^2 = 29^2 - 20^2$, soit $KH^2 = 841 - 400 = 441$.
3. **Conclure** : $KH = \sqrt{441} = 21$ cm ; l'hypoténuse $[KR]$, de $29$ cm, reste le plus long côté.

::: resultat
Vraies : $KHR$ est rectangle en $H$ ; $KR^2 = KH^2 + HR^2$ ; $KH = 21$ cm.
:::

::: attention Erreur fréquente
Calculer $29 - 20 = 9$ cm : on soustrait les carrés, $29^2 - 20^2$, puis on prend la racine carrée.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : volumes, unités, repérage
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le volume d'une pyramide",
        "partie": _P[4],
        "enonce": r"Une pyramide a pour base un carré de $9$ cm de côté et pour hauteur $10$ cm. Quel est son volume ?",
        "choix": [r"$270$ cm³", r"$810$ cm³", r"$30$ cm³", r"$405$ cm³"],
        "bonne": 0,
        "explication": r"""1. **Calculer l'aire de la base** : $\mathcal{B} = 9 \times 9 = 81$ cm² (figure).
2. **Écrire la formule** : $V = \dfrac{\mathcal{B} \times h}{3}$.
3. **Calculer** : $V = \dfrac{81 \times 10}{3} = \dfrac{810}{3} = 270$ cm³.

::: resultat
Le volume de la pyramide est $270$ cm³.
:::

::: attention Erreur fréquente
Oublier de diviser par $3$ ($810$ cm³) : on obtient le volume du pavé droit de même base et de même hauteur.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le volume d'un cône",
        "partie": _P[4],
        "enonce": r"Un cône de révolution a pour rayon $4$ cm et pour hauteur $7{,}5$ cm. Calculer son volume, arrondi au dixième.",
        "nature": "nombre",
        "reponses": ["125,7"],
        "acceptees": ["125,7", "125.7"],
        "refusees": ["377", "502,7", "31,4", "40"],
        "unite": "cm³",
        "placeholder": "un volume en cm³",
        "explication": r"""1. **Écrire la formule** : $V = \dfrac{\pi \times r^2 \times h}{3}$ (figure).
2. **Remplacer** : $V = \dfrac{\pi \times 4^2 \times 7{,}5}{3}$, soit $V = \dfrac{120\pi}{3} = 40\pi$ cm³ (valeur exacte).
3. **Arrondir à la fin** : $40\pi \approx 125{,}66$, soit $125{,}7$ cm³ au dixième.

::: resultat
Le volume du cône est d'environ $125{,}7$ cm³.
:::

::: attention Erreur fréquente
Prendre le diamètre $8$ cm au lieu du rayon (environ $502{,}7$ cm³) : dans $\pi \times r^2$, $r$ est le rayon.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des mètres cubes aux litres",
        "partie": _P[5],
        "enonce": r"$4{,}5$ m³ $= 450$ L.",
        "reponse": False,
        "explication": r"""1. **Rappeler les égalités** : $1$ m³ $= 1\,000$ dm³ et $1$ dm³ $= 1$ L (figure).
2. **Convertir** : $4{,}5$ m³ $= 4{,}5 \times 1\,000$ dm³, soit $4\,500$ dm³.
3. **Passer aux litres** : $4\,500$ dm³ $= 4\,500$ L.

::: resultat
Faux : $4{,}5$ m³ $= 4\,500$ L.
:::

::: attention Erreur fréquente
Multiplier par $100$ comme pour des aires : entre deux unités de volume voisines, le facteur est $1\,000$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Les coordonnées d'un sommet",
        "partie": _P[6],
        "enonce": r"Le pavé droit ci-dessous est muni d'un repère d'origine $R$ ; l'unité est le centimètre. Quelles sont les coordonnées du sommet $Z$ ?",
        "figure": "c4",
        "choix": [r"$(4\ ;\ 2\ ;\ 3)$", r"$(4\ ;\ 3\ ;\ 2)$", r"$(2\ ;\ 4\ ;\ 3)$", r"$(4\ ;\ 2\ ;\ 0)$"],
        "bonne": 0,
        "explication": r"""1. **Abscisse** : depuis $R$, on avance de $4$ le long de l'axe des abscisses (figure).
2. **Ordonnée, puis altitude** : on avance de $2$ en profondeur, puis on monte de $3$ jusqu'au sommet $Z$.
3. **Écrire dans l'ordre** : abscisse, puis ordonnée, puis altitude.

::: resultat
Le sommet $Z$ a pour coordonnées $(4\ ;\ 2\ ;\ 3)$.
:::

::: attention Erreur fréquente
Écrire $(4\ ;\ 2\ ;\ 0)$ : ce point est le coin du fond situé juste sous $Z$ ; $Z$ est sur la face du dessus, son altitude est $3$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le chapeau pointu",
        "partie": _P[4],
        "enonce": r"Un chapeau pointu a la forme d'un cône de révolution de sommet $K$ ; $H$ est le centre de sa base et $R$ un point du cercle de base, avec $HR = 9$ cm et $KR = 41$ cm. Cocher les affirmations vraies.",
        "choix": [
            r"La hauteur $KH$ du chapeau mesure $40$ cm.",
            r"Le volume exact du chapeau est $1\,080\pi$ cm³.",
            r"Le volume du chapeau est d'environ $10\,178{,}8$ cm³.",
            r"On calcule son volume par $\dfrac{\pi \times 9^2 \times 41}{3}$.",
            r"Le chapeau contient environ $3{,}4$ L.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Calculer la hauteur** : $KHR$ est rectangle en $H$, donc $KH^2 = 41^2 - 9^2$, soit $KH^2 = 1\,681 - 81 = 1\,600$ et $KH = 40$ cm (figure).
2. **Calculer le volume** : $V = \dfrac{\pi \times 9^2 \times 40}{3}$, soit $V = 1\,080\pi \approx 3\,392{,}9$ cm³.
3. **Convertir** : $3\,392{,}9$ cm³ $= 3\,392{,}9$ mL, soit environ $3{,}4$ L.

::: resultat
Vraies : la hauteur mesure $40$ cm ; le volume exact est $1\,080\pi$ cm³ ; le chapeau contient environ $3{,}4$ L.
:::

::: attention Erreur fréquente
Mettre la génératrice $41$ cm dans la formule du volume : il faut la hauteur, calculée avec le théorème de Pythagore.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solides droits et pyramides",
        "intro": "Le volume du pavé, du prisme droit et du cylindre, puis le vocabulaire de la pyramide : faces, arêtes, hauteur.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le cône, la perspective et les patrons",
        "intro": "Hauteur, rayon et génératrice d'un cône avec le théorème de Pythagore, puis dessins en perspective et patrons.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Volumes, contenances et repérage",
        "intro": "Le volume d'une pyramide et d'un cône, les conversions en litres, puis les coordonnées dans un pavé droit.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
