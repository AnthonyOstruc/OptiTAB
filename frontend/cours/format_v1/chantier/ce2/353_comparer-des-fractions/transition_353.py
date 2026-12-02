# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 353 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_353_origine : chaque comparaison est écrite dans un seul bloc $…$ (fractions de dénominateur ≤ 12) et doit être
# exacte ; hors formules, un « = » n'apparaît que dans un produit « a × b = c ».
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4788] = _ex([
    (1, "Une seule part", "Comparer la taille d'une part.", "Une unité partagée en 8 donne des parts plus petites qu'en 4.", "[IMAGE:tr4788_q1_corrige]",
     "Un huitième est **plus petit** qu'un quart.", "Croire que 8 donne des parts plus grandes que 4."),
    (2, "Trois parts", "Même numérateur : regarder la taille des parts.", r"Trois petites parts contre trois grandes : $\dfrac{3}{8}<\dfrac{3}{4}$.",
     "[IMAGE:tr4788_q2_corrige]", "Trois huitièmes sont **plus petits** que trois quarts.", "Écrire le signe à l'envers."),
    (3, "Avec des huitièmes", "Recouper les quarts.", r"3 × 2 = 6 : $\dfrac{3}{4}=\dfrac{6}{8}$, et $\dfrac{3}{8}<\dfrac{6}{8}$.", "[IMAGE_2]",
     "La comparaison est **vérifiée**.", "Oublier de recouper les quarts blancs."),
    (4, "Cinq huitièmes et trois quarts", "Même méthode.", r"$\dfrac{3}{4}=\dfrac{6}{8}$ et $\dfrac{5}{8}<\dfrac{6}{8}$.", "[IMAGE_3]",
     r"$\dfrac{5}{8}<\dfrac{3}{4}$.", "Comparer 5 et 3 sans regarder la taille des parts."),
], "Même numérateur : la fraction aux plus petites parts est la plus petite.")

ETAPES[4789] = _ex([
    (1, "Des douzièmes", "Même dénominateur : comparer les numérateurs.", r"Parts de même taille, 5 contre 8 : $\dfrac{5}{12}<\dfrac{8}{12}$.",
     "[IMAGE:tr4789_q1_corrige]", "Cinq douzièmes sont **plus petits**.", "Comparer les dénominateurs, qui sont égaux."),
    (2, "Des dixièmes", "Même méthode.", r"7 parts contre 3 : $\dfrac{7}{10}>\dfrac{3}{10}$.", "[IMAGE_2]",
     "Sept dixièmes sont **plus grands**.", r"Écrire $<$ à la place de $>$."),
    (3, "Entre les deux", "Choisir un numérateur entre 5 et 8.", r"Par exemple 6 : $\dfrac{5}{12}<\dfrac{6}{12}<\dfrac{8}{12}$.", "[IMAGE_3]",
     "Six ou sept douzièmes **conviennent**.", "Choisir 5 ou 8 : ce n'est pas strictement entre."),
    (4, "Ranger des neuvièmes", "Comparer les numérateurs.", r"$\dfrac{2}{9}<\dfrac{4}{9}<\dfrac{7}{9}$.", "[IMAGE_4]",
     "Ordre croissant : **2, 4, puis 7 neuvièmes**.", "Ranger dans l'ordre décroissant."),
], "Mêmes parts : la plus grande fraction a le plus grand numérateur.")

