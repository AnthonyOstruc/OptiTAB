import importlib.util

spec_ = importlib.util.spec_from_file_location("fig497", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
h, c, e = 6.63e-34, 3.00e8, 1.60e-19
ok((FM.H, FM.C, FM.E) == (h, c, e), "constantes des figures")
for t_ in ("h = 6{,}63 \\times 10^{-34}", "c = 3{,}00 \\times 10^{8}", "1{,}60 \\times 10^{-19}"):
    ok(t_ in TOUT, f"donnée {t_}")


def ej(lam_nm):
    return h * c / (lam_nm * 1e-9)


def ev(lam_nm):
    return ej(lam_nm) / e


def lam_nm(de_ev):
    return h * c / (de_ev * e) * 1e9


def domaine(lam_m):
    if lam_m < 1e-11:
        return "gamma"
    if lam_m < 1e-8:
        return "X"
    if lam_m < 4e-7:
        return "UV"
    if lam_m <= 8e-7:
        return "visible"
    if lam_m < 1e-3:
        return "IR"
    if lam_m < 1:
        return "micro-ondes"
    return "radio"


# ---------------------------------------------------------------- cours
egal(c / 100e6, 3.00, 2, "cours FM")
egal(c / 2.45e9, 0.122, 3, "cours four")
sci(c / 400e-9, 7.50, 3, "cours ν violet")
sci(c / 800e-9, 3.75, 3, "cours ν rouge")
sci(ej(650), 3.06, 3, "cours photon rouge J")
egal(ev(650), 1.91, 2, "cours photon rouge eV")
egal(ev(800), 1.55, 2, "limite rouge")
egal(ev(400), 3.11, 2, "limite violette")
egal(ev(254), 4.89, 2, "UV 254")
sci(ej(532), 3.74, 3, "photon vert")
sci(1.0e-3 / ej(532), 2.7, 2, "cours laser N")
egal(-3.03 - (-5.14), 2.11, 2, "sodium ΔE")
sci(2.11 * e, 3.376, 4, "sodium ΔE J")
sci(h * c / (2.11 * e), 5.89, 3, "sodium λ")
egal(-1.51 - (-3.40), 1.89, 2, "H 3->2")
egal(lam_nm(13.6 * (1 / 4 - 1 / 9)), 658, 0, "H 3->2 λ")
egal(lam_nm(1.89), 658, 0, "H 3->2 λ arrondi")
for n, v in ((1, -13.6), (2, -3.40), (3, -1.51), (4, -0.850), (5, -0.544)):
    egal(-13.6 / n ** 2, v, 3 if n >= 4 else 2, f"E{n}")
# ---------------------------------------------------------------- ex1
LET = {nom: lam for nom, lam, _, _ in FM.LET1}
attendu1 = {"A": "X", "B": "UV", "C": "visible", "D": "IR", "E": "micro-ondes", "F": "radio"}
for k_, v in attendu1.items():
    ok(domaine(LET[k_]) == v, f"ex1 domaine {k_}")
egal(LET["E"], 0.122, 3, "ex1 λE")
egal(LET["F"], 3.00, 2, "ex1 λF")
ok("".join(sorted(LET, key=lambda k_: -LET[k_])) == "FEDCBA", "ex1 classement")
ok((LET["B"], LET["C"], LET["D"], LET["A"]) == (254e-9, 532e-9, 940e-9, 1.0e-10), "ex1 figure")
# ---------------------------------------------------------------- ex2
sci(c / 650e-9, 4.62, 3, "ex2 ν1")
sci(h * 4.615e14, 3.06, 3, "ex2 E1")
egal(3.06e-19 / e, 1.91, 2, "ex2 eV")
egal(ev(532), 2.34, 2, "ex2 E2")
sci(h * c, 1.989, 4, "h×c")
# ---------------------------------------------------------------- ex3
ok([(e1 - e2) for e1, e2 in ((-4.0, -10.0), (-4.0, -6.0), (-6.0, -10.0))] == [6.0, 2.0, 4.0], "ex3 écarts")
sci(h * c / (2.0 * e), 6.2, 2, "ex3 λ")
sci(h * c / (4.0 * e), 3.1, 2, "ex3 λ 4 eV")
sci(h * c / (6.0 * e), 2.1, 2, "ex3 λ 6 eV")
ok([n[0] for n in FM.N3] == [-10.0, -6.0, -4.0], "ex3 figure")
# ---------------------------------------------------------------- ex4
egal(-1.94 - (-3.03), 1.09, 2, "ex4 ΔE")
sci(1.09 * e, 1.744, 4, "ex4 J")
sci(h * c / (1.744e-19), 1.14, 3, "ex4 λ IR")
ok([n[0] for n in FM.N4] == [-5.14, -3.03, -1.94], "ex4 figure")
# ---------------------------------------------------------------- ex5
sci(ej(656.3), 3.03, 3, "ex5 J")
egal(ev(656.3), 1.89, 2, "ex5 eV")
ok(FM.RAIES_ETOILE == [410.2, 434.0, 486.1, 527.0, 589.3, 656.3], "ex5 raies étoile")
ok(all(any(abs(l - r_) < 0.5 for r_ in FM.RAIES_ETOILE) for l in FM.RAIES_H), "ex5 H dans l'étoile")
# ---------------------------------------------------------------- ex6
sci(1.0e-3 / ej(650), 3.3, 2, "ex6 rouge N")
sci(1.0e-3 / ej(532) * 5.0, 1.3, 2, "ex6 5 s")
sci(5.0e-3 / 3.74e-19, 1.3, 2, "ex6 vérification")
egal(1.0e-3 / ej(532) / 1e15, 2.675, 3, "ex6 valeur gardée")
# ---------------------------------------------------------------- ex7
egal(-3.40 + 13.6, 10.2, 2, "ex7 E2-E1")
egal(-1.51 + 13.6, 12.09, 2, "ex7 E3-E1")
ok([p[1] for p in FM.PH7] == [10.2, 11.0, 12.09, 1.89], "ex7 photons")
ok(all(en < 13.6 for _, en in FM.PH7), "ex7 aucun photon n'ionise depuis E1")
ok(sum(1 for _, en in FM.PH7 if en > 3.40) == 3, "ex7 a b c ioniseraient depuis E2")
# ---------------------------------------------------------------- ex8
for lam, j_, v in ((254, 7.83, 4.89), (436, 4.56, 2.85), (546, 3.64, 2.28), (578, 3.44, 2.15)):
    sci(ej(lam), j_, 3, f"ex8 J {lam}")
    egal(ev(lam), v, 2, f"ex8 eV {lam}")
egal(2.28 / 4.89, 0.47, 2, "ex8 rapport")
egal(254 / 546, 0.47, 2, "ex8 rapport λ")
ok(FM.RAIES_HG == [254, 436, 546, 578], "ex8 figure")
# ---------------------------------------------------------------- ex9
sci(1.89 * e, 3.024, 4, "ex9 J")
sci(h * c / 3.024e-19, 6.58, 3, "ex9 λ 3")
egal(-0.850 + 3.40, 2.55, 2, "ex9 ΔE 4")
sci(2.55 * e, 4.08, 3, "ex9 J 4")
sci(h * c / 4.08e-19, 4.88, 3, "ex9 λ 4")
egal((658 - 656.3) / 656.3, 0.003, 3, "ex9 écart relatif")
egal(lam_nm(13.6), 91, 0, "ex9 ionisation λ")
ok(FM.arrondi(lam_nm(13.6 * (1 / 4 - 1 / 16))) == 488 and FM.arrondi(lam_nm(13.6 * (1 / 4 - 1 / 9))) == 658, "ex9 figure")
# ---------------------------------------------------------------- programmes
blocs = re.findall(r"```python\n(.*?)```", TOUT, re.S)
ok(len(blocs) == 2, "deux programmes")
for code in blocs:
    for ligne in code.splitlines():
        ok(len(ligne) <= 36, f"ligne trop longue : {ligne!r}")


def lance(code):
    with contextlib.redirect_stdout(io.StringIO()) as s_:
        exec(code, {})
    return s_.getvalue().strip()


p_cours = [b_ for b_ in blocs if "liste =" in b_][0]
p10 = [b_ for b_ in blocs if "range(3, 7)" in b_][0]
ok(lance(p_cours) == "3.11\n2.11\n1.55", "programme du cours")
ok("```console\n3.11\n2.11\n1.55\n```" in COURS, "console du cours")
sortie10 = lance(p10)
ok(sortie10 == "3 658.1\n4 487.5\n5 435.3\n6 411.3", f"ex10 : {sortie10}")
ok("```console\n" + sortie10 + "\n```" in EXOS, "console ex10")
ok(lance(p10.replace("range(3, 7)", "range(3, 8)")).splitlines()[-1] == "7 398.1", "ex10 range(3, 8)")
ly = lance(p10.replace("1/4", "1").replace("range(3, 7)", "range(2, 7)")).splitlines()
ok(ly[0] == "2 121.9" and ly[-1] == "6 94.0", f"ex10 Lyman {ly}")
ok(all(float(l.split()[1]) < 400 for l in ly), "Lyman UV")
# ---------------------------------------------------------------- ex11
sci(ej(589.3), 3.375, 4, "ex11 J")
egal(ev(589.3), 2.11, 2, "ex11 eV")
ok(dict(FM.RAIES_SOLEIL) == {"a": 396.8, "b": 434.0, "c": 486.1, "d": 518.4, "e": 589.3, "f": 656.3}, "ex11 figure")
ok(FM.ELEM11 == {"a": "Ca", "b": "H", "c": "H", "d": "Mg", "e": "Na", "f": "H"}, "ex11 éléments")
# ---------------------------------------------------------------- ex12
sci(75 * 10e-9, 7.5, 2, "ex12 impulsion")
sci(ej(905), 2.20, 3, "ex12 photon")
sci(7.5e-7 / ej(905), 3.4, 2, "ex12 N")
egal(c * FM.DT12 * 1e-6 / 2, 60, 0, "ex12 d")
sci(7.5e-7 / ej(905) * 1e-9, 3.4, 2, "ex12 reçus")
ok(domaine(905e-9) == "IR", "ex12 IR")
