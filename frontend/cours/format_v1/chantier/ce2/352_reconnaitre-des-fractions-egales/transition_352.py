# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 352 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_352_origine : chaque « = » relie des fractions $\dfrac{a}{b}$ (b ≤ 12) ou des entiers, et doit être exact.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4779] = _ex([
    (1, "Lire les deux coloriages", "Compter les parts coloriées et toutes les parts.", "1 part coloriée sur 2 ; 5 parts coloriées sur 10.",
     "[IMAGE:tr4779_q1_corrige]", r"Les fractions sont $\dfrac{1}{2}$ et $\dfrac{5}{10}$.", "Compter les parts blanches au lieu des parts coloriées."),
    (2, "Recouper chaque moitié", "Couper chaque moitié en parts égales.", "Chaque moitié coupée en 5 : 2 × 5 = 10 parts ; la moitié coloriée en contient 5.",
     "[IMAGE:tr4779_q2_corrige]", "Une moitié correspond à **cinq dixièmes**.", "Couper seulement la moitié coloriée."),
    (3, "Comparer", "Comparer les longueurs coloriées de la même unité.", r"Les portions s'arrêtent au même endroit : $\dfrac{1}{2}=\dfrac{5}{10}$.",
     "[IMAGE_2]", "Les deux fractions sont **égales**.", "Croire que 5 parts font plus qu'une part."),
    (4, "En huitièmes", "Couper chaque moitié en quatre.", r"2 × 4 = 8 parts ; une moitié en contient 4 : $\dfrac{1}{2}=\dfrac{4}{8}$.",
     "[IMAGE_3]", "Il faut colorier **4 huitièmes**.", "Colorier 2 huitièmes."),
], "Recouper chaque part ne change pas la quantité coloriée.")

ETAPES[4780] = _ex([
    (1, "Suivre les plis", "Un pli coupe chaque part en deux.", "2 parts, puis 2 × 2 = 4 parts, puis 4 × 2 = 8 parts.", "[IMAGE:tr4780_q1_corrige]",
     "Le dernier partage a **8 parts égales**.", "Croire que chaque pli ajoute 2 parts."),
    (2, "La moitié en huitièmes", "Prendre la moitié des parts.", r"La moitié de 8 parts : 4 parts, car 2 × 4 = 8 ; $\dfrac{4}{8}=\dfrac{1}{2}$.",
     "[IMAGE_2]", "Il faut colorier **4 parts sur 8**.", "Colorier 2 parts."),
    (3, "Le coloriage de Noé", "Comparer au nombre de parts nécessaire.", "Une moitié demande 4 huitièmes ; Noé n'en colorie que 3.",
     "[IMAGE:tr4780_q3_corrige]", "Non : il manque **un huitième**.", "Accepter un coloriage presque égal."),
    (4, "Trois quarts", "Couper chaque quart en deux.", "4 × 2 = 8 huitièmes ; trois quarts deviennent 3 × 2 = 6 huitièmes.", "[IMAGE_3]",
     "Il faut colorier **6 huitièmes**.", "Colorier 3 huitièmes."),
], "Chaque pli coupe toutes les parts en deux.")

ETAPES[4781] = _ex([
    (1, "Quarts en douzièmes", "Couper chaque quart en trois.", "4 × 3 = 12 parts ; un quart devient 3 petites parts.", "[IMAGE:tr4781_q1_corrige]",
     "Un quart vaut **3 douzièmes**.", "Écrire 1 douzième."),
    (2, "Tiers en neuvièmes", "Couper chaque tiers en trois.", "3 × 3 = 9 parts ; deux tiers deviennent 2 × 3 = 6 parts.", "[IMAGE:tr4781_q2_corrige]",
     "Deux tiers valent **6 neuvièmes**.", "Écrire 2 neuvièmes."),
    (3, "Les égalités", "Comparer les longueurs coloriées.", r"$\dfrac{1}{4}=\dfrac{3}{12}$ et $\dfrac{2}{3}=\dfrac{6}{9}$.", "[IMAGE_2]",
     "Les longueurs coloriées sont **les mêmes**.", "Changer le partage sans changer le nombre de parts coloriées."),
    (4, "Trois quarts en douzièmes", "Même découpage.", r"Trois quarts deviennent 3 × 3 = 9 douzièmes : $\dfrac{3}{4}=\dfrac{9}{12}$.", "[IMAGE_3]",
     "Il faut colorier **9 douzièmes**.", "Écrire 3 douzièmes."),
], "Couper chaque part en 3 multiplie par 3 le nombre de parts et le nombre de parts prises.")

