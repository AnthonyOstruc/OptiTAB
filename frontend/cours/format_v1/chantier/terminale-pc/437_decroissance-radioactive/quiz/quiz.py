# -*- coding: utf-8 -*-
"""Quiz du chapitre « Décroissance radioactive » (physique-chimie Terminale, notion 437).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (diagramme (N,Z), courbes de décroissance, datation, distance). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_438.txt) ; autres noyaux et données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 437,
    "titre": "Décroissance radioactive",
    "parties": [
        "Stabilité et instabilité des noyaux",
        "Équations des réactions nucléaires",
        "Loi de décroissance radioactive",
        "Datation",
        "Applications médicales et radioprotection",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : stabilité, équations
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Vallée de stabilité",
        "partie": "Stabilité et instabilité des noyaux",
        "enonce": r"Dans le diagramme $(N, Z)$ ci-dessous, le noyau X (strontium 94) est situé sous la vallée de stabilité : il a trop de neutrons. Il est en général émetteur :",
        "figure": "a1_enonce",
        "choix": [r"$\beta^-$", r"$\beta^+$", r"$\alpha$", r"$\gamma$ seulement"],
        "bonne": 0,
        "explication": r"""Avec trop de neutrons, le noyau se rapproche de la vallée en transformant un neutron en proton : c'est la désintégration $\beta^-$ ($N - 1$, $Z + 1$).

::: resultat
Émetteur $\beta^-$.
:::

::: attention Erreur fréquente
Choisir $\beta^+$ : elle concerne les noyaux qui ont trop de **protons**, au-dessus de la vallée.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Désintégration spontanée",
        "partie": "Stabilité et instabilité des noyaux",
        "enonce": r"Chauffer un échantillon radioactif accélère la désintégration de ses noyaux.",
        "reponse": False,
        "explication": r"""La désintégration est spontanée : elle ne dépend ni de la température, ni de la pression, ni de l'espèce chimique qui contient le noyau. Ce n'est pas une transformation chimique.

::: resultat
Faux.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Loi de conservation",
        "partie": "Équations des réactions nucléaires",
        "enonce": r"Le thorium 232 ($^{232}_{90}\mathrm{Th}$) est émetteur $\alpha$. Quel est le nombre de nucléons $A$ du noyau fils ?",
        "nature": "nombre",
        "reponses": ["228"],
        "placeholder": "un nombre",
        "tolerance": 0.01,
        "acceptees": ["228", "232-4"],
        "refusees": ["230", "232", "88", "236"],
        "explication": r"""$$^{232}_{90}\mathrm{Th} \longrightarrow {}^{A}_{Z}\mathrm{Y} + {}^{4}_{2}\mathrm{He}$$

Conservation : $232 = A + 4$ et $90 = Z + 2$.

::: resultat
$A = 228$ et $Z = 88$ : le noyau fils est le radium 228.
:::

::: attention Erreur fréquente
Retrancher $2$ à $A$ : c'est $Z$ qui diminue de $2$, $A$ diminue de $4$.
:::""",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Reconnaître le type de radioactivité",
        "partie": "Équations des réactions nucléaires",
        "enonce": r"Associer chaque équation au type de radioactivité.",
        "gauche": [
            r"$^{3}_{1}\mathrm{H} \to {}^{3}_{2}\mathrm{He} + {}^{0}_{-1}\mathrm{e}$",
            r"$^{11}_{6}\mathrm{C} \to {}^{11}_{5}\mathrm{B} + {}^{0}_{1}\mathrm{e}$",
            r"$^{241}_{95}\mathrm{Am} \to {}^{237}_{93}\mathrm{Np} + {}^{4}_{2}\mathrm{He}$",
            r"$^{137}_{56}\mathrm{Ba}^\ast \to {}^{137}_{56}\mathrm{Ba} + \gamma$",
        ],
        "droite": [r"$\beta^-$", r"$\beta^+$", r"$\alpha$", r"$\gamma$"],
        "explication": r"""On compare le père et le fils :
