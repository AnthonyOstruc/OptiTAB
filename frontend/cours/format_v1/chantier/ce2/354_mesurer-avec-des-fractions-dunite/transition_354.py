# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 354 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_354_origine : fractions au plus égales à 1 dans les formules, relations recalculées avec u = 1, « = » hors
# formules seulement dans un calcul « a op b = c », nombre et unité séparés par une espace insécable (finir_textes).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4797] = _ex([
    (1, "Des quarts", "Compter les intervalles entre 0 et 1.", r"Quatre intervalles égaux : chacun vaut $\dfrac{1}{4}u$.", "[IMAGE:tr4797_q1_corrige]",
     "Une petite part est **un quart d'unité**.", "Compter les cinq traits comme cinq parts."),
    (2, "Mesurer", "Unités entières, puis quarts.", "Une unité entière, puis trois intervalles de l'unité suivante.", "[IMAGE_2]",
     r"La longueur est $1u+\dfrac{3}{4}u$.", "Écrire trois quarts en oubliant l'unité entière."),
    (3, "Contrôler", "Repérer les repères entiers voisins.", r"Après le repère 1, avant le repère 2 : $1u<1u+\dfrac{3}{4}u<2u$.", "[IMAGE:tr4797_q3_corrige]",
     "La longueur est entre **1 et 2 unités**.", "Oublier que la fin dépasse le repère 1."),
    (4, "Un second segment", "Même lecture.", "Une unité, puis un seul intervalle.", "[IMAGE_3]",
     r"La longueur est $1u+\dfrac{1}{4}u$.", "Écrire seulement un quart d'unité."),
], "On lit les unités entières, puis les parts de l'unité suivante.")

ETAPES[4798] = _ex([
    (1, "Deux pliages", "Plier en deux, deux fois.", "Un pli donne 2 moitiés ; un second pli donne 2 × 2 = 4 quarts.", "[IMAGE:tr4798_q1_corrige]",
     "Deux pliages donnent **quatre quarts**.", "Plier une seule fois : on n'a que des moitiés."),
    (2, "Graduer", "Écrire les mesures dans l'ordre.", r"$0$, $\dfrac{1}{4}u$, $\dfrac{2}{4}u$, $\dfrac{3}{4}u$, puis $1u$.", "[IMAGE_2]",
     "Quatre intervalles **de même longueur**.", "Écrire un quart d'unité sur le trait 0."),
    (3, "Trois quarts en centimètres", "Un quart de 4 cm mesure 1 cm.", "Quatre parts égales de 1 cm ; trois parts : 3 × 1 = 3 cm.", "[IMAGE:tr4798_q3_corrige]",
     r"Le segment de $\dfrac{3}{4}u$ mesure **3 cm**.", "Mesurer le dessin à l'écran."),
    (4, "Un quart", "S'arrêter au premier trait.", "Du zéro au premier trait : un intervalle sur quatre.", "[IMAGE_3]",
     "Un quart d'unité mesure **1 cm**.", "Partir du bord de la feuille."),
], "Deux pliages en deux donnent des quarts de l'unité.")

ETAPES[4799] = _ex([
    (1, "Le trajet", "Unités entières, puis un quart.", "Depuis zéro : deux unités complètes, puis un quart de la suivante.", "",
     "Arrivée au **premier petit trait après 2**.", "S'arrêter au repère 2."),
    (2, "Tracer", "Marquer les deux extrémités.", "Une extrémité au zéro, l'autre au premier quart après 2.", "[IMAGE_2]",
     r"Le segment mesure $2u+\dfrac{1}{4}u$.", "Commencer au repère 1."),
    (3, "En centimètres", "Convertir chaque morceau.", "2 × 4 = 8 cm pour deux unités, 1 cm pour le quart : 8 + 1 = 9 cm.", "[IMAGE:tr4799_q3_corrige]",
     "Le segment mesure **9 cm**.", "Oublier le quart et écrire 8 cm."),
    (4, "Une unité et trois quarts", "Même méthode.", "4 cm pour l'unité, 3 cm pour trois quarts : 4 + 3 = 7 cm.", "[IMAGE_3]",
     "Le segment mesure **7 cm**.", "Écrire 3 cm en oubliant l'unité."),
], "Unités entières d'abord, puis la fraction de l'unité suivante.")

