# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 349 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_349_origine : chaque signe « = » doit être une égalité numérique « a op b = c » exacte, à droite un entier.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4752] = _ex([
    (1, "Deux sortes de tables", "Une multiplication ne compte que des groupes égaux.",
     "Les grandes tables ont 6 places, les petites 4 : on compte chaque sorte, puis on réunit.", "[IMAGE:tr4752_q1_corrige]",
     "Deux produits, puis **une addition**.", "Compter 9 tables de 6 places : les petites n'en ont que 4."),
    (2, "Les places de chaque sorte", "Utiliser les tables de multiplication.", "5 × 6 = 30 ; 4 × 4 = 16.", "[IMAGE:tr4752_q2_corrige]",
     "**30 places** et **16 places**.", "Additionner 5 et 6 au lieu de les multiplier."),
    (3, "La capacité totale", "Réunir les deux sous-totaux, puis vérifier.", "30 + 16 = 46 ; 46 − 30 = 16.", "[IMAGE_2]",
     "La salle accueille **46 personnes**.", "Répondre 30 en oubliant les petites tables."),
    (4, "Trois tables de plus", "Calculer le nouveau groupe, puis l'ajouter.", "3 × 8 = 24 ; 46 + 24 = 70.", "[IMAGE_3]",
     "La salle accueille **70 personnes**.", "Ajouter seulement 3 ou 8 au lieu de 24 places."),
], "Une multiplication par sorte de groupes, puis une addition.")

ETAPES[4753] = _ex([
    (1, "Le plan", "Partir de la question finale.", "La monnaie dépend de la somme payée : on cherche d'abord le prix des 6 albums.",
     "[IMAGE:tr4753_q1_corrige]", "Prix des albums, puis **monnaie**.", "Retirer 8 € de 50 € : 5 albums sont oubliés."),
    (2, "Le prix des albums", "Multiplier le prix d'un album par le nombre d'albums.", "6 × 8 = 48.", "[IMAGE:tr4753_q2_corrige]",
     "Les albums coûtent **48 €**.", "Croire que 48 € est la monnaie."),
    (3, "La monnaie", "Retirer le prix de la somme donnée, puis contrôler.", "50 − 48 = 2 ; 48 + 2 = 50.", "[IMAGE_2]",
     "La classe reçoit **2 €**.", "Additionner 50 et 48."),
    (4, "L'autre classe", "Même plan : prix, puis monnaie.", "4 × 9 = 36 ; 50 − 36 = 14.", "[IMAGE_3]",
     "Elle reçoit **14 €**.", "Retirer seulement 9 € : les 4 albums ne sont pas comptés."),
], "On calcule le prix total avant la monnaie.")

ETAPES[4754] = _ex([
    (1, "Tout réunir", "Lire « tous les feutres ».", "On partage les feutres des 3 boîtes, pas ceux d'une seule : on les réunit d'abord.",
     "[IMAGE:tr4754_q1_corrige]", "Réunir, puis **partager en 4**.", "Partager 12 feutres : deux boîtes seraient oubliées."),
    (2, "Les feutres disponibles", "Multiplier le contenu d'une boîte.", "3 × 12 = 36.", "[IMAGE:tr4754_q2_corrige]",
     "**36 feutres** à partager.", "Additionner 3 et 12."),
    (3, "La part d'un groupe", "Diviser, puis vérifier par une multiplication.", "36 ÷ 4 = 9 ; 4 × 9 = 36.", "[IMAGE_2]",
     "Chaque groupe reçoit **9 feutres**.", "Répondre 36 : c'est le total, pas une part."),
    (4, "Cinq boîtes", "Même plan.", "5 × 12 = 60 ; 60 ÷ 6 = 10.", "[IMAGE_3]",
     "**10 feutres** par groupe.", "Partager une seule boîte entre les 6 groupes."),
], "On réunit toute la quantité avant de partager.")

