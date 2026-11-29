import importlib.util
from math import sqrt, pi
import statistics as st_

spec_ = importlib.util.spec_from_file_location("fig498", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)


def S_(v):
    m_ = st_.mean(v)
    s2 = st_.stdev(v)
    return m_, s2, s2 / sqrt(len(v))


def un_chiffre(u_):
    """Arrondi usuel à un chiffre significatif."""
    from math import floor, log10
    e_ = floor(log10(u_))
    return float(f"{round(u_ / 10 ** e_ + 1e-9) * 10 ** e_:.10g}")


# ---------------------------------------------------------------- cours : série du pendule, thermomètre, fiole, écritures
m_, s2, u_ = S_(FM.T_COURS)
egal(m_, 1.435, 3, "cours moyenne")
egal(s2, 0.016, 3, "cours σ")
egal(s2, 0.0158, 4, "cours σ précis")
egal(u_, 0.005, 3, "cours u")
ok(FM.T_COURS == [1.42, 1.45, 1.41, 1.44, 1.43, 1.46, 1.42, 1.44, 1.43, 1.45], "cours série = figure")
ok("$1{,}42$ ; $1{,}45$ ; $1{,}41$ ; $1{,}44$ ; $1{,}43$ ; $1{,}46$ ; $1{,}42$ ; $1{,}44$ ; $1{,}43$ ; $1{,}45$" in COURS, "cours série écrite")
egal(1 / sqrt(12), 0.29, 2, "1/√12")
ok(un_chiffre(1 / sqrt(12)) == 0.3, "thermomètre 0,3")
egal(0.1 / sqrt(3), 0.06, 2, "fiole 0,06")
ok(un_chiffre(0.0237) == 0.02 and round(12.3476, 2) == 12.35, "écriture m")
egal(0.02 / 0.02, 1.0, 1, "cours z1")
egal(0.11 / 0.03, 3.7, 1, "cours z2")
egal(sqrt(2) / sqrt(12), 0.41, 2, "règle u(L)")
egal(0.41 / 83, 0.005, 3, "relative règle")
# ---------------------------------------------------------------- ex1 cibles
ok(FM.CIBLES["A"][:2] == (0.0, 0.0) and FM.CIBLES["C"][:2] == (0.0, 0.0), "A et C centrées")
ok(FM.CIBLES["B"][2] < 0.2 and FM.CIBLES["A"][2] < 0.2, "A et B serrées")
ok(FM.CIBLES["C"][2] > 0.4 and FM.CIBLES["D"][2] > 0.4, "C et D étalées")
ok(FM.CIBLES["B"][:2] != (0.0, 0.0) and FM.CIBLES["D"][:2] != (0.0, 0.0), "B et D décalées")
# ---------------------------------------------------------------- ex2
m_, s2, u_ = S_(FM.T_PEND)
egal(sum(FM.T_PEND), 12.03, 2, "ex2 somme")
egal(m_, 2.005, 3, "ex2 moyenne")
egal(s2, 0.019, 3, "ex2 σ")
egal(s2, 0.0187, 4, "ex2 σ précis")
egal(0.0187 / sqrt(6), 0.0076, 4, "ex2 u")
ok(un_chiffre(u_) == 0.008, "ex2 u arrondi")
egal(m_ - 0.019, 1.986, 3, "ex2 bas")
egal(m_ + 0.019, 2.024, 3, "ex2 haut")
# ---------------------------------------------------------------- ex3
egal(0.05 / sqrt(12), 0.01, 2, "ex3 burette")
egal((1 / sqrt(12)) / (0.05 / sqrt(12)), 20, 0, "ex3 rapport")
# ---------------------------------------------------------------- ex4
cpt = [FM.CHUTE.count(v) for v in range(448, 456)]
ok(cpt == [1, 2, 3, 5, 5, 2, 1, 1], f"ex4 effectifs {cpt}")
ok(sum(FM.CHUTE) == 9026 and len(FM.CHUTE) == 20, "ex4 somme")
m_, s2, u_ = S_(FM.CHUTE)
egal(m_, 451.3, 1, "ex4 moyenne")
egal(s2, 1.7, 1, "ex4 σ")
egal(1.7 / sqrt(20), 0.38, 2, "ex4 u")
ok(un_chiffre(u_) == 0.4, "ex4 u arrondi")
egal(1000 * sqrt(2 * 1.000 / 9.81), 451.5, 1, "ex4 théorie")
egal(abs(451.3 - 451.5) / 0.4, 0.5, 1, "ex4 z")
egal(abs(m_ - 451.5) / u_, 0.5, 1, "ex4 z non arrondi")
egal(sqrt(20), 4.5, 1, "ex4 racine de 20")
# ---------------------------------------------------------------- ex5
zs = [abs(x - FM.REF5) / u for _, x, u in FM.GROUPES5]
for z_, att in zip(zs, (1.00, 3.67, 0.40, 2.25)):
    egal(z_, att, 2, "ex5 z")
