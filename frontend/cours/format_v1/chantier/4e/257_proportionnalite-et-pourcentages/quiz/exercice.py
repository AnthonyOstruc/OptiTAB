# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Proportionnalité et pourcentages » (4e, notion 257).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La sortie au parc animalier : billets proportionnels au nombre d'élèves (12 → 102 €, 20 → 170 €, 30 → 255 €,
coefficient 8,5 € par billet) ; 54 élèves : 459 € ; réduction de 20 % : 367,20 € ; augmenter 367,20 € de 20 %
ne redonne pas 459 € (440,64 €) ; carte au 1/300 000 : 21 cm ↔ 63 km ; plan au 1/2 000 : enclos de 3,5 cm sur
2 cm ↔ 70 m sur 40 m, 2 800 m² ; 63 km en 54 min : 70 km/h ; retour à 60 km/h : 1,05 h = 1 h 3 min.
Les cinq parties du cours dans l'ordre.
"""
PARTIES = [
    "Reconnaître une situation de proportionnalité",
    "Calculer une quatrième proportionnelle",
    "Pourcentages",
    "Échelles",
    "Vitesse moyenne et proportionnalité",
]
_REC, _QUA, _POU, _ECH, _VIT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la sortie au parc animalier",
    "intro": "Une épreuve en 8 questions : coefficient de proportionnalité, quatrième proportionnelle, réduction en pourcentage, échelles d'une carte et d'un plan, puis vitesse moyenne et durée.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Un collège organise une sortie au parc animalier. Le prix des billets est proportionnel au nombre d'élèves (tableau ci-dessous). Pour un groupe de plus de $50$ élèves, le parc accorde une réduction de $20\ \%$.

Sur une carte routière au $\dfrac{1}{300\,000}$, le trajet du collège au parc mesure $21$ cm ; le car le parcourt en $54$ minutes.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le coefficient du tableau",
            "partie": _REC,
            "enonce": r"Quel est le coefficient de proportionnalité du tableau des prix, et que représente-t-il ?",
            "choix": [
                r"$8{,}5$ : le prix d'un billet, en euros.",
                r"$8{,}5$ : le nombre d'élèves pour $1$ €.",
                r"$90$ : l'écart entre le prix et le nombre d'élèves.",
                r"Environ $0{,}12$ : le prix d'un billet, en euros.",
            ],
            "bonne": 0,
            "explication": r"""1. **Calculer chaque quotient** « prix $\div$ nombre d'élèves » : $102 \div 12 = 8{,}5$ ; $170 \div 20 = 8{,}5$ ; $255 \div 30 = 8{,}5$ (figure).
2. **Comparer** : les trois quotients sont égaux, le coefficient est $8{,}5$.
3. **Interpréter avec les unités** : des euros divisés par des élèves donnent des euros par élève, soit le prix d'un billet.

::: resultat
Le coefficient est $8{,}5$ : un billet coûte $8{,}50$ €.
:::

::: attention Erreur fréquente
Diviser dans l'autre sens ($12 \div 102 \approx 0{,}12$) : ce quotient donne des élèves par euro, pas le prix d'un billet.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Le prix pour 54 élèves",
            "partie": _QUA,
            "enonce": r"Combien coûteraient, sans réduction, les billets de $54$ élèves ? Répondre en euros.",
            "nature": "nombre",
            "reponses": ["459"],
            "acceptees": ["459", "459,0", "459,00"],
            "refusees": ["144", "6,35"],
            "unite": "€",
            "placeholder": "un prix en euros",
            "explication": r"""1. **Passer par l'unité** : un billet coûte $8{,}50$ € (coefficient du tableau) (figure).
2. **Multiplier** : $54 \times 8{,}5 = 459$ €.
3. **Contrôler par linéarité** : $54 = 30 + 20 + 4$, et $255 + 170 + 4 \times 8{,}5 = 255 + 170 + 34 = 459$ €.

::: resultat
Sans réduction, les billets de $54$ élèves coûteraient $459$ €.
:::

::: attention Erreur fréquente
Ajouter des écarts ($54 - 12 = 42$, donc $102 + 42 = 144$ €) : en proportionnalité, on multiplie, on n'ajoute pas un écart.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La réduction de groupe",
            "partie": _POU,
            "enonce": r"Le groupe de $54$ élèves obtient la réduction de $20\ \%$ sur $459$ €. Combien paie-t-il ?",
            "choix": [
                r"$367{,}20$ €",
                r"$439$ €",
                r"$91{,}80$ €",
                r"$550{,}80$ €",
            ],
            "bonne": 0,
            "explication": r"""1. **Le coefficient multiplicateur** d'une baisse de $20\ \%$ : $1 - \dfrac{20}{100} = 0{,}8$ (figure).
2. **Appliquer** : $459 \times 0{,}8 = 367{,}2$ €.
3. **Contrôler en deux temps** : la réduction vaut $0{,}2 \times 459 = 91{,}80$ €, et $459 - 91{,}80 = 367{,}20$ €.

::: resultat
Avec la réduction, le groupe paie $367{,}20$ €.
:::