ETAPES[4782] = _ex([
    (1, "Comparer à la référence", "Chercher la moitié des parts.",
     r"Moitié de 4 : 2 ; de 6 : 3 ; de 8 : 4. On retient $\dfrac{2}{4}$, $\dfrac{3}{6}$ et $\dfrac{4}{8}$.", "[IMAGE_2]",
     "**Trois fractions** représentent la moitié.", "Retenir toutes les fractions de numérateur 2."),
    (2, "Les deux refus", "Compter les parts qu'il faudrait.", "En sixièmes, il faut 3 parts, pas 2 ; en douzièmes, 6 parts, pas 5.", "[IMAGE_3]",
     r"$\dfrac{2}{6}$ et $\dfrac{5}{12}$ ne sont **pas des moitiés**.", "Accepter 5 douzièmes parce que c'est proche."),
    (3, "Une autre écriture", "Prendre la moitié des parts.", r"Six parts sur douze, car 2 × 6 = 12 : $\dfrac{6}{12}=\dfrac{1}{2}$.", "[IMAGE:tr4782_q3_corrige]",
     "Par exemple **six douzièmes**.", "Choisir 5 parts : 5 ne se partage pas en deux parts entières."),
    (4, "Les écritures du tiers", "Couper chaque tiers en 2, en 3, puis en 4.", "3 × 2 = 6 ; 3 × 3 = 9 ; 3 × 4 = 12.", "[IMAGE_4]",
     r"$\dfrac{1}{3}=\dfrac{2}{6}=\dfrac{3}{9}=\dfrac{4}{12}$.", "Changer le dénominateur sans changer le numérateur."),
], "La moitié de toutes les parts représente une moitié.")

ETAPES[4783] = _ex([
    (1, "Recouper chaque cinquième", "Couper chaque cinquième en deux.", r"5 × 2 = 10 parts ; 2 × 2 = 4 parts coloriées : $\dfrac{2}{5}=\dfrac{4}{10}$.",
     "[IMAGE_2]", "Il faut colorier **4 dixièmes**.", "Colorier 2 dixièmes."),
    (2, "La partie blanche", "Compter les parts blanches.", r"3 blanches sur 5 ; 6 blanches sur 10 : $\dfrac{3}{5}=\dfrac{6}{10}$.",
     "[IMAGE:tr4783_q2_corrige]", "Les deux fractions blanches sont **égales**.", "Oublier de couper les parts blanches."),
    (3, "Garder deux parts ?", "Comparer la taille des parts.", "Deux dixièmes ne couvrent que la moitié des 4 petites parts nécessaires.", "[IMAGE_3]",
     "Il faut **changer le nombre de parts coloriées** avec le partage.", "Garder 2 parts coloriées."),
    (4, "Quatre cinquièmes", "Même découpage.", r"4 × 2 = 8 : $\dfrac{4}{5}=\dfrac{8}{10}$ ; il reste 2 dixièmes blancs.", "[IMAGE_4]",
     "**8 dixièmes** coloriés et **2** blancs.", "Écrire 4 dixièmes."),
], "On recoupe toutes les parts, coloriées et blanches.")

ETAPES[4784] = _ex([
    (1, "Groupes de quatre", "Former des groupes égaux.", "3 × 4 = 12 ; 2 × 4 = 8.", "[IMAGE:tr4784_q1_corrige]",
     "**3 groupes**, dont **2 coloriés**.", "Former des groupes de tailles différentes."),
    (2, "Lire des tiers", "Les 3 groupes sont 3 tiers.", r"Deux groupes coloriés sur trois : $\dfrac{8}{12}=\dfrac{2}{3}$.", "[IMAGE:tr4784_q2_corrige]",
     "La quantité vaut **deux tiers**.", "Écrire deux quarts en comptant la taille des groupes."),
    (3, "Groupes de deux", "Regrouper par deux.", r"6 × 2 = 12 ; 4 × 2 = 8 : $\dfrac{8}{12}=\dfrac{4}{6}$.", "[IMAGE_2]",
     r"$\dfrac{8}{12}=\dfrac{2}{3}=\dfrac{4}{6}$.", "Oublier de regrouper les parts blanches."),
    (4, "Groupes de trois", "Regrouper par trois.", r"4 × 3 = 12 ; 3 × 3 = 9 : $\dfrac{9}{12}=\dfrac{3}{4}$.", "[IMAGE_3]",
     "Neuf douzièmes valent **trois quarts**.", "Écrire trois tiers."),
], "Regrouper des parts égales donne une autre écriture du même nombre.")

ETAPES[4785] = _ex([
    (1, "Lire chaque bande", "Compter les parts de chaque bande.", r"Une part sur deux dans A comme dans B : $\dfrac{1}{2}$.", "[IMAGE:tr4785_q1_corrige]",
     "Deux moitiés, chacune de sa bande.", "Croire que la grande bande a une plus grande fraction."),
    (2, "La phrase de Noé", "Comparer les longueurs.", "La bande A est plus longue : sa moitié est aussi plus longue.", "[IMAGE_2]",
     "La phrase de Noé est **fausse**.", "Comparer les fractions au lieu des longueurs."),
    (3, "Ce qu'il faut vérifier", "Regarder l'unité.", "Il faut des bandes entières de même longueur, partagées en parts égales.", "",
     "Même fraction **et** même unité : même longueur.", "Oublier de vérifier la taille des bandes."),
    (4, "Bandes identiques", "Comparer avec la même unité.", r"Sur deux bandes identiques, $\dfrac{1}{2}=\dfrac{2}{4}$.", "[IMAGE_3]",
     "Oui : les longueurs coloriées sont **égales**.", "Croire que 2 parts font plus qu'une part."),
], "On compare des longueurs coloriées sur la même unité.")

