# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Grandeurs et mesures » (3e, notion 239).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:1] (conversions), _P[1:3] (volumes, agrandissement et réduction),
_P[3:5] (grandeurs composées, contrôler un résultat).
Données différentes du cours, des exercices et de la fiche : nappe de 4,6 m² ; 2 h 36 min ; 0,014 m³ de sirop en
flacons de 25 cL ; 0,38 dm³, 38 cm³, 0,38 m³, 380 kg ; 3 200 cm², 1 dm², 4,5 dm³, 1 h 27 min, 0,07 km² ; prisme
à base triangulaire 6 cm × 4 cm, longueur 15 cm ; flacon agrandi de rapport 3 ; boule de rayon 6 cm ; bidon de
diamètre 30 cm et de hauteur 28 cm ; pavé 2 × 3 × 5 agrandi de rapport 4 ; cycliste 55 km en 1 h 40 min ; sèche-linge de
3 kW pendant 1 h 24 min ; cuve de 0,32 m³ à 16 L/min ; bloc de béton 80 × 50 × 20 cm à 2 300 kg/m³ ; 75 km/h
pendant 20 min, carrelage 23 m² en paquets de 1,25 m², bouteille de 1,5 L, boîte 20 × 10 × 5 cm, 7 L/min.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_239", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 239,
    "titre": "Grandeurs et mesures",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : conversions
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une aire en cm²",
        "partie": _P[0],
        "enonce": r"Une nappe a une aire de $4{,}6$ m². Quelle est son aire en cm² ?",
        "choix": [r"$46\,000$ cm²", r"$460$ cm²", r"$4\,600$ cm²", r"$460\,000$ cm²"],
        "bonne": 0,
        "explication": r"""1. **Le facteur des aires** : $1$ m² $= 100$ dm² et $1$ dm² $= 100$ cm², donc $1$ m² $= 10\,000$ cm² (figure).
2. **Calculer** : $4{,}6 \times 10\,000 = 46\,000$.
3. **Contrôler** : un carré de $1$ m de côté contient $100 \times 100 = 10\,000$ carrés de $1$ cm de côté.

::: resultat
$4{,}6$ m² $= 46\,000$ cm².
:::

::: attention Erreur fréquente
Multiplier par $100$ ($460$ cm²) comme pour des longueurs : une aire est le produit de deux longueurs, le facteur est $100 \times 100 = 10\,000$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une durée en heures décimales",
        "partie": _P[0],
        "enonce": r"Affirmation : « $2$ h $36$ min $= 2{,}36$ h. »",
        "reponse": False,
        "explication": r"""1. **Convertir les minutes** : $36$ min $= \dfrac{36}{60}$ h (figure).
2. **Calculer** : $\dfrac{36}{60} = 0{,}6$, donc $2$ h $36$ min $= 2{,}6$ h.
3. **Conclure** : $2{,}36$ h $= 2$ h $+ 0{,}36 \times 60$ min, soit $2$ h $21{,}6$ min ; l'affirmation est fausse.

::: resultat
Faux : $2$ h $36$ min $= 2{,}6$ h.
:::

::: attention Erreur fréquente
Recopier les minutes après la virgule : une heure compte $60$ minutes, pas $100$, donc $36$ min $= 0{,}6$ h.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Des m³ aux centilitres",
        "partie": _P[0],
        "enonce": r"Un artisan a préparé $0{,}014$ m³ de sirop. Combien de flacons de $25$ cL peut-il remplir ?",
        "nature": "nombre",
        "reponses": ["56"],
        "acceptees": ["56"],
        "refusees": ["5,6", "560", "0,56"],
        "unite": "flacons",
        "placeholder": "nombre",
        "explication": r"""1. **Des m³ aux litres** : $0{,}014$ m³ $= 0{,}014 \times 1\,000$ dm³ $= 14$ dm³ $= 14$ L (figure).
2. **Des litres aux centilitres** : $1$ L $= 100$ cL, donc $14$ L $= 1\,400$ cL.
3. **Diviser** : $1\,400 \div 25 = 56$.

::: resultat
L'artisan remplit $56$ flacons.
:::

::: attention Erreur fréquente
Diviser $14$ L par $25$ cL sans convertir ($0{,}56$) ou confondre cL et mL ($14\,000$ mL $\div 25 = 560$) : les deux quantités doivent être dans la même unité.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Contenances et masses",
        "partie": _P[0],
        "enonce": r"Associer chaque volume ou masse à la quantité qui lui est égale.",
        "gauche": [r"$0{,}38$ dm³", r"$38$ cm³", r"$0{,}38$ m³", r"$380$ kg"],
        "droite": [r"$0{,}38$ L", r"$38$ mL", r"$380$ L", r"$0{,}38$ t"],
        "explication": r"""1. **Contenances** : $1$ dm³ $= 1$ L et $1$ cm³ $= 1$ mL, donc $0{,}38$ dm³ $= 0{,}38$ L et $38$ cm³ $= 38$ mL (figure).
