# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 351 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_351_origine : chaque « = » est une égalité « a op b = c » exacte ; les codes s'écrivent avec un trait d'union
# insécable (U+2011), posé ici automatiquement par _ex().
import re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    s = "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"
    return re.sub(r"(?<=[A-Z1-6])-(?=[A-Z1-6])", "‑", s)


ETAPES[4770] = _ex([
    (1, "Fixer la lettre A", "Garder A et parcourir les nombres.", "A avec 1, puis A avec 2.", "[IMAGE:tr4770_q1_corrige]",
     "Avec A : **A1 et A2**.", "Écrire 1A : le code commence par la lettre."),
    (2, "Toutes les lignes", "Recommencer avec B, puis avec C.", "B1, B2 ; C1, C2.", "[IMAGE_2]",
     "**A1, A2, B1, B2, C1, C2**.", "Oublier une lettre."),
    (3, "Compter", "Multiplier les nombres d'options.", "3 × 2 = 6 : chaque lettre a ses 2 nombres, aucun code n'est répété.",
     "[IMAGE:tr4770_q3_corrige]", "Il y a **6 codes** différents.", "Additionner 3 et 2."),
    (4, "La lettre D", "Ajouter seulement les nouveaux codes.", "D1 et D2 ; 6 + 2 = 8, et 4 × 2 = 8.", "[IMAGE_3]",
     "Il y a **8 codes** en tout.", "Écrire seulement D1."),
], "On fixe la première option, puis on parcourt toutes les autres.")

ETAPES[4771] = _ex([
    (1, "Fixer la vanille", "Garder V et parcourir les fruits.", "V-P et V-B ; on recommence avec F, C et N.", "[IMAGE:tr4771_q1_corrige]",
     "**V-P et V-B**, puis le même parcours.", "Écrire P-V : le yaourt vient d'abord."),
    (2, "Les desserts de départ", "Multiplier yaourts et fruits.", "4 × 2 = 8.", "[IMAGE_2]",
     "**8 desserts** différents.", "Additionner 4 et 2."),
    (3, "Avec le kiwi", "Compter les nouveautés, puis contrôler.", "V-K, F-K, C-K, N-K : 8 + 4 = 12 ; 4 × 3 = 12.", "[IMAGE:tr4771_q3_corrige]",
     "**4 nouveaux** desserts, soit **12** en tout.", "Ajouter un seul dessert au kiwi."),
    (4, "Un yaourt abricot", "Même méthode.", "A-P, A-B, A-K : 12 + 3 = 15 ; 5 × 3 = 15.", "[IMAGE_3]",
     "**15 desserts** différents.", "Oublier le kiwi avec l'abricot."),
], "Une option de plus : on compte ses nouveaux couples.")

ETAPES[4772] = _ex([
    (1, "Le doublon", "Chercher un code écrit deux fois.", "R-N est au début et à la fin : tee-shirt rouge, short noir.", "[IMAGE:tr4772_q1_corrige]",
     "Le doublon est **R-N**.", "Compter cette tenue deux fois."),
    (2, "Le code manquant", "Remplir chaque case une fois.", "La ligne V doit contenir V-N, V-G, V-C et V-M : V-M manque.", "[IMAGE_2]",
     "On remplace le dernier R-N par **V-M**.", "Garder les deux R-N."),
    (3, "Compter", "Multiplier, puis comparer à la liste.", "3 × 4 = 12 ; Lina avait 12 écritures, mais 11 tenues différentes.",
     "[IMAGE:tr4772_q3_corrige]", "**12 tenues** différentes.", "Croire qu'une liste de 12 codes est forcément juste."),
    (4, "Un tee-shirt jaune", "Même méthode.", "J-N, J-G, J-C, J-M : 12 + 4 = 16 ; 4 × 4 = 16.", "[IMAGE_3]",
     "**16 tenues** différentes.", "Ajouter une seule tenue."),
], "Le bon nombre de codes ne prouve pas qu'il n'y a ni oubli ni doublon.")

ETAPES[4773] = _ex([
    (1, "Lire B-L", "Lire le fond, puis le symbole.", "B-L : fond bleu, lune. Lignes : couleurs ; colonnes : symboles.", "[IMAGE:tr4773_q1_corrige]",
     "**Un drapeau bleu avec une lune**.", "Prendre L pour la couleur du fond."),
    (2, "Tous les drapeaux", "Associer chaque fond aux 5 symboles.", "R-C, R-T, R-L, R-D, R-E ; B-C, B-T, B-L, B-D, B-E.", "[IMAGE_2]",
     "**10 codes**, un par case.", "Oublier le losange D."),
    (3, "Compter", "Compter par lignes, puis par colonnes.", "2 × 5 = 10 ; 5 × 2 = 10.", "[IMAGE:tr4773_q3_corrige]",
     "**10 drapeaux** différents.", "Additionner 2 et 5."),
    (4, "Un fond vert", "Même méthode.", "V-C, V-T, V-L, V-D, V-E : 10 + 5 = 15 ; 3 × 5 = 15.", "[IMAGE_3]",
     "**15 drapeaux** différents.", "Ajouter un seul drapeau vert."),
], "Lignes × colonnes : on compte toutes les cases du tableau.")