ETAPES[4790] = _ex([
    (1, "Une seule part", "Même numérateur : comparer une part.", r"Un tiers est plus grand qu'un neuvième : $\dfrac{2}{3}>\dfrac{2}{9}$.",
     "[IMAGE:tr4790_q1_corrige]", "Deux tiers sont **plus grands**.", "Croire que 9 donne des parts plus grandes."),
    (2, "Cinq parts", "Même méthode.", r"Un douzième est plus petit qu'un huitième : $\dfrac{5}{8}>\dfrac{5}{12}$.", "[IMAGE:tr4790_q2_corrige]",
     "Cinq huitièmes sont **plus grands**.", "Choisir la fraction au plus grand dénominateur."),
    (3, "Vérifier en neuvièmes", "Recouper les tiers.", r"2 × 3 = 6 : $\dfrac{2}{3}=\dfrac{6}{9}$, et $\dfrac{6}{9}>\dfrac{2}{9}$.", "[IMAGE_2]",
     "La comparaison est **confirmée**.", "Oublier de recouper les tiers blancs."),
    (4, "Quatre parts", "Ranger selon la taille des parts.", "Les dixièmes sont les plus petites parts, puis les huitièmes, puis les cinquièmes.", "[IMAGE_3]",
     r"$\dfrac{4}{10}<\dfrac{4}{8}<\dfrac{4}{5}$.", "Ranger selon les dénominateurs croissants."),
], "Même numérateur : plus le dénominateur est grand, plus la fraction est petite.")

ETAPES[4791] = _ex([
    (1, "Un partage commun", "Couper chaque cinquième en deux.", "5 × 2 = 10 petites parts ; un cinquième vaut deux dixièmes.", "[IMAGE:tr4791_q1_corrige]",
     "On utilise **des dixièmes**.", "Couper seulement les parts coloriées."),
    (2, "Comparer", "Recouper, puis comparer les numérateurs.", r"2 × 2 = 4 : $\dfrac{2}{5}=\dfrac{4}{10}$, et $\dfrac{4}{10}<\dfrac{5}{10}$.", "[IMAGE_2]",
     r"$\dfrac{2}{5}<\dfrac{5}{10}$.", "Comparer 2 et 5 sans recouper."),
    (3, "La moitié", "Repérer la moitié des parts.", "Cinq dixièmes font la moitié, car 2 × 5 = 10 ; quatre dixièmes s'arrêtent avant.", "[IMAGE:tr4791_q3_corrige]",
     "Seuls les **cinq dixièmes** atteignent la moitié.", "Croire que deux cinquièmes font la moitié."),
    (4, "Quatre cinquièmes et sept dixièmes", "Même méthode.", r"4 × 2 = 8 : $\dfrac{4}{5}=\dfrac{8}{10}$, et $\dfrac{8}{10}>\dfrac{7}{10}$.", "[IMAGE_3]",
     r"$\dfrac{4}{5}>\dfrac{7}{10}$.", "Comparer 4 et 7 directement."),
], "Pour comparer, on recoupe en parts de même taille.")

ETAPES[4792] = _ex([
    (1, "En douzièmes", "Recouper chaque fraction.", r"$\dfrac{1}{2}=\dfrac{6}{12}$ ; 2 × 4 = 8, donc $\dfrac{2}{3}=\dfrac{8}{12}$.", "[IMAGE:tr4792_q1_corrige]",
     "Les repères sont **6 et 8 douzièmes**.", "Écrire deux tiers comme deux douzièmes."),
    (2, "Ranger", "Comparer les numérateurs en douzièmes.", r"$\dfrac{6}{12}<\dfrac{7}{12}<\dfrac{8}{12}$, donc $\dfrac{1}{2}<\dfrac{7}{12}<\dfrac{2}{3}$.", "",
     "Sept douzièmes sont **entre** la moitié et deux tiers.", "Comparer 1, 7 et 2, les numérateurs de départ."),
    (3, "Sur la graduation", "Lire les positions.", "Sixième, septième, puis huitième graduation : le point des sept douzièmes est entre les deux autres.", "[IMAGE_2]",
     "L'encadrement est **confirmé**.", "Compter les graduations à partir de 1."),
    (4, "Deux tiers et trois quarts", "Recouper les quarts.", r"3 × 3 = 9 : $\dfrac{3}{4}=\dfrac{9}{12}$, et $\dfrac{8}{12}<\dfrac{9}{12}$.", "[IMAGE_3]",
     r"$\dfrac{2}{3}<\dfrac{3}{4}$.", "Dire que les deux fractions sont égales."),
], "Des parts de même taille permettent d'encadrer une fraction.")

