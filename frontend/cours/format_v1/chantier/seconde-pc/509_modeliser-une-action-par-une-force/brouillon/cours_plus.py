import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / "cours_511.txt"
t = p.read_text(encoding="utf-8")
B = "\\"
# 1. calcul Soleil–Terre découpé (largeur pour le téléphone)
a = ("$$F = 6{,}67 " + B + "times 10^{-11} " + B + "times " + B + "dfrac{1{,}99 " + B + "times 10^{30} " + B + "times 5{,}97 "
     + B + "times 10^{24}}{(1{,}50 " + B + "times 10^{11})^2}$$\n$$F " + B + "approx 3{,}5 " + B + "times 10^{22} " + B + "text{ N}$$")
b = ("Produit des masses :\n$$m_S" + B + ",m_T " + B + "approx 1{,}19 " + B + "times 10^{55}$$\n"
     "Carré de la distance :\n$$d^2 = 2{,}25 " + B + "times 10^{22}$$\n"
     "$$F = 6{,}67 " + B + "times 10^{-11} " + B + "times " + B + "dfrac{1{,}19 " + B + "times 10^{55}}{2{,}25 " + B + "times 10^{22}}$$\n"
     "$$F " + B + "approx 3{,}5 " + B + "times 10^{22} " + B + "text{ N}$$")
print("calcul :", t.count(a))
t = t.replace(a, b)

AJOUTS = [
    ("::: attention Ce qui n’agit pas sur le système",
     "::: exemple Un cerf-volant\n"
     "Système : le cerf-volant. Il touche le fil et l’air : le fil le retient (contact), le vent le pousse et le soulève (contact). "
     "La Terre l’attire (à distance). Son diagramme objet-interactions compte donc trois objets : deux traits pleins (fil, air) et des tirets (Terre).\n"
     ":::\n\n"),
    ("::: methode Représenter une force",
     "::: remarque Quelques ordres de grandeur\n"
     "Le poids d’une pomme vaut environ $1$ N ; un adulte qui pousse une voiture exerce quelques centaines de newtons ; "
     "les moteurs d’une grosse fusée exercent plusieurs millions de newtons au décollage.\n"
     ":::\n\n"
     "::: remarque Une action répartie\n"
     "La table touche le livre sur toute sa face inférieure : son action est répartie sur une surface. "
     "On la modélise par une seule force, appliquée au centre de la surface de contact.\n"
     ":::\n\n"),
    ("::: attention Deux forces qui ne se compensent pas",
     "::: exemple La pomme attire aussi la Terre\n"
     "La Terre attire une pomme avec une force d’environ $1$ N. D’après le principe des actions réciproques, la pomme attire la Terre "
     "avec une force de $1$ N, dirigée vers la pomme. La Terre étant immensément plus massive, cette force ne modifie pas son mouvement "
     "de façon mesurable, alors qu’elle suffit à faire tomber la pomme.\n"
     ":::\n\n"),
    ("::: attention Distance entre les centres",
     "::: remarque Une force très faible entre objets ordinaires\n"
     "Deux personnes de $70$ kg distantes de $1$ m s’attirent avec une force d’environ "
     "$6{,}67 " + B + "times 10^{-11} " + B + "times 70 " + B + "times 70 " + B + "approx 3 " + B + "times 10^{-7}$ N : "
     "c’est beaucoup trop faible pour être ressenti. L’interaction gravitationnelle ne devient importante que si l’une des masses est énorme, comme celle d’une planète.\n"
     ":::\n\n"),
    ("::: attention Masse et poids",
     "::: remarque Mesurer un poids\n"
     "On mesure un poids avec un **dynamomètre** : un ressort qui s’allonge d’autant plus que la force qui le tire est grande, "
     "gradué en newtons. Une balance, elle, est réglée pour afficher une masse en kilogrammes.\n"
     ":::\n\n"),
    ("::: remarque Sur un support incliné",
     "::: attention Poids et action du support ne sont pas réciproques\n"
     "Le poids du livre est exercé par la Terre, l’action $" + B + "vec{R}$ par la table : ce ne sont pas les deux forces d’une même interaction. "
     "La force réciproque de $" + B + "vec{R}$ est la force exercée par le livre sur la table, appliquée à la table ; "
     "celle du poids est la force exercée par le livre sur la Terre.\n"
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
