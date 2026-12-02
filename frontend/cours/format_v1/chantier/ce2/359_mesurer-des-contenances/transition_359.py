# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 359 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_359_origine : échanges dans un bloc $…$ avec \text{cL}, \text{dL}, \text{L} ; hors formules, « = » seulement
# dans un calcul entier ; nombre et unité (cL, dL, L) séparés par une espace insécable, posée ici par _ex().
import re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}
_NB = chr(160)


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    s = "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"
    return re.sub(r"(\d) (cL|dL|L)\b", lambda m: m.group(1) + _NB + m.group(2), s)


ETAPES[4842] = _ex([
    (1, "Dix verres", "Un litre vaut 100 cL.", r"$10\times10=100$ : dix verres de 10 cL font 1 L.", "[IMAGE_2]",
     "Il faut **10 verres**.", "Répondre 100 verres."),
    (2, "Quatre litres", "Multiplier par 100.", r"$4\times100=400$, donc $4\,\text{L}=400\,\text{cL}$.", "[IMAGE:tr4842_q2_corrige]",
     "4 L valent **400 cL**.", "Écrire 40 cL."),
    (3, "Les décilitres", "Un décilitre vaut 10 cL ; un litre vaut 10 dL.", r"$6\,\text{dL}=60\,\text{cL}$ et $2\,\text{L}=20\,\text{dL}$.", "[IMAGE:tr4842_q3_corrige]",
     "6 dL valent **60 cL** ; 2 L valent **20 dL**.", "Écrire 6 cL."),
    (4, "Des verres de 50 cL", "Écrire 1 L en centilitres.", "1 L fait 100 cL ; 50 + 50 = 100.", "[IMAGE_3]",
     "Il faut **2 verres** de 50 cL.", "Répondre 50 verres."),
], r"$1\,\text{L}=10\,\text{dL}=100\,\text{cL}$.")

ETAPES[4843] = _ex([
    (1, "Le niveau de A", "Compter les intervalles de 20 cL.", "Le niveau atteint le repère 100 : 5 × 20 = 100.", "[IMAGE:tr4843_q1_corrige]",
     "A contient **100 cL** d'eau.", "Compter les traits au lieu des intervalles."),
    (2, "Le niveau de B", "Même lecture.", "Le niveau atteint le repère 60 : 3 × 20 = 60.", "[IMAGE_2]",
     "B contient **60 cL** d'eau.", "Lire le repère suivant, 80."),
    (3, "Quantité ou contenance ?", "Regarder si le récipient est plein.", "A et B ne sont pas remplis jusqu'en haut.", "[IMAGE:tr4843_q3_corrige]",
     "**Non** : on lit l'eau présente, pas la contenance.", "Confondre l'eau présente et la contenance."),
    (4, "Le récipient C", "Lire, puis compléter jusqu'au repère 100.", "C contient 40 cL ; 100 − 40 = 60.", "[IMAGE_3]",
     "C contient **40 cL** ; il faut ajouter **60 cL**.", "Ajouter 40 cL."),
], "On lit le repère atteint par la surface de l'eau.")

ETAPES[4844] = _ex([
    (1, "Former des litres", "Regrouper par centaines.", r"$780=700+80$ et $700\,\text{cL}=7\,\text{L}$.", "[IMAGE:tr4844_q1_corrige]",
     "**7 L et 80 cL**.", "Écrire 78 L."),
    (2, "Former des décilitres", "Regrouper les dizaines restantes.", r"$80\,\text{cL}=8\,\text{dL}$.", "[IMAGE_2]",
     "**7 L et 8 dL**.", "Écrire 80 dL."),
    (3, "Vérifier", "Revenir aux centilitres.", "700 + 80 = 780.", "[IMAGE:tr4844_q3_corrige]",
     "On retrouve **780 cL**.", "Oublier les décilitres."),
    (4, "Regrouper 345 cL", "Même méthode.", "345 − 300 = 45 ; 45 cL font 4 dL et 5 cL.", "[IMAGE_3]",
     "**3 L et 45 cL**, ou 3 L, 4 dL et 5 cL.", "Écrire 34 L et 5 cL."),
], "On regroupe les centilitres par centaines pour former des litres.")

