# EXEMPLE (utilisé le 2026-11-20 sur la notion 479) : mise à niveau d'un ancien chapitre sans changer ses Id.
# Ajoute une erreur fréquente à chaque question qui n'en a pas (texte écrit à la main dans EF),
# un schéma d'énoncé [IMAGE_1] et un schéma de corrigé [IMAGE_2] par exercice (dictionnaire IMG),
# normalise « ::: attention / Erreur fréquente : » en « ::: attention Erreur fréquente », et réécrit
# figures/correspondance.json. Sans --appliquer : simulation. Adapter D, EF, IMG, ALT pour une autre notion.
"""Mise à niveau du chapitre 479 : une erreur fréquente par question, un schéma d'énoncé et un schéma de corrigé par exercice."""
import io, json, os, re, sys

D = r"c:/Users/SWEELCO-AT/Desktop/SWINDER/OptiTABV2/frontend/cours/format_v1/chantier/premiere-pc/479_absorbance-et-dosage-par-etalonnage"
APPLIQUER = "--appliquer" in sys.argv

EF = {
    "6149": {
        1: "Lire l’absorbance maximale à la place de la longueur d’onde : $\\lambda_{\\max}$ se lit sur l’axe horizontal, sous le sommet de la courbe.",
        2: "Confondre couleur absorbée et couleur perçue : la solution absorbe le vert, mais ce n’est pas la couleur que l’on voit.",
        4: "Régler l’appareil là où la solution absorbe peu : la mesure serait moins sensible et donc moins précise.",
        5: "Répondre « bleue » : on perçoit la couleur complémentaire de la couleur absorbée, ici le jaune.",
    },
    "6150": {
        1: "Oublier un facteur de la loi : $A = \\varepsilon \\times \\ell \\times c$ ; même avec $\\ell = 1{,}00$ cm, on l’écrit dans le calcul.",
        2: "Multiplier l’absorbance par $\\varepsilon$ au lieu de diviser : $c = \\dfrac{A}{\\varepsilon \\times \\ell}$.",
        4: "Donner une unité à l’absorbance : $A$ est sans unité, c’est $\\varepsilon$ qui porte l’unité $\\mathrm{L\\cdot mol^{-1}\\cdot cm^{-1}}$.",
        5: "Oublier de multiplier par le facteur de dilution : la concentration lue est celle de la solution diluée, pas celle de départ.",
    },
    "6151": {
        1: "Inverser le rapport des concentrations : $V_0 = \\dfrac{c \\times V_{\\mathrm{f}}}{c_0}$, toujours plus petit que $V_{\\mathrm{f}}$ puisque $c < c_0$.",
        2: "Oublier les puissances de dix : $c$ est en $10^{-4}$ mol/L et $c_0$ en $10^{-3}$ mol/L ; pour le premier étalon, le rapport vaut un dixième.",
        4: "Faire le blanc avec la solution mère : on le fait avec le solvant seul, sinon toutes les mesures seraient faussées.",
        5: "Penser qu’un seul étalon suffit : il ne permet pas de vérifier que l’absorbance reste proportionnelle à la concentration sur tout le domaine.",
    },
    "6152": {
        1: "Mesurer à une longueur d’onde quelconque : à $\\lambda_{\\max}$, une petite variation de concentration donne la plus grande variation d’absorbance.",
        2: "Conclure à la proportionnalité dès que les points sont alignés : il faut aussi que la droite passe par l’origine.",
        3: "Calculer le coefficient directeur avec un point mal placé : on utilise deux points éloignés de la droite tracée, ou la moyenne des quotients $\\dfrac{A}{c}$.",
        4: "Lire sur le mauvais axe : on part de l’absorbance mesurée, sur l’axe vertical, et on lit la concentration sur l’axe horizontal.",
    },
    "6153": {
        1: "Penser que le blanc sert à régler la longueur d’onde : il annule l’absorbance due à la cuve et au solvant.",
        3: "Garder le même coefficient aux deux longueurs d’onde : $\\varepsilon$ dépend de $\\lambda$.",
        4: "Choisir $480$ nm parce que l’absorbance y est plus faible : on cherche au contraire la mesure la plus sensible, au maximum d’absorption.",
        5: "Diviser l’incertitude par la concentration : l’incertitude relative sur l’absorbance est $\\dfrac{0{,}01}{A}$.",
    },
    "6154": {
        1: "Arrondir trop les quotients : avec un seul chiffre significatif, on ne verrait plus que le dernier quotient s’écarte des autres.",
        2: "Conclure que la loi est fausse : elle est vérifiée, mais seulement pour des solutions assez diluées.",
        4: "Calculer $\\varepsilon$ avec le dernier point : il est hors du domaine de validité de la loi.",
        5: "Mesurer quand même la solution très absorbante en prolongeant la droite : hors du domaine de validité, le résultat serait faux.",
    },
    "6155": {
        1: "Penser que la dilution sert à économiser le bouillon : elle ramène la conductivité dans le domaine de la gamme.",
        2: "Mélanger les unités : on garde la conductivité en mS/cm et la concentration en mmol/L, comme dans le tableau.",
        3: "Multiplier la conductivité par $k$ au lieu de diviser : $c = \\dfrac{\\sigma}{k}$.",
        5: "Confondre les deux concentrations : la concentration en masse s’obtient par $t = c \\times M$.",
    },
    "6156": {
        1: "Penser que l’ordre des listes est sans importance : `c[i]` et `A[i]` doivent décrire le même étalon.",
        3: "Lire la première valeur affichée comme une absorbance : c’est le coefficient $k$, en $\\mathrm{L\\cdot \\mu mol^{-1}}$.",
        4: "Croire qu’un seul étalon donne une droite aussi fiable : une erreur sur ce point fausserait directement $k$.",
        5: "S’inquiéter d’écarts tantôt positifs, tantôt négatifs : c’est normal ; leur petite taille et leur répartition au hasard valident la droite.",
    },
    "6157": {
        1: "Mesurer la solution sans la diluer : son absorbance serait bien trop grande, hors de la gamme et du domaine de validité de la loi.",
        2: "Faire la dilution à l’éprouvette graduée : on utilise une pipette jaugée et une fiole jaugée, bien plus précises.",
        3: "Chercher l’absorbance sur l’axe des concentrations : on part de $A = 0{,}30$ sur l’axe vertical.",
        4: "Oublier le facteur de dilution : l’antiseptique est cent fois plus concentré que la solution mesurée.",
    },
    "6158": {
        1: "Vouloir doser le sérum par spectrophotométrie : il est incolore, son absorbance dans le visible est nulle.",
        2: "Diluer « un peu » au hasard : le facteur de dilution doit être connu exactement pour remonter à la concentration du sérum.",
        3: "Tenir compte de la dilution à ce stade : la conductivité mesurée donne directement la concentration de la solution diluée.",
        4: "Diviser par $50$ au lieu de multiplier : le sérum est plus concentré que la solution diluée.",
    },
    "6159": {
        1: "Dire que la boisson est rouge-orangé parce qu’elle absorbe dans le rouge-orangé : on voit la couleur complémentaire de celle absorbée.",
        3: "Se tromper d’unité : $t = c \\times M$ donne des g/L, ici $3{,}2 \\times 10^{-3}$ g/L, soit $3{,}2$ mg/L.",
        4: "Utiliser la concentration en quantité de matière pour trouver une masse : on multiplie la concentration en masse par le volume.",
        5: "Comparer directement la masse d’une bouteille à $6$ mg : la dose admissible dépend de la masse corporelle, il faut d’abord la calculer.",
    },
    "6160": {
        1: "Penser que la dilution modifie la salinité de l’échantillon : elle ne sert qu’à la mesure, on en tient compte ensuite.",
        2: "Appliquer la loi sans vérifier son domaine : $6{,}0$ mmol/L est bien inférieur à $10$ mmol/L, la loi est applicable.",
        4: "Utiliser la masse molaire du sodium seul : la salinité est exprimée en équivalent chlorure de sodium, $M = 58{,}5$ g/mol.",
        5: "Conclure sans comparer les deux salinités de référence : $35$ et $38$ g/L sont assez différentes pour trancher.",
    },
}

