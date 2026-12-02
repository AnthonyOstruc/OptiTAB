# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 356 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_356_origine : les échanges d'unités s'écrivent dans un bloc $…$ avec \text{mm}, \text{cm}… (recalculé en mm) ;
# hors formules, « = » seulement dans un calcul entier simple (les milliers vont dans un bloc $…$).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

# Progression Découverte → Entraînement → Problème → Synthèse : 4817 (conversion de km en m, puis écart) arrivait
# avant trois exercices « Entraînement » ; il devient lui-même un exercice d'entraînement.
REMPLACE = [(4817, "Problème - Comparer deux trajets", "Entraînement - Comparer deux trajets")]

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4815] = _ex([
    (1, "Le segment A", "Arrivée moins départ.", "A va de 10 mm à 63 mm : 63 − 10 = 53.", "[IMAGE:tr4815_q1_corrige]",
     "A mesure **53 mm**.", "Lire 63 mm en oubliant le départ."),
    (2, "Le segment B", "Même méthode.", "B va de 10 mm à 82 mm : 82 − 10 = 72.", "[IMAGE_2]",
     "B mesure **72 mm**.", "Lire 82 mm."),
    (3, "Comparer", "Comparer, puis calculer l'écart.", "72 mm est plus que 53 mm : 72 − 53 = 19.", "[IMAGE:tr4815_q3_corrige]",
     "B est plus long de **19 mm**.", "Comparer les arrivées 63 et 82."),
    (4, "Le segment C", "Arrivée moins départ.", "71 − 25 = 46 ; puis 53 − 46 = 7.", "[IMAGE_3]",
     "C mesure **46 mm**, 7 mm de moins que A.", "Lire 71 mm."),
], "Si le départ n'est pas au zéro, on calcule arrivée moins départ.")

ETAPES[4816] = _ex([
    (1, "Des centimètres aux millimètres", "Un centimètre vaut 10 millimètres.", r"6 × 10 = 60, donc $6\,\text{cm}=60\,\text{mm}$.", "[IMAGE:tr4816_q1_corrige]",
     "6 cm valent **60 mm**.", "Écrire 6 mm."),
    (2, "Des décimètres aux centimètres", "Un décimètre vaut 10 centimètres.", r"3 × 10 = 30, donc $3\,\text{dm}=30\,\text{cm}$.", "[IMAGE:tr4816_q2_corrige]",
     "3 dm valent **30 cm**.", "Écrire 300 cm."),
    (3, "Des mètres", "Un mètre vaut 100 cm ou 1 000 mm.", r"$4\times100=400$ et $4\times1\,000=4\,000$ : $4\,\text{m}=400\,\text{cm}=4\,000\,\text{mm}$.", "[IMAGE_2]",
     "4 m valent **400 cm** ou **4 000 mm**.", "Multiplier par 10 pour passer aux centimètres."),
    (4, "Des décimètres", "Même méthode.", r"7 × 10 = 70 et 70 × 10 = 700 : $7\,\text{dm}=70\,\text{cm}=700\,\text{mm}$.", "[IMAGE_3]",
     "7 dm valent **70 cm** ou **700 mm**.", "Écrire 7 cm."),
], "Vers une unité plus petite, le nombre devient plus grand.")

ETAPES[4817] = _ex([
    (1, "Le premier trajet", "Un kilomètre vaut 1 000 m.", r"$7\times1\,000=7\,000$, donc $7\,\text{km}=7\,000\,\text{m}$.", "[IMAGE:tr4817_q1_corrige]",
     "Le premier trajet mesure **7 000 m**.", "Écrire 700 m."),
    (2, "Le second trajet", "Convertir, puis ajouter.", r"$3\,\text{km}=3\,000\,\text{m}$ et $3\,000+250=3\,250$.", "[IMAGE_2]",
     "Le second trajet mesure **3 250 m**.", "Ajouter 3 et 250."),
    (3, "L'écart", "Comparer, puis soustraire.", r"$7\,000>3\,250$ et $7\,000-3\,250=3\,750$.", "[IMAGE:tr4817_q3_corrige]",
     "Le premier est plus long de **3 750 m**.", "Soustraire 7 et 3 sans convertir."),
    (4, "Un troisième trajet", "Même méthode.", r"$5\,000+80=5\,080$ et $7\,000-5\,080=1\,920$.", "[IMAGE_3]",
     "**5 080 m** ; le premier est plus long de **1 920 m**.", "Écrire 5 800 m."),
], "Pour comparer des trajets, on les écrit tous en mètres.")

