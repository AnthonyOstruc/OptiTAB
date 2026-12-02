# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 358 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_358_origine : échanges dans un bloc $…$ avec \text{g}, \text{kg}, \text{t} ; hors formules, « = » seulement
# dans un calcul entier ; nombre et unité (g, kg, t) séparés par une espace insécable, posée ici par _ex().
import re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

# Progression Découverte → Entraînement → Problème → Synthèse : 4837 (choisir une unité, estimer) arrivait avant
# l'exercice « Entraînement » 4838 ; c'est un exercice d'entraînement sur le choix des unités.
REMPLACE = [(4837, "Problème - Choisir des unités et estimer un objet réel", "Entraînement - Choisir des unités et estimer un objet réel")]

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    s = "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"
    return re.sub(r"(\d) (kg|g|t)\b", "\\1\u00a0\\2", s)


ETAPES[4833] = _ex([
    (1, "Dix masses", "Un kilogramme vaut 1 000 g.", r"$10\times100=1\,000$ : dix masses de 100 g font 1 kg.", "[IMAGE_2]",
     "Il faut **10 masses** de 100 g.", "Répondre 100 masses."),
    (2, "Trois kilogrammes", "Multiplier par 1 000.", r"$3\times1\,000=3\,000$, donc $3\,\text{kg}=3\,000\,\text{g}$.", "[IMAGE:tr4833_q2_corrige]",
     "3 kg valent **3 000 g**.", "Écrire 300 g."),
    (3, "Cinq tonnes", "Une tonne vaut 1 000 kg.", r"$5\times1\,000=5\,000$, donc $5\,\text{t}=5\,000\,\text{kg}$.", "[IMAGE:tr4833_q3_corrige]",
     "5 t valent **5 000 kg**.", "Écrire 5 000 g."),
    (4, "Des masses de 500 g", "Écrire 2 kg en grammes.", "2 kg font 2 000 g ; 500 + 500 + 500 + 500 = 2 000.", "[IMAGE_3]",
     "Il faut **4 masses** de 500 g.", "Répondre 2 masses."),
], r"$1\,\text{kg}=1\,000\,\text{g}$ et $1\,\text{t}=1\,000\,\text{kg}$.")

ETAPES[4834] = _ex([
    (1, "Regrouper les grammes", "Séparer les milliers.", r"$6\,450=6\,000+450$ ; 6 000 g font 6 kg.", "[IMAGE:tr4834_q1_corrige]",
     "**6 kg et 450 g**.", "Écrire 64 kg et 50 g."),
    (2, "Regrouper les kilogrammes", "Séparer les milliers.", r"$3\,080=3\,000+80$ ; 3 000 kg font 3 t.", "[IMAGE_2]",
     "**3 t et 80 kg**.", "Écrire 3 t et 8 kg."),
    (3, "Vérifier", "Revenir aux unités de départ.", r"$6\,000+450=6\,450$ et $3\,000+80=3\,080$.", "[IMAGE:tr4834_q3_corrige]",
     "Les deux écritures **gardent la masse**.", "Oublier le reste."),
    (4, "Regrouper 2 305 g", "Même méthode.", r"$2\,305=2\,000+305$.", "[IMAGE_3]",
     "**2 kg et 305 g**.", "Écrire 23 kg et 5 g."),
], "On regroupe les grammes par milliers pour former des kilogrammes.")

ETAPES[4835] = _ex([
    (1, "La première masse", "Convertir, puis ajouter.", r"$2\,\text{kg}=2\,000\,\text{g}$ et $2\,000+75=2\,075$.", "[IMAGE:tr4835_q1_corrige]",
     "2 kg et 75 g font **2 075 g**.", "Écrire 2 750 g."),
    (2, "Comparer", "Comparer en grammes.", r"$2\,075<2\,750$.", "[IMAGE:tr4835_q2_corrige]",
     "La première masse est **la plus légère**.", "Croire que 2 kg et 75 g font 2 750 g."),
    (3, "Les chargements", "Tout en kilogrammes.", r"$4\,\text{t}=4\,000\,\text{kg}$ ; $4\,000-3\,980=20$.", "[IMAGE_2]",
     "Le chargement de 4 t est plus lourd de **20 kg**.", "Comparer 4 et 3 980."),
    (4, "3 kg et 5 g", "Même méthode.", r"$3\,000+5=3\,005$ et $3\,005<3\,050$.", "[IMAGE_3]",
     "3 kg et 5 g est **plus léger** que 3 050 g.", "Écrire 3 050 g pour 3 kg et 5 g."),
], "On compare deux masses dans la même unité.")

