# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Géométrie dans l'espace » (3e, notion 247).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les six sections du cours ; quiz _P[0:2] (solides, perspective, patrons), _P[2:4] (volumes, aires, sections),
_P[4:6] (agrandissement-réduction, repérage).
Données différentes du cours (cône 4 et 9, cylindre 2 et 5, sphère 5 et 3, aquarium de 30 L, M(3 ; 2 ; 2), 40° N 40° E),
des exercices (pavés 8-5-3 et 8-5-6, cylindre 3 et 10, pyramide 6 et 9, cône 8 et 9, boules 3, 5, 6, patrons 2 cm,
6-4-3 et P(2 ; 3 ; 1), 35° N, cube 6, silo, cornet, Louvre, verre conique, aquarium 80-40-50, pyramide 9 et 12) et de la
fiche : nichoir pentagonal ; cône 3,6 et 8,5 (hauteur 7,7) ; boîte 3,5 et 9 ; pavé 5-4-2 ; cinq dessins de six carrés ;
cuve de 0,45 m³ ; cône 5 et 6 ; abri 4 × 4 × 2,2 + pyramide 1,8 ; pavé 12-5-4 coupé selon ADGF ; rapport 4 ; K(0° ; 72° E) ;
cône de 640 cm³ et rapport 3/4 ; pavé 4-2-3 et I(2 ; 1 ; 3) ; boîte 2,5 et 4 agrandie de rapport 3 ; montgolfière 6,5 m.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_247", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 247,
    "titre": "Géométrie dans l'espace",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : solides, perspective, patrons
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Faces, arêtes et sommets d'un prisme",
        "partie": _P[0],
        "enonce": r"Un nichoir à oiseaux a la forme d'un prisme droit dont les deux bases sont des pentagones (figure). Combien ce prisme a-t-il de faces, d'arêtes et de sommets ?",
        "figure": "a1_enonce",
        "choix": [
            r"$7$ faces, $15$ arêtes et $10$ sommets.",
            r"$6$ faces, $12$ arêtes et $8$ sommets.",
            r"$7$ faces, $10$ arêtes et $10$ sommets.",
            r"$5$ faces, $15$ arêtes et $10$ sommets.",
        ],
        "bonne": 0,
        "explication": r"""1. **Les faces** : les $2$ bases pentagonales, plus une face latérale rectangulaire pour chacun des $5$ côtés du pentagone : $2 + 5 = 7$ faces (figure).
2. **Les arêtes** : $5$ sur chaque base, soit $10$, plus les $5$ arêtes latérales qui relient les deux bases : $10 + 5 = 15$ arêtes.
3. **Les sommets** : ce sont les sommets des deux bases : $5 + 5 = 10$ sommets.

::: resultat
Le nichoir a $7$ faces, $15$ arêtes et $10$ sommets.
:::

::: attention Erreur fréquente
Reprendre les nombres du pavé droit ($6$ faces, $12$ arêtes, $8$ sommets) : ils ne valent que pour une base à $4$ côtés ; ici la base en a $5$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La hauteur d'un cône",
        "partie": _P[0],
        "enonce": r"Le cône de révolution de la figure a pour sommet $S$ et pour base le disque de centre $O$ et de rayon $OA = 3{,}6$ cm ; la génératrice $[SA]$ mesure $8{,}5$ cm. Affirmation : la hauteur de ce cône mesure $8{,}5$ cm.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **La hauteur** d'un cône est la longueur $SO$, du sommet au centre de la base, perpendiculaire à la base ; $[SA]$ est une génératrice, oblique (figure).
2. **Le triangle** $SOA$ est rectangle en $O$ et $[SA]$ en est l'hypoténuse : donc $SO < SA$.
3. **Le calcul** : $SO^2 = SA^2 - OA^2 = 8{,}5^2 - 3{,}6^2 = 72{,}25 - 12{,}96 = 59{,}29$, donc $SO = \sqrt{59{,}29} = 7{,}7$ cm.

::: resultat
Faux : la hauteur du cône mesure $7{,}7$ cm, pas $8{,}5$ cm.
:::

::: attention Erreur fréquente
Prendre une génératrice, le bord oblique du cône, pour sa hauteur : la hauteur est toujours perpendiculaire à la base.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le patron d'un cylindre",
        "partie": _P[1],
        "enonce": r"On fabrique une boîte cylindrique de rayon $3{,}5$ cm et de hauteur $9$ cm. Son patron comporte deux disques et un rectangle de largeur $9$ cm. Calculer la longueur de ce rectangle, arrondie au dixième de cm.",
        "nature": "nombre",
        "reponses": ["22,0"],
        "acceptees": ["22,0", "22"],
        "refusees": ["11,0", "11", "38,5", "44,0", "44"],
        "unite": "cm",
        "placeholder": "longueur en cm",
        "explication": r"""1. **Le pliage** : le rectangle s'enroule autour des deux disques ; sa longueur fait exactement le tour d'une base : c'est le périmètre du disque (figure).