2. **Mètres cubes** : $1$ m³ $= 1\,000$ dm³ $= 1\,000$ L, donc $0{,}38$ m³ $= 380$ L.
3. **Masses** : $1$ t $= 1\,000$ kg, donc $380$ kg $= 0{,}38$ t.

::: resultat
$0{,}38$ dm³ $= 0{,}38$ L ; $38$ cm³ $= 38$ mL ; $0{,}38$ m³ $= 380$ L ; $380$ kg $= 0{,}38$ t.
:::

::: attention Erreur fréquente
Croire que $1$ m³ $= 1$ L : un litre est le volume d'un cube de $1$ dm de côté, et un cube de $1$ m de côté en contient $10 \times 10 \times 10 = 1\,000$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Aires, volumes et durées",
        "partie": _P[0],
        "enonce": r"Cocher les égalités vraies.",
        "choix": [
            r"$3\,200$ cm² $= 32$ m²",
            r"$1$ dm² $= 100$ cm²",
            r"$4{,}5$ dm³ $= 4\,500$ cm³",
            r"$1$ h $27$ min $= 1{,}27$ h",
            r"$0{,}07$ km² $= 70\,000$ m²",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Aires (facteur $100$)** : $1$ dm² $= 10 \times 10 = 100$ cm² (vrai) ; $3\,200$ cm² $= 32$ dm² $= 0{,}32$ m² (faux) ; $1$ km² $= 1\,000\,000$ m², donc $0{,}07$ km² $= 70\,000$ m² (vrai) (figure).
2. **Volumes (facteur $1\,000$)** : $4{,}5$ dm³ $= 4{,}5 \times 1\,000$ cm³ $= 4\,500$ cm³ (vrai).
3. **Durées (base $60$)** : $27$ min $= \dfrac{27}{60}$ h $= 0{,}45$ h, donc $1$ h $27$ min $= 1{,}45$ h, et non $1{,}27$ h (faux).

::: resultat
Vraies : $1$ dm² $= 100$ cm² ; $4{,}5$ dm³ $= 4\,500$ cm³ ; $0{,}07$ km² $= 70\,000$ m².
:::

::: attention Erreur fréquente
Convertir une aire avec le facteur des longueurs ($3\,200 \div 100 = 32$) : entre deux unités d'aire voisines, le facteur est $100$, donc des cm² aux m², on divise par $10\,000$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : volumes, agrandissement et réduction
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le volume d'un prisme droit",
        "partie": _P[1],
        "enonce": r"Une boîte a la forme d'un prisme droit. Sa base est un triangle de base $6$ cm et de hauteur $4$ cm, et la boîte mesure $15$ cm de long (figure). Quel est son volume ?",
        "figure": "b1_enonce",
        "choix": [r"$180$ cm³", r"$360$ cm³", r"$60$ cm³", r"$120$ cm³"],
        "bonne": 0,
        "explication": r"""1. **Aire de la base** : la base est un triangle, $\mathcal{B} = \dfrac{6 \times 4}{2} = 12$ cm² (figure).
2. **Volume du prisme** : $V = \mathcal{B} \times h = 12 \times 15 = 180$ cm³ ; la hauteur du prisme est ici la longueur de la boîte.
3. **Contrôler** : le pavé de $6 \times 4 \times 15 = 360$ cm³ qui entoure la boîte a un volume double, ce qui est cohérent : le triangle occupe la moitié du rectangle de $6$ cm sur $4$ cm.

::: resultat
Le volume de la boîte est $180$ cm³.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ l'aire du triangle ($360$ cm³) ou diviser par $3$ comme pour une pyramide ($60$ cm³) : pour un prisme droit, $V = \mathcal{B} \times h$, sans division par $3$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Agrandir un flacon",
        "partie": _P[2],
        "enonce": r"Affirmation : « Si l'on multiplie toutes les dimensions d'un flacon par $3$, sa contenance est multipliée par $9$. »",
        "reponse": False,
        "explication": r"""1. **Le rapport** : multiplier toutes les dimensions par $3$, c'est faire un agrandissement de rapport $k = 3$ (figure).
2. **L'effet sur les volumes** : les volumes sont multipliés par $k^3 = 3^3 = 27$.
3. **Conclure** : $9 = 3^2$ est le coefficient des **aires** ; la contenance est multipliée par $27$, l'affirmation est fausse.

::: resultat
Faux : la contenance est multipliée par $3^3 = 27$.
:::

::: attention Erreur fréquente
Utiliser $k^2$ pour un volume : on multiplie les longueurs par $k$, les aires par $k^2$ et les volumes par $k^3$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le volume d'une boule",
        "partie": _P[1],
        "enonce": r"Une boule décorative a un rayon de $6$ cm. Calculer son volume, en cm³, arrondi à l'unité.",
        "nature": "nombre",
        "reponses": ["905"],
        "acceptees": ["905"],
        "refusees": ["452", "7238", "151"],
        "unite": "cm³",
        "placeholder": "volume",
        "explication": r"""1. **La formule** : $V = \dfrac{4}{3}\pi r^3$ (figure).
2. **Remplacer** : $V = \dfrac{4}{3} \times \pi \times 6^3 = \dfrac{4}{3} \times 216\pi = 288\pi$ cm³.
3. **Arrondir** : $288\pi \approx 904{,}78$, soit $905$ cm³ à l'unité près.

::: resultat
La boule a un volume d'environ $905$ cm³.
:::

::: attention Erreur fréquente
Calculer $4\pi r^2 \approx 452$ : c'est l'aire de la sphère, en cm², pas le volume de la boule. Le volume contient le cube du rayon, $r^3$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La contenance d'un bidon",
        "partie": _P[1],
        "enonce": r"Un bidon cylindrique a un diamètre de $30$ cm et une hauteur de $28$ cm. Ranger dans l'ordre les étapes du calcul de sa contenance.",
        "etapes": [
            r"Le rayon vaut $r = 30 \div 2 = 15$ cm.",
            r"L'aire de la base vaut $\pi \times 15^2 = 225\pi$ cm².",
            r"Le volume vaut $V = 225\pi \times 28 = 6\,300\pi$ cm³.",
            r"Valeur approchée : $V \approx 19\,792$ cm³.",
            r"Contenance : $19\,792$ cm³ $\approx 19{,}8$ dm³, soit environ $19{,}8$ L.",
        ],
        "explication": r"""1. **Du diamètre au rayon** : $r = 15$ cm, puis aire de la base $\mathcal{B} = \pi \times 15^2 = 225\pi$ cm² (figure).
2. **Volume du cylindre** : $V = \mathcal{B} \times h = 225\pi \times 28 = 6\,300\pi \approx 19\,792$ cm³.
3. **Convertir** : $1\,000$ cm³ $= 1$ dm³ $= 1$ L, donc $19\,792$ cm³ $\approx 19{,}8$ L.

::: resultat
Rayon → aire de la base → volume $6\,300\pi$ cm³ → environ $19\,792$ cm³ → environ $19{,}8$ L.
:::

::: attention Erreur fréquente
Prendre le diamètre pour le rayon : $\pi \times 30^2 \times 28 \approx 79\,168$ cm³, quatre fois trop, car le rayon est au carré.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un pavé agrandi",
        "partie": _P[2],
        "enonce": r"Un pavé droit de $2$ cm sur $3$ cm sur $5$ cm est agrandi de rapport $4$. Cocher les affirmations vraies.",
        "choix": [
            r"Ses dimensions deviennent $8$ cm, $12$ cm et $20$ cm.",
            r"Son volume est multiplié par $12$.",
            r"Son volume passe de $30$ cm³ à $1\,920$ cm³.",
            r"Sa face de $2$ cm sur $3$ cm devient une face de $96$ cm².",
            r"Une réduction de rapport $\dfrac{1}{4}$ du grand pavé donne un volume de $480$ cm³.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Longueurs ($\times 4$)** : $2 \times 4 = 8$, $3 \times 4 = 12$ et $5 \times 4 = 20$ (vrai) (figure).
2. **Aires ($\times 4^2 = 16$)** : la face de $2 \times 3 = 6$ cm² devient une face de $6 \times 16 = 96$ cm², et en effet $8 \times 12 = 96$ (vrai).
3. **Volumes ($\times 4^3 = 64$)** : $2 \times 3 \times 5 = 30$ cm³ devient $30 \times 64 = 1\,920$ cm³ $= 8 \times 12 \times 20$ (vrai) ; le volume n'est donc pas multiplié par $12$ (faux) ; la réduction de rapport $\dfrac{1}{4}$ ramène au petit pavé : $1\,920 \div 64 = 30$ cm³, et non $480$ cm³ (faux).

::: resultat
Vraies : les dimensions deviennent $8$ cm, $12$ cm et $20$ cm ; le volume passe de $30$ cm³ à $1\,920$ cm³ ; la face devient une face de $96$ cm².
:::

::: attention Erreur fréquente
Multiplier le volume par $4$ ou par $12$ : chaque dimension est multipliée par $4$, donc le volume par $4 \times 4 \times 4 = 64$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : grandeurs composées, contrôler un résultat
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une vitesse moyenne",
        "partie": _P[3],
        "enonce": r"Une cycliste parcourt $55$ km en $1$ h $40$ min. Quelle est sa vitesse moyenne ?",
        "choix": [r"$33$ km/h", r"$39{,}3$ km/h", r"$91{,}7$ km/h", r"$0{,}55$ km/h"],
        "bonne": 0,
        "explication": r"""1. **Convertir la durée** : $40$ min $= \dfrac{40}{60}$ h $= \dfrac{2}{3}$ h, donc $t = 1 + \dfrac{2}{3} = \dfrac{5}{3}$ h (figure).
2. **Appliquer** $v = \dfrac{d}{t}$ : $v = 55 \div \dfrac{5}{3} = 55 \times \dfrac{3}{5} = 33$ km/h.
3. **Contrôler** : en $\dfrac{5}{3}$ h à $33$ km/h, elle parcourt $33 \times \dfrac{5}{3} = 55$ km.

::: resultat
Sa vitesse moyenne est $33$ km/h.
:::

::: attention Erreur fréquente
Écrire $1$ h $40$ min $= 1{,}4$ h ($55 \div 1{,}4 \approx 39{,}3$ km/h) : $40$ min, c'est $\dfrac{2}{3}$ h, et non $0{,}4$ h.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'énergie consommée par un sèche-linge",
        "partie": _P[3],
        "enonce": r"Affirmation : « Un sèche-linge de $3$ kW qui fonctionne pendant $1$ h $24$ min consomme $4{,}2$ kWh. »",
        "reponse": True,
        "explication": r"""1. **La formule** : $E = P \times t$, en kWh si $P$ est en kW et $t$ en heures (figure).
2. **Convertir la durée** : $24$ min $= \dfrac{24}{60}$ h $= 0{,}4$ h, donc $t = 1{,}4$ h.
3. **Calculer** : $E = 3 \times 1{,}4 = 4{,}2$ kWh ; l'affirmation est vraie.

::: resultat
Vrai : $E = 3 \times 1{,}4 = 4{,}2$ kWh.
:::

::: attention Erreur fréquente
Calculer $3 \times 1{,}24 = 3{,}72$ kWh : la durée doit être écrite en heures décimales, et $1$ h $24$ min $= 1{,}4$ h.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Remplir une cuve",
        "partie": _P[3],
        "enonce": r"Une cuve de $0{,}32$ m³ est remplie par un tuyau de débit $16$ L/min. Combien de minutes faut-il pour la remplir ?",
        "nature": "nombre",
        "reponses": ["20"],
        "acceptees": ["20"],
        "refusees": ["0,02", "5120", "2"],
        "unite": "min",
        "placeholder": "durée",
        "explication": r"""1. **Unités cohérentes** : le débit est en L/min, on convertit donc la contenance : $0{,}32$ m³ $= 320$ dm³ $= 320$ L (figure).
2. **Isoler la durée** : $q = \dfrac{V}{t}$, donc $t = \dfrac{V}{q}$.
3. **Calculer** : $t = \dfrac{320}{16} = 20$ min.

::: resultat
Il faut $20$ minutes pour remplir la cuve.
:::

::: attention Erreur fréquente
Diviser $0{,}32$ par $16$ sans convertir ($0{,}02$) ou multiplier le volume par le débit ($5\,120$) : la durée est le volume **divisé** par le débit, dans des unités compatibles.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La masse d'un bloc de béton",
        "partie": _P[3],
        "enonce": r"Un bloc de béton a la forme d'un pavé droit de $80$ cm sur $50$ cm sur $20$ cm. La masse volumique du béton est $2\,300$ kg/m³. Ranger dans l'ordre les étapes du calcul de sa masse.",
        "etapes": [
            r"Convertir les dimensions en mètres : $0{,}8$ m, $0{,}5$ m et $0{,}2$ m.",
            r"Calculer le volume : $V = 0{,}8 \times 0{,}5 \times 0{,}2 = 0{,}08$ m³.",
            r"Appliquer $m = \rho \times V$ : $m = 2\,300 \times 0{,}08$.",
            r"Le bloc a une masse de $184$ kg.",
            r"Contrôle : $0{,}08$ m³ $= 80$ L et un litre de béton pèse $2{,}3$ kg ; $80 \times 2{,}3 = 184$.",
        ],
        "explication": r"""1. **Unités cohérentes** : la masse volumique est en kg/m³, on exprime donc les longueurs en mètres (figure).
2. **Volume puis masse** : $V = 0{,}8 \times 0{,}5 \times 0{,}2 = 0{,}08$ m³, puis $m = \rho \times V = 2\,300 \times 0{,}08 = 184$ kg.
3. **Contrôler** : $2\,300$ kg/m³, c'est $2{,}3$ kg par litre ; $80$ L de béton pèsent $80 \times 2{,}3 = 184$ kg.

::: resultat
Dimensions en mètres → volume $0{,}08$ m³ → $m = \rho \times V$ → $184$ kg → contrôle par litre.
:::

::: attention Erreur fréquente
Calculer le volume en cm³ ($80 \times 50 \times 20 = 80\,000$ cm³) puis le multiplier par $2\,300$ kg/m³ : on trouve $184$ millions de kg, un résultat absurde dû à des unités incohérentes.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Contrôler des résultats",
        "partie": _P[4],
        "enonce": r"Cocher les résultats justes.",
        "choix": [
            r"Une voiture qui roule à $75$ km/h pendant $20$ min parcourt $1\,500$ km.",
            r"Pour carreler $23$ m² avec des paquets de carreaux couvrant $1{,}25$ m² chacun, il faut acheter $19$ paquets.",
            r"Une bouteille de $1{,}5$ L a un volume de $1{,}5$ m³.",
            r"Une boîte de $20$ cm sur $10$ cm sur $5$ cm a une contenance de $1$ L.",
            r"Un débit de $7$ L/min correspond à $420$ L/h.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Arrondir un achat** : $23 \div 1{,}25 = 18{,}4$ ; $18$ paquets ne couvrent que $22{,}5$ m², il faut donc $19$ paquets (vrai) (figure).
2. **Unités cohérentes** : $20$ min $= \dfrac{1}{3}$ h, donc $d = 75 \times \dfrac{1}{3} = 25$ km ; $1\,500$ km vient de $75 \times 20$, des km/h multipliés par des minutes (faux) ; $7$ L/min $= 7 \times 60$ L/h $= 420$ L/h (vrai).
3. **Ordres de grandeur** : $20 \times 10 \times 5 = 1\,000$ cm³ $= 1$ dm³ $= 1$ L (vrai) ; $1{,}5$ L $= 1{,}5$ dm³ $= 0{,}0015$ m³, une bouteille ne mesure pas $1{,}5$ m³ (faux).

::: resultat
Vraies : il faut acheter $19$ paquets ; la boîte a une contenance de $1$ L ; $7$ L/min correspond à $420$ L/h.
:::

::: attention Erreur fréquente
Arrondir $18{,}4$ à $18$ paquets : pour un achat, on arrondit à l'entier **supérieur**, sinon il manque des carreaux.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Conversions",
        "intro": "Convertir des aires, des volumes, des contenances, des masses et des durées.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Volumes, agrandissement et réduction",
        "intro": "Calculer le volume d'un prisme, d'une boule et d'un cylindre, et connaître l'effet d'un agrandissement sur les aires et les volumes.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Grandeurs composées",
        "intro": "Calculer une vitesse, une énergie, une durée de remplissage et une masse, puis contrôler des résultats.",
        "duree": 7,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
