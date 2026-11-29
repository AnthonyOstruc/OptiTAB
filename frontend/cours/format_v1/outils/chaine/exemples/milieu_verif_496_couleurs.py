import importlib.util
from math import exp

spec_ = importlib.util.spec_from_file_location("fig496", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
N, T = FM.compo_vers_nom, FM.TRANSMET


def additif(*couleurs):
    s_ = set()
    for c in couleurs:
        s_ |= T[c]
    return N(s_)


def filtres(lumiere, *fs):
    s_ = set(lumiere)
    for f in fs:
        s_ &= T[f]
    return N(s_)


def objet(eclairage, diffuse):
    return N(set(eclairage) & set(diffuse))


# ---------------------------------------------------------------- synthèse additive (cours, ex1, ex2, ex3, ex8)
ok(additif("R", "V") == "J" and additif("R", "B") == "M" and additif("V", "B") == "C", "additive : secondaires")
ok(additif("R", "V", "B") == "W", "additive : blanc")
ok(additif("J", "B") == "W" and additif("M", "V") == "W" and additif("C", "R") == "W", "complémentaires")
ok(N(set()) == "N", "absence de lumière : noir")
ok(additif("C", "B") != "W", "voisines non complémentaires")
ok(additif("V", "B") == "C", "ex2 éteindre le rouge : cyan")
ok(additif("R", "V", "B") == "W" and additif("V", "B") == "C" and additif("R", "B") == "M", "ex8 avec projecteur bleu")
# ---------------------------------------------------------------- synthèse soustractive (cours, ex3, ex4, ex11)
ok(filtres("RVB", "J") == "J" and filtres("RVB", "J", "C") == "V", "cours filtre jaune puis cyan")
ok(filtres("RVB", "J", "B") == "N", "cours jaune puis bleu : noir")
ok(filtres("RVB", "C", "M") == "B" and filtres("RVB", "M", "J") == "R", "soustractive : secondaires")
ok(filtres("RVB", "C", "M", "J") == "N", "soustractive : noir")
ok(filtres("RVB", "C") == "C" and filtres("RVB", "C", "J") == "V", "ex4 cyan puis jaune")
ok(filtres("RVB", "J", "C") == "V", "ex4 ordre inversé")
ok(filtres("RVB", "C", "R") == "N", "ex4 cyan puis rouge")
ok(filtres("RV", "M") == "R", "ex4 lumière jaune, filtre magenta")
ok(filtres("B", "R") == "N", "cours filtre rouge en lumière bleue")
ok(filtres("RVB", "C", "J") == "V" and filtres("RVB", "C", "M") == "B", "ex11 encres")
ok(filtres("B", "J") == "N" and filtres("B", "M") == "B", "ex11 affiche en lumière bleue")
ok(N(set("RVB") - set("V")) == "M", "ex3 solution absorbant le vert : magenta")
# ---------------------------------------------------------------- couleur des objets (cours, ex5, ex12)
ok(objet("RVB", "R") == "R" and objet("V", "R") == "N" and objet("RV", "R") == "R", "cours tomate")
ok(objet("RV", "B") == "N", "cours jean bleu en lumière jaune")
ok(objet("R", "V") == "N", "cours feuille en lumière rouge")
attendu5 = {("R", "RVB"): "R", ("R", "R"): "R", ("R", "V"): "N", ("R", "B"): "N",
            ("RV", "RVB"): "J", ("RV", "R"): "R", ("RV", "V"): "V", ("RV", "B"): "N",
            ("V", "RVB"): "V", ("V", "R"): "N", ("V", "V"): "V", ("V", "B"): "N"}
for (dif, ecl), att in attendu5.items():
    ok(objet(ecl, dif) == att, f"ex5 {dif} sous {ecl}")
ok([o[2] for o in FM.OBJ5] == ["R", "RV", "V"], "ex5 objets de la figure")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")
for att in ("[1, 0, 0]", "[0, 1, 0]"):
    trouve = False
    for code in blocs:
        with contextlib.redirect_stdout(io.StringIO()) as s_:
            exec(code, {})
        trouve = trouve or s_.getvalue().strip() == att
    ok(trouve, f"programme : {att!r}")
    ok("```console\n" + att + "\n```" in TOUT, f"console {att!r}")
p10 = [c for c in blocs if "cyan = [0, 1, 1]" in c][0]
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec(p10.replace("cyan = [0, 1, 1]", "cyan = [0, 0, 1]"), {})
ok(s_.getvalue().strip() == "[0, 0, 0]", "ex10 filtre bleu")
with contextlib.redirect_stdout(io.StringIO()) as s_:
    exec("L = [1, 1, 0]\nf = [1, 0, 1]\nprint([a*b for a, b in zip(L, f)])", {})
ok(s_.getvalue().strip() == "[1, 0, 0]", "ex10 magenta en lumière jaune")
# ---------------------------------------------------------------- nombres
egal(256 ** 3, 16777216, 0, "256^3")
sci(256 ** 3, 1.7, 2, "ex7 couleurs")
sci(1920 * 1080 * 3, 6.2, 2, "ex7 octets")
ok(FM.CODES7 == [(255, 0, 0), (255, 255, 0), (0, 255, 255), (255, 128, 0), (128, 128, 128), (0, 0, 0)], "ex7 codes")
ok(FM.NOMS7 == ["rouge", "jaune", "cyan", "orange", "gris", "noir"], "ex7 noms")
# ---------------------------------------------------------------- figures cohérentes
FIG = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t_ in ('("S", 440, 28, "cB"), ("M", 535, 42, "cV"), ("L", 565, 48, "cR")', "exp(-((x-620)/45)^2)", "exp(-((x-589)/6)^2)",
           'chaine_filtres(["C", "J"]', 'chaine_filtres(["C", "R"]', 'chaine_filtres(["M"], lumiere="RV"',
           'chaine_filtres(["J", "C"]', '("RV", "pixel 1"), ("RB", "pixel 2"), ("RVB", "pixel 3"), ("", "pixel 4")'):
    ok(t_ in FIG, f"figure : {t_}")
egal(exp(-((650 - 535) / 42) ** 2), 0.0, 2, "ex9 M à 650 nm")
egal(exp(-((650 - 440) / 28) ** 2), 0.0, 2, "ex9 S à 650 nm")
ok(exp(-((650 - 565) / 48) ** 2) > 0.04, "ex9 L encore sensible à 650 nm")
