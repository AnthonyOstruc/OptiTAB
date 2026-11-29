"""Génère exercices.txt (format album) pour 383 « Le tout, les parties et le départ » : mêmes Id et mêmes réponses."""
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ICI.parents[2] / "outils"))
from album_exos import exercice  # noqa: E402

Q_CHERCHE = "Que cherche-t-on ? Le résultat sera-t-il plus grand ou plus petit que {}?"
Q_CALC = "Écris le calcul qui permet de répondre."
Q_FAIS = "Effectue le calcul et réponds à la question."
Q_INV = "Vérifie ta réponse avec l’opération inverse."
R_PART = ["Je cherche une partie : j’enlève l’autre partie au tout.", "Je vérifie avec l’opération inverse."]
R_TOUT = ["Je cherche le tout : j’ajoute les parties.", "Je vérifie avec l’opération inverse."]
R_RET = ["Avant un retrait, il y avait plus : j’ajoute ce qui a été retiré.", "Je rejoue l’histoire pour vérifier."]
R_AJ = ["Avant un ajout, il y avait moins : j’enlève ce qui a été ajouté.", "Je rejoue l’histoire pour vérifier."]


def q(n):
    return Q_CHERCHE.format(f"{n} ")


EXOS = [
    ("Découverte", "Les perles bleues", 5074, "easy", "Il y a 360 perles en tout, dont 145 vertes. Les autres sont bleues.",
     [q(360), Q_CALC, Q_FAIS, Q_INV, "On retire 10 perles bleues. Combien de perles bleues reste-t-il ?"],
     [("Ce que l’on cherche", "Je dessine : le tout en haut, les parties en dessous.", "Je dessine",
       "360 est le tout. On cherche une partie : les perles bleues.", "On cherche **le nombre de perles bleues** : il est plus petit que 360.",
       "Croire qu’on cherche le tout et ajouter."),
      ("Le calcul", "On cherche une partie : j’enlève l’autre partie au tout.", "Je choisis", "Le tout : 360. La partie connue : 145.",
       "Le calcul est **360 − 145**.", "Écrire 360 + 145."),
      ("Le résultat", "Je pose la soustraction.", "Je calcule", "360 − 145 = 215.", "Il y a **215 perles bleues**.",
       "Oublier l’échange aux unités : 0 − 5 n’est pas possible sans échanger."),
      ("Vérifier", "Les deux parties ensemble redonnent le tout.", "J’ajoute", "215 + 145 = 360.", "On retrouve 360 : **la réponse est juste**.",
       "Vérifier en refaisant la même soustraction."),
      ("10 de moins", "Je retire 10 aux perles bleues.", "Je retire", "215 − 10 = 205.", "Il reste **205 perles bleues**.",
       "Retirer 10 au tout 360.")],
     R_PART, ["On cherche le nombre de perles bleues ; il est plus petit que 360.", "360 − 145.", "215 perles bleues.",
              "La réponse est vérifiée : 215 + 145 = 360.", "205 perles bleues."]),

    ("Découverte", "Réunir les deux bacs", 5075, "easy", "Un bac contient 238 cubes et un autre 174. On veut le nombre total de cubes.",
     [q(238), Q_CALC, Q_FAIS, Q_INV, "On ajoute 8 cubes au premier bac. Quel est le nouveau total ?"],
     [("Ce que l’on cherche", "Je dessine : les deux bacs sont les parties.", "Je dessine", "238 et 174 sont les parties. On cherche le tout.",
       "On cherche **le total des cubes** : il est plus grand que 238.", "Croire qu’on cherche une partie et soustraire."),
      ("Le calcul", "On cherche le tout : j’ajoute les parties.", "Je choisis", "Les parties : 238 et 174.", "Le calcul est **238 + 174**.",
       "Écrire 238 − 174."),
      ("Le résultat", "Je pose l’addition.", "Je calcule", "238 + 174 = 412.", "Il y a **412 cubes**.", "Oublier les retenues."),
      ("Vérifier", "Le tout moins une partie redonne l’autre partie.", "Je retire", "412 − 174 = 238.", "On retrouve 238 : **la réponse est juste**.",
       "Vérifier en refaisant la même addition."),
      ("8 de plus", "8 cubes de plus : le total augmente de 8.", "J’ajoute", "412 + 8 = 420.", "Le nouveau total est **420 cubes**.",
       "Ajouter 8 au premier bac et oublier le second.")],
     R_TOUT, ["On cherche le total des cubes ; il est plus grand que 238.", "238 + 174.", "412 cubes.",
              "La réponse est vérifiée : 412 − 174 = 238.", "420 cubes."]),

    ("Découverte", "Les places de l’album", 5076, "easy", "Un album a 500 places. 367 photos sont déjà collées.",
     [q(500), Q_CALC, Q_FAIS, Q_INV, "On colle encore 20 photos. Combien de places restent libres ?"],
     [("Ce que l’on cherche", "Je dessine : les 500 places sont le tout.", "Je dessine", "500 est le tout. On cherche une partie : les places libres.",
       "On cherche **le nombre de places libres** : il est plus petit que 500.", "Ajouter 500 et 367."),
      ("Le calcul", "On cherche une partie : j’enlève l’autre partie au tout.", "Je choisis", "Le tout : 500. La partie connue : 367.",
       "Le calcul est **500 − 367**.", "Écrire 367 − 500."),
      ("Le résultat", "Je pose la soustraction : attention aux zéros.", "Je calcule", "500 − 367 = 133.", "Il y a **133 places libres**.",
       "Mettre le petit nombre en haut."),
      ("Vérifier", "Les deux parties ensemble redonnent le tout.", "J’ajoute", "133 + 367 = 500.", "On retrouve 500 : **la réponse est juste**.",
       "Vérifier en refaisant la même soustraction."),
      ("20 photos de plus", "20 photos de plus : 20 places libres de moins.", "Je retire", "133 − 20 = 113.", "Il reste **113 places libres**.",
       "Ajouter 20 aux places libres.")],
     R_PART, ["On cherche le nombre de places libres ; il est plus petit que 500.", "500 − 367.", "133 places libres.",
              "La réponse est vérifiée : 133 + 367 = 500.", "113 places libres."]),

    ("Entraînement", "Avant le don", 5077, "medium", "Tu donnes 57 images et il t’en reste 186.",
     [q(186), Q_CALC, Q_FAIS, "Vérifie ta réponse en rejouant le don.", "Avec le même départ, si tu donnes 50 images, combien t’en reste-t-il ?"],
     [("Ce que l’on cherche", "Je dessine l’histoire : départ, je donne 57, il reste 186.", "Je dessine", "Avant de donner, j’avais plus d’images.",
       "On cherche **le nombre d’images au départ** : il est plus grand que 186.", "Croire qu’on avait moins d’images au départ."),
      ("Le calcul", "Le départ est le tout : ce qui reste et ce que j’ai donné.", "Je choisis", "Il reste 186 ; j’ai donné 57.",
       "Le calcul est **186 + 57**.", "Écrire 186 − 57 parce qu’on lit « donner »."),
      ("Le résultat", "Je pose l’addition.", "Je calcule", "186 + 57 = 243.", "J’avais **243 images** au départ.", "Oublier les retenues."),
      ("Rejouer le don", "Je pars de 243 et je donne 57.", "Je retire", "243 − 57 = 186.", "Il reste bien 186 : **la réponse est juste**.",
       "Vérifier en refaisant la même addition."),
      ("Un autre don", "Je pars du même départ : 243.", "Je retire", "243 − 50 = 193.", "Il reste **193 images**.", "Partir de 186 au lieu de 243.")],
     R_RET, ["On cherche le nombre d’images avant le don ; il est plus grand que 186.", "186 + 57.", "243 images au départ.",
             "La réponse est vérifiée : 243 − 57 = 186.", "193 images."]),

    ("Entraînement", "Avant de recevoir", 5078, "medium", "Tu reçois 48 cartes et tu en as maintenant 302.",
     [q(302), Q_CALC, Q_FAIS, "Vérifie ta réponse en rejouant l’histoire.", "Avec le même départ, combien aurais-tu de cartes après en avoir reçu 50 ?"],
     [("Ce que l’on cherche", "Je dessine l’histoire : départ, je reçois 48, j’en ai 302.", "Je dessine", "Avant de recevoir, j’avais moins de cartes.",
       "On cherche **le nombre de cartes au départ** : il est plus petit que 302.", "Croire qu’on avait plus de cartes au départ."),
      ("Le calcul", "302 est le tout : le départ et les 48 cartes reçues.", "Je choisis", "J’enlève ce que j’ai reçu.",
       "Le calcul est **302 − 48**.", "Écrire 302 + 48 parce qu’on lit « recevoir »."),
      ("Le résultat", "Je pose la soustraction : attention au zéro.", "Je calcule", "302 − 48 = 254.", "J’avais **254 cartes** au départ.",
       "Oublier l’échange quand il y a un 0."),
      ("Rejouer l’histoire", "Je pars de 254 et je reçois 48.", "J’ajoute", "254 + 48 = 302.", "On retrouve 302 : **la réponse est juste**.",
       "Vérifier en refaisant la même soustraction."),
      ("Recevoir 50", "Je pars du même départ : 254.", "J’ajoute", "254 + 50 = 304.", "J’aurais **304 cartes**.", "Partir de 302 au lieu de 254.")],
     R_AJ, ["On cherche le nombre de cartes avant de recevoir les 48 cartes ; il est plus petit que 302.", "302 − 48.", "254 cartes au départ.",
            "La réponse est vérifiée : 254 + 48 = 302.", "304 cartes."]),

    ("Entraînement", "Les fruits cueillis", 5079, "medium", "Un arbre portait 125 fruits. Il en reste 89.",
     [q(125), Q_CALC, Q_FAIS, Q_INV, "On cueille encore 10 fruits. Combien de fruits restent dans l’arbre ?"],
     [("Ce que l’on cherche", "Je dessine : 125 au départ, 89 restent.", "Je dessine", "125 est le tout ; les fruits cueillis sont une partie.",
       "On cherche **le nombre de fruits cueillis** : il est plus petit que 125.", "Ajouter 125 et 89."),
      ("Le calcul", "On cherche une partie : j’enlève l’autre partie au tout.", "Je choisis", "Le tout : 125. La partie connue : 89.",
       "Le calcul est **125 − 89**.", "Écrire 89 − 125."),
      ("Le résultat", "Je pose la soustraction.", "Je calcule", "125 − 89 = 36.", "On a cueilli **36 fruits**.", "Oublier un échange : il y en a deux."),
      ("Vérifier", "Les deux parties ensemble redonnent le tout.", "J’ajoute", "36 + 89 = 125.", "On retrouve 125 : **la réponse est juste**.",
       "Vérifier en refaisant la même soustraction."),
      ("10 de plus cueillis", "Je retire 10 aux fruits qui restent.", "Je retire", "89 − 10 = 79.", "Il reste **79 fruits** dans l’arbre.",
       "Retirer 10 aux fruits cueillis.")],
     R_PART, ["On cherche le nombre de fruits cueillis ; il est plus petit que 125.", "125 − 89.", "36 fruits cueillis.",
              "La réponse est vérifiée : 36 + 89 = 125.", "79 fruits."]),

    ("Problème", "L’album sera-t-il assez grand ?", 5080, "medium", "Un album peut contenir 350 photos. Lina a 278 photos et Noé en a 85.",
     ["Faut-il comparer 350 à 278, ou au total des deux collections ?", "Combien de photos faut-il ranger ?", "L’album suffit-il ?",
      "Combien de places manque-t-il ?", "Vérifie le nombre de places manquantes."],
     [("Que comparer ?", "Toutes les photos vont dans l’album : celles de Lina et celles de Noé.", "Je dessine",
       "Les deux collections sont les parties ; le total est inconnu.", "On compare 350 au **total des deux collections**.",
       "Comparer 350 à 278 seulement."),
      ("Le total", "Je cherche le tout : j’ajoute les parties.", "Je calcule", "278 + 85 = 363.", "Il faut ranger **363 photos**.", "Oublier une retenue."),
      ("Assez de place ?", "Je compare 363 et 350.", "Je compare", "363 est plus grand que 350.", "**Non**, l’album ne suffit pas.",
       "Comparer seulement les chiffres des centaines."),
      ("Les places qui manquent", "Je cherche l’écart entre 363 et 350.", "Je calcule", "363 − 350 = 13.", "Il manque **13 places**.",
       "Répondre 350."),
      ("Vérifier", "J’ajoute les places manquantes à l’album.", "J’ajoute", "350 + 13 = 363.",
       "Avec 13 places de plus, on range les 363 photos : **juste**.", "Vérifier avec une autre soustraction.")],
     ["Avant de comparer, je calcule le tout.", "L’écart se trouve avec une soustraction."],
     ["Il faut comparer 350 au total des deux collections.", "363 photos.", "Non, l’album ne suffit pas.", "13 places.",
      "350 + 13 = 363 : 13 places de plus permettent de ranger les 363 photos."]),

    ("Problème", "Reconstituer la réserve", 5081, "medium", "Une réserve a perdu 126 feuilles. Il en reste 384.",
     [q(384), Q_CALC, Q_FAIS, "Vérifie ta réponse en rejouant la perte.", "Avec le même départ, combien en resterait-il après une perte de 100 feuilles ?"],
     [("Ce que l’on cherche", "Je dessine l’histoire : départ, on perd 126, il reste 384.", "Je dessine", "Avant la perte, il y avait plus de feuilles.",
       "On cherche **le nombre de feuilles au départ** : il est plus grand que 384.", "Croire qu’il y avait moins de feuilles au départ."),
      ("Le calcul", "Le départ est le tout : ce qui reste et ce qui a été perdu.", "Je choisis", "Il reste 384 ; on a perdu 126.",
       "Le calcul est **384 + 126**.", "Écrire 384 − 126 parce qu’on lit « perdre »."),
      ("Le résultat", "Je pose l’addition.", "Je calcule", "384 + 126 = 510.", "Il y avait **510 feuilles** au départ.", "Oublier les retenues."),
      ("Rejouer la perte", "Je pars de 510 et je retire 126.", "Je retire", "510 − 126 = 384.", "Il reste bien 384 : **la réponse est juste**.",
       "Vérifier en refaisant la même addition."),
      ("Une autre perte", "Je pars du même départ : 510.", "Je retire", "510 − 100 = 410.", "Il resterait **410 feuilles**.", "Partir de 384 au lieu de 510.")],
     R_RET, ["On cherche le nombre de feuilles avant la perte ; il est plus grand que 384.", "384 + 126.", "510 feuilles au départ.",
             "La réponse est vérifiée : 510 − 126 = 384.", "410 feuilles."]),

    ("Synthèse", "Inventer une histoire de départ", 5082, "hard", "On veut une histoire où l’on donne 25 objets, et dont la réponse se calcule avec 140 + 25.",
     ["Dans cette histoire, que représente 140 ?", "Écris une histoire avec des cartes et une question sur le départ.", "Résous cette histoire.",
      "Vérifie le départ en rejouant le don.", "Avec le même départ, si tu donnes 30 cartes, combien en reste-t-il ?"],
     [("Le rôle de 140", "On donne 25 objets : ce qui reste est plus petit que le départ.", "Je raisonne",
       "140 + 25 donne le départ ; 140 est ce qui reste après le don.", "140 est **le nombre d’objets qui restent**.", "Croire que 140 est le départ."),
      ("L’histoire", "Je raconte le don, puis je pose une question sur le départ.", "J’écris",
       "« J’ai donné 25 cartes, il m’en reste 140. Combien en avais-je au départ ? »", "**L’histoire est écrite.**",
       "Poser une question sur ce qui reste au lieu du départ."),
      ("Résoudre", "Le départ : ce qui reste et ce que j’ai donné.", "Je calcule", "140 + 25 = 165.", "J’avais **165 cartes** au départ.",
       "Calculer 140 − 25."),
      ("Rejouer le don", "Je pars de 165 et je donne 25.", "Je retire", "165 − 25 = 140.", "Il reste bien 140 : **la réponse est juste**.",
       "Vérifier en refaisant la même addition."),
      ("Un autre don", "Je pars du même départ : 165.", "Je retire", "165 − 30 = 135.", "Il reste **135 cartes**.", "Partir de 140 au lieu de 165.")],
     R_RET, ["140 représente le nombre d’objets qui restent.", "J’ai donné 25 cartes et il m’en reste 140. Combien en avais-je au départ ?",
             "165 cartes au départ.", "La réponse est vérifiée : 165 − 25 = 140.", "135 cartes."]),

    ("Synthèse", "Avant la livraison de livres", 6426, "hard", "Une bibliothèque reçoit 35 livres. Elle en a maintenant 340.",
     [q(340), Q_CALC, Q_FAIS, "Vérifie ta réponse en rejouant la livraison.", "Avec le même départ, combien y aurait-il de livres après une livraison de 40 livres ?"],
     [("Ce que l’on cherche", "Je dessine l’histoire : départ, on reçoit 35, il y en a 340.", "Je dessine",
       "Avant la livraison, il y avait moins de livres.", "On cherche **le nombre de livres avant la livraison** : il est plus petit que 340.",
       "Croire qu’il y avait plus de livres avant."),
      ("Le calcul", "340 est le tout : le départ et les 35 livres reçus.", "Je choisis", "J’enlève ce qui a été livré.",
       "Le calcul est **340 − 35**.", "Écrire 340 + 35 parce qu’on lit « recevoir »."),
      ("Le résultat", "Je pose la soustraction.", "Je calcule", "340 − 35 = 305.", "Il y avait **305 livres** avant la livraison.",
       "Oublier l’échange aux unités : 0 − 5 n’est pas possible sans échanger."),
      ("Rejouer la livraison", "Je pars de 305 et j’ajoute 35.", "J’ajoute", "305 + 35 = 340.", "On retrouve 340 : **la réponse est juste**.",
       "Vérifier en refaisant la même soustraction."),
      ("Une autre livraison", "Je pars du même départ : 305.", "J’ajoute", "305 + 40 = 345.", "Il y aurait **345 livres**.", "Partir de 340 au lieu de 305.")],
     R_AJ, ["On cherche le nombre de livres avant la livraison ; il est plus petit que 340.", "340 − 35.", "305 livres au départ.",
            "La réponse est vérifiée : 305 + 35 = 340.", "345 livres."]),
]

(ICI / "exercices.txt").write_text("".join(exercice(*e) for e in EXOS), encoding="utf-8")
print("ok", len(EXOS))
