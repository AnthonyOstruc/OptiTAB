# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Émission et perception d’un son » (physique-chimie Seconde, notion 511).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Un phare émet en même temps un signal radio et le son de sa corne de brume ; un bateau entend la corne 4,5 s après le
signal radio : d = 340 × 4,5 = 1 530 m ; 5 périodes en 31,0 ms : T = 6,2 ms, f ≈ 161 Hz (audible, grave) ; cloche
sous-marine reçue au bout de 1,0 s ; niveaux 121 dB près de la corne, 79 dB sur le pont (4 cornes : 85 dB ;
casque de 36 dB : 85 dB) ; programme Python des
fréquences. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "L’émission d’un son",
    "La propagation d’un son",
    "Les signaux sonores périodiques",
    "La perception d’un son",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la corne de brume d'un phare",
    "intro": "Une épreuve en 8 questions : émission, propagation dans l'air et dans l'eau, période et fréquence, perception et niveaux sonores, et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV],
    "contexte": r"""Par temps de brouillard, un phare émet au même instant un signal radio et le son de sa corne de brume, dans laquelle de l'air comprimé fait vibrer une membrane. Un bateau capte le signal radio pratiquement instantanément, puis entend la corne $4{,}5$ s plus tard (figure).

À bord, un microphone relié à une interface enregistre le son de la corne : $5$ périodes du signal occupent $31{,}0$ ms. Un sonomètre indique $79$ dB sur le pont ; près de la corne, le niveau atteint $121$ dB.

Données : vitesse du son dans l'air : $340$ m/s ; dans l'eau de mer : $1\,500$ m/s ; seuil de danger : $85$ dB (au plus $8$ h d'exposition par jour à ce niveau) ; seuil de douleur : $120$ dB.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'émission du son",
            "partie": _I,
            "enonce": r"La corne de brume produit un son parce que :",
            "choix": [
                "sa membrane vibre et crée dans l'air des compressions et des dilatations",
                "elle projette de l'air qui voyage jusqu'au bateau",
                "elle transforme la lumière du phare en son",
                "le brouillard transporte ses gouttes d'eau jusqu'au bateau",
            ],
            "bonne": 0,
            "explication": r"""1. **La source** : un son est produit par un objet qui vibre ; ici, l'air comprimé fait vibrer la membrane de la corne (figure).
2. **Dans l'air** : en vibrant, la membrane pousse et tire l'air voisin : elle crée des compressions et des dilatations.
3. **La propagation** : cette perturbation se transmet de proche en proche ; l'air, lui, ne voyage pas jusqu'au bateau.

::: resultat
Sa membrane vibre et crée dans l'air des compressions et des dilatations.
:::

::: attention Erreur fréquente
Croire que le son est de l'air qui se déplace de la source à l'oreille : chaque tranche d'air oscille sur place ; seule la perturbation avance.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Radio et son dans le vide",
            "partie": _II,
            "enonce": r"Le signal radio et le son de la corne pourraient tous les deux se propager dans le vide.",
            "reponse": False,
            "explication": r"""1. **Le son** : c'est une suite de compressions et de dilatations de la matière ; il lui faut un milieu matériel (figure).
2. **Le vide** : sans matière, rien à comprimer ni à dilater : le son ne s'y propage pas.
3. **La radio** : comme la lumière, le signal radio se propage dans le vide (les sondes spatiales communiquent par radio). L'affirmation est fausse.

::: resultat
Faux : le signal radio se propage dans le vide, pas le son de la corne.
:::

::: attention Erreur fréquente
Penser que tout signal se propage comme la lumière : le son a toujours besoin d'un milieu matériel (gaz, liquide ou solide).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La distance du phare",
            "partie": _II,
            "enonce": r"Le signal radio arrivant pratiquement instantanément, calculer la distance entre le phare et le bateau, en m.",
            "nature": "nombre",
            "reponses": ["1530"],
            "acceptees": ["1530", "1,53×10^3", "1,5×10^3"],
            "refusees": ["765", "75,6", "6750"],
            "tolerance": 30,
            "unite": "m",
            "placeholder": "distance",
            "explication": r"""1. **La durée de propagation** : la radio part et arrive au même instant ; le son, parti en même temps, met donc $\Delta t = 4{,}5$ s (figure).
