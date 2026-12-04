# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Modéliser une action par une force » (physique-chimie Seconde, notion 509).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à VI du cours (cours_511.txt) ; quiz _P[0:2], _P[2:4], _P[4:6].
Données différentes du cours, des exercices et de la fiche : boussole ; fléchette ; remorqueur (9 000 N, 1 cm pour
2 000 N) ; voile, parachutiste, peigne, amarre ; laisse d'un chien (30 N, 1 cm pour 10 N) ; fusée et gaz ;
distance triplée ; Jupiter et Europe ; sonde au-dessus de Vénus (1 200 kg, 250 km) ; marteau et clou (2 000 N) ;
valise de 23 kg ; pot de fleurs suspendu (3,0 kg) ; dynamomètre (34,3 N) ; enceinte sur une étagère, lustre ;
programme des longueurs de flèches (1 cm pour 5 N).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_509", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 509,
    "titre": "Modéliser une action par une force",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : actions mécaniques et forces
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'aiguille d'une boussole",
        "partie": _P[0],
        "enonce": r"Personne ne touche l'aiguille d'une boussole, et pourtant elle tourne pour indiquer le nord : la Terre agit sur elle. L'action de la Terre sur l'aiguille est :",
        "figure": "a1_enonce",
        "choix": [
            "une action à distance",
            "une action de contact, car l'aiguille touche son pivot",
            "une action de contact exercée par le boîtier",
            "aucune action : l'aiguille s'oriente toute seule",
        ],
        "bonne": 0,
        "explication": r"""1. **Le contact** : l'aiguille ne touche que son pivot ; la Terre ne la touche pas (figure).
2. **L'effet** : l'aiguille tourne, son mouvement est modifié : un objet agit sur elle ; c'est la Terre, par son magnétisme, comme un aimant.
3. **Conclure** : l'action s'exerce sans contact : c'est une action à distance.

::: resultat
Une action à distance.
:::

::: attention Erreur fréquente
Attribuer l'action au pivot parce qu'il touche l'aiguille : le pivot la soutient (action de contact), mais ce n'est pas lui qui la fait tourner vers le nord.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une fléchette en vol",
        "partie": _P[0],
        "enonce": r"Une fois lâchée, la fléchette continue de subir l'action de la main du joueur pendant tout son vol.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Pendant le lancer** : la main touche la fléchette et la met en mouvement : action de contact (figure).
2. **Après le lâcher** : la main ne touche plus la fléchette ; une action de contact cesse dès que le contact cesse.
3. **En vol** : seules agissent la Terre (à distance) et l'air (contact) ; l'affirmation est fausse.

::: resultat
Faux : la main n'agit plus une fois la fléchette lâchée ; en vol, seules la Terre et l'air agissent.
:::

::: attention Erreur fréquente
Croire que la fléchette avance « grâce à la force de la main » qu'elle emporterait avec elle : une force n'existe que pendant l'action ; elle ne se stocke pas dans l'objet.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le câble d'un remorqueur",
        "partie": _P[1],
        "enonce": r"Le câble d'un remorqueur tire un navire avec une force de $9\,000$ N. Avec l'échelle $1$ cm pour $2\,000$ N, quelle est la longueur de la flèche qui représente cette force, en cm ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["4,5"],
        "acceptees": ["4,5"],
        "refusees": ["0,22", "18", "45"],
        "tolerance": 0.05,
        "unite": "cm",
        "placeholder": "longueur",
        "explication": r"""1. **L'échelle** : $1$ cm représente $2\,000$ N (figure).
2. **Diviser** : $L = \dfrac{9\,000}{2\,000} = 4{,}5$ cm.
3. **Tracer** : la flèche part du point A où le câble est attaché au navire, le long du câble, vers le remorqueur.

::: resultat
$L = 4{,}5$ cm.
:::

