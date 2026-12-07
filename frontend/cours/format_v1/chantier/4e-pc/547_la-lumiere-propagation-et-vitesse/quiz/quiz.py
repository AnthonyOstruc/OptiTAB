# -*- coding: utf-8 -*-
r"""Quiz du chapitre « La lumière : propagation et vitesse » (PC 4e, notion 547).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (source primaire et objets diffusants, rayons fléchés de la source vers l'œil, visée,
ombre construite avec les rayons tangents, trajets de la lumière, spectre ; réponses en vert, énoncés sans réponse).
Parties = les six sections de contenu du cours ; la section VII « Les erreurs à éviter » récapitule les pièges des
parties I à VI : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (voir, propagation), _P[2:4] (vitesse, année-lumière), _P[4:6] (invisible, dangers).
Données différentes du cours (livre, Lune 384 000 km, Soleil 150 millions de km, Proxima 4,2 a.l., Andromède,
Sirius) et des exercices (lampe éteinte, cartons, laser dans la fumée, laser Terre – Lune 2,56 s, Mars 225 millions
de km, sécurité du laser, ultraviolets du Soleil) : guirlande, pomme d'Inès, piquets du jardinier, rayon de soleil
dans une chambre poussiéreuse, Vénus 108 millions de km, éclair à 3 km, Rigel 860 a.l., Altaïr 17 a.l., lampe
chauffante, pointeur laser dans la cour, plage de Mehdi, soirée d'astronomie de Lina (Jupiter 630 millions de km,
Saturne 1 h 20 min, Arcturus 37 a.l., galaxie du Triangle 2,7 millions d'a.l.).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_547", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 547,
    "titre": "La lumière : propagation et vitesse",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : voir un objet, propagation rectiligne
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La guirlande",
        "partie": _P[0],
        "enonce": r"Parmi ces objets, lequel est une source primaire de lumière ?",
        "choix": [
            r"Une guirlande lumineuse allumée.",
            r"La planète Vénus, très brillante dans le ciel du soir.",
            r"Un panneau routier qui brille dans les phares d’une voiture.",
            r"Une feuille de papier blanc posée au soleil.",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : une source primaire produit elle-même la lumière qu’elle émet ; un objet diffusant renvoie la lumière qu’il reçoit (figure).
2. **Les objets diffusants** : Vénus est éclairée par le Soleil, le panneau par les phares, la feuille par le Soleil : aucun ne produit de lumière.
3. **La source primaire** : la guirlande allumée produit sa propre lumière.

::: resultat
La guirlande lumineuse allumée.
:::

::: attention Erreur fréquente
Prendre un objet très brillant pour une source primaire : Vénus et le panneau brillent parce qu’ils renvoient la lumière qu’ils reçoivent.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La pomme sur la table",
        "partie": _P[0],
        "enonce": r"Dans une cuisine éclairée par un plafonnier, Inès voit une pomme posée sur la table. C’est la lumière renvoyée par la pomme qui, en entrant dans ses yeux, lui permet de la voir.",
        "reponse": True,
        "explication": r"""1. **La source** : le plafonnier allumé, source primaire, éclaire la pomme (figure).
2. **L’objet diffusant** : la pomme renvoie dans toutes les directions une partie de la lumière qu’elle reçoit.
3. **Voir la pomme** : une partie de cette lumière entre dans les yeux d’Inès : l’affirmation est vraie.

::: resultat
Vrai.
:::