2. **La formule** : $d = v \times \Delta t$, avec la vitesse du son dans l'air.
3. **Calculer** : $d = 340 \times 4{,}5 = 1\,530$ m, soit environ $1{,}5$ km.

::: resultat
$d = 1\,530$ m.
:::

::: attention Erreur fréquente
Diviser par $2$ comme pour un écho : ici le son fait un seul trajet, du phare au bateau ; on ne divise par $2$ que pour un aller et retour.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La fréquence de la corne",
            "partie": _III,
            "enonce": r"Calculer la fréquence du son de la corne, en Hz.",
            "nature": "nombre",
            "reponses": ["161"],
            "acceptees": ["161", "160", "161,3"],
            "refusees": ["0,16", "32", "806"],
            "tolerance": 2,
            "unite": "Hz",
            "placeholder": "fréquence",
            "explication": r"""1. **La période** : $5T = 31{,}0$ ms, donc $T = \dfrac{31{,}0}{5} = 6{,}2$ ms (figure).
2. **Convertir** : $T = 6{,}2 \times 10^{-3}$ s.
3. **La fréquence** : $f = \dfrac{1}{T} = \dfrac{1}{6{,}2 \times 10^{-3}} \approx 161$ Hz.

::: resultat
$f \approx 161$ Hz.
:::

::: attention Erreur fréquente
Prendre $31{,}0$ ms pour la période : c'est la durée de $5$ périodes ; on trouverait $32$ Hz, cinq fois trop peu. Il faut d'abord diviser par le nombre de périodes.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Quel son ?",
            "partie": _IV,
            "enonce": r"Le son de la corne, de fréquence voisine de $161$ Hz, est :",
            "choix": [
                "un son audible, grave",
                "un infrason",
                "un son audible, aigu",
                "un ultrason",
            ],
            "bonne": 0,
            "explication": r"""1. **Les domaines** : l'oreille humaine entend de $20$ Hz à $20\,000$ Hz ; en dessous, infrasons ; au-dessus, ultrasons (figure).
2. **Situer** : $20 < 161 < 20\,000$ : le son est audible.
3. **La hauteur** : $161$ Hz est une fréquence basse, proche de celle d'une voix d'homme : le son est grave ; il porte loin dans le brouillard.

::: resultat
Un son audible, grave.
:::

