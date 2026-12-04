# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Diviser et interpréter un partage » (6e, notion 133).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour d'un grand concert de chorales :
sens de la division, égalité de la division euclidienne, division posée avec un zéro au quotient, quotient + 1,
partage décimal, même calcul dans quatre situations, diviseurs, arrondi selon la situation.
Les huit questions couvrent les sept parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Deux sens de la division",
    "La division euclidienne",
    "Poser une division euclidienne",
    "Interpréter le quotient et le reste",
    "Continuer le partage après la virgule",
    "Multiples et diviseurs",
    "Résoudre un problème de division",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le grand concert des chorales",
    "intro": "Une épreuve en 8 questions autour d'un concert : sens de la division, division euclidienne posée, interprétation du reste, partage décimal, diviseurs et arrondi.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Sept chorales se réunissent pour un grand concert : $237$ choristes en tout. Il faut les placer, partager les frais, préparer le goûter et ranger le matériel.""",
    "questions": [
        {
            "id": "x1",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le sens de la division",
            "partie": _I,
            "enonce": r"Pour entrer en scène, les choristes forment des rangées de $8$. Pour trouver le nombre de rangées, on connaît la valeur d'une part et on cherche le nombre de parts.",
            "reponse": True,
            "explication": r"""1. **Ce que l'on connaît** : chaque rangée compte $8$ choristes, c'est la valeur d'une part (figure).
2. **Ce que l'on cherche** : le nombre de rangées, c'est-à-dire le nombre de parts.
3. **Le sens de la division** : on fait des groupes de $8$ ; le calcul est $237 \div 8$.

::: resultat
Vrai : on fait des groupes de $8$ choristes et on cherche combien il y en a.
:::

::: attention Erreur fréquente
Confondre avec un partage en parts égales : on connaîtrait alors le nombre de rangées et on chercherait le nombre de choristes par rangée.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Division euclidienne",
            "partie": _II,
            "enonce": r"Quelle égalité est celle de la division euclidienne de $237$ par $8$ ?",
            "choix": [r"$237 = 8 \times 29 + 5$", r"$237 = 8 \times 28 + 13$", r"$237 = 8 \times 30 - 3$", r"$237 = 7 \times 33 + 6$"],
            "bonne": 0,
            "explication": r"""1. **Encadrer entre deux multiples de $8$** : $8 \times 29 = 232 \le 237 \lt 240 = 8 \times 30$ (figure).
2. **Le quotient et le reste** : le quotient est $29$, le reste est $237 - 232 = 5$, et $5 \lt 8$.
3. **Les autres égalités** : le reste $13$ est plus grand que $8$ ; $8 \times 30 - 3$ n'est pas de la forme $b \times q + r$ ; $7 \times 33 + 6$ divise par $7$, pas par $8$.

::: resultat
$237 = 8 \times 29 + 5$ : $29$ rangées complètes et $5$ choristes de plus.
:::

::: attention Erreur fréquente
Choisir $237 = 8 \times 28 + 13$ parce que l'égalité est juste : avec $13$ choristes, on forme encore une rangée de $8$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Poser une division",
            "partie": _III,
            "enonce": r"La salle du concert coûte $1\,442$ €, partagés également entre les $7$ chorales. Combien paie chaque chorale ?",
            "nature": "nombre",
            "reponses": ["206"],
            "acceptees": ["206"],
            "refusees": ["26", "260", "216", "2060"],
            "placeholder": "nombre entier",
            "explication": r"""1. **Dans $14$** : il y a $2$ fois $7$ ; $14 - 14 = 0$ (figure).
2. **On abaisse le $4$** : dans $4$, il y a $0$ fois $7$, on écrit **$0$ au quotient** ; on abaisse le $2$ : $42$.
3. **Dans $42$** : il y a $6$ fois $7$ ; $42 - 42 = 0$, le reste est nul.
4. **Contrôler** : $7 \times 206 = 1\,442$.

::: resultat
Chaque chorale paie $206$ €.
:::

::: attention Erreur fréquente
Oublier le zéro du quotient et répondre $26$ € : $7 \times 200 = 1\,400$ montre déjà que le quotient dépasse $200$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Interpréter le reste",
            "partie": _IV,
            "enonce": r"Dans la salle, on installe des bancs de $6$ places. Combien faut-il de bancs pour asseoir les $237$ choristes ?",
            "choix": [r"$40$", r"$39$", r"$39{,}5$", r"$41$"],
            "bonne": 0,
            "explication": r"""1. **La division euclidienne** : $6 \times 39 = 234 \le 237 \lt 240 = 6 \times 40$, donc $237 = 6 \times 39 + 3$ (figure).
2. **Interpréter** : $39$ bancs sont complets et $3$ choristes restent debout.
3. **Asseoir tout le monde** : il faut un banc de plus, $39 + 1 = 40$ bancs ; sur le dernier, $3$ places restent libres.

::: resultat
Il faut $40$ bancs.
:::

::: attention Erreur fréquente
Répondre $39$, le quotient, ou $39{,}5$, le quotient décimal : on ne coupe pas un banc, et les $3$ choristes du reste doivent s'asseoir.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Quotient décimal",
            "partie": _V,
            "enonce": r"Au goûter, $22$ L de jus sont répartis également dans $8$ carafes. Combien de litres contient chaque carafe ?",
            "nature": "nombre",
            "reponses": ["2,75"],
            "acceptees": ["2,75", "2.75", "2,750"],
            "refusees": ["2,6", "2", "2,7", "2,8", "3"],
            "placeholder": "nombre à virgule",
            "explication": r"""1. **Les litres entiers** : $22 = 8 \times 2 + 6$ ; $2$ L par carafe, il reste $6$ L (figure).
2. **Les dixièmes** : $6$ L font $60$ dixièmes ; $60 = 8 \times 7 + 4$, soit $7$ dixièmes par carafe ; il en reste $4$, soit $40$ centièmes.
3. **Les centièmes** : $40 \div 8 = 5$ centièmes par carafe ; le partage s'arrête.
4. **Vérifier** : $2{,}75 \times 8 = 22$.

::: resultat
Chaque carafe contient $2{,}75$ L.
:::

::: attention Erreur fréquente
Écrire le reste derrière la virgule, $2{,}6$ L : les $6$ L qui restent doivent encore être partagés entre les $8$ carafes.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "La question décide",
            "partie": _VII,
            "enonce": r"Le calcul $38 \div 4$ sert dans quatre situations du concert. Associer chaque question à sa réponse.",
            "gauche": [
                r"Pochettes pleines, en rangeant $38$ partitions par $4$",
                r"Taxis de $4$ places pour emmener $38$ choristes",
                r"Partitions restantes, en rangeant $38$ partitions par $4$",
                r"Longueur en mètres de chacun des $4$ morceaux égaux d'une guirlande de $38$ m",
            ],
            "droite": [r"$9$", r"$10$", r"$2$", r"$9{,}5$"],
            "explication": r"""1. **Le calcul** : $38 = 4 \times 9 + 2$ en division euclidienne, et $38 \div 4 = 9{,}5$ en division décimale (figure).
2. **On ne coupe ni les partitions ni les choristes** : $9$ pochettes pleines et $2$ partitions restantes ; pour emmener **tout le monde**, $9 + 1 = 10$ taxis.
3. **On peut couper la guirlande** : on continue après la virgule, $9{,}5$ m par morceau.

::: resultat
Pochettes pleines : $9$ ; taxis : $10$ ; partitions restantes : $2$ ; morceau de guirlande : $9{,}5$ m.
:::

::: attention Erreur fréquente
Donner le même nombre partout : c'est la question qui décide entre le quotient, le quotient $+ 1$, le reste ou le quotient décimal.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Diviseurs",
            "partie": _VI,
            "enonce": r"Les $210$ programmes du concert sont rangés en piles égales, sans reste. Cocher les nombres de programmes par pile possibles.",
            "choix": [r"$6$", r"$14$", r"$15$", r"$4$", r"$25$"],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Traduire** : une pile de $n$ programmes convient si le reste de $210 \div n$ est nul, c'est-à-dire si $n$ est un diviseur de $210$ (figure).
2. **Les bons nombres** : $210 = 6 \times 35$ ; $210 = 14 \times 15$ ; $210 = 15 \times 14$.
3. **Les autres** : $210 = 4 \times 52 + 2$ et $210 = 25 \times 8 + 10$ ; les restes ne sont pas nuls.

::: resultat
Justes : $6$ ; $14$ ; $15$.
:::

::: attention Erreur fréquente
Croire que $4$ convient parce que $210$ est pair : être divisible par $2$ ne suffit pas, car $210 = 4 \times 52 + 2$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Arrondir selon la situation",
            "partie": _V,
            "enonce": r"Les $20$ € d'une quête sont partagés au centime près entre $3$ associations. Chacune peut recevoir $6{,}67$ €.",
            "reponse": False,
            "explication": r"""1. **Poser la division** : $20 \div 3 = 6{,}666\ldots$ ; le reste $2$ revient sans fin (figure).
2. **Tester l'arrondi** : $6{,}67 \times 3 = 20{,}01$ ; il faudrait $1$ centime de plus que les $20$ €.
3. **Arrondir selon la situation** : chacune reçoit $6{,}66$ €, car $6{,}66 \times 3 = 19{,}98$ ; il reste $2$ centimes.

::: resultat
Faux : $6{,}67 \times 3 = 20{,}01 > 20$ ; chacune peut recevoir $6{,}66$ €.
:::

::: attention Erreur fréquente
Arrondir au plus proche sans réfléchir : quand on partage une somme qu'on n'a pas en plus, on arrondit **par défaut**.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
