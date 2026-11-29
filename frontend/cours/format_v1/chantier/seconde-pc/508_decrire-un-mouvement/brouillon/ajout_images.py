import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
POINTS = [
    "::: resultat\nDans le référentiel du bus, A est en mouvement : elle recule à $10$ m/s.",
    "::: resultat\nPar rapport au sol, l’enfant avance à $0{,}20$ m/s dans le sens de sa marche, opposé à celui du tapis.",
    "::: resultat\nLe palet parcourt environ $11$ m avant de s’arrêter",
]
for f in ("exercices.txt", "brouillon/e508a.txt", "brouillon/e508b.txt", "brouillon/e508c.txt"):
    p = ICI / f
    t = p.read_text(encoding="utf-8")
    for a in POINTS:
        if t.count(a) == 1 and ("[IMAGE_3]\n\n" + a) not in t:
            t = t.replace(a, "[IMAGE_3]\n\n" + a)
            print(f, "ajout avant :", a[14:60])
    p.write_text(t, encoding="utf-8")

q = ICI / "figures" / "plan.json"
plan = json.loads(q.read_text(encoding="utf-8"))
for ident, nom in (("nouveau-2", "ex2_cor2"), ("nouveau-7", "ex7_cor2"), ("nouveau-11", "ex11_cor2")):
    if nom not in plan["exercices"][ident]:
        plan["exercices"][ident].append(nom)
plan["alt"]["ex2_cor2"] = "Dans le référentiel du bus, le bus reste fixe ; l’arbre et la personne A reculent de 20 m entre les deux instants"
plan["alt"]["ex7_cor2"] = "Vitesse du tapis 0,80 m/s vers l’avant, vitesse de l’enfant par rapport au tapis 1,0 m/s vers l’arrière : par rapport au sol, 0,20 m/s vers l’arrière"
plan["alt"]["ex11_cor2"] = "Positions mesurées M0 à M5, puis positions prévues jusqu’à l’arrêt à 11,0 m, au-delà de la cible à 10 m"
q.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("plan :", plan["exercices"]["nouveau-2"], plan["exercices"]["nouveau-7"], plan["exercices"]["nouveau-11"])
