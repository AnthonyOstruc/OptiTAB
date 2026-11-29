"""Génère exercices.txt (format album) pour 400 « Enquêter et construire un graphique » : mêmes Id, même ordre, mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402

Q12 = ("Douze personnes ont répondu à la question « Quelle activité préfères-tu : lecture, dessin ou ballon ? » Une seule réponse est autorisée.\n\n"
       "Lecture, Ballon, Dessin, Ballon, Lecture, Dessin, Lecture, Ballon, Dessin, Ballon, Lecture, Ballon.")
TF = "| Réponse | Marques |\n|---|---|\n| Pomme | I I I I I I |\n| Poire | I I I I |\n| Banane | I I I |"
Q13 = "Treize personnes répondent à la question « Quel fruit préfères-tu : pomme, poire ou banane ? » Chacune choisit un seul fruit.\n\n" + TF
T12 = "| Choix | Effectif |\n|---|---|\n| Lecture | 4 |\n| Dessin | 3 |\n| Ballon | 5 |"
T13 = "| Choix | Effectif |\n|---|---|\n| Pomme | 6 |\n| Poire | 4 |\n| Banane | 3 |"
Q_TOT, Q_DIA, Q_MAX, Q_ECA = ("Combien de personnes ont répondu ?", "Construis un diagramme en barres : une case représente une personne.",
                              "Quel choix est le plus fréquent ?", "Quel écart sépare le choix le plus fréquent du moins fréquent ?")
S12 = ["12 personnes.", "Barres de hauteurs 4, 3, 5, dans l’ordre des choix.", "Ballon : 5 réponses.", "2 réponses."]
S13 = ["13 personnes.", "Barres de hauteurs 6, 4, 3, dans l’ordre des choix.", "Pomme : 6 réponses.", "3 réponses."]


def e(t_, m, et_t, et, res, ef):
    return (t_, m, et_t, et, res, ef)


E_TAB12 = e("Le tableau", "Je compte les réponses de chaque choix.", "Je compte", "Lecture : 4 ; Dessin : 3 ; Ballon : 5.", "**Lecture 4, Dessin 3, Ballon 5**.",
            "Compter deux fois la même réponse.")
E_TOT12 = e("Le total", "J’ajoute les effectifs.", "Je calcule", "4 + 3 + 5 = 12.", "**12 personnes**.", "Oublier une catégorie.")
E_DIA12 = e("Le diagramme", "Une case par personne, une barre par choix.", "Je colorie", "4 cases pour Lecture, 3 pour Dessin, 5 pour Ballon.",
            "Barres de hauteurs **4, 3, 5**, dans l’ordre des choix.", "Colorier une case de trop.")
E_MAX12 = e("Le plus fréquent", "Je cherche la barre la plus haute.", "Je compare", "5 est plus grand que 4 et que 3.", "**Ballon : 5 réponses**.",
            "Choisir la première barre.")
E_ECA12 = e("L’écart", "Le plus grand moins le plus petit.", "Je calcule", "5 − 3 = 2.", "**2 réponses**.", "Répondre 5.")
E_TOT13 = e("Le total", "J’ajoute les effectifs.", "Je calcule", "6 + 4 + 3 = 13.", "**13 personnes**.", "Oublier une catégorie.")
E_DIA13 = e("Le diagramme", "Une case par personne.", "Je colorie", "6 cases pour Pomme, 4 pour Poire, 3 pour Banane.",
            "Barres de hauteurs **6, 4, 3**, dans l’ordre des choix.", "Colorier une case de trop.")
E_MAX13 = e("Le plus fréquent", "La barre la plus haute.", "Je compare", "6 est plus grand que 4 et que 3.", "**Pomme : 6 réponses**.", "Choisir Banane.")
E_ECA13 = e("L’écart", "Le plus grand moins le plus petit.", "Je calcule", "6 − 3 = 3.", "**3 réponses**.", "Répondre 6.")
R12 = ["Une personne, une réponse, une case.", "Total = somme des effectifs."]

EXOS = [
    ("Découverte", "Des marques au tableau", 5228, "easy", Q12,
     ["Complète le tableau des effectifs.", Q_TOT, Q_DIA, Q_MAX, Q_ECA], [E_TAB12, E_TOT12, E_DIA12, E_MAX12, E_ECA12], R12, [T12] + S12),
    ("Découverte", "Dessiner les barres", 5229, "easy", Q12,
     ["Complète le tableau des effectifs.", Q_TOT, Q_DIA, Q_MAX, Q_ECA],
     [e("Le tableau", "Je compte les marques de chaque ligne.", "Je compte", "Lecture : 4 ; Dessin : 3 ; Ballon : 5.", "**Lecture 4, Dessin 3, Ballon 5**.",
        "Oublier une réponse du relevé."),
      E_TOT12,
      e("Les barres", "Je colorie de bas en haut, une case par personne.", "Je colorie", "Je numérote les cases pour ne pas me tromper.",
        "Barres de hauteurs **4, 3, 5**, dans l’ordre des choix.", "Commencer une barre en l’air."),
      E_MAX12, E_ECA12], R12, [T12] + S12),
    ("Découverte", "Recueillir une réponse par personne", 5227, "easy",
     "Mène une enquête auprès de 6 à 12 personnes sur leur préférence : lecture, dessin ou ballon. Une seule réponse est autorisée. "
     "Pour les questions 2 à 5, utilise le relevé d’exemple ci-dessous, recueilli auprès de douze personnes.\n\n"
     "Lecture, Ballon, Dessin, Ballon, Lecture, Dessin, Lecture, Ballon, Dessin, Ballon, Lecture, Ballon. "
     "La figure propose les lignes à préparer ; tes marques personnelles peuvent différer de celles de l’exemple.",
     ["Pose la question à 6 à 12 personnes et note les réponses, une marque par personne.", Q_TOT, Q_DIA, Q_MAX, Q_ECA],
     [e("Recueillir", "Je pose la même question à chacun.", "Je note", "Une marque dans la bonne ligne pour chaque réponse.",
        "Un **relevé personnel de 6 à 12 marques**, une par personne.", "Mettre deux marques pour la même personne."),
      E_TOT12, E_DIA12, E_MAX12, E_ECA12], R12,
     ["Un relevé personnel de 6 à 12 marques, une par personne. Exemple fourni :\n\n| Choix | Marques |\n|---|---|\n| Lecture | I I I I |\n| Dessin | I I I |\n| Ballon | I I I I I |"]
     + S12),
    ("Entraînement", "Annoncer le choix préféré", 5230, "medium", Q12,
     ["Annonce le choix le plus fréquent avec son effectif.", Q_TOT, Q_DIA, "Dessin est-il à égalité avec Lecture ?", Q_ECA],
     [e("Le choix préféré", "Je cherche le plus grand effectif et je le dis avec son nombre.", "Je compare", "Ballon a 5 réponses, plus que les autres.",
        "**Ballon : 5 réponses**.", "Donner le nom sans le nombre."),
      E_TOT12, E_DIA12,
      e("Égalité ?", "Égalité : même nombre.", "Je compare", "Dessin : 3 ; Lecture : 4.", "**Non** : Dessin a 3 réponses et Lecture 4.",
        "Dire oui parce que les barres sont proches."),
      E_ECA12], R12,
     ["Ballon : 5 réponses.", "12 personnes.", "Barres de hauteurs 4, 3, 5, dans l’ordre des choix.", "Non : Dessin a 3 réponses et Lecture 4.", "2 réponses."]),
    ("Entraînement", "Contrôler les deux totaux", 5231, "medium", Q12,
     ["Complète le tableau des effectifs.", Q_TOT, Q_DIA, Q_MAX, "Le graphique a 11 cases coloriées au total. Peut-il être correct ?"],
     [E_TAB12, E_TOT12, E_DIA12, E_MAX12,
      e("11 cases ?", "Il faut autant de cases que de personnes.", "Je compare", "12 personnes, donc 12 cases.",
        "**Non** : il doit y avoir **12 cases** coloriées, il manque 1 case.", "Accepter 11 cases.")], R12,
     [T12, "12 personnes.", "Barres de hauteurs 4, 3, 5, dans l’ordre des choix.", "Ballon : 5 réponses.", "Non : il doit y avoir 12 cases coloriées, il manque 1 case."]),
    ("Entraînement", "Une seule réponse autorisée", 5232, "medium",
     Q12 + "\n\nUne treizième personne répond d’abord « lecture et dessin ». Sa réponse n’est pas encore ajoutée au relevé. "
     "Les questions 2 à 4 utilisent seulement les douze réponses validées initiales. La mise à jour est demandée à la question 5.",
     ["Que dois-tu lui demander avant d’ajouter sa réponse ?", Q_TOT, Q_DIA, Q_MAX,
      "Cette personne choisit finalement Lecture. Quels sont les nouveaux effectifs et le total ?"],
     [e("Une seule réponse", "La règle : un seul choix par personne.", "Je demande", "« Choisis une seule activité. »",
        "Lui demander de **choisir une seule activité** ; compter ensuite **une seule réponse**.", "Compter deux réponses pour elle."),
      e("Le total", "Seulement les réponses validées.", "Je calcule", "4 + 3 + 5 = 12.", "**12 personnes**.", "Compter la 13e personne trop tôt."),
      E_DIA12, E_MAX12,
      e("La mise à jour", "J’ajoute 1 à Lecture.", "Je calcule", "4 + 1 = 5 ; total 12 + 1 = 13.", "**Lecture : 5 ; Dessin : 3 ; Ballon : 5 ; total : 13**.",
        "Oublier de changer le total.")], ["Une personne, une seule réponse.", "Un nouveau choix change un effectif et le total."],
     ["Lui demander de choisir une seule activité ; compter ensuite une seule réponse.", "12 personnes.", "Barres de hauteurs 4, 3, 5, dans l’ordre des choix.",
      "Ballon : 5 réponses.", "Lecture : 5 ; Dessin : 3 ; Ballon : 5 ; total : 13."]),
    ("Problème", "Ce que raconte une hauteur", 5235, "medium", Q13,
     ["Explique ce que représente la hauteur de la barre Pomme.", Q_TOT, Q_DIA, Q_MAX, Q_ECA],
     [e("La hauteur", "Une case = une personne.", "J’explique", "La barre Pomme a 6 cases.", "La hauteur **6** représente les **6 personnes** qui ont choisi Pomme.",
        "Dire que c’est 6 pommes."),
      E_TOT13, E_DIA13, E_MAX13, E_ECA13], ["La hauteur d’une barre = le nombre de réponses."],
     ["La hauteur 6 représente les 6 personnes qui ont choisi Pomme."] + S13),
    ("Problème", "Deux représentations des réponses", 5234, "medium", Q13,
     ["Complète le tableau des effectifs.", Q_TOT, Q_DIA, Q_MAX, "Comment vérifier que le tableau et les barres racontent les mêmes résultats ?"],
     [e("Le tableau", "Je compte les marques.", "Je compte", "Pomme : 6 ; Poire : 4 ; Banane : 3.", "**Pomme 6, Poire 4, Banane 3**.", "Compter les espaces."),
      E_TOT13, E_DIA13, E_MAX13,
      e("Vérifier", "Je compare chaque effectif à chaque hauteur, puis les totaux.", "Je compare", "Mêmes nombres partout, même total.",
        "**Pomme : 6 ; Poire : 4 ; Banane : 3 ; total : 13**.", "Ne comparer qu’une barre.")],
     ["Tableau et diagramme doivent donner les mêmes nombres."], [T13] + S13[:3] + ["Pomme : 6 ; Poire : 4 ; Banane : 3 ; total : 13."]),
    ("Synthèse", "Préparer une nouvelle enquête", 5233, "hard", "Pour les questions 2 à 5, utilise cet exemple. " + Q13,
     ["Prépare une nouvelle enquête sur un sujet de ton choix, avec deux à cinq réponses possibles. Écris la question et les choix.", Q_TOT, Q_DIA, Q_MAX, Q_ECA],
     [e("La question", "Une question claire et 2 à 5 choix.", "J’écris", "Chaque personne pourra choisir un seul choix.",
        "Par exemple : **Quel fruit préfères-tu : pomme, poire ou banane ?**", "Oublier d’écrire les choix."),
      E_TOT13, E_DIA13, E_MAX13, E_ECA13], ["Une bonne enquête : une question, des choix, une seule réponse par personne."],
     ["Quel fruit préfères-tu : pomme, poire ou banane ?"] + S13),
    ("Synthèse", "Zéro réponse et égalité", 6491, "hard",
     "Huit élèves répondent à la question : « Parmi à pied, vélo et bus, comment es-tu venu à l’école ce matin ? » Une seule réponse est retenue par élève. "
     "Quatre répondent À pied, aucun Vélo et quatre Bus.",
     ["Écris les effectifs des trois catégories.", "Combien d’élèves ont répondu ?", "Construis les barres avec une graduation par élève.",
      "Quels choix sont les plus fréquents ?", "Que signifie le zéro pour Vélo dans cette enquête ?"],
     [e("Les effectifs", "Je lis l’énoncé.", "Je relève", "« Aucun » veut dire 0.", "**À pied : 4 ; Vélo : 0 ; Bus : 4**.", "Oublier Vélo."),
      e("Le total", "J’ajoute.", "Je calcule", "4 + 0 + 4 = 8.", "**8 élèves**.", "Répondre 9."),
      e("Les barres", "Une case par élève.", "Je colorie", "4 cases, aucune case, 4 cases.", "Barres de hauteurs **4, 0, 4**, dans l’ordre des choix.",
        "Dessiner une petite barre pour Vélo."),
      e("Les plus fréquents", "Deux barres ont la même hauteur.", "Je compare", "À pied et Bus ont 4 chacun.", "**À pied et Bus : 4 réponses chacun**.",
        "N’en citer qu’un."),
      e("Le zéro", "0 réponse.", "J’explique", "Personne n’a choisi ce moyen.", "**Aucun** des huit élèves interrogés n’a choisi Vélo.",
        "Dire que Vélo n’existe pas.")], ["Zéro : aucune réponse, pas de barre.", "Égalité : même hauteur."],
     ["À pied : 4 ; Vélo : 0 ; Bus : 4.", "8 élèves.", "Barres de hauteurs 4, 0, 4, dans l’ordre des choix.", "À pied et Bus : 4 réponses chacun.",
      "Aucun des huit élèves interrogés n’a choisi Vélo."]),
]

out = "".join(exercice(*ex) for ex in EXOS)
(ICI / "exercices.txt").write_text(out, encoding="utf-8")
print("exercices :", len(EXOS))
