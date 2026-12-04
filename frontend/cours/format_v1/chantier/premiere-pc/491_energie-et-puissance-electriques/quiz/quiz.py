# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Énergie et puissance électriques » (physique-chimie Première, notion 491).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (charges, nombres d'électrons, caractéristique U = E − r I,
puissances, énergies et conversions, pertes R I², bilans E I = U I + r I², rendements recalculés ; programmes Python
EXÉCUTÉS). Parties = sections I à VI du cours (cours_493.txt) ; 6 parties → quiz _P[0:2], _P[2:4], _P[4:6].
Situations différentes du cours et des exercices : lampe torche, batterie externe, lampe frontale, sèche-cheveux,
plaque à induction, ligne de 2,5 Ω, perceuse, batterie de 12 V, veilles, chauffages ; épreuve : un robot tondeuse.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_491", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 491,
    "titre": "Énergie et puissance électriques",
    "parties": [
        "Le courant électrique",
        "Modéliser une source réelle de tension",
        "Puissance et énergie électriques",
        "L’effet Joule",
        "Bilan de puissance et rendement",
        "Calculer une consommation avec Python",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : courant électrique et source réelle
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les électrons dans le circuit d'une lampe",
        "partie": _P[0],
        "enonce": r"Une pile alimente une lampe. Dans le fil qui relie la borne $-$ de la pile à la lampe, comment se déplacent les électrons libres ?",
        "choix": [
            r"De la lampe vers la borne $-$ de la pile",
            r"De la borne $-$ de la pile vers la lampe",
            "Ils ne se déplacent pas : seul le courant circule",
            "Dans le sens conventionnel du courant",
        ],
        "bonne": 1,
        "explication": r"""1. **Sens conventionnel** : à l'extérieur de la pile, le courant va de la borne $+$ vers la borne $-$ ; dans ce fil, il va donc de la lampe vers la borne $-$.
2. **Électrons** : chargés négativement, ils se déplacent dans le sens opposé au sens conventionnel.
3. **Conclusion** : dans ce fil, ils partent de la borne $-$ et vont vers la lampe (figure).

::: resultat
Les électrons vont de la borne $-$ de la pile vers la lampe, en sens opposé au courant conventionnel.
:::

::: attention Erreur fréquente
Confondre le sens du courant et le sens de déplacement des électrons : dans un métal, ils sont opposés.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La capacité d'une batterie externe",
        "partie": _P[0],
        "enonce": r"Une batterie externe de capacité $10\,000$ mAh peut faire circuler une charge de $3{,}6 \times 10^{4}$ C.",
        "reponse": True,
        "explication": r"""1. **Conversion** : $10\,000\ \mathrm{mAh} = 10\ \mathrm{Ah}$.
2. **Ampère-heure** : $1\ \mathrm{Ah} = 1\ \mathrm{A} \times 3\,600\ \mathrm{s} = 3\,600$ C.
3. **Calcul** : $Q = 10 \times 3\,600 = 36\,000\ \mathrm{C} = 3{,}6 \times 10^{4}$ C (figure).

::: resultat
Vrai : $Q = 3{,}6 \times 10^{4}$ C.
:::

::: attention Erreur fréquente
Écrire $10\,000$ C : les milliampères-heures ne sont pas des coulombs ; il faut passer en ampères et en secondes.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les électrons d'une lampe torche",
        "partie": _P[0],
        "enonce": r"Une lampe torche est traversée par un courant de $0{,}32$ A pendant $5{,}0$ min. Combien d'électrons traversent une section du fil pendant cette durée ? Donner le résultat en $10^{20}$ électrons ($e = 1{,}6 \times 10^{-19}$ C).",
        "nature": "nombre",
        "reponses": ["6,0"],
        "acceptees": ["6,0", "6"],
        "refusees": ["0,10", "0,1", "96", "1,6"],
        "tolerance": 0.05,
        "unite": "× 10^20",
        "placeholder": "nombre",
        "explication": r"""1. **Durée en secondes** : $\Delta t = 5{,}0 \times 60 = 300$ s.
2. **Charge** : $Q = I \times \Delta t = 0{,}32 \times 300 = 96$ C.
3. **Nombre d'électrons** : $N = \dfrac{Q}{e} = \dfrac{96}{1{,}6 \times 10^{-19}} = 6{,}0 \times 10^{20}$ (figure).

::: resultat
$N = 6{,}0 \times 10^{20}$ électrons.
:::

::: attention Erreur fréquente
Garder la durée en minutes : $Q = 0{,}32 \times 5{,}0 = 1{,}6$ C donne soixante fois trop peu d'électrons.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Modéliser une source réelle",
        "partie": _P[1],
        "enonce": r"On veut modéliser une pile réelle par $U = E - r I$ à partir de mesures. Remettre dans l'ordre les étapes de la méthode.",
        "etapes": [
            r"Mesurer $U$ et $I$ pour plusieurs résistances branchées aux bornes de la pile",
            r"Tracer la caractéristique $U = f(I)$ et vérifier que les points sont alignés sur une droite décroissante",
            r"Lire l'ordonnée à l'origine : c'est la tension à vide $E$",
            r"Calculer le coefficient directeur de la droite : $r$ en est l'opposé",
        ],
        "explication": r"""1. **Mesures** : un ampèremètre en série et un voltmètre aux bornes de la pile donnent des couples $(I\ ;\ U)$.
2. **Caractéristique** : si les points sont alignés sur une droite décroissante, le modèle $U = E - r I$ convient.
3. **Tension à vide** : pour $I = 0$, $U = E$ : c'est l'ordonnée à l'origine.
4. **Résistance interne** : la droite a pour coefficient directeur $-r$ ; on en déduit aussi la tension perdue $r I$ et l'intensité de court-circuit $\dfrac{E}{r}$ (figure).

::: resultat
Mesurer, tracer et vérifier l'alignement, lire $E$, calculer $r$ à partir du coefficient directeur.
:::

::: attention Erreur fréquente
Prendre $r$ égal au coefficient directeur : celui-ci est négatif, alors qu'une résistance est toujours positive.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La caractéristique d'une lampe frontale",
        "partie": _P[1],
        "enonce": r"On relève la tension $U$ aux bornes du bloc de piles d'une lampe frontale pour plusieurs intensités $I$ (figure). Quelles affirmations sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            r"La tension à vide vaut $6{,}0$ V",
            r"La résistance interne vaut $-1{,}6\ \Omega$",
            r"Pour $I = 1{,}25$ A, la tension aux bornes vaut $4{,}0$ V",
            r"En court-circuit, l'intensité vaudrait $9{,}6$ A",
            r"Quand $I$ augmente de $0{,}25$ A, $U$ diminue de $0{,}40$ V",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Allure** : points alignés sur une droite décroissante : le modèle $U = E - r I$ convient ; à $I = 0$, $E = 6{,}0$ V : juste.
2. **Pente** : quand $I$ augmente de $0{,}25$ A, $U$ baisse de $0{,}40$ V : juste ; $r = \dfrac{0{,}40}{0{,}25} = 1{,}6\ \Omega$, positive : $-1{,}6\ \Omega$ est faux.
3. **Prévision** : $U = 6{,}0 - 1{,}6 \times 1{,}25 = 4{,}0$ V : juste.
4. **Court-circuit** : $I_{cc} = \dfrac{E}{r} = \dfrac{6{,}0}{1{,}6} \approx 3{,}8$ A ; $9{,}6$ vient de $E \times r$ : faux (figure).

::: resultat
Justes : $E = 6{,}0$ V, $U = 4{,}0$ V pour $1{,}25$ A, baisse de $0{,}40$ V pour $0{,}25$ A.
:::

::: attention Erreur fréquente
Calculer le court-circuit par $E \times r$ : l'intensité de court-circuit est $E / r$, obtenue pour $U = 0$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : puissance, énergie et effet Joule
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'énergie d'un sèche-cheveux",
        "partie": _P[2],
        "enonce": r"Un sèche-cheveux de $1\,800$ W fonctionne pendant $10$ min. Quelle énergie électrique reçoit-il ?",
        "choix": [r"$18$ kWh", r"$0{,}30$ kWh", r"$1{,}8$ kWh", r"$0{,}18$ kWh"],
        "bonne": 1,
        "explication": r"""1. **Durée en heures** : $10\ \mathrm{min} = \dfrac{10}{60}\ \mathrm{h} \approx 0{,}167$ h.
2. **Puissance en kilowatts** : $P = 1{,}8$ kW.
3. **Énergie** : $\mathcal{E} = P \times \Delta t = 1{,}8 \times \dfrac{10}{60} = 0{,}30$ kWh, soit $1{,}1 \times 10^{6}$ J (figure).

::: resultat
$\mathcal{E} = 0{,}30$ kWh.
:::

::: attention Erreur fréquente
Écrire $10\ \mathrm{min} = 0{,}10$ h : une heure compte $60$ minutes, pas $100$ ; on trouverait $0{,}18$ kWh.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Puissance et énergie",
        "partie": _P[2],
        "enonce": r"Un appareil de grande puissance consomme toujours plus d'énergie qu'un appareil de petite puissance.",
        "reponse": False,
        "explication": r"""1. **Relation** : $\mathcal{E} = P \times \Delta t$ : l'énergie dépend de la puissance **et** de la durée.
2. **Exemple** : une lampe de $8{,}0$ W allumée $100$ h consomme $8{,}0 \times 100 = 800$ Wh $= 0{,}80$ kWh.
3. **Comparaison** : un micro-ondes de $1\,200$ W utilisé $30$ min consomme $1{,}2 \times 0{,}50 = 0{,}60$ kWh : moins que la lampe (figure).

::: resultat
Faux : un appareil peu puissant mais longtemps allumé peut consommer davantage.
:::

::: attention Erreur fréquente
Confondre puissance et énergie : la puissance mesure la rapidité du transfert, l'énergie sa quantité totale.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La plaque à induction",
        "partie": _P[2],
        "enonce": r"La plaque signalétique d'une table de cuisson à induction indique « $230$ V ; $3\,680$ W ». Quelle est l'intensité du courant qui la traverse en fonctionnement nominal, en A ?",
        "nature": "nombre",
        "reponses": ["16"],
        "acceptees": ["16", "16,0"],
        "refusees": ["0,0625", "0,063", "0,06"],
        "tolerance": 0.1,
        "unite": "A",
        "placeholder": "intensité",
        "explication": r"""1. **Relation** : $P = U \times I$, donc $I = \dfrac{P}{U}$.
2. **Valeurs nominales** : $P = 3\,680$ W et $U = 230$ V.
3. **Calcul** : $I = \dfrac{3\,680}{230} = 16$ A ; c'est pourquoi ce type d'appareil a sa propre ligne, protégée par un disjoncteur adapté (figure).

::: resultat
$I = 16$ A.
:::

::: attention Erreur fréquente
Calculer $\dfrac{U}{P}$ : on obtient $0{,}0625$, qui n'est pas une intensité ; c'est la puissance qu'on divise par la tension.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Effet Joule utile ou nuisible",
        "partie": _P[3],
        "enonce": r"Associer chaque appareil au rôle qu'y joue l'effet Joule.",
        "gauche": ["Un grille-pain", "Un fusible", "Une ligne électrique", "Le processeur d'un ordinateur"],
        "droite": [
            "Utile : il dore le pain",
            "Utile : il fond et coupe le courant s'il est trop intense",
            "Nuisible : on le réduit en transportant sous haute tension",
            "Nuisible : un ventilateur évacue la chaleur",
        ],
        "explication": r"""1. **Principe** : tout conducteur parcouru par un courant s'échauffe ; l'énergie thermique est soit recherchée, soit perdue.
2. **Effet utile** : le grille-pain chauffe grâce à lui ; le fil d'un fusible fond si l'intensité, donc $R I^2$, devient trop grande.
3. **Effet nuisible** : dans une ligne, les pertes $R I^2$ diminuent quand on élève la tension ; dans un processeur, la chaleur doit être évacuée (figure).

::: resultat
Grille-pain et fusible : effet Joule utile ; ligne électrique et processeur : effet Joule nuisible.
:::

::: attention Erreur fréquente
Croire que l'effet Joule est toujours une perte : dans un appareil de chauffage ou un fusible, c'est lui qui est recherché.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une ligne vers un village",
        "partie": _P[3],
        "enonce": r"Une ligne de résistance $R = 2{,}5\ \Omega$ transporte une puissance de $200$ kW vers un village (figure). On compare un transport sous $5{,}0$ kV et sous $50$ kV. Quelles affirmations sont justes ?",
        "figure": "b5_enonce",
        "choix": [
            r"Sous $5{,}0$ kV, l'intensité dans la ligne vaut $40$ A",
            r"Sous $5{,}0$ kV, les pertes par effet Joule valent $4{,}0$ kW, soit $2{,}0\ \%$ de la puissance transportée",
            r"Passer à $50$ kV divise les pertes par $10$",
            r"Sous $50$ kV, les pertes valent $40$ W",
            "Doubler la résistance de la ligne ne change pas les pertes",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Intensité** : $I = \dfrac{P}{U} = \dfrac{2{,}0 \times 10^{5}}{5{,}0 \times 10^{3}} = 40\ \mathrm{A}$ : juste.
2. **Pertes** : $P_J = R I^2 = 2{,}5 \times 40^2 = 4{,}0 \times 10^{3}\ \mathrm{W}$, soit $\dfrac{4{,}0}{200} = 2{,}0\ \%$ : juste.
3. **Sous $50$ kV** : $I = 4{,}0$ A et $P_J = 2{,}5 \times 4{,}0^2 = 40$ W : juste ; la tension est multipliée par $10$, les pertes sont divisées par $10^2 = 100$ : « par $10$ » est faux (figure).
4. **Résistance** : $P_J = R I^2$ est proportionnelle à $R$ : doubler $R$ double les pertes : faux.

::: resultat
Justes : $40$ A sous $5{,}0$ kV, pertes de $4{,}0$ kW ($2{,}0\ \%$), puis $40$ W sous $50$ kV.
:::

::: attention Erreur fréquente
Oublier le carré dans $R I^2$ : diviser l'intensité par $10$ divise les pertes par $100$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : bilan, rendement et programmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le rendement d'une perceuse",
        "partie": _P[4],
        "enonce": r"Une perceuse reçoit une puissance électrique de $600$ W et fournit une puissance mécanique de $420$ W. Quel est son rendement ?",
        "choix": [r"$1{,}4$", r"$0{,}30$", r"$0{,}70$", r"$180$ W"],
        "bonne": 2,
        "explication": r"""1. **Bilan** : puissance reçue $600$ W (électrique) ; puissance utile $420$ W (mécanique) ; le reste est perdu en chaleur.
2. **Rendement** : $\eta = \dfrac{P_{utile}}{P_{reçue}} = \dfrac{420}{600} = 0{,}70$, soit $70\ \%$.
3. **Pertes** : $600 - 420 = 180$ W, surtout par effet Joule dans les bobinages et par frottements (figure).

::: resultat
$\eta = 0{,}70$, soit $70\ \%$.
:::

::: attention Erreur fréquente
Inverser le rapport : $\dfrac{600}{420} \approx 1{,}4$ est supérieur à $1$, ce qui est impossible pour un rendement.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le bilan de puissance d'une pile",
        "partie": _P[4],
        "enonce": r"Dans le bilan de puissance d'une pile, $E I = U I + r I^2$, le terme $U I$ représente la puissance perdue dans la pile.",
        "reponse": False,
        "explication": r"""1. **Terme $E I$** : puissance totale convertie par la pile, d'énergie chimique en énergie électrique.
2. **Terme $U I$** : puissance électrique fournie au reste du circuit, c'est la puissance **utile**.
3. **Terme $r I^2$** : puissance dissipée par effet Joule dans la pile elle-même : c'est lui, la perte (figure).

::: resultat
Faux : la perte dans la pile est $r I^2$ ; $U I$ est la puissance fournie au circuit.
:::

::: attention Erreur fréquente
Confondre les deux termes : la tension $U$ est celle **aux bornes**, disponible pour le circuit.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une batterie alimente une résistance",
        "partie": _P[4],
        "enonce": r"Une batterie ($E = 12$ V, $r = 0{,}40\ \Omega$) alimente une résistance $R = 5{,}6\ \Omega$. Quel est le rendement de la batterie, en % ?",
        "nature": "nombre",
        "reponses": ["93"],
        "acceptees": ["93", "93,3", "93,33"],
        "refusees": ["107", "6,7", "7"],
        "tolerance": 0.5,
        "unite": "%",
        "placeholder": "rendement",
        "explication": r"""1. **Intensité** : loi des mailles, $E = (R + r) I$, donc $I = \dfrac{12}{5{,}6 + 0{,}40} = 2{,}0$ A.
2. **Puissances** : la batterie convertit $E I = 12 \times 2{,}0 = 24$ W ; elle fournit à la résistance $R I^2 = 5{,}6 \times 2{,}0^2 = 22{,}4$ W ; elle perd $r I^2 = 1{,}6$ W.
3. **Rendement** : $\eta = \dfrac{22{,}4}{24} \approx 0{,}933$, soit $93\ \%$ (figure).

::: resultat
$\eta \approx 93\ \%$.
:::

::: attention Erreur fréquente
Oublier la résistance interne dans la loi des mailles : $I = \dfrac{12}{5{,}6}$ serait trop grande et le rendement vaudrait faussement $100\ \%$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le coût des veilles",
        "partie": _P[5],
        "enonce": r"""Ce programme calcule l'énergie consommée en un an par trois appareils laissés en veille jour et nuit ; le second nombre de chaque appareil est sa puissance de veille, en watts.

```python
veilles = [("télévision", 1.0),
           ("décodeur", 12.0),
           ("console", 8.0)]
total = 0
for nom, P in veilles:
    total = total + P * 8760 / 1000
print(round(total, 1), "kWh")
```

Associer chaque morceau du programme à son rôle.""",
        "gauche": [r"`total = 0`", r"`for nom, P in veilles:`", r"`P * 8760`", r"`/ 1000`"],
        "droite": [
            "Partir d'une énergie totale nulle",
            "Prendre les appareils un par un",
            "Énergie d'un appareil en un an, en wattheures",
            "Convertir les wattheures en kilowattheures",
        ],
        "explication": r"""1. **Initialisation** : `total = 0` : la somme part de zéro.
2. **Boucle** : `for nom, P in veilles:` traite chaque appareil à son tour, avec sa puissance `P`.
3. **Énergie** : une année compte $365 \times 24 = 8\,760$ h ; `P * 8760` est l'énergie en wattheures.
4. **Conversion** : `/ 1000` donne des kilowattheures ; le programme affiche `184.0 kWh`, soit environ $37$ € par an à $0{,}20$ € le kilowattheure (figure).

::: resultat
`total = 0` : initialiser ; `for` : parcourir les appareils ; `P * 8760` : énergie annuelle en Wh ; `/ 1000` : passage en kWh.
:::

::: attention Erreur fréquente
Oublier la division par $1\,000$ : le total serait en wattheures, mille fois plus grand que le nombre de kilowattheures.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux radiateurs simulés",
        "partie": _P[5],
        "enonce": r"""On étudie deux radiateurs électriques sous $230$ V.

```python
for P in [400, 1200]:
    R = 230 ** 2 / P
    I = 230 / R
    print(P, round(R), round(I, 1))
```

Le programme affiche `400 132 1.7` puis `1200 44 5.2`. Quelles affirmations sont justes ?""",
        "choix": [
            r"Le programme calcule la résistance par $R = \dfrac{U^2}{P}$",
            "Plus la puissance est grande, plus la résistance est grande",
            r"Pour $1\,200$ W, l'intensité vaut environ $5{,}2$ A",
            r"L'intensité est calculée par la loi d'Ohm, $I = \dfrac{U}{R}$",
            "Le programme affiche les énergies consommées en une heure, en joules",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Résistance** : `R = 230 ** 2 / P` traduit $P = \dfrac{U^2}{R}$, soit $R = \dfrac{U^2}{P}$ : juste.
2. **Comparaison** : $132\ \Omega$ pour $400$ W, $44\ \Omega$ pour $1\,200$ W : la résistance est plus **petite** quand la puissance est plus grande : faux.
3. **Intensité** : `I = 230 / R` est la loi d'Ohm : juste ; pour $1\,200$ W, $I = \dfrac{230}{44{,}1} \approx 5{,}2$ A : juste, et l'on vérifie $U I = 230 \times 5{,}2 \approx 1\,200$ W (figure).
4. **Affichage** : chaque ligne donne la puissance, la résistance et l'intensité, aucune énergie : faux.

::: resultat
Justes : $R = U^2 / P$, $I \approx 5{,}2$ A pour $1\,200$ W, intensité calculée par la loi d'Ohm.
:::

::: attention Erreur fréquente
Croire qu'une plus grande résistance chauffe davantage sous la même tension : $P = \dfrac{U^2}{R}$ diminue quand $R$ augmente.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Courant électrique et source réelle",
        "intro": "Électrons dans un fil, capacité d'une batterie, modèle et caractéristique d'une source réelle.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Puissance, énergie et effet Joule",
        "intro": "Un sèche-cheveux, une lampe et un micro-ondes, une plaque à induction, l'effet Joule, une ligne électrique.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Bilan de puissance, rendement et programmes",
        "intro": "Une perceuse, le bilan d'une pile, une batterie et sa résistance, deux programmes Python à lire.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
