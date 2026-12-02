# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 355 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_355_origine : chaque calcul de fractions est un seul bloc $…$ exact (fractions ≤ 1, dénominateur ≤ 12) ;
# hors formules, « = » seulement dans un calcul entier ; aucune nouvelle équation à trou.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4806] = _ex([
    (1, "Nommer les parts", "Lire le dénominateur et les numérateurs.", "Douze parts égales : des douzièmes. Le premier morceau en a 3, le second 5.", "",
     "On réunit **3 douzièmes et 5 douzièmes**.", "Additionner 12 et 12."),
    (2, "Réunir", "Compter les parts ensemble.", r"3 + 5 = 8 parts : $\dfrac{3}{12}+\dfrac{5}{12}=\dfrac{8}{12}$.", "[IMAGE_2]",
     r"La longueur réunie est $\dfrac{8}{12}u$.", "Additionner aussi les dénominateurs."),
    (3, "Regrouper", "Former des paquets de quatre douzièmes.", r"Un paquet vaut un tiers ; huit douzièmes font 2 paquets : $\dfrac{8}{12}=\dfrac{2}{3}$.",
     "[IMAGE:tr4806_q3_corrige]", r"La longueur est aussi $\dfrac{2}{3}u$.", "Faire des paquets de tailles différentes."),
    (4, "Un troisième morceau", "Ajouter les nouvelles parts.", r"8 + 2 = 10 : $\dfrac{8}{12}+\dfrac{2}{12}=\dfrac{10}{12}$.", "[IMAGE_3]",
     r"$\dfrac{10}{12}u$, soit $\dfrac{5}{6}u$.", "Oublier les deux premiers morceaux."),
], "Mêmes parts : on additionne les numérateurs, le dénominateur reste.")

ETAPES[4807] = _ex([
    (1, "Retirer", "Soustraire les numérateurs.", r"9 − 4 = 5 : $\dfrac{9}{10}-\dfrac{4}{10}=\dfrac{5}{10}$.", "[IMAGE_2]",
     r"Il reste $\dfrac{5}{10}u$.", "Soustraire aussi les dénominateurs."),
    (2, "Vérifier", "Réunir le reste et le morceau coupé.", r"$\dfrac{5}{10}+\dfrac{4}{10}=\dfrac{9}{10}$.", "[IMAGE:tr4807_q2_corrige]",
     "On retrouve **la bande de départ**.", "Vérifier avec une autre soustraction."),
    (3, "Une autre écriture", "Comparer à la moitié.", r"Cinq dixièmes, c'est la moitié de dix dixièmes : $\dfrac{5}{10}=\dfrac{1}{2}$.", "[IMAGE:tr4807_q3_corrige]",
     "Le reste mesure **une demi-unité**.", "Écrire un cinquième."),
    (4, "Une deuxième coupe", "Retirer du reste.", r"5 − 3 = 2 : $\dfrac{5}{10}-\dfrac{3}{10}=\dfrac{2}{10}$.", "[IMAGE_3]",
     r"Il reste $\dfrac{2}{10}u$, soit $\dfrac{1}{5}u$.", "Retirer de neuf dixièmes au lieu du reste."),
], "Après un retrait, on vérifie en réunissant.")

ETAPES[4808] = _ex([
    (1, "Le tiers en sixièmes", "Couper chaque tiers en deux.", r"$\dfrac{1}{3}=\dfrac{2}{6}$ : le morceau garde la même longueur.", "[IMAGE:tr4808_q1_corrige]",
     "Un tiers devient **deux sixièmes**.", "Écrire un sixième."),
    (2, "L'addition", "Recouper, puis réunir.", r"$\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{3}{6}$, et $\dfrac{3}{6}=\dfrac{1}{2}$.",
     "[IMAGE:tr4808_q2_corrige]", r"La somme est $\dfrac{1}{2}$.", "Écrire deux neuvièmes en additionnant tout."),
    (3, "La soustraction", "Même partage.", r"$\dfrac{5}{6}-\dfrac{1}{3}=\dfrac{5}{6}-\dfrac{2}{6}=\dfrac{3}{6}=\dfrac{1}{2}$.", "[IMAGE_2]",
     "Même résultat : **une moitié**.", "Retirer un sixième au lieu de deux."),
    (4, "Deux tiers et un sixième", "Recouper les tiers.", r"2 × 2 = 4 sixièmes : $\dfrac{4}{6}+\dfrac{1}{6}=\dfrac{5}{6}$.", "[IMAGE_3]",
     r"$\dfrac{2}{3}+\dfrac{1}{6}=\dfrac{5}{6}$.", "Oublier de recouper le deuxième tiers."),
], "On recoupe les tiers en sixièmes avant de calculer.")