2. **Le périmètre** : $L = 2 \times \pi \times 3{,}5 = 7\pi$ cm.
3. **L'arrondi** : $7\pi \approx 21{,}99$, soit $22{,}0$ cm au dixième.

::: resultat
$L = 7\pi \approx 22{,}0$ cm.
:::

::: attention Erreur fréquente
Calculer $\pi \times 3{,}5 \approx 11{,}0$ cm (oubli du facteur $2$) ou l'aire du disque, $\pi \times 3{,}5^2 \approx 38{,}5$ cm² : la longueur du rectangle est un périmètre.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Tracer une perspective cavalière",
        "partie": _P[1],
        "enonce": r"On dessine en perspective cavalière un pavé droit de $5$ cm de long, $4$ cm de profondeur et $2$ cm de haut. Ranger dans l'ordre les étapes du tracé.",
        "etapes": [
            r"Tracer la face avant en vraie grandeur : un rectangle de $5$ cm sur $2$ cm.",
            r"Tracer, à partir des sommets de la face avant, les fuyantes : toutes parallèles et raccourcies.",
            r"Relier les extrémités des fuyantes pour obtenir la face arrière.",
            r"Repasser en pointillés les arêtes cachées.",
        ],
        "explication": r"""1. **La face avant** est la seule dessinée en vraie grandeur : on commence par elle, un rectangle de $5$ cm sur $2$ cm (figure).
2. **Les fuyantes** partent des sommets de la face avant, toutes dans la même direction oblique et raccourcies ; en reliant leurs extrémités, on obtient la face arrière, identique à la face avant.
3. **Les arêtes cachées** ne se repèrent qu'une fois le pavé entier tracé : on les repasse en pointillés à la fin.

::: resultat
Face avant en vraie grandeur, fuyantes parallèles et raccourcies, face arrière, arêtes cachées en pointillés.
:::

::: attention Erreur fréquente
Tracer les fuyantes en vraie grandeur ou dans des directions différentes : elles sont toutes parallèles et raccourcies, sinon le pavé paraît déformé.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Reconnaître un patron du cube",
        "partie": _P[1],
        "enonce": r"Chacun des cinq dessins est formé de six carrés identiques (figure). Cocher toutes les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"Le dessin 1 est un patron du cube.",
            r"Le dessin 2 est un patron du cube.",
            r"Le dessin 3 est un patron du cube.",
            r"Le dessin 4 est un patron du cube.",
            r"Le dessin 5 est un patron du cube.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La méthode** : on choisit un carré comme fond de la boîte, puis on replie les autres en pensée ; c'est un patron si les six carrés couvrent les six faces, sans qu'aucun ne se superpose à un autre (figure).
2. **Les dessins 1, 3 et 5** se replient en un cube : chaque carré trouve une face différente.
3. **Les dessins 2 et 4** ne conviennent pas : dans le dessin 2 (deux rangées de trois carrés), les trois carrés de la rangée du haut se replient sur une même face ; dans le dessin 4, les deux carrés du haut se replient sur une même face. Des carrés se superposent et des faces restent ouvertes.

::: resultat
Vraies : le dessin 1 est un patron du cube ; le dessin 3 aussi ; le dessin 5 aussi.
:::

::: attention Erreur fréquente
Croire que six carrés qui se touchent par un côté forment toujours un patron : il faut vérifier le pliage ; le cube n'a que $11$ patrons différents.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : volumes, aires, sections
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des m³ aux litres",
        "partie": _P[2],
        "enonce": r"Une cuve de récupération d'eau de pluie a un volume de $0{,}45$ m³. Quelle est sa contenance ?",
        "choix": [r"$450$ L", r"$45$ L", r"$4\,500$ L", r"$0{,}45$ L"],
        "bonne": 0,
        "explication": r"""1. **Les égalités** : $1$ m³ $= 1\,000$ dm³ et $1$ dm³ $= 1$ L, donc $1$ m³ $= 1\,000$ L (figure).
