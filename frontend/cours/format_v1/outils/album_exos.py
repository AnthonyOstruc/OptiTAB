# -*- coding: utf-8 -*-
"""Écriture des exercices « album » (CE1) : blocs de corrigé et séries de questions de multiplication.

Un exercice = (type, titre, Id, difficulté, phrase d’énoncé, [5 questions], [5 étapes], [retenir], [5 solutions]) ;
une étape = (titre, méthode, titre_étape, étape, résultat, erreur fréquente). L’image 1 est l’énoncé, les images 2 à 6
illustrent les questions 1 à 5.
"""

FEM = {"ligne", "boîte", "rangée", "équipe", "table", "colonne"}


def un(nom):
    return "une" if nom in FEM else "un"


def serie(L, C, groupe, objets, dans):
    """Étapes des questions 2 à 5 pour L groupes de C : changer l’ordre, un groupe de plus, le nombre de groupes, un groupe de moins."""
    T = L * C
    U = un(groupe).capitalize()
    return [
        ("Changer l’ordre", f"Je compte les mêmes {objets} par colonnes : {C} colonnes de {L}.", "Je compare",
         f"Ce sont les mêmes {objets}, rangés autrement.", f"{C} × {L} = **{T}**.", "Croire que changer l’ordre change le total."),
        (f"{U} {groupe} de plus", f"{U} {groupe} de plus, c’est {C} de plus.", "J’ajoute", f"{T} + {C} = {T + C}.",
         f"{L + 1} × {C} = **{T + C}**.", f"Ajouter 1 au lieu de {C}."),
        (f"Le nombre de {groupe}s", f"Je cherche combien de {groupe}s de {C} font {T}.", "Je compte",
         f"Je compte les {groupe}s {dans} : " + ", ".join(str(k) for k in range(1, L + 1)) + ".", f"**{L}** × {C} = {T}.",
         f"Répondre {C}, la taille d’{un(groupe)} {groupe}."),
        (f"{U} {groupe} de moins", f"{U} {groupe} de moins, c’est {C} de moins.", "Je retire", f"{T} − {C} = {T - C}.",
         f"{L - 1} × {C} = **{T - C}**.", f"Retirer 1 au lieu de {C}."),
    ]


def q_serie(L, C, groupe):
    u = un(groupe)
    return [f"Change l’ordre et calcule {C} × {L}.", f"On ajoute {u} {groupe} de {C} : calcule {L + 1} × {C}.",
            f"Complète : … × {C} = {L * C}.", f"On enlève {u} {groupe} : calcule {L - 1} × {C}."]


def s_serie(L, C):
    return [f"{C} × {L} = {L * C}.", f"{L + 1} × {C} = {(L + 1) * C}.", f"Le nombre manquant est {L}.", f"{L - 1} × {C} = {(L - 1) * C}."]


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
