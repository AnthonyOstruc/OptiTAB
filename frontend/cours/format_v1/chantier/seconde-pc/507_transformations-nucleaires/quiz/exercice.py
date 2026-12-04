# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Transformations nucléaires » (physique-chimie Seconde, notion 507).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le générateur au plutonium 238 du rover Perseverance : isotopes 238 et 239 ; radioactivité spontanée ; équation
Pu 238 → U 234 + He 4 ; fission U 235 + n → Rb 93 + Cs 141 + 2 n ; 2 000 W / 9,0e-13 J → 2,2e15 désintégrations par
seconde ; chaîne énergétique (rendement 5,5 % → 110 W) ; physique, chimique ou nucléaire (PuO2, glace carbonique,
MOXIE) ; programme Python de la chaîne Pu 238 → U 234 → Th 230 → Ra 226. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le noyau et les isotopes",
    "Les transformations nucléaires",
    "La fission et la fusion",
    "L’énergie des transformations nucléaires",
    "Physique, chimique ou nucléaire ?",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le générateur d'un rover martien",
    "intro": "Une épreuve en 8 questions : isotopes, désintégration, fission, énergie libérée, chaîne énergétique, nature des transformations et un programme Python.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""Le rover Perseverance explore la planète Mars depuis 2021. Il est alimenté par un générateur qui contient près de $5$ kg de dioxyde de plutonium $\mathrm{PuO_2}$ ; ce plutonium est du plutonium 238, ${}^{238}_{94}\text{Pu}$. Ce noyau se désintègre spontanément en émettant un noyau d'hélium ${}^{4}_{2}\text{He}$ (figure) ; chaque désintégration libère $9{,}0 \times 10^{-13}$ J.

Le générateur dégage ainsi une puissance thermique d'environ $2\,000$ W. Des thermocouples, sans aucune pièce mobile, convertissent directement une partie de cette énergie thermique en énergie électrique, avec un rendement de $5{,}5$ %.

Données : nombres de charge : radium $88$ ; thorium $90$ ; uranium $92$ ; neptunium $93$ ; plutonium $94$ ; curium $96$. Une puissance de $1$ W correspond à $1$ J libéré par seconde.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Plutonium 238 et plutonium 239",
            "partie": _I,
            "enonce": r"Certains réacteurs utilisent du plutonium 239, ${}^{239}_{94}\text{Pu}$. Le plutonium 238 et le plutonium 239 sont :",
            "choix": [
                "des isotopes : même nombre de protons, nombres de neutrons différents",
                "des isotopes : même nombre de neutrons, nombres de protons différents",
                "deux éléments différents, puisque leurs nombres de masse diffèrent",
                "deux noyaux identiques, puisqu'ils portent le même nom",
            ],
            "bonne": 0,
            "explication": r"""1. **Lire les nombres de charge** : ${}^{238}_{94}\text{Pu}$ et ${}^{239}_{94}\text{Pu}$ ont tous deux $Z = 94$ protons (figure).
2. **Compter les neutrons** : $238 - 94 = 144$ et $239 - 94 = 145$ : les nombres de neutrons diffèrent.
3. **Conclure** : même $Z$ et $A$ différents : ce sont deux isotopes de l'élément plutonium.

::: resultat
Des isotopes : même nombre de protons ($94$), nombres de neutrons différents ($144$ et $145$).
:::

::: attention Erreur fréquente
Croire que deux noyaux de nombres de masse différents appartiennent à deux éléments différents : c'est le nombre de protons $Z$ qui fixe l'élément.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Spontanée ou provoquée ?",
            "partie": _II,
            "enonce": r"Pour que le plutonium 238 du générateur se désintègre, il faut déclencher chaque désintégration en envoyant un neutron sur le noyau.",
            "reponse": False,
            "explication": r"""1. **La radioactivité** : un noyau instable se transforme de lui-même, sans intervention extérieure : c'est une transformation spontanée (figure).
2. **Les transformations provoquées** : la fission, déclenchée par un neutron, et la fusion, qui exige des millions de degrés.
3. **Conclure** : le générateur n'a besoin d'aucun déclenchement ; le plutonium 238 se désintègre en permanence.

::: resultat
Faux : la désintégration du plutonium 238 est spontanée ; aucun neutron n'est nécessaire.
:::