::: attention Erreur fréquente
Croire que les yeux envoient quelque chose vers l’objet : c’est la lumière venant de l’objet qui entre dans l’œil.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Les piquets du jardinier",
        "partie": _P[1],
        "enonce": r"Un jardinier plante trois piquets. Il se place derrière le premier, ferme un œil et vise : il ne voit que le premier piquet, qui cache les deux autres (figure). Que peut-il en conclure ?",
        "figure": "a3_enonce",
        "choix": [
            r"Les trois piquets sont alignés avec son œil, car la lumière se propage en ligne droite.",
            r"Les piquets sont mal alignés : la lumière des deux derniers contourne le premier.",
            r"Le premier piquet produit plus de lumière que les deux autres.",
            r"Il faudrait ouvrir les deux yeux pour voir les trois piquets.",
        ],
        "bonne": 0,
        "explication": r"""1. **La propagation** : la lumière renvoyée par chaque piquet se propage en ligne droite (figure).
2. **Les piquets cachés** : la lumière des deux derniers piquets, qui irait en ligne droite vers l’œil, est arrêtée par le premier piquet, opaque : ils sont donc sur la droite qui va du premier piquet à l’œil.
3. **La conclusion** : l’œil et les trois piquets sont sur une même droite : les piquets sont alignés.

::: resultat
Les piquets sont alignés avec son œil.
:::

::: attention Erreur fréquente
Penser que la lumière contourne un objet opaque : elle va en ligne droite et s’arrête sur le premier piquet.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L’ombre du ballon",
        "partie": _P[1],
        "enonce": r"Une lampe éclaire un ballon placé devant un mur. Remettre dans l’ordre les étapes pour construire l’ombre portée du ballon sur le mur.",
        "etapes": [
            r"Repérer la lampe, le ballon opaque et le mur.",
            r"Tracer, depuis la lampe, les deux rayons qui frôlent les bords du ballon.",
            r"Prolonger ces rayons en ligne droite jusqu’au mur.",
            r"Colorier sur le mur la zone située entre ces deux rayons : c’est l’ombre portée.",
        ],
        "explication": r"""1. **La situation** : la lampe est la source ; le ballon, opaque, arrête la lumière (figure).
2. **Les rayons limites** : les rayons qui frôlent les bords du ballon partent de la lampe et vont en ligne droite jusqu’au mur.
3. **L’ombre portée** : entre ces deux rayons, aucune lumière n’atteint le mur : c’est l’ombre portée ; la face du ballon non éclairée est son ombre propre.

::: resultat
Repérer → tracer les rayons qui frôlent le ballon → les prolonger jusqu’au mur → colorier l’ombre portée.
:::

::: attention Erreur fréquente
Tracer les rayons depuis le mur ou depuis l’œil : ils partent de la source de lumière.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le rayon de soleil dans la chambre",
        "partie": _P[1],
        "enonce": r"Le matin, la lumière du Soleil entre par la fente d’un volet dans une chambre poussiéreuse : on voit nettement le faisceau jusqu’au sol (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"On voit le faisceau parce que les poussières diffusent un peu de sa lumière vers nos yeux.",
            r"Dans un air parfaitement pur, on verrait le faisceau aussi bien.",
            r"Le faisceau est rectiligne, car l’air de la chambre est transparent et homogène.",
            r"Sur un schéma, on le représente par des rayons : des droites fléchées dans le sens de propagation.",
            r"Sur un schéma, les flèches des rayons vont du sol de la chambre vers la fente du volet.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Voir un faisceau** : dans un air pur, un faisceau ne se voit pas de côté ; les poussières renvoient un peu de sa lumière vers nos yeux (figure).
2. **La propagation** : dans l’air, milieu transparent et homogène, la lumière va en ligne droite : le faisceau est rectiligne.
3. **Le modèle** : on représente le trajet de la lumière par des rayons, droites fléchées qui partent du Soleil, passent par la fente et vont vers le sol.

::: resultat
Vraies : les poussières diffusent la lumière ; le faisceau est rectiligne ; rayons = droites fléchées dans le sens de propagation.
:::

