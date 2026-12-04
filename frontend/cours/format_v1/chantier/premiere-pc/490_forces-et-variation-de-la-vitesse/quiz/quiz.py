# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Forces et variation de la vitesse » (physique-chimie Première, notion 490).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (vitesses calculées à partir des positions, vecteurs
variation de vitesse construits par coordonnées, sommes des forces, rôle de la masse, programmes Python EXÉCUTÉS).
Parties = sections I à IV du cours (cours_492.txt) ; 4 parties → quiz _P[0:2], _P[1:3], _P[2:4].
Situations différentes du cours et des exercices : trottinette, voiture dans un virage, bille qui ralentit, goutte de
pluie, sprinter, téléski, rond-point, luge, kayak, balle lancée, palet freiné ; épreuve : un avion au décollage.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_490", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 490,
    "titre": "Forces et variation de la vitesse",
    "parties": [
        "Le vecteur vitesse",
        "Le vecteur variation de vitesse",
        "Forces et variation de vitesse",
        "Simuler un mouvement",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vecteur vitesse et variation de vitesse
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une trottinette chronophotographiée",
        "partie": _P[0],
        "enonce": r"Sur la chronophotographie d'une trottinette, les positions sont enregistrées toutes les $\tau = 40$ ms. La distance réelle $M_1M_3$ vaut $24$ cm. Quelle est la valeur de la vitesse au point $M_2$ ?",
        "choix": [
            r"$1{,}5\ \mathrm{m\cdot s^{-1}}$",
            r"$6{,}0\ \mathrm{m\cdot s^{-1}}$",
            r"$3{,}0\ \mathrm{m\cdot s^{-1}}$",
            r"$0{,}30\ \mathrm{m\cdot s^{-1}}$",
        ],
        "bonne": 2,
        "explication": r"""1. **Formule** : $v_2 = \dfrac{M_1M_3}{2\tau}$ : la distance $M_1M_3$ est parcourue pendant deux intervalles de temps.
2. **Unités** : $M_1M_3 = 0{,}24$ m et $2\tau = 2 \times 0{,}040 = 0{,}080$ s.
3. **Calcul** : $v_2 = \dfrac{0{,}24}{0{,}080} = 3{,}0\ \mathrm{m\cdot s^{-1}}$ ; le vecteur $\vec v_2$ part de $M_2$, parallèle à $[M_1M_3]$, dans le sens du mouvement (figure).

::: resultat
$v_2 = 3{,}0\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Diviser $M_1M_3$ par $\tau$ au lieu de $2\tau$ : on trouve $6{,}0\ \mathrm{m\cdot s^{-1}}$, deux fois trop.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La direction du vecteur vitesse",
        "partie": _P[0],
        "enonce": r"Sur une trajectoire courbe, le vecteur vitesse $\vec v_i$ au point $M_i$ est dirigé de $M_i$ vers le point suivant $M_{i+1}$.",
        "reponse": False,
        "explication": r"""1. **Définition** : $\vec v_i \approx \dfrac{\overrightarrow{M_{i-1}M_{i+1}}}{2\tau}$ : il est parallèle au segment $[M_{i-1}M_{i+1}]$.
2. **Tangente** : sur une courbe, ce segment est parallèle à la tangente en $M_i$ ; le vecteur vitesse est tangent à la trajectoire.
3. **Comparaison** : la direction de $M_i$ vers $M_{i+1}$ est une corde qui coupe la courbe : elle n'est pas tangente en $M_i$ (figure).

::: resultat
Faux : $\vec v_i$ est **tangent** à la trajectoire, parallèle à $[M_{i-1}M_{i+1}]$.
:::

::: attention Erreur fréquente
Tracer le vecteur vitesse vers le point suivant : sur une trajectoire courbe, ce n'est pas la direction de la tangente.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une voiture dans un virage",
        "partie": _P[1],
        "enonce": r"Une voiture prend un virage à vitesse constante. Dans un repère lié au sol, ses vecteurs vitesse ont pour coordonnées $\vec v_1\,(12\ ;\ 0)$ et $\vec v_3\,(9{,}6\ ;\ 7{,}2)$, en $\mathrm{m\cdot s^{-1}}$. Quelle est la valeur de $\Delta \vec v_2 = \vec v_3 - \vec v_1$, en $\mathrm{m\cdot s^{-1}}$ ?",
        "nature": "nombre",
        "reponses": ["7,6"],
        "acceptees": ["7,6", "7,59", "7,58"],
        "refusees": ["0", "2,4", "7,2", "12"],
        "tolerance": 0.05,
        "unite": "m/s",
        "placeholder": "valeur",
        "explication": r"""1. **Valeurs des vitesses** : $v_1 = 12\ \mathrm{m\cdot s^{-1}}$ et $v_3 = \sqrt{9{,}6^2 + 7{,}2^2} = 12\ \mathrm{m\cdot s^{-1}}$ : la valeur ne change pas.
2. **Coordonnées** : $\Delta \vec v_2 = (9{,}6 - 12\ ;\ 7{,}2 - 0) = (-2{,}4\ ;\ 7{,}2)$.
3. **Valeur** : $\Delta v_2 = \sqrt{(-2{,}4)^2 + 7{,}2^2} = 7{,}6\ \mathrm{m\cdot s^{-1}}$, dirigé vers l'intérieur du virage (figure).

::: resultat
$\Delta v_2 = 7{,}6\ \mathrm{m\cdot s^{-1}}$ : le vecteur vitesse a changé, sa valeur non.
:::

::: attention Erreur fréquente
Répondre $0$ parce que la vitesse reste de $12\ \mathrm{m\cdot s^{-1}}$ : la direction du vecteur vitesse a tourné, donc $\Delta \vec v \neq \vec 0$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le sens du vecteur variation de vitesse",
        "partie": _P[1],
        "enonce": r"Associer chaque mouvement au vecteur variation de vitesse $\Delta \vec v$ correspondant.",
        "gauche": [
            "Une voiture freine en ligne droite",
            "Une moto accélère en ligne droite",
            "Un vélo prend un virage à vitesse constante",
            "Un palet glisse en ligne droite à vitesse constante",
        ],
        "droite": [
            r"$\Delta \vec v$ de sens opposé à la vitesse",
            r"$\Delta \vec v$ dans le sens de la vitesse",
            r"$\Delta \vec v$ vers l'intérieur du virage",
            r"$\Delta \vec v = \vec 0$",
        ],
        "explication": r"""1. **Construction** : $\Delta \vec v$ va de l'extrémité de l'ancien vecteur vitesse à l'extrémité du nouveau.
2. **Ligne droite** : si la vitesse diminue, le nouveau vecteur est plus court : $\Delta \vec v$ pointe vers l'arrière ; si elle augmente, vers l'avant.
3. **Virage** : les deux vecteurs ont la même longueur mais des directions différentes : $\Delta \vec v$ est dirigé vers l'intérieur du virage.
4. **Vitesse constante en ligne droite** : les deux vecteurs sont identiques : $\Delta \vec v = \vec 0$ (figure).

::: resultat
Freinage : opposé à la vitesse ; accélération : dans le sens de la vitesse ; virage : vers l'intérieur ; vitesse constante en ligne droite : nul.
:::

::: attention Erreur fréquente
Croire qu'un virage à vitesse constante donne $\Delta \vec v = \vec 0$ : $\Delta \vec v$ n'est nul que si la valeur, la direction et le sens restent les mêmes.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une bille qui ralentit",
        "partie": _P[1],
        "enonce": r"Une bille roule en ligne droite sur un tapis. Ses positions sont enregistrées toutes les $\tau = 0{,}25$ s ; les distances réelles entre positions successives valent $15$, $13$, $11$, $9$ et $7$ cm (figure). Quelles affirmations sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            "Le mouvement est rectiligne et ralenti",
            r"$v_2 = 0{,}48\ \mathrm{m\cdot s^{-1}}$",
            r"$v_4 = 0{,}64\ \mathrm{m\cdot s^{-1}}$",
            r"$\Delta \vec v_3 = \vec v_4 - \vec v_2$ est dans le sens du mouvement",
            r"$\dfrac{\Delta v}{\Delta t}$ vaut $0{,}32\ \mathrm{m\cdot s^{-2}}$ en valeur",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Allure** : positions alignées, de plus en plus rapprochées : mouvement rectiligne ralenti : juste.
2. **Vitesses** : $v_2 = \dfrac{M_1M_3}{2\tau} = \dfrac{0{,}13 + 0{,}11}{0{,}50} = 0{,}48\ \mathrm{m\cdot s^{-1}}$ : juste ; $v_4 = \dfrac{0{,}09 + 0{,}07}{0{,}50} = 0{,}32\ \mathrm{m\cdot s^{-1}}$ ; $0{,}64$ s'obtient en divisant par $\tau$ : faux.
3. **Variation** : $\Delta v_3 = 0{,}32 - 0{,}48 = -0{,}16\ \mathrm{m\cdot s^{-1}}$ : $\Delta \vec v_3$ est opposé au mouvement : faux.
4. **Rapport** : $\Delta t = 2\tau = 0{,}50$ s ; $\dfrac{\Delta v}{\Delta t} = \dfrac{0{,}16}{0{,}50} = 0{,}32\ \mathrm{m\cdot s^{-2}}$ : juste (figure).

::: resultat
Justes : mouvement rectiligne ralenti, $v_2 = 0{,}48\ \mathrm{m\cdot s^{-1}}$, $\dfrac{\Delta v}{\Delta t} = 0{,}32\ \mathrm{m\cdot s^{-2}}$.
:::

::: attention Erreur fréquente
Prendre $\Delta t = \tau$ : $\Delta \vec v_3 = \vec v_4 - \vec v_2$ correspond à deux intervalles, soit $\Delta t = 2\tau$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : forces et variation de vitesse
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une goutte de pluie",
        "partie": _P[2],
        "enonce": r"Près du sol, une goutte de pluie tombe verticalement à vitesse constante. Que peut-on dire des forces qu'elle subit ?",
        "choix": [
            "Elle ne subit aucune force",
            "Son poids et la force exercée par l'air se compensent",
            "Son poids est plus grand que la force exercée par l'air",
            "La force exercée par l'air est plus grande que son poids",
        ],
        "bonne": 1,
        "explication": r"""1. **Mouvement** : rectiligne, à vitesse constante : $\Delta \vec v = \vec 0$.
2. **Relation** : $\sum \vec F \approx m\,\dfrac{\Delta \vec v}{\Delta t} = \vec 0$ : la somme des forces est nulle.
3. **Bilan** : la goutte subit son poids, vers le bas, et la force de l'air, vers le haut : elles ont la même valeur et se compensent (figure).

::: resultat
Le poids et la force exercée par l'air **se compensent**.
:::

::: attention Erreur fréquente
Penser qu'un objet qui tombe subit forcément une somme des forces vers le bas : à vitesse constante, la somme des forces est nulle.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Au sommet de la trajectoire",
        "partie": _P[1],
        "enonce": r"Une balle est lancée verticalement vers le haut. Au sommet, sa vitesse est nulle un bref instant : à cet instant, son vecteur variation de vitesse est nul et elle ne subit aucune force.",
        "reponse": False,
        "explication": r"""1. **Avant et après** : juste avant le sommet, $\vec v$ est vers le haut ; juste après, il est vers le bas.
2. **Variation** : $\Delta \vec v = \vec v_{\text{après}} - \vec v_{\text{avant}}$ est dirigé vers le bas : il n'est pas nul.
3. **Force** : la balle subit toujours son poids, vertical, vers le bas, qui a le sens de $\Delta \vec v$ (figure).

::: resultat
Faux : au sommet, $\Delta \vec v$ est vers le bas et la balle subit son **poids**.
:::

::: attention Erreur fréquente
Confondre vitesse nulle et somme des forces nulle : c'est $\Delta \vec v$, et non $\vec v$, qui renseigne sur les forces.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le départ d'un sprinter",
        "partie": _P[2],
        "enonce": r"Un sprinter de masse $m = 75$ kg passe de $0$ à $6{,}0\ \mathrm{m\cdot s^{-1}}$ en $1{,}5$ s, en ligne droite. Quelle est la valeur de la somme des forces qu'il subit, en N ?",
        "nature": "nombre",
        "reponses": ["300"],
        "acceptees": ["300", "300,0"],
        "refusees": ["4", "4,0", "450", "675"],
        "tolerance": 2,
        "unite": "N",
        "placeholder": "force",
        "explication": r"""1. **Variation de vitesse** : $\Delta v = 6{,}0 - 0 = 6{,}0\ \mathrm{m\cdot s^{-1}}$ pendant $\Delta t = 1{,}5$ s.
2. **Rapport** : $\dfrac{\Delta v}{\Delta t} = \dfrac{6{,}0}{1{,}5} = 4{,}0\ \mathrm{m\cdot s^{-2}}$.
3. **Somme des forces** : $\sum F \approx m\,\dfrac{\Delta v}{\Delta t} = 75 \times 4{,}0 = 300$ N, vers l'avant, dans le sens de $\Delta \vec v$ (figure).

::: resultat
$\sum F = 3{,}0 \times 10^{2}$ N, vers l'avant.
:::

::: attention Erreur fréquente
Oublier de diviser par la durée : $m\,\Delta v = 450$ n'est pas une force ; il faut $m\,\dfrac{\Delta v}{\Delta t}$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un skieur tiré par un téléski",
        "partie": _P[2],
        "enonce": r"On veut relier les forces subies par un skieur tiré par la perche d'un téléski à la variation de sa vitesse. Remettre dans l'ordre les étapes de la méthode.",
        "etapes": [
            "Définir le système (le skieur) et le référentiel terrestre",
            "Lister les forces : poids, réaction de la neige, traction de la perche, frottements",
            "Représenter chaque force par un vecteur et construire leur somme",
            r"Comparer la direction et le sens de cette somme à ceux de $\Delta \vec v$",
        ],
        "explication": r"""1. **Système** : on précise l'objet étudié et le référentiel, ici le sol.
2. **Inventaire** : une action à distance, le poids, puis les actions de contact : neige, perche, air et frottements.
3. **Somme** : chaque force est un vecteur appliqué au skieur ; on les additionne.
4. **Comparaison** : la somme des forces a la direction et le sens de $\Delta \vec v$ (figure).

::: resultat
Système et référentiel, inventaire des forces, représentation et somme, comparaison avec $\Delta \vec v$.
:::

::: attention Erreur fréquente
Oublier une action de contact, souvent les frottements : la somme des forces serait fausse et ne correspondrait plus à $\Delta \vec v$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une voiture dans un rond-point",
        "partie": _P[2],
        "enonce": r"Une voiture de masse $m = 1\,100$ kg parcourt un rond-point de $20$ m de rayon à la vitesse constante de $10\ \mathrm{m\cdot s^{-1}}$. Entre deux instants séparés de $\Delta t = 0{,}50$ s, son vecteur variation de vitesse a pour valeur $2{,}5\ \mathrm{m\cdot s^{-1}}$ (figure). Quelles affirmations sont justes ?",
        "figure": "b5_enonce",
        "choix": [
            "La somme des forces est nulle, puisque la valeur de la vitesse ne change pas",
            r"$\Delta \vec v$ est dirigé vers le centre du rond-point",
            r"La somme des forces vaut environ $5{,}5 \times 10^{3}$ N",
            "La somme des forces est dirigée dans le sens du mouvement",
            "Sur une route verglacée, sans aucune adhérence, la voiture ne pourrait pas tourner",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Variation** : la valeur de la vitesse est constante mais sa direction tourne : $\Delta \vec v \neq \vec 0$, donc la somme des forces n'est pas nulle : faux.
2. **Direction** : $\vec v$ et $\vec v\,'$ ont la même longueur ; $\Delta \vec v$, qui joint leurs extrémités, est dirigé vers le centre : juste (figure).
3. **Valeur** : $\sum F \approx m\,\dfrac{\Delta v}{\Delta t} = 1\,100 \times \dfrac{2{,}5}{0{,}50} = 5{,}5 \times 10^{3}$ N : juste ; elle a le sens de $\Delta \vec v$, vers le centre, pas celui du mouvement : faux.
4. **Origine** : c'est la route qui exerce sur les pneus cette force vers le centre ; sans adhérence, aucune force horizontale : $\Delta \vec v = \vec 0$, la voiture irait tout droit : juste.

::: resultat
Justes : $\Delta \vec v$ vers le centre, $\sum F \approx 5{,}5 \times 10^{3}$ N, impossible de tourner sans adhérence.
:::

::: attention Erreur fréquente
Penser que les forces se compensent dès que la valeur de la vitesse est constante : dans un virage, la direction change, il faut une force vers l'intérieur.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : masse, inertie et simulation
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une luge vide, puis chargée",
        "partie": _P[2],
        "enonce": r"On pousse une luge avec une force de $40$ N pendant $0{,}40$ s, en ligne droite, sur une neige où les frottements sont négligeables. Vide, de masse $8{,}0$ kg, elle gagne $2{,}0\ \mathrm{m\cdot s^{-1}}$. Chargée d'un enfant, sa masse totale vaut $32$ kg. Quelle vitesse gagne-t-elle avec la même poussée ?",
        "choix": [
            r"$8{,}0\ \mathrm{m\cdot s^{-1}}$",
            r"$0{,}50\ \mathrm{m\cdot s^{-1}}$",
            r"$2{,}0\ \mathrm{m\cdot s^{-1}}$",
            r"$0{,}125\ \mathrm{m\cdot s^{-1}}$",
        ],
        "bonne": 1,
        "explication": r"""1. **Relation** : $\Delta v = \dfrac{\sum F \times \Delta t}{m}$ : pour la même force et la même durée, $\Delta v$ est inversement proportionnelle à la masse.
2. **Calcul** : $\Delta v = \dfrac{40 \times 0{,}40}{32} = 0{,}50\ \mathrm{m\cdot s^{-1}}$.
3. **Comparaison** : la masse est multipliée par $4$, la variation de vitesse est divisée par $4$ : $\dfrac{2{,}0}{4} = 0{,}50\ \mathrm{m\cdot s^{-1}}$ (figure).

::: resultat
La luge chargée gagne $0{,}50\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Multiplier la variation de vitesse par $4$ comme la masse : plus la masse est grande, plus il est difficile de changer la vitesse.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le pas d'une simulation",
        "partie": _P[3],
        "enonce": r"Dans une simulation pas à pas d'un mouvement, plus le pas de temps $\Delta t$ est grand, plus la simulation est précise.",
        "reponse": False,
        "explication": r"""1. **Relation** : $\sum \vec F \approx m\,\dfrac{\Delta \vec v}{\Delta t}$ n'est qu'approchée ; elle devient d'autant plus exacte que $\Delta t$ est petit.
2. **Pas petit** : plus de calculs, mais la simulation suit mieux le mouvement réel.
3. **Exemple** : pour une chute de $30$ m, la simulation avec $\Delta t = 0{,}1$ s colle à la courbe exacte bien mieux qu'avec $\Delta t = 0{,}5$ s (figure).

::: resultat
Faux : c'est un pas de temps **petit** qui rend la simulation précise.
:::

::: attention Erreur fréquente
Croire qu'un grand pas, plus rapide à calculer, donne le même résultat : l'erreur grandit avec $\Delta t$.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un kayak qui accélère",
        "partie": _P[2],
        "enonce": r"Un kayak, kayakiste compris, de masse $m = 120$ kg, avance en ligne droite à $2{,}0\ \mathrm{m\cdot s^{-1}}$. Pendant $3{,}0$ s, la somme des forces qu'il subit vaut $60$ N, vers l'avant. Quelle est sa vitesse à la fin, en $\mathrm{m\cdot s^{-1}}$ ?",
        "nature": "nombre",
        "reponses": ["3,5"],
        "acceptees": ["3,5", "3,50"],
        "refusees": ["1,5", "0,5", "0,50", "182"],
        "tolerance": 0.02,
        "unite": "m/s",
        "placeholder": "vitesse",
        "explication": r"""1. **Relation** : $v(t + \Delta t) \approx v(t) + \dfrac{\sum F}{m}\,\Delta t$, la force étant dans le sens du mouvement.
2. **Variation** : $\Delta v = \dfrac{60}{120} \times 3{,}0 = 1{,}5\ \mathrm{m\cdot s^{-1}}$.
3. **Vitesse finale** : $v = 2{,}0 + 1{,}5 = 3{,}5\ \mathrm{m\cdot s^{-1}}$ (figure).

::: resultat
$v = 3{,}5\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Donner $1{,}5\ \mathrm{m\cdot s^{-1}}$ : c'est la variation de vitesse, qu'il faut ajouter à la vitesse de départ.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Lire un programme de simulation",
        "partie": _P[3],
        "enonce": r"""Le programme suivant simule le mouvement vertical d'une balle lancée vers le haut à $8{,}0\ \mathrm{m\cdot s^{-1}}$ depuis $1{,}5$ m de hauteur, sur un axe vertical orienté vers le haut.

```python
g, dt = 9.8, 0.05
v, z, t = 8.0, 1.5, 0.0
while z > 0:
    v = v - g * dt
    z = z + v * dt
    t = t + dt
print(round(t, 2))
```

Associer chaque ligne à son rôle.""",
        "gauche": [r"`v, z, t = 8.0, 1.5, 0.0`", r"`v = v - g * dt`", r"`z = z + v * dt`", r"`while z > 0:`"],
        "droite": [
            "Fixer la vitesse, la hauteur et l'instant de départ",
            "Faire varier la vitesse sous l'effet du poids pendant dt",
            "Faire varier la hauteur grâce à la vitesse pendant dt",
            "Répéter jusqu'à ce que la balle touche le sol",
        ],
        "explication": r"""1. **Départ** : `v, z, t = 8.0, 1.5, 0.0` fixe la vitesse initiale, positive car vers le haut, la hauteur et l'instant.
2. **Vitesse** : le poids, seule force, est vers le bas : $\Delta v = -g\,\Delta t$, d'où `v = v - g * dt`.
3. **Position** : pendant `dt`, la hauteur varie de $v\,\Delta t$, d'où `z = z + v * dt`.
4. **Arrêt** : la boucle tourne tant que `z > 0`, c'est-à-dire jusqu'à l'arrivée au sol ; le programme affiche alors la durée, environ $1{,}8$ s (figure).

::: resultat
Départ : conditions initiales ; `v = v - g * dt` : effet du poids ; `z = z + v * dt` : effet de la vitesse ; `while z > 0:` : jusqu'au sol.
:::

::: attention Erreur fréquente
Écrire `v = v + g * dt` : avec l'axe orienté vers le haut, le poids diminue la vitesse verticale, d'où le signe moins.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Simuler un palet freiné",
        "partie": _P[3],
        "enonce": r"""Un palet de $0{,}50$ kg, lancé à $3{,}0\ \mathrm{m\cdot s^{-1}}$, est freiné par une force de frottement constante de $2{,}0$ N. On simule son mouvement.

```python
m, f, dt = 0.50, 2.0, 0.1
v, t = 3.0, 0.0
while v > 0:
    v = v - f / m * dt
    t = t + dt
print(round(t, 2), round(v, 2))
```

Le programme affiche `0.8 -0.2`. Quelles affirmations sont justes ?""",
        "choix": [
            r"À chaque tour de boucle, la vitesse diminue de $0{,}40\ \mathrm{m\cdot s^{-1}}$",
            r"D'après la relation approchée, le palet s'arrête au bout de $0{,}75$ s",
            r"La valeur $-0{,}2$ affichée signifie que le palet repart en arrière",
            r"Avec `dt = 0.01`, la durée affichée serait plus proche de $0{,}75$ s",
            "La masse du palet n'intervient pas dans la simulation",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Pas** : à chaque tour, $\Delta v = -\dfrac{f}{m}\,\Delta t = -\dfrac{2{,}0}{0{,}50} \times 0{,}1 = -0{,}40\ \mathrm{m\cdot s^{-1}}$ : juste ; la masse intervient dans `f / m` : faux.
2. **Arrêt** : la vitesse diminue de $4{,}0\ \mathrm{m\cdot s^{-1}}$ par seconde ; elle s'annule au bout de $\dfrac{3{,}0}{4{,}0} = 0{,}75$ s : juste.
3. **Dernier pas** : la boucle s'arrête quand `v` devient négative ; $-0{,}2$ vient du dernier pas trop grand, le frottement ne fait pas repartir le palet : faux.
4. **Pas plus petit** : avec `dt = 0.01`, la boucle s'arrête à $0{,}75$ s, la valeur attendue : juste (figure).

::: resultat
Justes : $-0{,}40\ \mathrm{m\cdot s^{-1}}$ par tour, arrêt au bout de $0{,}75$ s, meilleure précision avec `dt = 0.01`.
:::

::: attention Erreur fréquente
Interpréter un résultat de simulation sans esprit critique : une vitesse négative à l'arrêt est un effet du pas de temps, pas un phénomène physique.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Vecteur vitesse et variation de vitesse",
        "intro": "Une trottinette, une trajectoire courbe, une voiture dans un virage, une bille qui ralentit.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Forces et variation de vitesse",
        "intro": "Une goutte de pluie, une balle au sommet, un sprinter, un skieur, un rond-point.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Masse, inertie et simulation",
        "intro": "Une luge, le pas d'une simulation, un kayak, deux programmes Python à lire.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