IMG = {   # Id : (schéma d'énoncé, schéma de corrigé, question où placer le corrigé ou None s'il est déjà placé)
    "6149": ("ex1_spectre", "c_cercle", None),
    "6150": ("en2_cuve", "ex2_cor", 2),
    "6151": ("en3_gamme", "ex3_cor", 2),
    "6152": ("ex4_gamme", "ex4_cor", None),
    "6153": ("en5_spectro", "ex5_cor", 3),
    "6154": ("en6_spectro", "ex6_cor", None),
    "6155": ("en7_conductimetre", "ex7_cor", None),
    "6156": ("en8_points", "ex8_cor", 5),
    "6157": ("en9_dilution", "ex9_cor", None),
    "6158": ("en10_conductimetre", "ex10_cor", 3),
    "6159": ("ex11_spectre", "ex11_cor", 2),
    "6160": ("en12_dilution", "ex12_cor", 2),
}

ALT = {
    "en2_cuve": "Spectrophotomètre : lampe, sélection de la longueur d’onde 525 nm, cuve de largeur 1,00 cm traversée par la lumière d’intensité I0 puis I, détecteur et affichage de l’absorbance",
    "ex2_cor": "Droite A = ε ℓ c : la concentration 2,0 × 10 puissance −4 mol/L donne A = 0,46 ; A = 0,69 correspond à c = 3,0 × 10 puissance −4 mol/L",
    "en3_gamme": "Solution mère et quatre fioles jaugées de 50,0 mL, de plus en plus colorées, pour des étalons à 1,0 ; 2,0 ; 4,0 et 6,0 × 10 puissance −4 mol/L",
    "ex3_cor": "Volumes de solution mère à prélever : 5,0 ; 10,0 ; 20,0 et 30,0 mL",
    "en5_spectro": "Spectrophotomètre réglé sur 430 ou 480 nm, cuve de largeur 1,00 cm",
    "ex5_cor": "Spectre de la tartrazine : absorbance 0,54 au maximum, à 430 nm, et seulement 0,12 à 480 nm",
    "en6_spectro": "Spectrophotomètre à longueur d’onde fixée, cuve de largeur 1,00 cm",
    "en7_conductimetre": "Cellule de conductimétrie plongée dans la solution, reliée à un conductimètre qui affiche 0,440 mS/cm",
    "en8_points": "Les cinq points de la gamme de tartrazine, absorbance en fonction de la concentration en micromoles par litre",
    "ex8_cor": "Écarts entre les absorbances mesurées et la droite : tous inférieurs à 0,005, tantôt positifs, tantôt négatifs",
    "en9_dilution": "Démarche : antiseptique annoncé à 10 g/L, dilution au centième, mesure de l’absorbance à 450 nm",
    "en10_conductimetre": "Cellule de conductimétrie reliée à un conductimètre qui affiche 0,387 mS/cm",
    "ex10_cor": "Droite d’étalonnage de la conductivité : σ = 0,387 mS/cm correspond à c = 3,08 mmol/L",
    "ex11_cor": "Spectre de la boisson : A = 0,52 à 630 nm, d’où c = 4,0 × 10 puissance −6 mol/L",
    "en12_dilution": "Démarche : eau de mer, dilution au centième, mesure de la conductivité à 25 °C",
    "ex12_cor": "Droite d’étalonnage de la conductivité : σ = 0,755 mS/cm correspond à c = 6,0 mmol/L",
}


