import pathlib
D = pathlib.Path(__file__).resolve().parent
R = {
 "nouveau-1": ["Deux forces se compensent si elles ont même direction, des sens opposés et la même norme.",
               "Forces qui se compensent : immobile ou mouvement rectiligne uniforme.",
               "$\\Delta\\vec{v}$ a le sens de la somme des forces, pas forcément celui du mouvement."],
 "nouveau-2": ["Positions alignées et également espacées : mouvement rectiligne uniforme.",
               "Mouvement rectiligne uniforme $\\Rightarrow$ les forces se compensent.",
               "Un objet s’arrête à cause des frottements, pas parce que son élan s’épuise."],
 "nouveau-3": ["Aucune force : la somme est nulle, le vecteur vitesse ne change pas.",
               "Il ne faut pas de force pour avancer, seulement pour changer de vitesse.",
               "$m\\,\\Delta v \\approx F \\times \\Delta t$ : une grande masse change peu de vitesse."],
 "nouveau-4": ["Somme de deux forces : méthode de la chaîne, on additionne des vecteurs.",
               "Les normes ne s’ajoutent que pour des forces de même direction et de même sens.",
               "À vitesse constante en ligne droite, toutes les forces mises bout à bout forment une chaîne fermée."],
 "nouveau-5": ["$\\vec{v}_i = \\dfrac{\\overrightarrow{\\mathrm{M_{i}M_{i+1}}}}{\\Delta t}$ et $\\Delta\\vec{v} = \\vec{v}_{i+1} - \\vec{v}_i$, calculés coordonnée par coordonnée.",
               "$\\Delta\\vec{v}$ a la direction et le sens de $\\sum\\vec{F}$.",
               "Sans force horizontale, la vitesse horizontale ne change pas."],
 "nouveau-6": ["En chute libre, seul le poids agit : $\\Delta\\vec{v}$ est vertical, vers le bas.",
               "$\\Delta v \\approx g\\,\\Delta t$ à chaque intervalle, quelle que soit la masse.",
               "Calculer avec les valeurs non arrondies pour comparer des écarts."],
 "nouveau-7": ["Courbe $v(t)$ horizontale (trajectoire droite) : forces qui se compensent.",
               "Vitesse qui augmente : somme dans le sens du mouvement ; vitesse qui diminue : somme opposée.",
               "La force de l’air augmente avec la vitesse jusqu’à compenser le poids."],
 "nouveau-8": ["Vitesse constante : $T = P$, même si la cabine monte.",
               "$T > P$ : la vitesse vers le haut augmente ; $T < P$ : elle diminue.",
               "$\\Delta v \\approx \\dfrac{\\sum F \\times \\Delta t}{m}$ se lit aussi sur la pente de $v(t)$."],
 "nouveau-9": ["Vitesse : déplacement divisé par $\\Delta t$ ; $n$ positions donnent $n - 1$ vitesses.",
               "$\\Delta v$ constant : la vitesse varie régulièrement, les points $(t \\,;\\, v)$ sont alignés.",
               "$m\\,\\dfrac{\\Delta v}{\\Delta t} \\approx \\sum F$ permet de retrouver le poids."],
 "nouveau-10": ["Vitesse constante sur un cercle : mouvement non rectiligne, les forces ne se compensent pas.",
                "$\\Delta\\vec{v}$ et $\\sum\\vec{F}$ sont dirigés vers le centre du virage.",
                "Sans force, le système part en ligne droite, selon la tangente."],
 "nouveau-11": ["Après le lancer, seule l’attraction de l’astre agit (pas d’air sur la Lune).",
                "Construire $\\Delta\\vec{v}$ avec les deux vecteurs tracés depuis le même point.",
                "En chute libre, $\\dfrac{\\Delta v}{\\Delta t} \\approx g$ : on peut mesurer la pesanteur."],
 "nouveau-12": ["Vitesse constante : la force motrice compense exactement les frottements.",
                "Une échelle par schéma, adaptée à la taille des forces.",
                "Pied levé : $\\sum\\vec{F} = \\vec{f}$, la voiture ralentit ; force motrice plus grande : elle accélère."],
}
for nom in ("e510a.txt", "e510b.txt", "e510c.txt"):
    p = D / nom
    blocs = p.read_text(encoding="utf-8").split("\n===\n")
    sortie = []
    for b in blocs:
        for cle, lignes in R.items():
            if f"Id: {cle}\n" in b:
                assert "::: retenir" not in b and b.count("\nSolution:\n") == 1, cle
                b = b.replace("\nSolution:\n", "\n::: retenir\n" + "\n".join(f"- {l}" for l in lignes) + "\n:::\n\nSolution:\n")
        sortie.append(b)
    p.write_text("\n===\n".join(sortie), encoding="utf-8")
print("ok")