::: attention Erreur fréquente
Orienter les flèches vers la source : la lumière va de la source, ici le Soleil, vers les objets qu’elle éclaire.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : vitesse de la lumière, année-lumière
    {
        "id": "b1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Les relations",
        "partie": _P[2],
        "enonce": r"Associer chaque question à la relation ou à la valeur qui permet d’y répondre.",
        "gauche": [
            r"Quelle distance la lumière parcourt-elle pendant une durée donnée ?",
            r"Combien de temps la lumière met-elle pour parcourir une distance donnée ?",
            r"À quelle vitesse va un signal qui parcourt une distance connue en une durée connue ?",
            r"À quelle vitesse la lumière se propage-t-elle dans le vide ?",
        ],
        "droite": [
            r"$d = v \times t$",
            r"$t = d \div v$",
            r"$v = d \div t$",
            r"Environ $300~000$ km/s",
        ],
        "explication": r"""1. **La relation de base** : la distance parcourue est le produit de la vitesse par la durée : $d = v \times t$ (figure).
2. **Ses deux autres formes** : pour une durée, $t = d \div v$ ; pour une vitesse, $v = d \div t$.
3. **La valeur à connaître** : dans le vide et dans l’air, la lumière va à environ $300~000$ km/s, soit $3 \times 10^{8}$ m/s.

::: resultat
Distance → $d = v \times t$ ; durée → $t = d \div v$ ; vitesse d’un signal → $v = d \div t$ ; lumière dans le vide → $300~000$ km/s.
:::

::: attention Erreur fréquente
Écrire $t = v \div d$ : pour obtenir une durée, on divise la distance par la vitesse.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Du Soleil à Vénus",
        "partie": _P[2],
        "enonce": r"Vénus est à environ $108$ millions de km du Soleil (figure). Combien de secondes la lumière du Soleil met-elle pour atteindre Vénus ?",
        "figure": "b2_enonce",
        "nature": "nombre",
        "reponses": ["360"],
        "placeholder": "durée en s",
        "acceptees": ["360"],
        "refusees": ["6", "0,0028", "360000", "32400000000000"],
        "explication": r"""1. **La relation** : $t = d \div v$, avec $d$ en km et $v$ en km/s (figure).
2. **La distance** : $108$ millions de km $= 108~000~000$ km.
3. **Le calcul** : $t = 108~000~000 \div 300~000 = 360$ s, soit $6$ min.

::: resultat
$t = 360$ s ($6$ min)
:::

::: attention Erreur fréquente
Multiplier la distance par la vitesse : pour obtenir une durée, on divise la distance par la vitesse.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "L’éclair",
        "partie": _P[2],
        "enonce": r"La foudre tombe sur un paratonnerre situé à $3$ km de Nina. Combien de temps la lumière de l’éclair met-elle pour lui parvenir ?",
        "choix": [
            r"$0{,}000~01$ s",
            r"$0{,}01$ s",
            r"$100~000$ s",
            r"$900~000$ s",
        ],
        "bonne": 0,
        "explication": r"""1. **La relation** : $t = d \div v$, avec la distance en km puisque $v = 300~000$ km/s (figure).
2. **Le calcul** : $t = 3 \div 300~000 = 0{,}000~01$ s, soit $10^{-5}$ s : un cent-millième de seconde.
3. **La comparaison** : le son du tonnerre, à $340$ m/s, met environ $3~000 \div 340 \approx 9$ s : on voit l’éclair bien avant d’entendre le tonnerre.

::: resultat
$t = 0{,}000~01$ s $= 10^{-5}$ s
:::

::: attention Erreur fréquente
Diviser $3~000$ m par $300~000$ km/s ($0{,}01$ s) : des mètres ne se divisent pas par des kilomètres par seconde.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "L’étoile Rigel",
        "partie": _P[3],
        "enonce": r"L’étoile Rigel est à environ $860$ années-lumière de la Terre. Ce nombre indique que Rigel existe depuis $860$ ans.",
        "reponse": False,
        "explication": r"""1. **La définition** : l’année-lumière est une unité de distance : la distance parcourue par la lumière en une année (figure).
2. **Ce que signifie $860$ a.l.** : la lumière de Rigel met $860$ ans pour nous parvenir ; celle reçue aujourd’hui est partie il y a $860$ ans.
3. **La conclusion** : ce nombre donne une distance, pas l’âge de l’étoile : l’affirmation est fausse.

::: resultat
Faux : $860$ a.l. est une distance.
:::

::: attention Erreur fréquente
Prendre l’année-lumière pour une durée : malgré son nom, c’est une unité de distance.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’étoile Altaïr",
        "partie": _P[3],
        "enonce": r"L’étoile Altaïr est à environ $17$ années-lumière de la Terre (figure). On prend $1$ a.l. $\approx 9{,}46 \times 10^{12}$ km. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Si Altaïr s’éteignait aujourd’hui, on cesserait de la voir dès ce soir.",
            r"La lumière d’Altaïr reçue ce soir est partie il y a environ $17$ ans.",
            r"Altaïr est à environ $1{,}6 \times 10^{14}$ km de la Terre.",
            r"La lumière d’Altaïr met $17$ secondes pour nous parvenir.",
            r"Altaïr est plus loin de nous que Proxima du Centaure, à $4{,}2$ a.l.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le trajet de la lumière** : à $17$ a.l., la lumière d’Altaïr met $17$ ans pour arriver : celle reçue ce soir est partie il y a $17$ ans, et une extinction ne serait vue que $17$ ans plus tard (figure).
2. **La distance en km** : $d \approx 17 \times 9{,}46 \times 10^{12} \approx 160{,}8 \times 10^{12}$ km, soit environ $1{,}6 \times 10^{14}$ km.
3. **La comparaison** : $17$ a.l. $> 4{,}2$ a.l. : Altaïr est plus loin que Proxima du Centaure.

::: resultat
Vraies : lumière partie il y a $17$ ans ; environ $1{,}6 \times 10^{14}$ km ; plus loin que Proxima.
:::

::: attention Erreur fréquente
Croire que la lumière des étoiles arrive en quelques secondes : à $17$ a.l., elle voyage pendant $17$ années.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : lumières invisibles, dangers
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Où sont les infrarouges ?",
        "partie": _P[4],
        "enonce": r"Dans le spectre de la lumière, où se situent les infrarouges ?",
        "choix": [
            r"Au-delà du rouge ; ils sont invisibles.",
            r"Au-delà du violet ; ils sont invisibles.",
            r"Entre le vert et le jaune ; ils sont visibles.",
            r"Au-delà du rouge ; on les voit en rouge foncé.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le spectre** : la lumière visible va du violet au rouge ; elle n’est qu’une partie des rayonnements (figure).
2. **Les infrarouges** : ils se situent au-delà du rouge ; les ultraviolets, eux, au-delà du violet.
3. **La visibilité** : l’œil ne perçoit ni les uns ni les autres : les infrarouges sont invisibles, on ne les voit pas en rouge.

::: resultat
Au-delà du rouge ; ils sont invisibles.
:::

::: attention Erreur fréquente
Confondre infrarouges et ultraviolets : les infrarouges sont du côté du rouge, les ultraviolets du côté du violet.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les rayonnements du Soleil",
        "partie": _P[4],
        "enonce": r"La lumière visible, du violet au rouge, représente la totalité des rayonnements émis par le Soleil.",
        "reponse": False,
        "explication": r"""1. **Le Soleil** : il émet de la lumière visible, mais aussi des rayonnements invisibles (figure).
2. **De part et d’autre du visible** : des ultraviolets, au-delà du violet, et des infrarouges, au-delà du rouge.
3. **La conclusion** : la lumière visible n’est qu’une partie des rayonnements du Soleil : l’affirmation est fausse.

::: resultat
Faux : le Soleil émet aussi des ultraviolets et des infrarouges.
:::

::: attention Erreur fréquente
Croire que ce que l’œil ne voit pas n’existe pas : les infrarouges et les ultraviolets sont invisibles, mais bien réels.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quel rayonnement ?",
        "partie": _P[4],
        "enonce": r"Associer chaque situation au rayonnement qu’elle met en jeu.",
        "gauche": [
            r"Une lampe chauffante de salle de bain réchauffe la peau.",
            r"Une lampe spéciale fait briller l’encre de sécurité d’un billet de banque.",
            r"Un arc-en-ciel montre des couleurs, du violet au rouge.",
            r"Un poste de radio capte les émissions d’un émetteur lointain.",
        ],
        "droite": [
            r"Les infrarouges",
            r"Les ultraviolets",
            r"La lumière visible",
            r"Les ondes radio",
        ],
        "explication": r"""1. **Les infrarouges** : ils sont émis par les objets chauds et transportent de la chaleur : c’est le cas de la lampe chauffante (figure).
2. **Les ultraviolets** : une lampe à ultraviolets fait briller les encres invisibles imprimées sur les billets.
3. **Le visible et la radio** : l’arc-en-ciel étale la lumière visible du violet au rouge ; un poste de radio capte des ondes radio, qui se propagent elles aussi à environ $300~000$ km/s.

::: resultat
Lampe chauffante → infrarouges ; encre du billet → ultraviolets ; arc-en-ciel → lumière visible ; radio → ondes radio.
:::

::: attention Erreur fréquente
Associer la lampe chauffante à la lumière visible : ce qui réchauffe la peau, ce sont surtout les infrarouges, invisibles.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le pointeur laser",
        "partie": _P[5],
        "enonce": r"Dans la cour, un élève s’amuse avec un pointeur laser. Pourquoi ne doit-il jamais diriger le faisceau vers les yeux de quelqu’un ?",
        "choix": [
            r"Le faisceau, très concentré, peut brûler la rétine, parfois sans douleur.",
            r"Le faisceau est sans danger : il éblouit seulement un instant.",
            r"Le laser n’est dangereux que si on voit son faisceau dans la fumée.",
            r"Seuls les lasers rouges sont dangereux.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le faisceau laser** : toute sa lumière est concentrée dans un faisceau très étroit (figure).
2. **Dans l’œil** : cette lumière arrive sur la rétine, au fond de l’œil, et peut la brûler sans que l’on ressente de douleur.
3. **La consigne** : ne jamais diriger un laser vers les yeux de quelqu’un, quelle que soit sa couleur.

::: resultat
Le faisceau peut brûler la rétine.
:::

::: attention Erreur fréquente
Penser qu’un laser est sans danger parce qu’il ne fait pas mal : la brûlure de la rétine peut être indolore et définitive.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une journée à la plage",
        "partie": _P[5],
        "enonce": r"Mehdi passe une journée à la plage, en plein soleil. Cocher toutes les affirmations justes.",
        "choix": [
            r"La crème solaire protège sa peau des ultraviolets.",
            r"Des lunettes filtrantes protègent ses yeux des ultraviolets.",
            r"Les ultraviolets sont invisibles, donc sans danger pour la peau.",
            r"Un chapeau l’aide à se protéger du soleil.",
            r"Avec des lunettes de soleil, il peut regarder le Soleil en face sans risque.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Le danger des ultraviolets** : invisibles, ils provoquent pourtant les coups de soleil (figure).
2. **Se protéger** : la crème solaire, des lunettes filtrantes et un chapeau réduisent les ultraviolets qui atteignent la peau et les yeux.
3. **Le Soleil en face** : même avec des lunettes de soleil, le regarder directement peut brûler la rétine.

::: resultat
Vraies : crème solaire ; lunettes filtrantes ; chapeau.
:::

::: attention Erreur fréquente
Croire qu’un rayonnement invisible est inoffensif : les ultraviolets, qu’on ne voit pas, brûlent la peau.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Voir un objet et la propagation de la lumière",
        "intro": "Source primaire ou objet diffusant, la lumière qui entre dans l’œil, la ligne droite, l’ombre et le modèle du rayon.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La vitesse de la lumière et l’année-lumière",
        "intro": "300 000 km/s, d = v × t et ses deux autres formes, les unités, l’année-lumière : une distance.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Lumières invisibles et dangers",
        "intro": "Infrarouges et ultraviolets, rayonnements du Soleil, laser, protection des yeux et de la peau.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