- $A$ constant, $Z + 1$ : $\beta^-$ (tritium) ;
- $A$ constant, $Z - 1$ : $\beta^+$ (carbone 11) ;
- $A - 4$, $Z - 2$ : $\alpha$ (américium 241) ;
- ni $A$ ni $Z$ ne changent : $\gamma$ (baryum excité).

::: resultat
$\beta^-$ ; $\beta^+$ ; $\alpha$ ; $\gamma$.
:::

::: attention Erreur fréquente
Confondre $^{0}_{-1}\mathrm{e}$ (électron, $\beta^-$) et $^{0}_{1}\mathrm{e}$ (positon, $\beta^+$).
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Désintégrations et familles",
        "partie": "Équations des réactions nucléaires",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"L'équation $^{90}_{38}\mathrm{Sr} \to {}^{90}_{39}\mathrm{Y} + {}^{0}_{-1}\mathrm{e}$ respecte les lois de conservation.",
            r"Lors d'une désintégration $\beta^-$, un proton du noyau se transforme en neutron.",
            r"L'électron émis lors d'une désintégration $\beta^-$ vient du cortège électronique de l'atome.",
            r"Une émission $\gamma$ ne modifie ni $A$ ni $Z$.",
            r"Le thorium 232 aboutit au plomb 208 ($Z = 82$) après $6$ désintégrations $\alpha$ et $4$ désintégrations $\beta^-$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""- $90 = 90 + 0$ et $38 = 39 - 1$.
- Faux : c'est un **neutron** qui devient un proton ($Z$ augmente).
- Faux : il est créé dans le noyau.
- Le noyau excité perd de l'énergie sans changer de composition.
- $A$ : $232 - 6 \times 4 = 208$ ; $Z$ : $90 - 6 \times 2 + 4 = 82$.

::: resultat
Vraies : l'équation du strontium 90, l'émission $\gamma$, et la famille du thorium.
:::""",
    },

    # ================================================================ quiz 2 : loi de décroissance
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nombre de demi-vies",
        "partie": "Loi de décroissance radioactive",
        "enonce": r"Un échantillon de sodium 24 ($t_{1/2} = 15\ \mathrm{h}$) a une activité de $800\ \mathrm{kBq}$. Au bout de $45\ \mathrm{h}$, son activité vaut :",
        "choix": [r"$100\ \mathrm{kBq}$", r"$267\ \mathrm{kBq}$", r"$200\ \mathrm{kBq}$", r"$0\ \mathrm{kBq}$"],
        "bonne": 0,
        "explication": r"""$45\ \mathrm{h} = 3 \times 15\ \mathrm{h}$ : trois demi-vies. L'activité est divisée par $2^3 = 8$.

::: resultat
$\dfrac{800}{8} = 100\ \mathrm{kBq}$.
:::

::: attention Erreur fréquente
Diviser par $3$ ($267$) : à chaque demi-vie, on divise par $2$, on ne retranche pas une part fixe.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Activité",
        "partie": "Loi de décroissance radioactive",
        "enonce": r"L'activité d'un échantillon est proportionnelle au nombre de noyaux radioactifs qu'il contient.",
        "reponse": True,
        "explication": r"""$A = \lambda\,N$ : à constante radioactive donnée, deux fois plus de noyaux donnent deux fois plus de désintégrations par seconde.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire un temps de demi-vie",
        "partie": "Loi de décroissance radioactive",
        "enonce": r"La figure donne l'activité d'une dose de gallium 68, utilisé en imagerie médicale. Lire son temps de demi-vie, en minutes.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["68"],
        "placeholder": "un nombre",
        "tolerance": 3,
        "acceptees": ["68", "70"],
        "refusees": ["140", "100", "34", "200"],
        "explication": r"""$A_0 = 140\ \mathrm{MBq}$ ; on cherche la date où $A = \dfrac{140}{2} = 70\ \mathrm{MBq}$.

::: resultat
$t_{1/2} \approx 68\ \mathrm{min}$.
:::