::: attention Erreur fréquente
Confondre radioactivité et fission : seule la fission est provoquée par un neutron ; une désintégration radioactive se produit d'elle-même.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le noyau formé",
            "partie": _II,
            "enonce": r"Le plutonium 238 se désintègre selon ${}^{238}_{94}\text{Pu} \rightarrow {}^{A}_{Z}\text{X} + {}^{4}_{2}\text{He}$. Le noyau formé est :",
            "choix": [
                r"${}^{234}_{92}\text{U}$, de l'uranium 234",
                r"${}^{234}_{94}\text{Pu}$, du plutonium 234",
                r"${}^{242}_{96}\text{Cm}$, du curium 242",
                r"${}^{234}_{96}\text{Cm}$, du curium 234",
            ],
            "bonne": 0,
            "explication": r"""1. **Le nombre de masse** : $238 = A + 4$, donc $A = 234$ (figure).
2. **Le nombre de charge** : $94 = Z + 2$, donc $Z = 92$.
3. **Identifier** : $Z = 92$ est le nombre de charge de l'uranium : le noyau formé est ${}^{234}_{92}\text{U}$.

::: resultat
Le noyau formé est l'uranium 234, ${}^{234}_{92}\text{U}$.
:::

::: attention Erreur fréquente
Additionner au lieu de soustraire : on trouverait ${}^{242}_{96}\text{Cm}$ ; ce sont le noyau formé et le noyau d'hélium qui, ensemble, ont autant de nucléons et de protons que le plutonium.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La fission dans un réacteur",
            "partie": _III,
            "enonce": r"""Le plutonium 238 est fabriqué dans des réacteurs nucléaires, dont l'énergie provient de fissions de l'uranium 235 comme :
$$ {}^{235}_{92}\text{U} + {}^{1}_{0}\text{n} \rightarrow $$
$$ {}^{93}_{37}\text{Rb} + {}^{141}_{55}\text{Cs} + x\,{}^{1}_{0}\text{n} $$
Déterminer le nombre $x$ de neutrons libérés.""",
            "nature": "nombre",
            "reponses": ["2"],
            "acceptees": ["2"],
            "refusees": ["3", "1", "0"],
            "tolerance": 0,
            "unite": "",
            "placeholder": "nombre de neutrons",
            "explication": r"""1. **Le nombre de masse avant** : $235 + 1 = 236$.
2. **Le nombre de masse après** : $93 + 141 + x \times 1 = 234 + x$ ; la conservation donne $236 = 234 + x$, donc $x = 2$ (figure).
3. **Contrôler avec $Z$** : $92 + 0 = 92$ et $37 + 55 + 2 \times 0 = 92$ : le nombre de charge est bien conservé.

::: resultat
$x = 2$ : cette fission libère deux neutrons.
:::

