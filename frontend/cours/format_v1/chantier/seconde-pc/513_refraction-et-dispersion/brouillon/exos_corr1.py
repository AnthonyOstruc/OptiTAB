import json
import pathlib

D = pathlib.Path(__file__).resolve().parent
TACHES = {
 "e513a.txt": [
  ("L’angle avec la normale et l’angle avec la surface s’ajoutent pour faire un angle droit.",
   "L’angle avec la normale et l’angle avec la surface s’ajoutent pour faire un angle droit : $35° + 55° = 90°$."),
  ("La surface de séparation entre deux milieux transparents est un dioptre.",
   "La surface de séparation entre deux milieux transparents est un dioptre. Le plan qui contient le rayon incident et la normale est le plan d’incidence."),
  ("Dans l’eau, la lumière se propage à environ $2{,}26 \\times 10^{8}$ m/s.\n:::",
   "Dans l’eau, la lumière se propage à environ $2{,}26 \\times 10^{8}$ m/s, soit environ les trois quarts de sa vitesse dans le vide.\n:::"),
  ("Sous incidence normale, le rayon traverse sans être dévié.\n:::",
   "Sous incidence normale, le rayon traverse sans être dévié : c’est le cas d’un rayon qui tombe verticalement dans l’eau.\n:::"),
 ],
 "e513b.txt": [
  ("::: resultat\nLe faisceau arrive perpendiculairement à la face courbe : il n’est pas dévié, ce qui permet de lire $i_2$ sur le disque.\n:::",
   "[IMAGE_2]\n\n::: resultat\nLe faisceau arrive perpendiculairement à la face courbe : il n’est pas dévié, ce qui permet de lire $i_2$ sur le disque.\n:::"),
  ("La droite passe par l’origine : $\\sin i_2$ est proportionnel à $\\sin i_1$.\n:::\n\n[IMAGE_2]",
   "La droite passe par l’origine : $\\sin i_2$ est proportionnel à $\\sin i_1$.\n:::\n\n[IMAGE_3]"),
  ("Il fait $41{,}7°$ avec la normale, plus que les $30°$ du rayon incident.",
   "Il fait $41{,}7°$ avec la normale, plus que les $30°$ du rayon incident : on le trace avec un rapporteur centré sur le point d’incidence."),
 ],
 "e513c.txt": [
  ("$i_2 \\approx 56{,}5°$ : le rayon s’écarte de la normale.", "$i_2 \\approx 56{,}4°$ : le rayon s’écarte de la normale."),
  ("Dans l’air, le rayon fait un angle d’environ $56{,}5°$ avec la normale.", "Dans l’air, le rayon fait un angle d’environ $56{,}4°$ avec la normale."),
  ("2. $i_2 \\approx 56{,}5°$.", "2. $i_2 \\approx 56{,}4°$."),
  ("`asin` renvoie un angle en radians ; `degrees` le reconvertit en degrés pour l’affichage.",
   "`asin` renvoie un angle en radians ; `degrees` le reconvertit en degrés pour l’affichage. Un angle de $180°$ vaut $\\pi$ radians."),
  ("Du plus rapide au plus lent : air, eau, verre.", "Du plus rapide au plus lent : air, eau, verre ; c’est aussi l’ordre des indices croissants."),
 ],
}
for nom, remp in TACHES.items():
    p = D / nom
    s = p.read_text(encoding="utf-8")
    for a, b in remp:
        assert s.count(a) == 1, (nom, a[:60])
        s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")
plan = D.parent / "figures" / "plan.json"
d = json.loads(plan.read_text(encoding="utf-8"))
d["exercices"]["nouveau-7"] = ["en7_mesures", "ex7_cor2", "ex7_cor"]
d["alt"]["ex7_cor2"] = "Le faisceau réfracté suit un rayon du demi-cercle et arrive perpendiculairement à la face courbe, sans être dévié"
plan.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok")
