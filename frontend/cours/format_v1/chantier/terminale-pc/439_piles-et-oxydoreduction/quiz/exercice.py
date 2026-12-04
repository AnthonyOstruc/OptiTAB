# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Piles et oxydoréduction » (notion 439) : une pile étain-argent.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Sn | Sn2+ || Ag+ (0,080 mol/L, 50,0 mL) | Ag ; m(Sn) = 1,20 g ; voltmètre V sur Sn, COM sur Ag : -0,94 V.
Ag+ limitant : x_max = 2,0e-3 mol ; Q = 386 C ; 5,0 mA pendant 2,0 h -> 40 mg d'argent. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une pile étain-argent",
    "intro": "Une épreuve type bac en 8 questions : polarité, équation de fonctionnement, rôle du pont salin, capacité, programme Python et loi de Faraday.",
    "duree": 25,
    "parties": [
        "Oxydants et réducteurs",
        "Constitution et fonctionnement d'une pile",
        "Usure et capacité d'une pile",
    ],
    "contexte": r"""On réalise une pile avec :
- une lame d'étain de masse $m = 1{,}20\ \mathrm{g}$ plongeant dans $50{,}0\ \mathrm{mL}$ d'une solution de sulfate d'étain(II) ;
- une lame d'argent plongeant dans $50{,}0\ \mathrm{mL}$ d'une solution de nitrate d'argent à $0{,}080\ \mathrm{mol\cdot L^{-1}}$ ;
- un pont salin au nitrate de potassium $(\ce{K+}, \ce{NO3-})$.

Un voltmètre, borne V reliée à l'étain et borne COM reliée à l'argent, affiche $-0{,}94\ \mathrm{V}$ (figure).

Données : couples $\ce{Sn^2+}/\ce{Sn}$ et $\ce{Ag+}/\ce{Ag}$ ; $M(\ce{Sn}) = 118{,}7$ et $M(\ce{Ag}) = 107{,}9\ \mathrm{g\cdot mol^{-1}}$ ; $F = 96\,500\ \mathrm{C\cdot mol^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Polarité",
            "partie": "Constitution et fonctionnement d'une pile",
            "enonce": r"Quel est le pôle $+$ de la pile ?",
            "choix": [r"la lame d'argent", r"la lame d'étain", r"la borne V du voltmètre", r"le pont salin"],
            "bonne": 0,
            "explication": r"""L'affichage est négatif : la borne COM est reliée au pôle $+$. La borne COM est sur l'argent.

::: resultat
L'argent est le pôle $+$ ; la tension à vide vaut $0{,}94\ \mathrm{V}$.
:::

::: attention Erreur fréquente
Lire « V » comme « pôle $+$ » sans regarder le signe de l'affichage.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Oxydation de l'étain",
            "partie": "Oxydants et réducteurs",
            "enonce": r"Quand la pile débite, l'étain est oxydé : il cède des électrons.",
            "reponse": True,
            "explication": r"""L'étain est le pôle $-$ (anode) : $\ce{Sn -> Sn^2+ + 2 e-}$. Il joue le rôle de réducteur.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Équation de fonctionnement",
            "partie": "Constitution et fonctionnement d'une pile",
            "enonce": r"L'équation de fonctionnement de la pile est :",
            "choix": [
                r"$\ce{Sn + 2 Ag+ -> Sn^2+ + 2 Ag}$",
                r"$\ce{Sn^2+ + 2 Ag -> Sn + 2 Ag+}$",
                r"$\ce{Sn + Ag+ -> Sn^2+ + Ag}$",
                r"$\ce{Sn + 2 Ag+ + 2 e- -> Sn^2+ + 2 Ag}$",
            ],
            "bonne": 0,
            "explication": r"""Réduction au pôle $+$ : $\ce{Ag+ + e- -> Ag}$, multipliée par $2$ ; oxydation au pôle $-$ : $\ce{Sn -> Sn^2+ + 2 e-}$. On additionne : les électrons disparaissent.

::: resultat
$\ce{Sn + 2 Ag+ -> Sn^2+ + 2 Ag}$ ; charge $+2$ de chaque côté.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ : la charge ne serait pas conservée ($+1$ à gauche, $+2$ à droite).
:::""",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Porteurs de charge",
            "partie": "Constitution et fonctionnement d'une pile",
            "enonce": r"La pile débite dans une résistance. Associer chaque élément à son comportement.",
            "gauche": [r"Électrons du circuit", r"Ions $\ce{NO3-}$ du pont salin", r"Ions $\ce{K+}$ du pont salin", r"Lame d'argent"],
            "droite": [r"de l'étain vers l'argent, dans le fil", r"vers le bécher de l'étain", r"vers le bécher de l'argent", r"elle s'épaissit"],
            "explication": r"""Les électrons vont du pôle $-$ au pôle $+$. Dans le bécher de l'étain apparaissent des ions $\ce{Sn^2+}$ : des anions $\ce{NO3-}$ y entrent. Dans celui de l'argent, des ions $\ce{Ag+}$ disparaissent : des cations $\ce{K+}$ les remplacent. L'argent se dépose sur la lame.

::: resultat
Étain vers argent ; $\ce{NO3-}$ vers l'étain ; $\ce{K+}$ vers l'argent ; dépôt d'argent.
:::

