# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lentilles minces et images » (physique-chimie Première, notion 495).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (vergences, relations de conjugaison et de grandissement
avec les signes, nature des images, constructions à l'échelle, accommodation, programmes Python EXÉCUTÉS). Parties =
sections I à V du cours (cours_497.txt) ; 5 parties → quiz _P[0:2], _P[2:4], _P[3:5].
Situations différentes du cours et des exercices : rayon passant par le foyer objet, verre de +2,0 δ, compte-fils,
quatre objets devant une lentille de 4,0 cm, lentille de 6,0 cm utilisée en loupe, lentille de 15 cm, lettre F
lumineuse, mesure graphique d'une lentille de 25 cm, maquette d'œil à lentille réglable, myopie, écran d'ordinateur
à 50 cm, programmes Python (lentille de 8,0 cm, accommodation) ; épreuve : le projecteur de théâtre à gobo.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_495", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 495,
    "titre": "Lentilles minces et images",
    "parties": [
        "La lentille mince convergente",
        "Construire une image",
        "Les relations de conjugaison et de grandissement",
        "Le modèle de l’œil",
        "Calculer des images avec Python",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : la lentille et la construction d'une image
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un rayon qui passe par le foyer objet",
        "partie": _P[0],
        "enonce": r"Un rayon lumineux passe par le foyer objet $F$ d'une lentille mince convergente, puis atteint la lentille. Comment ressort-il de la lentille ?",
        "choix": [
            r"Il ressort en passant par le foyer image $F'$",
            "Il ressort parallèlement à l'axe optique",
            "Il traverse la lentille sans être dévié",
            r"Il ressort en repassant par le centre optique $O$",
        ],
        "bonne": 1,
        "explication": r"""1. **Les trois rayons particuliers** : par $O$, pas de déviation ; parallèle à l'axe, sortie par $F'$ ; par $F$, sortie parallèle à l'axe.
2. **Ici** : le rayon incident passe par le foyer **objet** $F$, situé avant la lentille : il ressort parallèlement à l'axe optique (figure).
3. **Retour inverse** : c'est le trajet du rayon « parallèle à l'axe → par $F'$ » parcouru dans l'autre sens, de l'autre côté de la lentille.

::: resultat
Il ressort parallèlement à l'axe optique.
:::

::: attention Erreur fréquente
Confondre les deux foyers : le rayon qui ressort par $F'$ est celui qui arrive **parallèlement** à l'axe, pas celui qui passe par $F$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vergence et distance focale",
        "partie": _P[0],
        "enonce": r"Un verre de lunettes de vergence $C = +2{,}0\ \delta$ a une distance focale de $2{,}0$ cm.",
        "reponse": False,
        "explication": r"""1. **Relation** : $C = \dfrac{1}{f'}$, avec $f'$ en **mètres** et $C$ en dioptries ($\delta$) ; donc $f' = \dfrac{1}{C}$.
2. **Calcul** : $f' = \dfrac{1}{2{,}0} = 0{,}50$ m, soit $50$ cm (figure).
3. **Signe** : $C > 0$ : le verre est convergent, comme une loupe, mais bien moins puissant.

::: resultat
Faux : $f' = 0{,}50$ m $= 50$ cm, et non $2{,}0$ cm.
:::

::: attention Erreur fréquente
Croire que la vergence et la distance focale ont la même valeur : elles sont **inverses** l'une de l'autre, la distance focale étant en mètres.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La vergence d'un compte-fils",
        "partie": _P[0],
        "enonce": r"Un imprimeur contrôle ses impressions avec un compte-fils, une petite loupe très puissante de distance focale $f' = 2{,}5$ cm. Quelle est la vergence de cette lentille, en dioptries ?",
        "nature": "nombre",
        "reponses": ["40"],
        "acceptees": ["40", "40,0"],
        "refusees": ["0,4", "0,40", "2,5", "0,025"],
        "tolerance": 0.5,
        "unite": "δ",
        "placeholder": "vergence",
        "explication": r"""1. **Unité** : la distance focale doit être en mètres : $f' = 2{,}5$ cm $= 0{,}025$ m.
2. **Calcul** : $C = \dfrac{1}{f'} = \dfrac{1}{0{,}025} = 40\ \delta$ (figure).
3. **Interprétation** : plus la distance focale est courte, plus la vergence est grande et plus la lentille fait converger fortement la lumière.

::: resultat
$C = 40\ \delta$.
:::

::: attention Erreur fréquente
Garder $f'$ en centimètres : $\dfrac{1}{2{,}5} = 0{,}40$ n'est pas une vergence en dioptries ; il faut convertir en mètres.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre objets devant la même lentille",
        "partie": _P[1],
        "enonce": r"Une lentille convergente a une distance focale $f' = 4{,}0$ cm. On place successivement un petit objet $AB$ en quatre positions $A_1$ à $A_4$ (figure, à l'échelle). Associer chaque position de l'objet à l'image obtenue.",
        "figure": "a4_enonce",
        "gauche": [r"Objet en $A_1$, à $12$ cm de la lentille", r"Objet en $A_2$, à $8{,}0$ cm de la lentille",
                   r"Objet en $A_3$, à $6{,}0$ cm de la lentille", r"Objet en $A_4$, à $2{,}0$ cm de la lentille"],
        "droite": ["Image réelle, renversée, plus petite que l'objet", "Image réelle, renversée, de même taille que l'objet",
                   "Image réelle, renversée, plus grande que l'objet", "Image virtuelle, droite, plus grande que l'objet"],
        "explication": r"""1. **Repères** : $F$ est à $4{,}0$ cm avant la lentille, et le point situé à $2 f' = 8{,}0$ cm donne une image symétrique de même taille.
2. **Objets avant $F$** : $A_1$, $A_2$ et $A_3$ donnent des images réelles et renversées ; par la conjugaison, $\overline{OA'} = 6{,}0$ cm, $8{,}0$ cm et $12$ cm, d'où $\gamma = -0{,}50$, $-1{,}0$ et $-2{,}0$.
3. **Objet entre $F$ et $O$** : pour $A_4$, $\dfrac{1}{\overline{OA'}} = \dfrac{1}{4{,}0} - \dfrac{1}{2{,}0} = -\dfrac{1}{4{,}0}$ : $\overline{OA'} = -4{,}0$ cm, $\gamma = +2{,}0$ : image virtuelle, droite et agrandie (figure).

::: resultat
$A_1$ : réelle réduite ; $A_2$ : réelle de même taille ; $A_3$ : réelle agrandie ; $A_4$ : virtuelle droite agrandie.
:::

::: attention Erreur fréquente
Croire qu'un objet plus proche de la lentille donne toujours une image plus petite : entre $2 f'$ et $F$, l'image réelle grandit quand l'objet se rapproche du foyer.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une lentille utilisée en loupe",
        "partie": _P[1],
        "enonce": r"Un objet $AB$ de $1{,}5$ cm de haut est placé à $3{,}6$ cm d'une lentille convergente de distance focale $f' = 6{,}0$ cm (figure, à l'échelle). Quelles affirmations sur son image $A'B'$ sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            "L'image est virtuelle",
            "L'image est droite et plus grande que l'objet",
            "On peut recueillir l'image sur un écran placé après la lentille",
            "L'image se trouve du même côté de la lentille que l'objet",
            "Les rayons qui sortent de la lentille se croisent réellement en $B'$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Position de l'objet** : $3{,}6$ cm $< 6{,}0$ cm : l'objet est entre $F$ et $O$ ; les rayons issus de $B$ ressortent en divergeant.
2. **Construction** : seuls leurs prolongements, tracés en pointillés, se croisent en $B'$, du côté de l'objet : l'image est virtuelle, on ne peut pas la recueillir sur un écran (figure).
3. **Calcul** : $\dfrac{1}{\overline{OA'}} = \dfrac{1}{6{,}0} - \dfrac{1}{3{,}6}$, d'où $\overline{OA'} = -9{,}0$ cm et $\gamma = \dfrac{-9{,}0}{-3{,}6} = 2{,}5$ : image droite, agrandie, de $3{,}75$ cm.

::: resultat
Justes : image virtuelle, droite et agrandie, du même côté que l'objet.
:::

::: attention Erreur fréquente
Chercher l'image après la lentille comme pour un objet éloigné : quand l'objet est entre $F$ et $O$, il n'existe aucune image réelle ; c'est la situation de la loupe.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : conjugaison, grandissement, œil
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Où se forme l'image ?",
        "partie": _P[2],
        "enonce": r"Un objet est placé à $60$ cm devant une lentille convergente de distance focale $f' = 15$ cm. Quelle est la position $\overline{OA'}$ de son image ?",
        "choix": [r"$\overline{OA'} = 12$ cm", r"$\overline{OA'} = 20$ cm", r"$\overline{OA'} = -20$ cm", r"$\overline{OA'} = 45$ cm"],
        "bonne": 1,
        "explication": r"""1. **Données algébriques** : $\overline{OA} = -60$ cm (objet avant la lentille) et $f' = 15$ cm.
2. **Conjugaison** : $\dfrac{1}{\overline{OA'}} = \dfrac{1}{f'} + \dfrac{1}{\overline{OA}} = \dfrac{1}{15} - \dfrac{1}{60} = \dfrac{3}{60}$.
3. **Inverse** : $\overline{OA'} = \dfrac{60}{3} = 20$ cm : image réelle, $20$ cm après la lentille, ce que confirme la construction (figure).

::: resultat
$\overline{OA'} = 20$ cm.
:::

::: attention Erreur fréquente
Prendre $\overline{OA} = +60$ cm : on écrirait $\dfrac{1}{15} + \dfrac{1}{60}$ et on trouverait $12$ cm ; un objet réel a toujours $\overline{OA} < 0$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire un grandissement négatif",
        "partie": _P[2],
        "enonce": r"Un grandissement $\gamma = -0{,}5$ correspond à une image droite, deux fois plus petite que l'objet.",
        "reponse": False,
        "explication": r"""1. **Signe** : $\gamma < 0$ : $\overline{A'B'}$ et $\overline{AB}$ sont de signes contraires : l'image est **renversée**.
2. **Valeur absolue** : $|\gamma| = 0{,}5 < 1$ : l'image est deux fois plus petite que l'objet (figure).
3. **Bilan** : la taille est juste, mais pas le sens.

::: resultat
Faux : l'image est renversée (et deux fois plus petite).
:::

::: attention Erreur fréquente
Ne lire que la valeur numérique de $\gamma$ : son signe indique le sens de l'image, sa valeur absolue sa taille relative.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La hauteur de l'image d'une lettre lumineuse",
        "partie": _P[2],
        "enonce": r"Un objet lumineux en forme de lettre F, haut de $3{,}0$ cm, est placé à $36$ cm devant une lentille convergente de distance focale $f' = 12$ cm. On recueille son image nette sur un écran. Quelle est la hauteur de cette image, en centimètres ?",
        "nature": "nombre",
        "reponses": ["1,5"],
        "acceptees": ["1,5", "1,50"],
        "refusees": ["6,0", "6", "0,75", "0,5"],
        "tolerance": 0.05,
        "unite": "cm",
        "placeholder": "hauteur",
        "explication": r"""1. **Position de l'image** : $\dfrac{1}{\overline{OA'}} = \dfrac{1}{12} - \dfrac{1}{36} = \dfrac{2}{36}$, donc $\overline{OA'} = 18$ cm.
2. **Grandissement** : $\gamma = \dfrac{\overline{OA'}}{\overline{OA}} = \dfrac{18}{-36} = -0{,}50$.
3. **Taille** : $\overline{A'B'} = \gamma \times \overline{AB} = -0{,}50 \times 3{,}0 = -1{,}5$ cm : l'image est renversée et mesure $1{,}5$ cm (figure).

::: resultat
L'image mesure $1{,}5$ cm de haut (elle est renversée).
:::

::: attention Erreur fréquente
Inverser le rapport : $\dfrac{\overline{OA}}{\overline{OA'}} = -2$ donnerait $6{,}0$ cm ; le grandissement est $\dfrac{\overline{OA'}}{\overline{OA}}$, image sur objet.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Mesurer une distance focale par un graphique",
        "partie": _P[2],
        "enonce": r"Pour mesurer la distance focale d'une lentille au laboratoire, on exploite la relation de conjugaison par un graphique. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Mesurer plusieurs couples $(\overline{OA}\ ;\ \overline{OA'})$ en cherchant chaque fois l'image nette sur l'écran",
            r"Calculer, en $\mathrm{m^{-1}}$, les inverses $\dfrac{1}{\overline{OA}}$ et $\dfrac{1}{\overline{OA'}}$",
            r"Tracer $\dfrac{1}{\overline{OA'}}$ en fonction de $\dfrac{1}{\overline{OA}}$ et modéliser par une droite de coefficient directeur $1$",
            r"Lire l'ordonnée à l'origine, égale à $\dfrac{1}{f'}$, puis en déduire $f'$",
        ],
        "explication": r"""1. **Mesures** : chaque position de l'objet donne une position d'image nette.
2. **Inverses** : la relation $\dfrac{1}{\overline{OA'}} = \dfrac{1}{\overline{OA}} + \dfrac{1}{f'}$ est celle d'une droite si l'on travaille avec les inverses.
3. **Droite** : $y = x + \dfrac{1}{f'}$ : coefficient directeur $1$, ordonnée à l'origine $\dfrac{1}{f'}$.
4. **Lecture** : par exemple, une ordonnée à l'origine de $4{,}0\ \mathrm{m^{-1}}$ donne $f' = \dfrac{1}{4{,}0} = 0{,}25$ m (figure).

::: resultat
Mesurer les couples, calculer les inverses, tracer et modéliser, lire l'ordonnée à l'origine.
:::

::: attention Erreur fréquente
Prendre l'ordonnée à l'origine pour $f'$ elle-même : elle vaut $\dfrac{1}{f'}$ ; il faut encore prendre l'inverse.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une maquette d'œil à lentille réglable",
        "partie": _P[3],
        "enonce": r"Une maquette d'œil comporte une lentille convergente dont on peut changer la vergence (en la remplissant plus ou moins d'eau) et un écran fixe, placé à $16$ cm de la lentille (figure). On regarde d'abord un objet très éloigné, puis un objet placé à $48$ cm. Quelles affirmations sont justes ?",
        "figure": "b5_enonce",
        "choix": [
            r"Pour l'objet très éloigné, la vergence de la lentille doit valoir $6{,}25\ \delta$",
            r"Pour l'objet à $48$ cm, la distance focale doit passer de $16$ cm à $12$ cm",
            r"Pour l'objet à $48$ cm, on pourrait aussi éloigner l'écran, comme le fait l'œil",
            "Pour voir net de près, il faut diminuer la vergence de la lentille",
            "L'image formée sur l'écran est renversée",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Objet éloigné** : les rayons arrivent parallèles ; l'image se forme en $F'$, qui doit être sur l'écran : $f' = 16$ cm et $C = \dfrac{1}{0{,}16} = 6{,}25\ \delta$ : juste.
2. **Objet à $48$ cm** : $\dfrac{1}{f'} = \dfrac{1}{\overline{OA'}} - \dfrac{1}{\overline{OA}} = \dfrac{1}{16} + \dfrac{1}{48} = \dfrac{4}{48}$ : $f' = 12$ cm ($C \approx 8{,}3\ \delta$) : la vergence **augmente** : juste, et « diminuer » est faux.
3. **Écran fixe** : comme la rétine, l'écran ne bouge pas ; c'est la lentille qui change, comme le cristallin qui accommode : faux.
4. **Sens de l'image** : objet avant $F$ : image réelle et renversée ($\gamma = \dfrac{16}{-48} \approx -0{,}33$) : juste (figure).

::: resultat
Justes : $6{,}25\ \delta$ de loin, $f'$ de $16$ cm à $12$ cm, image renversée.
:::

::: attention Erreur fréquente
Penser que l'œil fait sa mise au point en déplaçant la rétine ou le cristallin : la distance est fixe, c'est la distance focale qui diminue pour voir de près.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : l'œil et les programmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'œil myope",
        "partie": _P[3],
        "enonce": r"Un œil myope est trop convergent. Où se forme l'image d'un objet très éloigné quand cet œil n'accommode pas ?",
        "choix": [
            "Avant la rétine, dans l'œil",
            "Exactement sur la rétine",
            "Derrière la rétine",
            "Sur le cristallin lui-même",
        ],
        "bonne": 0,
        "explication": r"""1. **Œil normal** : au repos, le foyer image du cristallin est sur la rétine : l'image d'un objet lointain y est nette.
2. **Œil myope** : trop convergent, il a une distance focale trop courte : les rayons parallèles convergent **avant** la rétine, puis divergent ; sur la rétine, on obtient une tache floue (figure).
3. **Correction** : un verre **divergent** réduit la convergence totale et ramène l'image sur la rétine.

::: resultat
L'image se forme avant la rétine.
:::

::: attention Erreur fréquente
Confondre avec l'hypermétropie : l'œil hypermétrope, pas assez convergent, forme l'image derrière la rétine et se corrige avec des verres convergents.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comment l'œil voit de près",
        "partie": _P[3],
        "enonce": r"Pour voir net un objet proche, l'œil rapproche son cristallin de la rétine.",
        "reponse": False,
        "explication": r"""1. **Modèle** : dans l'œil, la distance entre le cristallin et la rétine est **fixe** (environ $17$ mm).
2. **Accommodation** : pour un objet proche, le cristallin se bombe ; sa distance focale diminue et l'image revient sur la rétine (figure).
3. **Comparaison** : c'est l'appareil photographique qui déplace son objectif pour faire la mise au point, pas l'œil.

::: resultat
Faux : le cristallin ne se déplace pas, il se bombe et sa distance focale diminue.
:::

::: attention Erreur fréquente
Transposer à l'œil le réglage d'un appareil photographique : l'œil change la distance focale, l'appareil change la distance objectif-capteur.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire l'écran d'un ordinateur",
        "partie": _P[3],
        "enonce": r"On modélise l'œil par un cristallin et une rétine situés à $17$ mm l'un de l'autre. Un élève lit l'écran de son ordinateur, à $50$ cm de ses yeux. Quelle est alors la distance focale de son cristallin, en millimètres ?",
        "nature": "nombre",
        "reponses": ["16,4"],
        "acceptees": ["16,4", "16,44"],
        "refusees": ["17,6", "17", "0,016", "0,0164"],
        "tolerance": 0.05,
        "unite": "mm",
        "placeholder": "distance focale",
        "explication": r"""1. **Données algébriques** : l'image est sur la rétine : $\overline{OA'} = 17$ mm ; l'objet est devant l'œil : $\overline{OA} = -500$ mm.
2. **Conjugaison** : $\dfrac{1}{f'} = \dfrac{1}{\overline{OA'}} - \dfrac{1}{\overline{OA}} = \dfrac{1}{17} + \dfrac{1}{500}$.
3. **Calcul** : $f' = \dfrac{1}{0{,}05882 + 0{,}00200} \approx 16{,}4$ mm : un peu moins que $17$ mm, le cristallin s'est légèrement bombé (figure).

::: resultat
$f' \approx 16{,}4$ mm.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{17} - \dfrac{1}{500}$ en oubliant que $\overline{OA}$ est négatif : on trouverait $17{,}6$ mm, plus que la distance de repos, ce qui est impossible pour un objet proche.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre images calculées en Python",
        "partie": _P[4],
        "enonce": r"""Ce programme calcule, pour une lentille de distance focale $f' = 8{,}0$ cm, la position de l'image et le grandissement pour quatre positions de l'objet (distances en mètres).

```python
f = 0.08
objets = [-0.4, -0.16, -0.1, -0.05]
for OA in objets:
    OAp = 1 / (1/f + 1/OA)
    g = round(OAp / OA, 2)
    print(OA, round(OAp, 3), g)
```

Il affiche `-0.4 0.1 -0.25`, `-0.16 0.16 -1.0`, `-0.1 0.4 -4.0` et `-0.05 -0.133 2.67`. Associer chaque ligne affichée à l'image correspondante.""",
        "gauche": [r"`-0.4 0.1 -0.25`", r"`-0.16 0.16 -1.0`", r"`-0.1 0.4 -4.0`", r"`-0.05 -0.133 2.67`"],
        "droite": ["Image réelle, renversée, réduite", "Image réelle, renversée, de même taille",
                   "Image réelle, renversée, agrandie", "Image virtuelle, droite, agrandie"],
        "explication": r"""1. **Lecture** : chaque ligne affiche $\overline{OA}$, $\overline{OA'}$ puis $\gamma$, en mètres.
2. **Signe de `OAp`** : positif pour les trois premières lignes (image réelle, après la lentille), négatif pour la dernière (image virtuelle).
3. **Grandissement** : $-0{,}25$ (renversée, réduite), $-1{,}0$ (renversée, même taille, objet à $2 f'$), $-4{,}0$ (renversée, agrandie), $2{,}67$ (droite, agrandie : la loupe, objet entre $F$ et $O$) (figure).

::: resultat
$-0{,}4$ : réduite ; $-0{,}16$ : même taille ; $-0{,}1$ : agrandie ; $-0{,}05$ : virtuelle, droite, agrandie.
:::

::: attention Erreur fréquente
Juger la nature de l'image d'après le signe de `OA` : il est toujours négatif pour un objet réel ; c'est le signe de `OAp` qui distingue image réelle et image virtuelle.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'accommodation en Python",
        "partie": _P[4],
        "enonce": r"""Ce programme modélise l'œil : `D` est la distance cristallin-rétine et `d` la distance de l'objet regardé, en mètres ; il affiche la vergence du cristallin (en dioptries) et sa distance focale (en millimètres).

```python
D = 0.017
for d in [20, 2.0, 0.40]:
    C = 1/D + 1/d
    f = round(1000 / C, 2)
    print(d, round(C, 1), f)
```

Il affiche `20 58.9 16.99`, `2.0 59.3 16.86` et `0.4 61.3 16.31`. Quelles affirmations sont justes ?""",
        "choix": [
            r"`1/D + 1/d` est la relation de conjugaison écrite avec $\overline{OA'} = D$ et $\overline{OA} = -d$",
            "La vergence du cristallin augmente quand l'objet se rapproche",
            "Le cristallin garde la même distance focale ; c'est la rétine qui recule",
            r"Pour un objet à $0{,}40$ m, la distance focale du cristallin vaut environ $16{,}3$ mm",
            r"L'œil accommode davantage pour regarder à $20$ m que pour regarder à $2{,}0$ m",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Relation** : $\dfrac{1}{f'} = \dfrac{1}{\overline{OA'}} - \dfrac{1}{\overline{OA}} = \dfrac{1}{D} + \dfrac{1}{d}$ : c'est bien la conjugaison, avec $\overline{OA} = -d$ : juste.
2. **Évolution** : $C$ passe de $58{,}9$ à $61{,}3\ \delta$ quand l'objet se rapproche : juste ; $f'$ diminue jusqu'à $16{,}31$ mm, environ $16{,}3$ mm : juste (figure).
3. **Modèle** : `D` reste fixe dans le programme ; c'est le cristallin qui change, pas la rétine : faux.
4. **Loin** : à $20$ m, $C = 58{,}9\ \delta$, presque la valeur de repos ($58{,}8\ \delta$) : l'œil accommode moins qu'à $2{,}0$ m : faux.

::: resultat
Justes : la relation de conjugaison, la vergence qui augmente, $f' \approx 16{,}3$ mm à $0{,}40$ m.
:::

::: attention Erreur fréquente
Croire que la vergence diminue quand l'objet se rapproche : pour former l'image toujours sur la rétine, le cristallin doit converger **plus**.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La lentille et la construction des images",
        "intro": "Un rayon qui passe par le foyer objet, un verre de lunettes, un compte-fils, quatre objets devant une lentille, une loupe.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Conjugaison, grandissement et œil",
        "intro": "La position et la taille d'une image, une mesure graphique de distance focale, une maquette d'œil à lentille réglable.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "L'œil et les programmes",
        "intro": "L'œil myope, l'accommodation devant un écran d'ordinateur, des images et des vergences calculées en Python.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
