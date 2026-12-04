# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lentilles minces et vision » (physique-chimie Seconde, notion 514).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (lentilles, foyers), _P[2:3] (construction), _P[3:5] (grandissement, œil).
Données différentes du cours, des exercices et de la fiche : loupe à texte ; f' = 4,5 cm ; schéma à 1 cm pour 4 cm
(FF' = 4,6 cm, f' = 9,2 cm) ; loupe de bijoutier (2,5 cm) et loupe de lecture (11 cm) ; carton sur une lentille ;
bougie de 7,2 cm à 28 cm d'une lentille de 12 cm (écran à 21 cm) ; lentille de 7,0 cm (Lune, 14, 10 et 5,0 cm) ;
γ = −2,5 (objet de 2,2 cm) ; banc à 55 cm et 88 cm (γ = −1,6) ; avion, aiguille, plein soleil, presbytie ;
éolienne de 120 m à 2,0 km (1,0 mm).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_514", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 514,
    "titre": "Lentilles minces et vision",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : lentilles convergentes, foyers et distance focale
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une loupe pour lire",
        "partie": _P[0],
        "enonce": r"Un élève regarde un texte de près à travers une lentille : les lettres paraissent agrandies. Cette lentille :",
        "choix": [
            "est convergente : ses bords sont plus minces que son centre",
            "est divergente : ses bords sont plus épais que son centre",
            "est convergente : ses bords sont plus épais que son centre",
            "est divergente : ses bords sont plus minces que son centre",
        ],
        "bonne": 0,
        "explication": r"""1. **L'observation** : un texte vu de près à travers la lentille paraît agrandi : c'est le signe d'une lentille convergente (figure).
2. **La forme** : une lentille convergente a les bords plus minces que le centre.
3. **Écarter les autres choix** : une lentille divergente a les bords plus épais que le centre, et un texte vu à travers elle paraît plus petit.

::: resultat
Elle est convergente : ses bords sont plus minces que son centre.
:::

::: attention Erreur fréquente
Associer « bords épais » à « lentille qui grossit » : c'est l'inverse ; la lentille qui grossit est bombée en son centre.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "De quel côté est le foyer objet ?",
        "partie": _P[1],
        "enonce": r"Une lentille convergente a une distance focale $f' = 4{,}5$ cm. Son foyer objet F est à $4{,}5$ cm de O, du côté où sort la lumière.",
        "reponse": False,
        "explication": r"""1. **Le foyer image** : les rayons parallèles à l'axe ressortent en passant par F$'$, du côté où sort la lumière, à $f' = 4{,}5$ cm de O (figure).
2. **Le foyer objet** : F est le symétrique de F$'$ par rapport à O : il est aussi à $4{,}5$ cm de O, mais du côté d'où vient la lumière.
3. **Conclure** : la distance est juste, le côté est faux. L'affirmation est fausse.

::: resultat
Faux : F est à $4{,}5$ cm de O, du côté d'où vient la lumière.
:::

::: attention Erreur fréquente
Placer F et F$'$ du même côté de la lentille : ils sont symétriques par rapport à O, de part et d'autre de la lentille.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La distance focale sur un schéma",
        "partie": _P[1],
        "enonce": r"Sur un schéma à l'échelle $1$ cm pour $4$ cm, les deux foyers F et F$'$ d'une lentille sont à $4{,}6$ cm l'un de l'autre (figure). Calculer la distance focale réelle $f'$ de cette lentille, en cm.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["9,2"],
        "acceptees": ["9,2", "9,20"],
        "refusees": ["18,4", "2,3", "4,6"],
        "tolerance": 0.05,
        "unite": "cm",
        "placeholder": "f'",
        "explication": r"""1. **Convertir** : sur le schéma, $FF' = 4{,}6$ cm ; en réalité, $FF' = 4{,}6 \times 4 = 18{,}4$ cm (figure).
2. **Les foyers sont symétriques** : F et F$'$ sont de part et d'autre de O, à la même distance $f'$ : $FF' = 2f'$.
3. **Calculer** : $f' = \dfrac{18{,}4}{2} = 9{,}2$ cm.

::: resultat
$f' = 9{,}2$ cm.
:::

::: attention Erreur fréquente
Prendre $FF'$ pour la distance focale : $f'$ se mesure de O à F$'$, soit la moitié de $FF'$, et non $18{,}4$ cm.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire le schéma d'une lentille",
        "partie": _P[0],
        "enonce": r"Associer chaque élément du schéma d'une lentille à sa description.",
        "gauche": [
            "l'axe optique",
            "le centre optique O",
            "le symbole d'une lentille convergente",
            "le symbole d'une lentille divergente",
        ],
        "droite": [
            "la droite perpendiculaire à la lentille qui passe par son centre",
            "le point de la lentille situé sur l'axe optique",
            "un segment aux pointes de flèche tournées vers l'extérieur",
            "un segment aux pointes de flèche tournées vers l'intérieur",
        ],
        "explication": r"""1. **L'axe** : l'axe optique est la droite perpendiculaire à la lentille qui passe par son centre ; il coupe la lentille au centre optique O (figure).