2. **La conversion** : $0{,}45$ m³ $= 0{,}45 \times 1\,000$ dm³ $= 450$ dm³.
3. **En litres** : $450$ dm³ $= 450$ L.

::: resultat
La cuve contient $450$ L.
:::

::: attention Erreur fréquente
Multiplier par $10$ ou par $100$ comme pour des longueurs ou des aires : entre deux unités de volume voisines, le facteur est $1\,000$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le volume d'un cône",
        "partie": _P[2],
        "enonce": r"Affirmation : un cône de révolution de rayon $5$ cm et de hauteur $6$ cm a pour volume $50\pi$ cm³.",
        "reponse": True,
        "explication": r"""1. **La formule** : le volume d'un cône de rayon $r$ et de hauteur $h$ est $V = \dfrac{\pi r^2 h}{3}$ (figure).
2. **Le calcul** : $V = \dfrac{\pi \times 5^2 \times 6}{3} = \dfrac{150\pi}{3} = 50\pi$ cm³.
3. **L'ordre de grandeur** : $50\pi \approx 157{,}1$ cm³, le tiers des $150\pi$ cm³ du cylindre de même base et de même hauteur.

::: resultat
Vrai : $V = 50\pi \approx 157{,}1$ cm³.
:::

::: attention Erreur fréquente
Oublier de diviser par $3$ : on obtiendrait $150\pi$ cm³, le volume du cylindre de même base et de même hauteur.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le volume d'un solide composé",
        "partie": _P[2],
        "enonce": r"Un abri de jardin est formé d'un pavé droit à base carrée de côté $4$ m et de hauteur $2{,}2$ m, surmonté d'une pyramide de même base et de hauteur $1{,}8$ m (figure). Calculer le volume de l'abri.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["44,8"],
        "acceptees": ["44,8", "44,80"],
        "refusees": ["64", "35,2", "9,6"],
        "unite": "m³",
        "placeholder": "volume en m³",
        "explication": r"""1. **Découper** : l'abri est un pavé droit surmonté d'une pyramide ; on calcule les deux volumes, puis on les additionne (figure).
2. **Les deux volumes** : pavé $4 \times 4 \times 2{,}2 = 35{,}2$ m³ ; pyramide $\dfrac{4 \times 4 \times 1{,}8}{3} = \dfrac{28{,}8}{3} = 9{,}6$ m³.
3. **Additionner** : $35{,}2 + 9{,}6 = 44{,}8$ m³.

::: resultat
L'abri a un volume de $44{,}8$ m³.
:::

