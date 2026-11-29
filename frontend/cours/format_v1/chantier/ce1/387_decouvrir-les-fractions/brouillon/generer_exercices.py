"""Génère exercices.txt (format album) pour 387 « Découvrir les fractions » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402

NOMS = {2: ("un demi", "demis"), 3: ("un tiers", "tiers"), 4: ("un quart", "quarts"), 5: ("un cinquième", "cinquièmes"),
        6: ("un sixième", "sixièmes"), 8: ("un huitième", "huitièmes"), 10: ("un dixième", "dixièmes")}


def F(n, k=1):
    return f"$\\frac{{{k}}}{{{n}}}$"


Q_STD = ["Que signifie le nombre écrit en bas de la fraction ?", "Que signifie le nombre écrit en haut de la fraction ?",
         "Combien de parts de cette taille faut-il pour recouvrir le tout ?",
         "Un camarade découpe le tout en morceaux inégaux. Peut-il les nommer en comptant seulement les morceaux ?"]


def std(typ, titre, ident, diff, phrase, n, q1, e1, s1):
    nom, pl = NOMS[n]
    etapes = [e1,
              ("Le nombre du bas", "Le nombre du bas dit en combien de parts égales on a partagé le tout.", "Je lis",
               f"Le tout est partagé en {n} parts égales.", f"**{n} parts égales** dans le tout.", "Croire que c’est le nombre de parts coloriées."),
              ("Le nombre du haut", "Le nombre du haut dit combien de parts on prend.", "Je lis", "Une seule part est choisie.",
               "**1 part choisie**.", "Croire que c’est le nombre de parts du tout."),
              ("Refaire le tout", "Je mets les parts bout à bout jusqu’à refaire le tout.", "Je compte", f"Il faut {n} parts : {n} {pl}.",
               f"**{n} parts**, soit {n} {pl}.", "Répondre 1."),
              ("Des morceaux inégaux", "Une fraction demande des parts égales.", "Je vérifie", f"Des morceaux inégaux ne sont pas des {pl}.",
               "**Non** : les parts doivent être égales.", "Compter les morceaux sans vérifier qu’ils sont égaux.")]
    sol = [s1, f"{n} parts égales dans le tout.", "1 part choisie.", f"{n} parts.", "Non : les parts doivent être égales."]
    ret = [f"{F(n)} : 1 part sur {n} parts égales.", "Sans parts égales, pas de fraction."]
    return (typ, titre, ident, diff, phrase, [q1] + Q_STD, etapes, ret, sol)


def e_lire(n):
    nom = NOMS[n][0]
    return ("La fraction", "Je compte les parts égales, puis les parts coloriées.", "Je compte", f"{n} parts égales, 1 part coloriée.",
            f"{F(n)} : **{nom}**.", "Écrire le nombre de parts blanches.")


def e_colorier(n):
    nom = NOMS[n][0]
    return ("Colorier", f"Je colorie 1 part sur les {n} parts égales.", "Je colorie", "Je colorie une seule part.",
            f"{F(n)} : **{nom}**.", "Colorier toute la bande.")


EXOS = [
    std("Découverte", "Une part sur cinq", 5110, "easy", "La bande est le tout. Elle est partagée en 5 parts égales ; une seule est coloriée.", 5,
        "Quelle fraction du tout est coloriée ?", e_lire(5), f"{F(5)} : un cinquième."),
    std("Découverte", "Construire une moitié", 5111, "easy", "La bande entière est à partager en 2 parts égales.", 2,
        "Partage la bande en 2 parts égales, puis colorie une moitié.",
        ("Partager en deux", "Je coupe la bande en son milieu : 2 parts de même longueur.", "Je partage", "Je trace un trait au milieu, puis je colorie une part.",
         f"{F(2)} : **un demi**.", "Couper ailleurs qu’au milieu."), f"{F(2)} : un demi."),
    std("Découverte", "Une part sur trois", 5112, "easy", "La bande est déjà partagée en 3 parts égales.", 3,
        "Colorie un tiers de cette bande.", e_colorier(3), f"{F(3)} : un tiers."),
    std("Entraînement", "Nommer les premières fractions", 5113, "medium", f"On lit plusieurs fractions. Pour les questions 2 à 5, on étudie {F(5)}.", 5,
        f"Lis les fractions : {F(2)} ; {F(3)} ; {F(4)} ; {F(5)}.",
        ("Lire", "Le nombre du bas donne le nom de la fraction.", "Je lis", "2 donne demi, 3 donne tiers, 4 donne quart, 5 donne cinquième.",
         "**un demi ; un tiers ; un quart ; un cinquième**.", "Dire « un deuxième » au lieu de « un demi »."),
        "un demi ; un tiers ; un quart ; un cinquième."),
    std("Entraînement", "Sixièmes, huitièmes et dixièmes", 5114, "medium", f"On lit plusieurs fractions. Pour les questions 2 à 5, on étudie {F(10)}.", 10,
        f"Lis les fractions : {F(6)} ; {F(8)} ; {F(10)}.",
        ("Lire", "Le nombre du bas donne le nom de la fraction.", "Je lis", "6 donne sixième, 8 donne huitième, 10 donne dixième.",
         "**un sixième ; un huitième ; un dixième**.", "Dire « un six » au lieu de « un sixième »."),
        "un sixième ; un huitième ; un dixième."),
    std("Entraînement", "Une part parmi six", 5115, "medium", "La bande est le tout. Elle est partagée en 6 parts égales ; une seule est coloriée.", 6,
        "Quelle fraction du tout est coloriée ?", e_lire(6), f"{F(6)} : un sixième."),
    ("Problème", "Des morceaux inégaux", 5116, "medium", "Lina découpe une bande en 4 morceaux de tailles différentes.",
     ["Chaque morceau est-il un quart de la bande ?", "Que faut-il corriger dans le partage ?", "Sur une nouvelle bande, fais un partage correct en quarts.",
      "Écris la fraction d’une de ces nouvelles parts.", "Combien de quarts refont cette nouvelle bande ?"],
     [("Des quarts ?", "Un quart est une part sur 4 parts égales.", "Je compare", "Les 4 morceaux de Lina n’ont pas la même taille.",
       "**Non** : des morceaux inégaux ne sont pas des quarts.", "Compter 4 morceaux et dire « des quarts »."),
      ("Corriger", "Je compare la taille des morceaux.", "Je corrige", "Il faut 4 morceaux de même taille.", "Il faut **4 parts égales**.",
       "Changer seulement le nombre de morceaux."),
      ("Partager en quarts", "Je partage la bande en 4 parts de même longueur.", "Je partage", "Je coupe au milieu, puis au milieu de chaque moitié.",
       "**4 parts égales**.", "Tracer 4 traits au lieu de 3 : on obtient 5 parts."),
      ("La fraction", "1 part choisie sur 4 parts égales.", "J’écris", "En bas 4, en haut 1.", f"{F(4)} : **un quart**.", f"Écrire {F(1, 4)}."),
      ("Refaire la bande", "Je mets les quarts bout à bout.", "Je compte", "Il faut 4 quarts.", "**4 quarts** refont la bande.", "Répondre 1.")],
     ["Un quart : une part sur 4 parts égales.", "4 quarts refont le tout."],
     ["Non : 4 morceaux inégaux ne sont pas des quarts.", "Il faut obtenir 4 parts égales.", "4 parts égales.", f"{F(4)}.", "4 quarts."]),
    ("Problème", "Le contenu partagé entre quatre verres", 5117, "medium",
     "On partage tout le contenu d’une bouteille entre 4 verres identiques. On verse la même quantité dans chaque verre.",
     ["Quelle fraction du contenu chaque verre reçoit-il ?", "Quel est le tout dans cette situation ?",
      "Pourquoi faut-il verser la même quantité dans chaque verre ?", "Combien de parts a-t-on versées quand les 4 verres sont servis ?",
      "Si un verre reste vide et que les 3 autres se partagent tout le contenu, chaque part est-elle encore un quart ?"],
     [("Un verre", "Le tout est partagé en 4 parts égales.", "Je compte", "Chaque verre reçoit 1 part sur 4.", f"{F(4)} : **un quart** du contenu.",
       f"Répondre {F(3)} en oubliant un verre."),
      ("Le tout", "Le tout, c’est ce que l’on partage.", "Je repère", "On partage le contenu de la bouteille.",
       "Le tout : **tout le contenu de la bouteille**.", "Croire que le tout est un verre."),
      ("La même quantité", "Une fraction demande des parts égales.", "J’explique", "Si un verre reçoit plus, les parts ne sont plus égales.",
       "Pour que chaque part soit **un quart** du contenu.", "Croire que la quantité de chaque verre n’a pas d’importance."),
      ("Les 4 verres", "Je compte les quarts versés.", "Je compte", "1 quart dans chacun des 4 verres.", "**4 quarts** : toute la bouteille.", "Répondre 1."),
      ("3 verres", "Le tout est maintenant partagé en 3 parts égales.", "Je compte", "3 verres, 3 parts égales.",
       f"**Non** : chaque part est {F(3)}, **un tiers**.", "Garder « un quart » alors qu’il n’y a plus que 3 parts.")],
     ["Le tout, c’est ce que l’on partage.", "4 parts égales : des quarts ; 3 parts égales : des tiers."],
     [f"{F(4)} : un quart du contenu.", "Tout le contenu de la bouteille.", "Pour que chaque part soit un quart du contenu.", "4 quarts.",
      f"Non : chaque part est {F(3)}, un tiers."]),
    std("Synthèse", "Colorier un huitième", 5118, "hard", "La bande est partagée en 8 parts égales.", 8,
        "Colorie un huitième de cette bande.", e_colorier(8), f"{F(8)} : un huitième."),
    ("Synthèse", "Le disque de papier", 6430, "hard", "Un disque de papier est le tout. 4 secteurs identiques le recouvrent exactement. Un secteur est colorié.",
     ["Quel est le tout dans cette situation ?", "Pourquoi ce partage permet-il de parler de quarts ?", "Écris et lis la fraction du disque qui est coloriée.",
      "Combien de parts de cette taille refont le disque entier ?", "Si l’on colorie un autre secteur à la place du premier, la fraction change-t-elle ?"],
     [("Le tout", "Le tout, c’est la forme entière que l’on partage.", "Je repère", "On partage le disque.", "Le tout : **le disque entier**.",
       "Croire que le tout est le secteur colorié."),
      ("Des quarts", "Je vérifie que les parts sont égales.", "Je vérifie", "Les 4 secteurs sont identiques.", "Le disque est partagé en **4 parts égales**.",
       "Oublier de vérifier que les parts sont égales."),
      ("La fraction", "1 part choisie sur 4 parts égales.", "J’écris", "En bas 4, en haut 1.", f"{F(4)} : **un quart**.",
       f"Écrire {F(3)} en comptant les parts blanches."),
      ("Refaire le disque", "Je mets les secteurs ensemble.", "Je compte", "4 secteurs refont le disque.", "**4 quarts**.", "Répondre 3, le nombre de parts blanches."),
      ("Un autre secteur", "Toutes les parts sont égales.", "Je compare", "C’est toujours 1 part sur 4 parts égales.", "**Non** : c’est toujours un quart.",
       "Croire que la place de la part change la fraction.")],
     ["Un quart : 1 part sur 4 parts égales, où qu’elle soit.", "4 quarts refont le disque."],
     ["Le disque entier.", "Le disque est partagé en 4 parts égales.", f"{F(4)} : un quart.", "4 quarts.", "Non : une part sur quatre parts égales reste un quart."]),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