ETAPES[4793] = _ex([
    (1, "Les positions", "Avancer d'une graduation par quart.", r"Les quatre quarts arrivent sur 1 : $\dfrac{4}{4}=1$.", "[IMAGE_2]",
     "Quatre quarts représentent **l'unité**.", "Placer quatre quarts après 1."),
    (2, "Ordre croissant", "Mêmes parts : comparer les numérateurs.", r"$\dfrac{1}{4}<\dfrac{2}{4}<\dfrac{3}{4}<\dfrac{4}{4}$.", "",
     "L'ordre croissant se lit **vers la droite**.", "Ranger dans l'ordre de l'énoncé."),
    (3, "Ordre décroissant", "Partir de l'unité et revenir vers 0.", r"$\dfrac{4}{4}>\dfrac{3}{4}>\dfrac{2}{4}>\dfrac{1}{4}$.", "[IMAGE:tr4793_q3_corrige]",
     "Seul **le sens de lecture** change.", r"Garder le signe $<$ dans l'ordre décroissant."),
    (4, "Des sixièmes", "Même méthode.", r"$\dfrac{1}{6}<\dfrac{3}{6}<\dfrac{5}{6}<\dfrac{6}{6}$.", "[IMAGE_3]",
     "Six sixièmes sont **sur 1**.", "Oublier six sixièmes, placés sur 1."),
], "Croissant : vers la droite ; décroissant : vers la gauche.")

ETAPES[4794] = _ex([
    (1, "Le tiers en sixièmes", "Couper chaque tiers en deux.", r"Les gâteaux ont la même taille : $\dfrac{1}{3}=\dfrac{2}{6}$.", "[IMAGE:tr4794_q1_corrige]",
     "La part de Sami vaut **deux sixièmes**.", "Écrire un sixième."),
    (2, "Comparer", "Comparer en sixièmes.", r"Deux sixièmes de chaque côté : $\dfrac{2}{6}=\dfrac{1}{3}$.", "[IMAGE_2]",
     "Ils mangent **la même quantité**.", "Dire que Lina mange plus."),
    (3, "L'erreur de Noé", "Regarder la taille des morceaux.", "Le morceau de Sami est un tiers : il vaut deux sixièmes.", "[IMAGE:tr4794_q3_corrige]",
     "Noé compte les morceaux **sans regarder leur taille**.", "Compter seulement les morceaux."),
    (4, "La part de Zoé", "Comparer en sixièmes.", r"$\dfrac{1}{3}=\dfrac{2}{6}$ et $\dfrac{3}{6}>\dfrac{2}{6}$.", "[IMAGE_3]",
     "**Zoé** mange plus que Sami.", "Comparer 3 et 1 directement."),
], "On compare des quantités, pas des nombres de morceaux.")

ETAPES[4795] = _ex([
    (1, "En dixièmes", "Couper chaque cinquième en deux.", r"3 × 2 = 6 : $\dfrac{3}{5}=\dfrac{6}{10}$.", "[IMAGE:tr4795_q1_corrige]",
     "Le premier coloriage vaut **six dixièmes**.", "Écrire trois dixièmes."),
    (2, "La plus coloriée", "Comparer en dixièmes.", r"$\dfrac{6}{10}<\dfrac{7}{10}$, donc $\dfrac{3}{5}<\dfrac{7}{10}$.", "[IMAGE_2]",
     "La **seconde bande** est la plus coloriée.", "Comparer 5 et 10 : le dénominateur ne dit pas la quantité coloriée."),
    (3, "Le blanc", "Compter les parts blanches.", r"4 dixièmes blancs contre 3 : $\dfrac{4}{10}>\dfrac{3}{10}$.", "[IMAGE:tr4795_q3_corrige]",
     "La **première bande** garde le plus de blanc.", "Croire que la plus coloriée garde aussi le plus de blanc."),
    (4, "Trois coloriages", "Tout écrire en dixièmes.", r"$\dfrac{1}{2}=\dfrac{5}{10}$ ; donc $\dfrac{1}{2}<\dfrac{3}{5}<\dfrac{7}{10}$.", "[IMAGE_3]",
     r"$\dfrac{1}{2}<\dfrac{3}{5}<\dfrac{7}{10}$.", "Oublier d'écrire la moitié en dixièmes."),
], "Plus de colorié, moins de blanc : les deux comparaisons sont inverses.")