::: attention Erreur fréquente
Retirer $20$ € au lieu de $20\ \%$ ($459 - 20 = 439$ €) : $20\ \%$, c'est $20$ centièmes du prix.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Revenir au prix de départ",
            "partie": _POU,
            "enonce": r"Pour retrouver le prix sans réduction à partir de $367{,}20$ €, il suffit d'augmenter $367{,}20$ € de $20\ \%$.",
            "reponse": False,
            "explication": r"""1. **Tester l'affirmation** : $367{,}20 \times 1{,}2 = 440{,}64$ €, et non $459$ € (figure).
2. **Comprendre pourquoi** : la réduction de $20\ \%$ portait sur $459$ €, pas sur $367{,}20$ € ; $367{,}20$ € représentent $80\ \%$ du prix de départ.
3. **La bonne méthode** : $367{,}20 \div 0{,}8 = 459$ €. L'affirmation est fausse.

::: resultat
Faux : augmenter de $20\ \%$ donne $440{,}64$ € ; il faut diviser par $0{,}8$ pour retrouver $459$ €.
:::

::: attention Erreur fréquente
Croire qu'une hausse de $20\ \%$ annule une baisse de $20\ \%$ : les deux pourcentages ne portent pas sur le même prix.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La distance sur la carte",
            "partie": _ECH,
            "enonce": r"Sur la carte au $\dfrac{1}{300\,000}$, le trajet mesure $21$ cm. Quelle est la distance réelle du trajet, en km ?",
            "nature": "nombre",
            "reponses": ["63"],
            "acceptees": ["63", "63,0"],
            "refusees": ["630", "6,3", "6300000"],
            "unite": "km",
            "placeholder": "une distance en km",
            "explication": r"""1. **Lire l'échelle** : $1$ cm sur la carte représente $300\,000$ cm en réalité (figure).
2. **Multiplier** : $21 \times 300\,000 = 6\,300\,000$ cm.
3. **Convertir** : $6\,300\,000$ cm $= 63\,000$ m $= 63$ km.

::: resultat
Le trajet mesure $63$ km.
:::

::: attention Erreur fréquente
Se tromper dans la conversion : $1$ km $= 1\,000$ m $= 100\,000$ cm, donc on divise les centimètres par $100\,000$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "L'enclos des girafes",
            "partie": _ECH,
            "enonce": r"Sur le plan du parc au $\dfrac{1}{2\,000}$, l'enclos des girafes est un rectangle de $3{,}5$ cm sur $2$ cm. Quelle est son aire réelle ?",
            "choix": [
                r"$2\,800$ m²",
                r"$1{,}4$ m²",
                r"$14\,000$ m²",
                r"$220$ m²",
            ],
            "bonne": 0,
            "explication": r"""1. **Les longueurs réelles d'abord** : $3{,}5 \times 2\,000 = 7\,000$ cm $= 70$ m et $2 \times 2\,000 = 4\,000$ cm $= 40$ m (figure).
2. **L'aire ensuite** : $70 \times 40 = 2\,800$ m².
3. **Contrôler l'ordre de grandeur** : un enclos de $70$ m sur $40$ m, c'est un peu moins d'un demi-terrain de football.

::: resultat
L'enclos des girafes a une aire de $2\,800$ m².
:::

::: attention Erreur fréquente
Multiplier l'aire du plan ($7$ cm²) par $2\,000$ : l'échelle porte sur les longueurs, on calcule donc les dimensions réelles avant l'aire.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La vitesse moyenne du car",
            "partie": _VIT,
            "enonce": r"Le car parcourt les $63$ km du trajet en $54$ minutes. Quelle est sa vitesse moyenne, en km/h ?",
            "nature": "nombre",
            "reponses": ["70"],
            "acceptees": ["70", "70,0"],
            "refusees": ["116,7", "117", "1,17"],
            "unite": "km/h",
            "placeholder": "une vitesse en km/h",
            "explication": r"""1. **Écrire la durée en heures décimales** : $54$ min $= \dfrac{54}{60}$ h $= 0{,}9$ h (figure).
2. **Appliquer $v = \dfrac{d}{t}$** : $v = 63 \div 0{,}9 = 70$ km/h.
3. **Contrôler avec $d = v \times t$** : $70 \times 0{,}9 = 63$ km.

::: resultat
La vitesse moyenne du car est $70$ km/h.
:::

::: attention Erreur fréquente
Écrire $54$ min $= 0{,}54$ h : on trouverait environ $117$ km/h ; une heure compte $60$ minutes, pas $100$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La durée du retour",
            "partie": _VIT,
            "enonce": r"Au retour, le car roule à la vitesse moyenne de $60$ km/h sur les mêmes $63$ km. Combien de temps dure le retour ?",
            "choix": [
                r"$1$ h $3$ min",
                r"$1$ h $5$ min",
                r"$57$ min",
                r"$1$ h $30$ min",
            ],
            "bonne": 0,
            "explication": r"""1. **Isoler la durée** : $t = \dfrac{d}{v} = \dfrac{63}{60} = 1{,}05$ h (figure).
2. **Convertir la partie décimale** : $0{,}05$ h $= 0{,}05 \times 60 = 3$ min.
3. **Conclure** : $1{,}05$ h $= 1$ h $3$ min ; contrôle : en $1$ h, le car fait $60$ km, et les $3$ km restants prennent $3$ min.

::: resultat
Le retour dure $1$ h $3$ min.
:::

::: attention Erreur fréquente
Lire $1{,}05$ h comme « $1$ h $05$ min » : la partie décimale est une fraction d'heure, il faut la multiplier par $60$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
