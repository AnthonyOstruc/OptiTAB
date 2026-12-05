# -*- coding: utf-8 -*-
r"""Quiz du chapitre « La proportionnalité » (CM1, notion 330).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux de proportionnalité avec flèches de lien, crayons et règles dessinés,
barres à l'échelle des quantités).
Vérifications : verif_quiz.py (prix recalculés par la valeur d'une unité, appariement unique, contre-exemples
recalculés, conversions refaites, tableaux et barres des schémas relus).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Deux grandeurs qui changent de la même façon",
    "Dire le lien, puis calculer",
    "Une situation qui ne convient pas",
    "Des unités cohérentes",
]

_CHAPITRE = {
    "notion": 330,
    "titre": "La proportionnalité",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : reconnaître et calculer
    {
        "id": "l1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compléter un tableau",
        "partie": _P[0],
        "enonce": r"Chaque tricycle a $3$ roues. Quel nombre manque dans ce tableau ?",
        "figure": "l1_enonce",
        "choix": [r"$15$", r"$9$", r"$10$", r"$8$"],
        "bonne": 0,
        "explication": r"""1. **Les deux grandeurs** : le nombre de tricycles et le nombre de roues ; chaque tricycle a $3$ roues (figure).
2. **Le lien** : de $1$ à $5$ tricycles, on multiplie par $5$ ; on multiplie donc aussi le nombre de roues par $5$.
3. **Calculer** : $3 \times 5 = 15$ roues.

::: resultat
Il manque $15$ : $5$ tricycles ont $15$ roues.
:::

::: attention Erreur fréquente
Ajouter $3$ roues parce qu'il y a $3$ tricycles de plus qu'avec $2$ : on trouverait $9$. Chaque tricycle en plus apporte $3$ roues.
:::""",
        "figure_corrige": "l1_corrige",
    },
    {
        "id": "l2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La moitié",
        "partie": _P[1],
        "enonce": r"$8$ crayons identiques coûtent $6$ euros. Alors $4$ de ces crayons coûtent $3$ euros.",
        "figure": "l2_enonce",
        "reponse": True,
        "explication": r"""1. **Comparer les quantités** : $4$ crayons, c'est la moitié de $8$ crayons : $8 \div 2 = 4$ (figure).
2. **Appliquer le même lien** : le prix est aussi divisé par $2$ : $6 \div 2 = 3$ euros.
3. **Vérifier le sens** : moins de crayons au même tarif, donc un prix plus petit que $6$ euros : c'est bien le cas.

::: resultat
Vrai : $4$ crayons coûtent $3$ euros.
:::

::: attention Erreur fréquente
Enlever $4$ euros parce qu'on enlève $4$ crayons : on trouverait $2$ euros. On divise par $2$, on ne soustrait pas.
:::""",
        "figure_corrige": "l2_corrige",
    },
    {
        "id": "l3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des tickets au même tarif",
        "partie": _P[1],
        "enonce": r"$4$ tickets de bus identiques coûtent $6$ euros. Associer chaque nombre de tickets à son prix.",
        "gauche": [r"$8$ tickets", r"$2$ tickets", r"$12$ tickets", r"$6$ tickets"],
        "droite": [r"$12$ euros", r"$3$ euros", r"$18$ euros", r"$9$ euros"],
        "explication": r"""1. **Le double et la moitié** : $8$ tickets, c'est le double de $4$ : $6 \times 2 = 12$ euros ; $2$ tickets, c'est la moitié : $6 \div 2 = 3$ euros (figure).
2. **Le triple** : $12$ tickets, c'est $3$ fois $4$ tickets : $6 \times 3 = 18$ euros.
3. **Additionner deux groupes** : $6$ tickets, c'est $4$ tickets et $2$ tickets : $6 + 3 = 9$ euros.

::: resultat
$8$ tickets : $12$ euros ; $2$ tickets : $3$ euros ; $12$ tickets : $18$ euros ; $6$ tickets : $9$ euros.
:::

::: attention Erreur fréquente
Ajouter autant d'euros que de tickets : de $4$ à $6$ tickets, on n'ajoute pas $2$ euros ; les $2$ tickets en plus coûtent $3$ euros.
:::""",
        "figure_corrige": "l3_corrige",
    },
    {
        "id": "l4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Multiplier, pas ajouter",
        "partie": _P[1],
        "enonce": r"$5$ cartes postales identiques coûtent $4$ euros. Tom dit : « $10$ cartes, c'est $5$ cartes de plus, donc $5$ euros de plus : $9$ euros. » Tom a raison.",
        "reponse": False,
        "explication": r"""1. **Comparer les quantités** : $10$ cartes, c'est le double de $5$ cartes : $5 \times 2 = 10$ (figure).
