"""Génère exercices.txt (format album) pour 386 « Grouper et partager » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402

QS = ["Cherche-t-on le nombre de groupes ou le contenu d’une part ?", "Quel produit donne le total, ou le plus grand total qui ne le dépasse pas ?",
      "Combien d’objets restent après ces groupes ?", "Réponds à la question de départ.", "Vérifie que tous les objets sont comptés."]
RET = {"part": ["Partager : je cherche ce qu’il y a dans une part.", "Groupes × taille + reste = total."],
       "groupe": ["Grouper : je cherche le nombre de groupes complets.", "Groupes × taille + reste = total."]}


def ex(typ, titre, ident, diff, phrase, sorte, N, a, b, unite, q1_etape, q2_etape, q4, s4, table):
    P, r = a * b, N - a * b
    q1_res = "On cherche **le contenu d’une part**." if sorte == "part" else "On cherche **le nombre de groupes**."
    etapes = [("Partager ou grouper ?", "Je regarde ce que je connais : le nombre de parts, ou la taille d’un groupe.", "Je lis", q1_etape, q1_res,
               "Confondre le nombre de parts et la taille d’une part."),
              ("Le produit", f"Je cherche dans la table de {table} le plus grand résultat qui ne dépasse pas {N}.", "Je cherche", q2_etape,
               f"Le produit est **{a} × {b} = {P}**.", "Prendre un produit qui dépasse le total."),
              ("Le reste", "Le reste, c’est le total moins le produit.", "Je calcule", f"{N} − {P} = {r}.", f"Il reste **{r} {unite}**.",
               "Oublier le reste." if r else "Croire qu’il reste toujours quelque chose."),
              q4,
              ("Vérifier", "Groupes × taille + reste = total.", "Je vérifie", f"{a} × {b} = {P}, puis {P} + {r} = {N}.",
               f"On retrouve {N} : **tous les objets sont comptés**.", "Oublier d’ajouter le reste.")]
    sol = ["Le contenu d’une part." if sorte == "part" else "Le nombre de groupes.", f"{a} × {b} = {P}.", f"{r} {unite} restent.", s4,
           f"{a} × {b} = {P} et {P} + {r} = {N}."]
    return (typ, titre, ident, diff, phrase, QS, etapes, RET[sorte], sol)


EXOS = [
    ex("Découverte", "Les cartes des quatre enfants", 5101, "easy", "On partage équitablement 36 cartes entre 4 enfants. Combien de cartes chaque enfant reçoit-il ?",
       "part", 36, 9, 4, "carte", "On connaît le nombre de parts : 4 enfants.", "Combien de fois 4 dans 36 ? Dans la table de 4 : 9 × 4 = 36.",
       ("Une part", "Chaque enfant reçoit le nombre trouvé.", "Je réponds", "9 cartes pour chacun des 4 enfants.", "Chaque enfant reçoit **9 cartes**.",
        "Répondre 4, le nombre d’enfants."), "9 cartes par enfant.", 4),
    ex("Découverte", "Les équipes de six", 5102, "easy", "On range 54 enfants dans des équipes de 6. Combien d’équipes peut-on former ?",
       "groupe", 54, 9, 6, "enfant", "On connaît la taille d’un groupe : 6 enfants.", "Dans la table de 6 : 9 × 6 = 54.",
       ("Les équipes", "Le nombre de groupes est la réponse.", "Je réponds", "9 groupes de 6 enfants.", "On forme **9 équipes**.",
        "Répondre 6, la taille d’une équipe."), "9 équipes.", 6),
    ex("Découverte", "Dix parts de perles", 5103, "easy", "On partage équitablement 80 perles en 10 parts. Combien de perles y a-t-il dans chaque part ?",
       "part", 80, 8, 10, "perle", "On connaît le nombre de parts : 10.", "Combien de fois 10 dans 80 ? 80, c’est 8 dizaines : 8 × 10 = 80.",
       ("Une part", "Chaque part reçoit le nombre trouvé.", "Je réponds", "8 perles dans chacune des 10 parts.", "Chaque part contient **8 perles**.",
        "Répondre 10, le nombre de parts."), "8 perles par part.", 10),
    ex("Entraînement", "Les paquets de dix cartes", 5104, "medium", "On range 120 cartes en paquets de 10. Combien de paquets peut-on former ?",
       "groupe", 120, 12, 10, "carte", "On connaît la taille d’un groupe : 10 cartes.", "120, c’est 12 dizaines : 12 × 10 = 120.",
       ("Les paquets", "Le nombre de groupes est la réponse.", "Je réponds", "12 paquets de 10 cartes.", "On forme **12 paquets**.",
        "Répondre 10, la taille d’un paquet."), "12 paquets.", 10),
    ex("Entraînement", "Les pages pour vingt-cinq photos", 5105, "medium", "On range 25 photos dans des pages de 10 places. Toutes les photos doivent être rangées. Combien de pages faut-il ?",
       "groupe", 25, 2, 10, "photos", "On connaît la taille d’un groupe : 10 places par page.", "25, c’est 2 dizaines et 5 unités : 2 × 10 = 20.",
       ("Le nombre de pages", "Toutes les photos doivent être rangées : le reste demande une page de plus.", "Je réponds",
        "2 pages pleines, et 1 page pour les 5 photos qui restent : 2 + 1 = 3.", "Il faut **3 pages**.", "Répondre 2 et oublier les 5 photos."),
       "3 pages.", 10),
    ex("Entraînement", "Les boîtes complètes", 5106, "medium", "On range 41 œufs dans des boîtes de 6. On ne remplit que des boîtes complètes. Combien de boîtes, et combien d’œufs restent à part ?",
       "groupe", 41, 6, 6, "œufs", "On connaît la taille d’un groupe : 6 œufs par boîte.", "Dans la table de 6 : 6 × 6 = 36, et 7 × 6 = 42 dépasse 41.",
       ("Les boîtes", "Seules les boîtes complètes comptent.", "Je réponds", "6 boîtes pleines, et 5 œufs à part.", "**6 boîtes** complètes, et **5 œufs** à part.",
        "Faire 7 boîtes alors qu’il manque un œuf."), "6 boîtes complètes et 5 œufs à part.", 6),
    ex("Problème", "Les cartes de cinq groupes", 5107, "medium", "On partage équitablement 150 cartes entre 5 groupes. Combien de cartes chaque groupe reçoit-il ?",
       "part", 150, 30, 5, "carte", "On connaît le nombre de parts : 5 groupes.", "150, c’est 15 dizaines : 3 dizaines pour chacun des 5 groupes. 30 × 5 = 150.",
       ("Une part", "Chaque groupe reçoit le nombre trouvé.", "Je réponds", "30 cartes pour chacun des 5 groupes.", "Chaque groupe reçoit **30 cartes**.",
        "Répondre 3 au lieu de 3 dizaines."), "30 cartes par groupe.", 5),
    ex("Problème", "Les pages pour cent-quatre-vingt-neuf images", 5108, "medium", "On range 189 images dans des pages de 10 places. Toutes les images doivent être rangées. Combien de pages faut-il ?",
       "groupe", 189, 18, 10, "images", "On connaît la taille d’un groupe : 10 places par page.", "189, c’est 18 dizaines et 9 unités : 18 × 10 = 180.",
       ("Le nombre de pages", "Toutes les images doivent être rangées : le reste demande une page de plus.", "Je réponds",
        "18 pages pleines, et 1 page pour les 9 images qui restent : 18 + 1 = 19.", "Il faut **19 pages**.", "Répondre 18 et oublier les 9 images."),
       "19 pages.", 10),
    ex("Synthèse", "Vérifier les treize boîtes", 5109, "hard", "Pour vendre 75 œufs en boîtes complètes de 6, Noé propose 13 boîtes. Vérifie sa proposition.",
       "groupe", 75, 12, 6, "œufs", "On connaît la taille d’un groupe : 6 œufs par boîte.", "Dans la table de 6 : 12 × 6 = 72, et 13 × 6 = 78 dépasse 75.",
       ("La proposition de Noé", "13 boîtes demanderaient 13 × 6 = 78 œufs.", "Je compare", "78 est plus grand que 75 : la 13e boîte ne serait pas pleine.",
        "On remplit **12 boîtes**, pas 13.", "Croire Noé sans calculer 13 × 6."), "12 boîtes complètes (et 3 œufs à part).", 6),
    ex("Synthèse", "Quatre sachets de billes", 6429, "hard", "On partage équitablement 27 billes dans 4 sachets, le plus possible dans chaque sachet. Les billes en trop restent à part.",
       "part", 27, 6, 4, "billes", "On connaît le nombre de parts : 4 sachets.", "Dans la table de 4 : 6 × 4 = 24, et 7 × 4 = 28 dépasse 27.",
       ("Une part", "Chaque sachet reçoit le nombre trouvé.", "Je réponds", "6 billes dans chacun des 4 sachets, et 3 billes à part.",
        "Chaque sachet contient **6 billes**.", "Mettre 7 billes par sachet alors qu’il en manque une."), "6 billes par sachet (et 3 à part).", 4),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
