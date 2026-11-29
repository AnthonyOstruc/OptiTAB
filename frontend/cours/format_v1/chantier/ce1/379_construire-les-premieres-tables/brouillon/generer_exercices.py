"""Génère exercices.txt (format album) pour 379 « Construire les premières tables » : mêmes Id et mêmes réponses."""
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent


def serie(L, C, nom_groupe, nom_objet, dans):
    """Questions 2 à 5 d’un rectangle (ou de groupes) de L groupes de C : ordre, groupe en plus, facteur, groupe en moins."""
    T = L * C
    return [
        (f"Changer l’ordre", f"Je compte les mêmes {nom_objet} par colonnes : {C} colonnes de {L}.", "Je compare",
         f"Ce sont les mêmes {nom_objet}, rangés autrement.", f"{C} × {L} = **{T}**.", "Croire que changer l’ordre change le total."),
        (f"Un{'e' if nom_groupe in ('ligne', 'boîte', 'rangée') else ''} {nom_groupe} de plus", f"Un{'e' if nom_groupe in ('ligne', 'boîte', 'rangée') else ''} {nom_groupe} de plus, c’est {C} de plus.", "J’ajoute",
         f"{T} + {C} = {T + C}.", f"{L + 1} × {C} = **{T + C}**.", f"Ajouter 1 au lieu de {C}."),
        (f"Le nombre de {nom_groupe}s", f"Je cherche combien de {nom_groupe}s de {C} font {T}.", "Je compte",
         f"Je compte les {nom_groupe}s {dans} : " + ", ".join(str(k) for k in range(1, L + 1)) + ".", f"**{L}** × {C} = {T}.",
         f"Répondre {C}, la taille d’un{'e' if nom_groupe in ('ligne', 'boîte', 'rangée') else ''} {nom_groupe}."),
        (f"Un{'e' if nom_groupe in ('ligne', 'boîte', 'rangée') else ''} {nom_groupe} de moins", f"Un{'e' if nom_groupe in ('ligne', 'boîte', 'rangée') else ''} {nom_groupe} de moins, c’est {C} de moins.", "Je retire",
         f"{T} − {C} = {T - C}.", f"{L - 1} × {C} = **{T - C}**.", f"Retirer 1 au lieu de {C}."),
    ]


def q_serie(L, C, nom_groupe):
    e = "e" if nom_groupe in ("ligne", "boîte", "rangée") else ""
    return [f"Change l’ordre et calcule {C} × {L}.", f"On ajoute un{e} {nom_groupe} de {C} : calcule {L + 1} × {C}.",
            f"Complète : … × {C} = {L * C}.", f"On enlève un{e} {nom_groupe} : calcule {L - 1} × {C}."]


def s_serie(L, C):
    return [f"{C} × {L} = {L * C}.", f"{L + 1} × {C} = {(L + 1) * C}.", f"Le nombre manquant est {L}.", f"{L - 1} × {C} = {(L - 1) * C}."]