ETAPES[4774] = _ex([
    (1, "Lire un menu", "Un menu complet a trois choix.", "S-P-Y : soupe, pâtes, yaourt. S-P n'a pas de dessert.", "[IMAGE:tr4774_q1_corrige]",
     "**Soupe, pâtes, yaourt** ; S-P est incomplet.", "Accepter un code de deux lettres."),
    (2, "Toutes les branches", "Terminer chaque chemin.", "S-P-F, S-P-Y, S-R-F, S-R-Y, S-O-F, S-O-Y, puis les mêmes avec T.", "[IMAGE_2]",
     "Chaque chemin finit par **un dessert**.", "Arrêter un chemin au plat."),
    (3, "Compter", "Compter pour une entrée, puis pour deux.", "3 × 2 = 6 ; 2 × 6 = 12.", "[IMAGE:tr4774_q3_corrige]",
     "**12 menus** complets.", "Additionner 2, 3 et 2."),
    (4, "Sans salade", "Garder seulement la soupe.", "Il reste les 6 menus qui commencent par S.", "[IMAGE_3]",
     "**6 menus**.", "Répondre 12 sans retirer la salade."),
], "Chaque étage de l'arbre multiplie le nombre de chemins.")

ETAPES[4775] = _ex([
    (1, "Le bon code", "Un choix par catégorie.", "R-C-G : chapeau, haut, pantalon. R-C : pas de pantalon. R-C-G-N : deux pantalons.",
     "[IMAGE:tr4775_q1_corrige]", "Seul **R-C-G** est complet.", "Accepter R-C-G-N."),
    (2, "Tous les costumes", "Pour un chapeau, puis pour deux.", "R-C-G, R-C-N, R-V-G, R-V-N, puis les mêmes avec B : 2 × 4 = 8.", "[IMAGE_2]",
     "**8 costumes**.", "Oublier le haut vert V."),
    (3, "Le chapeau jaune", "Compter les nouveautés, puis contrôler.", "J-C-G, J-C-N, J-V-G, J-V-N : 8 + 4 = 12 ; 3 × 4 = 12.",
     "[IMAGE:tr4775_q3_corrige]", "**12 costumes**.", "Ajouter un seul costume."),
    (4, "Un seul haut", "Même méthode.", "3 chapeaux, 1 haut, 2 pantalons : 3 × 2 = 6.", "[IMAGE_3]",
     "**6 costumes**.", "Garder le haut vert."),
], "Un code complet : un choix par catégorie, ni plus ni moins.")

ETAPES[4776] = _ex([
    (1, "L'addition de Noé", "Distinguer options et couples.", "3 + 4 = 7 compte les pains et les garnitures, pas les sandwichs.",
     "[IMAGE:tr4776_q1_corrige]", "Il faut compter **les couples**.", "Additionner les catégories."),
    (2, "Tous les sandwichs", "Remplir le tableau.", "R-F, R-O, R-T, R-J ; L-F, L-O, L-T, L-J ; C-F, C-O, C-T, C-J : 3 × 4 = 12.", "[IMAGE_2]",
     "**12 sandwichs**.", "Oublier le pain complet C."),
    (3, "Par garniture", "Fixer la garniture.", "Chaque garniture va avec 3 pains : 4 × 3 = 12.", "[IMAGE:tr4776_q3_corrige]",
     "On retrouve **12 sandwichs**.", "Accepter deux totaux différents."),
    (4, "Un pain aux céréales", "Même méthode.", "E-F, E-O, E-T, E-J : 12 + 4 = 16 ; 4 × 4 = 16.", "[IMAGE_3]",
     "**16 sandwichs**.", "Additionner 4 et 4."),
], "On multiplie les nombres d'options, on ne les additionne pas.")

ETAPES[4777] = _ex([
    (1, "Fixer le nombre 2", "Parcourir les lettres.", "A2, B2, C2 : la lettre reste en premier.", "[IMAGE:tr4777_q1_corrige]",
     "**A2, B2, C2**.", "Écrire 2A."),
    (2, "Tous les résultats", "Remplir le tableau.", "A1, A2, A3 ; B1, B2, B3 ; C1, C2, C3 : 3 × 3 = 9.", "[IMAGE_2]",
     "**9 résultats**.", "Additionner 3 et 3."),
    (3, "A1 et 1A", "Garder le codage choisi.", "A1 et 1A décrivent les mêmes roues ; le codage met la lettre d'abord.", "[IMAGE:tr4777_q3_corrige]",
     "1A n'est **pas un nouveau résultat**.", "Compter deux fois les mêmes choix."),
    (4, "Un nombre de plus", "Même méthode.", "A4, B4, C4 : 9 + 3 = 12 ; 3 × 4 = 12.", "[IMAGE_3]",
     "**12 résultats**.", "Ajouter un seul résultat."),
], "Un même choix s'écrit d'une seule façon.")

