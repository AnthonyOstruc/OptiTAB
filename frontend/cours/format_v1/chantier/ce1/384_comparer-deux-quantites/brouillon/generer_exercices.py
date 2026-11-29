"""Génère exercices.txt (format album) pour 384 « Comparer deux quantités » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402

RET = {"grand": ["Je cherche la grande quantité : j’ajoute l’écart.", "Petite quantité + écart = grande quantité."],
       "petit": ["Je cherche la petite quantité : j’enlève l’écart.", "Petite quantité + écart = grande quantité."],
       "ecart": ["L’écart = grande quantité − petite quantité.", "Petite quantité + écart = grande quantité."]}


def comp(typ, titre, ident, diff, phrase, g, p, cherche, unite, gnom, q1_etape, q1_ef, q2_ef, q3_res, q1_txt="Quelle quantité est la plus grande ?",
         q5_txt=None, q2=None, s=None):
    e = g - p
    u = f" {unite}"
    calc = {"grand": f"{p} + {e}", "petit": f"{g} − {e}", "ecart": f"{g} − {p}"}[cherche]
    res = {"grand": g, "petit": p, "ecart": e}[cherche]
    meth2 = {"grand": "Je cherche la grande quantité : j’ajoute l’écart.", "petit": "Je cherche la petite quantité : j’enlève l’écart.",
             "ecart": "Je cherche l’écart : grande quantité − petite quantité."}[cherche]
    et2 = {"grand": f"Petite quantité : {p} ; écart : {e}.", "petit": f"Grande quantité : {g} ; écart : {e}.",
           "ecart": f"Grande quantité : {g} ; petite quantité : {p}."}[cherche]
    if cherche == "grand":
        q4 = ("Vérifier", "Grande quantité − petite quantité = écart.", "Je vérifie", f"{g} − {p} = {e} : on retrouve l’écart.",
              "La réponse est **juste**.", "Vérifier en refaisant la même addition.")
        s4 = f"{g} − {p} = {e} : l’écart est bien {e}."
    else:
        q4 = ("Vérifier", "Petite quantité + écart = grande quantité.", "Je vérifie", f"{p} + {e} = {g}.", "On retrouve la grande quantité : **juste**.",
              "Vérifier en refaisant la même soustraction.")
        s4 = f"{p} + {e} = {g}."
    qs = [q1_txt, "Écris le calcul qui répond à la question.", "Calcule et réponds.", "Vérifie la comparaison.",
          q5_txt or "La petite quantité augmente de 5 et la grande ne change pas. Quel devient l’écart ?"]
    et = [("La plus grande", "Je dessine deux barres : la plus grande en haut, alignées à gauche.", "Je compare", q1_etape,
           f"La plus grande quantité : **{gnom}**.", q1_ef),
          q2 or ("Le calcul", meth2, "Je choisis", et2, f"Le calcul est **{calc}**.", q2_ef),
          ("Le résultat", "Je pose l’opération.", "Je calcule", f"{calc} = {res}.", q3_res,
           "Oublier une retenue." if "+" in calc else "Oublier un échange."),
          q4,
          ("L’écart change", "La petite barre s’allonge de 5 : l’écart raccourcit de 5.", "Je calcule", f"{e} − 5 = {e - 5}.",
           f"L’écart devient **{e - 5}{u}**.", "Ajouter 5 à l’écart.")]
    sol = s or [gnom[0].upper() + gnom[1:] + ".", f"{calc}.", f"{res}{u}.", s4, f"{e - 5}{u}."]
    return (typ, titre, ident, diff, phrase, qs, et, RET[cherche], sol)


EXOS = [
    comp("Découverte", "Les cartes de Noé", 5083, "easy", "Lina a 125 cartes. Noé en a 28 de plus. Combien Noé en a-t-il ?",
         153, 125, "grand", "cartes", "Noé", "Noé a 28 cartes de plus que Lina.", "Croire que c’est Lina parce qu’on connaît son nombre.",
         "Écrire 125 − 28.", "Noé a **153 cartes**."),
    comp("Découverte", "L’écart entre les écoles", 5084, "easy", "Une école a 238 élèves et une autre en a 196. Quel est l’écart entre les deux ?",
         238, 196, "ecart", "élèves", "l’école de 238 élèves", "238 est plus grand que 196.", "Comparer seulement les unités : 8 et 6.",
         "Écrire 238 + 196.", "L’écart est de **42 élèves**."),
    comp("Découverte", "Le bac rouge", 5085, "easy", "Le bac bleu contient 175 cubes. Il en a 46 de moins que le bac rouge. Combien le bac rouge en contient-il ?",
         221, 175, "grand", "cubes", "le bac rouge", "Le bleu a moins que le rouge : le rouge a plus.", "Croire que le bac bleu est le plus grand.",
         "Écrire 175 − 46 parce qu’on lit « de moins ».", "Le bac rouge contient **221 cubes**."),
    comp("Entraînement", "Les perles de Zoé", 5086, "medium", "Mila a 304 perles, soit 78 de plus que Zoé. Combien Zoé en a-t-elle ?",
         304, 226, "petit", "perles", "Mila", "Mila a 78 perles de plus que Zoé.", "Croire que Zoé a plus parce qu’on lit « de plus ».",
         "Écrire 304 + 78 parce qu’on lit « de plus ».", "Zoé a **226 perles**."),
    comp("Entraînement", "Deux ficelles", 5087, "medium", "Une ficelle mesure 140 cm, l’autre 95 cm. De combien la première est-elle plus longue ?",
         140, 95, "ecart", "cm", "la ficelle de 140 cm", "140 cm, c’est plus que 95 cm.", "Croire que 95 est plus grand parce qu’il commence par 9.",
         "Écrire 140 + 95.", "La première est plus longue de **45 cm**."),
    ("Entraînement", "Autant de cartes", 5088, "medium", "Lina et Sami ont chacun 125 cartes. Quel est l’écart entre leurs collections ?",
     ["Quelle collection est la plus grande ?", "Écris le calcul qui répond à la question.", "Calcule et réponds.", "Vérifie la comparaison.",
      "Lina reçoit 5 cartes et Sami garde ses 125 cartes. Quel devient l’écart ?"],
     [("Égales ?", "Je compare les deux nombres.", "Je compare", "125 et 125 : c’est le même nombre.", "Les deux collections sont **égales**.",
       "Choisir une collection au hasard."),
      ("Le calcul", "L’écart : grande quantité − petite quantité.", "Je choisis", "Les deux quantités valent 125.", "Le calcul est **125 − 125**.",
       "Écrire 125 + 125."),
      ("Le résultat", "Un nombre moins lui-même donne 0.", "Je calcule", "125 − 125 = 0.", "L’écart est de **0 carte**.", "Répondre 125."),
      ("Vérifier", "Petite quantité + écart = grande quantité.", "Je vérifie", "125 + 0 = 125.", "On retrouve 125 : **juste**.",
       "Vérifier en refaisant la même soustraction."),
      ("L’écart change", "Lina a maintenant 125 + 5 = 130 cartes.", "Je calcule", "130 − 125 = 5.", "L’écart devient **5 cartes**.",
       "Répondre 0 : l’écart a changé.")],
     ["Deux quantités égales : l’écart est 0.", "Si l’une change, l’écart change."],
     ["Les deux collections sont égales.", "125 − 125.", "0 carte.", "125 + 0 = 125.", "5 cartes."]),
    comp("Problème", "Le prix de l’autre jeu", 5089, "medium", "Un jeu coûte 38 €. Il coûte 12 € de moins qu’un autre jeu. Quel est le prix de l’autre jeu ?",
         50, 38, "grand", "€", "l’autre jeu", "Le premier jeu coûte moins : l’autre coûte plus.", "Croire que le jeu à 38 € est le plus cher.",
         "Écrire 38 − 12 parce qu’on lit « de moins ».", "L’autre jeu coûte **50 €**."),
    comp("Problème", "Corriger la comparaison", 5090, "medium", "Lina dit : « J’ai 63 billes, soit 9 de plus que Noé. Donc Noé en a 72. » Corrige sa réponse.",
         63, 54, "petit", "billes", "Lina", "Lina a 9 billes de plus que Noé : Noé a moins.", "Faire comme Lina : 63 + 9 = 72.",
         "Écrire 63 + 9 comme Lina.", "Noé a **54 billes**, pas 72."),
    comp("Synthèse", "Inventer un écart", 5091, "hard", "On compare deux collections : A a 240 cartes, B en a 185. On veut inventer une question dont le calcul est 240 − 185.",
         240, 185, "ecart", "cartes", "A", "240 est plus grand que 185.", "Comparer seulement les unités : 0 et 5.",
         "", "A a **55 cartes** de plus que B.",
         q2=("La question", "240 − 185 cherche un écart : « combien de plus ? ».", "J’invente", "Je compare A et B.",
             "« **Combien A a-t-il de cartes de plus que B ?** »", "Inventer une question où l’on réunit A et B."),
         s=["A.", "Combien A a-t-il de cartes de plus que B ?", "55 cartes.", "185 + 55 = 240.", "50 cartes."]),
    comp("Synthèse", "Comparer les collectes", 6427, "hard", "L’équipe A collecte 86 bouchons et l’équipe B en collecte 103. Quel est l’écart entre les deux collectes ?",
         103, 86, "ecart", "bouchons", "l’équipe B", "103 est plus grand que 86.", "Croire que 86 est plus grand parce que 8 est plus grand que 1.",
         "Écrire 86 − 103.", "L’écart est de **17 bouchons**.", q1_txt="Quelle équipe a la plus grande quantité ?",
         q5_txt="L’équipe A collecte 5 bouchons de plus ; l’équipe B garde ses 103 bouchons. Quel devient l’écart ?"),
]
EXOS[8][5][1] = "Invente une question dont le calcul est 240 − 185."

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