EXOS = [
    ("Découverte", "Compter cinq rangées de quatre", 5038, "easy", "Voici des points rangés en lignes.",
     ["Compte les points, puis écris la multiplication."] + q_serie(5, 4, "ligne"),
     [("Les points", "Je compte les lignes, puis les points d’une ligne.", "J’ajoute", "4 + 4 + 4 + 4 + 4 = 20.",
       "5 × 4 = **20**.", "Additionner 5 et 4.")] + serie(5, 4, "ligne", "points", "de 4"),
     ["Chaque ligne est un groupe de 4.", "5 × 4 = 4 × 5 = 20."],
     ["5 × 4 = 20."] + s_serie(5, 4)),

    ("Découverte", "Relier les tables de deux, trois et quatre", 5039, "easy", "Calcule ces trois multiplications.",
     ["Calcule 2 × 8, 3 × 6 et 4 × 7.", "Change l’ordre et calcule 8 × 2.", "On ajoute une ligne de 8 à 2 × 8 : calcule 3 × 8.",
      "Complète : … × 8 = 16.", "On enlève une ligne à 2 × 8 : calcule 1 × 8."],
     [("Trois tables", "Fois 2 : un double. Fois 3 : un double et encore un groupe. Fois 4 : doubler deux fois.", "Je calcule",
       "8 + 8 = 16. 6 + 6 = 12 et 12 + 6 = 18. 7 + 7 = 14 et 14 + 14 = 28.", "2 × 8 = **16** ; 3 × 6 = **18** ; 4 × 7 = **28**.",
       "Additionner les deux nombres au lieu de multiplier."),
      ("Changer l’ordre", "Je compte les mêmes points par colonnes : 8 colonnes de 2.", "Je compare",
       "Ce sont les mêmes points, rangés autrement.", "8 × 2 = **16**.", "Croire que changer l’ordre change le total."),
      ("Une ligne de plus", "Une ligne de plus, c’est 8 de plus.", "J’ajoute", "16 + 8 = 24.", "3 × 8 = **24**.", "Ajouter 1 au lieu de 8."),
      ("Le nombre de lignes", "Je cherche combien de lignes de 8 font 16.", "Je compte", "Je compte les lignes de 8 : 1, 2.",
       "**2** × 8 = 16.", "Répondre 8, la taille d’une ligne."),
      ("Une ligne de moins", "Une ligne de moins, c’est 8 de moins.", "Je retire", "16 − 8 = 8.", "1 × 8 = **8**.",
       "Répondre 0 : il reste encore une ligne.")],
     ["Fois 2 : un double.", "Fois 4 : le double du double."],
     ["2 × 8 = 16 ; 3 × 6 = 18 ; 4 × 7 = 28.", "8 × 2 = 16.", "3 × 8 = 24.", "Le nombre manquant est 2.", "1 × 8 = 8."]),

    ("Découverte", "Utiliser cinq et dix groupes", 5040, "easy", "Calcule ces trois multiplications.",
     ["Calcule 5 × 9, 10 × 6 et 3 × 10."] + q_serie(5, 9, "ligne"),
     [("Fois 5 et fois 10", "Fois 10 : des dizaines. Fois 5 : je compte les lignes de 9.", "Je calcule",
       "9 + 9 + 9 + 9 + 9 = 45. 10 × 6 : 6 dizaines. 3 × 10 : 3 dizaines.", "5 × 9 = **45** ; 10 × 6 = **60** ; 3 × 10 = **30**.",
       "Écrire 106 pour 10 × 6 en collant les chiffres.")] + serie(5, 9, "ligne", "points", "de 9"),
     ["Fois 10 : le nombre de dizaines.", "5 × 9 = 9 × 5 = 45."],
     ["5 × 9 = 45 ; 10 × 6 = 60 ; 3 × 10 = 30."] + s_serie(5, 9)),

    ("Entraînement", "Construire la table de trois", 5042, "medium", "On avance de 3 en 3 à partir de 0.",
     ["Écris la table de 3, de 0 × 3 à 10 × 3.", "Change l’ordre et calcule 3 × 5.", "On ajoute un groupe de 3 à 5 × 3 : calcule 6 × 3.",
      "Complète : … × 3 = 15.", "On enlève un groupe à 5 × 3 : calcule 4 × 3."],
     [("La table de 3", "Je pars de 0 et j’ajoute 3 à chaque bond.", "J’avance", "0 + 3 = 3 ; 3 + 3 = 6 ; 6 + 3 = 9 ; et ainsi de suite jusqu’à 30.",
       "**0 ; 3 ; 6 ; 9 ; 12 ; 15 ; 18 ; 21 ; 24 ; 27 ; 30.**", "Oublier 0 × 3 = 0 au début."),
      ("Changer l’ordre", "5 lignes de 3, c’est aussi 3 colonnes de 5.", "J’ajoute", "5 + 5 + 5 = 15.", "3 × 5 = **15**.",
       "Croire que changer l’ordre change le total."),
      ("Un groupe de plus", "Un groupe de plus, c’est 3 de plus.", "J’ajoute", "15 + 3 = 18.", "6 × 3 = **18**.", "Ajouter 1 au lieu de 3."),
      ("Le nombre de groupes", "Je cherche combien de groupes de 3 font 15.", "Je compte", "Je compte les groupes : 1, 2, 3, 4, 5.",
       "**5** × 3 = 15.", "Répondre 3, la taille d’un groupe."),
      ("Un groupe de moins", "Un groupe de moins, c’est 3 de moins.", "Je retire", "15 − 3 = 12.", "4 × 3 = **12**.", "Retirer 1 au lieu de 3.")],
     ["Table de 3 : on ajoute 3 à chaque fois.", "Elle commence par 0 × 3 = 0."],
     ["0 ; 3 ; 6 ; 9 ; 12 ; 15 ; 18 ; 21 ; 24 ; 27 ; 30.", "3 × 5 = 15.", "6 × 3 = 18.", "Le nombre manquant est 5.", "4 × 3 = 12."]),

    ("Entraînement", "Doubler deux fois", 5043, "medium", "Retrouve 4 × 9 en doublant.",
     ["Explique comment trouver 4 × 9 avec deux doubles."] + q_serie(4, 9, "ligne"),
     [("Deux doubles", "4 fois, c’est le double de 2 fois.", "Je double", "9 + 9 = 18, puis 18 + 18 = 36.", "4 × 9 = **36**.",
       "Doubler une seule fois et répondre 18.")] + serie(4, 9, "ligne", "points", "de 9"),
     ["Fois 4 : je double, puis je double encore."],
     ["4 × 9 = 36."] + s_serie(4, 9)),

    ("Entraînement", "Retrouver un facteur", 5041, "medium", "Trouve le nombre caché par le point d’interrogation.",
     ["Complète : 4 × ? = 24 ; ? × 5 = 35 ; 18 = 3 × ?."] + q_serie(4, 6, "ligne"),
     [("Les nombres cachés", "Je cherche dans les tables le résultat qui convient.", "Je cherche",
       "4 lignes de 6 font 24 ; 7 lignes de 5 font 35 ; 3 lignes de 6 font 18.",
       "4 × **6** = 24 ; **7** × 5 = 35 ; 3 × **6** = 18.", "Soustraire : 24 − 4 = 20 n’est pas la réponse.")]
     + serie(4, 6, "ligne", "points", "de 6"),
     ["Pour un nombre caché, je cherche dans la table le bon résultat."],
     ["Les nombres manquants sont 6 ; 7 ; 6."] + s_serie(4, 6)),

    ("Problème", "Remplir les boîtes de feutres", 5044, "medium", "Il y a 8 boîtes. Chaque boîte contient 5 feutres.",
     ["Combien de feutres y a-t-il ?", "Change l’ordre et calcule 5 × 8.", "On ajoute une boîte : combien de feutres ?",
      "Complète : … × 5 = 40.", "On enlève une boîte : combien de feutres ?"],
     [("Les feutres", "8 boîtes de 5 : 8 × 5. J’avance de 5 en 5.", "Je compte", "5, 10, 15, 20, 25, 30, 35, 40.",
       "8 × 5 = 40 : **40 feutres**.", "Additionner 8 et 5."),
      ("Changer l’ordre", "Les mêmes feutres rangés en 5 colonnes de 8.", "Je compare", "Ce sont les mêmes feutres, rangés autrement.",
       "5 × 8 = **40**.", "Croire que le total change."),
      ("Une boîte de plus", "Une boîte de plus, c’est 5 feutres de plus.", "J’ajoute", "40 + 5 = 45.", "9 × 5 = 45 : **45 feutres**.",
       "Ajouter 1 feutre au lieu de 5."),
      ("Le nombre de boîtes", "Je cherche combien de boîtes de 5 font 40.", "Je compte", "Je compte les boîtes : 1, 2, 3, 4, 5, 6, 7, 8.",
       "**8** × 5 = 40.", "Répondre 5, le nombre de feutres par boîte."),
      ("Une boîte de moins", "Une boîte de moins, c’est 5 feutres de moins.", "Je retire", "40 − 5 = 35.", "7 × 5 = 35 : **35 feutres**.",
       "Retirer 1 feutre au lieu de 5.")],
     ["Chaque boîte est un groupe de 5.", "La table de 5 avance de 5 en 5."],
     ["8 × 5 = 40 : 40 feutres.", "5 × 8 = 40.", "9 × 5 = 45 : 45 feutres.", "Le nombre manquant est 8.", "7 × 5 = 35 : 35 feutres."]),

    ("Problème", "Partager les cartes", 5045, "medium", "On range 30 cartes en 3 paquets égaux.",
     ["Combien de cartes y a-t-il dans chaque paquet ?", "Change l’ordre et calcule 10 × 3.", "On ajoute un paquet de 10 : calcule 4 × 10.",
      "Complète : … × 10 = 30.", "On enlève un paquet : calcule 2 × 10."],
     [("Un paquet", "Je cherche le nombre qui, 3 fois, fait 30.", "Je cherche", "3 × 10 = 30 : 3 dizaines.",
       "**10 cartes** dans chaque paquet.", "Répondre 3, le nombre de paquets."),
      ("Changer l’ordre", "Les mêmes cartes rangées en 10 colonnes de 3.", "Je compare", "Ce sont les mêmes cartes, rangées autrement.",
       "10 × 3 = **30**.", "Croire que le total change."),
      ("Un paquet de plus", "Un paquet de plus, c’est 10 de plus.", "J’ajoute", "30 + 10 = 40.", "4 × 10 = **40**.", "Ajouter 1 au lieu de 10."),
      ("Le nombre de paquets", "Je cherche combien de paquets de 10 font 30.", "Je compte", "Je compte les paquets : 1, 2, 3.",
       "**3** × 10 = 30.", "Répondre 10, la taille d’un paquet."),
      ("Un paquet de moins", "Un paquet de moins, c’est 10 de moins.", "Je retire", "30 − 10 = 20.", "2 × 10 = **20**.",
       "Retirer 1 au lieu de 10.")],
     ["Paquets égaux : chaque paquet a le même nombre de cartes.", "Fois 10 : des dizaines."],
     ["Chaque paquet contient 10 cartes.", "10 × 3 = 30.", "4 × 10 = 40.", "Le nombre manquant est 3.", "2 × 10 = 20."]),

    ("Synthèse", "Fabriquer cinq cartes de calcul", 5046, "hard", "Prépare cinq cartes de calcul : retrouve chaque résultat avec un résultat connu.",
     ["Carte 1 : retrouve 4 × 7.", "Carte 2 : retrouve 3 × 8.", "Carte 3 : retrouve 5 × 9.", "Carte 4 : retrouve 4 × 9.", "Carte 5 : retrouve 3 × 7."],
     [("Carte 1", "Fois 4 : je double deux fois.", "Je double", "7 + 7 = 14, puis 14 + 14 = 28.", "4 × 7 = **28**.",
       "Doubler une seule fois et répondre 14."),
      ("Carte 2", "Fois 3 : je pars de 2 × 8 et j’ajoute un groupe de 8.", "J’ajoute", "2 × 8 = 16, puis 16 + 8 = 24.", "3 × 8 = **24**.",
       "Ajouter 3 au lieu de 8."),
      ("Carte 3", "Je pars de 4 × 9 et j’ajoute un groupe de 9.", "J’ajoute", "4 × 9 = 36, puis 36 + 9 = 45.", "5 × 9 = **45**.",
       "Ajouter 5 au lieu de 9."),
      ("Carte 4", "Fois 4 : je double deux fois.", "Je double", "9 + 9 = 18, puis 18 + 18 = 36.", "4 × 9 = **36**.",
       "Doubler une seule fois et répondre 18."),
      ("Carte 5", "Fois 3 : je pars de 2 × 7 et j’ajoute un groupe de 7.", "J’ajoute", "2 × 7 = 14, puis 14 + 7 = 21.", "3 × 7 = **21**.",
       "Ajouter 3 au lieu de 7.")],
     ["Un résultat oublié se retrouve à partir d’un résultat connu.", "On ajoute toujours un groupe entier."],
     ["4 × 7 = 28.", "3 × 8 = 24.", "5 × 9 = 45.", "4 × 9 = 36.", "3 × 7 = 21."]),

    ("Synthèse", "Organiser les plateaux de verres", 6422, "hard", "Il y a 6 plateaux. Chaque plateau porte 3 verres.",
     ["Combien de verres y a-t-il ?", "On sait que 5 × 3 = 15. Comment retrouver 6 × 3 ?", "Complète : … × 3 = 18 pour retrouver le nombre de plateaux.",
      "On retire un plateau entier. Combien de verres reste-t-il ?", "On range les 18 verres en 3 rangées égales. Complète : 3 × … = 18."],
     [("Les verres", "6 plateaux de 3 : 6 × 3.", "J’ajoute", "3 + 3 + 3 + 3 + 3 + 3 = 18.", "6 × 3 = 18 : **18 verres**.",
       "Additionner 6 et 3."),
      ("Un plateau de plus", "6 plateaux, c’est 5 plateaux et encore 1 plateau de 3.", "J’ajoute", "15 + 3 = 18.", "6 × 3 = **18**.",
       "Ajouter 1 au lieu de 3."),
      ("Le nombre de plateaux", "Je cherche combien de plateaux de 3 font 18.", "Je compte", "Je compte les plateaux : 1, 2, 3, 4, 5, 6.",
       "**6** × 3 = 18.", "Répondre 3, le nombre de verres par plateau."),
      ("Un plateau de moins", "Un plateau de moins, c’est 3 verres de moins.", "Je retire", "18 − 3 = 15.", "5 × 3 = 15 : **15 verres**.",
       "Retirer 1 verre au lieu de 3."),
      ("Trois rangées", "Je cherche combien de verres dans chaque rangée.", "Je cherche", "3 rangées de 6 : 6 + 6 + 6 = 18.",
       "3 × **6** = 18 : 6 verres par rangée.", "Répondre 3, le nombre de rangées.")],
     ["Un plateau est un groupe de 3.", "6 × 3 = 3 × 6 = 18."],
     ["Il y a 18 verres : 6 × 3 = 18.", "On ajoute un groupe de 3 : 15 + 3 = 18.", "Le nombre manquant est 6.",
      "Il reste 15 verres : 5 × 3 = 15.", "Il y a 6 verres par rangée : 3 × 6 = 18."]),
]


def bloc(q, titre, img, methode, etape_t, etape, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n[IMAGE_{img}]\n\n::: methode\n{methode}\n:::\n\n::: etape {etape_t}\n{etape}\n:::\n\n"
            f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def exercice(typ, titre, ident, diff, phrase, questions, etapes, retenir, sol):
    assert len(questions) == len(etapes) == len(sol) == 5, ident
    out = f"=== {typ} - {titre}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{phrase}\n\n[IMAGE_1]\n\n"
    out += "\n".join(f"{k + 1}. {q}" for k, q in enumerate(questions)) + "\n\nÉtapes:\n<!-- optitab:1 -->\n"
    for k, e in enumerate(etapes):
        out += bloc(k + 1, e[0], k + 2, *e[1:])
    out += "::: retenir\n" + "\n".join(f"- {r}" for r in retenir) + "\n:::\n\n"
    out += "Solution:\n<!-- optitab:1 -->\n" + "\n".join(f"{k + 1}. {s}" for k, s in enumerate(sol)) + "\n\n===\n"
    return out


(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
