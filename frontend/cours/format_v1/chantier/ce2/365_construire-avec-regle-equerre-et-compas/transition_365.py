# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 365 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_365_origine : « = » hors formules seulement dans un calcul entier ; nombre et « cm » liés par une espace
# insécable (posée ici par _ex()) ; ni Pythagore, ni degrés, ni racine carrée. Types déjà dans l'ordre.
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


ETAPES[4896] = _ex([
    (1, "Tracer la bonne longueur", "Poser le zéro de la règle sur A.", "On trace le long du bord jusqu'à la graduation 8, puis on place B.",
     "[IMAGE:tr4896_q1_corrige]", "[AB] mesure **8 cm**.", "Partir du bord de la règle au lieu du zéro."),
    (2, "Partager en deux parties égales", "Prendre la moitié de la longueur.", "8 cm, c'est deux fois 4 cm : on place M à 4 cm de A.",
     "[IMAGE:tr4896_q2_corrige]", "**AM : 4 cm** et **MB : 4 cm**.", "Placer M à l'œil, sans mesurer."),
    (3, "Prolonger et vérifier", "Utiliser le bord de la règle.", "A, M et B touchent le même bord. On prolonge le trait au-delà de A et de B.", "[IMAGE_2]",
     "Les points sont **alignés** ; la droite **continue** des deux côtés.", "Arrêter la droite en A et en B, comme un segment."),
    (4, "Un segment de 10 cm", "Même méthode.", "10 cm, c'est deux fois 5 cm : I est à 5 cm de C.", "[IMAGE_3]",
     "**CI : 5 cm** et **ID : 5 cm**.", "Placer I à 10 cm de C."),
], "Le milieu est sur le segment, à la même distance des deux extrémités.")

ETAPES[4897] = _ex([
    (1, "Régler l'ouverture", "Écarter le compas de O jusqu'à A.", "Pointe sèche sur O, mine sur A.", "[IMAGE:tr4897_q1_corrige]",
     "L'ouverture vaut **3 cm**, la longueur OA.", "Régler le compas en mesurant l'écran."),
    (2, "Garder le centre fixe", "Ne pas bouger la pointe sèche.", "On fait un tour complet en tenant le compas par le haut.", "[IMAGE:tr4897_q2_corrige]",
     "Un **tour** autour de O, **sans changer l'ouverture**.", "Serrer ou écarter le compas pendant le tour."),
    (3, "Contrôler le rayon", "Mesurer un rayon.", "B est sur le cercle : OB est un rayon, comme OA.", "[IMAGE_2]",
     "**OB : 3 cm** ; le cercle se referme bien.", "Croire que OB dépend de la place de B."),
    (4, "Un cercle de rayon 4 cm", "Même méthode.", "Ouverture de 4 cm, pointe sèche sur O, un tour.", "[IMAGE_3]",
     "Cercle de **centre O** et de **rayon 4 cm**.", "Prendre 4 cm pour le diamètre."),
], "Le compas garde la même ouverture : tous les points du cercle sont à la même distance du centre.")

ETAPES[4898] = _ex([
    (1, "Passer par le centre", "Aligner A et O avec la règle.", "On prolonge la droite passant par A et O jusqu'au cercle, de l'autre côté.", "[IMAGE:tr4898_q1_corrige]",
     "B est sur le cercle, **à l'opposé de A**.", "Placer B sans passer par O."),
    (2, "Réunir deux rayons", "Un diamètre vaut deux rayons.", "AO et OB sont des rayons : 3 + 3 = 6.", "[IMAGE:tr4898_q2_corrige]",
     "**AO : 3 cm**, **OB : 3 cm**, **AB : 6 cm**.", "Donner 3 cm pour le diamètre."),
    (3, "Reconnaître le milieu", "Vérifier les deux conditions.", "O est sur [AB], et AO et OB ont la même longueur.", "[IMAGE_2]",
     "**Oui**, O est le milieu de [AB].", "Vérifier une seule des deux conditions."),
    (4, "Un diamètre de 8 cm", "Même méthode.", "4 + 4 = 8.", "[IMAGE_3]",
     "Le diamètre mesure **8 cm**.", "Répondre 4 cm, la longueur du rayon."),
], "Un diamètre passe par le centre et vaut deux rayons.")

ETAPES[4899] = _ex([
    (1, "Construire au point A", "Construire un angle droit en A.", "Coin de l'équerre en A, un bord le long de [AB] ; on trace le long de l'autre bord.",
     "[IMAGE:tr4899_q1_corrige]", "**AD : 3 cm**, avec un angle droit en A.", "Placer le coin de l'équerre au milieu de [AB]."),
    (2, "Fermer la figure", "Même geste en B, du même côté.", "Équerre en B, BC de 3 cm au-dessus de [AB], puis on relie C à D.", "[IMAGE:tr4899_q2_corrige]",
     "Le rectangle **ABCD** est fermé.", "Construire [BC] sous [AB]."),
    (3, "Contrôler avant de coder", "Mesurer et poser l'équerre.", "AB et CD : 7 cm ; AD et BC : 3 cm ; quatre angles droits.", "[IMAGE_2]",
     "On code les **côtés opposés égaux** et les **4 angles droits**.", "Coder sans avoir contrôlé."),
    (4, "Un rectangle de 6 cm sur 4 cm", "Même méthode.", "[AB] de 6 cm, angles droits en A et en B, largeurs de 4 cm.", "[IMAGE_3]",
     "Rectangle de **6 cm sur 4 cm**, codé.", "Échanger la longueur et la largeur."),
], "Rectangle : une longueur, deux angles droits, deux largeurs, puis on ferme et on code.")

