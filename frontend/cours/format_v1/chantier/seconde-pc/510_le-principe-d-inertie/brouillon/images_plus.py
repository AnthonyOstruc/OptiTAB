"""Ajoute les schémas supplémentaires des corrigés (consigne du 23/11) dans les brouillons d’exercices."""
import pathlib
D = pathlib.Path(__file__).resolve().parent

# (Id, renumérotations [(ancien, nouveau)] du plus grand au plus petit, insertions [(ancre, n)])
TRAVAIL = {
    "nouveau-1": ([], [("La voiture roule vers l’avant : $\\Delta\\vec{v}$ est opposé à $\\vec{v}$, la norme de la vitesse diminue à chaque instant.\n:::\n", 3)]),
    "nouveau-5": ([(2, 3)], [("$\\overrightarrow{\\mathrm{M_3M_4}}\\,(0{,}15 \\,;\\, 0{,}057)$, donc $\\vec{v}_3\\,(1{,}5 \\,;\\, 0{,}57)$ en m/s.\n:::\n", 2)]),
    "nouveau-8": ([(3, 5)], [("Sur le graphique, la vitesse gagne $2{,}0$ m/s en $2{,}0$ s, soit $0{,}50$ m/s toutes les $0{,}50$ s.\n:::\n", 3),
                             ("la vitesse diminue, de $0{,}50$ m/s toutes les $0{,}50$ s, comme sur le graphique.\n:::\n", 4)]),
    "nouveau-10": ([(3, 4), (2, 3)], [("$10 \\times 3{,}6 = 36$ km/h, une allure normale dans un rond-point.\n:::\n", 2)]),
    "nouveau-11": ([(4, 5), (3, 4)], [("$\\overrightarrow{\\mathrm{M_4M_5}}\\,(1{,}0 \\,;\\, -0{,}3)$ en m, donc $\\vec{v}_4\\,(2{,}0 \\,;\\, -0{,}6)$ en m/s.\n:::\n", 3)]),
}
for nom in ("e510a.txt", "e510b.txt", "e510c.txt"):
    p = D / nom
    blocs = p.read_text(encoding="utf-8").split("\n===\n")
    for k, b in enumerate(blocs):
        for cle, (renum, ins) in TRAVAIL.items():
            if f"Id: {cle}\n" not in b:
                continue
            for a, n in renum:
                assert b.count(f"[IMAGE_{a}]") == 1, (cle, a)
                b = b.replace(f"[IMAGE_{a}]", f"[IMAGE_{n}]")
            for ancre, n in ins:
                assert b.count(ancre) == 1, (cle, ancre[:40])
                b = b.replace(ancre, ancre + f"\n[IMAGE_{n}]\n")
            blocs[k] = b
    p.write_text("\n===\n".join(blocs), encoding="utf-8")
print("ok")
