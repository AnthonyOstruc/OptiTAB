# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Titrages colorimétriques » (physique-chimie Première, notion 482).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (équations contrôlées élément par élément et charge par
charge, relations à l'équivalence recalculées en fractions exactes à partir des nombres stœchiométriques).
Parties = sections I à IV du cours (cours_484.txt).
Données différentes du cours (MnO4⁻/Fe²⁺ 12,5 mL, I2/thiosulfate 8,0 mL, vitamine C 500, chromate) et des exercices
(eau oxygénée, antiseptique, complément en fer, couleurs, Python, vin, eau minérale, jus d'orange, étalonnage du
permanganate) : cérium(IV)/fer(II) (13,6 mL), ferroïne ; dichromate/fer(II) dosé (14,5 mL) ; permanganate titré par le
fer(II) ; bromure titré par l'argent (12,0 mL) ; thiosulfate titré par le diiode ; engrais anti-chlorose (17,6 mL) ;
épreuve : le fixateur photographique (12,4 mL, dilution 20, 200 g/L annoncés).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_482", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 482,
    "titre": "Titrages colorimétriques",
    "parties": [
        "Le principe d’un titrage",
        "L’équivalence",
        "Repérer l’équivalence par un changement de couleur",
        "Exploiter un titrage : contrôle de qualité",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : principe et équivalence
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Titrante ou titrée ?",
        "partie": _P[0],
        "enonce": r"On titre les ions fer(II) d'une solution de sel de Mohr par une solution d'ions cérium(IV) $\ce{Ce^4+}$ de concentration connue, placée dans la burette (figure). La solution d'ions cérium(IV) est :",
        "figure": "a1_enonce",
        "choix": [
            "la solution titrante",
            "la solution titrée",
            "la prise d'essai",
            "l'indicateur de fin de réaction",
        ],
        "bonne": 0,
        "explication": r"""1. **Solution titrante** : c'est celle dont on connaît la concentration $c_2$ ; on la verse avec la burette.
2. **Solution titrée** : elle contient l'espèce à doser, ici les ions fer(II), dans le bécher.
3. **Prise d'essai** : le volume $V_1$ de solution titrée prélevé à la pipette jaugée (figure).

::: resultat
La solution d'ions cérium(IV), de concentration connue, est la solution **titrante**.
:::

::: attention Erreur fréquente
Confondre « titrante » et « titrée » : la solution titr**ée** est celle que l'on dose ; la solution titr**ante** sert à doser.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La réaction support",
        "partie": _P[0],
        "enonce": r"Pour qu'un titrage soit précis, la réaction support doit être lente : on a ainsi le temps de lire la burette entre deux gouttes.",
        "reponse": False,
        "explication": r"""1. **Rapide** : chaque goutte versée doit réagir aussitôt ; sinon, le titrant s'accumule et l'on dépasse l'équivalence.
2. **Totale** : le réactif limitant doit disparaître entièrement.
3. **Unique** : l'espèce titrante ne doit réagir qu'avec l'espèce titrée (figure).

::: resultat
Faux : la réaction support doit être **rapide**, totale et unique.
:::

::: attention Erreur fréquente
Croire qu'une réaction lente laisse le temps d'observer : la couleur persisterait trop tôt et le volume équivalent lu serait faux.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Concentration de la solution titrée",
        "partie": _P[1],
        "enonce": r"On titre $V_1 = 20{,}0\ \mathrm{mL}$ d'une solution d'ions fer(II) par des ions cérium(IV) à $c_2 = 0{,}0500\ \mathrm{mol\cdot L^{-1}}$ : $\ce{Ce^4+ + Fe^2+ -> Ce^3+ + Fe^3+}$. Le volume équivalent vaut $V_{\mathrm{E}} = 13{,}6\ \mathrm{mL}$. Quelle est la concentration $c_1$ en ions fer(II) ?",
        "nature": "nombre",
        "reponses": ["0,0340"],
        "acceptees": ["0,0340", "0,034", "0,05*13,6/20"],
        "refusees": ["0,0735", "0,068", "34", "0,017"],
        "tolerance": 0.0003,
        "unite": "mol/L",
        "placeholder": "concentration",
        "explication": r"""1. **Relation** : les nombres stœchiométriques valent $1$ et $1$ : à l'équivalence, $c_1\,V_1 = c_2\,V_{\mathrm{E}}$.
2. **Calcul** : $c_1 = \dfrac{c_2\,V_{\mathrm{E}}}{V_1} = \dfrac{0{,}0500 \times 13{,}6}{20{,}0}$ (figure).
3. **Résultat** : $c_1 = 0{,}0340\ \mathrm{mol\cdot L^{-1}}$ ; les volumes, tous deux en mL, se simplifient.

::: resultat
$c_1 = 0{,}0340\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Inverser les volumes ($\dfrac{c_2\,V_1}{V_{\mathrm{E}}}$) : la solution la plus diluée est celle dont il faut le plus grand volume ; ici $V_1 \gt V_{\mathrm{E}}$, donc $c_1 \lt c_2$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Avant, à et après l'équivalence",
        "partie": _P[1],
        "enonce": r"Dans le titrage précédent ($V_{\mathrm{E}} = 13{,}6\ \mathrm{mL}$), associer chaque volume d'ions cérium(IV) versé à l'état du bécher.",
        "gauche": [r"$V = 0$ mL", r"$V = 5{,}0$ mL", r"$V = 13{,}6$ mL", r"$V = 20{,}0$ mL"],
        "droite": [
            "seuls les ions fer(II) sont là : aucun produit",
            "cérium(IV) limitant, fer(II) en excès",
            "proportions stœchiométriques",
            "cérium(IV) en excès, plus de fer(II)",
        ],
        "explication": r"""1. **$V = 0$** : rien n'est versé, la réaction n'a pas commencé.
2. **Avant l'équivalence** : chaque ion cérium(IV) versé réagit aussitôt ; il est limitant, les ions fer(II) restent en excès.
3. **À l'équivalence** : les réactifs ont été introduits dans les proportions stœchiométriques ; les deux ont disparu.
4. **Après l'équivalence** : il n'y a plus d'ions fer(II) ; les ions cérium(IV) versés s'accumulent (figure).

::: resultat
$0$ mL : aucun produit ; $5{,}0$ mL : cérium(IV) limitant ; $13{,}6$ mL : proportions stœchiométriques ; $20{,}0$ mL : cérium(IV) en excès.
:::

::: attention Erreur fréquente
Penser que l'espèce titrée est limitante dès le début : tant qu'on n'a pas atteint l'équivalence, c'est l'espèce **titrante**, versée en petite quantité, qui est limitante.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un ion pour six",
        "partie": _P[1],
        "enonce": r"On titre $V_1 = 10{,}0\ \mathrm{mL}$ d'une solution acidifiée d'ions fer(II) par des ions dichromate à $c_2 = 1{,}00 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ : $\ce{Cr2O7^2- + 14 H+ + 6 Fe^2+ -> 2 Cr^3+ + 6 Fe^3+ + 7 H2O}$. On trouve $V_{\mathrm{E}} = 14{,}5\ \mathrm{mL}$. Quelles affirmations sont justes ?",
        "choix": [
            r"$n_{\mathrm{E}}(\ce{Cr2O7^2-}) = 1{,}45 \times 10^{-4}\ \mathrm{mol}$",
            r"À l'équivalence, $\dfrac{n_0(\ce{Fe^2+})}{6} = \dfrac{n_{\mathrm{E}}(\ce{Cr2O7^2-})}{1}$",
            r"$c_1 = 1{,}45 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$",
            r"$c_1 = 8{,}70 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$",
            "Avant l'équivalence, les ions dichromate versés sont en excès",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Titrant versé** : $n_{\mathrm{E}} = c_2\,V_{\mathrm{E}} = 1{,}00 \times 10^{-2} \times 14{,}5 \times 10^{-3} = 1{,}45 \times 10^{-4}\ \mathrm{mol}$ : juste.
2. **Relation** : titré $a = 6$, titrant $b = 1$ : $\dfrac{n_0(\ce{Fe^2+})}{6} = \dfrac{n_{\mathrm{E}}}{1}$ : juste.
3. **$c_1 V_1 = c_2 V_{\mathrm{E}}$** donnerait $1{,}45 \times 10^{-2}$ : faux, cette égalité suppose $a = b$.
4. **Bon calcul** : $n_0(\ce{Fe^2+}) = 6 \times 1{,}45 \times 10^{-4} = 8{,}70 \times 10^{-4}\ \mathrm{mol}$, d'où $c_1 = \dfrac{8{,}70 \times 10^{-4}}{10{,}0 \times 10^{-3}} = 8{,}70 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ : juste (figure).
5. **Avant l'équivalence** : les ions dichromate versés sont entièrement consommés, ils sont limitants : faux.

::: resultat
Justes : $n_{\mathrm{E}} = 1{,}45 \times 10^{-4}\ \mathrm{mol}$ ; la relation avec le facteur $6$ ; $c_1 = 8{,}70 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Écrire $c_1\,V_1 = c_2\,V_{\mathrm{E}}$ par habitude : ici, un ion dichromate oxyde **six** ions fer(II), et l'oublier donne une concentration six fois trop petite.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : équivalence et couleur
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'espèce titrée est colorée",
        "partie": _P[2],
        "enonce": r"On place dans le bécher une solution acidifiée de permanganate de potassium, violette, et l'on verse à la burette une solution d'ions fer(II), presque incolore. Les produits, $\ce{Mn^2+}$ et $\ce{Fe^3+}$, sont presque incolores à cette dilution. L'équivalence est repérée quand :",
        "choix": [
            "la teinte violette disparaît",
            "une teinte violette apparaît et persiste",
            "la solution devient bleu foncé",
            "un précipité brun se forme",
        ],
        "bonne": 0,
        "explication": r"""1. **Avant l'équivalence** : les ions fer(II) versés sont limitants ; il reste des ions permanganate : la solution est violette.
2. **À l'équivalence** : les derniers ions permanganate réagissent ; il n'y a plus d'espèce colorée.
3. **Repérage** : la solution passe du violet à l'incolore (figure) ; c'est l'espèce **titrée** colorée qui disparaît.

::: resultat
L'équivalence est repérée quand la teinte violette **disparaît**.
:::

::: attention Erreur fréquente
Réciter « la teinte violette persiste » sans regarder qui est dans la burette : cette règle vaut quand le permanganate est **titrant** ; ici il est titré.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une couleur persistante",
        "partie": _P[2],
        "enonce": r"On note le volume équivalent dès qu'une goutte colore la solution, même si la couleur disparaît après agitation.",
        "reponse": False,
        "explication": r"""1. **Avant l'équivalence** : la goutte versée colore localement la solution, puis réagit en se mélangeant : la couleur disparaît.
2. **À l'équivalence** : la goutte suivante n'a plus rien avec quoi réagir ; la couleur **persiste** après agitation (figure).
3. **Lecture** : on note le volume au premier changement de couleur persistant.

::: resultat
Faux : seule une couleur **persistante** après agitation signale l'équivalence.
:::

::: attention Erreur fréquente
S'arrêter à la première teinte fugace : on obtient un volume trop petit, donc une concentration trop faible.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Prévoir le volume équivalent",
        "partie": _P[1],
        "enonce": r"On titre $V_1 = 20{,}0\ \mathrm{mL}$ d'une solution de bromure de potassium à $c_1 = 0{,}0150\ \mathrm{mol\cdot L^{-1}}$ par du nitrate d'argent à $c_2 = 0{,}0250\ \mathrm{mol\cdot L^{-1}}$ : $\ce{Ag+ + Br- -> AgBr}$. Quel volume équivalent attend-on ?",
        "nature": "nombre",
        "reponses": ["12,0"],
        "acceptees": ["12,0", "12", "0,015*20/0,025"],
        "refusees": ["33,3", "33", "6,0", "24,0", "0,012"],
        "tolerance": 0.1,
        "unite": "mL",
        "placeholder": "volume équivalent",
        "explication": r"""1. **Relation** : nombres stœchiométriques $1$ et $1$ : à l'équivalence, $c_1\,V_1 = c_2\,V_{\mathrm{E}}$.
2. **Calcul** : $V_{\mathrm{E}} = \dfrac{c_1\,V_1}{c_2} = \dfrac{0{,}0150 \times 20{,}0}{0{,}0250}$ (figure).
3. **Résultat** : $V_{\mathrm{E}} = 12{,}0\ \mathrm{mL}$, bien compris entre $10$ et $20\ \mathrm{mL}$.

::: resultat
On attend $V_{\mathrm{E}} = 12{,}0\ \mathrm{mL}$.
:::

::: attention Erreur fréquente
Écrire $V_{\mathrm{E}} = \dfrac{c_2\,V_1}{c_1}$ et trouver $33{,}3\ \mathrm{mL}$, plus que la burette : on vérifie toujours qu'un volume équivalent est vraisemblable.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ce que l'on observe",
        "partie": _P[2],
        "enonce": r"On titre une solution incolore d'ions thiosulfate par une solution de diiode, en présence d'empois d'amidon. Remettre les observations dans l'ordre chronologique.",
        "etapes": [
            "Le bécher contient la solution de thiosulfate et l'empois d'amidon : il est incolore",
            "Chaque goutte de diiode réagit aussitôt : la solution reste incolore",
            "Près de l'équivalence, une teinte bleue apparaît puis s'efface sous agitation",
            "Une goutte de plus : la teinte bleue persiste",
            "On lit le volume équivalent au bas du ménisque",
        ],
        "explication": r"""1. **Au départ** : thiosulfate et amidon sont incolores.
2. **Avant l'équivalence** : le diiode versé est limitant ; il est consommé, la solution reste incolore.
3. **Près de l'équivalence** : la goutte colore localement la solution en bleu, puis réagit.
4. **Équivalence** : le premier excès de diiode donne avec l'amidon une teinte bleue **persistante** (figure).
5. **Lecture** : l'œil à hauteur du bas du ménisque.

::: resultat
Incolore, gouttes décolorées, bleu fugace, bleu persistant, lecture du volume.
:::

::: attention Erreur fréquente
Attendre une couleur brune : avec l'empois d'amidon, le premier excès de diiode donne une couleur **bleu foncé**, bien plus visible.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un indicateur de fin de réaction",
        "partie": _P[2],
        "enonce": r"Les ions cérium(IV), jaune pâle une fois dilués, titrent les ions fer(II) en donnant des ions cérium(III) incolores ; les ions fer(II) et fer(III), très dilués, sont presque incolores. On ajoute quelques gouttes de **ferroïne**, rouge, qui devient bleu pâle quand elle est oxydée. Quelles affirmations sont justes ?",
        "choix": [
            "La couleur jaune pâle des ions cérium(IV) suffit à repérer l'équivalence à la goutte près",
            "Avant l'équivalence, les ions cérium(IV) versés sont aussitôt consommés",
            "La ferroïne est oxydée par le premier excès d'ions cérium(IV)",
            "On ajoute beaucoup de ferroïne pour mieux voir le changement",
            "L'équivalence est repérée par le passage du rouge au bleu pâle",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Couleur du titrant** : une teinte jaune pâle à peine apparue est trop faible pour être repérée à une goutte près : faux.
2. **Avant l'équivalence** : le titrant est limitant ; il réagit dès qu'il tombe : juste.
3. **Indicateur** : tant qu'il reste des ions fer(II), les ions cérium(IV) réagissent avec eux ; le premier excès oxyde la ferroïne : juste.
4. **Quantité d'indicateur** : quelques gouttes suffisent ; en ajouter beaucoup consommerait du titrant et fausserait $V_{\mathrm{E}}$ : faux.
5. **Repérage** : la solution passe du rouge au bleu pâle (figure) : juste.

::: resultat
Justes : le cérium(IV) est consommé avant l'équivalence ; la ferroïne est oxydée par son premier excès ; passage du rouge au bleu pâle.
:::

::: attention Erreur fréquente
Penser que l'indicateur réagit avec l'espèce titrée : il réagit avec le **premier excès de titrant**, juste après l'équivalence.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : couleur et contrôle de qualité
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écart relatif",
        "partie": _P[3],
        "enonce": r"Une solution de sel de Mohr est étiquetée $0{,}100\ \mathrm{mol\cdot L^{-1}}$ en ions fer(II). Le titrage donne $0{,}0962\ \mathrm{mol\cdot L^{-1}}$. L'écart relatif à la valeur de l'étiquette vaut :",
        "choix": [r"$3{,}8\ \%$", r"$4{,}0\ \%$", r"$0{,}38\ \%$", r"$96\ \%$"],
        "bonne": 0,
        "explication": r"""1. **Formule** : écart relatif $= \dfrac{|x - x_{\mathrm{réf}}|}{x_{\mathrm{réf}}}$, avec la valeur de l'**étiquette** au dénominateur.
2. **Calcul** : $\dfrac{|0{,}0962 - 0{,}100|}{0{,}100} = \dfrac{0{,}0038}{0{,}100} = 0{,}038$ (figure).
3. **Pourcentage** : $0{,}038 = 3{,}8\ \%$.

::: resultat
L'écart relatif vaut $3{,}8\ \%$.
:::

::: attention Erreur fréquente
Diviser par la valeur mesurée ($0{,}0962$) et trouver $4{,}0\ \%$ : on compare toujours à la valeur de **référence**.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Revenir à la solution d'origine",
        "partie": _P[3],
        "enonce": r"Une solution $S_0$ trop concentrée a été diluée $25$ fois avant d'être titrée. Le titrage donne $c = 0{,}0122\ \mathrm{mol\cdot L^{-1}}$ pour la solution diluée. Quelle est la concentration $c_0$ de $S_0$ ?",
        "nature": "nombre",
        "reponses": ["0,305"],
        "acceptees": ["0,305", "0,0122*25"],
        "refusees": ["0,000488", "0,0122", "0,0488", "0,61"],
        "tolerance": 0.002,
        "unite": "mol/L",
        "placeholder": "concentration de S0",
        "explication": r"""1. **Dilution** : diluer $25$ fois divise la concentration par $25$.
2. **Retour à $S_0$** : on multiplie donc par $25$ : $c_0 = 25 \times 0{,}0122$ (figure).
3. **Résultat** : $c_0 = 0{,}305\ \mathrm{mol\cdot L^{-1}}$.

::: resultat
$c_0 = 0{,}305\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Diviser par $25$ au lieu de multiplier : la solution d'origine est **plus** concentrée que la solution titrée.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Précision et volume équivalent",
        "partie": _P[3],
        "enonce": r"Avec une burette de $25\ \mathrm{mL}$, un volume équivalent de $4{,}0\ \mathrm{mL}$ donne un résultat plus précis qu'un volume équivalent de $16{,}0\ \mathrm{mL}$.",
        "reponse": False,
        "explication": r"""1. **Incertitude d'une goutte** : environ $0{,}05\ \mathrm{mL}$, quel que soit le volume versé.
2. **Erreur relative** : $\dfrac{0{,}05}{4{,}0} \approx 1{,}3\ \%$ contre $\dfrac{0{,}05}{16{,}0} \approx 0{,}3\ \%$ (figure).
3. **Conclusion** : le grand volume équivalent est le plus précis ; on vise $10$ à $20\ \mathrm{mL}$.

::: resultat
Faux : $V_{\mathrm{E}} = 16{,}0\ \mathrm{mL}$ est environ quatre fois plus précis que $4{,}0\ \mathrm{mL}$.
:::

::: attention Erreur fréquente
Croire qu'un petit volume, plus vite versé, est plus sûr : l'erreur d'une goutte pèse d'autant plus que le volume est petit.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Repérer l'équivalence",
        "partie": _P[2],
        "enonce": r"Associer chaque titrage au changement de couleur qui signale l'équivalence.",
        "gauche": [
            "thiosulfate titré par le diiode, avec amidon",
            "diiode titré par le thiosulfate, avec amidon",
            "fer(II) titré par le cérium(IV), avec ferroïne",
            "bromure titré par l'argent, avec chromate",
        ],
        "droite": [
            "le bleu apparaît et persiste",
            "le bleu disparaît",
            "la ferroïne passe du rouge au bleu pâle",
            "un précipité rouge brique apparaît",
        ],
        "explication": r"""1. **Diiode titrant** : son premier excès donne avec l'amidon une couleur bleue qui persiste.
2. **Diiode titré** : la couleur bleue disparaît quand le dernier diiode est consommé.
3. **Ferroïne** : oxydée par le premier excès d'ions cérium(IV), elle passe du rouge au bleu pâle.
4. **Chromate** : le premier excès d'ions argent forme du chromate d'argent, rouge brique (figure).

::: resultat
Thiosulfate/diiode : le bleu apparaît ; diiode/thiosulfate : le bleu disparaît ; ferroïne : rouge → bleu pâle ; chromate : précipité rouge brique.
:::

::: attention Erreur fréquente
Associer « diiode » à « bleu qui apparaît » sans regarder sa place : titrant, sa couleur **apparaît** ; titré, elle **disparaît**.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L'engrais anti-chlorose",
        "partie": _P[3],
        "enonce": r"Un engrais anti-chlorose à base de sulfate de fer(II) annonce $2{,}00\ \%$ de fer en masse. On dissout $m = 5{,}00\ \mathrm{g}$ d'engrais dans une fiole jaugée de $100{,}0\ \mathrm{mL}$, puis on titre $20{,}0\ \mathrm{mL}$ de cette solution par des ions cérium(IV) à $0{,}0300\ \mathrm{mol\cdot L^{-1}}$ ($\ce{Ce^4+ + Fe^2+ -> Ce^3+ + Fe^3+}$) : $V_{\mathrm{E}} = 11{,}8\ \mathrm{mL}$. Donnée : $M(\ce{Fe}) = 55{,}8\ \mathrm{g\cdot mol^{-1}}$. Quelles affirmations sont justes ?",
        "choix": [
            r"$n_{\mathrm{E}}(\ce{Ce^4+}) = 3{,}54 \times 10^{-4}\ \mathrm{mol}$",
            r"La fiole contient $3{,}54 \times 10^{-4}\ \mathrm{mol}$ d'ions fer(II)",
            r"Les $5{,}00\ \mathrm{g}$ d'engrais contiennent environ $99\ \mathrm{mg}$ de fer",
            r"La teneur trouvée s'écarte de moins de $2\ \%$ de la valeur annoncée",
            r"Avec $V_{\mathrm{E}} = 11{,}8\ \mathrm{mL}$, le titrage est imprécis : il faudrait $V_{\mathrm{E}} \lt 10\ \mathrm{mL}$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Titrant** : $n_{\mathrm{E}} = 0{,}0300 \times 11{,}8 \times 10^{-3} = 3{,}54 \times 10^{-4}\ \mathrm{mol}$ ; un ion cérium(IV) pour un ion fer(II) : juste.
2. **Dilution** : cette quantité est celle des $20{,}0\ \mathrm{mL}$ ; la fiole en contient $\dfrac{100{,}0}{20{,}0} = 5$ fois plus, $1{,}77 \times 10^{-3}\ \mathrm{mol}$ : faux.
3. **Masse** : $1{,}77 \times 10^{-3} \times 55{,}8 \approx 0{,}0988\ \mathrm{g}$, soit environ $99\ \mathrm{mg}$ : juste.
4. **Écart** : teneur $\dfrac{0{,}0988}{5{,}00} \approx 1{,}98\ \%$ ; $\dfrac{|1{,}98 - 2{,}00|}{2{,}00} \approx 1{,}2\ \% \lt 2\ \%$ : juste (figure).
5. **Précision** : $11{,}8\ \mathrm{mL}$ est dans la zone visée ($10$ à $20\ \mathrm{mL}$) : faux.

::: resultat
Justes : $n_{\mathrm{E}} = 3{,}54 \times 10^{-4}\ \mathrm{mol}$ ; environ $99\ \mathrm{mg}$ de fer ; écart inférieur à $2\ \%$.
:::

::: attention Erreur fréquente
Oublier de revenir de la prise d'essai à la fiole entière : on trouverait une masse de fer cinq fois trop petite.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Principe du titrage et équivalence",
        "intro": "Titrant ou titré, la réaction support, calculer une concentration, avant et après l'équivalence, un ion pour six.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "L'équivalence et le changement de couleur",
        "intro": "Une espèce titrée colorée, une couleur persistante, prévoir le volume équivalent, l'empois d'amidon, un indicateur.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Exploiter un titrage : contrôle de qualité",
        "intro": "Écart relatif, retour à la solution d'origine, précision, repérer l'équivalence, l'engrais anti-chlorose.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