::: attention Erreur fréquente
Lire la date où l'activité vaut $70$ % de $A_0$, ou la moitié de la durée du graphique.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Exploiter le tracé de ln A",
        "partie": "Loi de décroissance radioactive",
        "enonce": r"On a mesuré l'activité $A$ d'une source à plusieurs dates. Remettre dans l'ordre la détermination de $\lambda$ et de $t_{1/2}$.",
        "etapes": [
            r"Calculer $\ln A$ pour chaque mesure",
            r"Tracer $\ln A$ en fonction de $t$",
            r"Vérifier que les points sont alignés (décroissance exponentielle)",
            r"Mesurer le coefficient directeur $a$ de la droite",
            r"En déduire $\lambda = -a$, puis $t_{1/2} = \dfrac{\ln 2}{\lambda}$",
        ],
        "explication": r"""$\ln A = \ln A_0 - \lambda\,t$ : si la décroissance est exponentielle, les points sont alignés sur une droite de coefficient directeur $-\lambda$.

::: resultat
Calcul, tracé, alignement, coefficient directeur, $\lambda$ puis $t_{1/2}$.
:::

::: attention Erreur fréquente
Prendre $\lambda = a$ : le coefficient directeur est négatif, $\lambda$ est positive.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Constante radioactive et activité",
        "partie": "Loi de décroissance radioactive",
        "enonce": r"Un échantillon contient $N_0 = 3{,}0 \times 10^{15}$ noyaux de sodium 24 ($t_{1/2} = 15\ \mathrm{h}$). Cocher les affirmations **vraies**.",
        "choix": [
            r"$\lambda \approx 1{,}28 \times 10^{-5}\ \mathrm{s^{-1}}$.",
            r"L'activité initiale vaut environ $3{,}9 \times 10^{10}\ \mathrm{Bq}$.",
            r"Au bout de $30\ \mathrm{h}$, il reste $1{,}5 \times 10^{15}$ noyaux.",
            r"Au bout de $10\ \mathrm{h}$, l'activité vaut environ $0{,}63\,A_0$.",
            r"$\lambda \approx 0{,}046\ \mathrm{h^{-1}}$ donne directement l'activité en becquerels.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $\lambda = \dfrac{\ln 2}{15 \times 3\,600} \approx 1{,}28 \times 10^{-5}\ \mathrm{s^{-1}}$.
- $A_0 = \lambda N_0 \approx 1{,}28 \times 10^{-5} \times 3{,}0 \times 10^{15} \approx 3{,}9 \times 10^{10}\ \mathrm{Bq}$.
- Faux : $30\ \mathrm{h}$ = deux demi-vies, il reste $\frac{N_0}{4} = 7{,}5 \times 10^{14}$ noyaux.
- $2^{-10/15} \approx 0{,}63$.
- Faux : pour des becquerels (désintégrations par **seconde**), $\lambda$ doit être en $\mathrm{s^{-1}}$.

::: resultat
Vraies : $\lambda$ en $\mathrm{s^{-1}}$, l'activité initiale, et $0{,}63\,A_0$ à $10\ \mathrm{h}$.
:::""",
    },

    # ================================================================ quiz 3 : datation, protection
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Choisir un noyau pour dater",
        "partie": "Datation",
        "enonce": r"Pour dater un objet d'environ $3\,000$ ans, on choisit un noyau radioactif dont la demi-vie est :",
        "choix": [r"de l'ordre de quelques milliers d'années", r"de quelques secondes", r"de plusieurs milliards d'années", r"quelconque"],
        "bonne": 0,
        "explication": r"""La demi-vie doit être du même ordre que l'âge cherché : trop courte, il ne resterait plus rien à mesurer ; trop longue, l'activité n'aurait presque pas changé.

::: resultat
Quelques milliers d'années, comme le carbone 14 ($5\,700$ ans).
:::

::: attention Erreur fréquente
Choisir une demi-vie très longue « pour être sûr » : la variation serait trop faible pour être mesurée.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Contamination",
        "partie": "Applications médicales et radioprotection",
        "enonce": r"Un émetteur $\alpha$, arrêté par une simple feuille de papier, est sans danger s'il est ingéré.",
        "reponse": False,
        "explication": r"""À l'extérieur, la peau arrête les particules $\alpha$. Mais un émetteur $\alpha$ inhalé ou ingéré irradie directement les cellules voisines, sans aucun écran : la contamination est très dangereuse.