ETAPES[4836] = _ex([
    (1, "En grammes", "Tout écrire en grammes.", r"B : $2\,\text{kg}=2\,000\,\text{g}$ ; D : $1\,000+50=1\,050$.", "[IMAGE:tr4836_q1_corrige]",
     "**1 250 g, 2 000 g, 950 g et 1 050 g**.", "Écrire 1 500 g pour D."),
    (2, "Ranger", "Comparer les nombres de grammes.", r"$950<1\,050<1\,250<2\,000$.", "[IMAGE_2]",
     "Ordre : **C, D, A, B**.", "Ranger selon la taille des dessins."),
    (3, "Taille et masse", "Comparer avec les données.", "C est la plus grosse boîte dessinée, mais elle ne pèse que 950 g.", "[IMAGE:tr4836_q3_corrige]",
     "**Non** : C est la plus grosse, mais la plus légère.", "Croire que la plus grosse boîte est la plus lourde."),
    (4, "La boîte E", "Écrire E en grammes.", r"$1\,000+200=1\,200$ et $1\,050<1\,200<1\,250$.", "[IMAGE_3]",
     "E se place **entre D et A**.", "Placer E après B."),
], "La taille d'un objet ne donne pas sa masse.")

ETAPES[4837] = _ex([
    (1, "Choisir une unité", "Penser à la taille de la masse.", "Une feuille : quelques grammes ; un adulte : des dizaines de kilogrammes.", "[IMAGE:tr4837_q1_corrige]",
     "**g** pour la feuille, **kg** pour l'adulte.", "Choisir la tonne pour un adulte."),
    (2, "Un petit camion", "Comparer aux masses connues.", "3 g est minuscule ; 3 kg ne fait que trois paquets de 1 kg.", "[IMAGE:tr4837_q2_corrige]",
     "On choisit **3 t**.", "Choisir 3 kg."),
    (3, "Estimer puis peser", "Comparer au paquet de 1 kg.", "Si le dictionnaire semble aussi lourd que le paquet, on estime environ 1 kg, puis on pèse.", "[IMAGE_2]",
     "Une estimation avec unité, **puis une pesée**.", "Donner un nombre sans unité."),
    (4, "Une pomme", "Comparer aux masses connues.", "150 kg, c'est plus qu'un adulte ; 150 t, plus qu'un camion.", "[IMAGE_3]",
     "Une pomme pèse environ **150 g**.", "Choisir 150 kg."),
], "On choisit l'unité selon la taille de la masse.")

ETAPES[4838] = _ex([
    (1, "L'équilibre", "Lire la position des plateaux.", "Les plateaux sont au même niveau : l'objet a la masse de toutes les masses marquées.", "",
     "Les deux plateaux portent **la même masse**.", "Croire que l'objet est plus lourd."),
    (2, "La masse de l'objet", "Réunir les masses marquées.", "500 + 200 + 50 = 750.", "[IMAGE_2]",
     "L'objet pèse **750 g**.", "Oublier la masse de 50 g."),
    (3, "Jusqu'à 1 kg", "Compléter jusqu'à 1 000 g.", "1 000 − 750 = 250 ; vérification : 750 + 250 = 1 000.", "[IMAGE:tr4838_q3_corrige]",
     "Il faut ajouter **250 g**.", "Ajouter 1 kg."),
    (4, "Une autre pesée", "Même méthode.", "500 + 200 + 100 = 800 ; puis 1 000 − 800 = 200.", "[IMAGE_3]",
     "**800 g** ; il faut ajouter **200 g**.", "Répondre 750 g."),
], "À l'équilibre, l'objet a la masse des masses marquées réunies.")

ETAPES[4839] = _ex([
    (1, "Une unité commune", "Écrire 2 kg en grammes.", r"$2\,\text{kg}=2\,000\,\text{g}$.", "",
     "Le sac contient **2 000 g**.", "Retirer 650 de 2."),
    (2, "Le reste", "Retirer la masse sortie.", "2 000 − 650 = 1 350.", "[IMAGE_2]",
     "Il reste **1 350 g**.", "Écrire 1 450 g."),
    (3, "Regrouper et vérifier", "Séparer les milliers, puis remettre le riz.", r"$1\,350=1\,000+350$ ; vérification : $1\,350+650=2\,000$.", "[IMAGE:tr4839_q3_corrige]",
     "**1 kg et 350 g** ; on retrouve 2 kg.", "Oublier de vérifier."),
    (4, "Retirer encore", "Retirer du reste.", "1 350 − 350 = 1 000.", "[IMAGE_3]",
     "Il reste **1 kg** de riz.", "Retirer de 2 000 g."),
], "On vérifie un reste en remettant ce qu'on a retiré.")