def traiter(bloc, ident):
    # format actuel : « ::: attention Erreur fréquente » puis le texte, commençant par une majuscule
    bloc = re.sub(r"::: attention\nErreur fréquente : (.)", lambda m_: "::: attention Erreur fréquente\n" + m_.group(1).upper(), bloc)
    en_, reste = bloc.split("Étapes:", 1)
    et, sol = reste.split("Solution:", 1)
    img_en, img_cor, q_cor = IMG[ident]
    # 1. renuméroter un éventuel [IMAGE_1] déjà dans les étapes
    if "[IMAGE_1]" in et and "[IMAGE_1]" not in en_:
        assert q_cor is None, ident
        et = et.replace("[IMAGE_1]", "[IMAGE_2]")
    # 2. schéma d'énoncé (sauf s'il y est déjà)
    if "[IMAGE_1]" not in en_:
        m = re.search(r"^1\. ", en_, re.M)
        en_ = en_[:m.start()] + "[IMAGE_1]\n\n" + en_[m.start():]
    # 3. sections des questions : erreur fréquente et schéma de corrigé
    morceaux = re.split(r"(^## Question \d+ : .*$)", et, flags=re.M)
    sortie = morceaux[0]
    for i in range(1, len(morceaux), 2):
        titre, corps = morceaux[i], morceaux[i + 1]
        q = int(re.search(r"Question (\d+)", titre).group(1))
        if q_cor == q:
            k = corps.index("::: resultat")
            corps = corps[:k] + "[IMAGE_2]\n\n" + corps[k:]
        if q in EF.get(ident, {}):
            assert "Erreur fréquente" not in corps, (ident, q)
            fin_res = corps.index(":::", corps.index("::: resultat") + 12) + 3
            corps = corps[:fin_res] + "\n\n::: attention Erreur fréquente\n" + EF[ident][q] + "\n:::" + corps[fin_res:]
        assert "Erreur fréquente" in corps, (ident, q, "sans EF")
        sortie += titre + corps
    assert sortie.count("[IMAGE_2]") == 1, (ident, sortie.count("[IMAGE_2]"))
    return en_ + "Étapes:" + sortie + "Solution:" + sol