::: attention Erreur fréquente
Diviser l'échelle par la force : $\dfrac{2\,000}{9\,000} \approx 0{,}22$ cm, une flèche minuscule ; la longueur vaut la norme divisée par la valeur représentée par $1$ cm.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Qui agit ?",
        "partie": _P[0],
        "enonce": r"Associer chaque situation à l'objet qui agit et au type d'action.",
        "gauche": [
            "La voile d'un bateau est gonflée par…",
            "Un parachutiste est attiré vers le sol par…",
            "Des cheveux sont attirés, sans être touchés, par…",
            "Une barque est retenue au quai par…",
        ],
        "droite": [
            "le vent : action de contact",
            "la Terre : action à distance",
            "un peigne frotté : action à distance",
            "son amarre : action de contact",
        ],
        "explication": r"""1. **Les contacts** : le vent touche la voile sur toute sa surface, l'amarre est attachée à la barque : actions de contact (figure).
2. **Sans contact** : la Terre attire le parachutiste à distance ; le peigne frotté attire les cheveux à distance, par une action électrique.
3. **Conclure** : on cherche d'abord l'objet qui agit, puis on se demande s'il touche le système.

::: resultat
Voile → le vent, contact ; parachutiste → la Terre, à distance ; cheveux → le peigne frotté, à distance ; barque → l'amarre, contact.
:::

::: attention Erreur fréquente
Classer l'action du vent « à distance » parce que l'air est invisible : l'air touche la voile ; son action est de contact.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La laisse d'un chien",
        "partie": _P[1],
        "enonce": r"La laisse, attachée au collier d'un chien au point C, tire le chien avec une force de $30$ N (figure). Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            "Le point d'application de la force est le point C, où la laisse est attachée.",
            "La force a la direction de la laisse.",
            r"Cette force se note $\vec{F}_{\mathrm{chien/laisse}}$.",
            r"Avec l'échelle $1$ cm pour $10$ N, sa flèche mesure $3{,}0$ cm.",
            "La norme de cette force s'exprime en kilogrammes.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Point d'application et direction** : la laisse agit là où elle est attachée, au point C (vrai), et elle tire le long de la laisse (vrai) (figure).
2. **La notation** : la laisse agit sur le chien : $\vec{F}_{\mathrm{laisse/chien}}$ ; $\vec{F}_{\mathrm{chien/laisse}}$ désigne la force exercée par le chien sur la laisse (faux).
3. **La norme** : $30$ N, en newtons, pas en kilogrammes (faux) ; avec $1$ cm pour $10$ N, la flèche mesure $\dfrac{30}{10} = 3{,}0$ cm (vrai).

::: resultat
Vraies : le point d'application est le point C ; la force a la direction de la laisse ; sa flèche mesure $3{,}0$ cm.
:::

::: attention Erreur fréquente
Inverser la notation : dans $\vec{F}_{\mathrm{A/B}}$, A est l'objet qui agit et B celui qui subit ; ici, c'est la laisse qui agit sur le chien.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : actions réciproques et gravitation
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le décollage d'une fusée",
        "partie": _P[2],
        "enonce": r"Au décollage, une fusée éjecte des gaz vers le bas : elle exerce sur eux une force dirigée vers le bas. La force exercée par les gaz sur la fusée est :",
        "figure": "b1_enonce",
        "choix": [
            "dirigée vers le haut, de même norme que la force exercée par la fusée sur les gaz",
            "dirigée vers le bas, comme les gaz éjectés",
            "dirigée vers le haut, mais plus faible que la force exercée par la fusée sur les gaz",
            "nulle, car les gaz ne touchent pas le sol",
        ],
        "bonne": 0,
        "explication": r"""1. **L'interaction** : la fusée et les gaz agissent l'un sur l'autre (figure).
2. **Le principe des actions réciproques** : $\vec{F}_{\mathrm{gaz/fusée}} = -\vec{F}_{\mathrm{fusée/gaz}}$ : même direction, même norme, sens opposé.
3. **Conclure** : la fusée pousse les gaz vers le bas, les gaz poussent la fusée vers le haut, avec une force de même norme ; c'est cette force qui la fait décoller.

::: resultat
Dirigée vers le haut, de même norme que la force exercée par la fusée sur les gaz.
:::

