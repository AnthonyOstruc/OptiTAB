# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 366 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_366_origine : « = » hors formules seulement dans un calcul entier ; nombre et « cm » liés par une espace
# insécable (posée ici par _ex()). Types déjà dans l'ordre.
import re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}
_NB = chr(160)


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _cm(s):
    return re.sub(r"([\d$]) (cm)(?!\w)", lambda m: m.group(1) + _NB + m.group(2), s)


def _ex(blocs, retenir):
    return _cm("".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n")


ETAPES[4905] = _ex([
    (1, "Observer les boîtes", "Regarder la forme des faces.", "A a des faces carrées identiques ; B a des faces rectangulaires.", "[IMAGE:tr4905_q1_corrige]",
     "A : **cube**, faces **carrées** ; B : **pavé**, faces **rectangulaires**.", "Appeler cube toute boîte."),
    (2, "Observer les surfaces rondes", "Chercher les bases plates et rondes.", "C n'a aucune face plane ; D en a deux en disque ; E en a une, avec une pointe.",
     "[IMAGE:tr4905_q2_corrige]", "C : **boule** ; D : **cylindre**, deux disques ; E : **cône**, un disque.", "Confondre le cône et la pyramide."),
    (3, "Repérer une base et un sommet", "Regarder la base, puis les faces qui montent.", "La base de F est un carré ; ses autres faces sont des triangles qui se rejoignent à la pointe.",
     "[IMAGE_2]", "F est une **pyramide à base carrée** ; faces montantes : **triangles**.", "Compter la pointe comme une face."),
    (4, "Une boîte de conserve", "Relier l'objet au solide.", "Deux bases rondes et plates, et une surface qui roule.", "[IMAGE_3]",
     "C'est un **cylindre**.", "Répondre « cercle », qui est une figure plane."),
], "On reconnaît un solide à la forme de ses faces.")

ETAPES[4906] = _ex([
    (1, "Faire le tour des faces", "Compter en tournant le cube.", "Devant, derrière, gauche, droite, dessus et dessous.", "",
     "**6 faces carrées** de même taille.", "Oublier les faces cachées du dessin."),
    (2, "Organiser les arêtes", "Compter par groupes.", "4 en bas, 4 en haut, 4 qui montent : 4 + 4 + 4 = 12.", "[IMAGE:tr4906_q2_corrige]",
     "Le cube a **12 arêtes**.", "Ne compter que les traits pleins."),
    (3, "Compter puis assembler", "Compter les coins, puis préparer les faces.", "4 sommets en bas, 4 en haut : 4 + 4 = 8. Un carré par face du cube.", "[IMAGE_2]",
     "**8 sommets** ; préparer **6 carrés identiques**.", "Préparer des carrés de tailles différentes."),
    (4, "Le squelette d'un cube", "Une paille par arête, une boule par sommet.", "12 arêtes et 8 sommets : 12 pailles et 8 boules.", "[IMAGE_3]",
     "**Oui**, c'est juste ce qu'il faut.", "Confondre arêtes et sommets."),
], "Le cube a 6 faces carrées, 12 arêtes et 8 sommets.")

ETAPES[4907] = _ex([
    (1, "Comparer les nombres", "Compter faces, arêtes et sommets de chacun.", "Seule la forme des faces change entre le cube et le pavé.", "[IMAGE:tr4907_q1_corrige]",
     "Chacun a **6 faces, 12 arêtes et 8 sommets**.", "Penser que le pavé a plus de faces."),
    (2, "Comparer les formes des faces", "Comparer les faces une à une.", "Les faces de B ne sont pas six carrés identiques.", "[IMAGE:tr4907_q2_corrige]",
     "B n'est **pas un cube** ; un pavé **peut** avoir deux faces carrées.", "Croire qu'un pavé n'a jamais de face carrée."),
    (3, "Préparer les paires opposées", "Deux faces opposées sont identiques.", "4 cm sur 3 cm, 4 cm sur 2 cm, 3 cm sur 2 cm : deux de chaque.", "[IMAGE_2]",
     "**Six rectangles** en trois paires, assemblés face à face.", "Préparer six rectangles identiques."),
    (4, "Un pavé à faces carrées", "Chercher deux dimensions égales.", "Largeur et hauteur valent 2 cm : les faces de 2 cm sur 2 cm sont des carrés.", "[IMAGE_3]",
     "**Oui**, il a **deux faces carrées**.", "Répondre non parce que ce n'est pas un cube."),
], "Un pavé a des faces rectangulaires ; ses faces opposées sont identiques.")

ETAPES[4908] = _ex([
    (1, "Compter aussi la base", "Compter la base et les faces qui montent.", "1 triangle de base et 3 triangles qui montent : 1 + 3 = 4.", "[IMAGE:tr4908_q1_corrige]",
     "**4 faces**, toutes triangulaires.", "Oublier la base."),
    (2, "Séparer base et pointe", "Compter la base, puis la pointe.", "Arêtes : 3 + 3 = 6. Sommets : 3 + 1 = 4.", "[IMAGE:tr4908_q2_corrige]",
     "**6 arêtes** et **4 sommets**.", "Oublier la pointe dans les sommets."),
    (3, "Assembler les triangles", "Une pièce par face.", "Un triangle pour la base, trois triangles adaptés qui se rejoignent en haut.", "[IMAGE_2]",
     "On assemble **4 triangles**.", "Prendre un carré pour la base."),
    (4, "La pyramide à base carrée", "Même méthode.", "Faces : 1 + 4 = 5. Arêtes : 4 + 4 = 8. Sommets : 4 + 1 = 5.", "[IMAGE_3]",
     "**5 faces, 8 arêtes, 5 sommets**.", "Compter 4 faces en oubliant la base."),
], "Pour une pyramide, on compte d'abord la base, puis ce qui monte à la pointe.")

ETAPES[4909] = _ex([
    (1, "Lire le code du dessin", "Lire le code des traits.", "Les traits pleins se voient ; les pointillés sont derrière le cube.", "",
     "Les pointillés sont les **arêtes cachées**.", "Croire que les pointillés sont des arêtes en trop."),
    (2, "Réunir les deux groupes", "Compter chaque groupe, puis additionner.", "9 + 3 = 12.", "[IMAGE:tr4909_q2_corrige]",
     "**9** en traits pleins, **3** en pointillés : **12 arêtes**.", "Ne compter que les traits pleins."),
    (3, "Raisonner sur le solide", "Distinguer le dessin et l'objet.", "Effacer un trait sur le dessin ne retire pas d'arête au vrai cube.", "[IMAGE_2]",
     "**Non**, Lina a tort : le cube a toujours 12 arêtes.", "Confondre le dessin et le solide."),
    (4, "Les arêtes cachées du pavé", "Même dessin que le cube.", "Le pavé a aussi 12 arêtes : 3 cachées, 12 − 3 = 9 vues.", "[IMAGE_3]",
     "**3** en pointillés et **9** en traits pleins.", "Compter 4 arêtes cachées."),
], "Sur un dessin, les pointillés montrent les arêtes cachées : elles existent.")

ETAPES[4910] = _ex([
    (1, "Contrôler le nombre", "Compter, puis observer.", "A et B ont chacun 6 carrés, comme le cube a 6 faces.", "[IMAGE:tr4910_q1_corrige]",
     "**6 carrés** chacun : cela **ne suffit pas**.", "Conclure avec le seul nombre de carrés."),
    (2, "Tester le pliage", "Prévoir, puis plier réellement.", "On découpe le contour, on marque les plis et l'on plie chaque assemblage.", "[IMAGE:tr4910_q2_corrige]",
     "**A forme un cube** ; **B ne se ferme pas**.", "Conclure sans plier."),
    (3, "Observer les recouvrements", "Suivre chaque carré pendant le pliage.", "Dans B, deux carrés reviennent sur des faces déjà couvertes.", "[IMAGE_2]",
     "Le dessus et le dessous **restent ouverts**.", "Croire qu'un pli de plus suffirait."),
    (4, "L'assemblage C", "Repérer les carrés du dessus et du dessous.", "La ligne de quatre fait le tour ; le haut et le bas ferment le cube.", "[IMAGE_3]",
     "**Oui**, C forme un cube.", "Refuser C parce qu'il n'est pas en croix."),
], "Un patron se reconnaît à la disposition des carrés, vérifiée par le pliage.")

ETAPES[4911] = _ex([
    (1, "Construire la base", "Une tige par côté, une boule par coin.", "La base carrée a 4 côtés et 4 coins.", "[IMAGE:tr4911_q1_corrige]",
     "**4 tiges** et **4 boules**.", "Compter 8 boules pour un carré."),
    (2, "Ajouter la pointe", "Ajouter ce qui monte.", "4 tiges montent : 4 + 4 = 8 ; une boule en plus : 4 + 1 = 5.", "[IMAGE:tr4911_q2_corrige]",
     "**8 tiges** et **5 boules** en tout.", "Oublier la boule de la pointe."),
    (3, "Passer des arêtes aux faces", "Une pièce par face.", "La base est un carré ; les faces qui montent sont des triangles.", "[IMAGE_2]",
     "**1 carré** et **4 triangles**, assemblés autour de la base.", "Préparer 5 triangles."),
    (4, "Un cube en tiges et boules", "Une tige par arête, une boule par sommet.", "Le cube a 12 arêtes et 8 sommets.", "[IMAGE_3]",
     "**12 tiges** et **8 boules**.", "Inverser tiges et boules."),
], "Les tiges sont les arêtes ; les boules sont les sommets.")

ETAPES[4912] = _ex([
    (1, "Comparer aux faces du cube", "Comparer au nombre de faces.", "Le cube a 6 faces ; l'assemblage n'a que 5 carrés.", "[IMAGE:tr4912_q1_corrige]",
     "**Il manque une face**.", "Croire que 5 carrés peuvent fermer un cube."),
    (2, "Ajouter sans séparer", "Attacher le carré par un côté entier.", "On cherche la face qui manquera au pliage.", "[IMAGE:tr4912_q2_corrige]",
     "Par exemple **au bout droit de la rangée de trois**.", "Attacher le carré par un seul coin."),
    (3, "Vérifier réellement", "Découper et plier.", "On contrôle six faces différentes, sans ouverture ni recouvrement.", "[IMAGE_2]",
     "Le cube **se ferme** : c'est un patron.", "Conclure sans plier."),
    (4, "Compléter un autre assemblage", "Chercher la face qui manque.", "La ligne de quatre fait le tour ; le dessus est placé : il manque le dessous.", "[IMAGE_3]",
     "Ajouter un carré **sous la ligne de quatre**.", "Ajouter un carré au bout de la ligne."),
], "Un patron du cube a six carrés qui donnent six faces différentes.")

ETAPES[4913] = _ex([
    (1, "Vérifier ce qui est nécessaire", "Contrôler le nombre et la forme.", "Six carrés de même taille, comme les six faces du cube.", "",
     "**Oui**, le nombre et la forme conviennent.", "S'arrêter à cette vérification."),
    (2, "Observer la disposition", "Plier réellement.", "Deux rangées de trois : quatre carrés se touchent au même coin et bloquent le pliage.", "[IMAGE:tr4913_q2_corrige]",
     "**Non**, le rectangle ne ferme pas de cube.", "Forcer le pliage en déchirant un côté."),
    (3, "Corriger l'affirmation", "Donner un contre-exemple.", "Le rectangle a six carrés identiques, mais il ne forme pas de cube.", "[IMAGE_2]",
     "Noé a **tort** : vérifier nombre, forme, disposition et pliage.", "Croire qu'un seul exemple réussi suffit."),
    (4, "Cinq carrés en ligne", "Suivre le pliage de la ligne.", "Cinq carrés en ligne font plus d'un tour : deux carrés se recouvrent.", "[IMAGE_3]",
     "**Non**, ce n'est pas un patron.", "Compter seulement les six carrés."),
], "Six carrés identiques ne suffisent pas : leur disposition doit permettre de fermer le cube.")

ALT = {k: _cm(v) for k, v in {
    "cours_tr_vocabulaire": "Cube dessiné avec ses arêtes cachées en pointillés : une face colorée, une arête et un sommet en vert.",
    "cours_tr_cache": "Trait plein : arête vue ; pointillés : arête cachée ; le solide reste entier.",
    "cours_tr_familles": "Faces toutes planes : cube, pavé, pyramide ; une partie arrondie : boule, cylindre, cône.",
    "cours_tr_cube_pave": "Cube : six carrés identiques ; pavé : six rectangles, faces opposées identiques.",
    "cours_tr_pyramide": "Une pyramide : une base, des triangles qui montent, tous au même sommet.",
    "cours_tr_compter": "Compter les arêtes en trois groupes : celles du bas, celles du haut, celles qui montent.",
    "cours_tr_patron": "Un patron du cube : six carrés identiques attachés par un côté entier, qui pliés forment un cube fermé.",
    "cours_tr_escalier": "Patron en escalier : deux rangées de trois carrés décalées, qui se ferment en six faces différentes.",
    "cours_tr_conditions": "Avant de dire patron : six carrés, bien disposés, pliage fermé sans recouvrement.",
    "tr4905_q1_corrige": "A est un cube aux faces carrées ; B est un pavé aux faces rectangulaires.",
    "tr4905_q2_corrige": "C boule sans base ; D cylindre à deux disques ; E cône à un disque.",
    "tr4906_q2_corrige": "4 arêtes en bas, 4 en haut et 4 qui montent : 12 arêtes.",
    "tr4907_q1_corrige": "Cube et pavé : chacun 6 faces, 12 arêtes et 8 sommets.",
    "tr4907_q2_corrige": "Les faces de B sont des rectangles, pas six carrés identiques ; un pavé peut avoir deux faces carrées.",
    "tr4908_q1_corrige": "1 triangle de base et 3 triangles montants : 4 faces.",
    "tr4908_q2_corrige": "Arêtes : 3 de base et 3 montantes, 6 ; sommets : 3 de base et la pointe, 4.",
    "tr4909_q2_corrige": "9 arêtes en traits pleins et 3 en pointillés : 12 arêtes.",
    "tr4910_q1_corrige": "A et B ont chacun 6 carrés : il faut aussi regarder la disposition.",
    "tr4910_q2_corrige": "Au pliage, A se ferme en cube, B ne se ferme pas.",
    "tr4911_q1_corrige": "Base carrée : 4 côtés donc 4 tiges, 4 coins donc 4 boules.",
    "tr4911_q2_corrige": "Tiges : 4 et 4, soit 8 ; boules : 4 et 1, soit 5.",
    "tr4912_q1_corrige": "5 carrés mais 6 faces au cube : il en manque une.",
    "tr4912_q2_corrige": "Ajouter le sixième carré au bout droit de la rangée de trois, attaché par un côté entier.",
    "tr4913_q2_corrige": "Rectangle de 2 rangées de 3 carrés : le cube ne se ferme pas, 4 carrés se touchent au même coin.",
}.items()}