ETAPES[4900] = _ex([
    (1, "Construire le deuxième côté", "Angle droit en A.", "Équerre en A, un bord sur [AB] ; on reporte 6 cm le long de l'autre bord.", "[IMAGE:tr4900_q1_corrige]",
     "**AD : 6 cm**, angle droit en A.", "Prendre une autre longueur que celle du côté."),
    (2, "Construire le côté opposé", "Même geste en B.", "Équerre en B, BC de 6 cm du même côté, puis on trace [CD].", "",
     "Le carré **ABCD** est fermé par [CD].", "Oublier l'angle droit en B."),
    (3, "Vérifier toutes les propriétés", "Mesurer les côtés, poser l'équerre.", "Quatre côtés de 6 cm et quatre angles droits.", "[IMAGE_2]",
     "C'est un **carré** : on code les côtés égaux et les angles droits.", "Vérifier seulement les longueurs."),
    (4, "Un carré de côté 5 cm", "Même méthode.", "Quatre côtés de 5 cm, un angle droit à chaque sommet.", "[IMAGE_3]",
     "Carré de **côté 5 cm**, codé.", "Tracer un côté de 6 cm par habitude."),
], "Carré : quatre côtés égaux et quatre angles droits, construits à la règle et à l'équerre.")

ETAPES[4901] = _ex([
    (1, "Préparer l'angle droit", "Construire la direction de [AC].", "On trace [AB] de 10 cm, puis on place le coin de l'équerre en A, un bord sur [AB].",
     "[IMAGE:tr4901_q1_corrige]", "L'**équerre en A** donne la direction de [AC].", "Placer l'équerre en B."),
    (2, "Fermer le triangle", "Reporter la longueur, puis relier.", "On place C à 4 cm de A, au-dessus de [AB], puis on trace [BC].", "[IMAGE:tr4901_q2_corrige]",
     "**AC : 4 cm** ; le triangle ABC est fermé.", "Oublier de tracer [BC]."),
    (3, "Vérifier les contraintes", "Mesurer et poser l'équerre.", "AB : 10 cm ; AC : 4 cm ; angle droit en A.", "[IMAGE_2]",
     "L'angle droit est formé par **[AB] et [AC]** ; on le code en A.", "Coder l'angle droit en B."),
    (4, "Un autre triangle rectangle", "Même méthode.", "AB de 6 cm, équerre en A, AC de 5 cm, puis relier C à B.", "[IMAGE_3]",
     "Triangle ABC **rectangle en A**.", "Mettre l'angle droit au mauvais sommet."),
], "Triangle rectangle : un côté, l'angle droit à l'équerre, l'autre côté, puis on relie.")

ETAPES[4902] = _ex([
    (1, "Commencer par le carré", "Construire puis contrôler.", "Quatre côtés de 6 cm et quatre angles droits, vérifiés à la règle et à l'équerre.", "",
     "Le **carré ABCD** de côté 6 cm est contrôlé.", "Commencer par le cercle."),
    (2, "Ajouter le cercle", "Régler le compas sur le rayon.", "Pointe sèche en A, ouverture de 4 cm, un tour.", "[IMAGE:tr4902_q2_corrige]",
     "Centre **A**, ouverture **4 cm**.", "Planter la pointe au centre du carré."),
    (3, "Comprendre l'assemblage", "Comparer le rayon et les côtés.", "AB et AD mesurent 6 cm, le rayon 4 cm : B et D sont plus loin.", "[IMAGE_2]",
     "**Non** : le cercle coupe [AB] et [AD] à 4 cm de A.", "Croire que le cercle passe par B."),
    (4, "Carré et cercle", "Même comparaison.", "Le rayon et le côté mesurent tous les deux 5 cm.", "[IMAGE_3]",
     "Le cercle passe par **B et D**.", "Oublier D."),
], "Un point est sur le cercle s'il est à une distance du centre égale au rayon.")

