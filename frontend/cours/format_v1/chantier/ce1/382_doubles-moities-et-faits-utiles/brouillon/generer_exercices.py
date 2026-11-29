"""Génère exercices.txt (format album) pour 382 « Doubles, moitiés et faits utiles » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402

NB = " "


def nb(n):
    return f"1{NB}000" if n == 1000 else str(n)


def moitie(typ, titre, ident, diff, phrase, n, aya, q1, e1, s1):
    h = n // 2
    q = [q1, "Vérifie cette moitié en calculant son double.", f"Trouve la moitié de {n + 2}.", f"Trouve la moitié de {n - 2}.",
         f"Aya propose {aya} pour la moitié de {n}. Vérifie et corrige."]
    e = [e1,
         ("Vérifier", "Le double de la moitié redonne le nombre de départ.", "Je double", f"{h} + {h} = {n}.",
          f"2 × {h} = **{n}** : la moitié est juste.", "Vérifier en ajoutant 2 au lieu de doubler."),
         ("2 de plus", "2 de plus au total : 1 de plus dans chaque part.", "Je calcule", f"{h} + 1 = {h + 1}, et {h + 1} + {h + 1} = {n + 2}.",
          f"La moitié de {n + 2} est **{h + 1}**.", f"Ajouter 2 à la moitié et répondre {h + 2}."),
         ("2 de moins", "2 de moins au total : 1 de moins dans chaque part.", "Je calcule", f"{h} − 1 = {h - 1}, et {h - 1} + {h - 1} = {n - 2}.",
          f"La moitié de {n - 2} est **{h - 1}**.", f"Retirer 2 à la moitié et répondre {h - 2}."),
         ("La proposition d’Aya", "Je double la proposition d’Aya.", "Je vérifie", f"{aya} + {aya} = {2 * aya}, ce n’est pas {n}.",
          f"Aya se trompe : la moitié de {n} est **{h}**.", "Croire un résultat sans le vérifier.")]
    s = [s1, f"2 × {h} = {n}.", f"La moitié de {n + 2} est {h + 1}.", f"La moitié de {n - 2} est {h - 1}.", f"La moitié correcte de {n} est {h}."]
    return (typ, titre, ident, diff, phrase, q, e, ["La moitié : une des deux parts égales.", "Je vérifie une moitié avec son double."], s)


def double(typ, titre, ident, diff, phrase, b, noe, q1, e1, s1):
    d, b2 = 2 * b, b + 10
    q = [q1, f"Retrouve la moitié de {d}.", f"On ajoute 10 au nombre de départ : calcule le double de {b2}.",
         f"Vérifie : quelle est la moitié de {2 * b2} ?", f"Noé propose {noe} pour le double de {b}. Vérifie et corrige."]
    e = [e1,
         ("Revenir au départ", "La moitié du double redonne le nombre de départ.", "Je partage", f"{b} + {b} = {d}.",
          f"La moitié de {d} est **{b}**.", "Prendre la moitié d’un seul chiffre."),
         ("10 de plus", "10 de plus au départ : 20 de plus au double.", "Je double", f"{b2} + {b2} = {2 * b2}.",
          f"2 × {b2} = **{2 * b2}**.", f"Ajouter seulement 10 au double : {d} + 10 = {d + 10}."),
         ("Vérifier", "Je partage en deux parts égales.", "Je vérifie", f"{b2} + {b2} = {2 * b2}.",
          f"La moitié de {2 * b2} est **{b2}**.", "Oublier de vérifier avec le double."),
         ("La proposition de Noé", "Un double est toujours pair.", "Je vérifie", f"{noe} est impair. Le bon calcul : {b} + {b} = {d}.",
          f"Noé se trompe : le double de {b} est **{d}**.", "Ajouter 1 de trop en calculant.")]
    s = [s1, f"La moitié de {d} est {b}.", f"2 × {b2} = {2 * b2}.", f"La moitié de {2 * b2} est {b2}.", f"Le double de {b} est {d}."]
    return (typ, titre, ident, diff, phrase, q, e, ["Le double : deux parts égales ensemble.", "Un double est toujours pair."], s)


EXOS = [
    double("Découverte", "Doubler des petits nombres", 5066, "easy", "Calcule les doubles.", 12, 25,
           "Donne les doubles de 12, 15, 25 et 45.",
           ("Quatre doubles", "Le double, c’est le nombre ajouté à lui-même.", "J’ajoute", "12 + 12 = 24 ; 15 + 15 = 30 ; 25 + 25 = 50 ; 45 + 45 = 90.",
            "**24 ; 30 ; 50 ; 90**.", "Ajouter 2 au lieu de doubler : 12 + 2 = 14."),
           "2 × 12 = 24 ; 2 × 15 = 30 ; 2 × 25 = 50 ; 2 × 45 = 90."),
    moitie("Découverte", "Partager cinq-cent-soixante", 5065, "easy", "Partage 560 en deux parts égales.", 560, 281,
           "Trouve la moitié de 560 en coupant 560 en morceaux.",
           ("En morceaux", "560 = 500 + 60 : je partage chaque morceau.", "Je partage", "Moitié de 500 : 250. Moitié de 60 : 30. Puis 250 + 30 = 280.",
            "La moitié de 560 est **280**.", "Prendre la moitié de chaque chiffre et répondre 230."),
           "La moitié de 560 est 280."),
    moitie("Découverte", "Partager en deux parts égales", 5067, "easy", "Partage chaque nombre en deux parts égales.", 26, 14,
           "Donne les moitiés de 26, 50, 70 et 90.",
           ("Quatre moitiés", "Je cherche le nombre qui, ajouté à lui-même, redonne le nombre de départ.", "Je cherche",
            "13 + 13 = 26 ; 25 + 25 = 50 ; 35 + 35 = 70 ; 45 + 45 = 90.", "**13 ; 25 ; 35 ; 45**.", "Pour 70, répondre 30 au lieu de 35."),
           "La moitié de 26 est 13 ; de 50, 25 ; de 70, 35 ; de 90, 45."),
    double("Entraînement", "Doubler des centaines", 5068, "medium", "Calcule les doubles.", 150, 301,
           f"Donne les doubles de 150, 250, 300 et 500.",
           ("Quatre doubles", "Je double les centaines, puis les dizaines.", "J’ajoute",
            f"150 + 150 = 300 ; 250 + 250 = 500 ; 300 + 300 = 600 ; 500 + 500 = {nb(1000)}.", f"**300 ; 500 ; 600 ; {nb(1000)}**.",
            "Doubler seulement les centaines et écrire 250 pour le double de 150."),
           f"2 × 150 = 300 ; 2 × 250 = 500 ; 2 × 300 = 600 ; 2 × 500 = {nb(1000)}."),
    moitie("Entraînement", "Prendre la moitié de centaines", 5069, "medium", "Partage chaque nombre en deux parts égales.", 300, 151,
           f"Donne les moitiés de 300, 500, 600 et {nb(1000)}.",
           ("Quatre moitiés", "Je pense en centaines : 300, c’est 3 centaines.", "Je cherche",
            f"150 + 150 = 300 ; 250 + 250 = 500 ; 300 + 300 = 600 ; 500 + 500 = {nb(1000)}.", "**150 ; 250 ; 300 ; 500**.",
            "Pour 500, répondre 200 en oubliant la centaine restante."),
           f"La moitié de 300 est 150 ; de 500, 250 ; de 600, 300 ; de {nb(1000)}, 500."),
    ("Entraînement", "Compter de vingt-cinq en vingt-cinq", 5070, "medium", "On avance de 25 en 25.",
     ["Calcule 2 × 25, 3 × 25 et 4 × 25.", "Change l’ordre et calcule 25 × 2.", "Ajoute un groupe de 25 à 2 × 25 : calcule 3 × 25.",
      "Complète : … × 25 = 50.", "Enlève un groupe à 2 × 25 : calcule 1 × 25."],
     [("De 25 en 25", "J’avance de 25 en 25.", "J’avance", "25, 50, 75, 100.", "2 × 25 = **50** ; 3 × 25 = **75** ; 4 × 25 = **100**.",
       "Compter de 20 en 20."),
      ("Changer l’ordre", "Changer l’ordre ne change pas le résultat.", "J’ajoute", "25 + 25 = 50.", "25 × 2 = **50**.",
       "Croire que 25 × 2 est plus grand que 2 × 25."),
      ("Un groupe de plus", "Un groupe de 25 de plus.", "J’ajoute", "50 + 25 = 75.", "3 × 25 = **75**.", "Ajouter 1 au lieu de 25."),
      ("Le nombre de groupes", "Je compte les bonds de 25 jusqu’à 50.", "Je compte", "25, 50 : 2 bonds.", "**2** × 25 = 50.", "Répondre 25."),
      ("Un groupe de moins", "Un groupe de moins, c’est 25 de moins.", "Je retire", "50 − 25 = 25.", "1 × 25 = **25**.", "Répondre 0.")],
     ["4 × 25 = 100 : quatre fois 25 font 100.", "Le double de 25 est 50."],
     ["2 × 25 = 50 ; 3 × 25 = 75 ; 4 × 25 = 100.", "25 × 2 = 50.", "3 × 25 = 75.", "Le nombre manquant est 2.", "1 × 25 = 25."]),
    double("Problème", "Réunir deux classes", 5071, "medium", "Deux classes ont chacune 135 cartes.", 135, 271,
           "Combien de cartes ont-elles ensemble ?",
           ("Les cartes", "Deux fois 135 : c’est le double de 135.", "J’ajoute", "135 + 135 = 270.", "**270 cartes**.", "Ajouter 2 : 135 + 2 = 137."),
           "135 + 135 = 270 : 270 cartes."),
    moitie("Problème", "Partager les perles", 5072, "medium", "On partage 486 perles en deux parts égales.", 486, 244,
           "Combien de perles y a-t-il dans chaque part ?",
           ("Les perles", "486 = 400 + 80 + 6 : je partage chaque morceau.", "Je partage", "Moitiés : 200, 40 et 3. Puis 200 + 40 + 3 = 243.",
            "**243 perles** dans chaque part.", "Oublier le morceau 6."),
           "La moitié de 486 est 243 : 243 perles dans chaque part."),
    moitie("Synthèse", "Choisir des morceaux faciles à partager", 5073, "hard", "Trouve la moitié de 738.", 738, 370,
           "Trouve la moitié de 738 en séparant 600, 120 et 18.",
           ("Trois morceaux", "738 = 600 + 120 + 18 : des morceaux faciles à partager.", "Je partage", "Moitiés : 300, 60 et 9. Puis 300 + 60 + 9 = 369.",
            "La moitié de 738 est **369**.", "Oublier un des trois morceaux."),
           "La moitié de 738 est 369."),
    moitie("Synthèse", "Répartir les graines", 6425, "hard", "On partage 470 graines entre deux jardiniers, en parts égales.", 470, 236,
           "Combien de graines chaque jardinier reçoit-il ?",
           ("Les graines", "470 = 400 + 70 : je partage chaque morceau.", "Je partage", "Moitié de 400 : 200. Moitié de 70 : 35. Puis 200 + 35 = 235.",
            "Chaque jardinier reçoit **235 graines**.", "Répondre 30 pour la moitié de 70."),
           "La moitié de 470 est 235 : chaque jardinier reçoit 235 graines."),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
