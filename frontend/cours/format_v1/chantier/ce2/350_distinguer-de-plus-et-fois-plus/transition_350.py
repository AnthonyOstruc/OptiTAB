# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 350 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_350_origine : chaque signe « = » doit être une égalité numérique « a op b = c » exacte, à droite un entier.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4761] = _ex([
    (1, "Deux sens du nombre 3", "Lire chaque comparaison.", "Pour Noé, 3 compte des billes ajoutées ; pour Sami, 3 compte des groupes de 7 billes.",
     "[IMAGE:tr4761_q1_corrige]", "Noé : **un supplément**. Sami : **3 groupes égaux**.", "Calculer les deux de la même façon."),
    (2, "Les billes de Noé et de Sami", "Ajouter le supplément, multiplier pour les groupes.", "7 + 3 = 10 ; 3 × 7 = 21.", "[IMAGE_2]",
     "Noé a **10 billes**, Sami **21 billes**.", "Écrire 10 billes pour Sami."),
    (3, "Vérifier", "Retrouver le supplément et un groupe.", "10 − 7 = 3 ; 21 ÷ 3 = 7.", "[IMAGE:tr4761_q3_corrige]",
     "Les deux comparaisons sont **respectées**.", "Vérifier seulement une des deux réponses."),
    (4, "Zoé et Tom", "Même lecture.", "7 + 4 = 11 ; 4 × 7 = 28.", "[IMAGE_3]",
     "Zoé a **11 billes**, Tom **28 billes**.", "Multiplier pour Zoé."),
], "« De plus » : on ajoute. « Fois autant » : on répète la référence.")

ETAPES[4762] = _ex([
    (1, "La référence", "Dire « 4 fois plus cher » avec des prix égaux.", "Le coffret vaut autant que 4 albums : la référence est l'album à 12 €.",
     "[IMAGE:tr4762_q1_corrige]", "Le coffret vaut **4 prix de l'album**.", "Prendre le coffret comme référence."),
    (2, "Le prix du coffret", "Multiplier la référence.", "4 × 12 = 48.", "[IMAGE_2]",
     "Le coffret coûte **48 €**.", "Écrire 16 € en ajoutant 4 €."),
    (3, "Pourquoi pas 4 € de plus ?", "Comparer les deux calculs.", "12 + 4 = 16 donne 4 € de plus ; 4 fois plus demande 4 prix de 12 €.", "",
     "Ajouter 4 € ne fait **pas 4 fois plus**.", "Confondre « fois plus » et « de plus »."),
    (4, "L'atlas", "Même méthode.", "3 × 15 = 45.", "[IMAGE_3]",
     "L'atlas coûte **45 €**.", "Écrire 18 € en ajoutant 3 €."),
], "« Fois plus cher » : on multiplie le prix de référence.")

ETAPES[4763] = _ex([
    (1, "Une ou sept pochettes ?", "Lire qui a la grande quantité.", "Les 56 cartes de la boîte valent 7 pochettes égales : on partage en 7.",
     "[IMAGE:tr4763_q1_corrige]", "Sept pochettes : **une division**.", "Multiplier 56 par 7."),
    (2, "Le contenu de la pochette", "Partager en 7 parts égales.", "56 ÷ 7 = 8, car 7 × 8 = 56.", "[IMAGE_2]",
     "La pochette contient **8 cartes**.", "Retirer 7 de 56."),
    (3, "Reconstituer la boîte", "Répéter la pochette 7 fois.", "7 × 8 = 56.", "[IMAGE:tr4763_q3_corrige]",
     "On retrouve **56 cartes**.", "Oublier de vérifier."),
    (4, "Une autre boîte", "Même méthode.", "54 ÷ 6 = 9 ; 6 × 9 = 54.", "[IMAGE_3]",
     "La pochette contient **9 cartes**.", "Calculer 54 − 6."),
], "Pour la petite quantité, on partage la grande en parts égales.")