ETAPES[4818] = _ex([
    (1, "Former des mètres", "Regrouper par centaines.", r"$248=200+48$ et $200\,\text{cm}=2\,\text{m}$.", "[IMAGE:tr4818_q1_corrige]",
     "248 cm, c'est **2 m et 48 cm**.", "Écrire 24 m et 8 cm."),
    (2, "Former des décimètres", "Regrouper les dizaines restantes.", r"$48=40+8$ et $40\,\text{cm}=4\,\text{dm}$.", "[IMAGE_2]",
     "**2 m, 4 dm et 8 cm**.", "Écrire 48 dm."),
    (3, "Vérifier", "Retrouver les centimètres.", "200 + 48 = 248 et 200 + 40 + 8 = 248.", "",
     "Les deux écritures valent **248 cm**.", "Oublier les décimètres."),
    (4, "Regrouper 315 cm", "Même méthode.", r"$315=300+10+5$ : 3 m, 1 dm et 5 cm.", "[IMAGE_3]",
     r"$315\,\text{cm}=3\,\text{m}+1\,\text{dm}+5\,\text{cm}$.", "Écrire 31 m et 5 cm."),
], "Une même longueur peut s'écrire avec plusieurs unités.")

ETAPES[4819] = _ex([
    (1, "En millimètres", "Tout écrire en millimètres.", r"$8\,\text{cm}+5\,\text{mm}=85\,\text{mm}$ et $85>84$.", "[IMAGE:tr4819_q1_corrige]",
     "8 cm et 5 mm sont **plus longs** que 84 mm.", "Comparer 8 et 84."),
    (2, "En centimètres", "Écrire 2 m en centimètres.", r"$2\,\text{m}=200\,\text{cm}$ et $200>195$.", "[IMAGE:tr4819_q2_corrige]",
     "2 m sont **plus longs** que 195 cm.", "Comparer 2 et 195."),
    (3, "En mètres", "Écrire 4 km en mètres.", r"$4\,\text{km}=4\,000\,\text{m}$ et $4\,000<4\,050$.", "[IMAGE_2]",
     "4 km sont **plus courts** que 4 050 m.", "Croire qu'une longueur en km est toujours la plus grande."),
    (4, "Deux paires", "Une unité commune pour chaque paire.", "3 m font 300 cm et 30 dm font 30 × 10 = 300 cm ; 1 km fait 1 000 m.", "[IMAGE_3]",
     r"$3\,\text{m}=30\,\text{dm}$ et $1\,\text{km}>999\,\text{m}$.", "Dire que 30 dm est plus long parce que 30 dépasse 3."),
], "On compare deux longueurs dans la même unité.")

ETAPES[4820] = _ex([
    (1, "La longueur de A", "Convertir, puis ajouter.", r"$5\,\text{cm}=50\,\text{mm}$ et 50 + 7 = 57.", "[IMAGE:tr4820_q1_corrige]",
     "A doit mesurer **57 mm**.", "Écrire 12 mm."),
    (2, "Tracer", "Partir du zéro.", "A s'arrête à 5 cm et 7 mm ; B à 6 cm et 8 mm, car 60 + 8 = 68.", "[IMAGE_2]",
     "A mesure **57 mm**, B **68 mm**.", "Partir du bord de la règle."),
    (3, "L'écart", "Soustraire.", "68 − 57 = 11.", "[IMAGE:tr4820_q3_corrige]",
     "B est plus long de **11 mm**.", "Comparer 5 et 68."),
    (4, "Le segment C", "Même méthode.", "40 + 9 = 49 ; puis 68 − 49 = 19.", "[IMAGE_3]",
     "C mesure **49 mm** ; B est plus long de **19 mm**.", "Écrire 13 mm."),
], "On convertit en millimètres avant de tracer ou de comparer.")

ETAPES[4821] = _ex([
    (1, "Une unité commune", "Écrire 1 m en centimètres.", r"$1\,\text{m}=100\,\text{cm}$.", "",
     "Le ruban mesure **100 cm**.", "Calculer avec 1 et 35."),
    (2, "Deux coupes", "Retirer l'une après l'autre.", "100 − 35 = 65, puis 65 − 28 = 37.", "[IMAGE_2]",
     "Il reste **37 cm**.", "Oublier la deuxième coupe."),
    (3, "Vérifier", "Réunir les trois morceaux.", "35 + 28 + 37 = 100.", "[IMAGE:tr4821_q3_corrige]",
     "On retrouve **100 cm**, soit 1 m.", "Oublier le reste."),
    (4, "Un ruban de 2 m", "Même méthode.", "200 − 75 = 125, puis 125 − 60 = 65.", "[IMAGE_3]",
     "Il reste **65 cm**.", "Partir de 100 cm."),
], "On vérifie en réunissant les morceaux et le reste.")