ETAPES[4845] = _ex([
    (1, "1 L et 90 cL", "Tout en centilitres.", r"$1\,\text{L}=100\,\text{cL}$ et $100>90$.", "[IMAGE:tr4845_q1_corrige]",
     "1 L est **plus grand** que 90 cL.", "Comparer 1 et 90."),
    (2, "3 dL et 35 cL", "Transformer les décilitres.", r"$3\,\text{dL}=30\,\text{cL}$ et $30<35$.", "[IMAGE:tr4845_q2_corrige]",
     "3 dL est **plus petit** que 35 cL.", "Écrire 300 cL pour 3 dL."),
    (3, "2 L et 5 cL", "Convertir, ajouter, comparer.", r"$2\,\text{L}=200\,\text{cL}$ ; 200 + 5 = 205 et $205<250$.", "[IMAGE_2]",
     "2 L et 5 cL est **plus petit** que 250 cL.", "Écrire 250 cL pour 2 L et 5 cL."),
    (4, "Deux paires", "Même méthode.", r"4 × 10 = 40 et $40<45$ ; $1\,\text{L}=100\,\text{cL}$.", "[IMAGE_3]",
     "4 dL est **plus petit** que 45 cL ; 1 L est **égal** à 100 cL.", "Comparer 4 et 45."),
], "On compare deux contenances dans la même unité.")

ETAPES[4846] = _ex([
    (1, "En centilitres", "Tout convertir.", r"B : $1\,\text{L}=100\,\text{cL}$ ; C : $8\,\text{dL}=80\,\text{cL}$ ; D : $2\,\text{L}=200\,\text{cL}$.",
     "[IMAGE:tr4846_q1_corrige]", "**75 cL, 100 cL, 80 cL et 200 cL**.", "Écrire 8 cL pour C."),
    (2, "Ranger", "Comparer les nombres de centilitres.", r"$75<80<100<200$.", "[IMAGE_2]",
     "Ordre : **A, C, B, D**.", "Ranger C en premier parce que 8 est petit."),
    (3, "A et C", "Calculer l'écart.", "80 − 75 = 5.", "[IMAGE:tr4846_q3_corrige]",
     "Pas égales : C contient **5 cL de plus**.", "Croire que 75 cL et 8 dL sont égaux."),
    (4, "Le récipient E", "Convertir, puis placer.", r"9 × 10 = 90 et $80<90<100$.", "[IMAGE_3]",
     "E se place **entre C et B**.", "Placer E au début."),
], "Pour ranger, on écrit toutes les contenances dans la même unité.")

ETAPES[4847] = _ex([
    (1, "En centilitres", "Un litre vaut 100 cL.", r"$1\,\text{L}=100\,\text{cL}$.", "",
     "On dispose de **100 cL**.", "Écrire 10 cL."),
    (2, "Combien de verres ?", "Ajouter des verres jusqu'à 100 cL.", "25 + 25 + 25 + 25 = 100.", "[IMAGE_2]",
     "On remplit exactement **4 verres**.", "Répondre 25 verres."),
    (3, "Après trois verres", "Calculer, puis retirer.", "3 × 25 = 75 ; 100 − 75 = 25 ; vérification : 75 + 25 = 100.", "[IMAGE:tr4847_q3_corrige]",
     "Il reste **25 cL**, soit un verre.", "Retirer seulement 3 cL."),
    (4, "Avec 2 L", "Même méthode.", "2 × 100 = 200 : quatre verres par litre, donc huit verres.", "[IMAGE_3]",
     "On remplit **8 verres**.", "Répondre 4 verres."),
], "On cherche combien de verres égaux remplissent la quantité disponible.")

ETAPES[4848] = _ex([
    (1, "Une unité commune", "Écrire 3 L en centilitres.", r"$3\,\text{L}=300\,\text{cL}$.", "",
     "L'arrosoir contient **300 cL**.", "Retirer 125 de 3."),
    (2, "Le reste", "Retirer l'eau utilisée.", "300 − 125 = 175.", "[IMAGE_2]",
     "Il reste **175 cL**.", "Écrire 185 cL."),
    (3, "Regrouper et vérifier", "Séparer les centaines, puis remettre l'eau.", r"$175=100+75$ ; vérification : 175 + 125 = 300.", "[IMAGE:tr4848_q3_corrige]",
     "**1 L et 75 cL** ; on retrouve 3 L.", "Oublier de vérifier."),
    (4, "Arroser encore", "Retirer du reste.", "175 − 75 = 100.", "[IMAGE_3]",
     "Il reste **1 L**.", "Retirer de 300 cL."),
], "On vérifie un reste en remettant l'eau utilisée.")