ETAPES[4764] = _ex([
    (1, "Le plus long", "Lire la phrase dans le bon sens.", "Le rouge mesure 6 cm de plus que le bleu : le rouge est le plus long, 6 cm est l'écart.",
     "[IMAGE:tr4764_q1_corrige]", "Le **rouge** est le plus long ; 6 cm est **l'écart**.", "Croire que le bleu est le plus long."),
    (2, "Le ruban bleu", "Retirer l'écart à la grande longueur.", "18 − 6 = 12.", "[IMAGE_2]",
     "Le ruban bleu mesure **12 cm**.", "Ajouter 6 parce qu'on lit « de plus »."),
    (3, "Vérifier", "Ajouter l'écart au ruban bleu.", "12 + 6 = 18 : c'est un écart, pas 6 groupes égaux.", "[IMAGE:tr4764_q3_corrige]",
     "On retrouve **18 cm**.", "Parler de « 6 fois plus long »."),
    (4, "Le ruban jaune", "Même méthode.", "25 − 8 = 17 ; 17 + 8 = 25.", "[IMAGE_3]",
     "Le ruban jaune mesure **17 cm**.", "Écrire 33 cm."),
], "« De plus » avec la petite quantité cherchée : on retire l'écart.")

ETAPES[4765] = _ex([
    (1, "Le calcul d'Éva", "Comparer les deux expressions.", "36 − 3 retire 3 images ; « 3 fois moins » demande 3 parts égales.",
     "[IMAGE:tr4765_q1_corrige]", "Le calcul d'Éva donne **3 de moins**, pas 3 fois moins.", "Confondre « de moins » et « fois moins »."),
    (2, "La collection de Sami", "Partager en 3 parts égales.", "36 ÷ 3 = 12.", "[IMAGE_2]",
     "Sami possède **12 images**.", "Écrire 33 images."),
    (3, "Vérifier et comparer", "Répéter la part, puis calculer « 3 de moins ».", "3 × 12 = 36 ; 3 de moins donnerait 36 − 3 = 33.",
     "[IMAGE:tr4765_q3_corrige]", "**12 images** ; « 3 de moins » donnerait **33 images**.", "Oublier de reconstituer les 36 images."),
    (4, "Les images de Tim", "Même méthode.", "40 ÷ 4 = 10 ; 4 × 10 = 40.", "[IMAGE_3]",
     "Tim possède **10 images**.", "Écrire 36 images."),
], "« Fois moins » : on partage en parts égales.")

ETAPES[4766] = _ex([
    (1, "Prévoir le calcul", "Garder les grammes.", "Quatre fois aussi grande : on répète 250 g quatre fois.", "[IMAGE:tr4766_q1_corrige]",
     "On calcule **4 × 250** en grammes.", "Ajouter 4 g à 250 g."),
    (2, "La masse en grammes", "Multiplier.", "4 × 250 = 1 000, car 2 × 250 = 500 et 500 + 500 = 1 000.", "[IMAGE_2]",
     "La grande boîte pèse **1 000 g**.", "Écrire 254 g."),
    (3, "En kilogrammes", "Utiliser 1 kg pour 1 000 g.", "1 000 g font 1 kg ; 250 + 4 = 254 ne répète pas la masse.", "",
     "La grande boîte pèse **1 kg**.", "Croire que 1 000 g et 1 kg sont différents."),
    (4, "La boîte moyenne", "Même méthode.", "8 × 125 = 1 000.", "[IMAGE_3]",
     "La grande boîte pèse **1 000 g**, soit **1 kg**.", "Écrire 133 g en ajoutant 8."),
], "« Fois aussi grande » : on multiplie la masse de référence.")

ETAPES[4767] = _ex([
    (1, "Deux phrases", "Nommer la grande et la petite longueur.", "A vaut 4 trajets B : A est le plus long, B le plus court.",
     "[IMAGE:tr4767_q1_corrige]", "A est **4 fois plus long** que B ; B est **4 fois moins long** que A.", "Inverser A et B."),
    (2, "Le trajet B", "Partager A en 4 parts égales.", "32 ÷ 4 = 8.", "[IMAGE_2]",
     "Le trajet B mesure **8 km**.", "Multiplier 32 par 4."),
    (3, "Vérifier", "Répéter B 4 fois.", "4 × 8 = 32 ; 32 × 4 donnerait un trajet plus long que A.", "[IMAGE:tr4767_q3_corrige]",
     "On retrouve **32 km**.", "Chercher B en multipliant."),
    (4, "Le trajet D", "Même méthode.", "45 ÷ 5 = 9 ; 5 × 9 = 45.", "[IMAGE_3]",
     "Le trajet D mesure **9 km**.", "Écrire 225 km."),
], "Pour la petite longueur, on partage la grande.")

