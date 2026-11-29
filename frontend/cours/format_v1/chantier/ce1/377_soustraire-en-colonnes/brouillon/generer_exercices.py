"""Génère exercices.txt (format album) pour 377 : poser / unités / dizaines / centaines / vérifier, avec les échanges CALCULÉS."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_ce1 import etapes_soustraction  # noqa: E402

NBSP = " "
NOMS = {0: ("unité", "unités"), 1: ("dizaine", "dizaines"), 2: ("centaine", "centaines")}


def nb(n):
    s = str(n)
    return s if n < 1000 else s[:-3] + NBSP + s[-3:]


EXOS = [
    ("Découverte", "Soustraire sans échange", 5020, "easy", 468, 235, "Pose et calcule la soustraction.", None, ""),
    ("Découverte", "Échanger une dizaine", 5021, "easy", 325, 147, "Pose et calcule la soustraction : il faudra échanger.", None, ""),
    ("Découverte", "Faire passer un échange par zéro", 5022, "easy", 602, 278, "Pose et calcule la soustraction : attention au zéro.", None, ""),
    ("Entraînement", "Aligner un petit nombre", 5024, "medium", 741, 68, "Pose et calcule la soustraction. Attention : 68 n’a que deux chiffres.", None, ""),
    ("Entraînement", "Partir de cinq centaines", 5023, "medium", 500, 186, "Pose et calcule la soustraction.", None, ""),
    ("Entraînement", "Retirer à mille", 5025, "medium", 1000, 375, "Pose et calcule la soustraction.", None, ""),
    ("Problème", "Compléter un album", 5026, "hard", 420, 287, "Un album a 420 places. 287 images sont déjà collées.", "Combien de places sont libres ?", "places libres"),
    ("Problème", "Distribuer des crayons", 5027, "hard", 603, 258, "Le stock contient 603 crayons. On en distribue 258.", "Combien de crayons reste-t-il ?", "crayons"),
    ("Synthèse", "Vérifier une différence annoncée", 5028, "hard", 402, 168, "Noé calcule 402 − 168 et annonce 366.", None, ""),
    ("Synthèse", "Préparer une commande", 6420, "hard", 704, 286, "Un stock contient 704 cahiers. Une commande en prend 286.", "Combien de cahiers reste-t-il ?", "cahiers"),
]


def bloc(q, titre, img, methode, etape_t, etape, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n[IMAGE_{img}]\n\n::: methode\n{methode}\n:::\n\n::: etape {etape_t}\n{etape}\n:::\n\n"
            f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def pl(n, k):
    return f"{n} {NOMS[k][0] if n <= 1 else NOMS[k][1]}"


def colonne(a, b, k):
    """Texte de l’étape pour la colonne k : échange éventuel et calcul."""
    avant, _, _ = etapes_soustraction(a, b, k)          # état avant de traiter la colonne k
    apres, res, _ = etapes_soustraction(a, b, k + 1)
    orig = lambda j: (a // 10 ** j) % 10
    haut_avant = avant.get(k, orig(k))
    haut = apres.get(k, orig(k))
    bas = (b // 10 ** k) % 10
    if haut_avant < bas:
        source = min(j for j in apres if j > k and apres[j] < avant.get(j, orig(j)))
        if source == k + 1:
            ech = f"{pl(haut_avant, k)} : pas assez pour retirer {bas}. J’échange 1 {NOMS[k + 1][0]} contre 10 {NOMS[k][1]} : j’ai {haut} {NOMS[k][1]}."
        else:
            if source == 3:
                ech = (f"{pl(haut_avant, k)} : pas assez pour retirer {bas}, et les colonnes de gauche sont vides. J’ouvre le mille : "
                       f"10 centaines, puis 1 centaine donne 10 dizaines, puis 1 dizaine donne 10 unités. Il reste 9 centaines, "
                       f"9 dizaines, et j’ai {haut} unités.")
            else:
                ech = (f"{pl(haut_avant, k)} : pas assez pour retirer {bas}, et il n’y a pas de dizaine. J’ouvre 1 centaine : "
                       f"10 dizaines ; j’en échange 1 contre 10 unités. Il reste 9 dizaines et j’ai {haut} unités.")
        return ech + f" Puis {haut} − {bas} = {res[k]}.", True, res[k]
    return f"{haut} − {bas} = {res[k]}.", False, res[k]


def exercice(typ, titre, ident, diff, a, b, phrase, finale, unite):
    d = a - b
    ex = f"{nb(a)} − {b}"
    q1 = "Noé a-t-il raison ? Vérifie avec une addition." if ident == 5028 else f"Pose la soustraction {ex}."
    q4 = ("Calcule les centaines. " + finale) if finale else ("Calcule les centaines et donne le résultat." if a < 1000 else "Termine le calcul et donne le résultat.")
    qs = [q1, "Calcule la colonne des unités.", "Calcule la colonne des dizaines.", q4, "Vérifie ton résultat avec une addition."]
    out = f"=== {typ} - {titre}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{phrase}\n\n[IMAGE_1]\n\n"
    out += "\n".join(f"{k + 1}. {q}" for k, q in enumerate(qs)) + "\n\nÉtapes:\n<!-- optitab:1 -->\n"
    if ident == 5028:
        out += bloc(1, "Le résultat de Noé", 2, "Si 402 − 168 = 366, alors 366 + 168 doit faire 402.", "J’ajoute",
                    "366 + 168 = 534.", "534 n’est pas 402 : **Noé se trompe**.", "Croire un résultat sans le vérifier.")
    else:
        court = len(str(b)) < len(str(a))
        out += bloc(1, "Poser", 2, "Le grand nombre en haut, le petit en bas, unités sous unités.", "Je place",
                    f"{b} n’a que {len(str(b))} chiffres : il se place à droite." if court else "Je place les chiffres l’un sous l’autre, colonne par colonne.",
                    "La soustraction est posée.", f"Placer {b} à gauche." if court else "Mettre le petit nombre en haut.")
    e_u, ech_u, r_u = colonne(a, b, 0)
    out += bloc(2, "Les unités", 3, "Je commence par les unités. Si le chiffre du haut est trop petit, j’échange.", "Je calcule", e_u,
                f"J’écris **{r_u}**.", "Calculer le chiffre du bas moins celui du haut." if ech_u else "Commencer par la gauche.")
    e_d, ech_d, r_d = colonne(a, b, 1)
    out += bloc(3, "Les dizaines", 4, "J’utilise le chiffre du haut après les échanges (en rouge).", "Je calcule", e_d,
                f"J’écris **{r_d}**.", "Oublier que ce chiffre a changé après l’échange." if (ech_u or ech_d) else "Échanger alors que ce n’est pas utile.")
    e_c, ech_c, r_c = colonne(a, b, 2)
    if (b // 100) == 0:
        e_c = e_c.replace(" − 0 = ", " − 0 = ")
    res_txt = f"{ex} = **{nb(d)}**" + (f" : {nb(d)} {unite}." if unite else ".")
    out += bloc(4, "Les centaines", 5, "Je termine par les centaines, avec le chiffre après échange.", "Je calcule", e_c, res_txt,
                "Oublier la centaine donnée lors d’un échange.")
    out += bloc(5, "Vérifier", 6, "Résultat + nombre retiré = nombre de départ.", "J’ajoute", f"{nb(d)} + {b} = {nb(a)}.",
                "On retrouve le départ : le calcul est juste.", "Vérifier avec une autre soustraction.")
    out += ("::: retenir\n- Pas assez en haut : j’échange 1 groupe de la colonne de gauche contre 10.\n"
            "- On vérifie une soustraction par une addition.\n:::\n\n")
    sol = ["Non : 366 + 168 = 534. Le bon résultat est 234." if ident == 5028 else "La soustraction est posée en colonnes.",
           f"{r_u}.", f"{r_d}.", f"{nb(d)}" + (f" {unite}." if unite else "."), f"{nb(d)} + {b} = {nb(a)}."]
    out += "Solution:\n<!-- optitab:1 -->\n" + "\n".join(f"{k + 1}. {s}" for k, s in enumerate(sol)) + "\n\n===\n"
    return out


(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok")
