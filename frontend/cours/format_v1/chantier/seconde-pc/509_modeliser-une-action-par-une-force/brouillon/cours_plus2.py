import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "cours_511.txt"
t = p.read_text(encoding="utf-8")
B = "\\"
a = ("$$F = 6{,}67 " + B + "times 10^{-11} " + B + "times " + B + "dfrac{1{,}19 " + B + "times 10^{55}}{2{,}25 " + B + "times 10^{22}}$$")
b = ("$$" + B + "dfrac{m_S" + B + ",m_T}{d^2} " + B + "approx 5{,}28 " + B + "times 10^{32}$$\n"
     "$$F = 6{,}67 " + B + "times 10^{-11} " + B + "times 5{,}28 " + B + "times 10^{32}$$")
print("calcul :", t.count(a))
t = t.replace(a, b)
AJOUTS = [
    ("::: definition Diagramme objet-interactions",
     "::: remarque Les actions électriques\n"
     "Un ballon de baudruche frotté sur un pull attire ensuite les cheveux, sans les toucher : c’est une action à distance, d’origine électrique. "
     "Comme l’attraction de la Terre ou celle d’un aimant, elle s’exerce à travers l’air.\n"
     ":::\n\n"),
    ("::: attention Masse et poids",
     "::: exemple Représenter le poids d’un cartable\n"
     "Un cartable de $8{,}0$ kg a pour poids $P = 8{,}0 " + B + "times 9{,}8 " + B + "approx 78$ N. Avec l’échelle $1$ cm pour $20$ N, "
     "on le représente par une flèche verticale, vers le bas, partant du centre de gravité du cartable, de longueur $" + B + "dfrac{78}{20} " + B + "approx 3{,}9$ cm.\n"
     ":::\n\n"),
]
for avant, ajout in AJOUTS:
    n = t.count(avant)
    if n != 1:
        print("PROBLÈME", n, avant)
        continue
    t = t.replace(avant, ajout + avant)
p.write_text(t, encoding="utf-8")
print(len(t))