ETAPES[4849] = _ex([
    (1, "Verre ou arrosoir ?", "Comparer les tailles.", "L'arrosoir contient beaucoup plus d'eau ; un verre ne peut pas contenir 20 L.", "[IMAGE:tr4849_q1_corrige]",
     "L'**arrosoir** ; pour le verre, **20 cL**.", "Choisir 20 L pour le verre."),
    (2, "L'arrosoir", "Comparer à un verre.", "10 cL, c'est moins qu'un verre : bien trop peu pour un arrosoir.", "[IMAGE:tr4849_q2_corrige]",
     "On choisit **10 L**.", "Choisir 10 cL."),
    (3, "Estimer puis mesurer", "Compter des verres de 25 cL.", "On estime, puis on compte les verres pleins de 25 cL ; s'il reste un versement incomplet, on le mesure au récipient gradué et on l’ajoute.", "[IMAGE_2]",
     "La réponse dépend de la bouteille : une estimation, **puis une mesure**.", "Donner un nombre sans unité."),
    (4, "Une bouteille", "Comparer aux contenances connues.", "150 L, c'est plus que la moitié d'une baignoire.", "[IMAGE_3]",
     "Environ **150 cL**.", "Choisir 150 L."),
], "On choisit l'unité selon la taille du récipient.")

ETAPES[4850] = _ex([
    (1, "Une comparaison fiable", "Source pleine, récipient vide.", "La source pleine apporte toute sa contenance ; le récipient vide ne mélange pas d'autre eau.", "",
     "Chaque test : **source pleine, récipient vide**.", "Verser dans un récipient déjà rempli."),
    (2, "Les deux tests", "Lire chaque observation.", "A pleine ne remplit pas C ; C pleine ne remplit pas B.", "[IMAGE_2]",
     "C contient **plus que A**, B **plus que C**.", "Croire que A est la plus grande."),
    (3, "Ranger", "Enchaîner les deux comparaisons.", "A, puis C, puis B : A est la plus haute, mais la plus petite.", "[IMAGE:tr4850_q3_corrige]",
     "La plus grande contenance est **B** : Noé a tort.", "Juger sur la hauteur."),
    (4, "Une quatrième bouteille", "Même raisonnement.", "B pleine ne remplit pas D : D contient plus que B.", "[IMAGE_3]",
     "**A, C, B, D**.", "Placer D avant B."),
], "La hauteur ne suffit pas : on compare en transvasant.")

ALT = {
    "cours_tr_regrouper": "520 égale 500 plus 20 : 5 L et 20 cL.",
    "cours_tr_verres": "3 L égalent 300 cL ; six verres de 50 cL font 300 cL.",
    "cours_tr_quantite": "Le niveau de l'eau donne la quantité ; plein jusqu'en haut, c'est la contenance.",
    "tr4842_q2_corrige": "1 L égale 100 cL ; 4 L égalent 400 cL.",
    "tr4842_q3_corrige": "6 dL égalent 60 cL ; 2 L égalent 20 dL.",
    "tr4843_q1_corrige": "5 fois 20 donne 100 cL dans A : cinq intervalles de 20 cL.",
    "tr4843_q3_corrige": "A contient 100 cL, B 60 cL : pas pleins, on lit l'eau présente.",
    "tr4844_q1_corrige": "780 égale 700 plus 80 ; 700 cL égalent 7 L : 7 L et 80 cL.",
    "tr4844_q3_corrige": "7 L égalent 700 cL, 8 dL égalent 80 cL ; 700 plus 80 donne 780.",
    "tr4845_q1_corrige": "1 L égale 100 cL ; 100 cL est plus que 90 cL.",
    "tr4845_q2_corrige": "3 dL égalent 30 cL ; 30 cL est moins que 35 cL.",
    "tr4846_q1_corrige": "A 75 cL, B 100 cL, C 80 cL, D 200 cL.",
    "tr4846_q3_corrige": "80 moins 75 donne 5 : C contient 5 cL de plus que A.",
    "tr4847_q3_corrige": "3 fois 25 donne 75 ; 100 moins 75 donne 25 : il reste un verre.",
    "tr4848_q3_corrige": "175 égale 100 plus 75 ; 175 plus 125 donne 300 : 1 L et 75 cL.",
    "tr4849_q1_corrige": "Le verre a une petite contenance, l'arrosoir la plus grande ; le verre : 20 cL.",
    "tr4849_q2_corrige": "10 cL bien trop peu ; 10 L pour un grand arrosoir.",
    "tr4850_q3_corrige": "A, puis C, puis B : la plus haute n'est pas la plus grande.",
}