::: attention Erreur fréquente
Croire que la fusée décolle en « s'appuyant sur le sol » : dans l'espace, il n'y a pas de sol, et pourtant elle accélère ; ce sont les gaz éjectés qui la poussent.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une distance triplée",
        "partie": _P[3],
        "enonce": r"Si la distance entre les centres de deux astres est multipliée par $3$, la force d'attraction entre eux est divisée par $3$.",
        "reponse": False,
        "explication": r"""1. **La loi** : $F = G\,\dfrac{m_A\,m_B}{d^2}$ : la distance intervient au carré (figure).
2. **Tripler la distance** : $d^2$ devient $(3d)^2 = 9\,d^2$ ; la force est donc divisée par $9$.
3. **Conclure** : l'affirmation est fausse.

::: resultat
Faux : la force est divisée par $3^2 = 9$.
:::

::: attention Erreur fréquente
Raisonner comme si la force était inversement proportionnelle à $d$ : elle est inversement proportionnelle à $d^2$ ; c'est le carré de la distance qui compte.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Jupiter et Europe",
        "partie": _P[3],
        "enonce": r"Europe, une lune de Jupiter, a une masse de $4{,}80 \times 10^{22}$ kg ; Jupiter a une masse de $1{,}90 \times 10^{27}$ kg ; leurs centres sont distants de $6{,}71 \times 10^{8}$ m. Calculer la norme de la force exercée par Jupiter sur Europe, en N (écriture scientifique, par exemple 2,5×10^21).",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["1,35×10^22"],
        "acceptees": ["1,35×10^22", "1,4×10^22", "1,351×10^22"],
        "refusees": ["9,1×10^30", "2,0×10^32", "1,4×10^28"],
        "tolerance": 6e20,
        "unite": "N",
        "placeholder": "force",
        "explication": r"""1. **Le produit des masses** : $1{,}90 \times 10^{27} \times 4{,}80 \times 10^{22} \approx 9{,}12 \times 10^{49}$ (figure).
2. **Le carré de la distance** : $d^2 = (6{,}71 \times 10^{8})^2 \approx 4{,}50 \times 10^{17}$ m².
3. **Calculer** : $F = 6{,}67 \times 10^{-11} \times \dfrac{9{,}12 \times 10^{49}}{4{,}50 \times 10^{17}} \approx 1{,}35 \times 10^{22}$ N.

::: resultat
$F \approx 1{,}35 \times 10^{22}$ N.
:::

::: attention Erreur fréquente
Oublier le carré de la distance : on trouverait $9{,}1 \times 10^{30}$ N ; on vérifie toujours que $d$ est élevée au carré avant de diviser.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une sonde au-dessus de Vénus",
        "partie": _P[3],
        "enonce": r"Une sonde de $1\,200$ kg survole Vénus à $250$ km d'altitude. Rayon de Vénus : $6\,050$ km ; masse : $4{,}87 \times 10^{24}$ kg. Remettre dans l'ordre les étapes du calcul de la force exercée par Vénus sur la sonde.",
        "figure": "b4_enonce",
        "etapes": [
            r"Ajouter le rayon et l'altitude : $d = 6\,050 + 250 = 6\,300$ km.",
            r"Convertir en mètres : $d = 6{,}30 \times 10^{6}$ m.",
            r"Élever au carré : $d^2 \approx 3{,}97 \times 10^{13}$ m².",
            r"Calculer $F = G\,\dfrac{M\,m}{d^2} \approx 9{,}8 \times 10^{3}$ N.",
        ],
        "explication": r"""1. **La distance entre les centres** : la sonde est à $250$ km au-dessus de la surface, donc à $6\,050 + 250 = 6\,300$ km du centre de Vénus (figure).
2. **Les unités, puis le carré** : $d = 6{,}30 \times 10^{6}$ m, puis $d^2 \approx 3{,}97 \times 10^{13}$ m².
3. **La force** : $F = 6{,}67 \times 10^{-11} \times \dfrac{4{,}87 \times 10^{24} \times 1\,200}{3{,}97 \times 10^{13}} \approx 9{,}8 \times 10^{3}$ N.

::: resultat
Ajouter rayon et altitude, convertir en mètres, élever au carré, calculer $F$.
:::

::: attention Erreur fréquente
Prendre l'altitude seule pour $d$ : $250$ km n'est que la distance à la surface ; la loi utilise la distance entre les centres.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le marteau et le clou",
        "partie": _P[2],
        "enonce": r"Au moment du choc, un marteau exerce sur la tête d'un clou une force verticale, vers le bas, de $2\,000$ N. Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            r"Le clou exerce sur le marteau une force de $2\,000$ N.",
            "La force exercée par le clou sur le marteau est dirigée vers le haut.",
            "Les deux forces se compensent, puisqu'elles sont opposées.",
            "Le marteau, plus lourd, exerce une force plus grande que celle exercée par le clou.",
            "Les deux forces s'appliquent à deux objets différents.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Le principe des actions réciproques** : le clou exerce sur le marteau une force de même direction, de même norme, $2\,000$ N, et de sens opposé, vers le haut (vrai, vrai) (figure).
2. **La masse ne change rien** : les deux normes sont égales, quels que soient les objets (faux).
3. **Deux objets** : l'une s'applique au clou, l'autre au marteau ; elles ne peuvent pas se compenser, puisqu'elles n'agissent pas sur le même objet (faux pour la compensation, vrai pour les deux objets).

::: resultat
Vraies : le clou exerce sur le marteau une force de $2\,000$ N ; elle est dirigée vers le haut ; les deux forces s'appliquent à deux objets différents.
:::

::: attention Erreur fréquente
Penser que les deux forces s'annulent : si c'était le cas, le clou ne s'enfoncerait jamais ; chacune agit sur un objet différent.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : poids, support et fil
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une valise",
        "partie": _P[4],
        "enonce": r"Une valise a une masse de $23$ kg. Sur Terre, où $g = 9{,}8$ N/kg, son poids vaut environ :",
        "choix": [
            r"$225$ N",
            r"$23$ N",
            r"$225$ kg",
            r"$2{,}3$ N",
        ],
        "bonne": 0,
        "explication": r"""1. **La formule** : $P = m\,g$, avec $m$ en kg et $g$ en N/kg (figure).
