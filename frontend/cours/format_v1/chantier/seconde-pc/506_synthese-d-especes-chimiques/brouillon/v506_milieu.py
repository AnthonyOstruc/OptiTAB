TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig506", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def composition(formule):
    tot = {}
    for el, n in re_.findall(r"([A-Z][a-z]?)(\d*)", formule):
        tot[el] = tot.get(el, 0) + int(n or 1)
    return tot


def somme(formules):
    tot = {}
    for f in formules:
        for el, n in composition(f).items():
            tot[el] = tot.get(el, 0) + n
    return tot


# ---------------------------------------------------------------- équations (nombres stœchiométriques tous égaux à 1)
EQUATIONS = {
    "acétate d'éthyle (cours)": (["C2H4O2", "C2H6O"], ["C4H8O2", "H2O"]),
    "acétate d'isoamyle (ex8)": (["C2H4O2", "C5H12O"], ["C7H14O2", "H2O"]),
    "aspirine (ex10)": (["C7H6O3", "C4H6O3"], ["C9H8O4", "C2H4O2"]),
    "éthanoate de benzyle (ex12)": (["C2H4O2", "C7H8O"], ["C9H10O2", "H2O"]),
}
for nom, (cr, cp) in EQUATIONS.items():
    ok(somme(cr) == somme(cp), f"équation {nom} ajustée : {somme(cr)} / {somme(cp)}")
TEXTES = [
    (COURS, "C_2H_4O_2 + C_2H_6O \\rightarrow"), (COURS, "C_4H_8O_2 + H_2O"),
    (EXOS, "C_2H_4O_2 + C_5H_{12}O \\rightarrow"), (EXOS, "C_7H_{14}O_2 + H_2O"),
    (EXOS, "C_7H_6O_3 + C_4H_6O_3 \\rightarrow"), (EXOS, "C_9H_8O_4 + C_2H_4O_2"),
    (EXOS, "C_2H_4O_2 + C_7H_8O \\rightarrow"), (EXOS, "C_9H_{10}O_2 + H_2O"),
    (EXOS, "\\mathrm{C_7H_{14}O_2}"), (EXOS, "\\mathrm{C_5H_{12}O}"), (EXOS, "\\mathrm{C_9H_8O_4}"),
    (EXOS, "\\mathrm{C_7H_6O_3}"), (EXOS, "\\mathrm{C_4H_6O_3}"), (EXOS, "\\mathrm{C_9H_{10}O_2}"), (EXOS, "\\mathrm{C_7H_8O}"),
]
for t_, m_ in TEXTES:
    ok(m_ in t_, f"formule écrite : {m_}")
# décomptes écrits dans les corrigés
ok(2 + 5 == 7 and 4 + 12 == 14 + 2 == 16 and 2 + 1 == 3, "ex8 décompte")
ok("Hydrogène : $4 + 12 = 16$ et $14 + 2 = 16$" in EXOS, "ex8 décompte écrit")
ok(7 + 4 == 9 + 2 == 11 and 6 + 6 == 8 + 4 == 12 and 3 + 3 == 4 + 2 == 6, "ex10 décompte")
ok("Carbone : $7 + 4 = 11$ et $9 + 2 = 11$" in EXOS, "ex10 décompte écrit")
ok(2 + 7 == 9 and 4 + 8 == 10 + 2 == 12, "ex12 décompte")
ok("hydrogène : $4 + 8 = 12 = 10 + 2$" in EXOS, "ex12 décompte écrit")

# ---------------------------------------------------------------- montage à reflux : rigueur du dessin
for frac in (0.5, 0.75):
    h = FM.hauteur_remplissage(frac)
    egal(h * h * (3 - h) / 4, frac, 4, f"remplissage {frac} : fraction du volume de la sphère")
egal(FM.niveau_ballon(0.5), FM.BY, 4, "ballon à moitié : niveau au centre de la sphère")
ok(FM.niveau_ballon(0.75) > FM.BY, "ballon aux trois quarts : niveau au-dessus du centre")
ok(FM.Y_ENTREE < FM.Y_SORTIE, "tubulure d'entrée sous la tubulure de sortie")
bon, faux = FM.fleches_eau(True), FM.fleches_eau(False)
ok(f"(1.4,{FM.Y_ENTREE}) -- (0.98,{FM.Y_ENTREE})" in bon, "montage correct : l'eau entre par le bas")
ok(f"(0.98,{FM.Y_SORTIE}) -- (1.4,{FM.Y_SORTIE})" in bon, "montage correct : l'eau sort par le haut")
ok(f"(1.4,{FM.Y_SORTIE}) -- (0.98,{FM.Y_SORTIE})" in faux, "montage fautif : l'eau entre par le haut")
BOUCHON = "fill=otInk!55,draw=otInk!80"
PONCE = "\\fill[otInk!65]"
for nom in ("c_reflux", "en3_reflux", "ex3_cor", "ex12_cor"):
    ok(BOUCHON not in FM.FIGURES[nom], f"{nom} : haut du réfrigérant ouvert")
    ok(PONCE in FM.FIGURES[nom], f"{nom} : pierre ponce dessinée")
    ok(bon in FM.FIGURES[nom] or nom == "en3_reflux", f"{nom} : eau dans le bon sens")
