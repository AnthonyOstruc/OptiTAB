import pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "cours_509.txt"
t = p.read_text(encoding="utf-8")
AJOUTS = [
 ("::: propriete Propriétés des isotopes",
  "::: exemple Les isotopes de l’hydrogène\n"
  "L’hydrogène ${}^{1}_{1}\\text{H}$, dont le noyau est un simple proton, représente presque tout l’hydrogène naturel. Le deutérium ${}^{2}_{1}\\text{H}$ possède en plus un neutron : l’eau formée avec du deutérium s’appelle l’« eau lourde ». Le tritium ${}^{3}_{1}\\text{H}$, avec deux neutrons, est radioactif et très rare dans la nature. Ces trois noyaux ont un seul proton : ce sont trois isotopes de l’élément hydrogène.\n"
  ":::\n\n"),
 ("::: remarque La radioactivité",
  "::: exemple Une désintégration avec émission d’un électron\n"
  "Le strontium 90, présent dans certains déchets radioactifs, se désintègre en émettant un électron ${}^{0}_{-1}\\text{e}$. Pour le noyau formé : $90 = A + 0$, donc $A = 90$ ; $38 = Z + (-1)$, donc $Z = 39$ : c’est l’yttrium.\n"
  "$$ {}^{90}_{38}\\text{Sr} \\rightarrow {}^{90}_{39}\\text{Y} + {}^{0}_{-1}\\text{e} $$\n"
  "Le nombre de charge augmente d’une unité : un neutron du noyau s’est transformé en proton.\n"
  ":::\n\n"),
 ("### 2. La fusion",
  "::: remarque Sans contrôle, la réaction s’emballe\n"
  "Si l’on retirait les barres de contrôle, chaque fission provoquerait plusieurs fissions : leur nombre doublerait ou triplerait à chaque étape et la puissance augmenterait sans limite. Le pilotage d’un réacteur consiste donc à enfoncer ou à remonter les barres de contrôle pour garder une réaction en chaîne stable.\n"
  ":::\n\n"),
 ("::: propriete Le Soleil",
  "::: methode Comparer deux énergies\n"
  "1. **Écrire** les deux énergies dans la même unité, le joule.\n"
  "2. **Calculer** le quotient de la plus grande par la plus petite.\n"
  "3. **Donner** un ordre de grandeur et conclure par une phrase : « … fois plus d’énergie ».\n"
  ":::\n\n"),
 ("::: remarque Avantages et inconvénients",
  "::: remarque Le trajet de l’énergie dans une centrale\n"
  "- Dans le **réacteur**, les fissions chauffent l’eau du circuit primaire, maintenue sous pression pour rester liquide.\n"
  "- Dans le **générateur de vapeur**, cette eau très chaude cède de l’énergie à l’eau d’un second circuit, qui se vaporise.\n"
  "- La vapeur fait tourner la **turbine**, qui entraîne l’**alternateur** : celui-ci produit l’électricité.\n"
  "- À la sortie de la turbine, la vapeur est refroidie et redevient liquide dans le **condenseur**, grâce à l’eau d’un fleuve, de la mer ou d’une tour de refroidissement.\n"
  ":::\n\n"),
 ("::: attention Les noyaux d’une transformation chimique",
  "::: exemple Lire une écriture symbolique\n"
  "L’écriture ${}^{3}_{1}\\text{H} \\rightarrow {}^{3}_{2}\\text{He} + {}^{0}_{-1}\\text{e}$ comporte des nombres $A$ et $Z$ et transforme l’hydrogène en hélium : c’est une transformation nucléaire. L’écriture $\\mathrm{CH_4 + 2\\,O_2 \\rightarrow CO_2 + 2\\,H_2O}$ conserve les éléments C, H et O : c’est une transformation chimique.\n"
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