ETAPES[4809] = _ex([
    (1, "Le partage commun", "Tout écrire en huitièmes.", r"$\dfrac{1}{2}=\dfrac{4}{8}$ et $\dfrac{3}{4}=\dfrac{6}{8}$.", "[IMAGE:tr4809_q1_corrige]",
     "On utilise **quatre et six huitièmes**.", "Écrire la moitié comme deux huitièmes."),
    (2, "Ce qu'on ajoute", "Chercher ce qui manque.", r"$\dfrac{4}{8}+\dfrac{1}{8}=\dfrac{5}{8}$ : il manque une part.", "[IMAGE:tr4809_q2_corrige]",
     r"On ajoute $\dfrac{1}{8}$.", "Ajouter cinq huitièmes."),
    (3, "Ce qu'on retire", "Chercher ce qui est retiré, puis vérifier.", r"$\dfrac{6}{8}-\dfrac{1}{8}=\dfrac{5}{8}$ ; vérification : $\dfrac{5}{8}+\dfrac{1}{8}=\dfrac{6}{8}$.",
     "[IMAGE_2]", r"On retire aussi $\dfrac{1}{8}$.", "Oublier d'écrire les trois quarts en huitièmes."),
    (4, "Ce qu'il faut ajouter", "Écrire un quart en huitièmes.", r"$\dfrac{1}{4}=\dfrac{2}{8}$ et $\dfrac{2}{8}+\dfrac{5}{8}=\dfrac{7}{8}$.", "[IMAGE_3]",
     "Il faut ajouter **cinq huitièmes**.", "Partir d'un huitième au lieu d'un quart."),
], "Pour trouver ce qui manque, on compte les parts entre les deux quantités.")

ETAPES[4810] = _ex([
    (1, "Des douzièmes", "Chercher un partage commun.", r"$\dfrac{1}{3}=\dfrac{4}{12}$ et $\dfrac{1}{4}=\dfrac{3}{12}$.", "[IMAGE:tr4810_q1_corrige]",
     "Les trois portions sont **en douzièmes**.", "Écrire un tiers comme trois douzièmes."),
    (2, "En deux étapes", "Réunir deux portions, puis la troisième.", r"$\dfrac{1}{12}+\dfrac{4}{12}=\dfrac{5}{12}$, puis $\dfrac{5}{12}+\dfrac{3}{12}=\dfrac{8}{12}$.", "[IMAGE_2]",
     r"Le total est $\dfrac{8}{12}$.", "Oublier une portion."),
    (3, "Avec des tiers", "Former des paquets de quatre douzièmes.", r"Huit douzièmes font deux paquets : $\dfrac{8}{12}=\dfrac{2}{3}$.", "",
     r"Les portions font $\dfrac{2}{3}$ de l'unité.", "Faire des paquets de trois douzièmes."),
    (4, "Trois autres portions", "Même méthode.", r"$\dfrac{2}{12}+\dfrac{1}{12}+\dfrac{3}{12}=\dfrac{6}{12}$.", "[IMAGE_3]",
     r"$\dfrac{6}{12}$, soit $\dfrac{1}{2}$.", "Écrire un sixième comme un douzième."),
], "Un seul partage pour toutes les portions.")