2. **Calculer** : $P = 23 \times 9{,}8 \approx 225$ N.
3. **L'unité** : le poids est une force, il s'exprime en newtons ; la masse, elle, reste $23$ kg.

::: resultat
Environ $225$ N.
:::

::: attention Erreur fréquente
Donner le poids en kilogrammes : « $225$ kg » mélange masse et poids ; le kilogramme mesure la masse, le newton mesure la force.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un pot de fleurs suspendu",
        "partie": _P[5],
        "enonce": r"Un pot de fleurs de $3{,}0$ kg est suspendu au plafond par une corde nouée à son anse. La force exercée par la corde sur le pot s'applique au centre de gravité du pot.",
        "figure": "c2_enonce",
        "reponse": False,
        "explication": r"""1. **L'action d'un fil** : un fil tendu exerce sa force au point d'attache, le long du fil, vers le fil (figure).
2. **Ici** : la corde est nouée à l'anse du pot ; c'est là que s'applique sa force, verticale, vers le haut.
3. **Le centre de gravité** : c'est le point d'application du poids, pas celui de la force de la corde ; l'affirmation est fausse.

::: resultat
Faux : la force de la corde s'applique au point d'attache ; seul le poids s'applique au centre de gravité.
:::

::: attention Erreur fréquente
Faire partir toutes les forces du centre de gravité : seul le poids part de G ; une force de contact part de l'endroit où le contact a lieu.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un dynamomètre",
        "partie": _P[4],
        "enonce": r"Un sac de pommes de terre est suspendu à un dynamomètre, qui indique $34{,}3$ N. Avec $g = 9{,}8$ N/kg, calculer la masse du sac, en kg.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["3,5"],
        "acceptees": ["3,5"],
        "refusees": ["336", "34,3", "0,29"],
        "tolerance": 0.05,
        "unite": "kg",
        "placeholder": "masse",
        "explication": r"""1. **Ce que mesure le dynamomètre** : une force ; le sac étant immobile, il indique son poids, $P = 34{,}3$ N (figure).
2. **Isoler la masse** : $P = m\,g$, donc $m = \dfrac{P}{g}$.
3. **Calculer** : $m = \dfrac{34{,}3}{9{,}8} = 3{,}5$ kg.

