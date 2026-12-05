# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Énergie cinétique et sécurité routière » (physique-chimie 3e, notion 527).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (énergie cinétique, vitesses),
_P[2:4] (masse et vitesse, freinage), _P[4:6] (distance d'arrêt, facteurs).
Données différentes du cours (cycliste 80 kg, coureuse, voitures de 1 000 kg, camion de 38 t, 50/90/130 km/h,
sprinteur, TGV, scooter à 14 m/s) et des exercices (ballon de 430 g, voiture de 1 200 kg, scooter 150 kg, téléphone,
VAE, météorite, car scolaire, crash-test, moto) : balle de tennis, joggeur, drone ; patineur, trottinette, poney,
skieur, camionnette, vélo, voiture électrique de 1 600 kg à 81 km/h ; 117 km/h et 1,4 s, camion à 35 km/h,
autoroute à 126 km/h. Épreuve : le minibus et le tracteur (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_527", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 527,
    "titre": "Énergie cinétique et sécurité routière",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : énergie cinétique, vitesses
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’unité de l’énergie cinétique",
        "partie": _P[0],
        "enonce": r"En quelle unité s’exprime l’énergie cinétique ?",
        "choix": [
            r"En joules (J).",
            r"En newtons (N).",
            r"En kilogrammes (kg).",
            r"En mètres par seconde (m/s).",
        ],
        "bonne": 0,
        "explication": r"""1. **L’expression** : $E_c = \dfrac{1}{2} \times m \times v^2$ (figure).
2. **Les unités des données** : la masse $m$ en kilogrammes, la vitesse $v$ en mètres par seconde.
3. **Le résultat** : comme toute énergie, $E_c$ s’exprime en joules (J).

::: resultat
L’énergie cinétique s’exprime en joules (J).
:::

::: attention Erreur fréquente
Répondre « m/s » : c’est l’unité de la vitesse ; l’énergie cinétique dépend de la vitesse, mais c’est une énergie, en joules.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le sens de la conversion",
        "partie": _P[1],
        "enonce": r"Affirmation : « Pour passer d’une vitesse en m/s à la même vitesse en km/h, on divise par $3{,}6$. »",
        "reponse": False,
        "explication": r"""1. **D’où vient $3{,}6$** : en une heure, il y a $3\,600$ s, donc $1$ m/s $= 3\,600$ m/h $= 3{,}6$ km/h (figure).
2. **Le sens** : de m/s en km/h, on multiplie par $3{,}6$ ; de km/h en m/s, on divise par $3{,}6$.
3. **Vérifier** : $12$ m/s $= 12 \times 3{,}6 = 43{,}2$ km/h, un nombre plus grand ; l’affirmation est fausse.

::: resultat
Faux : de m/s en km/h, on multiplie par $3{,}6$.
:::

::: attention Erreur fréquente
Retenir « $3{,}6$ » sans le sens : en km/h, le nombre est toujours plus grand qu’en m/s.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La balle de tennis",
        "partie": _P[0],
        "enonce": r"Au service, une balle de tennis de $58$ g part à $50$ m/s. Calculer son énergie cinétique, en J.",
        "nature": "nombre",
        "reponses": ["72,5"],
        "acceptees": ["72,5"],
        "refusees": ["72500", "1,45", "145"],
        "placeholder": "énergie en J",
        "explication": r"""1. **Les unités** : la masse doit être en kg : $58$ g $= 0{,}058$ kg ; la vitesse est déjà en m/s (figure).
2. **Le carré d’abord** : $v^2 = 50^2 = 2\,500$.
3. **Calculer** : $E_c = 0{,}5 \times 0{,}058 \times 2\,500 = 72{,}5$ J.

::: resultat
L’énergie cinétique de la balle vaut $72{,}5$ J.
:::

::: attention Erreur fréquente
Garder la masse en grammes ($0{,}5 \times 58 \times 2\,500 = 72\,500$ J) : le résultat est alors $1\,000$ fois trop grand.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre vitesses en m/s",
        "partie": _P[1],
        "enonce": r"Associer chaque vitesse à sa valeur en m/s.",
        "gauche": [
            r"Un joggeur à $9$ km/h",
            r"Un cycliste à $27$ km/h",
            r"Une voiture à $63$ km/h",
            r"Un train à $153$ km/h",
        ],
        "droite": [r"$2{,}5$ m/s", r"$7{,}5$ m/s", r"$17{,}5$ m/s", r"$42{,}5$ m/s"],
        "explication": r"""1. **La règle** : de km/h en m/s, on divise par $3{,}6$ (figure).
2. **Calculer** : $9 \div 3{,}6 = 2{,}5$ ; $27 \div 3{,}6 = 7{,}5$.
3. **Continuer** : $63 \div 3{,}6 = 17{,}5$ ; $153 \div 3{,}6 = 42{,}5$.

::: resultat
Joggeur : $2{,}5$ m/s ; cycliste : $7{,}5$ m/s ; voiture : $17{,}5$ m/s ; train : $42{,}5$ m/s.
:::

::: attention Erreur fréquente
Multiplier par $3{,}6$ ($9 \times 3{,}6 = 32{,}4$) : la valeur en m/s doit être plus petite que la valeur en km/h.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le drone de livraison",
        "partie": _P[0],
        "enonce": r"Un drone de livraison de $1{,}6$ kg vole à $46{,}8$ km/h. Cocher les affirmations justes.",
        "choix": [
            r"S’il vole en marche arrière à la même vitesse, son énergie cinétique est négative.",
            r"Sa vitesse vaut $13$ m/s.",
            r"Posé au sol, hélices arrêtées, son énergie cinétique est nulle.",
            r"Son énergie cinétique vaut $0{,}5 \times 1{,}6 \times 46{,}8^2 \approx 1\,752$ J.",
            r"Son énergie cinétique vaut $135{,}2$ J.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Convertir d’abord** : $v = 46{,}8 \div 3{,}6 = 13$ m/s ; garder $46{,}8$ dans le calcul donne un résultat faux (figure).
2. **Calculer** : $E_c = 0{,}5 \times 1{,}6 \times 13^2 = 0{,}5 \times 1{,}6 \times 169 = 135{,}2$ J.
3. **Le signe** : $E_c$ ne dépend pas du sens du mouvement et n’est jamais négative ; immobile, le drone a une énergie cinétique nulle.

::: resultat
Vraies : sa vitesse vaut $13$ m/s ; posé au sol, son énergie cinétique est nulle ; son énergie cinétique vaut $135{,}2$ J.
:::

::: attention Erreur fréquente
Utiliser la vitesse en km/h dans $E_c$ : il faut toujours la convertir en m/s avant de l’élever au carré.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : masse et vitesse, freinage
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le patineur ralentit",
        "partie": _P[2],
        "enonce": r"Un patineur ralentit : sa vitesse est divisée par $3$. Que devient son énergie cinétique ?",
        "choix": [
            r"Elle est divisée par $9$.",
            r"Elle est divisée par $3$.",
            r"Elle est divisée par $6$.",
            r"Elle est multipliée par $9$.",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : à masse égale, l’énergie cinétique est proportionnelle au carré de la vitesse (figure).
2. **Le carré** : vitesse divisée par $3$, donc $v^2$ divisé par $3^2 = 9$.
3. **Conclure** : l’énergie cinétique est divisée par $9$.

::: resultat
L’énergie cinétique est divisée par $9$.
:::

::: attention Erreur fréquente
Diviser par $3$, comme la vitesse : le carré porte sur la vitesse, son effet est donc mis au carré.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Quatre énergies cinétiques",
        "partie": _P[2],
        "enonce": r"Ranger du plus petit au plus grand selon l’énergie cinétique : un poney de $300$ kg à $5$ m/s, un skieur de $55$ kg à $11$ m/s, une trottinette électrique de $95$ kg (conductrice comprise) à $7$ m/s, un cycliste de $70$ kg à $9$ m/s.",
        "etapes": [r"La trottinette de 95 kg à 7 m/s", r"Le cycliste de 70 kg à 9 m/s", r"Le skieur de 55 kg à 11 m/s", r"Le poney de 300 kg à 5 m/s"],
        "explication": r"""1. **La méthode** : $E_c = \dfrac{1}{2} \times m \times v^2$, à calculer pour chacun (figure).
2. **Calculer** : trottinette $0{,}5 \times 95 \times 49 = 2\,327{,}5$ J ; cycliste $0{,}5 \times 70 \times 81 = 2\,835$ J ; skieur $0{,}5 \times 55 \times 121 = 3\,327{,}5$ J ; poney $0{,}5 \times 300 \times 25 = 3\,750$ J.
3. **Ranger** : $2\,327{,}5 < 2\,835 < 3\,327{,}5 < 3\,750$.

::: resultat
La trottinette, le cycliste, le skieur, le poney.
:::

::: attention Erreur fréquente
Ranger d’après la masse : le skieur, le plus léger, a plus d’énergie que la trottinette et le cycliste, car sa vitesse, élevée au carré, est la plus grande.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La vitesse de la camionnette",
        "partie": _P[2],
        "enonce": r"Une camionnette de $2\,800$ kg possède une énergie cinétique de $315\,000$ J. Calculer sa vitesse, en m/s.",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["225", "112,5", "10,6", "54"],
        "placeholder": "vitesse en m/s",
        "explication": r"""1. **Isoler $v^2$** : $E_c = \dfrac{1}{2} \times m \times v^2$, donc $v^2 = \dfrac{2 \times E_c}{m}$ (figure).
2. **Calculer** : $v^2 = \dfrac{2 \times 315\,000}{2\,800} = 225$.
3. **La racine carrée** : $v = \sqrt{225} = 15$ m/s, soit $15 \times 3{,}6 = 54$ km/h.

::: resultat
La camionnette roule à $15$ m/s.
:::

::: attention Erreur fréquente
Répondre $225$ : c’est $v^2$, pas $v$ ; il faut prendre la racine carrée à la fin.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des disques de frein brûlants",
        "partie": _P[3],
        "enonce": r"Après une longue descente freinée, les disques de frein d’un vélo sont brûlants. Affirmation : « Cette énergie thermique vient de l’énergie cinétique du vélo, convertie par les freins. »",
        "reponse": True,
        "explication": r"""1. **Freiner** : pour ralentir, il faut diminuer l’énergie cinétique du vélo (figure).
2. **La conversion** : les plaquettes frottent sur les disques : l’énergie cinétique est convertie en énergie thermique.
3. **Conclure** : les disques chauffent ; l’affirmation est vraie.

::: resultat
Vrai : les freins convertissent l’énergie cinétique du vélo en énergie thermique.
:::

::: attention Erreur fréquente
Dire que les freins « détruisent » l’énergie : elle ne disparaît pas, elle change de forme et chauffe les disques, puis l’air.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La voiture électrique",
        "partie": _P[3],
        "enonce": r"Une voiture électrique de $1\,600$ kg roule à $81$ km/h (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Son énergie cinétique vaut $405\,000$ J.",
            r"Avec des freins classiques, à l’arrêt, ces $405\,000$ J ont disparu.",
            r"Avec le freinage récupératif, une partie de cette énergie recharge la batterie.",
            r"Ses freins convertissent de l’énergie thermique en énergie cinétique.",
            r"Lors d’un choc contre un mur, son énergie cinétique est convertie en déformation de la carrosserie et en énergie thermique.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L’énergie cinétique** : $v = 81 \div 3{,}6 = 22{,}5$ m/s, donc $E_c = 0{,}5 \times 1\,600 \times 22{,}5^2 = 405\,000$ J (figure).
2. **Le freinage** : des freins classiques convertissent cette énergie cinétique en énergie thermique, rien ne disparaît ; en freinage récupératif, le moteur en convertit une partie en énergie électrique, qui recharge la batterie.
3. **Le choc** : en quelques centièmes de seconde, l’énergie cinétique est convertie en déformation de la carrosserie et en énergie thermique.

::: resultat
Vraies : son énergie cinétique vaut $405\,000$ J ; le freinage récupératif recharge en partie la batterie ; lors d’un choc, l’énergie cinétique devient déformation et énergie thermique.
:::

::: attention Erreur fréquente
Inverser le diagramme des freins : ils reçoivent de l’énergie cinétique et cèdent de l’énergie thermique, jamais l’inverse.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : distance d'arrêt, facteurs
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Pendant le temps de réaction",
        "partie": _P[4],
        "enonce": r"Un conducteur voit un obstacle. Pendant son temps de réaction, avant d’appuyer sur la pédale de frein, que fait sa voiture ?",
        "choix": [
            r"Elle continue à la même vitesse.",
            r"Elle ralentit déjà un peu.",
            r"Elle s’arrête.",
            r"Elle accélère.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le temps de réaction** : c’est la durée entre le moment où le conducteur voit l’obstacle et celui où il commence à freiner (figure).
2. **Pendant cette durée** : il ne freine pas encore ; la vitesse ne change pas, l’énergie cinétique non plus.
3. **Conséquence** : la voiture parcourt la distance de réaction $d_R = v \times t_R$ à pleine vitesse.

::: resultat
Pendant le temps de réaction, la voiture garde la même vitesse.
:::

::: attention Erreur fréquente
Croire que la voiture ralentit dès que l’obstacle est vu : le freinage ne commence qu’après le temps de réaction.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un conducteur fatigué",
        "partie": _P[4],
        "enonce": r"Sur autoroute, une voiture roule à $117$ km/h. Le conducteur, fatigué, a un temps de réaction de $1{,}4$ s. Calculer la distance de réaction, en m.",
        "nature": "nombre",
        "reponses": ["45,5"],
        "acceptees": ["45,5"],
        "refusees": ["163,8", "32,5", "23,2"],
        "placeholder": "distance en m",
        "explication": r"""1. **Convertir** : $v = 117 \div 3{,}6 = 32{,}5$ m/s (figure).
2. **La relation** : $d_R = v \times t_R$, avec $v$ en m/s et $t_R$ en s.
3. **Calculer** : $d_R = 32{,}5 \times 1{,}4 = 45{,}5$ m.

::: resultat
La distance de réaction vaut $45{,}5$ m.
:::

::: attention Erreur fréquente
Garder la vitesse en km/h ($117 \times 1{,}4 = 163{,}8$) : dans $d_R = v \times t_R$, la vitesse doit être en m/s.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le camion deux fois plus rapide",
        "partie": _P[4],
        "enonce": r"Sur une route sèche, un camion freine sur $15$ m quand il roule à $35$ km/h (figure). Affirmation : « À $70$ km/h, sur la même route, il lui faudra $30$ m pour freiner. »",
        "figure": "c3_enonce",
        "reponse": False,
        "explication": r"""1. **La règle** : la distance de freinage est proportionnelle au carré de la vitesse (figure).
2. **La vitesse double** : $70 = 2 \times 35$, donc $d_F$ est multipliée par $2^2 = 4$.
3. **Calculer** : $15 \times 4 = 60$ m, et non $30$ m ; l’affirmation est fausse.

::: resultat
Faux : à $70$ km/h, il lui faudra $60$ m pour freiner.
:::

::: attention Erreur fréquente
Doubler la distance de freinage quand la vitesse double : comme l’énergie cinétique, elle est multipliée par $4$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "La pluie",
        "partie": _P[5],
        "enonce": r"Par temps de pluie, à la même vitesse, quelle partie de la distance d’arrêt s’allonge ?",
        "choix": [
            r"La distance de freinage, car les pneus adhèrent moins bien.",
            r"La distance de réaction, car la voiture va plus vite.",
            r"Aucune : la distance d’arrêt ne dépend que de la vitesse.",
            r"Les deux, car l’énergie cinétique de la voiture augmente.",
        ],
        "bonne": 0,
        "explication": r"""1. **La réaction** : elle dépend de la vitesse et du conducteur, pas de la route : à la même vitesse, $d_R$ ne change pas (figure).
2. **Le freinage** : sur route mouillée, les pneus adhèrent moins bien ; la distance de freinage augmente.
3. **L’énergie cinétique** : même masse, même vitesse : elle ne change pas ; c’est la route mouillée qui freine moins bien la voiture.

::: resultat
Seule la distance de freinage s’allonge.
:::

::: attention Erreur fréquente
Penser que la pluie allonge la distance de réaction : ce sont la fatigue, l’alcool ou le téléphone qui allongent le temps de réaction.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’autoroute sous la pluie",
        "partie": _P[5],
        "enonce": r"Sur autoroute, par temps de pluie, Inès roule à $126$ km/h. Données : $t_R = 1$ s ; sur route mouillée, $d_F \approx \dfrac{v^2}{10}$ ($v$ en m/s, $d_F$ en m). Cocher les affirmations justes.",
        "choix": [
            r"En téléphonant ($t_R = 2$ s), seule sa distance de freinage augmenterait.",
            r"Sa distance de réaction vaut $35$ m.",
            r"Sur route sèche, sa distance de freinage serait plus grande.",
            r"Sa distance d’arrêt vaut $157{,}5$ m.",
            r"À $108$ km/h, sa distance d’arrêt serait de $120$ m.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **À $126$ km/h** : $v = 126 \div 3{,}6 = 35$ m/s ; $d_R = 35 \times 1 = 35$ m ; $d_F = \dfrac{35^2}{10} = 122{,}5$ m ; $d_A = 35 + 122{,}5 = 157{,}5$ m (figure).
2. **À $108$ km/h** : $v = 30$ m/s ; $d_A = 30 + \dfrac{30^2}{10} = 30 + 90 = 120$ m, bien moins.
3. **Les autres facteurs** : le téléphone allonge le temps de réaction, donc la distance de réaction ; sur route sèche, les pneus adhèrent mieux, la distance de freinage serait plus petite.

::: resultat
Vraies : sa distance de réaction vaut $35$ m ; sa distance d’arrêt vaut $157{,}5$ m ; à $108$ km/h, elle serait de $120$ m.
:::

::: attention Erreur fréquente
Oublier la distance de réaction dans la distance d’arrêt : $d_A = d_R + d_F$ ; à $126$ km/h, la voiture parcourt $35$ m avant même de freiner.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L’énergie cinétique et les vitesses",
        "intro": "Unité et expression de l’énergie cinétique, conversions entre km/h et m/s, calculs avec les bonnes unités.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Masse, vitesse et freinage",
        "intro": "Effet du carré de la vitesse, comparer des énergies cinétiques, retrouver une vitesse, le freinage comme conversion d’énergie.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Distance d’arrêt et sécurité routière",
        "intro": "Distance de réaction, distance de freinage, effet de la vitesse et de la pluie, justifier une limitation.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