ok(BOUCHON in FM.FIGURES["en12_montage"] and PONCE not in FM.FIGURES["en12_montage"] and faux in FM.FIGURES["en12_montage"],
   "en12 : bouchon, pas de pierre ponce, eau à l'envers")
ok(f"rectangle (1,{FM.niveau_ballon(0.75):.3f})" in FM.FIGURES["en12_montage"], "en12 : ballon rempli aux trois quarts")
ok(f"rectangle (1,{FM.niveau_ballon(0.5):.3f})" in FM.FIGURES["ex12_cor"], "ex12 corrigé : ballon rempli à moitié")
ok("rempli aux trois quarts" in EXOS and "trois erreurs" in EXOS, "ex12 : texte cohérent avec le schéma")
ok("haut ouvert" in FM.FIGURES["c_reflux"] and "entrée d’eau" in FM.FIGURES["c_reflux"], "c_reflux légendé")

# ---------------------------------------------------------------- CCM : cuve du cours
cuve = FM.FIGURES["c_ccm"]
ok("rectangle (3.17,0.45)" in cuve and "(1.0,0.75) -- (2.2,0.75)" in cuve, "cuve : éluant à 0,45 et ligne de dépôt à 0,75")
ok(0.45 < 0.75, "cuve : ligne de dépôt au-dessus de l'éluant")
ok(all(h < 2.7 for h in (1.45, 1.2, 2.05)), "cuve : taches sous le front")

# ---------------------------------------------------------------- exercice 4
D4 = FM.CCM4["front"]
ok(FM.CCM4["depots"] == [[1.8], [1.8, 3.9], [0.9, 3.9, 5.1], [3.9]], "ex4 taches")
ok(all(h < D4 for d_ in FM.CCM4["depots"] for h in d_), "ex4 taches sous le front")
for v in ("$6{,}0$ cm", "$0{,}9$ cm", "$1{,}8$ cm", "$3{,}9$ cm", "$5{,}1$ cm"):
    ok(v in EXOS, f"ex4 valeur écrite {v}")
egal(3.9 / D4, 0.65, 2, "ex4 Rf de P")
ok(len(FM.CCM4["depots"][2]) == 3 and len(FM.CCM4["depots"][1]) == 2, "ex4 : 3 taches pour l'huile, 2 pour le produit")

# ---------------------------------------------------------------- exercice 5
egal(FM.TACHES5[0] / FM.FRONT5, FM.REF5["menthol"], 2, "ex5 Rf1 = menthol")
egal(FM.TACHES5[1] / FM.FRONT5, FM.REF5["menthone"], 2, "ex5 Rf2 = menthone")
egal(FM.REF5["acétate de menthyle"] * FM.FRONT5, 4.0, 1, "ex5 distance de l'acétate")
ok("$D = 5{,}0$ cm, $d_1 = 1{,}5$ cm et $d_2 = 2{,}8$ cm" in EXOS, "ex5 mesures écrites")
ok(FM.FRONT5 / FM.TACHES5[0] > 1, "ex5 : D/d supérieur à 1")

# ---------------------------------------------------------------- exercice 9 (Python)
egal(FM.TACHE9 / FM.FRONT9, 0.45, 2, "ex9 Rf")
egal(FM.FRONT9 / FM.TACHE9, 2.2, 1, "ex9 inverse")
ok(FM.REF9 == {"coumarine": 0.70, "vanilline": 0.45, "éthylvanilline": 0.55}, "ex9 références du schéma = programme")
vals = sorted(FM.REF9.values())
egal(min(b_ - a_ for a_, b_ in zip(vals, vals[1:])), 0.10, 2, "ex9 écart minimal entre références")
egal(2.6 / 6.0, 0.43, 2, "ex9 d = 2,6")
egal(2.8 / 6.0, 0.47, 2, "ex9 d = 2,8")
p9 = [b_ for b_ in BLOCS_PYTHON if "ref = {" in b_][0]
ok(lance(p9) == "vanilline 0.45", "ex9 sortie")
ok("```console\nvanilline 0.45\n```" in EXOS, "ex9 console")
ok(lance(p9.replace("d = 2.7", "d = 4.2")) == "coumarine 0.7", "ex9 d = 4.2")
ok("```console\ncoumarine 0.7\n```" in EXOS, "ex9 console d = 4.2")
ok(lance(p9.replace("d = 2.7", "d = 3.0")) == "", "ex9 d = 3.0 : rien")
egal(abs(0.45 - 0.50), 0.05, 2, "ex9 écart vanilline")
egal(abs(0.55 - 0.50), 0.05, 2, "ex9 écart éthylvanilline")
egal(abs(0.70 - 0.45), 0.25, 2, "ex9 écart coumarine")
egal(abs(0.55 - 0.45), 0.10, 2, "ex9 écart éthylvanilline (2,7)")