2. **Appliquer le même lien** : le prix double aussi : $4 \times 2 = 8$ euros.
3. **Conclure** : $10$ cartes coûtent $8$ euros, pas $9$ euros ; Tom a ajouté au lieu de multiplier.

::: resultat
Faux : $10$ cartes coûtent $8$ euros.
:::

::: attention Erreur fréquente
Ajouter le même nombre aux deux grandeurs : les $5$ cartes en plus ne coûtent pas $5$ euros, mais $4$ euros, le prix de $5$ cartes.
:::""",
        "figure_corrige": "l4_corrige",
    },
    {
        "id": "l5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Proportionnel ou non ?",
        "partie": _P[0],
        "enonce": r"Cocher les situations où les deux grandeurs sont proportionnelles.",
        "choix": [r"L'âge d'un arbre et sa hauteur.",
                  r"Le nombre de boîtes de $6$ œufs et le nombre d'œufs.",
                  r"Le nombre de litres de jus achetés, au même prix par litre, et le prix payé.",
                  r"Le prix d'une sortie au cinéma, avec une carte de $3$ euros payée une seule fois puis $6$ euros par film, et le nombre de films.",
                  r"Le nombre de paires de chaussettes et le nombre de chaussettes."],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Des groupes identiques** : chaque boîte a $6$ œufs, chaque paire $2$ chaussettes : $2$ fois plus de boîtes ou de paires donne $2$ fois plus d'œufs ou de chaussettes (figure).
2. **Le même tarif** : au même prix par litre, $3$ fois plus de jus coûte $3$ fois plus cher.
3. **Les contre-exemples** : avec la carte, $1$ film coûte $3 + 6 = 9$ euros et $2$ films $3 + 12 = 15$ euros, pas $18$ ; un arbre deux fois plus âgé n'est pas forcément deux fois plus haut.

::: resultat
Justes : boîtes de $6$ œufs et nombre d'œufs ; litres de jus au même prix et prix payé ; paires de chaussettes et nombre de chaussettes.
:::

::: attention Erreur fréquente
Croire que deux grandeurs qui augmentent ensemble sont toujours proportionnelles : l'âge et la hauteur d'un arbre augmentent ensemble, sans être proportionnels.
:::""",
        "figure_corrige": "l5_corrige",
    },
    # ================================================================ quiz 2 : contre-exemples et unités
    {
        "id": "m1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une part fixe",
        "partie": _P[2],
        "enonce": r"Voici les tarifs d'une salle d'escalade. Le prix total n'est pas proportionnel au nombre de séances.",
        "figure": "m1_enonce",
        "reponse": True,
        "explication": r"""1. **Calculer deux prix** : $1$ séance : $8 + 4 = 12$ euros ; $2$ séances : $8 + 4 + 4 = 16$ euros (figure).
2. **Tester le double** : le nombre de séances double, mais $12 \times 2 = 24$ et le prix n'est que de $16$ euros.
3. **Conclure** : la carte n'est payée qu'une fois ; ce contre-exemple suffit : pas de proportionnalité.

::: resultat
Vrai : le prix total n'est pas proportionnel au nombre de séances.
:::

::: attention Erreur fréquente
Doubler aussi la carte : elle n'est payée qu'une seule fois ; seul le prix des séances double.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Convertir avant de comparer",
        "partie": _P[3],
        "enonce": r"$3$ règles plates identiques, posées bout à bout, mesurent $60$ cm. Combien de ces règles faut-il pour couvrir $3$ m ?",
        "figure": "m2_enonce",
        "choix": [r"$15$ règles", r"$5$ règles", r"$9$ règles", r"$20$ règles"],
        "bonne": 0,
        "explication": r"""1. **La même unité** : $3$ m, c'est $300$ cm (figure).
2. **Combien de fois** : $60 \times 5 = 300$ : $300$ cm, c'est $5$ fois $60$ cm.
3. **Le même lien pour les règles** : $3 \times 5 = 15$ règles.

::: resultat
Il faut $15$ règles.
:::

::: attention Erreur fréquente
Comparer $3$ m et $60$ cm sans convertir : on croirait la longueur demandée plus petite. On écrit d'abord $3$ m en centimètres.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Des fraises au poids",
        "partie": _P[3],
        "enonce": r"$500$ g de fraises coûtent $3$ euros. Le prix est proportionnel à la masse. Remettre dans l'ordre les étapes pour trouver le prix de $2$ kg.",
        "etapes": [r"Nommer les deux grandeurs : la masse de fraises et le prix.",
                   r"Écrire les deux masses dans la même unité : $2$ kg, c'est $2\,000$ g.",
                   r"Chercher combien de fois $500$ g vont dans $2\,000$ g : $500 \times 4 = 2\,000.$",
                   r"Appliquer le même lien au prix : $3 \times 4 = 12$ euros.",
                   r"Vérifier le sens : plus de fraises, donc un prix plus grand que $3$ euros."],
        "explication": r"""1. **Préparer** : on nomme les deux grandeurs, puis on écrit les masses dans la même unité : $2$ kg, c'est $2\,000$ g (figure).
2. **Le lien** : $500 \times 4 = 2\,000$ : la masse est multipliée par $4$.
3. **Calculer et vérifier** : $3 \times 4 = 12$ euros, plus que $3$ euros : le sens est bon.

::: resultat
Nommer les grandeurs ; convertir $2$ kg en grammes ; trouver le lien « fois $4$ » ; calculer $12$ euros ; vérifier le sens.
:::

::: attention Erreur fréquente
Chercher le lien entre $500$ et $2$ sans convertir : les deux masses doivent d'abord être écrites dans la même unité.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un contre-exemple",
        "partie": _P[2],
        "enonce": r"Une boulangerie affiche ces prix. Comme $2$ croissants coûtent le double d'un croissant, le prix est proportionnel au nombre de croissants.",
        "figure": "m4_enonce",
        "reponse": False,
        "explication": r"""1. **Tester un autre cas** : de $1$ à $6$ croissants, on multiplie par $6$ (figure).
2. **Le prix attendu** : s'il y avait proportionnalité, $6$ croissants coûteraient $1 \times 6 = 6$ euros ; or ils coûtent $5$ euros.
3. **Conclure** : ce seul contre-exemple suffit : le prix n'est pas proportionnel au nombre de croissants.

::: resultat
Faux : un seul double réussi ne suffit pas ; $6$ croissants coûtent $5$ euros, et non $6$ euros.
:::

::: attention Erreur fréquente
Vérifier un seul cas puis conclure « oui » : le lien doit marcher dans tous les cas ; un seul cas où il ne marche pas permet de dire « non ».
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Travailler en centimes",
        "partie": _P[3],
        "enonce": r"Au marché, $1{,}5$ kg de raisin coûtent $6{,}30$ euros. Le prix est proportionnel à la masse. Combien coûtent $500$ g de ce raisin ? Répondre en centimes.",
        "nature": "nombre",
        "reponses": ["210"],
        "acceptees": ["210"],
        "refusees": ["1890", "2,1", "630"],
        "placeholder": "nombre de centimes",
        "unite": "centimes",
        "explication": r"""1. **La même unité** : $1{,}5$ kg, c'est $1\,500$ g ; or $500 \times 3 = 1\,500$ : $500$ g, c'est le tiers de $1{,}5$ kg (figure).
2. **En centimes** : $6{,}30$ euros, c'est $630$ centimes ; on divise aussi par $3$ : $630 \div 3 = 210$ centimes.
3. **Vérifier le sens** : $210$ centimes, c'est $2{,}10$ euros ; moins de raisin, donc un prix plus petit que $6{,}30$ euros : le sens est bon.

::: resultat
$500$ g de ce raisin coûtent $210$ centimes, soit $2{,}10$ euros.
:::

::: attention Erreur fréquente
Multiplier par $3$ au lieu de diviser : $500$ g, c'est moins que $1{,}5$ kg, donc le prix doit être plus petit que $630$ centimes, pas $1\,890$ centimes.
:::""",
        "figure_corrige": "m5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et calculer",
        "intro": "Reconnaître deux grandeurs proportionnelles, dire le lien (double, triple, moitié) et l'appliquer à l'autre grandeur.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("l1", "l2", "l3", "l4", "l5")],
    },
    {
        "titre": "Contre-exemples et unités",
        "intro": "Repérer une part fixe ou un contre-exemple, convertir avant de comparer, puis calculer avec les centimes.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
]}