::: attention Erreur fréquente
Oublier le neutron qui provoque la fission : $235 = 234 + x$ donnerait $x = 1$ ; ce neutron compte parmi les réactifs.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Des désintégrations innombrables",
            "partie": _IV,
            "enonce": r"Calculer le nombre de désintégrations qui se produisent chaque seconde dans le générateur.",
            "nature": "nombre",
            "reponses": ["2,2×10^15"],
            "acceptees": ["2,2×10^15", "2,22×10^15"],
            "refusees": ["4,5×10^-16", "1,8×10^-9", "2,2×10^12"],
            "tolerance": 3e13,
            "unite": "par s",
            "placeholder": "nombre",
            "explication": r"""1. **L'énergie libérée chaque seconde** : une puissance de $2\,000$ W, c'est $2\,000$ J libérés chaque seconde.
2. **Diviser par l'énergie d'une désintégration** : $\dfrac{2\,000}{9{,}0 \times 10^{-13}} \approx 2{,}2 \times 10^{15}$ (figure).
3. **Interpréter** : plus d'un million de milliards de désintégrations par seconde ; chacune libère très peu d'énergie, mais elles sont innombrables.

::: resultat
Environ $2{,}2 \times 10^{15}$ désintégrations par seconde.
:::

::: attention Erreur fréquente
Diviser l'énergie d'une désintégration par la puissance : $\dfrac{9{,}0 \times 10^{-13}}{2\,000} = 4{,}5 \times 10^{-16}$, moins d'une désintégration par seconde : un résultat absurde.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La chaîne énergétique du générateur",
            "partie": _IV,
            "enonce": r"Cocher les affirmations vraies sur le générateur du rover.",
            "choix": [
                "L'énergie libérée par les désintégrations devient d'abord de l'énergie thermique.",
                "Comme dans une centrale nucléaire, une turbine et un alternateur produisent l'électricité.",
                "Le générateur fournit une puissance électrique d'environ $110$ W.",
                "On peut arrêter les désintégrations en enfonçant des barres de contrôle.",
                "Le générateur fonctionne aussi la nuit et pendant les tempêtes de poussière.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La chaîne énergétique** : l'énergie libérée par les désintégrations devient de l'énergie thermique (vrai) ; les thermocouples en convertissent directement une partie en énergie électrique, sans turbine ni alternateur (faux pour la turbine) (figure).
2. **La puissance électrique** : $2\,000 \times 0{,}055 = 110$ W (vrai) ; le reste, $1\,890$ W, est perdu sous forme thermique.
3. **Une désintégration spontanée** : rien ne l'arrête ; les barres de contrôle n'agissent que sur les fissions, provoquées par des neutrons (faux) ; le générateur fonctionne donc sans Soleil, la nuit comme sous la poussière (vrai).

::: resultat
Vraies : l'énergie libérée devient d'abord thermique ; le générateur fournit environ $110$ W électriques ; il fonctionne aussi la nuit et pendant les tempêtes de poussière.
:::

::: attention Erreur fréquente
Croire que l'on peut piloter une désintégration comme une réaction en chaîne : la radioactivité est spontanée, rien ne l'accélère ni ne l'arrête.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Physique, chimique ou nucléaire ?",
            "partie": _V,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                "La désintégration du plutonium 238 est une transformation nucléaire.",
                r"La formation du dioxyde de plutonium $\mathrm{PuO_2}$, à partir de plutonium et de dioxygène, est une transformation nucléaire.",
                "Au printemps martien, la glace de dioxyde de carbone se sublime : c'est une transformation physique.",
                r"L'instrument MOXIE du rover produit du dioxygène à partir du dioxyde de carbone de l'atmosphère, $\mathrm{2\,CO_2 \rightarrow 2\,CO + O_2}$ : c'est une transformation chimique.",
                "Au cours d'une transformation chimique, les noyaux des atomes sont modifiés.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **La désintégration** : le plutonium devient de l'uranium, un nouvel élément : transformation nucléaire (vrai) (figure).
2. **Le dioxyde de plutonium et MOXIE** : $\mathrm{Pu + O_2 \rightarrow PuO_2}$ et $\mathrm{2\,CO_2 \rightarrow 2\,CO + O_2}$ forment de nouvelles espèces avec les mêmes éléments : ce sont des transformations chimiques (vrai pour MOXIE, faux pour « nucléaire »).
3. **La sublimation** : la glace de dioxyde de carbone devient du dioxyde de carbone gazeux, la même espèce : transformation physique (vrai) ; dans une transformation chimique, les noyaux ne changent jamais (faux).

::: resultat
Vraies : la désintégration du plutonium 238 est nucléaire ; la sublimation de la glace de dioxyde de carbone est physique ; la production de dioxygène par MOXIE est chimique.
:::

::: attention Erreur fréquente
Classer « nucléaire » toute transformation où intervient un élément radioactif : la formation de $\mathrm{PuO_2}$ ne modifie aucun noyau, elle est chimique.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une chaîne de désintégrations en Python",
            "partie": _II,
            "enonce": r"""Le noyau formé se désintègre à son tour, et ainsi de suite, en émettant chaque fois un noyau d'hélium. Le programme suivant calcule les noyaux successifs.

```python
A, Z = 238, 94
for i in range(3):
    A, Z = A - 4, Z - 2
    print(A, Z)
```

Cocher les affirmations vraies.""",
            "choix": [
                "Chaque tour de boucle modélise l'émission d'un noyau d'hélium 4.",
                "La première ligne affichée est `234 92`, celle de l'uranium 234.",
                "Le programme affiche quatre lignes.",
                "Les noyaux affichés sont des isotopes du plutonium.",
                "Pour modéliser l'émission d'un électron, il faudrait écrire `A, Z = A, Z + 1`.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Une boucle de trois tours** : à chaque tour, $A$ diminue de $4$ et $Z$ de $2$ : c'est l'émission d'un noyau d'hélium ${}^{4}_{2}\text{He}$ (vrai) ; trois lignes s'affichent, pas quatre (faux) (figure).
2. **Les affichages** : `234 92` (uranium 234, vrai), `230 90` (thorium 230), `226 88` (radium 226) ; $Z$ change à chaque ligne : ce ne sont pas des isotopes du plutonium (faux).
3. **Un électron émis** : $A$ ne change pas et $Z$ augmente de $1$, puisque $Z_{\text{avant}} = Z_{\text{formé}} + (-1)$ ; il faudrait écrire `A, Z = A, Z + 1` (vrai).

::: resultat
Vraies : chaque tour modélise l'émission d'un noyau d'hélium 4 ; la première ligne est `234 92`, celle de l'uranium 234 ; pour un électron, il faudrait écrire `A, Z = A, Z + 1`.
:::

::: attention Erreur fréquente
Croire que les noyaux successifs restent du plutonium : dès que $Z$ change, l'élément change.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