::: attention Erreur fréquente
Envoyer les anions vers le pôle $+$ : dans les solutions, ils vont vers l'anode (pôle $-$).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Capacité",
            "partie": "Usure et capacité d'une pile",
            "enonce": r"Calculer la capacité de la pile, en coulombs.",
            "nature": "nombre",
            "reponses": ["386"],
            "placeholder": "un nombre",
            "tolerance": 3,
            "acceptees": ["386", "2*0,002*96500", "3,86*10^2"],
            "refusees": ["772", "193", "1951", "975"],
            "explication": r"""$n(\ce{Sn}) = \dfrac{1{,}20}{118{,}7} \approx 1{,}01 \times 10^{-2}\ \mathrm{mol}$ et $n(\ce{Ag+}) = 0{,}080 \times 0{,}0500 = 4{,}0 \times 10^{-3}\ \mathrm{mol}$.

Quotients : $\dfrac{1{,}01 \times 10^{-2}}{1}$ et $\dfrac{4{,}0 \times 10^{-3}}{2} = 2{,}0 \times 10^{-3}$ : $\ce{Ag+}$ est limitant, $x_{\max} = 2{,}0 \times 10^{-3}\ \mathrm{mol}$.

$$Q = 2 \times 2{,}0 \times 10^{-3} \times 96\,500$$

::: resultat
$Q \approx 386\ \mathrm{C}$.
:::

::: attention Erreur fréquente
Prendre l'étain comme limitant parce que sa quantité est plus grande en grammes : on compare les quotients $\frac{n_\mathrm{i}}{\nu}$.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Capacité avec Python",
            "partie": "Usure et capacité d'une pile",
            "enonce": r"""La pile débite $5{,}0\ \mathrm{mA}$. Qu'affiche le programme ?

```python
F = 96500
def capacite(reactifs, n):
    x = min(q / a for q, a in reactifs)
    return n * x * F
Q = capacite([(1.20 / 118.7, 1),
              (0.080 * 0.0500, 2)], 2)
print(round(Q), round(Q / 3600, 2),
      round(Q / 0.0050 / 3600, 1))
```""",
            "choix": [r"`386 0.11 21.4`", r"`1951 0.54 108.4`", r"`772 0.21 42.9`", r"`193 0.05 10.7`"],
            "bonne": 0,
            "explication": r"""`min` choisit le plus petit quotient (réactif limitant) : $2{,}0 \times 10^{-3}$. Puis $Q = 2 \times 2{,}0 \times 10^{-3} \times 96\,500 = 386\ \mathrm{C}$, soit $0{,}11\ \mathrm{A\cdot h}$, et $\Delta t = \dfrac{386}{0{,}0050} \approx 7{,}7 \times 10^{4}\ \mathrm{s} \approx 21{,}4\ \mathrm{h}$.

::: resultat
Le programme affiche `386 0.11 21.4`.
:::

::: attention Erreur fréquente
Oublier de diviser la quantité d'ions argent par leur coefficient $2$ : on obtiendrait $772\ \mathrm{C}$.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Loi de Faraday",
            "partie": "Usure et capacité d'une pile",
            "enonce": r"La pile débite $5{,}0\ \mathrm{mA}$ pendant $2{,}0\ \mathrm{h}$. Quelle masse d'argent s'est déposée, en milligrammes ?",
            "nature": "nombre",
            "reponses": ["40.3"],
            "placeholder": "un nombre",
            "tolerance": 1,
            "acceptees": ["40", "40,3"],
            "refusees": ["20", "80", "0,04", "403"],
            "explication": r"""$Q = 5{,}0 \times 10^{-3} \times 7\,200 = 36\ \mathrm{C}$ ; $n(\mathrm{e^-}) = \dfrac{36}{96\,500} \approx 3{,}73 \times 10^{-4}\ \mathrm{mol}$.

Un électron par ion argent réduit : $n(\ce{Ag}) = 3{,}73 \times 10^{-4}\ \mathrm{mol}$.

$$m = 3{,}73 \times 10^{-4} \times 107{,}9$$

::: resultat
$m \approx 4{,}0 \times 10^{-2}\ \mathrm{g}$, soit environ $40\ \mathrm{mg}$.
:::

::: attention Erreur fréquente
Diviser par $2$ comme pour le cuivre : $\ce{Ag+}$ ne capte qu'**un** électron.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Usure et énergie",
            "partie": "Usure et capacité d'une pile",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"La pile cesse de débiter quand les ions $\ce{Ag+}$ sont épuisés.",
                r"L'énergie qu'elle peut fournir vaut environ $386 \times 0{,}94 \approx 3{,}6 \times 10^{2}\ \mathrm{J}$.",
                r"Doubler la masse d'étain doublerait la capacité.",
                r"Pendant le fonctionnement, le quotient de réaction augmente.",
                r"La tension reste exactement constante jusqu'à l'usure complète.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- $\ce{Ag+}$ est le réactif limitant.
- $E = Q \times U$ (en prenant la tension à vide comme ordre de grandeur).
- Faux : l'étain est en excès ; il faudrait plus d'ions argent.
- Les produits ($\ce{Sn^2+}$) apparaissent, le réactif $\ce{Ag+}$ disparaît : $Q_\mathrm{r} = \dfrac{[\ce{Sn^2+}]}{[\ce{Ag+}]^2}$ augmente.
- Faux : elle diminue lentement, puis chute.

::: resultat
Vraies : l'épuisement des ions argent, l'énergie de $3{,}6 \times 10^{2}\ \mathrm{J}$, et la hausse de $Q_\mathrm{r}$.
:::""",
        },
    ],
}
