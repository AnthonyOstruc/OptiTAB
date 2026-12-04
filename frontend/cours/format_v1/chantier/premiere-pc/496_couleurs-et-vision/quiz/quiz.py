# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Couleurs et vision » (physique-chimie Première, notion 496).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (synthèses additive et soustractive recalculées
composante par composante, couleurs perçues des objets, puissances transmises par les filtres, dénombrement des
réglages, programmes Python EXÉCUTÉS). Parties = sections I à V du cours (cours_498.txt) ; 5 parties → quiz
_P[0:2], _P[2:4], _P[3:5].
Situations différentes du cours et des exercices : vidéoprojecteur à trois lumières, ampoule connectée, projecteur
de scène à 5 positions, quatre observations de la vision, mode nuit d'un téléphone, filtre de photographe magenta
pâle, étiquette sous la lumière rouge d'une chambre noire, lampe de 4,5 W et filtres cyan puis magenta, pull magenta
en lumière jaune, lunettes 3D rouge et cyan, tee-shirt cyan en discothèque, gris (200, 200, 200), niveau de gris
pondéré, écharpe magenta sous quatre lampes, négatif d'une image ; épreuve : la vitrine du fleuriste.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_496", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 496,
    "titre": "Couleurs et vision",
    "parties": [
        "La perception des couleurs",
        "La synthèse additive",
        "La synthèse soustractive",
        "La couleur des objets",
        "Couleurs et programmation",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : la vision et la synthèse additive
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Pourquoi trois lumières suffisent",
        "partie": _P[0],
        "enonce": r"Un vidéoprojecteur ne fabrique que trois lumières, rouge, verte et bleue, et pourtant il reproduit presque toutes les couleurs d'un film. Pourquoi trois lumières suffisent-elles pour l'œil humain ?",
        "choix": [
            "Parce que les trois lumières contiennent toutes les longueurs d'onde du spectre visible",
            "Parce que la rétine ne possède que trois types de cônes : doser trois lumières suffit à reproduire leur stimulation",
            "Parce que les bâtonnets de la rétine complètent les couleurs qui manquent",
            "Parce que l'œil ne perçoit que le rouge, le vert et le bleu, et jamais le jaune",
        ],
        "bonne": 1,
        "explication": r"""1. **La vision des couleurs** : la rétine contient trois types de cônes, sensibles surtout au bleu, au vert et au rouge ; c'est la trichromie.
2. **La sensation** : la couleur perçue dépend seulement de la façon dont chacun des trois types de cônes est stimulé (figure).
3. **Le vidéoprojecteur** : en dosant ses trois lumières, il stimule les trois types de cônes comme le ferait la couleur à reproduire, sans émettre toutes les longueurs d'onde.

::: resultat
Trois lumières suffisent parce que l'œil n'a que trois types de cônes.
:::

::: attention Erreur fréquente
Croire que l'écran émet toutes les couleurs du spectre : un jaune affiché est fait de rouge et de vert ; c'est l'œil qui le perçoit comme du jaune.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une ampoule connectée",
        "partie": _P[1],
        "enonce": r"Une ampoule connectée contient trois diodes, rouge, verte et bleue. Dans l'application, on allume la rouge et la bleue au maximum et l'on éteint la verte : l'ampoule éclaire alors en magenta.",
        "reponse": True,
        "explication": r"""1. **Le modèle** : les lumières des trois diodes se superposent : c'est la synthèse additive, de couleurs primaires rouge, vert et bleu.
2. **La règle** : rouge $+$ bleu $=$ magenta (figure).
3. **Vérification** : la couleur complémentaire du magenta est le vert, justement éteint ; en le rallumant, on obtiendrait du blanc.

::: resultat
Vrai : rouge $+$ bleu donne une lumière magenta.
:::

::: attention Erreur fréquente
Raisonner comme avec des peintures et annoncer du violet foncé ou du marron : pour des lumières, rouge $+$ bleu donne un magenta lumineux.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les réglages d'un projecteur de scène",
        "partie": _P[1],
        "enonce": r"Un projecteur de scène possède une diode rouge, une verte et une bleue. Chaque diode se règle indépendamment sur $5$ positions : éteinte, $25\ \%$, $50\ \%$, $75\ \%$ ou $100\ \%$. Combien de réglages différents du projecteur existe-t-il, extinction totale comprise ?",
        "nature": "nombre",
        "reponses": ["125"],
        "acceptees": ["125"],
        "refusees": ["15", "243", "60", "8"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "nombre de réglages",
        "explication": r"""1. **Indépendance** : chacune des trois diodes a $5$ positions, quelles que soient celles des deux autres.
2. **Dénombrement** : pour chaque position de la rouge, $5$ positions de la verte, et pour chacune, $5$ positions de la bleue : $5 \times 5 \times 5 = 5^3 = 125$ (figure).
3. **Lien avec la synthèse additive** : chaque réglage dose différemment les trois lumières primaires ; c'est ainsi qu'un projecteur, comme un écran, fabrique de nombreuses nuances.

::: resultat
$125$ réglages différents.
:::

::: attention Erreur fréquente
Additionner ou multiplier par $3$ ($5 \times 3 = 15$) : les positions des trois diodes se combinent, il faut multiplier les possibilités : $5^3$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre observations de la vision",
        "partie": _P[0],
        "enonce": r"Associer chaque observation à son explication par le fonctionnement de la rétine.",
        "gauche": [
            "Au clair de lune, un jardin paraît presque en noir et blanc",
            "Une diode jaune et un mélange de lumières rouge et verte paraissent du même jaune",
            "Un garçon confond certaines nuances de rouge et de vert",
            "Le magenta d'une fleur n'apparaît dans aucun arc-en-ciel",
        ],
        "droite": [
            "En lumière faible, seuls les bâtonnets, insensibles aux couleurs, fonctionnent",
            "Les deux lumières stimulent les trois types de cônes de la même façon",
            "Un type de cônes, sensible au rouge ou au vert, manque ou fonctionne mal",
            "Le cerveau crée cette sensation quand les cônes du rouge et du bleu sont stimulés sans ceux du vert",
        ],
        "explication": r"""1. **Lumière faible** : les cônes ne répondent plus ; les bâtonnets, très sensibles mais incapables de distinguer les couleurs, donnent une vision en nuances de gris.
2. **Même sensation** : la couleur perçue ne dépend que de la stimulation des trois types de cônes ; deux lumières de spectres différents peuvent donner la même (figure).
3. **Daltonisme** : il manque un type de cônes, le plus souvent celui du rouge ou du vert, d'où la confusion.
4. **Magenta** : aucune radiation monochromatique n'est magenta ; c'est une sensation créée par le cerveau.

::: resultat
Jardin : bâtonnets ; deux jaunes : même stimulation des cônes ; confusion rouge-vert : cônes manquants ; magenta : sensation du cerveau.
:::

::: attention Erreur fréquente
Croire qu'à chaque couleur perçue correspond une seule longueur d'onde : le jaune peut venir d'une radiation de $580$ nm ou d'un mélange de rouge et de vert, et le magenta n'a aucune longueur d'onde.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le mode nuit d'un téléphone",
        "partie": _P[1],
        "enonce": r"Le soir, le « mode nuit » d'un téléphone diminue fortement la lumière émise par tous les sous-pixels bleus, sans changer les rouges ni les verts (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            "Les zones blanches de l'écran prennent une teinte jaunâtre",
            "Le mode nuit allume des sous-pixels jaunes supplémentaires",
            "Un texte bleu sur fond noir devient plus sombre",
            "Une zone rouge ne change pas de couleur",
            "Une zone cyan devient magenta",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le modèle** : chaque pixel superpose les lumières de ses sous-pixels rouge, vert et bleu : synthèse additive. Le mode nuit diminue seulement la composante bleue (figure).
2. **Blanc** : R $+$ V $+$ B avec peu de bleu : on se rapproche de R $+$ V $=$ jaune : blanc jaunâtre : juste. Aucun sous-pixel jaune n'existe : faux.
3. **Bleu** : un texte bleu n'est fait que de bleu ; diminuer le bleu l'assombrit : juste. **Rouge** : pas de bleu, donc aucun changement : juste.
4. **Cyan** : V $+$ B devient surtout du vert, un vert-cyan ; il ne contient pas de rouge et ne peut pas devenir magenta : faux.

::: resultat
Justes : le blanc jaunâtre, le texte bleu plus sombre, la zone rouge inchangée.
:::

::: attention Erreur fréquente
Penser qu'on « ajoute » du jaune à l'écran : on retire une partie du bleu, et R $+$ V restants donnent la teinte jaunâtre.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : filtres, encres et couleur des objets
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le filtre du photographe",
        "partie": _P[2],
        "enonce": r"Sous certains tubes fluorescents, les photos prennent une teinte verdâtre : la lumière contient trop de vert. Le photographe visse devant son objectif un filtre magenta pâle. Quel est le rôle de ce filtre ?",
        "choix": [
            "Il ajoute du rouge et du bleu à la lumière qui le traverse",
            "Il absorbe le rouge et le bleu, et ne laisse passer que le vert",
            "Il absorbe une partie du vert, en excès, et transmet le rouge et le bleu",
            "Il transforme le vert en magenta",
        ],
        "bonne": 2,
        "explication": r"""1. **Effet d'un filtre** : il transmet les composantes de sa couleur et absorbe les autres ; il ne peut rien ajouter.
2. **Filtre magenta** : magenta $=$ rouge $+$ bleu : il transmet le rouge et le bleu et absorbe le vert ; « pâle », il n'en absorbe qu'une partie (figure).
3. **Résultat** : l'excès de vert est retiré, les trois composantes s'équilibrent et la photo retrouve des couleurs naturelles.

::: resultat
Le filtre absorbe une partie du vert en excès et transmet le rouge et le bleu.
:::

::: attention Erreur fréquente
Croire qu'un filtre ajoute sa couleur à la lumière : il ne fait que retirer des composantes déjà présentes.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'étiquette dans la chambre noire",
        "partie": _P[3],
        "enonce": r"Dans la chambre noire d'un photographe, la seule lumière est rouge. Sur un flacon, le mot « FIXATEUR » est écrit à l'encre rouge sur une étiquette blanche. Sous cette lumière, l'inscription reste bien lisible.",
        "reponse": False,
        "explication": r"""1. **Méthode** : la couleur perçue est celle des composantes à la fois présentes dans l'éclairage et diffusées par l'objet.
2. **L'étiquette blanche** diffuse toutes les composantes ; éclairée en rouge, elle renvoie du rouge : elle paraît rouge.
3. **L'encre rouge** diffuse le rouge : elle paraît rouge elle aussi. Lettres et fond ont la même couleur : le mot disparaît (figure).

::: resultat
Faux : sous la lumière rouge, l'encre rouge et l'étiquette blanche paraissent toutes deux rouges ; l'inscription devient illisible.
:::

::: attention Erreur fréquente
Penser qu'un objet garde « sa » couleur quel que soit l'éclairage : le blanc prend la couleur de la lumière qui l'éclaire.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La lumière qui traverse deux filtres",
        "partie": _P[2],
        "enonce": r"Une lampe émet $4{,}5$ W de lumière blanche, que l'on modélise par trois composantes, rouge, verte et bleue, de même puissance. Cette lumière traverse un filtre cyan puis un filtre magenta, supposés parfaits. Quelle puissance lumineuse sort du second filtre, en watts ?",
        "nature": "nombre",
        "reponses": ["1,5"],
        "acceptees": ["1,5", "1,50"],
        "refusees": ["3,0", "3", "2,0", "4,5"],
        "tolerance": 0.05,
        "unite": "W",
        "placeholder": "puissance",
        "explication": r"""1. **Composantes** : chaque composante transporte $\dfrac{4{,}5}{3} = 1{,}5$ W.
2. **Filtre cyan** : cyan $=$ vert $+$ bleu ; il absorbe le rouge : il sort $3{,}0$ W (vert et bleu).
3. **Filtre magenta** : magenta $=$ rouge $+$ bleu ; il absorbe le vert : il ne reste que le bleu, $1{,}5$ W (figure).
4. **Bilan** : les $3{,}0$ W absorbés ne disparaissent pas : ils sont convertis, surtout en énergie thermique dans les filtres.

::: resultat
Il sort $1{,}5$ W de lumière bleue.
:::

::: attention Erreur fréquente
Retirer à chaque filtre une fraction de ce qu'il reçoit ($4{,}5 \times \frac{2}{3} \times \frac{2}{3} = 2{,}0$ W) : chaque filtre retire une composante entière, ici $1{,}5$ W de rouge puis $1{,}5$ W de vert.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un pull magenta en lumière jaune",
        "partie": _P[3],
        "enonce": r"Dans une boutique, un pull magenta est éclairé par un spot de lumière jaune. Remettre dans l'ordre le raisonnement qui permet de prévoir sa couleur.",
        "etapes": [
            "Décomposer la lumière jaune du spot : rouge et vert",
            "Repérer ce que diffuse le pull magenta : le rouge et le bleu ; il absorbe le vert",
            "Garder les composantes à la fois présentes dans l'éclairage et diffusées : le rouge seul",
            "Conclure : sous le spot jaune, le pull paraît rouge",
        ],
        "explication": r"""1. **Éclairage** : jaune $=$ rouge $+$ vert ; le spot n'envoie pas de bleu.
2. **Objet** : en lumière blanche, le pull paraît magenta $=$ rouge $+$ bleu : il diffuse ces deux composantes et absorbe le vert.
3. **Sélection** : le rouge est présent et diffusé ; le vert est présent mais absorbé ; le bleu serait diffusé mais il est absent (figure).
4. **Conclusion** : seul le rouge revient vers l'œil : le pull paraît rouge.

::: resultat
Décomposer l'éclairage, repérer ce que diffuse l'objet, garder les composantes communes, conclure : le pull paraît rouge.
:::

::: attention Erreur fréquente
Mélanger les couleurs comme des peintures (« magenta et jaune donnent orange ») : il faut raisonner composante par composante.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les lunettes 3D rouge et cyan",
        "partie": _P[2],
        "enonce": r"Une image en relief est imprimée sur un papier blanc : un dessin à l'encre rouge et le même dessin, légèrement décalé, à l'encre cyan. On la regarde, en lumière blanche, avec des lunettes dont un verre est un filtre rouge et l'autre un filtre cyan (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            "À travers le verre rouge, le papier blanc paraît rouge",
            "À travers le verre rouge, le dessin cyan paraît cyan",
            "À travers le verre rouge, le dessin rouge se confond avec le fond",
            "À travers le verre cyan, le dessin rouge paraît noir",
            "Chaque œil voit les deux dessins, l'un rouge et l'autre cyan",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Ce que renvoie le papier** : le fond blanc diffuse R, V, B ; l'encre rouge diffuse R ; l'encre cyan diffuse V et B.
2. **Verre rouge** (il ne transmet que R) : le fond paraît rouge ; le dessin rouge, rouge aussi, se confond avec lui ; le dessin cyan n'envoie aucun rouge : il paraît noir (figure).
3. **Verre cyan** (il transmet V et B) : le fond paraît cyan ; le dessin cyan disparaît ; le dessin rouge n'envoie ni vert ni bleu : il paraît noir.
4. **Relief** : chaque œil ne voit qu'un des deux dessins, en noir ; le cerveau assemble ces deux vues décalées en une image en relief.

::: resultat
Justes : le papier rouge à travers le verre rouge, le dessin rouge confondu avec le fond, le dessin rouge noir à travers le verre cyan.
:::

::: attention Erreur fréquente
Penser qu'à travers un filtre on voit encore la couleur de l'encre : seules passent les composantes à la fois diffusées par le papier et transmises par le filtre.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : objets, éclairages et codage numérique
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un tee-shirt cyan en lumière bleue",
        "partie": _P[3],
        "enonce": r"Dans une discothèque éclairée uniquement en lumière bleue, comment paraît un tee-shirt qui est cyan en lumière blanche ?",
        "choix": ["Cyan", "Noir", "Bleu", "Vert"],
        "bonne": 2,
        "explication": r"""1. **Objet** : cyan $=$ vert $+$ bleu : le tee-shirt diffuse le vert et le bleu, il absorbe le rouge.
2. **Éclairage** : la lumière bleue ne contient que du bleu.
3. **Composantes communes** : le bleu est à la fois reçu et diffusé : le tee-shirt renvoie du bleu (figure).

::: resultat
Le tee-shirt paraît bleu.
:::

::: attention Erreur fréquente
Répondre « cyan » en croyant que la couleur d'un objet ne dépend pas de l'éclairage : sans vert dans la lumière, il ne peut pas en renvoyer.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux gris codés en RVB",
        "partie": _P[4],
        "enonce": r"Dans une image numérique, les codes $(200, 200, 200)$ et $(100, 100, 100)$ désignent deux gris, et le premier est le plus clair des deux.",
        "reponse": True,
        "explication": r"""1. **Le codage** : $(R, V, B)$ donne l'intensité du rouge, du vert et du bleu, de $0$ (éteint) à $255$ (maximum).
2. **Gris** : trois composantes égales donnent une nuance de gris, du noir $(0, 0, 0)$ au blanc $(255, 255, 255)$.
3. **Comparaison** : $200 > 100$ : le premier pixel émet plus de lumière, il est plus clair (figure).

::: resultat
Vrai : ce sont deux gris, et $(200, 200, 200)$ est le plus clair.
:::

::: attention Erreur fréquente
Penser qu'un grand nombre donne une couleur plus foncée, comme davantage d'encre : un écran émet de la lumière, plus le nombre est grand, plus la composante est lumineuse.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Passer une photo en noir et blanc",
        "partie": _P[4],
        "enonce": r"""Pour passer une photo en noir et blanc, un logiciel remplace chaque pixel par un gris. Il donne plus de poids au vert, car l'œil y est plus sensible. Quel nombre affiche ce programme ?

```python
R, V, B = 250, 120, 40
g = 0.30*R + 0.59*V + 0.11*B
print(round(g))
```""",
        "nature": "nombre",
        "reponses": ["150"],
        "acceptees": ["150"],
        "refusees": ["137", "136", "410", "250"],
        "tolerance": 0.4,
        "unite": "",
        "placeholder": "nombre affiché",
        "explication": r"""1. **Les produits** : $0{,}30 \times 250 = 75$ ; $0{,}59 \times 120 = 70{,}8$ ; $0{,}11 \times 40 = 4{,}4$.
2. **La somme** : $g = 75 + 70{,}8 + 4{,}4 = 150{,}2$ ; `round` l'arrondit à l'entier le plus proche : $150$ (figure).
3. **Le gris obtenu** : le pixel orangé $(250, 120, 40)$ devient le gris $(150, 150, 150)$ ; les coefficients, de somme $1$, gardent $g$ entre $0$ et $255$.

::: resultat
Le programme affiche $150$.
:::

::: attention Erreur fréquente
Faire la moyenne simple $\dfrac{250 + 120 + 40}{3} \approx 137$ : le programme pondère chaque composante, et le vert compte le plus.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Une écharpe sous quatre lampes",
        "partie": _P[4],
        "enonce": r"""Une écharpe magenta est codée par la liste `o` ($1$ : composante diffusée, $0$ : absorbée) ; chaque lampe est codée par ses composantes rouge, verte et bleue. Associer chaque lampe à ce qu'affiche le programme.

```python
o = [1, 0, 1]
lampes = {"blanche": [1, 1, 1],
          "jaune": [1, 1, 0],
          "cyan": [0, 1, 1],
          "verte": [0, 1, 0]}
for nom, L in lampes.items():
    vu = [a*b for a, b in zip(L, o)]
    print(nom, vu)
```""",
        "gauche": ["Lampe blanche", "Lampe jaune", "Lampe cyan", "Lampe verte"],
        "droite": [
            "`[1, 0, 1]` : l'écharpe paraît magenta",
            "`[1, 0, 0]` : l'écharpe paraît rouge",
            "`[0, 0, 1]` : l'écharpe paraît bleue",
            "`[0, 0, 0]` : l'écharpe paraît noire",
        ],
        "explication": r"""1. **Le produit** : `a*b` vaut $1$ seulement si la composante est à la fois dans la lumière (`a`) et diffusée par l'écharpe (`b`) : c'est la méthode de la couleur perçue.
2. **Blanche** $[1, 1, 1]$ : reste $[1, 0, 1]$, magenta. **Jaune** $[1, 1, 0]$ : reste $[1, 0, 0]$, rouge (figure).
3. **Cyan** $[0, 1, 1]$ : reste $[0, 0, 1]$, bleu. **Verte** $[0, 1, 0]$ : reste $[0, 0, 0]$ : rien n'est renvoyé, noir.

::: resultat
Blanche : magenta ; jaune : rouge ; cyan : bleue ; verte : noire.
:::

::: attention Erreur fréquente
Additionner les listes au lieu de les multiplier : un objet ne renvoie jamais une composante absente de la lumière qui l'éclaire.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le négatif d'une image",
        "partie": _P[4],
        "enonce": r"""Pour obtenir le « négatif » d'une image, un logiciel remplace chaque composante $x$ par $255 - x$. Il traite ici quatre pixels.

```python
img = [(230, 0, 0), (0, 200, 0),
       (240, 240, 0), (60, 60, 60)]
for R, V, B in img:
    print(255-R, 255-V, 255-B)
```

Il affiche `25 255 255`, `255 55 255`, `15 15 255` et `195 195 195`. Cocher les affirmations justes.""",
        "choix": [
            "Le négatif d'un pixel rouge est un pixel cyan, sa couleur complémentaire",
            "Le négatif d'un pixel vert est un vert plus clair",
            "Le négatif du jaune $(240, 240, 0)$ est un bleu",
            "Le négatif d'un gris foncé est un gris clair",
            "Le négatif d'un pixel garde toujours la même couleur, seule la luminosité change",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Rouge** $(230, 0, 0)$ → $(25, 255, 255)$ : presque uniquement vert et bleu : cyan, complémentaire du rouge : juste.
2. **Vert** $(0, 200, 0)$ → $(255, 55, 255)$ : surtout rouge et bleu : un magenta, complémentaire du vert : faux (figure).
3. **Jaune** $(240, 240, 0)$ → $(15, 15, 255)$ : un bleu, complémentaire du jaune : juste.
4. **Gris** $(60, 60, 60)$ → $(195, 195, 195)$ : trois composantes égales et grandes : gris clair : juste. La couleur change donc bien : l'affirmation « le négatif garde toujours la même couleur » est fausse.

::: resultat
Justes : rouge → cyan, jaune → bleu, gris foncé → gris clair.
:::

::: attention Erreur fréquente
Croire que le négatif garde la même teinte en l'assombrissant : il donne la couleur complémentaire, car $255 - x$ allume ce qui était éteint.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La vision et la synthèse additive",
        "intro": "Un vidéoprojecteur, une ampoule connectée, un projecteur de scène, quatre observations de la vision, le mode nuit d'un téléphone.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Filtres et couleur des objets",
        "intro": "Le filtre d'un photographe, une étiquette en chambre noire, deux filtres superposés, un pull sous un spot, des lunettes 3D.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Éclairages et couleurs numériques",
        "intro": "Un tee-shirt en discothèque, des gris codés en RVB, une photo passée en noir et blanc, une écharpe sous quatre lampes, le négatif d'une image.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