t = io.open(os.path.join(D, "exercices.txt"), encoding="utf-8").read()
blocs = t.split("\n===\n")
nouveaux = []
for b in blocs:
    m = re.search(r"^Id: (\d+)", b, re.M)
    nouveaux.append(traiter(b, m.group(1)) if m else b)
t2 = "\n===\n".join(nouveaux)
assert t2.count("::: attention Erreur fréquente") == 60, t2.count("::: attention Erreur fréquente")
assert t2.count("[IMAGE_1]") == 12 and t2.count("[IMAGE_2]") == 12

corr = json.load(io.open(os.path.join(D, "figures", "correspondance.json"), encoding="utf-8"))
anciens = {}
for ident, d in corr["exercices"].items():
    for v in d.values():
        anciens[v["fichier"]] = v["alt"]
ex = {}
for ident, (a, b, _) in IMG.items():
    ex[ident] = {}
    for k, nom in (("1", a), ("2", b)):
        fichier = nom + ".png"
        alt = ALT.get(nom) or anciens.get(fichier)
        assert alt, nom
        assert os.path.exists(os.path.join(D, "figures", "images", fichier)), fichier
        ex[ident][k] = {"fichier": fichier, "alt": alt}
corr["exercices"] = ex
print("EF :", t2.count("::: attention Erreur fréquente"), "| images :", t2.count("[IMAGE_1]"), t2.count("[IMAGE_2]"))
if APPLIQUER:
    io.open(os.path.join(D, "exercices.txt"), "w", encoding="utf-8").write(t2)
    json.dump(corr, io.open(os.path.join(D, "figures", "correspondance.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("écrit")
else:
    print("simulation : rien n'a été écrit")