2. **La lentille convergente** : son symbole est un segment aux pointes de flèche tournées vers l'extérieur.
3. **La lentille divergente** : son symbole est un segment aux pointes de flèche tournées vers l'intérieur.

::: resultat
Axe optique : la perpendiculaire à la lentille passant par son centre ; O : le point de la lentille sur l'axe ; convergente : pointes vers l'extérieur ; divergente : pointes vers l'intérieur.
:::

::: attention Erreur fréquente
Inverser les deux symboles : les pointes tournées vers l'extérieur dessinent une lentille épaisse au centre, donc convergente.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux loupes",
        "partie": _P[1],
        "enonce": r"Une loupe de bijoutier a une distance focale de $2{,}5$ cm, une loupe de lecture de $11$ cm. Cocher les affirmations vraies.",
        "choix": [
            "La loupe de bijoutier est la plus convergente.",
            "Les faces de la loupe de lecture sont les plus bombées.",
            r"Au Soleil, la plus petite tache lumineuse derrière la loupe de lecture s'obtient avec la feuille à $11$ cm.",
            r"Les foyers F et F$'$ de la loupe de bijoutier sont à $5{,}0$ cm l'un de l'autre.",
            "Un rayon qui passe par le foyer objet d'une loupe ressort en passant par son foyer image.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Comparer** : plus la distance focale est courte, plus la lentille est convergente : la loupe de bijoutier ($2{,}5$ cm) dévie le plus la lumière (vrai) ; c'est elle qui a les faces les plus bombées (faux) (figure).
2. **Au Soleil** : les rayons, pratiquement parallèles, convergent au foyer image, à $11$ cm de la loupe de lecture (vrai).
3. **Les foyers** : $FF' = 2 \times 2{,}5 = 5{,}0$ cm (vrai) ; un rayon qui passe par le foyer objet ressort parallèle à l'axe (faux).

::: resultat
Vraies : la loupe de bijoutier est la plus convergente ; la tache la plus petite s'obtient à $11$ cm de la loupe de lecture ; les foyers de la loupe de bijoutier sont à $5{,}0$ cm l'un de l'autre.
:::

::: attention Erreur fréquente
Croire qu'une grande distance focale fait une lentille plus forte : c'est l'inverse, une lentille très convergente a une distance focale courte.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : construire l'image d'un objet
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un rayon mal tracé",
        "partie": _P[2],
        "enonce": r"Trois rayons issus du point B ont été tracés à travers une lentille convergente (figure). Lequel est mal tracé ?",
        "figure": "b1_enonce",
        "choix": [
            "le rayon (3) : passé par F, il devrait ressortir parallèle à l'axe",
            "le rayon (1) : passé par O, il devrait être dévié",
            "le rayon (2) : arrivé parallèle à l'axe, il devrait ressortir parallèle à l'axe",
            "aucun : les trois rayons sont correctement tracés",
        ],
        "bonne": 0,
        "explication": r"""1. **Le rayon (1)** : il passe par le centre optique O ; il n'est pas dévié : il est juste (figure).
2. **Le rayon (2)** : il arrive parallèle à l'axe et ressort en passant par F$'$ : il est juste.
3. **Le rayon (3)** : il passe par le foyer objet F ; il doit ressortir parallèle à l'axe, et non vers F$'$. Corrigé, il passe par B$'$, comme les deux autres.

::: resultat
Le rayon (3) est mal tracé : passé par F, il doit ressortir parallèle à l'axe.
:::

::: attention Erreur fréquente
Mélanger les deux règles des foyers : « parallèle à l'axe, puis par F$'$ » et « par F, puis parallèle à l'axe » sont symétriques.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une lentille à moitié cachée",
        "partie": _P[2],
        "enonce": r"On masque la moitié haute d'une lentille avec un carton. Sur l'écran, il ne reste que la moitié basse de l'image.",
        "reponse": False,
        "explication": r"""1. **Tous les rayons** : chaque point de l'objet envoie des rayons sur toute la lentille ; tous ceux qui la traversent se rejoignent au même point de l'image (figure).
2. **Avec le carton** : les rayons qui passent par la moitié basse suffisent à former chaque point de l'image.
3. **Conclure** : l'image reste entière, mais moins lumineuse, car elle reçoit moins de lumière. L'affirmation est fausse.

::: resultat
Faux : l'image reste entière, seulement moins lumineuse.
:::

::: attention Erreur fréquente
Croire que chaque partie de la lentille fabrique une partie de l'image : chaque point de l'image reçoit la lumière de toute la surface de la lentille.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Où placer l'écran ?",
        "partie": _P[2],
        "enonce": r"Une bougie de $7{,}2$ cm de haut est placée à $28$ cm d'une lentille de distance focale $f' = 12$ cm. Sur la construction à l'échelle $1$ cm pour $10$ cm (figure), on mesure $2{,}1$ cm entre la lentille et A$'$. À quelle distance de la lentille faut-il placer l'écran pour obtenir une image nette ? Répondre en cm.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["21"],
        "acceptees": ["21", "21,0"],
        "refusees": ["2,1", "12", "28"],
        "tolerance": 0.3,
        "unite": "cm",
        "placeholder": "distance",
        "explication": r"""1. **Lire la construction** : les rayons issus de B se coupent en B$'$ ; A$'$ est à $2{,}1$ cm de la lentille sur le schéma (figure).
2. **Convertir** : avec $1$ cm pour $10$ cm, $OA' = 2{,}1 \times 10 = 21$ cm.
3. **Placer l'écran** : l'image nette se forme en A$'$ ; l'écran doit être à $21$ cm derrière la lentille, où il recueille une image renversée.

::: resultat
L'écran doit être à $21$ cm de la lentille.
:::

::: attention Erreur fréquente
Placer l'écran au foyer image, à $12$ cm : seule l'image d'un objet très éloigné s'y forme ; pour une bougie à $28$ cm, l'image est plus loin.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La méthode de construction",
        "partie": _P[2],
        "enonce": r"Ranger dans l'ordre les étapes de la construction de l'image d'un objet AB par une lentille convergente.",
        "etapes": [
            "choisir une échelle qui fait tenir l'objet et l'image sur la feuille",
            r"placer la lentille, O, F et F$'$, puis l'objet AB",
            "tracer deux rayons particuliers issus de B",
            r"marquer B$'$ à l'intersection des rayons émergents",
            r"abaisser la perpendiculaire à l'axe depuis B$'$ pour placer A$'$",
        ],
        "explication": r"""1. **Préparer** : on choisit d'abord l'échelle, puis on place la lentille, ses foyers et l'objet (figure).
2. **Tracer** : deux rayons particuliers issus de B suffisent ; le troisième sert de vérification.
3. **Conclure** : B$'$ est à l'intersection des rayons émergents ; A$'$ est le pied de la perpendiculaire à l'axe abaissée depuis B$'$.

::: resultat
Échelle → lentille, foyers et objet → deux rayons issus de B → B$'$ à l'intersection → A$'$ au pied de la perpendiculaire.
:::

::: attention Erreur fréquente
Chercher A$'$ avec des rayons issus de A : A est sur l'axe, et ses rayons particuliers se confondent avec l'axe ; on construit B$'$, puis on en déduit A$'$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Selon la position de l'objet",
        "partie": _P[2],
        "enonce": r"Une lentille convergente a une distance focale de $7{,}0$ cm. Cocher les affirmations vraies.",
        "choix": [
            r"L'image de la Lune se forme pratiquement au foyer image, à $7{,}0$ cm de la lentille.",
            r"Un objet placé à $14$ cm donne une image de même taille, à $14$ cm derrière la lentille.",
            r"Un objet placé à $5{,}0$ cm donne une image réelle, que l'on peut recueillir sur un écran.",
            r"Un objet placé à $10$ cm donne une image réduite.",
            "Toutes les images recueillies sur un écran sont renversées.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Objet très éloigné** : les rayons de la Lune arrivent parallèles ; l'image se forme au foyer image, à $7{,}0$ cm (vrai) ; à $2f' = 14$ cm, l'objet donne une image de même taille, à $14$ cm derrière la lentille (vrai) (figure).
2. **Objet plus proche** : à $10$ cm, entre $2f'$ et F, l'image est agrandie et plus lointaine (faux pour « réduite ») ; à $5{,}0$ cm, entre F et O, les rayons émergents s'écartent : pas d'image réelle (faux).
3. **Le sens** : une image réelle donnée par une lentille convergente est toujours renversée (vrai).

::: resultat
Vraies : l'image de la Lune se forme au foyer image, à $7{,}0$ cm ; un objet à $14$ cm donne une image de même taille à $14$ cm ; les images recueillies sur un écran sont renversées.
:::

::: attention Erreur fréquente
Croire que tout objet placé devant une lentille convergente donne une image sur un écran : entre F et O, il n'y a pas d'image réelle (c'est le cas de la loupe).
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : grandissement et œil
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un grandissement",
        "partie": _P[3],
        "enonce": r"Une construction donne un grandissement $\gamma = -2{,}5$. L'image est :",
        "choix": [
            "renversée et $2{,}5$ fois plus grande que l'objet",
            "droite et $2{,}5$ fois plus grande que l'objet",
            "renversée et $2{,}5$ fois plus petite que l'objet",
            "impossible, car un grandissement ne peut pas être négatif",
        ],
        "bonne": 0,
        "explication": r"""1. **Le signe** : $\gamma < 0$ : l'image est renversée (figure).
2. **La valeur absolue** : $|\gamma| = 2{,}5$, supérieure à $1$ : l'image est agrandie, $2{,}5$ fois plus grande que l'objet.
3. **Un exemple** : un objet de $2{,}2$ cm donnerait une image de $2{,}5 \times 2{,}2 = 5{,}5$ cm, sous l'axe.

::: resultat
L'image est renversée et $2{,}5$ fois plus grande que l'objet.
:::

::: attention Erreur fréquente
Lire $-2{,}5$ comme une image « négative » ou impossible : le signe donne seulement le sens de l'image ; sa taille se lit sur $|\gamma|$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le cristallin qui se bombe",
        "partie": _P[4],
        "enonce": r"Pour voir net un objet proche, le cristallin se bombe : sa distance focale augmente.",
        "reponse": False,
        "explication": r"""1. **La forme** : plus une lentille est bombée, plus elle est convergente et plus sa distance focale est courte (figure).
2. **L'accommodation** : pour un objet proche, le cristallin se bombe ; sa distance focale diminue, ce qui ramène l'image sur la rétine.
3. **Conclure** : le cristallin se bombe bien, mais sa distance focale diminue. L'affirmation est fausse.

::: resultat
Faux : en se bombant, le cristallin raccourcit sa distance focale.
:::

::: attention Erreur fréquente
Associer « plus bombé » à « distance focale plus grande » : une lentille plus bombée dévie davantage la lumière, qui converge plus près d'elle.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le grandissement sur un banc",
        "partie": _P[3],
        "enonce": r"Sur un banc d'optique, un objet est placé à $55$ cm devant une lentille convergente ; son image nette se forme sur un écran, $88$ cm derrière la lentille (figure). Calculer le grandissement $\gamma$ (avec son signe).",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["-1,6"],
        "acceptees": ["-1,6", "-1,60", "−1,6"],
        "refusees": ["1,6", "-0,625", "0,625"],
        "tolerance": 0.01,
        "unite": "",
        "placeholder": "grandissement",
        "explication": r"""1. **Les positions** : comptées dans le sens de la lumière, $\overline{OA} = -55$ cm (objet avant la lentille) et $\overline{OA'} = +88$ cm (figure).
2. **Calculer** : $\gamma = \dfrac{\overline{OA'}}{\overline{OA}} = \dfrac{88}{-55} = -1{,}6$.
3. **Interpréter** : $\gamma < 0$, l'image est renversée ; $|\gamma| = 1{,}6 > 1$, elle est agrandie, $1{,}6$ fois plus grande que l'objet.

::: resultat
$\gamma = -1{,}6$.
:::

::: attention Erreur fréquente
Inverser le quotient : $\dfrac{-55}{88} \approx -0{,}63$ ; le grandissement compare l'image à l'objet, donc $\overline{OA'}$ va au numérateur.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "L'œil au quotidien",
        "partie": _P[4],
        "enonce": r"Associer chaque situation à ce qui se passe dans l'œil.",
        "gauche": [
            "regarder un avion très haut dans le ciel",
            "enfiler une aiguille",
            "sortir en plein soleil",
            r"à $60$ ans, ne plus pouvoir lire sans lunettes",
        ],
        "droite": [
            "cristallin au repos : l'image se forme au foyer, sur la rétine",
            "cristallin bombé : sa distance focale diminue",
            "l'iris rétrécit la pupille : moins de lumière entre",
            "presbytie : le cristallin ne se bombe plus assez",
        ],
        "explication": r"""1. **De loin** : l'avion est très éloigné ; son image se forme au foyer image, et l'œil au repos a sa rétine au foyer (figure).
2. **De près** : pour enfiler une aiguille, le cristallin se bombe et sa distance focale diminue : c'est l'accommodation ; avec l'âge, il perd sa souplesse : c'est la presbytie.
3. **La lumière** : l'iris, qui joue le rôle du diaphragme, règle la quantité de lumière : en plein soleil, il rétrécit la pupille.

::: resultat
Avion : cristallin au repos, image au foyer ; aiguille : cristallin bombé ; plein soleil : l'iris rétrécit la pupille ; à $60$ ans : presbytie.
:::

::: attention Erreur fréquente
Croire que la presbytie gêne la vision de loin : le presbyte voit net au loin ; c'est la vision de près qui devient floue.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une éolienne sur la rétine",
        "partie": _P[4],
        "enonce": r"Un randonneur regarde une éolienne de $120$ m de haut, située à $2{,}0$ km. On modélise son œil par l'œil réduit, la rétine étant à $17$ mm de la lentille. Cocher les affirmations vraies.",
        "choix": [
            "L'image de l'éolienne se forme pratiquement au foyer image de l'œil.",
            r"Sur la rétine, l'image mesure environ $1{,}0$ mm.",
            r"Le grandissement vaut environ $+8{,}5 \times 10^{-6}$.",
            r"À $1{,}0$ km de l'éolienne, son image mesurerait environ $2{,}0$ mm.",
            r"On peut calculer avec $120$ m, $17$ mm et $2{,}0$ km sans convertir les unités.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Objet très éloigné** : à $2{,}0$ km, les rayons arrivent pratiquement parallèles : l'image se forme au foyer image, sur la rétine (vrai) (figure).
2. **Thalès** : le rayon issu du haut de l'éolienne passe par O sans être dévié : en mètres, $A'B' = 120 \times \dfrac{0{,}017}{2\,000} \approx 1{,}0 \times 10^{-3}$ m, soit $1{,}0$ mm (vrai) ; sans conversion, le calcul n'a pas de sens (faux).
3. **Le grandissement** : $\gamma = \dfrac{0{,}017}{-2\,000} \approx -8{,}5 \times 10^{-6}$, négatif car l'image est renversée (faux) ; à $1{,}0$ km, la distance est divisée par $2$ et l'image mesure environ $2{,}0$ mm (vrai).

::: resultat
Vraies : l'image se forme au foyer image ; elle mesure environ $1{,}0$ mm ; à $1{,}0$ km, elle mesurerait environ $2{,}0$ mm.
:::

::: attention Erreur fréquente
Oublier de convertir : $120 \times \dfrac{17}{2{,}0} = 1\,020$ est un résultat absurde ; toutes les longueurs doivent être dans la même unité.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lentilles convergentes et foyers",
        "intro": "Reconnaître une lentille convergente, axe et centre optique, foyers objet et image, distance focale.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Construire l'image d'un objet",
        "intro": "Les trois rayons particuliers, la construction à l'échelle, l'image réelle et renversée, la position de l'objet.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Grandissement et vision",
        "intro": "Calculer et interpréter un grandissement, le modèle de l'œil réduit, l'accommodation et la taille d'une image sur la rétine.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
