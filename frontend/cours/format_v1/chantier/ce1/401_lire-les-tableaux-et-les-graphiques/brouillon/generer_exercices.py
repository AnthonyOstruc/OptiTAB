"""Génère exercices.txt (format album) pour 401 « Lire les tableaux et les graphiques » : mêmes Id, même ordre, mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402

TAB = ("Le tableau indique les élèves venant à pied ou à vélo, pour chaque jour.\n\n"
       "| Déplacement | Lundi | Mardi |\n|---|---|---|\n| À pied | 8 | 10 |\n| À vélo | 5 | 7 |\n\n"
       "On compte ici seulement les déplacements À pied et À vélo pour le jour indiqué. Les autres modes éventuels ne sont pas donnés.")
VOT = ("Les barres représentent les votes pour une activité : Lecture, Dessin ou Ballon. Une graduation vaut un vote. Une seule réponse est comptée par personne. "
       "Les questions 1 à 4 utilisent le vote initial ; les deux nouvelles personnes sont ajoutées à la question 5.")

# questions et corrigés réutilisés (tableau des déplacements)
QD = {"vm": "Combien d’élèves viennent à vélo le mardi ?", "lu": "Combien d’élèves viennent à pied ou à vélo le lundi ?",
      "ma": "Combien d’élèves viennent à pied ou à vélo le mardi ?", "ve": "Quel jour compte le plus d’élèves à vélo ? Quel est l’écart ?",
      "di": "De combien le total du mardi dépasse-t-il celui du lundi ?"}
SD = {"vm": "7 élèves.", "lu": "13 élèves.", "ma": "17 élèves.", "ve": "Mardi, avec 2 élèves de plus.", "di": "4 élèves."}


def e(t_, m, et_t, et, res, ef):
    return (t_, m, et_t, et, res, ef)


ED = {"vm": e("Une case", "Je croise la ligne « À vélo » et la colonne « Mardi ».", "Je lis", "La case vaut 7.", "**7 élèves**.", "Lire la ligne À pied."),
      "lu": e("Le lundi", "Je lis toute la colonne Lundi.", "J’ajoute", "8 + 5 = 13.", "**13 élèves**.", "Ajouter une ligne au lieu d’une colonne."),
      "ma": e("Le mardi", "Je lis toute la colonne Mardi.", "J’ajoute", "10 + 7 = 17.", "**17 élèves**.", "Oublier une case."),
      "ve": e("À vélo", "Je compare les deux cases de la ligne À vélo.", "Je compare", "5 lundi, 7 mardi : 7 − 5 = 2.", "**Mardi**, avec **2 élèves de plus**.",
              "Comparer les élèves à pied."),
      "di": e("Les deux totaux", "Je compare 17 et 13.", "Je calcule", "17 − 13 = 4.", "**4 élèves**.", "Ajouter au lieu de soustraire.")}
QV = {"ec": "Combien de votes de plus vont à Ballon qu’à Dessin ?", "to": "Combien de personnes ont répondu ?",
      "mx": "Quelle activité reçoit le plus de votes ? Combien de votes vont à Dessin ?", "le": "Combien de votes vont à Lecture ?",
      "no": "Deux nouvelles personnes choisissent Dessin. Quel est le nouveau total des votes ?"}
SV = {"ec": "3 votes.", "to": "13 personnes.", "mx": "Ballon : 6 votes ; Dessin : 3 votes.", "le": "4 votes.", "no": "15 votes."}
EV = {"ec": e("L’écart", "Je lis les deux hauteurs.", "Je calcule", "Ballon 6, Dessin 3 : 6 − 3 = 3.", "**3 votes**.", "Répondre 6."),
      "to": e("Le total", "Une graduation = un vote ; j’ajoute les barres.", "Je calcule", "4 + 3 + 6 = 13.", "**13 personnes**.", "Oublier une barre."),
      "mx": e("Le plus de votes", "La barre la plus haute ; puis je lis Dessin.", "Je lis", "Ballon monte à 6 ; Dessin à 3.",
              "**Ballon : 6 votes** ; **Dessin : 3 votes**.", "Choisir la première barre."),
      "le": e("Lecture", "Je lis la hauteur sur la graduation.", "Je lis", "La barre Lecture s’arrête à 4.", "**4 votes**.", "Lire la barre voisine."),
      "no": e("Deux votes de plus", "J’ajoute 2 au total.", "Je calcule", "13 + 2 = 15.", "**15 votes**.", "Oublier l’ancien total.")}
RD = ["Une case : je croise une ligne et une colonne.", "Un total : j’ajoute toute une ligne ou toute une colonne."]
RV = ["Une graduation = un vote.", "Total : j’ajoute les hauteurs."]


def ex_tab(typ, titre, ident, diff, ordre):
    return (typ, titre, ident, diff, TAB, [QD[k] for k in ordre], [ED[k] for k in ordre], RD, [SD[k] for k in ordre])


def ex_vot(typ, titre, ident, diff, ordre):
    return (typ, titre, ident, diff, VOT, [QV[k] for k in ordre], [EV[k] for k in ordre], RV, [SV[k] for k in ordre])


EXOS = [
    ex_tab("Découverte", "Comparer les deux jours", 5238, "easy", ["ve", "lu", "ma", "vm", "di"]),
    ex_tab("Découverte", "La bonne case du tableau", 5236, "easy", ["vm", "lu", "ma", "ve", "di"]),
    ex_tab("Découverte", "Le total du lundi", 5237, "easy", ["lu", "vm", "ma", "ve", "di"]),
    ex_vot("Entraînement", "L’écart entre deux jeux", 5241, "medium", ["ec", "to", "mx", "le", "no"]),
    ex_vot("Entraînement", "Le nombre de votants", 5240, "medium", ["to", "mx", "ec", "le", "no"]),
    ex_vot("Entraînement", "Le vote préféré", 5239, "medium", ["mx", "to", "ec", "le", "no"]),
    ("Problème", "Des barres sans noms", 5243, "medium",
     "Un premier graphique a des barres de hauteurs 4, 3 et 6, mais aucun nom sous les barres. On fournit ensuite le graphique complet ci-dessous. "
     "Une seule réponse est comptée par personne. Les questions 1 à 4 utilisent le vote initial ; les deux nouvelles personnes sont ajoutées à la question 5.",
     ["Pourquoi le premier graphique ne permet-il pas de savoir qui a reçu 6 votes ?", QV["to"], QV["ec"], QV["le"], QV["no"]],
     [e("Sans noms", "Une barre doit dire à quel choix elle correspond.", "J’explique", "On voit 6, mais on ne sait pas de quel choix.",
        "Il manque **les noms des choix** sous les barres.", "Deviner le nom."), EV["to"], EV["ec"], EV["le"], EV["no"]],
     ["Un graphique sans noms ne se lit pas."] + RV,
     ["Il manque les noms des choix sous les barres.", SV["to"], SV["ec"], SV["le"], SV["no"]]),
    ("Problème", "Inventer deux questions", 5244, "medium", TAB,
     ["Invente une question dont la réponse se lit dans une seule case, puis réponds.", "Invente une question demandant une addition, puis réponds.",
      QD["ma"], QD["ve"], QD["di"]],
     [e("Une seule case", "Je choisis une ligne et une colonne.", "J’invente", "« Combien d’élèves viennent à vélo lundi ? » : la case vaut 5.",
        "**Combien d’élèves viennent à vélo lundi ? 5 élèves.**", "Poser une question sans réponse dans le tableau."),
      e("Une addition", "Je choisis toute une colonne.", "J’invente", "« Combien viennent à pied ou à vélo mardi ? » : 10 + 7 = 17.",
        "**Combien viennent à pied ou à vélo mardi ? 17 élèves.**", "Additionner des cases qui ne vont pas ensemble."),
      ED["ma"], ED["ve"], ED["di"]], RD,
     ["Combien d’élèves viennent à vélo lundi ? 5 élèves.", "Combien viennent à pied ou à vélo mardi ? 17 élèves.", SD["ma"], SD["ve"], SD["di"]]),
    ex_tab("Synthèse", "Le total du mardi", 5242, "hard", ["ma", "lu", "vm", "ve", "di"]),
    ("Synthèse", "Deux équipes à la bibliothèque", 6600, "hard",
     "Quatorze élèves sont répartis entre deux équipes A et B. Chacun a emprunté un seul livre : une BD ou un album. Le tableau donne les effectifs selon ces deux critères.\n\n"
     "| Livre | Équipe A | Équipe B |\n|---|---|---|\n| BD | 3 | 5 |\n| Albums | 4 | 2 |",
     ["Combien d’élèves de B ont emprunté une BD ?", "Combien d’élèves de A ont emprunté un album ?", "Combien d’élèves compte l’équipe A ?",
      "Combien d’élèves compte l’équipe B ?", "Quelle équipe compte le plus d’élèves avec une BD, et de combien ?"],
     [e("BD, équipe B", "Je croise la ligne BD et la colonne Équipe B.", "Je lis", "La case vaut 5.", "**5 élèves**.", "Lire la colonne A."),
      e("Albums, équipe A", "Je croise la ligne Albums et la colonne Équipe A.", "Je lis", "La case vaut 4.", "**4 élèves**.", "Lire la ligne BD."),
      e("Équipe A", "Toute la colonne A.", "J’ajoute", "3 + 4 = 7.", "**7 élèves**.", "Ajouter une ligne."),
      e("Équipe B", "Toute la colonne B.", "J’ajoute", "5 + 2 = 7.", "**7 élèves**.", "Oublier une case."),
      e("Les BD", "Je compare la ligne BD.", "Je compare", "A : 3, B : 5 ; 5 − 3 = 2.", "**Équipe B**, avec **2 élèves de plus**.", "Comparer les albums.")],
     RD, ["5 élèves.", "4 élèves.", "7 élèves.", "7 élèves.", "Équipe B, avec 2 élèves de plus."]),
]

out = "".join(exercice(*ex) for ex in EXOS)
(ICI / "exercices.txt").write_text(out, encoding="utf-8")
print("exercices :", len(EXOS))