ETAPES[4811] = _ex([
    (1, "Le tout", "L'unité, ce sont toutes les parts.", r"$\dfrac{4}{4}=1$.", "[IMAGE:tr4811_q1_corrige]",
     "L'unité s'écrit **quatre quarts**.", "Écrire un quart pour l'unité."),
    (2, "La partie verte", "Compléter jusqu'à l'unité.", r"$\dfrac{4}{4}-\dfrac{3}{4}=\dfrac{1}{4}$ ; vérification : $\dfrac{3}{4}+\dfrac{1}{4}=1$.", "[IMAGE:tr4811_q2_corrige]",
     r"La partie verte vaut $\dfrac{1}{4}$.", "Colorier trois quarts en vert."),
    (3, "En douzièmes", "Couper chaque quart en trois.", r"$\dfrac{1}{4}=\dfrac{3}{12}$ et $\dfrac{9}{12}+\dfrac{3}{12}=\dfrac{12}{12}=1$.", "[IMAGE_2]",
     r"La partie verte vaut $\dfrac{3}{12}$.", "Couper seulement le quart vert."),
    (4, "Deux tiers en bleu", "Même méthode.", r"$\dfrac{2}{3}+\dfrac{1}{3}=1$ et $\dfrac{1}{3}=\dfrac{2}{6}$.", "[IMAGE_3]",
     r"La partie verte vaut $\dfrac{1}{3}$, soit $\dfrac{2}{6}$.", "Écrire deux tiers pour la partie verte."),
], "Le colorié et le reste redonnent toujours l'unité.")

ETAPES[4812] = _ex([
    (1, "Ce qu'ils ont mangé", "Recouper le quart en huitièmes.", r"$\dfrac{1}{4}=\dfrac{2}{8}$, puis $\dfrac{2}{8}+\dfrac{3}{8}=\dfrac{5}{8}$.", "[IMAGE:tr4812_q1_corrige]",
     r"Ils ont mangé $\dfrac{5}{8}$ du gâteau.", "Additionner les dénominateurs."),
    (2, "Le reste", "Retirer de l'unité.", r"$\dfrac{8}{8}-\dfrac{5}{8}=\dfrac{3}{8}$.", "[IMAGE_2]",
     r"Il reste $\dfrac{3}{8}$ du gâteau.", "Retirer sans recouper le quart."),
    (3, "Vérifier", "Réunir les portions et le reste.", r"$\dfrac{2}{8}+\dfrac{3}{8}+\dfrac{3}{8}=\dfrac{8}{8}=1$.", "[IMAGE:tr4812_q3_corrige]",
     "On retrouve **un gâteau entier**.", "Oublier la part de Lina."),
    (4, "Le lendemain", "Retirer du reste.", r"$\dfrac{3}{8}-\dfrac{1}{8}=\dfrac{2}{8}$ et $\dfrac{2}{8}=\dfrac{1}{4}$.", "[IMAGE_3]",
     "Il reste **un quart** du gâteau.", "Retirer du gâteau entier."),
], "Le reste se calcule à partir de l'unité entière.")

ETAPES[4813] = _ex([
    (1, "Le premier morceau", "Recouper le tiers.", r"$\dfrac{1}{3}=\dfrac{2}{6}$.", "",
     r"Le premier morceau mesure $\dfrac{2}{6}u$.", "Écrire un sixième."),
    (2, "Deux retraits", "Retirer l'un après l'autre.", r"$\dfrac{6}{6}-\dfrac{2}{6}=\dfrac{4}{6}$, puis $\dfrac{4}{6}-\dfrac{1}{6}=\dfrac{3}{6}=\dfrac{1}{2}$.", "[IMAGE_2]",
     "Il reste **une demi-unité**.", "Oublier le deuxième morceau."),
    (3, "Autrement", "Réunir les morceaux coupés, puis retirer.", r"$\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{3}{6}$, puis $\dfrac{6}{6}-\dfrac{3}{6}=\dfrac{3}{6}$.",
     "[IMAGE:tr4813_q3_corrige]", "Même reste : **une demi-unité**.", "Ajouter les morceaux au ruban."),
    (4, "Un autre ruban", "Tout écrire en quarts.", r"$\dfrac{4}{4}-\dfrac{1}{4}-\dfrac{2}{4}=\dfrac{1}{4}$.", "[IMAGE_3]",
     r"Il reste $\dfrac{1}{4}u$.", "Retirer la moitié sans la recouper."),
], "Deux méthodes, un même reste : l'une vérifie l'autre.")