# ---------------------------------------------------------------- exercice 11
ok(FM.CCM11["depots"] == [[1.2, 2.7, 4.4], [2.7], [2.7]] and FM.CCM11["front"] == 6.0, "ex11 taches")
egal(2.7 / 6.0, 0.45, 2, "ex11 Rf vanilline")
egal(2.7 / 6.0, FM.REF9["vanilline"], 2, "ex11 cohérent avec ex9")
egal(1000 / 15, 67, 0, "ex11 rapport des prix")
ok("$82$ °C" in EXOS and FM.TABLE_TF["vanilline"] == 82, "ex11 température de fusion")

# ---------------------------------------------------------------- cours : rapports frontaux et programme
egal(3.2 / 8.0, 0.40, 2, "cours Rf 3,2 / 8,0")
egal(5.6 / 8.0, 0.70, 2, "cours Rf 5,6 / 8,0")
pc = [b_ for b_ in BLOCS_PYTHON if "taches = [3.2, 5.6]" in b_][0]
ok(lance(pc) == "0.4\n0.7", "programme du cours")
ok("```console\n0.4\n0.7\n```" in COURS, "console du cours")

# ---------------------------------------------------------------- densités
ok(0.78 < 1.00 < 1.33, "cours : cyclohexane au-dessus, dichlorométhane au-dessous")
ok(FM.D_ESTER6 < FM.D_EAU6, "ex6 : ester au-dessus")
ok("A : phase organique" in FM.FIGURES["ex6_cor"] and "$d = 0{,}87$" in FM.FIGURES["ex6_cor"], "ex6 corrigé : phase A organique")
ok("$0{,}87 < 1{,}10$" in EXOS, "ex6 comparaison écrite")
ok(FM.D_ESTER12 < FM.D_EAU12 and FM.D_ESTER12 > 1.00, "ex12 : au-dessus avec l'eau salée, au-dessous avec l'eau pure")
ok("$1{,}05 < 1{,}20$" in EXOS and "$1{,}05 > 1{,}00$" in EXOS, "ex12 comparaisons écrites")

# ---------------------------------------------------------------- banc Kofler
ok(FM.TF7 == FM.TABLE_TF["acide benzoïque"] == 122, "ex7 lecture = acide benzoïque")
ok(sorted(FM.TABLE_TF.values()).count(122) == 1, "ex7 : une seule espèce à 122 °C")
ok(116 < FM.TF7, "ex7 cristaux humides : température plus basse")
ok(FM.xk(FM.TF7 + 14) > FM.xk(FM.TF7) > FM.xk(FM.TF7 - 30), "Kofler : liquide du côté chaud, solide du côté froid")
egal(FM.xk(250), 7.3, 2, "Kofler : graduation 250 sur la plaque")
ok(FM.TABLE_TF["aspirine"] == 135 and "$135$ °C" in EXOS, "ex10 aspirine 135 °C")
ok(159 > 133 > 114, "cours Kofler : valeurs distinctes")

# ---------------------------------------------------------------- quantités de matière
egal(1 / 0.02, 50, 0, "ex1 masse de gousses")
ok(FM.N8 == {"acide": 0.50, "alcool": 0.20}, "ex8 état initial")
egal(FM.X8, 0.20, 2, "ex8 avancement")
egal(FM.FIN8["acide"], 0.30, 2, "ex8 acide restant")
ok(FM.FIN8["alcool"] == 0 and FM.FIN8["ester"] == FM.FIN8["eau"] == 0.20, "ex8 état final")
ok(0.60 < 0.13 / 0.20 < 0.70, "ex8 : 0,13 mol, environ les deux tiers")
egal(FM.X12, 0.15, 2, "ex12 ester maximal")
egal(FM.N12["acide"] - FM.X12, 0.25, 2, "ex12 acide restant")
egal(min(0.30, 0.25), 0.25, 2, "cours acétate d'éthyle")
egal(0.30 - 0.25, 0.05, 2, "cours acide restant")
for v in ("$0{,}50$ mol d’acide et $0{,}20$ mol d’alcool", "$0{,}40$ mol d’acide et $0{,}15$ mol d’alcool"):
    ok(v in EXOS, f"quantités écrites : {v}")

# ---------------------------------------------------------------- pictogrammes et cartes
ok([p_[0] for p_ in FM.PICTOS] == ["flamme", "tete", "exclamation", "sante"], "ex2 numérotation des pictogrammes")
ok("pictogrammes 1 et 3" in EXOS and "pictogrammes 1, 2 et 4" in EXOS, "ex2 étiquettes éthanol et méthanol")
ok([c_[0] for c_ in FM.CARTES1] == ["A", "B", "C", "D"], "ex1 cartes")
ok(FM.CARTES1[0][2] == FM.CARTES1[3][2] == "naturelle", "ex1 A et D naturelles")
ok("artificielle" in FM.CARTES1[2][2] and "identique" in FM.CARTES1[1][2], "ex1 B et C")
ok(True, "fin")
