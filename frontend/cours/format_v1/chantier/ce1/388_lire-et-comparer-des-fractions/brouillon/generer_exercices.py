"""Génère exercices.txt (format album) pour 388 « Lire et comparer des fractions » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402


def F(k, n):
    return f"$\\frac{{{k}}}{{{n}}}$"


def C(k1, n1, s, k2, n2):
    return f"$\\frac{{{k1}}}{{{n1}}}{s}\\frac{{{k2}}}{{{n2}}}$"


REGLE = ("Corriger la phrase", "Je compare un cinquième et un dixième sur deux bandes identiques.", "Je compare",
         "Le dixième est plus petit : la bande est coupée en plus de parts.", f"**Faux** : pour un même tout, {C(1, 10, '<', 1, 5)}.",
         "Croire qu’un plus grand nombre en bas donne une plus grande part.")
S_REGLE = f"Pour un même tout et deux fractions de numérateur 1, le plus grand dénominateur donne la plus petite fraction : {C(1, 10, '<', 1, 5)}."
Q_COMP = ["Quel est le tout utilisé pour comparer ?", "Pour la première comparaison, les parts ont-elles la même taille ?",
          "Dans la première comparaison, quelle est la plus petite fraction ?",
          "Un camarade dit : « Un plus grand dénominateur donne toujours une plus grande fraction. » Corrige cette phrase."]


def lecture(typ, titre, ident, diff, phrase, n, k, q1, e1, nom):
    etapes = [e1,
              ("Le numérateur", "Le numérateur est le nombre du haut.", "Je lis", f"Le nombre du haut est {k}.",
               f"Numérateur : **{k}**, le nombre de parts choisies.", "Confondre numérateur et dénominateur."),
              ("Le dénominateur", "Le dénominateur est le nombre du bas.", "Je lis", f"Le nombre du bas est {n}.",
               f"Dénominateur : **{n}**, le nombre de parts égales du tout.", "Croire qu’il compte les parts coloriées."),
              ("Plus petit que le tout ?", "Je compare avec la bande entière.", "Je compare", f"{k} parts sur {n} : il manque des parts.",
               f"**Oui** : $\\frac{{{k}}}{{{n}}}<1$.", "Croire que toute fraction vaut le tout."),
              ("Les parts qui restent", "J’enlève les parts choisies aux parts du tout.", "Je calcule", f"{n} − {k} = {n - k}.",
               f"Il reste **{n - k} part{'s' if n - k > 1 else ''}**.", f"Répondre {k}.")]
    qs = [q1, "Quel est le numérateur et que compte-t-il ?", "Quel est le dénominateur et que décrit-il ?",
          "La partie choisie est-elle plus petite que le tout ?", "Combien de parts de cette taille restent pour recouvrir le tout ?"]
    sol = [f"{F(k, n)}.", f"Numérateur : {k}, nombre de parts choisies.", f"Dénominateur : {n}, nombre de parts égales du tout.",
           f"Oui : $\\frac{{{k}}}{{{n}}}<1$.", f"{n - k} part{'s' if n - k > 1 else ''}."]
    return (typ, titre, ident, diff, phrase, qs, etapes, ["Numérateur : parts choisies. Dénominateur : parts égales du tout.",
                                                         "Si le numérateur est plus petit que le dénominateur, la fraction est plus petite que 1."], sol)


def comparaison(typ, titre, ident, diff, phrase, q1, e1, s1, meme, n1, n2, e4, petite_k, petite_n):
    etapes = [e1,
              ("Le tout", "Pour comparer des fractions, il faut le même tout.", "Je vérifie", "Les bandes ont la même longueur.",
               "**Le même tout**, ou deux touts identiques.", "Comparer des parts de touts différents."),
              ("La taille des parts", "Je regarde les dénominateurs.", "Je regarde",
               f"Les deux fractions ont le dénominateur {n1}." if meme else f"Les dénominateurs {n1} et {n2} sont différents.",
               "**Oui** : même dénominateur." if meme else "**Non** : les dénominateurs sont différents.", "Comparer seulement les numérateurs."),
              ("La plus petite", "Même taille de parts : moins de parts, c’est plus petit." if meme else "Une seule part : plus il y a de parts, plus elle est petite.",
               "Je compare", e4, f"La plus petite : **{F(petite_k, petite_n)}**.", "Choisir la fraction au plus grand nombre en bas sans réfléchir."),
              REGLE]
    sol = [s1, "Le même tout, ou deux touts identiques.", "Oui : même dénominateur." if meme else "Non : les dénominateurs sont différents.",
           f"{F(petite_k, petite_n)}.", S_REGLE]
    return (typ, titre, ident, diff, phrase, [q1] + Q_COMP, etapes, ["On compare des fractions d’un même tout.",
                                                                     "Même dénominateur : je compare les numérateurs."], sol)


EXOS = [
    lecture("Découverte", "Trois parts parmi huit", 5119, "easy", "Une bande est partagée en 8 parts égales ; 3 sont coloriées.", 8, 3,
            "Quelle fraction est coloriée ?",
            ("La fraction", "Je compte les parts égales, puis les parts coloriées.", "Je compte", "8 parts égales, 3 coloriées.",
             f"{F(3, 8)} : **trois huitièmes**.", f"Écrire {F(8, 3)}."), "trois huitièmes"),
    lecture("Découverte", "Construire trois quarts", 5120, "easy", "La bande est partagée en 4 parts égales.", 4, 3,
            "Colorie trois quarts de la bande.",
            ("Colorier", "Je colorie 3 parts sur les 4 parts égales.", "Je colorie", "Je colorie 3 parts.", f"{F(3, 4)} : **trois quarts**.",
             "Colorier les 4 parts."), "trois quarts"),
    comparaison("Découverte", "Comparer des parts de même taille", 5121, "easy", f"Compare {F(2, 6)} et {F(5, 6)}, puis {F(4, 8)} et {F(3, 8)}.",
                "Compare les fractions indiquées.",
                ("Comparer", "Même dénominateur : je compare les numérateurs.", "Je compare", "2 parts, c’est moins que 5 parts ; 4 parts, c’est plus que 3 parts.",
                 f"{C(2, 6, '<', 5, 6)} ; {C(4, 8, '>', 3, 8)}.", "Inverser le signe."),
                f"{C(2, 6, '<', 5, 6)} ; {C(4, 8, '>', 3, 8)}.", True, 6, 6, "2 parts de même taille, c’est moins que 5.", 2, 6),
    comparaison("Entraînement", "Un tiers et un sixième", 5122, "medium", f"Deux bandes identiques montrent {F(1, 3)} et {F(1, 6)}.",
                f"Compare {F(1, 3)} et {F(1, 6)}.",
                ("Comparer", "Même tout, une seule part : je compare la taille des parts.", "Je compare",
                 "Une part sur 3 est plus grande qu’une part sur 6.", f"{C(1, 3, '>', 1, 6)}.", "Croire que 6, plus grand, donne une plus grande part."),
                f"{C(1, 3, '>', 1, 6)}.", False, 3, 6, "Un sixième : la bande est coupée en plus de parts.", 1, 6),
    comparaison("Entraînement", "Une part, deux partages", 5123, "medium", f"Les touts sont identiques. Compare {F(1, 5)} et {F(1, 10)}, puis {F(1, 8)} et {F(1, 4)}.",
                "Compare les fractions indiquées.",
                ("Comparer", "Même tout, une seule part : je compare la taille des parts.", "Je compare",
                 "Un cinquième est plus grand qu’un dixième ; un huitième est plus petit qu’un quart.",
                 f"{C(1, 5, '>', 1, 10)} ; {C(1, 8, '<', 1, 4)}.", "Croire que 10, plus grand, donne une plus grande part."),
                f"{C(1, 5, '>', 1, 10)} ; {C(1, 8, '<', 1, 4)}.", False, 5, 10, "Un dixième : la bande est coupée en 10 parts.", 1, 10),
    ("Entraînement", "Le tout entier", 5124, "medium", "On hésite entre cinq cinquièmes et quatre cinquièmes pour représenter un tout entier.",
     ["Quelle fraction correspond au tout entier ?", "Que représente le 5 du bas ?", "Que représente le 5 du haut ?",
      "Pourquoi quatre cinquièmes ne représentent-ils pas le tout ?", "Écris une fraction qui représente un tout partagé en 8 parts égales."],
     [("Le tout entier", "Le tout, c’est toutes les parts.", "Je compte", "5 parts égales, et les 5 sont choisies.", f"{F(5, 5)} = **1** : le tout.",
       f"Choisir {F(4, 5)}."),
      ("Le 5 du bas", "Le nombre du bas : les parts égales du tout.", "Je lis", "La bande est partagée en 5.", "**5 parts égales**.",
       "Croire qu’il compte les parts choisies."),
      ("Le 5 du haut", "Le nombre du haut : les parts choisies.", "Je lis", "Les 5 parts sont choisies.", "**5 parts choisies**.",
       "Croire qu’il compte les parts du tout."),
      ("Quatre cinquièmes", "Je compare avec le tout.", "Je compte", "5 − 4 = 1 : il manque une part.", f"$\\frac{{4}}{{5}}<1$ : **il manque une part**.",
       "Croire que 4 cinquièmes font le tout."),
      ("Huit huitièmes", "Toutes les parts d’un partage en 8.", "J’écris", "8 parts égales, les 8 choisies.", f"{F(8, 8)} = **1**.", f"Écrire {F(1, 8)}.")],
     ["Toutes les parts : la fraction vaut 1.", f"{F(5, 5)} = 1 ; {F(8, 8)} = 1."],
     [f"{F(5, 5)} = 1.", "5 parts égales.", "5 parts choisies.", "$\\frac{4}{5}<1$ : il manque une part.", f"{F(8, 8)} = 1."]),
    comparaison("Problème", "Les coloriages de Lina et Noé", 5125, "medium", "Lina colorie sept dixièmes d’une bande. Noé colorie quatre dixièmes d’une bande identique.",
                "Qui a colorié la plus grande partie ? Écris la comparaison.",
                ("Comparer", "Même dénominateur : je compare les numérateurs.", "Je compare", "7 dixièmes, c’est plus que 4 dixièmes.",
                 f"**Lina** : {C(7, 10, '>', 4, 10)}.", "Croire qu’ils ont colorié pareil."),
                f"Lina : {C(7, 10, '>', 4, 10)}.", True, 10, 10, "4 parts de même taille, c’est moins que 7.", 4, 10),
    ("Problème", "Des touts de tailles différentes", 5126, "medium", "Une petite bande et une grande bande sont chacune partagées en 2 parts égales.",
     ["Leurs moitiés ont-elles forcément la même taille ?", "Quelle fraction de sa bande représente chaque moitié ?",
      "Peut-on comparer leurs quantités avec les seuls nombres un demi et un demi ?", "Comment modifier la situation pour comparer seulement les fractions ?",
      "Avec deux bandes identiques, leurs moitiés sont-elles égales ?"],
     [("Même taille ?", "Je compare les deux touts.", "Je compare", "La grande bande est plus longue que la petite.",
       "**Non** : les touts sont de tailles différentes.", "Croire que deux moitiés sont toujours pareilles."),
      ("La fraction", "1 part sur 2 parts égales.", "J’écris", "Chaque bande est coupée en 2.", f"{F(1, 2)} **de sa propre bande**.", f"Écrire {F(2, 1)}."),
      ("Comparer ?", "Une fraction dépend du tout.", "Je réfléchis", "Une moitié de grande bande est plus grande qu’une moitié de petite bande.",
       "**Non** : il faut aussi connaître les touts.", "Comparer seulement les nombres."),
      ("Modifier", "Pour comparer des fractions, il faut le même tout.", "Je choisis", "Je prends deux bandes de même longueur.",
       "Prendre **deux bandes identiques**.", "Garder des bandes de longueurs différentes."),
      ("Bandes identiques", "Même tout, même fraction.", "Je compare", "Les deux moitiés ont la même taille.", f"**Oui** : {C(1, 2, '=', 1, 2)}.",
       "Croire qu’une moitié peut être plus grande que l’autre.")],
     ["Une fraction se compare seulement pour un même tout.", "La moitié d’une grande bande est plus grande que la moitié d’une petite."],
     ["Non : les touts sont de tailles différentes.", f"{F(1, 2)} de sa propre bande.", "Non : il faut aussi connaître les touts.",
      "Prendre deux bandes identiques.", f"Oui : {C(1, 2, '=', 1, 2)}."]),
    ("Synthèse", "Deux quarts et une moitié", 5127, "hard", "Deux bandes identiques montrent deux quarts et une moitié.",
     ["Deux quarts recouvrent-ils une moitié ?", "Combien de quarts composent un tout ?", "Combien de moitiés composent un tout ?",
      "Une seule part d’un quart est-elle plus petite qu’une moitié ?", "Que doit-on vérifier avant de superposer les parts ?"],
     [("Superposer", "Je place les deux bandes l’une sous l’autre.", "Je compare", "Les 2 quarts s’arrêtent au milieu, comme la moitié.",
       f"**Oui** : {C(2, 4, '=', 1, 2)}.", "Croire que 2 quarts dépassent une moitié."),
      ("Les quarts", "Je compte les parts égales d’un partage en 4.", "Je compte", "4 parts égales refont le tout.", "**4 quarts**.", "Répondre 2."),
      ("Les moitiés", "Je compte les parts égales d’un partage en 2.", "Je compte", "2 parts égales refont le tout.", "**2 moitiés**.", "Répondre 4."),
      ("Un quart et une moitié", "Même tout : plus de parts, parts plus petites.", "Je compare", "Un quart est la moitié d’une moitié.",
       f"**Oui** : {C(1, 4, '<', 1, 2)}.", "Croire qu’un quart est plus grand parce que 4 est plus grand que 2."),
      ("Vérifier", "Pour comparer, il faut le même tout.", "Je vérifie", "Les deux bandes entières doivent avoir la même longueur.",
       "Les **bandes entières doivent être identiques**.", "Superposer des parts de bandes différentes.")],
     [f"{C(2, 4, '=', 1, 2)} : deux quarts font une moitié.", "On compare seulement pour un même tout."],
     [f"Oui : {C(2, 4, '=', 1, 2)}.", "4 quarts.", "2 moitiés.", f"{C(1, 4, '<', 1, 2)}.", "Les bandes entières doivent être identiques."]),
    ("Synthèse", "Choisir la bonne comparaison", 6431, "hard",
     f"Quatre bandes entières sont identiques. Les deux premières montrent {F(2, 5)} et {F(4, 5)}. Les deux autres montrent {F(1, 4)} et {F(1, 8)}.",
     [f"Dans {F(2, 5)}, que comptent le numérateur et le dénominateur ?", "Compare deux cinquièmes et quatre cinquièmes.", "Compare un quart et un huitième.",
      "Quelle fraction correspond à toutes les parts du partage en cinq ?", "Pourquoi utilise-t-on des bandes entières identiques ?"],
     [("Lire", "En haut : parts choisies. En bas : parts égales du tout.", "Je lis", "En haut 2, en bas 5.",
       "Numérateur : **2 parts choisies** ; dénominateur : **5 parts égales**.", "Inverser les deux nombres."),
      ("Même dénominateur", "Même taille de parts : je compare les numérateurs.", "Je compare", "2 parts, c’est moins que 4 parts.",
       f"{C(2, 5, '<', 4, 5)}.", "Inverser le signe."),
      ("Une seule part", "Même tout : plus de parts, parts plus petites.", "Je compare", "Un quart est plus grand qu’un huitième.",
       f"{C(1, 4, '>', 1, 8)}.", "Croire que 8 donne une plus grande part."),
      ("Toutes les parts", "Toutes les parts d’un partage en 5.", "J’écris", "5 parts égales, les 5 choisies.", f"{F(5, 5)} = **1**.", f"Écrire {F(1, 5)}."),
      ("Le même tout", "Une fraction dépend du tout.", "J’explique", "Avec des bandes identiques, chaque fraction parle du même tout.",
       "Pour garder **le même tout de référence**.", "Comparer des bandes de longueurs différentes.")],
     ["Même dénominateur : je compare les numérateurs.", "Numérateur 1 : plus de parts, part plus petite."],
     ["Numérateur : 2 parts choisies ; dénominateur : 5 parts égales du tout.", f"{C(2, 5, '<', 4, 5)}.", f"{C(1, 4, '>', 1, 8)}.", f"{F(5, 5)} = 1.",
      "Pour garder le même tout de référence et comparer les quantités représentées."]),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