ETAPES[4814] = _ex([
    (1, "L'erreur", "Comparer la taille des parts.", "Une moitié est plus grande qu'un quart : ce ne sont pas des parts de même taille.", "[IMAGE:tr4814_q1_corrige]",
     "Il faut d'abord **des parts de même taille**.", "Additionner les nombres du haut et ceux du bas."),
    (2, "Le bon calcul", "Recouper la moitié en quarts.", r"$\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{2}{4}+\dfrac{1}{4}=\dfrac{3}{4}$.", "[IMAGE_2]",
     r"Le bon résultat est $\dfrac{3}{4}$.", "Écrire deux sixièmes."),
    (3, "Contrôler", "Comparer à la moitié et à l'unité.", r"$\dfrac{1}{2}<\dfrac{3}{4}<1$.", "[IMAGE:tr4814_q3_corrige]",
     "Le résultat est **cohérent**.", "Accepter une somme plus petite que la moitié."),
    (4, "Une autre réunion", "Recouper le tiers.", r"$\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{3}{6}$.", "[IMAGE_3]",
     "Trois sixièmes, soit **une moitié**.", "Écrire deux neuvièmes."),
], "On n'additionne jamais les dénominateurs.")

ALT = {
    "cours_tr_reunir": "Un cinquième recoupé en deux dixièmes, plus trois dixièmes : cinq dixièmes.",
    "cours_tr_quart": "Un quart recoupé en deux huitièmes, plus un huitième : trois huitièmes.",
    "cours_tr_reste": "Trois huitièmes pris, cinq huitièmes restent : huit huitièmes moins trois.",
    "cours_tr_methode": "Mêmes parts : on compte ; parts différentes : on recoupe d'abord.",
    "cours_tr_erreur": "Un cinquième plus un cinquième égale deux cinquièmes : on garde des cinquièmes.",
    "cours_tr_verif": "Sept dixièmes moins deux dixièmes égale cinq ; cinq plus deux redonne sept dixièmes.",
    "tr4806_q3_corrige": "Huit douzièmes en 2 paquets de 4 : huit douzièmes égalent deux tiers.",
    "tr4807_q2_corrige": "Cinq dixièmes restent et quatre sont remis : on retrouve neuf dixièmes.",
    "tr4807_q3_corrige": "Cinq dixièmes couvrent la moitié de la bande : cinq dixièmes égalent un demi.",
    "tr4808_q1_corrige": "Un tiers, chaque tiers coupé en deux : deux sixièmes.",
    "tr4808_q2_corrige": "Un tiers plus un sixième égale deux sixièmes plus un sixième, soit trois sixièmes.",
    "tr4809_q1_corrige": "Une moitié vaut 4 huitièmes, trois quarts valent 6 huitièmes.",
    "tr4809_q2_corrige": "Quatre huitièmes plus un huitième donnent cinq huitièmes.",
    "tr4810_q1_corrige": "Un tiers égale quatre douzièmes ; un quart égale trois douzièmes.",
    "tr4811_q1_corrige": "Quatre quarts sur quatre : quatre quarts égalent 1.",
    "tr4811_q2_corrige": "Trois quarts bleus et un quart vert remplissent toute la bande.",
    "tr4812_q1_corrige": "Un quart égale deux huitièmes ; deux huitièmes plus trois huitièmes font cinq.",
    "tr4812_q3_corrige": "Cinq huitièmes mangés et trois huitièmes restants font un gâteau entier.",
    "tr4813_q3_corrige": "Deux sixièmes plus un sixième font trois ; six sixièmes moins trois sixièmes.",
    "tr4814_q1_corrige": "Une moitié et un quart : le quart est une part plus petite.",
    "tr4814_q3_corrige": "Trois quarts est plus grand qu'un demi et plus petit que 1.",
}
