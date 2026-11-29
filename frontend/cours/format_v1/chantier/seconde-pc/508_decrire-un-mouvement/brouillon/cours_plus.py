import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_510.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 ("::: attention Un point n’est pas toujours suffisant",
  "::: exemple La Lune modélisée par un point\n"
  "La Lune a un diamètre d’environ $3\\,500$ km ; elle parcourt autour de la Terre une orbite d’environ $2{,}4$ millions de kilomètres. Son diamètre est près de $700$ fois plus petit que la longueur de son orbite : pour décrire son mouvement autour de la Terre, on peut la modéliser par son centre.\n"
  ":::\n\n"),
 ("::: methode Choisir un référentiel",
  "::: remarque Le Soleil « se lève »\n"
  "Dans le référentiel terrestre, le Soleil semble se lever à l’est et se coucher à l’ouest. Dans le référentiel héliocentrique, c’est la Terre qui tourne sur elle-même et autour du Soleil. Les deux descriptions sont justes : elles correspondent simplement à deux référentiels différents.\n"
  ":::\n\n"),
 ("## IV. La vitesse",
  "::: exemple Reconnaître un mouvement ralenti\n"
  "Sur la chronophotographie d’une luge qui s’arrête en bas d’une piste, les écarts entre positions successives valent $3{,}0$ cm, $2{,}5$ cm, $2{,}0$ cm puis $1{,}5$ cm, sur une droite. Les écarts diminuent régulièrement : le mouvement est rectiligne ralenti, et la vitesse diminue de la même quantité à chaque intervalle de temps.\n"
  ":::\n\n"),
 ("::: attention Vitesse moyenne et vitesse à un instant",
  "::: methode Calculer une vitesse moyenne\n"
  "1. **Convertir** la distance en mètres et la durée en secondes.\n"
  "2. **Calculer** $v = \\dfrac{d}{\\Delta t}$.\n"
  "3. **Convertir** si besoin en km/h en multipliant par $3{,}6$, et vérifier l’ordre de grandeur.\n"
  ":::\n\n"
  "::: exemple Un escargot\n"
  "Un escargot parcourt $5{,}0$ m en $1$ h, soit $3\\,600$ s.\n"
  "$$v = \\dfrac{5{,}0}{3\\,600} \\approx 1{,}4 \\times 10^{-3} \\text{ m/s}$$\n"
  "soit $5{,}0 \\times 10^{-3}$ km/h : l’ordre de grandeur, très faible, est bien celui d’un escargot.\n"
  ":::\n\n"),
 ("::: methode Construire un vecteur vitesse",
  "::: remarque Une approximation\n"
  "Le vecteur $\\dfrac{\\overrightarrow{\\mathrm{M_{i}M_{i+1}}}}{\\Delta t}$ est une vitesse moyenne entre deux positions voisines. Plus la durée $\\Delta t$ est courte, plus $\\mathrm{M_{i+1}}$ est proche de $\\mathrm{M_i}$ et plus ce vecteur est proche du vrai vecteur vitesse au point $\\mathrm{M_i}$, tangent à la trajectoire.\n"
  ":::\n\n"),
 ("::: attention Vitesse constante et vecteur constant",
  "::: exemple Une balle lancée vers le haut\n"
  "Une balle lancée verticalement vers le haut monte en ralentissant, s’arrête un instant au sommet, puis redescend en accélérant. Son vecteur vitesse reste vertical, mais sa norme diminue puis augmente, et son sens s’inverse au sommet : le mouvement est rectiligne, mais non uniforme.\n"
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