ETAPES[4786] = _ex([
    (1, "Lire toutes les parts", "Parts prises sur parts du partage.", r"$\dfrac{5}{5}$, $\dfrac{9}{9}$ et $\dfrac{12}{12}$.", "[IMAGE:tr4786_q1_corrige]",
     "Toutes les parts sont **prises**.", "Écrire un cinquième pour toute la bande."),
    (2, "Retrouver l'unité", "Toute la bande, c'est 1.", r"$\dfrac{5}{5}=1$, $\dfrac{9}{9}=1$ et $\dfrac{12}{12}=1$.", "[IMAGE_2]",
     "Ces trois fractions **valent 1**.", "Croire que douze douzièmes font plus que cinq cinquièmes."),
    (3, "En huitièmes", "Prendre les 8 parts.", r"$\dfrac{8}{8}=1$ : le numérateur est égal au dénominateur.", "[IMAGE:tr4786_q3_corrige]",
     "Pour l'unité, numérateur et dénominateur sont **égaux**.", "Écrire un huitième pour toute la bande."),
    (4, "En dixièmes", "L'unité, puis la moitié.", r"$\dfrac{10}{10}=1$ ; la moitié de 10 parts est 5 parts.", "[IMAGE_3]",
     "**10 dixièmes** pour l'unité, **5** pour la moitié.", "Colorier 2 dixièmes pour la moitié."),
], "Toutes les parts prises donnent l'unité entière.")

ETAPES[4787] = _ex([
    (1, "Placer A et B", "Avancer depuis 0, graduation par graduation.", "A : 3 graduations de quart ; B : 6 graduations de huitième.", "[IMAGE_2]",
     "A et B sont **au même endroit**.", "Compter les graduations à partir de 1."),
    (2, "Noé a-t-il raison ?", "Comparer les positions.", r"Même distance depuis 0 : $\dfrac{3}{4}=\dfrac{6}{8}$.", "",
     "Noé a **tort** : les fractions sont égales.", "Comparer seulement les numérateurs."),
    (3, "Recouper les quarts", "Couper chaque quart en deux.", "4 × 2 = 8 huitièmes ; 3 × 2 = 6 huitièmes.", "[IMAGE:tr4787_q3_corrige]",
     "Trois quarts valent **six huitièmes**.", "Couper seulement les quarts parcourus."),
    (4, "Deux quarts, quatre huitièmes", "Même méthode.", r"2 × 2 = 4 : $\dfrac{2}{4}=\dfrac{4}{8}$.", "[IMAGE_3]",
     "A et B sont **à la même position**.", "Placer B à la deuxième graduation."),
], "Des fractions égales se placent au même endroit d'une graduation.")

ALT = {
    "cours_tr_recouper": "Un cinquième, puis chaque cinquième coupé en deux : deux dixièmes, la même longueur.",
    "cours_tr_regrouper": "Dix douzièmes regroupés par deux : 6 groupes dont 5 coloriés, cinq sixièmes.",
    "cours_tr_methode": "Vérifier une égalité : même unité, recouper ou regrouper, même longueur coloriée.",
    "cours_tr_comparer": "Trois cinquièmes et trois dixièmes : un dixième est plus petit qu'un cinquième.",
    "tr4779_q1_corrige": "1 part sur 2 donne un demi ; 5 parts sur 10 donnent cinq dixièmes.",
    "tr4779_q2_corrige": "Chaque moitié coupée en 5 : une moitié vaut 5 dixièmes ; 2 fois 5 donne 10 parts.",
    "tr4780_q1_corrige": "Bandes de 2, 4 puis 8 parts : chaque pli double le nombre de parts.",
    "tr4780_q3_corrige": "Noé colorie 3 huitièmes ; la moitié en demande 4 : il manque un huitième.",
    "tr4781_q1_corrige": "Chaque quart coupé en trois : un quart vaut 3 douzièmes ; 4 fois 3 donne 12.",
    "tr4781_q2_corrige": "Chaque tiers coupé en trois : deux tiers valent 6 neuvièmes ; 3 fois 3 donne 9.",
    "tr4782_q3_corrige": "Six douzièmes coloriés, la moitié de la bande ; 2 fois 6 donne 12.",
    "tr4783_q2_corrige": "3 parts blanches sur 5 et 6 parts blanches sur 10 : même partie blanche.",
    "tr4784_q1_corrige": "Douze parts regroupées par quatre : 3 groupes, dont 2 coloriés.",
    "tr4784_q2_corrige": "Huit douzièmes, 3 groupes de 4, donnent deux tiers.",
    "tr4785_q1_corrige": "A : 1 part sur 2, un demi ; B : 1 part sur 2, un demi.",
    "tr4786_q1_corrige": "5 sur 5, 9 sur 9, 12 sur 12 : toutes les parts sont prises.",
    "tr4786_q3_corrige": "Huit parts prises sur huit : huit huitièmes égalent 1.",
    "tr4787_q3_corrige": "Chaque quart coupé en deux : trois quarts valent 6 huitièmes.",
}