ETAPES[4755] = _ex([
    (1, "Ce que compte le produit", "Séparer les cartes des paquets et les cartes isolées.",
     "7 × 25 compte seulement les cartes des paquets ; les 18 cartes s'ajoutent ensuite, une fois.", "[IMAGE:tr4755_q1_corrige]",
     "Multiplier, puis **ajouter 18**.", "Ajouter 18 cartes dans chaque paquet."),
    (2, "Les cartes des paquets", "Multiplier par 25.", "7 × 25 = 175, car 4 × 25 = 100 et 3 × 25 = 75.", "[IMAGE:tr4755_q2_corrige]",
     "**175 cartes** dans les paquets.", "Additionner 7 et 25."),
    (3, "Toutes les cartes", "Ajouter les cartes isolées, puis contrôler.", "175 + 18 = 193 ; 193 − 18 = 175.", "[IMAGE_2]",
     "**193 cartes** en tout.", "Répondre 175 en oubliant les 18 cartes."),
    (4, "Six paquets", "Même plan.", "6 × 25 = 150 ; 150 + 14 = 164.", "[IMAGE_3]",
     "**164 cartes** en tout.", "Multiplier aussi les 14 cartes isolées."),
], "Ce qui est hors des groupes s'ajoute une seule fois.")

ETAPES[4756] = _ex([
    (1, "Trois étapes", "Suivre l'histoire.", "Les 12 pommes font partie de ce qu'on répartit : sacs, puis toutes les pommes, puis un panier.",
     "[IMAGE:tr4756_q1_corrige]", "Multiplier, ajouter, puis **partager**.", "Partager avant d'ajouter les 12 pommes."),
    (2, "Les pommes à répartir", "Multiplier, puis ajouter.", "4 × 9 = 36 ; 36 + 12 = 48.", "[IMAGE:tr4756_q2_corrige]",
     "**48 pommes** à répartir.", "Répartir seulement les 36 pommes des sacs."),
    (3, "Un panier", "Diviser, puis vérifier.", "48 ÷ 6 = 8 ; 6 × 8 = 48.", "[IMAGE_2]",
     "**8 pommes** par panier.", "Répondre 48 : c'est toutes les pommes."),
    (4, "Cinq sacs", "Même ordre.", "5 × 8 = 40 ; 40 + 2 = 42 ; 42 ÷ 7 = 6.", "[IMAGE_3]",
     "**6 pommes** par panier.", "Ajouter 2 pommes dans chaque panier."),
], "On partage seulement quand toute la quantité est connue.")

ETAPES[4757] = _ex([
    (1, "Un seul kit", "Réunir ce que contient un kit.", "Un kit contient 6 crayons et 3 gommes : 6 + 3 = 9.", "[IMAGE:tr4757_q1_corrige]",
     "Un kit compte **9 objets**.", "Multiplier 6 par 3."),
    (2, "Les cinq kits", "Répéter le kit.", "5 × 9 = 45.", "[IMAGE_2]",
     "Il faut **45 objets**.", "Répondre 9 : c'est un seul kit."),
    (3, "Une autre organisation", "Compter chaque sorte, puis réunir.", "5 × 6 = 30 crayons ; 5 × 3 = 15 gommes ; 30 + 15 = 45.", "",
     "On retrouve **45 objets**.", "Oublier de multiplier les gommes par 5."),
    (4, "Six kits", "Même plan.", "4 + 2 = 6 ; 6 × 6 = 36.", "[IMAGE_3]",
     "Il faut **36 objets**.", "Compter les gommes d'un seul kit."),
], "Deux organisations donnent le même total : l'une vérifie l'autre.")

ETAPES[4758] = _ex([
    (1, "Trois étapes", "Repérer ce qui se répète.", "4 carnets ont le même prix ; le stylo est acheté une fois : carnets, achats, puis monnaie.",
     "[IMAGE:tr4758_q1_corrige]", "Multiplier, ajouter, puis **soustraire**.", "Multiplier aussi le prix du stylo par 4."),
    (2, "Le prix des achats", "Multiplier, puis ajouter le stylo.", "4 × 6 = 24 ; 24 + 3 = 27.", "[IMAGE:tr4758_q2_corrige]",
     "Les achats coûtent **27 €**.", "S'arrêter à 24 € et oublier le stylo."),
    (3, "La monnaie", "Retirer, puis contrôler.", "30 − 27 = 3 ; 27 + 3 = 30.", "[IMAGE_2]",
     "Lina reçoit **3 €**.", "Retirer seulement 24 € de 30 €."),
    (4, "Les achats de Noé", "Même plan.", "3 × 7 = 21 ; 21 + 2 = 23 ; 30 − 23 = 7.", "[IMAGE_3]",
     "Noé reçoit **7 €**.", "Oublier la gomme : on rendrait 2 € de trop."),
], "On ne multiplie que ce qui se répète.")