::: resultat
$m = 3{,}5$ kg.
:::

::: attention Erreur fréquente
Multiplier le poids par $g$ : $34{,}3 \times 9{,}8 \approx 336$ ; pour revenir à la masse, on divise le poids par $g$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre forces",
        "partie": _P[5],
        "enonce": r"Une enceinte est posée sur une étagère horizontale ; un lustre est suspendu par un câble. Associer chaque force à ses caractéristiques.",
        "gauche": [
            "Le poids de l'enceinte",
            "La force exercée par l'étagère sur l'enceinte",
            "La force exercée par le câble sur le lustre",
            "La force exercée par l'enceinte sur l'étagère",
        ],
        "droite": [
            "appliquée au centre de gravité de l'enceinte, vers le bas",
            "appliquée à l'enceinte, au centre de la surface de contact, vers le haut",
            "appliquée au point d'attache, le long du câble, vers le haut",
            "appliquée à l'étagère, vers le bas",
        ],
        "explication": r"""1. **Le poids** : il s'applique au centre de gravité de l'enceinte, verticalement, vers le bas (figure).
2. **Les forces de contact** : l'étagère pousse l'enceinte vers le haut, au centre de la surface de contact ; le câble tire le lustre vers le haut, depuis le point d'attache, le long du câble.
3. **La force réciproque** : l'enceinte appuie sur l'étagère ; cette force s'applique à l'étagère, vers le bas.

::: resultat
Poids → centre de gravité, vers le bas ; étagère → surface de contact, vers le haut ; câble → point d'attache, vers le haut ; enceinte sur l'étagère → appliquée à l'étagère, vers le bas.
:::

::: attention Erreur fréquente
Confondre le poids de l'enceinte et la force exercée par l'enceinte sur l'étagère : tous deux sont dirigés vers le bas, mais le poids s'applique à l'enceinte et est exercé par la Terre.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Des flèches de poids en Python",
        "partie": _P[4],
        "enonce": r"""Le programme suivant calcule le poids $P$, en N, de trois objets sur Terre, puis la longueur `L`, en cm, de la flèche qui le représente.

```python
g = 9.8
ech = 5
for m in [0.5, 3.0, 4.5]:
    P = round(m * g, 1)
    L = round(P / ech, 1)
    print(m, P, L)
```

Cocher les affirmations vraies.""",
        "choix": [
            "La première ligne affichée est `0.5 4.9 1.0`.",
            "L'échelle utilisée est $1$ cm pour $5$ N.",
            r"Le poids de l'objet de $4{,}5$ kg vaut $44{,}1$ kg.",
            r"Pour l'objet de $3{,}0$ kg, la flèche mesure $5{,}9$ cm.",
            "Avec `ech = 10`, les flèches seraient deux fois plus longues.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les affichages** : `0.5 4.9 1.0`, puis `3.0 29.4 5.9`, puis `4.5 44.1 8.8` (vrai pour la première ligne et pour $5{,}9$ cm) (figure).
2. **L'échelle** : `L = P / ech` avec `ech = 5` : $1$ cm représente $5$ N (vrai) ; avec `ech = 10`, chaque longueur serait divisée par $2$ : les flèches seraient deux fois plus courtes (faux).
3. **L'unité** : $44{,}1$ est un poids, en newtons, pas une masse (faux).

::: resultat
Vraies : la première ligne affichée est `0.5 4.9 1.0` ; l'échelle est $1$ cm pour $5$ N ; la flèche de l'objet de $3{,}0$ kg mesure $5{,}9$ cm.
:::

::: attention Erreur fréquente
Multiplier par l'échelle au lieu de diviser : la longueur d'une flèche vaut la norme de la force divisée par la valeur représentée par $1$ cm.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Actions mécaniques et forces",
        "intro": "Actions de contact ou à distance, diagramme objet-interactions et caractéristiques d'une force.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Actions réciproques et gravitation",
        "intro": "Le principe des actions réciproques et le calcul de forces d'attraction entre astres.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Poids, support et fil",
        "intro": "Calculer un poids ou une masse, représenter le poids et les forces exercées par un support ou par un fil.",
        "duree": 7,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
