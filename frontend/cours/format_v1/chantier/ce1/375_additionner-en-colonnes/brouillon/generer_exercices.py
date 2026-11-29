"""Génère exercices.txt (format album) : chaque exercice suit les étapes poser / unités / dizaines / centaines,
avec les chiffres et les retenues CALCULÉS (aucune valeur tapée à la main)."""
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
NBSP = " "


def nb(n):
    s = str(n)
    return s if n < 1000 else s[:-3] + NBSP + s[-3:]


def chiffre(v, k):
    return (v // 10 ** k) % 10


EXOS = [
    # (type, titre, id, difficulté, opérandes, phrase, question finale, unité)
    ("Découverte", "Additionner sans retenue", 5002, "easy", [234, 125], "Pose et calcule l’addition.", None, ""),
    ("Découverte", "Aligner un nombre plus court", 5004, "easy", [405, 78], "Pose et calcule l’addition. Attention : 78 n’a que deux chiffres.", None, ""),
    ("Découverte", "Échanger dans deux rangs", 5003, "easy", [368, 247], "Pose et calcule l’addition : il y aura deux retenues.", None, ""),
    ("Entraînement", "Atteindre mille", 5007, "medium", [642, 358], "Pose et calcule l’addition.", None, ""),
    ("Entraînement", "Écrire un résultat avec des zéros", 5006, "medium", [579, 321], "Pose et calcule l’addition.", None, ""),
    ("Entraînement", "Réunir trois quantités", 5005, "medium", [186, 47, 238], "Pose et calcule l’addition des trois nombres.", None, ""),
    ("Problème", "Placer un chiffre d’unités", 5010, "medium", [234, 7], "Noé veut calculer 234 + 7. Il a posé le 7 sous le 2.", None, ""),
    ("Problème", "Réunir les feuilles", 5008, "medium", [278, 146], "La classe a 278 feuilles blanches et 146 feuilles de couleur.", "Combien de feuilles y a-t-il en tout ?", "feuilles"),
    ("Synthèse", "Totaliser les trois écoles", 5009, "hard", [185, 76, 239], "Trois écoles inscrivent 185, 76 et 239 élèves à une rencontre.", "Combien d’élèves y a-t-il au total ?", "élèves"),
    ("Synthèse", "Vérifier le stock de cartes", 6418, "hard", [307, 286], "Une école a 307 cartes et en reçoit 286.", "Quel est le nouveau stock ?", "cartes"),
]


def bloc(q, titre, img, methode, etape_t, etape, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n[IMAGE_{img}]\n\n::: methode\n{methode}\n:::\n\n::: etape {etape_t}\n{etape}\n:::\n\n"
            f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def exercice(typ, titre, ident, diff, ops, phrase, finale, unite):
    total = sum(ops)
    ex = " + ".join(str(v) for v in ops)
    court = [v for v in ops if len(str(v)) < 3]
    # colonnes
    su = sum(chiffre(v, 0) for v in ops)
    r1 = su // 10
    sd = r1 + sum(chiffre(v, 1) for v in ops)
    r2 = sd // 10
    sc = r2 + sum(chiffre(v, 2) for v in ops)
    q = [f"1. {'Explique l’erreur de Noé, puis pose l’addition correctement.' if ident == 5010 else 'Pose l’addition ' + ex + ' dans la grille.'}",
         "2. Calcule la colonne des unités. Y a-t-il une retenue ?",
         "3. Calcule la colonne des dizaines.",
         f"4. {'Calcule les centaines. ' + finale if finale else 'Calcule les centaines et donne le résultat.'}"]
    out = f"=== {typ} - {titre}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{phrase}\n\n[IMAGE_1]\n\n" + "\n".join(q) + "\n\nÉtapes:\n<!-- optitab:1 -->\n"
    # Q1
    if ident == 5010:
        out += bloc(1, "Bien poser", 2, "Les unités se placent sous les unités.",
                    "Je corrige", "7 est un chiffre d’unités : il va sous le 4 de 234, pas sous le 2.",
                    "Le 7 se place dans la colonne des unités.", "Placer un petit nombre à gauche, sous les centaines.")
    else:
        if court:
            etape = f"{court[0]} n’a que {len(str(court[0]))} chiffres : il se place à droite, ses unités sous les unités."
            err = f"Placer {court[0]} à gauche, sous les centaines."
        else:
            etape = "Je place les nombres l’un sous l’autre, chiffre sous chiffre."
            err = "Décaler un nombre d’une colonne."
        out += bloc(1, "Poser", 2, "Unités sous unités, dizaines sous dizaines, centaines sous centaines.", "Je place", etape,
                    "L’addition est posée, avec un trait dessous.", err)
    # Q2 unités
    termes_u = " + ".join(str(chiffre(v, 0)) for v in ops)
    if r1:
        out += bloc(2, "Les unités", 3, "Je commence par la colonne des unités, à droite.", "J’ajoute",
                    f"{termes_u} = {su}.", f"J’écris **{su % 10}** et je retiens **{r1}** dans la colonne des dizaines.",
                    f"Écrire {su} en entier sous les unités.")
    else:
        out += bloc(2, "Les unités", 3, "Je commence par la colonne des unités, à droite.", "J’ajoute",
                    f"{termes_u} = {su}.", f"J’écris **{su}** : pas de retenue.", "Commencer par la colonne de gauche.")
    # Q3 dizaines
    termes_d = " + ".join(([str(r1)] if r1 else []) + [str(chiffre(v, 1)) for v in ops if v >= 10])
    note = f"(la retenue {r1} d’abord) " if r1 else ""
    if r2:
        res = f"J’écris **{sd % 10}** et je retiens **{r2}** dans la colonne des centaines."
    else:
        res = f"J’écris **{sd}** : pas de retenue."
    err = "Oublier la retenue des unités." if r1 else "Ajouter une retenue qui n’existe pas."
    out += bloc(3, "Les dizaines", 4, "J’ajoute les chiffres des dizaines, et la retenue s’il y en a une.", "J’ajoute",
                f"{note}{termes_d} = {sd}.", res, err)
    # Q4 centaines et résultat
    termes_c = " + ".join(([str(r2)] if r2 else []) + [str(chiffre(v, 2)) for v in ops if v >= 100])
    avec_c = [v for v in ops if v >= 100]
    if sc >= 10:
        etape = f"{termes_c} = {sc} : j’écris {sc % 10} et la retenue {sc // 10} s’écrit à gauche."
    elif not r2 and len(avec_c) == 1:
        etape = f"Seul {avec_c[0]} a des centaines : j’écris {sc}."
    else:
        etape = f"{termes_c} = {sc}."
    phrase_res = f"{ex} = **{nb(total)}**" + (f" : {nb(total)} {unite}." if unite else ".")
    err = "Oublier la retenue des dizaines." if r2 else "Lire le résultat de droite à gauche."
    out += bloc(4, "Les centaines", 5, "J’ajoute les chiffres des centaines, et la retenue s’il y en a une.", "J’ajoute", etape, phrase_res, err)
    ret = ["- On calcule de droite à gauche."]
    ret.append("- 10 ou plus dans une colonne : on écrit le chiffre des unités et on retient le reste à gauche." if (r1 or r2 or sc >= 10)
               else "- Sans retenue, chaque colonne se calcule seule.")
    out += "::: retenir\n" + "\n".join(ret) + "\n:::\n\n"
    sol = ["Le 7 va sous le 4 (colonne des unités)." if ident == 5010 else "L’addition est posée en colonnes.",
           f"{su % 10} unité{'s' if su % 10 > 1 else ''}" + (f", retenue {r1}." if r1 else ", pas de retenue."),
           f"{sd % 10} dizaine{'s' if sd % 10 > 1 else ''}" + (f", retenue {r2}." if r2 else ", pas de retenue."),
           f"{nb(total)}" + (f" {unite}." if unite else ".")]
    out += "Solution:\n<!-- optitab:1 -->\n" + "\n".join(f"{k + 1}. {s}" for k, s in enumerate(sol)) + "\n\n===\n"
    return out


(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok")
