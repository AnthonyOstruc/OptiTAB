"""Génère exercices.txt (format album) pour 389 « Réunir et enlever des fractions » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402


def f(k, n):
    return f"\\frac{{{k}}}{{{n}}}"


def F(k, n):
    return f"${f(k, n)}$"


def E(a, op, b, r, n):
    return f"${f(a, n)}{op}{f(b, n)}={f(r, n)}$"


def U(r, c, n):
    return f"${f(r, n)}+{f(c, n)}=1$"


def pl(x):
    return "s" if x > 1 else ""


RET = ["Même dénominateur : j’opère sur les numérateurs, le dénominateur reste le même.", "La fraction et son complément font 1."]


def std(typ, titre, ident, diff, phrase, n, a, b, op, q3_txt="Écris le calcul et la fraction obtenue.", e3=None, s3=None, q2_txt=None):
    r = a + b if op == "+" else a - b
    c = n - r
    qs = ["Quel est le dénominateur commun et que signifie-t-il ?", q2_txt or "Combien de parts obtient-on après l’opération ?", q3_txt,
          "Combien de parts manque-t-il pour compléter le tout ?", "Vérifie que la fraction obtenue et son complément reconstituent le tout."]
    etapes = [("Le dénominateur", "Le dénominateur dit en combien de parts égales on partage le tout.", "Je lis", f"Les fractions ont {n} en bas.",
               f"Le dénominateur est **{n}** : le tout est partagé en {n} parts égales.", "Ajouter ou soustraire aussi les dénominateurs."),
              ("Les parts", "Je compte les parts réunies." if op == "+" else "J’enlève les parts barrées.", "Je compte",
               f"{a} + {b} = {r}." if op == "+" else f"{a} − {b} = {r}.", f"**{r} part{pl(r)}**.",
               "Compter deux fois une même part." if op == "+" else "Ajouter au lieu d’enlever."),
              e3 or ("Le calcul", f"J’opère sur les numérateurs ; le dénominateur reste {n}.", "J’écris",
                     f"{a} {'+' if op == '+' else '−'} {b} = {r} parts de {n}.", f"{E(a, op if op == '+' else '-', b, r, n)} : **{F(r, n)}**.",
                     f"Écrire {F(r, 2 * n) if op == '+' else F(r, 0)} en opérant aussi sur les dénominateurs." if op == "+" else "Soustraire aussi les dénominateurs."),
              ("Le complément", "Je compte les parts qui ne sont pas prises.", "Je compte", f"{n} − {r} = {c}.",
               f"{F(c, n)} : **{c} part{pl(c)}**." if c else f"{F(0, n)} : **aucune part**.", f"Répondre {r}."),
              ("Vérifier", "La fraction et son complément font 1.", "Je vérifie", f"{r} + {c} = {n} : toutes les parts.",
               f"{U(r, c, n)} : **juste**.", "Oublier que toutes les parts font 1.")]
    sol = [f"Le dénominateur est {n} : le tout est partagé en {n} parts égales.", f"{r} part{pl(r)}.",
           s3 or f"{E(a, op if op == '+' else '-', b, r, n)}.", f"{F(c, n)} : {c} part{pl(c)}." if c else f"{F(0, n)} : aucune part.", f"{U(r, c, n)}."]
    return (typ, titre, ident, diff, phrase, qs, etapes, RET, sol)


EXOS = [
    std("Découverte", "Réunir des sixièmes", 5128, "easy", "On réunit un sixième et trois sixièmes du même tout, sans compter deux fois une part.", 6, 1, 3, "+"),
    std("Découverte", "Des huitièmes et des dixièmes", 5129, "easy",
        f"Calcule {F(2, 8)} + {F(3, 8)}, puis {F(4, 10)} + {F(2, 10)}. Les questions 1, 2, 4 et 5 portent sur le premier calcul.", 8, 2, 3, "+",
        q3_txt="Calcule les deux sommes.",
        e3=("Les deux sommes", "J’ajoute les numérateurs ; le dénominateur ne change pas.", "Je calcule", "2 + 3 = 5 huitièmes ; 4 + 2 = 6 dixièmes.",
            f"{E(2, '+', 3, 5, 8)} ; {E(4, '+', 2, 6, 10)}.", f"Écrire {F(5, 16)} en ajoutant les dénominateurs."),
        s3=f"{F(5, 8)} ; {F(6, 10)}."),
    std("Découverte", "Enlever des parts", 5130, "easy",
        f"Calcule {F(5, 6)} − {F(2, 6)}, puis {F(3, 5)} − {F(1, 5)}. Les questions 1, 2, 4 et 5 portent sur le premier calcul.", 6, 5, 2, "-",
        q3_txt="Calcule les deux différences.",
        e3=("Les deux différences", "J’enlève des numérateurs ; le dénominateur ne change pas.", "Je calcule", "5 − 2 = 3 sixièmes ; 3 − 1 = 2 cinquièmes.",
            f"{E(5, '-', 2, 3, 6)} ; {E(3, '-', 1, 2, 5)}.", "Soustraire aussi les dénominateurs."),
        s3=f"{E(5, '-', 2, 3, 6)} ; {E(3, '-', 1, 2, 5)}."),
    ("Entraînement", "Compléter jusqu’au tout", 5131, "medium", f"On cherche les fractions manquantes : {F(2, 5)} + … = 1 et {F(3, 8)} + … = 1.",
     ["Combien de cinquièmes forment le tout ?", "Quel complément faut-il ajouter à deux cinquièmes ?", "Quel complément faut-il ajouter à trois huitièmes ?",
      "Vérifie la première somme.", "Vérifie la deuxième somme."],
     [("Le tout", "Le tout, c’est toutes les parts.", "Je compte", "Le tout est partagé en 5 parts égales.", "**5 cinquièmes** font le tout.", "Répondre 1."),
      ("Premier complément", "Je compte les parts qui manquent.", "Je calcule", "5 − 2 = 3.", f"Il faut ajouter **{F(3, 5)}**.", f"Répondre {F(2, 5)}."),
      ("Deuxième complément", "Je compte les parts qui manquent.", "Je calcule", "8 − 3 = 5.", f"Il faut ajouter **{F(5, 8)}**.", f"Répondre {F(3, 8)}."),
      ("Vérifier", "La fraction et son complément font 1.", "Je vérifie", "2 + 3 = 5 : toutes les parts.", f"{U(2, 3, 5)} : **juste**.",
       "Oublier que 5 cinquièmes font 1."),
      ("Vérifier", "La fraction et son complément font 1.", "Je vérifie", "3 + 5 = 8 : toutes les parts.", f"{U(3, 5, 8)} : **juste**.",
       "Oublier que 8 huitièmes font 1.")],
     ["Le complément, c’est ce qui manque pour faire le tout.", "La fraction et son complément font 1."],
     ["5 cinquièmes.", f"{F(3, 5)}.", f"{F(5, 8)}.", f"{U(2, 3, 5)}.", f"{U(3, 5, 8)}."]),
    std("Entraînement", "Les quatre quarts du tout", 5132, "medium",
        f"On réunit {F(3, 4)} et {F(1, 4)} d’un même tout. Les parts réunies sont différentes : aucune n’est comptée deux fois.", 4, 3, 1, "+"),
    std("Entraînement", "Deux couleurs sur dix parts", 5133, "medium",
        "Une bande contient 10 parts égales. 4 sont bleues et 3 autres sont vertes. Quelle fraction est coloriée ?", 10, 4, 3, "+"),
    std("Problème", "Le reste en rouge", 5134, "medium", f"Lina colorie {F(3, 10)} d’une figure en bleu et le reste en rouge. Quelle fraction est rouge ?",
        10, 10, 3, "-", q2_txt="Combien de parts sont rouges ?", q3_txt="Quelle fraction est rouge ? Écris le calcul.",
        e3=("La partie rouge", "Le tout moins la partie bleue.", "Je calcule", "10 − 3 = 7 parts rouges.", f"{E(10, '-', 3, 7, 10)} : **{F(7, 10)}** est rouge.",
            f"Répondre {F(3, 10)}, la partie bleue."),
        s3=f"{E(10, '-', 3, 7, 10)}."),
    std("Problème", "Les parts restent des quarts", 5135, "medium", "Noé affirme : « Un quart plus deux quarts font trois huitièmes. » Explique et corrige.",
        4, 1, 2, "+", q3_txt="Corrige le calcul de Noé et explique son erreur.",
        e3=("Corriger Noé", "Réunir des quarts donne encore des quarts.", "Je corrige", "1 quart + 2 quarts = 3 quarts. Noé a ajouté les dénominateurs.",
            f"{E(1, '+', 2, 3, 4)} : **trois quarts**, pas trois huitièmes.", "Ajouter les dénominateurs comme Noé."),
        s3=f"{E(1, '+', 2, 3, 4)}."),
    ("Synthèse", "Fabriquer quatre sixièmes", 5136, "hard", "Avec des morceaux d’un même tout partagé en 6 parts égales, on veut obtenir quatre sixièmes par addition.",
     ["Propose une somme avec un sixième comme premier terme.", "Propose une somme de deux fractions égales.", "Pourquoi garde-t-on le dénominateur 6 ?",
      "Quel complément manque-t-il pour retrouver le tout ?", "Vérifie le complément."],
     [("Avec un sixième", "Je cherche ce qui manque à 1 sixième pour faire 4 sixièmes.", "Je calcule", "4 − 1 = 3 sixièmes.", f"{E(1, '+', 3, 4, 6)}.",
       f"Écrire {F(4, 12)}."),
      ("Deux fractions égales", "4, c’est 2 + 2.", "Je partage", "2 sixièmes et encore 2 sixièmes.", f"{E(2, '+', 2, 4, 6)}.", "Choisir deux fractions différentes."),
      ("Le dénominateur", "Les parts ne changent pas de taille.", "J’explique", "On réunit des sixièmes : on obtient des sixièmes.",
       "Les parts **restent des sixièmes**.", "Croire que le dénominateur s’ajoute."),
      ("Le complément", "Je compte les parts qui manquent.", "Je calcule", "6 − 4 = 2.", f"Il manque **{F(2, 6)}**.", f"Répondre {F(4, 6)}."),
      ("Vérifier", "La fraction et son complément font 1.", "Je vérifie", "4 + 2 = 6 : toutes les parts.", f"{U(4, 2, 6)} : **juste**.",
       "Oublier que 6 sixièmes font 1.")],
     RET, [f"{E(1, '+', 3, 4, 6)}.", f"{E(2, '+', 2, 4, 6)}.", "Les parts restent des sixièmes.", f"{F(2, 6)}.", f"{U(4, 2, 6)}."]),
    std("Synthèse", "Le ruban de Maël", 6432, "hard",
        "Maël a marqué sept huitièmes d’un ruban. Il efface deux huitièmes parmi les parts marquées. Le ruban garde le même partage en 8 parts égales.",
        8, 7, 2, "-", q2_txt="Combien de parts restent marquées après le retrait ?", q3_txt="Écris le calcul et la fraction encore marquée."),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