ETAPES[4840] = _ex([
    (1, "La méthode", "Compter chaque carton une fois.", "Trois fois 750 g : on additionne ou on multiplie par 3.", "[IMAGE:tr4840_q1_corrige]",
     "On réunit **trois masses de 750 g**.", "Compter seulement deux cartons."),
    (2, "Le total", "Multiplier, puis vérifier.", r"$3\times750=2\,250$ et $750+750+750=2\,250$.", "[IMAGE_2]",
     "Les trois cartons pèsent **2 250 g**.", "Écrire 2 150 g."),
    (3, "En kilogrammes et grammes", "Séparer les milliers.", r"$2\,250=2\,000+250$.", "[IMAGE:tr4840_q3_corrige]",
     "**2 kg et 250 g**.", "Écrire 22 kg et 50 g."),
    (4, "Quatre cartons", "Même méthode.", r"$4\times750=3\,000$.", "[IMAGE_3]",
     "Les quatre cartons pèsent **3 kg**.", "Oublier le quatrième carton."),
], "Des masses égales se réunissent par une multiplication.")

ETAPES[4841] = _ex([
    (1, "Le kilogramme", "Un kilogramme vaut 1 000 g.", r"$1\,\text{kg}=1\,000\,\text{g}$.", "",
     "Un kilogramme vaut **1 000 g**.", "Écrire 100 g."),
    (2, "1 kg et 8 g", "Ajouter seulement 8 g.", r"$1\,000+8=1\,008$.", "[IMAGE:tr4841_q2_corrige]",
     "**1 008 g** : Lina a transformé 8 g en 800 g.", "Écrire 1 800 g."),
    (3, "1 kg et 800 g", "Ajouter, comparer, soustraire.", r"$1\,000+800=1\,800$ ; $1\,008<1\,800$ ; $1\,800-1\,008=792$.", "[IMAGE_2]",
     "1 kg et 800 g pèsent **792 g de plus**.", "Croire que les deux masses sont égales."),
    (4, "2 kg et 50 g", "Même méthode.", r"$2\,000+50=2\,050$ et $2\,050<2\,500$.", "[IMAGE_3]",
     "**2 050 g**, plus léger que 2 500 g.", "Écrire 2 500 g."),
], "Les grammes ajoutés gardent leur valeur : 8 g restent 8 g.")

ALT = {
    "cours_tr_regrouper": "3 420 égale 3 000 plus 420 : 3 kg et 420 g.",
    "cours_tr_zeros": "1 kg et 5 g font 1 005 g ; 1 kg et 500 g font 1 500 g.",
    "tr4833_q2_corrige": "1 kg égale 1 000 g ; 3 kg égalent 3 000 g.",
    "tr4833_q3_corrige": "1 t égale 1 000 kg ; 5 t égalent 5 000 kg.",
    "tr4834_q1_corrige": "6 450 égale 6 000 plus 450 : 6 kg et 450 g.",
    "tr4834_q3_corrige": "6 000 g plus 450 g font 6 450 g ; 3 000 kg plus 80 kg font 3 080 kg.",
    "tr4835_q1_corrige": "2 kg égalent 2 000 g ; 2 000 g plus 75 g font 2 075 g.",
    "tr4835_q2_corrige": "2 075 g est plus petit que 2 750 g : la première masse est la plus légère.",
    "tr4836_q1_corrige": "A 1 250 g, B 2 000 g, C 950 g, D 1 050 g.",
    "tr4836_q3_corrige": "La plus grosse boîte est C, qui ne pèse que 950 g : la plus légère.",
    "tr4837_q1_corrige": "Une feuille se pèse en grammes, un adulte en kilogrammes.",
    "tr4837_q2_corrige": "3 g bien trop léger, 3 kg quelques paquets, 3 t un camion.",
    "tr4838_q3_corrige": "1 000 g moins 750 g égale 250 g ; 750 g et 250 g font 1 kg.",
    "tr4839_q3_corrige": "1 350 égale 1 000 plus 350 ; 1 350 g plus 650 g font 2 000 g.",
    "tr4840_q1_corrige": "Trois cartons de 750 g, chacun compté une fois.",
    "tr4840_q3_corrige": "2 250 égale 2 000 plus 250 : 2 kg et 250 g.",
    "tr4841_q2_corrige": "1 000 g plus 8 g font 1 008 g : les 8 g restent 8 g.",
}