ETAPES[4768] = _ex([
    (1, "La phrase de Noé", "Calculer « 2 de plus ».", "15 + 2 = 17 ; Lina en a 30, pas 17.", "[IMAGE:tr4768_q1_corrige]",
     "La phrase de Noé est **fausse**.", "Accepter la phrase sans calculer."),
    (2, "La phrase de Lina", "Faire deux groupes de 15.", "2 × 15 = 30.", "[IMAGE_2]",
     "La phrase de Lina est **juste**.", "Ajouter 2 à 15."),
    (3, "L'écart et deux phrases", "Soustraire pour l'écart.", "30 − 15 = 15 ; 2 × 15 = 30.", "[IMAGE:tr4768_q3_corrige]",
     "Lina a **15 cartes de plus** ; elle en a **2 fois autant**.", "Dire « 2 de plus »."),
    (4, "Zoé et Tom", "Même méthode.", "36 − 12 = 24 ; 3 × 12 = 36.", "[IMAGE_3]",
     "Tom a **24 cartes de plus** ; il en a **3 fois autant**.", "Écrire 4 groupes."),
], "Un écart se trouve par soustraction, un rapport par groupes égaux.")

ETAPES[4769] = _ex([
    (1, "Deux histoires", "Choisir un propriétaire pour les 8 jetons.", "Léo a 8 jetons. Ana en a 4 de plus ; Max en a 4 fois autant.",
     "[IMAGE:tr4769_q1_corrige]", "Les 8 jetons sont à **Léo** : c'est la référence.", "Oublier de dire à qui sont les 8 jetons."),
    (2, "Résoudre", "Ajouter pour Ana, multiplier pour Max.", "8 + 4 = 12 ; 4 × 8 = 32.", "[IMAGE_2]",
     "Ana a **12 jetons**, Max **32 jetons**.", "Écrire 12 jetons pour Max."),
    (3, "Vérifier", "Retrouver l'écart et les groupes.", "12 − 8 = 4 ; 32 ÷ 8 = 4.", "",
     "Les deux histoires sont **respectées**.", "Vérifier une seule histoire."),
    (4, "Avec 6 jetons", "Même méthode.", "6 + 5 = 11 ; 5 × 6 = 30.", "[IMAGE_3]",
     "**11 jetons** et **30 jetons**.", "Inverser les deux calculs."),
], "Un supplément s'ajoute ; des groupes égaux se multiplient.")

ALT = {
    "cours_tr_choix": "De plus : on ajoute ; fois plus : on multiplie ; de moins : on retire ; fois moins : on partage.",
    "cours_tr_ruban": "20 moins 4 donne 16 cm pour le ruban court ; le long mesure 4 cm de plus.",
    "cours_tr_verif": "5 fois 4 donne 20 jetons pour Max ; 20 divisé par 5 donne 4 jetons pour Lou.",
    "tr4761_q1_corrige": "Noé : 3 de plus, 7 + 3 ; Sami : 3 fois autant, 3 groupes de 7.",
    "tr4761_q3_corrige": "10 moins 7 donne le supplément 3 ; 21 divisé par 3 donne un groupe de 7.",
    "tr4762_q1_corrige": "Le coffret vaut 4 prix de 12 euros, la référence est l'album.",
    "tr4763_q1_corrige": "56 cartes, 7 parts, une pochette : on partage en 7.",
    "tr4763_q3_corrige": "7 fois 8 donne 56 cartes, on retrouve la boîte.",
    "tr4764_q1_corrige": "Le ruban rouge de 18 cm est le plus long ; 6 cm est l'écart.",
    "tr4764_q3_corrige": "12 plus 6 donne 18 cm : 6 de plus, on ajoute 6.",
    "tr4765_q1_corrige": "36 − 3 retire 3 images ; 3 parts égales, c'est 3 fois moins.",
    "tr4765_q3_corrige": "3 fois 12 donne 36 images de Mila ; 36 moins 3 donne 33, 3 images de moins.",
    "tr4766_q1_corrige": "Quatre cases de 250 g : on multiplie 250 par 4.",
    "tr4767_q1_corrige": "A est 4 fois plus long que B ; B est 4 fois moins long que A.",
    "tr4767_q3_corrige": "4 fois 8 donne 32 km, on retrouve le trajet A.",
    "tr4768_q1_corrige": "15 plus 2 donne 17 cartes ; Lina en a 30, la phrase est fausse.",
    "tr4768_q3_corrige": "30 moins 15 donne 15 cartes de plus ; 2 fois 15 donne 30, 2 fois autant.",
    "tr4769_q1_corrige": "Léo 8 jetons ; Ana 4 de plus ; Max 4 fois autant.",
}