ETAPES[4822] = _ex([
    (1, "Une pièce", "Comparer aux unités connues.", "Une pièce est très mince : 2 cm serait épais, 2 m bien trop grand.", "[IMAGE:tr4822_q1_corrige]",
     "On choisit **2 mm**.", "Choisir 2 cm."),
    (2, "Un cahier", "Comparer à la règle de 30 cm.", "30 mm ne font que 3 cm ; 30 m, c'est bien trop grand.", "",
     "On choisit **30 cm**.", "Choisir 30 mm."),
    (3, "Une table", "Reporter une règle de référence.", "Par exemple, si la table vaut quatre règles : 4 × 30 = 120 cm environ.", "[IMAGE_2]",
     "Une estimation avec unité, **puis une mesure** pour vérifier.", "Donner un nombre sans unité."),
    (4, "Une porte", "Comparer aux unités connues.", "2 cm est trop petit, 2 km bien trop grand.", "[IMAGE_3]",
     "Une porte mesure environ **2 m**.", "Choisir 2 cm."),
], "Une longueur de référence aide à estimer.")

ETAPES[4823] = _ex([
    (1, "L'erreur de Lina", "Nommer les unités.", "5 compte des centimètres, 4 des millimètres : ce ne sont pas les mêmes unités.", "[IMAGE:tr4823_q1_corrige]",
     "Lina additionne **des unités différentes**.", "Ajouter 5 et 4."),
    (2, "En millimètres", "Convertir les centimètres.", r"$5\,\text{cm}=50\,\text{mm}$ et 50 + 4 = 54.", "[IMAGE:tr4823_q2_corrige]",
     "5 cm et 4 mm font **54 mm**.", "Écrire 9 mm."),
    (3, "Tracer", "Partir du zéro, s'arrêter à 54 mm.", "Départ au zéro, fin au quatrième millimètre après 5 cm.", "[IMAGE_2]",
     "Le segment mesure **54 mm**.", "Partir du bord de la règle."),
    (4, "L'erreur de Noé", "Même méthode.", "3 × 10 = 30 et 30 + 7 = 37.", "[IMAGE_3]",
     "La bonne longueur est **37 mm**.", "Écrire 10 mm."),
], "On convertit avant d'additionner des longueurs.")

ALT = {
    "cours_regle_depart": "Un segment qui va du repère 20 mm au repère 57 mm : il mesure 37 mm.",
    "cours_calcul": "Une corde de 3 m coupée deux fois : il reste 95 cm, en vert.",
    "tr4815_q1_corrige": "63 mm moins 10 mm égale 53 mm : arrivée moins départ.",
    "tr4815_q3_corrige": "72 mm est plus que 53 mm ; 72 mm moins 53 mm égale 19 mm.",
    "tr4816_q1_corrige": "1 cm égale 10 mm ; 6 cm égalent 60 mm, 6 fois 10 millimètres.",
    "tr4816_q2_corrige": "1 dm égale 10 cm ; 3 dm égalent 30 cm, 3 fois 10 centimètres.",
    "tr4817_q1_corrige": "1 km égale 1 000 m ; 7 km égalent 7 000 m.",
    "tr4817_q3_corrige": "7 000 m est plus que 3 250 m ; l'écart est de 3 750 m.",
    "tr4818_q1_corrige": "248 égale 200 plus 48 ; 200 cm égalent 2 m : 2 m et 48 cm.",
    "tr4819_q1_corrige": "8 cm plus 5 mm égalent 85 mm, plus que 84 mm.",
    "tr4819_q2_corrige": "2 m égalent 200 cm, plus que 195 cm.",
    "tr4820_q1_corrige": "5 cm égalent 50 mm ; 5 cm plus 7 mm égalent 57 mm.",
    "tr4820_q3_corrige": "68 mm moins 57 mm égale 11 mm : B est le plus long.",
    "tr4821_q3_corrige": "35 cm plus 28 cm plus 37 cm égalent 100 cm : on retrouve 1 m.",
    "tr4822_q1_corrige": "2 mm pour une pièce très mince ; 2 cm trop épais ; 2 m beaucoup trop grand.",
    "tr4823_q1_corrige": "5 cm sont des centimètres, 4 mm des millimètres : on n'ajoute pas 5 et 4.",
    "tr4823_q2_corrige": "5 cm égalent 50 mm ; 50 mm plus 4 mm égalent 54 mm.",
}
