"""Génère exercices.txt (format album) pour 380 « Construire les autres tables » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice, q_serie, s_serie, serie  # noqa: E402

EXOS = [
    ("Découverte", "Lire six rangées de sept", 5047, "easy", "Voici des points rangés en 6 lignes de 7.",
     ["Écris la multiplication représentée et calcule-la."] + q_serie(6, 7, "ligne"),
     [("6 lignes de 7", "6 lignes, c’est 5 lignes et encore 1 ligne.", "Je coupe", "5 × 7 = 35 et 1 × 7 = 7. Puis 35 + 7 = 42.",
       "6 × 7 = **42**.", "Oublier la sixième ligne et répondre 35.")] + serie(6, 7, "ligne", "points", "de 7"),
     ["Fois 6 : fois 5, puis encore une fois.", "6 × 7 = 7 × 6 = 42."],
     ["6 × 7 = 42."] + s_serie(6, 7)),

    ("Découverte", "S’appuyer sur les produits connus", 5048, "easy", "Calcule ces trois multiplications.",
     ["Calcule 6 × 6, 7 × 8 et 9 × 4."] + q_serie(6, 6, "ligne"),
     [("Trois produits", "Je pars d’un résultat connu : fois 5 ou fois 10.", "Je calcule",
       "5 × 6 = 30, puis 30 + 6 = 36. 5 × 8 = 40, puis 40 + 16 = 56. 10 × 4 = 40, puis 40 − 4 = 36.",
       "6 × 6 = **36** ; 7 × 8 = **56** ; 9 × 4 = **36**.", "Pour 9 × 4, retirer 1 au lieu de 4.")]
     + serie(6, 6, "ligne", "points", "de 6"),
     ["Un produit oublié se retrouve avec fois 5 ou fois 10."],
     ["6 × 6 = 36 ; 7 × 8 = 56 ; 9 × 4 = 36."] + s_serie(6, 6)),

    ("Découverte", "Compléter les facteurs", 5049, "easy", "Trouve le nombre caché par le point d’interrogation.",
     ["Complète : 8 × ? = 48 ; 7 × ? = 63 ; ? × 9 = 72."] + q_serie(8, 6, "ligne"),
     [("Les nombres cachés", "Je cherche le bon résultat dans les tables de 8, de 7 et de 9.", "Je cherche",
       "8 lignes de 6 font 48 ; 7 lignes de 9 font 63 ; 8 lignes de 9 font 72.",
       "8 × **6** = 48 ; 7 × **9** = 63 ; **8** × 9 = 72.", "Soustraire les deux nombres au lieu de chercher dans la table.")]
     + serie(8, 6, "ligne", "points", "de 6"),
     ["Pour un nombre caché, je parcours la table jusqu’au bon résultat."],
     ["Les nombres manquants sont 6 ; 9 ; 8."] + s_serie(8, 6)),

    ("Entraînement", "Prendre dix groupes moins un", 5050, "medium", "Retrouve 9 × 7 à partir de 10 × 7.",
     ["Retrouve 9 × 7 avec 10 × 7 moins un groupe de 7."] + q_serie(9, 7, "ligne"),
     [("Dix moins un", "9 groupes, c’est 10 groupes moins 1 groupe.", "Je retire", "10 × 7 = 70, puis 70 − 7 = 63.",
       "9 × 7 = **63**.", "Retirer 1 au lieu de 7 et répondre 69.")] + serie(9, 7, "ligne", "points", "de 7"),
     ["Fois 9 : fois 10, puis je retire un groupe entier."],
     ["9 × 7 = 63."] + s_serie(9, 7)),

    ("Entraînement", "Doubler quatre groupes", 5051, "medium", "Il y a 8 sacs de 6 points.",
     ["Retrouve 8 × 6 en doublant 4 × 6."] + q_serie(8, 6, "sac"),
     [("Le double", "8 groupes, c’est deux fois 4 groupes.", "Je double", "4 × 6 = 24, puis 24 + 24 = 48.", "8 × 6 = **48**.",
       "Oublier de doubler et répondre 24.")] + serie(8, 6, "sac", "points", "de 6"),
     ["Fois 8 : le double de fois 4."],
     ["8 × 6 = 48."] + s_serie(8, 6)),

    ("Entraînement", "Mémoriser les produits carrés", 5052, "medium", "Calcule ces trois carrés.",
     ["Calcule 8 × 8, 9 × 9 et 7 × 7."] + q_serie(8, 8, "ligne"),
     [("Trois carrés", "Un carré : autant de lignes que de colonnes. Je pars d’un résultat connu.", "Je calcule",
       "4 × 8 = 32, puis 32 + 32 = 64. 10 × 9 = 90, puis 90 − 9 = 81. 5 × 7 = 35, puis 35 + 14 = 49.",
       "8 × 8 = **64** ; 9 × 9 = **81** ; 7 × 7 = **49**.", "Confondre 8 × 8 avec 8 + 8.")] + serie(8, 8, "ligne", "points", "de 8"),
     ["Les carrés sont des repères : 7 × 7 = 49, 8 × 8 = 64, 9 × 9 = 81."],
     ["8 × 8 = 64 ; 9 × 9 = 81 ; 7 × 7 = 49."] + s_serie(8, 8)),

    ("Problème", "Compter les balles", 5053, "medium", "7 sacs contiennent chacun 9 balles.",
     ["Combien de balles y a-t-il en tout ?"] + q_serie(7, 9, "sac"),
     [("Les balles", "7 sacs de 9 : 7 × 9. Je pars de 5 × 9.", "Je calcule", "5 × 9 = 45 et 2 × 9 = 18. Puis 45 + 18 = 63.",
       "7 × 9 = 63 : **63 balles**.", "Additionner 7 et 9.")] + serie(7, 9, "sac", "balles", "de 9"),
     ["Chaque sac est un groupe de 9."],
     ["7 × 9 = 63 : 63 balles."] + s_serie(7, 9)),

    ("Problème", "Former des équipes de huit", 5054, "medium", "56 enfants forment des équipes de 8.",
     ["Combien d’équipes peut-on former ?"] + q_serie(7, 8, "équipe"),
     [("Les équipes", "Je cherche combien de groupes de 8 font 56.", "Je compte",
       "Je compte de 8 en 8 : 8, 16, 24, 32, 40, 48, 56. Cela fait 7 bonds.", "7 × 8 = 56 : **7 équipes**.",
       "Répondre 8, le nombre d’enfants par équipe.")] + serie(7, 8, "équipe", "enfants", "de 8"),
     ["Le nombre d’équipes est le nombre de groupes."],
     ["Il y a 7 équipes de 8 enfants."] + s_serie(7, 8)),

    ("Synthèse", "Échanger les facteurs", 5055, "hard", "Lina sait que 7 × 8 = 56. Elle hésite sur 8 × 7.",
     ["Comment l’aider à trouver 8 × 7 ?", "Calcule 7 × 8 en partant de 5 × 8."] + q_serie(8, 7, "ligne")[1:],
     [("Changer l’ordre", "Je regarde les mêmes points autrement : 8 colonnes de 7.", "Je compare",
       "7 lignes de 8, ce sont aussi 8 colonnes de 7.", "8 × 7 = **56**, comme 7 × 8.", "Tout recompter au lieu de changer l’ordre."),
      ("7 × 8", "7 lignes de 8 : je pars de 5 × 8.", "Je calcule", "5 × 8 = 40 et 2 × 8 = 16. Puis 40 + 16 = 56.", "7 × 8 = **56**.",
       "Additionner 7 et 8.")] + serie(8, 7, "ligne", "points", "de 7")[1:],
     ["7 × 8 = 8 × 7 = 56 : les mêmes points, regroupés autrement."],
     ["8 × 7 = 56.", "7 × 8 = 56."] + s_serie(8, 7)[1:]),

    ("Synthèse", "Préparer les boîtes de billes", 6423, "hard", "9 boîtes contiennent chacune 8 billes.",
     ["Combien de billes y a-t-il en tout ?"] + q_serie(9, 8, "boîte"),
     [("Les billes", "9 boîtes, c’est 10 boîtes moins 1 boîte.", "Je calcule", "10 × 8 = 80, puis 80 − 8 = 72.",
       "9 × 8 = 72 : **72 billes**.", "Retirer 1 au lieu de 8 et répondre 79.")] + serie(9, 8, "boîte", "billes", "de 8"),
     ["Fois 9 : fois 10 moins un groupe.", "9 × 8 = 8 × 9 = 72."],
     ["Il y a 72 billes : 9 × 8 = 72."] + s_serie(9, 8)),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