::: resultat
Faux.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Dater au carbone 14",
        "partie": "Datation",
        "enonce": r"Un morceau de bois ancien a une activité de $0{,}16\ \mathrm{Bq}$ par gramme de carbone ; un bois vivant, $0{,}23\ \mathrm{Bq}$. Calculer son âge, en années ($t_{1/2} = 5\,700$ ans).",
        "nature": "nombre",
        "reponses": ["2984"],
        "placeholder": "un nombre",
        "tolerance": 30,
        "acceptees": ["2984", "3000", "2980"],
        "refusees": ["8223", "1430", "5700", "2068"],
        "explication": r"""$$t = \frac{t_{1/2}}{\ln 2}\,\ln\frac{A_0}{A}$$

$$t = \frac{5\,700}{0{,}693} \times \ln\frac{0{,}23}{0{,}16}$$

::: resultat
$t \approx 2{,}98 \times 10^{3}$ ans, soit environ $3\,000$ ans (moins d'une demi-vie : $A \gt \frac{A_0}{2}$).
:::

::: attention Erreur fréquente
Inverser le quotient ($\ln\frac{0{,}16}{0{,}23} \lt 0$ donnerait un âge négatif).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Mesures de radioprotection",
        "partie": "Applications médicales et radioprotection",
        "enonce": r"Associer chaque mesure de protection à son effet.",
        "gauche": [r"Diviser la durée d'exposition par $2$", r"Tripler la distance à une petite source",
                   r"Interposer $3$ épaisseurs de demi-atténuation", r"Attendre $4$ demi-vies"],
        "droite": [r"dose divisée par $2$", r"dose divisée par $9$", r"débit de dose divisé par $8$",
                   r"activité divisée par $16$"],
        "explication": r"""- Dose proportionnelle à la durée.
- Le rayonnement se répartit sur une sphère d'aire $4\pi d^2$ : distance $\times 3$, aire $\times 9$.
- Chaque épaisseur divise par $2$ : $2^3 = 8$.
- Chaque demi-vie divise l'activité par $2$ : $2^4 = 16$.

::: resultat
$\div 2$ ; $\div 9$ ; $\div 8$ ; $\div 16$.
:::

::: attention Erreur fréquente
Penser qu'à une distance triple la dose est divisée par $3$ : elle est divisée par $3^2$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Dater une roche",
        "partie": "Datation",
        "enonce": r"Le samarium 147 se transforme en néodyme 143 ($t_{1/2} = 1{,}06 \times 10^{11}$ ans). Dans une roche restée fermée, on mesure $\dfrac{N_\text{fils}}{N_\text{père}} = 0{,}030$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$t = \dfrac{t_{1/2}}{\ln 2}\,\ln(1{,}030) \approx 4{,}5 \times 10^{9}$ ans.",
            r"Il faut connaître le nombre initial $N_0$ de noyaux pères.",
            r"La roche doit être restée fermée depuis sa formation.",
            r"Le carbone 14 conviendrait aussi pour dater cette roche.",
            r"En médecine, on préfère des noyaux de courte demi-vie, dont l'activité disparaît vite après l'examen.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- $\dfrac{1{,}06 \times 10^{11}}{0{,}693} \times 0{,}0296 \approx 4{,}5 \times 10^{9}$ ans.
- Faux : seul le **rapport** fils / père intervient.
- Sinon des noyaux pères ou fils auraient pu entrer ou sortir.
- Faux : après des milliards d'années, il ne reste plus de carbone 14 mesurable.
- Activité suffisante pendant l'examen, puis rapidement négligeable.

::: resultat
Vraies : l'âge de $4{,}5 \times 10^{9}$ ans, le système fermé, et le choix médical.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice437", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Noyaux et désintégrations",
        "intro": "Vallée de stabilité, lois de conservation, types de radioactivité et familles radioactives.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Loi de décroissance",
        "intro": "Demi-vies, activité, constante radioactive et lecture d'une courbe.",
        "duree": 8,
        "parties": [_P[2]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Datation et radioprotection",
        "intro": "Carbone 14, couple père-fils d'une roche, écrans, distance et durée d'exposition.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