::: attention Erreur fréquente
Oublier de diviser le volume de la pyramide par $3$ : on trouverait $35{,}2 + 28{,}8 = 64$ m³.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "La nature d'une section",
        "partie": _P[3],
        "enonce": r"On coupe chaque solide par un plan. Associer chaque cas à la nature de la section obtenue.",
        "gauche": [
            r"Un pavé droit, par un plan parallèle à une face",
            r"Un cylindre, par un plan parallèle à sa base",
            r"Un cône, par un plan parallèle à sa base, entre la base et le sommet",
            r"Une sphère de rayon $R$, par un plan situé à une distance $d < R$ du centre",
        ],
        "droite": [
            r"un rectangle identique à cette face",
            r"un disque de même rayon que la base",
            r"un disque plus petit que la base",
            r"un cercle",
        ],
        "explication": r"""1. **Pavé et cylindre** : couper parallèlement à une face ou à la base redonne la même figure : le rectangle de la face, le disque de la base (figure).
2. **Le cône** : la section parallèle à la base est une réduction de la base, un disque d'autant plus petit qu'on s'approche du sommet.
3. **La sphère** : la section est un cercle de centre $H$, dont le rayon $r$ vérifie $r^2 = R^2 - d^2$.

::: resultat
Pavé : un rectangle identique à la face ; cylindre : un disque de même rayon ; cône : un disque plus petit ; sphère : un cercle.
:::

::: attention Erreur fréquente
Croire que le cône se coupe comme le cylindre, avec un disque de même rayon que la base : le cône se rétrécit vers son sommet.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une section qui traverse le pavé",
        "partie": _P[3],
        "enonce": r"Le pavé droit $ABCDEFGH$ a pour base le rectangle $ABFE$, avec $AB = 12$ cm et $BF = 5$ cm, et pour hauteur $AD = 4$ cm. On le coupe par le plan qui contient les arêtes $[AD]$ et $[FG]$ (figure). Cocher toutes les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"La section $ADGF$ est un rectangle.",
            r"$AF = 17$ cm.",
            r"L'aire de la section est $52$ cm².",
            r"La section $ADGF$ est un carré.",
            r"$AF = 13$ cm.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La nature** : le plan contient les deux arêtes verticales $[AD]$ et $[FG]$ : la section $ADGF$ est un rectangle, de côtés $AD = 4$ cm et $AF$ (figure).
2. **La longueur $AF$** : le triangle $ABF$ est rectangle en $B$ : $AF^2 = 12^2 + 5^2 = 144 + 25 = 169$, donc $AF = 13$ cm, et non $12 + 5 = 17$ cm.
3. **L'aire** : $13 \times 4 = 52$ cm². Ce rectangle n'est pas un carré, car $13 \ne 4$.

::: resultat
Vraies : $ADGF$ est un rectangle ; son aire est $52$ cm² ; $AF = 13$ cm.
:::

::: attention Erreur fréquente
Additionner les côtés ($12 + 5 = 17$ cm) au lieu d'appliquer le théorème de Pythagore dans le triangle $ABF$, rectangle en $B$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : agrandir, réduire, se repérer
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le volume après un agrandissement",
        "partie": _P[4],
        "enonce": r"On agrandit un pavé droit : toutes ses longueurs sont multipliées par $4$. Par combien son volume est-il multiplié ?",
        "choix": [r"Par $64$.", r"Par $16$.", r"Par $12$.", r"Par $4$."],
        "bonne": 0,
        "explication": r"""1. **La règle** : dans un agrandissement de rapport $k$, les volumes sont multipliés par $k^3$ (figure).
2. **Le calcul** : $k^3 = 4^3 = 4 \times 4 \times 4 = 64$.
3. **Le contrôle** : un cube agrandi de rapport $4$ se remplit de $4 \times 4 \times 4 = 64$ cubes identiques au cube de départ.

::: resultat
Le volume est multiplié par $64$.
:::

::: attention Erreur fréquente
Multiplier par $k^2 = 16$, le coefficient des aires, ou par $3 \times 4 = 12$ : un volume se multiplie par $k^3$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire une latitude",
        "partie": _P[5],
        "enonce": r"Affirmation : le point $K(0^\circ\ ;\ 72^\circ\ \text{E})$ est situé sur l'équateur.",
        "reponse": True,
        "explication": r"""1. **La latitude**, écrite en premier, mesure l'écart avec l'équateur, vu du centre de la Terre (figure).
2. **Ici** : la latitude de $K$ vaut $0^\circ$ : $K$ n'est ni au Nord ni au Sud, il est sur l'équateur.
3. **La longitude** $72^\circ$ E indique seulement sur quel méridien se trouve $K$, à l'Est de celui de Greenwich.

::: resultat
Vrai : $K$ est sur l'équateur, sur le méridien $72^\circ$ E.
:::

::: attention Erreur fréquente
Inverser latitude et longitude : la latitude s'écrit en premier ; une longitude de $0^\circ$ placerait le point sur le méridien de Greenwich, pas sur l'équateur.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le petit cône au sommet",
        "partie": _P[4],
        "enonce": r"Un cône a un volume de $640$ cm³. On le coupe par un plan parallèle à sa base ; le petit cône obtenu au sommet a une hauteur égale aux $\dfrac{3}{4}$ de celle du grand cône. Calculer le volume du petit cône.",
        "nature": "nombre",
        "reponses": ["270"],
        "acceptees": ["270"],
        "refusees": ["480", "360"],
        "unite": "cm³",
        "placeholder": "volume en cm³",
        "explication": r"""1. **La réduction** : le petit cône est une réduction du grand cône, de rapport $k = \dfrac{3}{4}$ (figure).
2. **Le coefficient des volumes** : $k^3 = \left(\dfrac{3}{4}\right)^3 = \dfrac{27}{64}$.
3. **Le calcul** : $640 \times \dfrac{27}{64} = 10 \times 27 = 270$ cm³.