ETAPES[4800] = _ex([
    (1, "Graduer", "Dix carreaux, dix intervalles.", r"Zéro au début, 1 unité à la fin : un intervalle vaut $\dfrac{1}{10}u$.", "[IMAGE:tr4800_q1_corrige]",
     "Chaque petit intervalle vaut **un dixième**.", "Compter les onze traits comme onze parts."),
    (2, "La moitié", "Prendre la moitié des dix intervalles.", r"5 intervalles : $\dfrac{1}{2}=\dfrac{5}{10}$ ; on trace jusqu'au cinquième trait.",
     "[IMAGE:tr4800_q2_corrige]", "La demi-unité couvre **cinq dixièmes**.", "S'arrêter au deuxième trait."),
    (3, "Le cinquième", "Grouper les intervalles par deux.", r"Cinq groupes de 2 : $\dfrac{1}{5}=\dfrac{2}{10}$ ; on trace jusqu'au deuxième trait.", "[IMAGE_2]",
     "Le cinquième couvre **deux dixièmes**.", "S'arrêter au cinquième trait."),
    (4, "Deux cinquièmes", "Doubler le cinquième.", "Deux cinquièmes valent 2 × 2 = 4 dixièmes.", "[IMAGE_3]",
     "On va jusqu'au **quatrième petit trait**.", "S'arrêter au deuxième trait."),
], "Avec dix intervalles, on trace aussi des moitiés et des cinquièmes.")

ETAPES[4801] = _ex([
    (1, "En dixièmes", "Couper chaque cinquième en deux.", r"3 × 2 = 6 : $\dfrac{3}{5}=\dfrac{6}{10}$.", "[IMAGE:tr4801_q1_corrige]",
     "On ajoute **six dixièmes** à l'unité.", "Écrire trois dixièmes."),
    (2, "Tracer", "Une unité, puis six intervalles.", "Une unité complète, puis six petits intervalles de la suivante.", "[IMAGE_2]",
     r"Le segment mesure $1u+\dfrac{6}{10}u$, soit $1u+\dfrac{3}{5}u$.", "Tracer six dixièmes sans l'unité."),
    (3, "Contrôler", "Comparer à 1 et à 2 unités.", r"La portion ajoutée est plus petite qu'une unité : $1u<1u+\dfrac{3}{5}u<2u$.", "[IMAGE:tr4801_q3_corrige]",
     "La longueur est entre **1 et 2 unités**.", "Croire que la fin dépasse 2 unités."),
    (4, "Une unité et demie", "La moitié de dix intervalles.", r"$\dfrac{1}{2}=\dfrac{5}{10}$ : une unité, puis cinq intervalles.", "[IMAGE_3]",
     r"$1u+\dfrac{5}{10}u$, une unité et demie.", "Écrire une demi-unité sans l'unité entière."),
], "On peut écrire la même longueur avec des cinquièmes ou des dixièmes.")

ETAPES[4802] = _ex([
    (1, "Des huitièmes", "Couper chaque quart en deux.", "Les quatre quarts deviennent 4 × 2 = 8 parts : un quart vaut deux huitièmes.", "",
     "On coupe **chaque quart en deux**.", "Ajouter quatre parts au lieu de couper."),
    (2, "Placer", "Troisième quart, puis sixième huitième.", "3 × 2 = 6 : on s'arrête au sixième petit trait de la seconde règle.", "[IMAGE_2]",
     "Les deux fins sont **alignées**.", "S'arrêter au troisième huitième."),
    (3, "Pourquoi égales ?", "Même unité, même début.", r"Les fins sont alignées : $\dfrac{3}{4}u=\dfrac{6}{8}u$.", "[IMAGE:tr4802_q3_corrige]",
     "Les deux segments ont **la même longueur**.", "Croire que 6 parts font plus que 3."),
    (4, "Un quart", "Un quart vaut deux huitièmes.", r"$\dfrac{1}{4}=\dfrac{2}{8}$.", "[IMAGE_3]",
     "On s'arrête au **deuxième huitième**.", "S'arrêter au premier trait."),
], "Recouper les quarts ne change pas la longueur.")

ETAPES[4803] = _ex([
    (1, "Les voisins", "Repérer le dernier trait dépassé et le suivant.", r"La fin dépasse le septième trait sans atteindre le huitième : $\dfrac{7}{10}u$ et $\dfrac{8}{10}u$.",
     "[IMAGE:tr4803_q1_corrige]", "**Sept et huit dixièmes** d'unité.", "Compter les traits à partir de 1."),
    (2, "Encadrer", "Écrire les deux bornes.", "Plus longue que sept dixièmes, plus courte que huit dixièmes.", "[IMAGE_2]",
     r"$\dfrac{7}{10}u<\text{longueur}<\dfrac{8}{10}u$.", "Inverser les deux bornes."),
    (3, "La réponse de Noé", "Comparer à une mesure exacte.", r"La bande dépasse le trait : elle ne mesure pas exactement $\dfrac{7}{10}u$.", "[IMAGE:tr4803_q3_corrige]",
     "On donne **un encadrement**.", "Choisir le trait le plus proche."),
    (4, "Une autre bande", "Même méthode.", "Après le troisième trait, avant le quatrième.", "[IMAGE_3]",
     "Entre **trois et quatre dixièmes** d'unité.", "Répondre trois dixièmes exactement."),
], "Entre deux traits, on encadre la longueur.")