::: attention Erreur fréquente
Confondre grave et fort : une corne de brume est très forte (amplitude, niveau en dB) mais grave (fréquence basse).
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une cloche sous-marine",
            "partie": _II,
            "enonce": r"Au même instant, le phare fait aussi sonner une cloche immergée ; le bateau en capte le son avec un microphone sous-marin. Cocher les affirmations vraies.",
            "choix": [
                r"Dans l'eau, le son met environ $1{,}0$ s pour parcourir les $1\,530$ m.",
                "Le son de la cloche arrive après celui de la corne.",
                r"L'écart d'environ $3{,}5$ s entre l'arrivée des deux sons permettrait aussi de trouver la distance.",
                r"Dans l'eau, le son se propage environ $4$ fois plus vite que dans l'air.",
                "L'eau étant un liquide, le son s'y propage moins vite que dans l'air.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Dans l'eau** : $\Delta t = \dfrac{d}{v} = \dfrac{1\,530}{1\,500} \approx 1{,}0$ s (vrai) ; la cloche arrive donc avant la corne ($4{,}5$ s) (faux) (figure).
2. **Comparer les milieux** : $\dfrac{1\,500}{340} \approx 4{,}4$ : le son va environ $4$ fois plus vite dans l'eau (vrai) ; un liquide, plus rigide que l'air, le propage plus vite (faux).
3. **L'écart** : $4{,}5 - 1{,}0 \approx 3{,}5$ s ; il ne dépend que de la distance : on pourrait s'en servir pour la calculer (vrai).

::: resultat
Vraies : dans l'eau, le son met environ $1{,}0$ s ; l'écart d'environ $3{,}5$ s permettrait aussi de trouver la distance ; le son va environ $4$ fois plus vite dans l'eau.
:::

::: attention Erreur fréquente
Croire que le son est ralenti par l'eau : il est plus rapide dans les liquides que dans les gaz, et encore plus dans les solides.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les niveaux sonores",
            "partie": _IV,
            "enonce": r"Cocher les affirmations vraies sur les niveaux d'intensité sonore.",
            "choix": [
                "Le niveau en décibels est proportionnel à l'intensité sonore.",
                "Près de la corne, le niveau dépasse le seuil de douleur.",
                r"Quatre cornes identiques sonnant ensemble donneraient environ $85$ dB sur le pont.",
                r"Sur le pont, à $79$ dB, l'écoute devient dangereuse au bout de $8$ h.",
                r"Avec un casque antibruit qui retire $36$ dB, un gardien placé près de la corne pourrait y rester jusqu'à $8$ h par jour.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Les seuils** : $121$ dB dépasse le seuil de douleur, $120$ dB (vrai) ; $79$ dB est sous le seuil de danger, $85$ dB : pas de durée limite (faux) (figure).
2. **Plusieurs sources** : chaque doublement de l'intensité ajoute environ $3$ dB ; quatre cornes, c'est deux doublements : $79 + 2 \times 3 = 85$ dB (vrai) ; l'échelle n'est donc pas proportionnelle (faux).
3. **Le casque** : $121 - 36 = 85$ dB, le seuil de danger : la durée maximale est de $8$ h par jour (vrai).

::: resultat
Vraies : près de la corne, le niveau dépasse le seuil de douleur ; quatre cornes donneraient environ $85$ dB sur le pont ; avec le casque, le gardien pourrait rester $8$ h par jour près de la corne.
:::

::: attention Erreur fréquente
Multiplier les décibels par le nombre de sources ($4 \times 79 = 316$ dB) : quadrupler l'intensité n'ajoute qu'environ $6$ dB.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les fréquences en Python",
            "partie": _III,
            "enonce": r"""Trois enregistrements de la corne ont été mesurés : $n$ périodes et leur durée totale, en ms. Le programme suivant en déduit la fréquence.

```python
mesures = [(5, 31.0), (4, 24.8),
           (8, 49.6)]
for n, duree in mesures:
    T = duree / n / 1000
    print(n, round(1 / T))
```

Cocher les affirmations vraies.""",
            "choix": [
                r"Les trois mesures donnent la même fréquence, $161$ Hz.",
                "La division par 1000 convertit la période de millisecondes en secondes.",
                r"Sans la division par `n`, la première ligne afficherait une fréquence cinq fois trop grande.",
                "Mesurer 8 périodes plutôt que 4 rend la mesure de la période plus précise.",
                "Les valeurs affichées après n sont des périodes, en millisecondes.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **L'affichage** : $\dfrac{31{,}0}{5} = \dfrac{24{,}8}{4} = \dfrac{49{,}6}{8} = 6{,}2$ ms : le programme affiche `5 161`, `4 161` puis `8 161` (vrai) ; ce sont des fréquences en hertz, pas des périodes (faux) (figure).
2. **Les opérations** : `/ n` donne une période, `/ 1000` la convertit en secondes (vrai) ; sans `/ n`, la « période » serait $5$ fois trop longue et la fréquence $5$ fois trop petite (faux).
3. **La précision** : une erreur de lecture se répartit sur plus de périodes : mesurer $8$ périodes est plus précis (vrai).

::: resultat
Vraies : les trois mesures donnent $161$ Hz ; la division par 1000 convertit les millisecondes en secondes ; mesurer 8 périodes est plus précis.
:::

::: attention Erreur fréquente
Calculer `1 / duree` sans convertir : avec $T$ en millisecondes, $f = \dfrac{1}{6{,}2} \approx 0{,}16$, un nombre de périodes par milliseconde, pas des hertz.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
