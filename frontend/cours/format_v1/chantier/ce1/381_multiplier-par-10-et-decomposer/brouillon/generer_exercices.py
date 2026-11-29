"""Génère exercices.txt (format album) pour 381 « Multiplier par 10 et décomposer » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402


def pl(n, mot):
    return f"{n} {mot}{'s' if n > 1 else ''}"


def fois10(n):
    """Questions 2 à 5, étapes et solutions autour de n × 10."""
    T = 10 * n
    c, d = T // 100, (T // 10) % 10
    q = [f"Décompose {T} en centaines, dizaines et unités.", f"Complète : … × 10 = {T}.",
         f"Calcule {n + 1} × 10 et compare avec {n} × 10.", "Pourquoi le résultat se termine-t-il par 0 ?"]
    e = [("Les rangs", "Je lis chaque chiffre dans son rang.", "Je lis", f"{T} : {pl(c, 'centaine')}, {pl(d, 'dizaine')}, 0 unité.",
          f"**{pl(c, 'centaine')}, {pl(d, 'dizaine')} et 0 unité**.", "Oublier le 0 des unités."),
         ("Revenir en arrière", "Fois 10 ajoute un 0 aux unités : pour revenir, j’enlève ce 0.", "J’enlève le 0", f"{T} sans son 0, c’est {n}.",
          f"**{n}** × 10 = {T}.", f"Retirer 10 : {T} − 10 = {T - 10}, ce n’est pas la réponse."),
         ("Un de plus", "Un groupe de 10 de plus, c’est 10 de plus.", "J’ajoute", f"{T} + 10 = {T + 10}.",
          f"{n + 1} × 10 = **{T + 10}** : 10 de plus.", "Ajouter 1 au lieu de 10."),
         ("Le 0 des unités", "Fois 10, on n’obtient que des dizaines entières.", "J’explique",
          f"{n} × 10, ce sont {n} dizaines : aucune unité seule.", "Le chiffre des unités est **0**.", "Croire qu’on colle un 0 sans raison.")]
    s = [f"{pl(c, 'centaine')}, {pl(d, 'dizaine')} et 0 unité.", f"Le nombre manquant est {n}.",
         f"{n + 1} × 10 = {T + 10}. Cela fait 10 de plus.", "Le chiffre des unités est 0 : le résultat ne compte que des dizaines entières."]
    return q, e, s


def decoupe(L, C):
    """Questions 2 à 5, étapes et solutions : L groupes de C = 10 groupes + (L − 10) groupes."""
    r, T = L - 10, L * C
    q = ["Calcule le morceau des 10 groupes.", f"Calcule le morceau des {r} groupes restants.",
         "Que manque-t-il si l’on compte seulement les 10 premiers groupes ?", f"Enlève un groupe de {C} : quel est le nouveau total ?"]
    e = [("10 groupes", f"Les 10 premiers groupes de {C}.", "Je calcule", f"10 × {C}, ce sont {C} dizaines.", f"10 × {C} = **{10 * C}**.",
          f"Calculer 10 + {C} au lieu de 10 × {C}."),
         ("Le reste", f"Les {r} autres groupes de {C}, avec la table de {C}.", "Je calcule", f"Je cherche {r} × {C} dans la table de {C}.",
          f"{r} × {C} = **{r * C}**.", f"Prendre {r} au lieu de {r} × {C}."),
         ("Ce qui manque", "Il manque le morceau du reste.", "Je compare", f"{T} − {10 * C} = {r * C}.",
          f"Il manque **{r * C}** : {r} groupe{'s' if r > 1 else ''} de {C}.", f"Répondre {r}, le nombre de groupes."),
         ("Un groupe de moins", f"Un groupe de moins, c’est {C} de moins.", "Je retire", f"{T} − {C} = {T - C}.",
          f"{L - 1} × {C} = **{T - C}**.", f"Retirer 1 au lieu de {C}.")]
    s = [f"10 × {C} = {10 * C}.", f"{r} × {C} = {r * C}.", f"Il manque {r * C}, correspondant à {r} groupe{'s' if r > 1 else ''} de {C}.",
         f"{L - 1} × {C} = {T - C}."]
    return q, e, s


R10 = ["Fois 10 : les chiffres glissent d’un rang vers la gauche.", "Le chiffre des unités devient 0."]
RD = ["Je coupe en 10 groupes et le reste.", "Je n’oublie pas le morceau du reste."]


def ex_fois10(typ, titre, ident, diff, phrase, n, q1, e1, s1, ret=R10):
    q, e, s = fois10(n)
    return (typ, titre, ident, diff, phrase, [q1] + q, [e1] + e, ret, [s1] + s)


def ex_decoupe(typ, titre, ident, diff, phrase, L, C, q1, e1, s1, ret=RD):
    q, e, s = decoupe(L, C)
    return (typ, titre, ident, diff, phrase, [q1] + q, [e1] + e, ret, [s1] + s)


EXOS = [
    ex_fois10("Découverte", "Donner aux chiffres une valeur dix fois plus grande", 5056, "easy", "Calcule 37 × 10 avec le tableau des rangs.", 37,
              "Calcule 37 × 10. Que deviennent les dizaines et les unités ?",
              ("Le glissement", "Fois 10, chaque chiffre glisse d’un rang vers la gauche.", "Je glisse",
               "Les 3 dizaines deviennent 3 centaines ; les 7 unités deviennent 7 dizaines.", "37 × 10 = **370**.",
               "Ajouter 10 : 37 + 10 = 47, ce n’est pas fois 10."),
              "37 × 10 = 370 : 3 centaines, 7 dizaines et 0 unité."),
    ex_fois10("Découverte", "Compter les dizaines", 5057, "easy", "Calcule ces trois produits par 10.", 24,
              "Calcule 24 × 10, 60 × 10 et 99 × 10.",
              ("Trois calculs", "Les chiffres glissent d’un rang et un 0 vient aux unités.", "Je glisse", "24 devient 240 ; 60 devient 600 ; 99 devient 990.",
               "24 × 10 = **240** ; 60 × 10 = **600** ; 99 × 10 = **990**.", "Pour 60 × 10, oublier un 0 et écrire 60."),
              "24 × 10 = 240 ; 60 × 10 = 600 ; 99 × 10 = 990."),
    ex_decoupe("Découverte", "Multiplier chaque partie", 5058, "easy", "Calcule en coupant en 10 groupes et le reste.", 13, 4,
               "Calcule 13 × 4 et 16 × 3.",
               ("Deux produits", "10 groupes, puis les groupes restants.", "Je calcule",
                "10 × 4 = 40 et 3 × 4 = 12, puis 40 + 12 = 52. 10 × 3 = 30 et 6 × 3 = 18, puis 30 + 18 = 48.",
                "13 × 4 = **52** ; 16 × 3 = **48**.", "Oublier le morceau du reste."),
               "13 × 4 = 52 ; 16 × 3 = 48."),
    ex_decoupe("Entraînement", "Calculer avec un nombre de groupes entre onze et dix-neuf", 5059, "medium", "Calcule en coupant en 10 groupes et le reste.", 18, 5,
               "Calcule 18 × 5, 17 × 4 et 19 × 6.",
               ("Trois produits", "Je coupe chaque produit en 10 groupes et le reste.", "Je calcule",
                "50 + 40 = 90 ; 40 + 28 = 68 ; 60 + 54 = 114.", "18 × 5 = **90** ; 17 × 4 = **68** ; 19 × 6 = **114**.",
                "Ajouter le nombre de groupes restants au lieu de leur produit."),
               "18 × 5 = 90 ; 17 × 4 = 68 ; 19 × 6 = 114."),
    ex_decoupe("Entraînement", "Décomposer le second facteur", 5060, "medium", "7 groupes de 15, c’est aussi 15 colonnes de 7.", 15, 7,
               "Calcule 7 × 15 en séparant 15 en 10 et 5.",
               ("15 = 10 + 5", "15 colonnes de 7 : 10 colonnes, puis 5 colonnes.", "Je calcule", "10 × 7 = 70 et 5 × 7 = 35, puis 70 + 35 = 105.",
                "7 × 15 = **105**.", "Calculer seulement 10 × 7 = 70."),
               "7 × 15 = 105."),
    ex_fois10("Entraînement", "Retrouver des dizaines", 5061, "medium", "Trouve les nombres cachés.", 45,
              "Complète : … × 10 = 450 ; 28 × 10 = …",
              ("Dans les deux sens", "Fois 10 : un 0 de plus. Pour revenir : un 0 de moins.", "Je cherche", "450 sans son 0 : 45. 28 avec un 0 : 280.",
               "**45** × 10 = 450 ; 28 × 10 = **280**.", "Retirer 10 à 450 et répondre 440."),
              "Les nombres manquants sont 45 et 280."),
    ex_fois10("Problème", "Réunir dix paquets", 5062, "medium", "Il y a 10 paquets de 25 cartes.", 25,
              "Combien de cartes y a-t-il ?",
              ("Les cartes", "10 paquets de 25 : 10 × 25, c’est comme 25 × 10.", "Je glisse", "25 dizaines : les chiffres glissent et un 0 vient aux unités.",
               "10 × 25 = 250 : **250 cartes**.", "Ajouter 10 et 25."),
              "10 × 25 = 250 : 250 cartes."),
    ex_decoupe("Problème", "Compter les crayons de plusieurs boîtes", 5063, "medium", "Une boîte contient 14 crayons. On prend 8 boîtes.", 14, 8,
               "Combien de crayons y a-t-il ?",
               ("Les crayons", "8 boîtes de 14, c’est aussi 14 groupes de 8.", "Je calcule", "10 × 8 = 80 et 4 × 8 = 32, puis 80 + 32 = 112.",
                "14 × 8 = 112 : **112 crayons**.", "Additionner 8 et 14."),
               "14 × 8 = 112 : 112 crayons."),
    ex_decoupe("Synthèse", "Ne pas oublier le reste", 5064, "hard", "Noé calcule 17 × 3 : il fait 10 × 3, puis il ajoute 7. Il trouve 37.", 17, 3,
               "Quel morceau manque ? Corrige le calcul.",
               ("L’erreur de Noé", "17 groupes de 3, c’est 10 groupes de 3 et 7 groupes de 3.", "Je corrige",
                "10 × 3 = 30 et 7 × 3 = 21, puis 30 + 21 = 51.", "17 × 3 = **51** : Noé a ajouté 7 au lieu de 21.",
                "Ajouter le nombre de groupes restants au lieu de leur produit."),
               "17 × 3 = 51 (et non 37)."),
    ex_decoupe("Synthèse", "Préparer les sachets de graines", 6424, "hard", "12 sachets contiennent chacun 6 graines.", 12, 6,
               "Combien de graines y a-t-il ?",
               ("Les graines", "10 sachets, puis 2 sachets.", "Je calcule", "10 × 6 = 60 et 2 × 6 = 12, puis 60 + 12 = 72.",
                "12 × 6 = 72 : **72 graines**.", "Additionner 12 et 6."),
               "Il y a 72 graines : 12 × 6 = 72."),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