ETAPES[4903] = _ex([
    (1, "Lire les déplacements", "Compter les carreaux.", "On compte d'abord vers la droite ou la gauche, puis vers le haut.", "[IMAGE:tr4903_q1_corrige]",
     "A à B : **2 à droite, 1 en haut** ; B à C : **1 à gauche, 2 en haut**.", "Compter les points au lieu des carreaux."),
    (2, "Reporter le contour", "Refaire les mêmes déplacements.", "Depuis E, on place F, puis G, puis H, et l'on relie dans l'ordre.", "",
     "**EFGH** reproduit ABCD.", "Relier les sommets dans le désordre."),
    (3, "Contrôler les propriétés", "Côtés et angles.", "Quatre côtés de même longueur, quatre angles droits à l'équerre.", "[IMAGE_2]",
     "**Oui**, c'est un carré, même penché.", "Croire qu'un carré penché n'en est plus un."),
    (4, "Copier un rectangle", "Compter les carreaux.", "4 carreaux pour la longueur, 2 pour la largeur.", "[IMAGE_3]",
     "Rectangle de **4 carreaux sur 2**.", "Inverser longueur et largeur."),
], "Sur quadrillage, on reproduit en comptant les carreaux d'un sommet au suivant.")

ETAPES[4904] = _ex([
    (1, "Construire le rectangle", "Compter les espaces vers le haut.", "D est 2 espaces au-dessus de A, C 2 espaces au-dessus de B.", "[IMAGE:tr4904_q1_corrige]",
     "On ferme le rectangle **ABCD**.", "Compter les points au lieu des espaces."),
    (2, "Ajouter le toit", "Relier P aux deux sommets du haut.", "On trace [DP] et [PC].", "[IMAGE:tr4904_q2_corrige]",
     "Le toit DPC partage le côté **[DC]** avec le rectangle.", "Relier P à A ou à B."),
    (3, "Contrôler le programme", "Contrôler chaque figure.", "Rectangle : côtés et angles droits. Toit : trois côtés.", "[IMAGE_2]",
     "Le toit est un **triangle** ; pas besoin de déplacer P.", "Chercher un angle droit au toit."),
    (4, "Une maison plus haute", "Même méthode.", "Rectangle de 4 espaces sur 3, puis le toit DPC.", "[IMAGE_3]",
     "Maison de **4 espaces sur 3**, toit DPC.", "Garder 2 espaces de hauteur."),
], "Sur papier pointé, on compte les espaces entre deux points voisins.")

ALT = {k: _cm(v) for k, v in {
    "cours_tr_outils": "Règle : tracer droit et mesurer ; équerre : angle droit ; compas : cercle et report de longueur.",
    "cours_tr_regle": "Segment EF posé sur une règle graduée, E sur le zéro et F sur la graduation 5 : EF mesure 5 cm.",
    "cours_tr_droite": "Segment [EF] arrêté à ses deux extrémités ; droite passant par E et F prolongée des deux côtés.",
    "cours_tr_milieu": "Placer un milieu : mesurer, prendre la moitié, placer le point, vérifier l'autre moitié.",
    "cours_tr_compas": "Tracer un cercle : ouverture égale au rayon, pointe sèche sur le centre, un tour sans changer l'ouverture.",
    "cours_tr_diametre": "Cercle de centre K ; le diamètre [RS] passe par K et vaut deux rayons de 5 cm : 10 cm.",
    "cours_tr_equerre": "Équerre posée en E, un bord le long de [EF] : on trace l'angle droit en E, codé d'un petit carré.",
    "cours_tr_quadrillage": "Sur quadrillage, de U à V : 3 carreaux vers la droite, puis 1 vers le haut.",
    "tr4896_q1_corrige": "Zéro de la règle sur A, B devant la graduation 8 cm.",
    "tr4896_q2_corrige": "8 cm partagé en deux : AM mesure 4 cm et MB mesure 4 cm.",
    "tr4897_q1_corrige": "Pointe sèche sur O, mine sur A : ouverture du compas de 3 cm.",
    "tr4897_q2_corrige": "On fait un tour autour de O sans changer l'ouverture du compas.",
    "tr4898_q1_corrige": "La droite passant par A et O recoupe le cercle en B, de l'autre côté de O.",
    "tr4898_q2_corrige": "AO mesure 3 cm et OB mesure 3 cm : le diamètre AB mesure 6 cm.",
    "tr4899_q1_corrige": "Équerre en A, un bord sur [AB] : on trace AD de 3 cm.",
    "tr4899_q2_corrige": "Équerre en B : BC de 3 cm, puis on relie C à D.",
    "tr4900_q1_corrige": "Angle droit en A : AD mesure 6 cm.",
    "tr4901_q1_corrige": "AB mesure 10 cm ; l'équerre en A donne la direction de [AC].",
    "tr4901_q2_corrige": "AC mesure 4 cm, puis on relie C à B.",
    "tr4902_q2_corrige": "Pointe sèche en A, ouverture du compas de 4 cm.",
    "tr4903_q1_corrige": "De A à B : 2 carreaux à droite, 1 en haut ; de B à C : 1 à gauche, 2 en haut.",
    "tr4904_q1_corrige": "D est 2 espaces au-dessus de A, C 2 espaces au-dessus de B ; on ferme ABCD.",
    "tr4904_q2_corrige": "On ajoute [DP] et [PC] ; le côté commun du toit et du rectangle est [DC].",
}.items()}
