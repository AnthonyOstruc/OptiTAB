# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les constituants de l'atome » (physique-chimie 3e, notion 519).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (modèle, charges),
_P[2:4] (Z et A, atome presque vide), _P[4:6] (masse, ions).
Données différentes du cours (carbone, aluminium, sodium, hélium, oxygène, chlore, fer, carbone 14, oxygène 18,
bille de 1 cm, cheveu, proton/électron, Na+, Cl-) et des exercices (lithium, hélium 3 et 4, aluminium, fer 56 et 58,
cuivre et Cu2+, feuille d'or, feuille d'aluminium, stade, ballon) : atome de bore et atome à 7 protons (dessins),
phosphore 15 p / 16 n, noyau d'azote, atome à 4 protons et 5 neutrons ; silicium case 14, potassium 39,
magnésium 24 et 26, proton / atome de potassium / virus / globule rouge / grain de sable, balle de ping-pong de 4 cm ;
fluor 19 (masse, électrons), ion calcium Ca2+ des eaux minérales, ion sulfure S2-. Épreuve : le zinc (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_519", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 519,
    "titre": "Les constituants de l'atome",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : modèle de l'atome et charges
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le noyau",
        "partie": _P[0],
        "enonce": r"Quelles particules forment le noyau d’un atome ?",
        "choix": [
            r"Des protons et des neutrons.",
            r"Des protons et des électrons.",
            r"Des électrons seulement.",
            r"Des neutrons et des électrons.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le noyau**, au centre de l’atome, est formé de protons et de neutrons, appelés ensemble les nucléons (figure).
2. **Les électrons** ne sont pas dans le noyau : ils se répartissent autour, dans un espace beaucoup plus grand.
3. **Écarter les pièges** : toutes les autres réponses placent des électrons dans le noyau.

::: resultat
Le noyau est formé de protons et de neutrons, les nucléons.
:::

::: attention Erreur fréquente
Mettre les électrons dans le noyau : ils sont autour, très loin à l’échelle du noyau.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des électrons sur des routes ?",
        "partie": _P[0],
        "enonce": r"Sur les schémas d’atomes, les électrons sont souvent dessinés sur des cercles en pointillés autour du noyau. Affirmation : « Les électrons parcourent ces cercles, comme des voitures sur une route. »",
        "reponse": False,
        "explication": r"""1. **Les cercles en pointillés** ne sont qu’un repère du dessin, pour placer les électrons autour du noyau (figure).
2. **Le modèle** dit seulement que les électrons se déplacent très vite autour du noyau, répartis dans un « nuage » : ils ne suivent pas de trajet précis.
3. **Conclure** : l’affirmation est fausse.

::: resultat
Faux : les électrons ne suivent pas de route ; ils sont répartis autour du noyau.
:::

::: attention Erreur fréquente
Prendre le dessin pour la réalité : un schéma d’atome est un modèle simplifié, sans échelle.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les électrons du phosphore",
        "partie": _P[1],
        "enonce": r"Un atome de phosphore possède $15$ protons et $16$ neutrons. Combien d’électrons possède-t-il ?",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["16", "31", "1", "0"],
        "placeholder": "nombre d’électrons",
        "explication": r"""1. **Un atome est électriquement neutre** : il a autant d’électrons que de protons (figure).
2. **Les protons** : $15$, soit une charge $+15\,e$ ; il faut donc $15$ électrons, de charge $-15\,e$.
3. **Les neutrons** ne portent pas de charge : leur nombre ($16$) n’intervient pas.

::: resultat
L’atome de phosphore possède $15$ électrons.
:::

::: attention Erreur fréquente
Donner le nombre de neutrons ($16$) ou de nucléons ($31$) : la neutralité se lit sur les protons.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre charges électriques",
        "partie": _P[1],
        "enonce": r"Associer chaque particule, ou groupe de particules, à sa charge électrique.",
        "gauche": [r"Un proton", r"Un électron", r"Un neutron", r"Le noyau d’un atome d’azote ($7$ protons et $7$ neutrons)"],
        "droite": [r"$+e$", r"$-e$", r"Aucune charge", r"$+7\,e$"],
        "explication": r"""1. **Les charges des particules** : proton $+e$, électron $-e$, exactement opposées ; le neutron ne porte pas de charge (figure).
2. **Le noyau d’azote** : $7 \times (+e) = +7\,e$ pour les protons, rien pour les $7$ neutrons.
3. **Conclure** : la charge du noyau vaut $+7\,e$, et non $+14\,e$.

::: resultat
Proton : $+e$ ; électron : $-e$ ; neutron : aucune charge ; noyau d’azote : $+7\,e$.
:::

::: attention Erreur fréquente
Compter les neutrons dans la charge du noyau ($+14\,e$) : seuls les protons sont chargés.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire un modèle d’atome",
        "partie": _P[1],
        "enonce": r"Le schéma représente un atome (figure). Cocher les affirmations justes.",
        "choix": [
            r"Son noyau porte la charge $+4\,e$.",
            r"Son noyau porte la charge $+9\,e$.",
            r"L’atome est électriquement neutre.",
            r"Il est neutre parce qu’il a autant de neutrons que d’électrons.",
            r"Ses électrons portent ensemble la charge $-4\,e$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Compter sur le schéma** : $4$ protons (rouges), $5$ neutrons (gris) et $4$ électrons (bleus) (figure).
2. **Les charges** : noyau $4 \times (+e) = +4\,e$, les neutrons ne comptent pas ; électrons $4 \times (-e) = -4\,e$.
3. **Le total** : $+4\,e - 4\,e = 0$ ; l’atome est neutre parce qu’il a autant d’électrons que de **protons** ; il a d’ailleurs $5$ neutrons pour $4$ électrons.

::: resultat
Vraies : noyau de charge $+4\,e$ ; atome neutre ; électrons de charge $-4\,e$.
:::

::: attention Erreur fréquente
Compter les $9$ nucléons pour la charge du noyau : les $5$ neutrons ne portent aucune charge.
:::""",
        "figure": "a5_enonce",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : Z et A, un atome presque vide
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une case de la classification",
        "partie": _P[2],
        "enonce": r"Dans la classification périodique, le silicium Si occupe la case numéro $14$. Que peut-on en déduire ?",
        "choix": [
            r"Le noyau d’un atome de silicium contient $14$ protons.",
            r"Le noyau d’un atome de silicium contient $14$ neutrons.",
            r"Le noyau d’un atome de silicium contient $14$ nucléons en tout.",
            r"Un atome de silicium contient $14$ particules en tout.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le numéro de la case** est le numéro atomique : $Z = 14$ (figure).
2. **$Z$ est le nombre de protons** du noyau : tous les atomes de silicium ont $14$ protons.
3. **Les pièges** : les neutrons et les nucléons ne se lisent pas dans la case, il faudrait connaître $A$ ; et l’atome a aussi $14$ électrons.

::: resultat
Le noyau d’un atome de silicium contient $14$ protons.
:::

::: attention Erreur fréquente
Confondre $Z$ et $A$ : $Z$ compte seulement les protons, $A$ compte les protons et les neutrons.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les neutrons du potassium",
        "partie": _P[2],
        "enonce": r"L’atome de potassium le plus courant se note ${}^{39}_{19}\text{K}$. Combien de neutrons son noyau contient-il ?",
        "nature": "nombre",
        "reponses": ["20"],
        "acceptees": ["20"],
        "refusees": ["39", "19", "58"],
        "placeholder": "nombre de neutrons",
        "explication": r"""1. **Lire la notation** ${}^{A}_{Z}\text{X}$ : $A = 39$ nucléons en haut, $Z = 19$ protons en bas (figure).
2. **Appliquer la relation** : $N = A - Z$.
3. **Calculer** : $39 - 19 = 20$ neutrons.

::: resultat
Le noyau contient $20$ neutrons.
:::

::: attention Erreur fréquente
Répondre $39$ : c’est le nombre de nucléons $A$, protons compris.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Deux atomes de magnésium",
        "partie": _P[2],
        "enonce": r"Le magnésium naturel contient notamment les atomes ${}^{24}_{12}\text{Mg}$ et ${}^{26}_{12}\text{Mg}$. Affirmation : « Ce sont deux isotopes du même élément, le magnésium. »",
        "reponse": True,
        "explication": r"""1. **Comparer les protons** : $Z = 12$ pour les deux atomes, donc $12$ protons chacun (figure).
2. **Comparer les neutrons** : $24 - 12 = 12$ et $26 - 12 = 14$ : ils diffèrent.
3. **Conclure** : même $Z$, nombres de neutrons différents : ce sont deux isotopes du magnésium. L’affirmation est vraie.

::: resultat
Vrai : même nombre de protons ($12$), nombres de neutrons différents ($12$ et $14$).
:::

::: attention Erreur fréquente
Croire que deux atomes de $A$ différents sont deux éléments différents : c’est $Z$ qui définit l’élément.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du noyau au grain de sable",
        "partie": _P[3],
        "enonce": r"Ranger ces objets du plus petit au plus grand.",
        "etapes": [
            r"Un noyau d’hydrogène (un proton) : $1{,}7 \times 10^{-15}$ m.",
            r"Un atome de potassium : $4{,}5 \times 10^{-10}$ m.",
            r"Un virus de la grippe : $1 \times 10^{-7}$ m.",
            r"Un globule rouge : $7 \times 10^{-6}$ m.",
            r"Un grain de sable fin : $2 \times 10^{-4}$ m.",
        ],
        "explication": r"""1. **Comparer les exposants** : avec des puissances de $10$, c’est d’abord l’exposant qui décide ; $-15 < -10 < -7 < -6 < -4$ (figure).
2. **Le plus petit** est le noyau ($10^{-15}$ m), puis l’atome ($10^{-10}$ m), bien plus grand que son noyau.
3. **Ensuite** viennent le virus ($10^{-7}$ m), le globule rouge ($10^{-6}$ m) et le grain de sable ($10^{-4}$ m).

::: resultat
Du plus petit au plus grand : noyau, atome, virus, globule rouge, grain de sable.
:::

::: attention Erreur fréquente
Placer $10^{-15}$ après $10^{-4}$ parce que $15 > 4$ : plus l’exposant négatif est grand en valeur, plus la longueur est petite.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Un atome agrandi",
        "partie": _P[3],
        "enonce": r"Le noyau d’un atome est environ $100\,000$ fois plus petit que l’atome. On imagine un atome agrandi pour que son noyau ait la taille d’une balle de ping-pong de $4$ cm. Quel serait alors le diamètre de l’atome ?",
        "choix": [r"Environ $4$ km.", r"Environ $4$ m.", r"Environ $400$ m.", r"Environ $40$ km."],
        "bonne": 0,
        "explication": r"""1. **Multiplier par le rapport** : $4 \times 100\,000 = 400\,000$ cm (figure).
2. **Convertir** : $400\,000$ cm $= 4\,000$ m $= 4$ km.
3. **Interpréter** : une balle au centre d’une sphère de $4$ km, et du vide entre les deux : la matière est lacunaire.

::: resultat
L’atome mesurerait environ $4$ km de diamètre.
:::

::: attention Erreur fréquente
Se tromper dans la conversion : $100$ cm font $1$ m et $1\,000$ m font $1$ km, donc $400\,000$ cm font $4$ km.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : masse de l'atome, ions
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Où est la masse ?",
        "partie": _P[4],
        "enonce": r"Où se trouve presque toute la masse d’un atome ?",
        "choix": [
            r"Dans son noyau.",
            r"Dans ses électrons, qui occupent presque tout le volume.",
            r"Moitié dans le noyau, moitié dans les électrons.",
            r"Dans le vide entre le noyau et les électrons.",
        ],
        "bonne": 0,
        "explication": r"""1. **Les masses** : un proton et un neutron ont presque la même masse ; un électron est environ $1\,800$ fois plus léger (figure).
2. **Le noyau** regroupe tous les protons et les neutrons : il porte presque toute la masse, dans un volume minuscule.
3. **Les électrons** occupent presque tout le volume mais ne pèsent presque rien ; le vide, lui, n’a pas de masse.

::: resultat
Presque toute la masse d’un atome est concentrée dans son noyau.
:::

::: attention Erreur fréquente
Croire que la partie la plus grande est la plus lourde : le noyau est minuscule, mais il porte presque toute la masse.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La masse d’un atome de fluor",
        "partie": _P[4],
        "enonce": r"Un atome de fluor ${}^{19}_{9}\text{F}$ possède $19$ nucléons, de masse $1{,}67 \times 10^{-27}$ kg chacun environ. Sa masse s’écrit $m \approx \ldots \times 10^{-27}$ kg. Quel nombre faut-il écrire à la place des points ?",
        "nature": "nombre",
        "reponses": ["31,7"],
        "tolerance": 0.05,
        "acceptees": ["31,7", "31,73", "31.7", "31.73"],
        "refusees": ["15,03", "16,7", "1,67", "19"],
        "placeholder": "nombre devant 10⁻²⁷",
        "explication": r"""1. **Négliger les électrons** : la masse de l’atome est pratiquement celle de ses nucléons (figure).
2. **Multiplier** : $19 \times 1{,}67 \times 10^{-27} = 31{,}73 \times 10^{-27}$ kg.
3. **Arrondir** : $m \approx 31{,}7 \times 10^{-27}$ kg, soit $3{,}17 \times 10^{-26}$ kg en notation scientifique.

::: resultat
$m \approx 31{,}7 \times 10^{-27}$ kg.
:::

::: attention Erreur fréquente
Ne multiplier que par les $9$ protons : les $10$ neutrons ont presque la même masse, il faut compter les $19$ nucléons.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La part des électrons",
        "partie": _P[4],
        "enonce": r"Un atome de fluor a une masse d’environ $3{,}2 \times 10^{-26}$ kg ; il possède $9$ électrons, de masse $9{,}11 \times 10^{-31}$ kg chacun. Affirmation : « Ces $9$ électrons représentent une part importante de la masse de l’atome. »",
        "reponse": False,
        "explication": r"""1. **Masse des électrons** : $9 \times 9{,}11 \times 10^{-31} \approx 8{,}2 \times 10^{-30}$ kg (figure).
2. **Comparer** avec la masse de l’atome : $\dfrac{3{,}2 \times 10^{-26}}{8{,}2 \times 10^{-30}} \approx 3\,900$.
3. **Conclure** : les électrons pèsent environ $3\,900$ fois moins que l’atome, leur part est négligeable ; l’affirmation est fausse.

::: resultat
Faux : les électrons pèsent environ $3\,900$ fois moins que l’atome ; leur masse est négligeable.
:::

::: attention Erreur fréquente
Penser que $9$ particules pèsent forcément beaucoup : un électron est environ $1\,800$ fois plus léger qu’un nucléon.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "L’ion calcium",
        "partie": _P[5],
        "enonce": r"Le calcium a pour numéro atomique $Z = 20$. Les eaux minérales contiennent des ions calcium $\text{Ca}^{2+}$. Cocher les affirmations justes.",
        "choix": [
            r"L’atome de calcium a gagné $2$ électrons pour former cet ion.",
            r"L’ion $\text{Ca}^{2+}$ possède $18$ électrons.",
            r"L’ion a le même noyau que l’atome de calcium.",
            r"L’ion $\text{Ca}^{2+}$ possède $18$ protons.",
            r"C’est un ion positif.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le signe $2+$** : l’atome a **perdu** $2$ électrons ; il a plus de charges $+$ que de charges $-$, c’est un ion positif (figure).
2. **Les électrons** : $20 - 2 = 18$.
3. **Le noyau ne change pas** : toujours $20$ protons, c’est toujours du calcium.

::: resultat
Vraies : $18$ électrons ; même noyau que l’atome ; ion positif.
:::

::: attention Erreur fréquente
Croire qu’un ion $2+$ a gagné $2$ électrons : gagner des électrons, qui sont négatifs, rendrait l’ion négatif.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Un atome qui gagne des électrons",
        "partie": _P[5],
        "enonce": r"Un atome de soufre ($16$ protons, $16$ électrons) gagne $2$ électrons. Que devient-il ?",
        "choix": [
            r"L’ion $\text{S}^{2-}$, qui a $18$ électrons.",
            r"L’ion $\text{S}^{2+}$, qui a $18$ électrons.",
            r"L’ion $\text{S}^{2-}$, qui a $14$ électrons.",
            r"Un atome d’argon, puisqu’il a maintenant $18$ électrons comme l’argon.",
        ],
        "bonne": 0,
        "explication": r"""1. **Compter les électrons** : $16 + 2 = 18$ (figure).
2. **Calculer la charge** : $+16\,e - 18\,e = -2\,e$ : c’est l’ion négatif $\text{S}^{2-}$.
3. **Le noyau ne change pas** : $16$ protons, c’est toujours du soufre ; un atome d’argon a $18$ protons.

::: resultat
Il devient l’ion sulfure $\text{S}^{2-}$, avec $16$ protons et $18$ électrons.
:::

::: attention Erreur fréquente
Identifier l’élément par ses électrons : c’est le nombre de protons, inchangé, qui fixe l’élément.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le modèle de l’atome et ses charges",
        "intro": "Noyau et électrons, protons et neutrons, charges des particules, neutralité de l’atome.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Numéro atomique, nucléons et tailles",
        "intro": "Lire Z et A, compter les neutrons, isotopes, classification, comparer des tailles avec les puissances de 10.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Masse de l’atome et ions",
        "intro": "Masse concentrée dans le noyau, masse d’un atome, électrons négligeables, ions positifs et négatifs.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