ok([z_ <= 2 for z_ in zs] == [True, False, True, False], "ex5 compatibles 1 et 3")
ok(min(FM.GROUPES5, key=lambda g_: g_[2])[0] == "1", "ex5 plus précis")
# ---------------------------------------------------------------- ex6
m1, s1, u1 = S_(FM.MANUEL)
m2, s2b, u2 = S_(FM.CELLULE)
egal(m1, 0.465, 3, "ex6 m chrono")
egal(s1, 0.052, 3, "ex6 σ chrono")
egal(m2, 0.4516, 4, "ex6 m cellules")
egal(s2b, 0.00052, 5, "ex6 σ cellules")
egal(0.052 / sqrt(10), 0.016, 3, "ex6 u1")
egal(0.00052 / sqrt(10), 0.00016, 5, "ex6 u2")
ok(un_chiffre(u1) == 0.02 and un_chiffre(u2) == 0.0002, "ex6 arrondis")
egal(m1, 0.47, 2, "ex6 arrondi 0,47")
egal(abs(m1 - 0.4515) / u1, 0.8, 1, "ex6 z1")
egal(abs(m2 - 0.4515) / u2, 0.6, 1, "ex6 z2")
ok(95 < s1 / s2b < 105, "ex6 cent fois")
ok(min(FM.MANUEL) == 0.38 and max(FM.MANUEL) == 0.55, "ex6 étendue")
ok(set(FM.CELLULE) == {0.451, 0.452}, "ex6 cellules 0,451 ou 0,452")
# ---------------------------------------------------------------- ex7
ok((FM.X1, FM.X2) == (12, 95), "ex7 lectures")
egal(sqrt(0.29 ** 2 + 0.29 ** 2), 0.41, 2, "ex7 u(L)")
egal(0.41 / 830, 0.0005, 4, "ex7 ruban")
# ---------------------------------------------------------------- ex8
egal(1.17 / 58.5, 0.0200, 4, "ex8 n")
egal(0.0200 / 0.1000, 0.200, 3, "ex8 C")
egal(0.01 / 1.17, 0.0085, 4, "ex8 rel m")
egal(0.08 / 100.0, 0.0008, 4, "ex8 rel V")
egal(sqrt(0.0085 ** 2 + 0.0008 ** 2), 0.0085, 4, "ex8 rel C")
egal(0.0085 * 0.200, 0.0017, 4, "ex8 u(C)")
# ---------------------------------------------------------------- ex9
ok((FM.L9, FM.UL9, FM.T10, FM.UT10) == (0.995, 0.003, 20.05, 0.10), "ex9 données figure")
T_ = FM.T10 / 10
g_ = 4 * pi ** 2 * FM.L9 / T_ ** 2
egal(g_, 9.77, 2, "ex9 g")
egal(0.3 / 99.5, 0.0030, 4, "ex9 rel L")
egal(2 * 0.010 / 2.005, 0.0100, 4, "ex9 rel T")
egal(sqrt(0.0030 ** 2 + 0.0100 ** 2), 0.0104, 4, "ex9 rel g")
egal(0.0104 * 9.77, 0.10, 2, "ex9 u(g)")
r9 = sqrt((FM.UL9 / FM.L9) ** 2 + (2 * FM.UT10 / 10 / T_) ** 2)
egal(abs(g_ - 9.81) / (g_ * r9), 0.4, 1, "ex9 z")
egal(4 * pi ** 2 * 99.5 / T_ ** 2, 977, 0, "ex9 erreur cm")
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


p_cours = [b_ for b_ in blocs if "T = [" in b_][0]
p10 = [b_ for b_ in blocs if "stdev" in b_][0]
ok(lance(p_cours) == "1.435 0.016 0.005", "programme du cours")
ok("```console\n1.435 0.016 0.005\n```" in COURS, "console cours")
ok(lance(p10) == "9.81 0.031 0.011", "ex10 sortie")
ok("```console\n9.81 0.031 0.011\n```" in EXOS, "console ex10")
ok(lance(p10.replace("9.84, 9.77]", "9.84, 9.77, 10.20]")) == "9.85 0.133 0.044", "ex10 valeur aberrante")
ok(lance(p10 + "z = abs(m - 9.81) / u\nprint(round(z, 1))\n").splitlines()[-1] == "0.0", "ex10 z")
ok(sorted(FM.G10) == sorted([9.78, 9.83, 9.80, 9.86, 9.79, 9.81, 9.84, 9.77]), "ex10 figure = programme")
egal(0.133 / 0.031, 4.3, 1, "ex10 plus de quatre fois")
# ---------------------------------------------------------------- ex11
ok(abs(sum(FM.VE) - 150.2) < 1e-9 and len(FM.VE) == 12, "ex11 somme")
m_, s2, u_ = S_(FM.VE)
egal(m_, 12.517, 3, "ex11 moyenne")
egal(s2, 0.14, 2, "ex11 σ")
egal(0.14 / sqrt(12), 0.04, 2, "ex11 u")
C11 = 0.100 * 12.517 / 10.0
egal(C11, 0.1252, 4, "ex11 C")
egal(0.100 * 10.0 / 12.517, 0.0799, 4, "ex11 inversion")
egal(sqrt(0.0032 ** 2 + 0.0020 ** 2 + 0.0100 ** 2), 0.0107, 4, "ex11 rel")
egal(0.0107 * 0.1252, 0.0013, 4, "ex11 u(C)")
egal(abs(0.12517 - 0.125) / 0.00134, 0.1, 1, "ex11 z")
egal(0.0100 / 0.0032, 3, 0, "ex11 trois fois")
# ---------------------------------------------------------------- ex12
ok((FM.D12, FM.UD12, FM.DT12, FM.UDT12) == (1.020, 0.005, 2.98, 0.02), "ex12 données figure")
c12 = 1.020 / 2.98e-3
egal(c12, 342.3, 1, "ex12 c")
egal(0.005 / 1.020, 0.0049, 4, "ex12 rel d")
egal(0.02 / 2.98, 0.0067, 4, "ex12 rel Δt")
egal(sqrt(0.0049 ** 2 + 0.0067 ** 2), 0.0083, 4, "ex12 rel c")
egal(0.0083 * 342.3, 2.8, 1, "ex12 u(c)")
egal(abs(c12 - 343) / (c12 * sqrt((0.005 / 1.020) ** 2 + (0.02 / 2.98) ** 2)), 0.25, 2, "ex12 z")
egal(1.020 / 2.98, 0.342, 3, "ex12 erreur ms")