ETAPES[4759] = _ex([
    (1, "Une pochette ou toutes ?", "Lire la question.", "La question porte sur une seule pochette : on partage, puis on ajoute 3 à cette part.", "",
     "Partager, puis **ajouter 3** à une pochette.", "Ajouter 3 au total de 72 images."),
    (2, "Avant l'ajout", "Diviser.", "72 ÷ 8 = 9, car 8 × 9 = 72.", "[IMAGE:tr4759_q2_corrige]",
     "**9 images** par pochette.", "Retirer 8 de 72 au lieu de partager."),
    (3, "Le nouveau contenu", "Ajouter dans la part, puis vérifier le partage.", "9 + 3 = 12 ; contrôle : 8 × 9 = 72.", "[IMAGE_2]",
     "**12 images** par pochette.", "Répondre 9, le contenu avant l'ajout."),
    (4, "Sept pochettes", "Même plan.", "56 ÷ 7 = 8 ; 8 + 4 = 12.", "[IMAGE_3]",
     "**12 images** par pochette.", "Ajouter 4 au total de 56 images."),
], "« Dans chaque » : l'ajout se fait dans chaque part.")

ETAPES[4760] = _ex([
    (1, "Ce que Sami oublie", "Lire « les autres » crayons.", "Sami oublie les bleus et ne retire pas les abîmés : réunir, retirer, puis partager.", "",
     "Trois étapes : **réunir, retirer, partager**.", "Partager seulement les 24 crayons rouges."),
    (2, "Les crayons utilisables", "Ajouter, puis retirer.", "24 + 18 = 42 ; 42 − 6 = 36.", "[IMAGE:tr4760_q2_corrige]",
     "**36 crayons** à partager.", "Retirer les 6 crayons après le partage."),
    (3, "La part d'un enfant", "Diviser, puis vérifier toute l'histoire.", "36 ÷ 4 = 9 ; 4 × 9 = 36 ; 36 + 6 = 42.", "[IMAGE_2]",
     "Chaque enfant reçoit **9 crayons**.", "Répondre 36 : c'est le total à partager."),
    (4, "L'autre boîte", "Même ordre.", "30 + 15 = 45 ; 45 − 5 = 40 ; 40 ÷ 8 = 5.", "[IMAGE_3]",
     "**5 crayons** par enfant.", "Partager les 45 crayons, abîmés compris."),
], "On réunit, on retire ce qui ne compte pas, puis on partage.")

ALT = {
    "cours_tr_tables": "3 fois 8 donne 24, 2 fois 5 donne 10, et 24 plus 10 donne 34.",
    "cours_tr_partage": "2 fois 9 donne 18 billes, partagées en 3 : 6 billes chacun.",
    "cours_tr_monnaie": "2 livres à 8 euros coûtent 16 euros ; sur 20 euros, on rend 4 euros.",
    "cours_tr_kit": "Un collier de 4 plus 3 perles, soit 7 ; 5 colliers font 35 perles.",
    "cours_tr_ordre": "Trois étapes dans l'ordre : réunir, retirer, puis partager à la fin.",
    "tr4752_q1_corrige": "Tables de 6, tables de 4, puis une addition des deux produits.",
    "tr4752_q2_corrige": "5 fois 6 donne 30 places, 4 fois 4 donne 16 places.",
    "tr4753_q1_corrige": "D'abord le prix des albums, puis la monnaie par soustraction.",
    "tr4753_q2_corrige": "6 fois 8 donne 48 euros d'achats.",
    "tr4754_q1_corrige": "Réunir les 3 boîtes, puis partager en 4 parts égales.",
    "tr4754_q2_corrige": "3 fois 12 donne 36 feutres disponibles.",
    "tr4755_q1_corrige": "7 paquets de 25 : les cartes des paquets ; plus 18 cartes à côté.",
    "tr4755_q2_corrige": "7 fois 25 donne 175 cartes dans les paquets.",
    "tr4756_q1_corrige": "Les sacs, puis toutes les pommes, puis la part d'un panier.",
    "tr4756_q2_corrige": "4 fois 9 donne 36, puis 36 plus 12 donne 48 pommes.",
    "tr4757_q1_corrige": "6 crayons plus 3 gommes donne 9 objets dans un kit.",
    "tr4758_q1_corrige": "Les carnets, puis tous les achats, puis la monnaie.",
    "tr4758_q2_corrige": "4 fois 6 donne 24 euros, plus 3 euros donne 27 euros.",
    "tr4759_q2_corrige": "72 divisé par 8 donne 9 images par pochette.",
    "tr4760_q2_corrige": "24 plus 18 donne 42 crayons, moins 6 donne 36 crayons.",
}
