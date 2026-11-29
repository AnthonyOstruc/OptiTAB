"""Écrit figures/plan.json (ordre des images + textes alternatifs) pour 393."""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
cours = ["c_aiguilles", "c_pile", "c_tour", "c_quarts", "c_avance", "c_moins", "c_journee", "c_plus12", "c_numerique", "c_dessiner"]
ids = [5164, 5165, 5166, 5167, 5168, 5169, 5170, 5171, 5172, 6436]
alt = {
    "c_aiguilles": "Horloge à 3 h : petite aiguille orange pour les heures, grande bleue pour les minutes",
    "c_pile": "Horloges à 7 h et à 1 h : grande aiguille sur 12, heure pile",
    "c_tour": "Cadran avec les minutes de 5 en 5 : un tour de la grande vaut 60 minutes",
    "c_quarts": "1 h pile, 1 h 15 et quart, 1 h 30 et demie, 1 h 45 moins le quart",
    "c_avance": "5 h puis 5 h 30 : la petite aiguille avance au milieu entre 5 et 6",
    "c_moins": "1 h 45 : il manque 15 minutes, 2 h moins le quart",
    "c_journee": "8 h 15 le matin et 20 h 15 le soir : même position des aiguilles",
    "c_plus12": "3 h plus 12 égale 15 h ; 7 h plus 12 égale 19 h",
    "c_numerique": "Horloge à 3 h 30 et affichage numérique 15:30",
    "c_dessiner": "Dessiner 4 h 15 : d’abord la grande sur 3, puis la petite juste après 4",
}
D = {1: ["Horloges A et B du matin", "La grande aiguille donne les minutes", "Grande sur 3 : 15 minutes", "Horloge A : 9 h 15",
         "Horloge B : 11 h 30", "La petite de B entre 11 et 12"],
     2: ["Cadran vide pour dessiner 6 h 45", "Trois quarts d’heure colorés", "Grande aiguille sur 9", "Petite aiguille entre 6 et 7",
         "Petite aiguille plus près du 7", "6 h 45 : 7 h moins le quart"],
     3: ["Horloge à 4 h de l’après-midi", "Grande aiguille sur 12", "Petite aiguille sur 4", "4 h plus 12 égale 16 h",
         "4 h et 16 h : même position", "Horloge et affichage 16:00"],
     4: ["Horloges A et B de l’après-midi", "Horloge A : 15 minutes", "Horloge A : 2 h est commencée", "2 h 15 plus 12 : 14 h 15",
         "Horloge B : 45 minutes", "5 h 45 plus 12 : 17 h 45"],
     5: ["Cadran partagé en quatre quarts d’heure", "Une demi-heure : 30 minutes", "Un quart d’heure : 15 minutes",
         "Deux quarts d’heure : 30 minutes", "Deux quarts égalent une demie", "Trois quarts d’heure : 45 minutes"],
     6: ["Cadran vide pour dessiner 20 h 30", "20 h moins 12 égale 8 h", "Grande aiguille sur 6", "Petite au milieu de 8 et 9",
         "8 h et demie du soir", "Horloge corrigée et affichage 20:30"],
     7: ["Horloge à 10 h 45 le matin", "Horloge à 11 h pile", "Il manque 15 minutes avant 11 h", "15 minutes : un quart d’heure",
         "10 h 45 égale 11 h moins le quart", "Grande aiguille sur 9"],
     8: ["Horloge de Noé : petite aiguille sur 7", "30 minutes : une demi-heure", "7 h puis 7 h 30 : la petite avance",
         "Petite au milieu de 7 et 8", "Grande aiguille sur 6", "Horloge de Noé fausse et horloge corrigée"],
     9: ["Affichage du début du film : 18:15", "18 h moins 12 égale 6 h", "15 minutes : un quart d’heure", "6 h et quart du soir",
         "Grande aiguille sur 3", "Petite aiguille un peu après 6"],
     10: ["Cadran vide et affichage 21:45", "21 h moins 12 égale 9 h", "Grande aiguille sur 9", "Petite entre 9 et 10, près du 10",
          "10 h moins le quart du soir", "Affichage numérique 21:45"]}
for k, lst in D.items():
    for j, a in enumerate(lst):
        alt[f"en{k}" if j == 0 else f"ex{k}_q{j}"] = a
plan = {"cours": {"394": cours}, "fiches": {"332": ["c_aiguilles", "c_quarts", "c_moins", "c_journee"]},
        "exercices": {str(i): [f"en{k}"] + [f"ex{k}_q{q}" for q in range(1, 6)] for k, i in enumerate(ids, 1)}, "alt": alt}
tous = set(cours) | {n for v in plan["exercices"].values() for n in v}
assert tous <= set(alt) and all(len(a) >= 15 for a in alt.values()), [a for a in alt.values() if len(a) < 15]
(ICI / "figures" / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("plan ok", len(tous))