ETAPES[4804] = _ex([
    (1, "Le tout", "Un quart : il en faut quatre.", "On reporte quatre fois la petite bande, sans trou ni chevauchement.", "",
     "**Quatre** petites bandes forment l'unité.", "Reporter seulement deux bandes."),
    (2, "La moitié", "La moitié de quatre bandes.", r"Deux quarts forment une moitié : $\dfrac{2}{4}=\dfrac{1}{2}$.", "[IMAGE_2]",
     "**Deux** petites bandes forment la demi-unité.", "Prendre une seule bande."),
    (3, "En centimètres", "Multiplier par 2 cm.", "4 × 2 = 8 cm ; 2 × 2 = 4 cm.", "[IMAGE:tr4804_q3_corrige]",
     "L'unité mesure **8 cm**, la demi-unité **4 cm**.", "Écrire 2 cm pour l'unité."),
    (4, "Avec une demi-unité", "Deux moitiés font l'unité.", "On reporte deux fois la bande de 3 cm : 2 × 3 = 6 cm.", "[IMAGE_3]",
     "**Deux reports** ; l'unité mesure **6 cm**.", "Reporter quatre fois la bande."),
], "Une part et son nombre de parts permettent de retrouver l'unité.")

ETAPES[4805] = _ex([
    (1, "L'erreur", "Regarder le point de départ.", "Noé part du bord, avant le zéro : un morceau en trop s'ajoute.", "[IMAGE:tr4805_q1_corrige]",
     "Le segment est **trop long** : il faut partir du zéro.", "Croire que le bord de la règle est le zéro."),
    (2, "Le bon tracé", "Du trait 0 au troisième quart.", "Une extrémité au zéro, l'autre au troisième quart.", "[IMAGE_2]",
     r"Le segment mesure $\dfrac{3}{4}u$.", "S'arrêter au troisième trait en comptant le zéro."),
    (3, "Contrôler", "Un quart de 4 cm mesure 1 cm.", "Trois quarts : 3 × 1 = 3 cm ; départ au zéro, unité de 4 cm.", "[IMAGE:tr4805_q3_corrige]",
     "Le bon segment mesure **3 cm**.", "Oublier de vérifier l'unité."),
    (4, "Une demi-unité", "Du zéro au deuxième quart.", r"$\dfrac{2}{4}=\dfrac{1}{2}$ : on s'arrête au deuxième quart.", "[IMAGE_3]",
     "Du zéro au deuxième quart : **2 cm**.", "Commencer au bord."),
], "On commence toujours au trait 0.")

ALT = {
    "cours_tr_intervalles": "Une règle de 0 à 1 : cinq traits, mais quatre intervalles d'un quart d'unité.",
    "cours_tr_zero": "Un segment vert de cinq huitièmes d'unité tracé depuis le trait 0.",
    "cours_tr_unites": "Un segment de deux unités et trois quarts sur une règle en quarts.",
    "cours_ruban_corrige": "Un ruban mesure une unité et deux quarts ; lecture complétée en vert.",
    "cours_encadrer2": "Une bande qui s'arrête entre cinq et six dixièmes d'unité.",
    "tr4797_q1_corrige": "Quatre intervalles par unité : une petite part vaut un quart d'unité.",
    "tr4797_q3_corrige": "Une unité et trois quarts est entre une unité et deux unités.",
    "tr4798_q1_corrige": "Plier en 2 donne 2 moitiés ; plier encore en 2 donne 4 quarts.",
    "tr4798_q3_corrige": "Une unité de 4 cm en quatre parts de 1 cm : trois quarts mesurent 3 cm.",
    "tr4799_q3_corrige": "2 fois 4 donne 8 cm pour 2 unités ; 8 plus 1 donne 9 cm en tout.",
    "tr4800_q1_corrige": "Dix intervalles égaux : un petit intervalle vaut un dixième d'unité.",
    "tr4800_q2_corrige": "La moitié de dix intervalles : 5 intervalles, un demi égale cinq dixièmes.",
    "tr4801_q1_corrige": "Trois cinquièmes d'unité deviennent six dixièmes d'unité ; 3 fois 2 donne 6.",
    "tr4801_q3_corrige": "Une unité et trois cinquièmes est entre une unité et deux unités.",
    "tr4802_q3_corrige": "Trois quarts d'unité égalent six huitièmes : même unité, fins alignées.",
    "tr4803_q1_corrige": "Le septième trait vaut sept dixièmes, le huitième huit dixièmes d'unité.",
    "tr4803_q3_corrige": "Sept dixièmes est trop court ; un encadrement est la seule réponse juste.",
    "tr4804_q3_corrige": "4 fois 2 donne 8 cm pour l'unité ; 2 fois 2 donne 4 cm pour la demi-unité.",
    "tr4805_q1_corrige": "Départ au bord : un morceau en trop ; départ au zéro : la bonne longueur.",
    "tr4805_q3_corrige": "Un quart mesure 1 cm, trois quarts 3 cm ; départ au zéro, unité de 4 cm.",
}