ETAPES[4778] = _ex([
    (1, "Deux organisations", "Chercher deux nombres dont le produit fait 12.",
     "3 couleurs R, B, V avec 4 formes C, T, L, E ; ou 2 chapeaux A, B avec 6 foulards numérotés de 1 à 6.", "[IMAGE:tr4778_q1_corrige]",
     "**3 avec 4** et **2 avec 6**.", "Prendre 6 et 6 options : cela donne 36 couples."),
    (2, "Le tableau", "Fixer la couleur.", "R-C, R-T, R-L, R-E ; B-C, B-T, B-L, B-E ; V-C, V-T, V-L, V-E.", "[IMAGE_2]",
     "**12 couples**, chacun une fois.", "Écrire deux fois un couple."),
    (3, "Vérifier", "Multiplier, puis cocher chaque case une fois.", "3 × 4 = 12 ; 2 × 6 = 12.", "[IMAGE:tr4778_q3_corrige]",
     "Les deux organisations donnent **12 couples**.", "Oublier une ligne du tableau."),
    (4, "Une troisième", "Avec 4 options, chercher le second nombre.", "4 × 3 = 12 : il faut 3 options.", "[IMAGE_3]",
     "**4 couleurs et 3 formes**.", "Prendre 8 options pour que 4 et 8 fassent 12."),
], "12 couples : deux nombres dont le produit fait 12.")

ALT = {
    "cours_tr_fixer": "M avec 4, 5, 6 donne M4, M5, M6 ; N donne N4, N5, N6.",
    "cours_tr_addition": "2 plus 3 donne 5 et compte les options ; 2 fois 3 donne 6 et compte les couples.",
    "cours_tr_ajout": "4 plus 2 donne 6 couples ; 2 chapeaux et 3 écharpes donnent aussi 6.",
    "cours_tr_doublon": "M4, M5, M4 : M4 deux fois ; corrigé M4, M5, M6, chaque code une fois.",
    "cours_tr_ordre": "M4 : la lettre puis le nombre ; 4M est une autre écriture des mêmes choix.",
    "tr4770_q1_corrige": "La lettre A donne les codes A1 et A2.",
    "tr4770_q3_corrige": "3 fois 2 donne 6 codes : 3 lettres, 2 nombres pour chacune.",
    "tr4771_q1_corrige": "La vanille donne V-P et V-B ; même parcours pour F, C et N.",
    "tr4771_q3_corrige": "V-K, F-K, C-K, N-K ; 8 plus 4 donne 12 ; 4 fois 3 donne 12.",
    "tr4772_q1_corrige": "R-N écrit deux fois ne compte qu'une seule tenue.",
    "tr4772_q3_corrige": "3 fois 4 donne 12 tenues ; 12 écritures dont 11 différentes.",
    "tr4773_q1_corrige": "B-L : fond bleu et lune ; lignes pour les couleurs, colonnes pour les symboles.",
    "tr4773_q3_corrige": "2 fois 5 donne 10 par lignes ; 5 fois 2 donne 10 par colonnes.",
    "tr4774_q1_corrige": "S-P-Y : soupe, pâtes, yaourt ; S-P : il manque le dessert.",
    "tr4774_q3_corrige": "3 fois 2 donne 6 menus pour une entrée ; 2 fois 6 donne 12 menus.",
    "tr4775_q1_corrige": "R-C-G complet ; R-C sans pantalon ; R-C-G-N avec un pantalon en trop.",
    "tr4775_q3_corrige": "J-C-G, J-C-N, J-V-G, J-V-N ; 8 plus 4 donne 12 ; 3 fois 4 donne 12.",
    "tr4776_q1_corrige": "3 plus 4 donne 7 options ; 3 fois 4 donne 12 sandwichs.",
    "tr4776_q3_corrige": "4 fois 3 donne 12 sandwichs en fixant la garniture.",
    "tr4777_q1_corrige": "Le nombre 2 donne A2, B2, C2 ; la lettre reste en premier.",
    "tr4777_q3_corrige": "A1 : la lettre puis le nombre ; 1A : mêmes choix, même résultat.",
    "tr4778_q1_corrige": "3 couleurs avec 4 formes ; 2 chapeaux avec 6 foulards.",
    "tr4778_q3_corrige": "3 fois 4 donne 12 couples ; 2 fois 6 donne 12 couples.",
}