ETAPES[4796] = _ex([
    (1, "Les dénominateurs", "Un dénominateur dit la taille des parts.", "Dans la même unité, 12 parts sont plus petites que 6 parts.", "[IMAGE_3]",
     "Noé confond **le nombre de parts et leur taille**.", "Croire que 12 donne des parts plus grandes."),
    (2, "En douzièmes", "Couper chaque sixième en deux.", r"4 × 2 = 8 : $\dfrac{4}{6}=\dfrac{8}{12}$.", "[IMAGE:tr4796_q2_corrige]",
     "Quatre sixièmes valent **huit douzièmes**.", "Écrire quatre douzièmes."),
    (3, "Corriger Noé", "Comparer en douzièmes.", r"$\dfrac{4}{12}<\dfrac{8}{12}$, donc $\dfrac{4}{12}<\dfrac{4}{6}$.", "[IMAGE_2]",
     "Noé a **tort** : quatre douzièmes sont plus petits.", "Comparer seulement 12 et 6."),
    (4, "Un tiers", "Recouper le tiers en douzièmes.", r"Un tiers vaut 4 douzièmes : $\dfrac{1}{3}=\dfrac{4}{12}$, et $\dfrac{3}{12}<\dfrac{4}{12}$.", "[IMAGE_4]",
     "Noé a **encore tort**.", "Comparer 3 et 1 directement."),
], "Un grand dénominateur veut dire des parts plus petites.")

ALT = {
    "cours_tr_signes": "Le signe plus petit que, le signe plus grand que et le signe égal.",
    "cours_tr_cas": "Même dénominateur : les numérateurs ; même numérateur : la taille des parts ; sinon, recouper.",
    "cours_tr_recouper": "Un quart recoupé en trois douzièmes, plus petit que cinq douzièmes.",
    "cours_tr_graduation": "Un tiers et deux tiers placés sur une règle de 0 à 1 : un tiers est plus petit.",
    "cours_meme_numerateur": "Deux sixièmes, deux quarts, deux tiers : des parts de plus en plus grandes.",
    "tr4788_q1_corrige": "Un quart et un huitième de deux bandes identiques : le huitième est plus petit.",
    "tr4788_q2_corrige": "3 petites parts contre 3 grandes : trois huitièmes plus petits que trois quarts.",
    "tr4789_q1_corrige": "5 douzièmes contre 8 douzièmes : cinq douzièmes sont plus petits.",
    "tr4790_q1_corrige": "Un tiers et un neuvième : deux tiers plus grands que deux neuvièmes.",
    "tr4790_q2_corrige": "Un huitième et un douzième : cinq huitièmes plus grands que cinq douzièmes.",
    "tr4791_q1_corrige": "Cinq cinquièmes, chacun coupé en deux : dix dixièmes.",
    "tr4791_q3_corrige": "Cinq dixièmes atteignent la moitié, quatre dixièmes s'arrêtent avant.",
    "tr4792_q1_corrige": "Un demi égale six douzièmes ; deux tiers égalent huit douzièmes.",
    "tr4793_q3_corrige": "Quatre quarts, trois quarts, deux quarts, un quart : ordre décroissant.",
    "tr4794_q1_corrige": "Le tiers de Sami, coupé en deux, vaut deux sixièmes.",
    "tr4794_q3_corrige": "Lina a 2 morceaux, des sixièmes ; Sami 1 morceau deux fois plus grand.",
    "tr4795_q1_corrige": "Trois cinquièmes, chaque cinquième coupé en deux : six dixièmes.",
    "tr4795_q3_corrige": "4 dixièmes blancs contre 3 dixièmes blancs.",
    "tr4796_q2_corrige": "Quatre sixièmes, chaque sixième coupé en deux : huit douzièmes.",
}
