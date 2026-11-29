"""Génère exercices.txt (format album) pour 385 « Résoudre en deux étapes » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402

QS = ["Que faut-il trouver en premier ?", "Calcule cette première quantité.", "Quel calcul permet maintenant de répondre à la question ?",
      "Effectue ce calcul et conclus.", "Vérifie le résultat de la deuxième étape."]
RET = ["Étape 1 : je trouve le nombre utile. Étape 2 : je réponds.", "Je vérifie la dernière étape à l’envers."]


def deux(typ, titre, ident, diff, phrase, e1, r1, m2, calc1, res1, ef2, e3, calc2, r2, res4, ef4, verif, s1, s2, s4,
         m5="Je refais l’étape 2 à l’envers.", res5=None):
    etapes = [("Le nombre utile", "Je cherche le nombre qui me manque pour répondre.", "Je réfléchis", e1, r1, "Faire le dernier calcul en premier."),
              ("Étape 1", m2, "Je calcule", calc1 + ".", res1, ef2),
              ("Étape 2", "Je repars du nombre trouvé à l’étape 1.", "Je choisis", e3, f"Le calcul est **{calc2}**.",
               "Repartir du nombre de départ au lieu du nombre de l’étape 1."),
              ("La réponse", "Je calcule l’étape 2.", "Je calcule", f"{calc2} = {r2}.", res4, ef4),
              ("Vérifier", m5, "Je vérifie", verif + ".", res5 or "On retrouve le nombre de l’étape 1 : **juste**.", "Vérifier en refaisant le même calcul.")]
    sol = [s1, s2, f"{calc2}.", s4, f"La vérification donne {verif}."]
    return (typ, titre, ident, diff, phrase, QS, etapes, RET, sol)


EXOS = [
    deux("Découverte", "Les prêts de livres", 5092, "easy", "Il y a 125 livres. On en apporte 38, puis on en prête 47. Combien en reste-t-il ?",
         "Avant de prêter, je dois savoir combien il y a de livres après l’apport.", "D’abord, **le nombre de livres après l’apport**.",
         "On apporte 38 livres : j’ajoute.", "125 + 38 = 163", "**163 livres** après l’apport.", "Prêter avant d’avoir apporté.",
         "163 livres, puis on en prête 47 : j’enlève.", "163 − 47", 116, "Il reste **116 livres**.", "Oublier l’échange aux unités : 3 − 7.",
         "116 + 47 = 163", "Le nombre de livres après l’apport.", "163 livres.", "116 livres."),
    deux("Découverte", "Les perles vertes", 5093, "easy", "Une boîte contient 245 perles : 86 rouges, 74 bleues, les autres vertes. Combien sont vertes ?",
         "Je réunis d’abord les perles dont je connais le nombre.", "D’abord, **le total des perles rouges et bleues**.",
         "Je réunis les deux parties connues.", "86 + 74 = 160", "**160 perles** rouges et bleues.", "Enlever 86, puis oublier les bleues.",
         "Le tout : 245. Les rouges et bleues : 160. J’enlève.", "245 − 160", 85, "Il y a **85 perles vertes**.", "Ajouter 245 et 160.",
         "85 + 160 = 245", "Le total des perles rouges et bleues.", "160 perles rouges et bleues.", "85 perles vertes."),
    deux("Découverte", "Le trajet du bus", 5094, "easy", "Un bus contient 43 voyageurs. 18 descendent, puis 27 montent. Combien y a-t-il de voyageurs ?",
         "Je cherche d’abord combien il reste de voyageurs après la descente.", "D’abord, **le nombre de voyageurs après la descente**.",
         "18 voyageurs descendent : j’enlève.", "43 − 18 = 25", "**25 voyageurs** après la descente.", "Ajouter les 18 qui descendent.",
         "25 voyageurs, puis 27 montent : j’ajoute.", "25 + 27", 52, "Il y a **52 voyageurs**.", "Oublier la retenue : 5 + 7 = 12.",
         "52 − 27 = 25", "Le nombre de voyageurs après la descente.", "25 voyageurs.", "52 voyageurs."),
    deux("Entraînement", "Les crayons et le cahier", 5095, "medium", "Tu achètes 6 crayons à 2 € chacun et un cahier à 5 €. Combien paies-tu ?",
         "Je cherche d’abord le prix des 6 crayons.", "D’abord, **le prix des six crayons**.",
         "6 crayons à 2 € : 6 fois 2 €.", "6 × 2 = 12", "Les crayons coûtent **12 €**.", "Ajouter 6 et 2 au lieu de multiplier.",
         "12 € de crayons et 5 € de cahier : j’ajoute.", "12 + 5", 17, "Je paie **17 €**.", "Oublier le cahier.",
         "17 − 5 = 12", "Le prix des six crayons.", "12 €.", "17 €."),
    deux("Entraînement", "La monnaie sur cinquante euros", 5096, "medium", "Tu achètes 7 jeux à 4 € chacun et tu donnes 50 €. Combien reçois-tu de monnaie ?",
         "Je cherche d’abord le prix des 7 jeux.", "D’abord, **le prix des sept jeux**.",
         "7 jeux à 4 € : 7 fois 4 €.", "7 × 4 = 28", "Les jeux coûtent **28 €**.", "Ajouter 7 et 4.",
         "Je donne 50 € pour payer 28 € : j’enlève.", "50 − 28", 22, "Je reçois **22 €** de monnaie.", "Calculer 28 − 50.",
         "22 + 28 = 50", "Le prix des sept jeux.", "28 €.", "22 € de monnaie."),
    deux("Entraînement", "Les fournitures de huit enfants", 5097, "medium", "Pour 8 enfants, il faut un cahier à 3 € et une pochette à 2 € par enfant. Quel est le coût total ?",
         "Je cherche d’abord ce que coûte un seul enfant.", "D’abord, **le coût pour un enfant**.",
         "Un cahier et une pochette : j’ajoute.", "3 + 2 = 5", "Un enfant coûte **5 €**.", "Multiplier 3 par 2.",
         "5 € par enfant, pour 8 enfants : 8 fois 5 €.", "8 × 5", 40, "Le coût total est de **40 €**.", "Calculer 8 + 5.",
         "5 × 8 = 40", "Le coût pour un enfant.", "5 €.", "40 €.", m5="Je change l’ordre des facteurs.",
         res5="On retrouve 40 : **juste**."),
    deux("Problème", "Les sacs de balles", 5098, "medium", "On prépare 5 sacs de 6 balles, puis on ajoute 9 balles seules. Combien de balles y a-t-il ?",
         "Je cherche d’abord combien il y a de balles dans les sacs.", "D’abord, **le nombre de balles dans les cinq sacs**.",
         "5 sacs de 6 : 5 fois 6.", "5 × 6 = 30", "**30 balles** dans les sacs.", "Ajouter 5 et 6.",
         "30 balles et 9 balles seules : j’ajoute.", "30 + 9", 39, "Il y a **39 balles**.", "Oublier les 9 balles seules.",
         "39 − 9 = 30", "Le nombre de balles dans les cinq sacs.", "30 balles.", "39 balles."),
    deux("Problème", "Les places encore libres", 5099, "medium", "Il y a 260 places. On en réserve 135 le matin et 78 l’après-midi. Combien restent libres ?",
         "Je réunis d’abord toutes les places réservées.", "D’abord, **le total des places réservées**.",
         "Je réunis le matin et l’après-midi.", "135 + 78 = 213", "**213 places** réservées.", "Enlever 135 et oublier 78.",
         "260 places, dont 213 réservées : j’enlève.", "260 − 213", 47, "Il reste **47 places libres**.", "Oublier l’échange aux unités : 0 − 3.",
         "47 + 213 = 260", "Le total des places réservées.", "213 places réservées.", "47 places libres."),
    deux("Synthèse", "Les quatre livres de Lina", 5100, "hard", "Lina reçoit 30 €. Elle achète 4 livres à 5 € chacun. Elle dit qu’il lui reste 26 €. Explique et corrige.",
         "Je cherche d’abord combien coûtent les 4 livres.", "D’abord, **le prix des quatre livres**.",
         "4 livres à 5 € : 4 fois 5 €.", "4 × 5 = 20", "Les livres coûtent **20 €**.", "Retirer seulement 4 € comme Lina : 30 − 4 = 26.",
         "30 € moins les 20 € des livres.", "30 − 20", 10, "Il reste **10 €** à Lina, pas 26 €.", "Retirer le nombre de livres au lieu de leur prix.",
         "10 + 20 = 30", "Le prix des quatre livres.", "20 €.", "10 €."),
    deux("Synthèse", "Les craies de la classe", 6428, "hard", "Une classe a 4 boîtes de 8 craies. On utilise 11 craies. Combien de craies restent ?",
         "Je cherche d’abord combien il y a de craies dans les boîtes.", "D’abord, **le nombre de craies dans les quatre boîtes**.",
         "4 boîtes de 8 : 4 fois 8.", "4 × 8 = 32", "**32 craies** dans les boîtes.", "Ajouter 4 et 8.",
         "32 craies, on en utilise 11 : j’enlève.", "32 − 11", 21, "Il reste **21 craies**.", "Ajouter 11 au lieu de l’enlever.",
         "21 + 11 = 32", "Le nombre de craies dans les quatre boîtes.", "32 craies.", "21 craies."),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