::: resultat
Le petit cône a un volume de $270$ cm³.
:::

::: attention Erreur fréquente
Multiplier par $k = \dfrac{3}{4}$ ($480$ cm³) ou par $k^2 = \dfrac{9}{16}$ ($360$ cm³) : un volume se multiplie par $k^3$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Coordonnées dans un pavé droit",
        "partie": _P[5],
        "enonce": r"Le pavé droit de la figure mesure $4$ unités selon l'axe des abscisses, $2$ selon l'axe des ordonnées et $3$ selon l'axe des altitudes ; l'origine $O$ est l'un de ses sommets. $I$ est le centre de la face du dessus. Associer chaque point à ses coordonnées.",
        "figure": "c4_enonce",
        "gauche": [r"$A$", r"$B$", r"$C$", r"$I$"],
        "droite": [r"$(4\ ;\ 0\ ;\ 0)$", r"$(0\ ;\ 2\ ;\ 3)$", r"$(4\ ;\ 2\ ;\ 3)$", r"$(2\ ;\ 1\ ;\ 3)$"],
        "explication": r"""1. **L'ordre** : on lit l'abscisse $x$ (vers la droite), puis l'ordonnée $y$ (vers le fond), puis l'altitude $z$ (vers le haut) (figure).
2. **Les sommets** : $A$ est sur l'axe des abscisses, à $4$ : $(4\ ;\ 0\ ;\ 0)$ ; $B$ est en haut, au fond, au-dessus de l'axe des ordonnées : $(0\ ;\ 2\ ;\ 3)$ ; $C$, le sommet opposé à $O$, a toutes ses coordonnées maximales : $(4\ ;\ 2\ ;\ 3)$.
3. **Le centre $I$** de la face du dessus est au milieu de la longueur et de la profondeur, à l'altitude $3$ : $(2\ ;\ 1\ ;\ 3)$.

::: resultat
$A(4\ ;\ 0\ ;\ 0)$, $B(0\ ;\ 2\ ;\ 3)$, $C(4\ ;\ 2\ ;\ 3)$ et $I(2\ ;\ 1\ ;\ 3)$.
:::

::: attention Erreur fréquente
Écrire les coordonnées dans le désordre, par exemple l'altitude en deuxième : l'ordre est toujours abscisse, ordonnée, altitude.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une boîte cylindrique agrandie",
        "partie": _P[4],
        "enonce": r"Une boîte cylindrique a un rayon de $2{,}5$ cm et une hauteur de $4$ cm : son volume est $25\pi$ cm³. On l'agrandit de rapport $3$. Cocher toutes les affirmations vraies.",
        "choix": [
            r"Le rayon devient $7{,}5$ cm.",
            r"La hauteur devient $12$ cm.",
            r"Le volume devient $75\pi$ cm³.",
            r"L'aire de la base est multipliée par $3$.",
            r"Le volume devient $675\pi$ cm³.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Les longueurs** sont multipliées par $3$ : rayon $2{,}5 \times 3 = 7{,}5$ cm et hauteur $4 \times 3 = 12$ cm (vrai) (figure).
2. **L'aire de la base** est multipliée par $3^2 = 9$, pas par $3$ (faux) : $\pi \times 7{,}5^2 = 56{,}25\pi$ cm², contre $\pi \times 2{,}5^2 = 6{,}25\pi$ cm² avant.
3. **Le volume** est multiplié par $3^3 = 27$ : $25\pi \times 27 = 675\pi$ cm³ (vrai), contrôle $\pi \times 7{,}5^2 \times 12 = 675\pi$ ; $75\pi$ cm³ est faux.

::: resultat
Vraies : le rayon devient $7{,}5$ cm ; la hauteur devient $12$ cm ; le volume devient $675\pi$ cm³.
:::

::: attention Erreur fréquente
Multiplier le volume par le rapport $3$ ($75\pi$ cm³) : un volume se multiplie par $k^3 = 27$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solides, perspective et patrons",
        "intro": "Reconnaître les solides usuels, tracer et lire une perspective cavalière, reconnaître un patron.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Volumes, aires et sections",
        "intro": "Convertir en litres, calculer le volume d'un cône et d'un solide composé, reconnaître une section plane.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Agrandir, réduire, se repérer",
        "intro": "Effet d'un agrandissement ou d'une réduction sur les volumes ; coordonnées dans un pavé droit et sur la Terre.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
