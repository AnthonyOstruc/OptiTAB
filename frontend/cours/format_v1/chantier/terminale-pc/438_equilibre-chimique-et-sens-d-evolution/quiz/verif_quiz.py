# -*- coding: utf-8 -*-
"""Vérifications du quiz « Équilibre chimique et sens d'évolution » (notion 438).

Équations contrôlées (éléments et charges) ; quotients de réaction recalculés à partir des équations (lecteur
d'équations : produits dissous / réactifs dissous, exposants = nombres stœchiométriques, solides et eau exclus) ;
taux d'avancement, pH, constantes recalculés ; programme Python exécuté.

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chimie import ce, equilibree  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def x_eq(K, c):
    return (-K + math.sqrt(K * K + 4 * K * c)) / 2


def equations(texte):
    parts, res = ce(texte), []
    for f in parts:
        if f.lstrip().startswith(("->", "=", "<=>")) and res:
            res[-1] = res[-1] + " " + f
        else:
            res.append(f)
    return [f for f in res if "<=>" in f or "->" in f]


def termes(m):
    out = []
    for t in re.split(r"\s\+\s", m.strip()):
        k = re.match(r"(\d+)\s+(.*)", t.strip())
        n, e = (int(k.group(1)), k.group(2)) if k else (1, t.strip())
        if e == "H2O" or e.endswith("(s)"):
            continue
        out.append((e, n))
    return out


def quotient_tex(eq):
    """Quotient de réaction attendu, écrit comme dans le quiz (pour comparer aux choix)."""
    g, d = re.split(r"\s*<=>\s*", eq)
    def prod(ts):
        return r"\,".join(rf"[\ce{{{e}}}]" + (f"^{n}" if n > 1 else "") for e, n in ts)
    num, den = prod(termes(d)), prod(termes(g))
    return num or "1", den


V.titre("structure")
V.structure()

V.titre("équations (éléments et charges)")
eqs = []
for q in V.QUIZ["quiz"]:
    for x in q["questions"]:
        for ch in ("enonce",):
            eqs += equations(x[ch])
        for g in x.get("gauche", []):
            eqs += equations(g)
eqs += equations(EXO["contexte"])
for f in eqs:
    V.ok(equilibree(f), f)
V.ok(len(eqs) >= 9, f"{len(eqs)} équations contrôlées")

# ---------------------------------------------------------------- quiz 1
V.titre("a1, a2")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], True)

V.titre("a3 — HF")
a3 = POINTS["a3"]
tau = 10 ** -2.64 / 1.0e-2
V.ok(abs(-math.log10(x_eq(a3["K"], a3["c"])) - 2.64) < 0.005, "pH 2,64 cohérent avec K = 6,8e-4")
V.ok(abs(tau - 0.229) < 0.001, f"τ = {tau:.4f}")
V.saisies(Q["a3"], tau, tol=0.003)

V.titre("a4 — vitesses")
a4 = POINTS["a4"]
V.ok(math.exp(-a4["k"] * a4["t_eq"]) < 0.01, "à t = 17 s, v1 et v2 diffèrent de moins de 1 %")
V.cle(Q["a4"], [True, False, False, False])
V.cle(Q["a5"], [True, False, True, abs(1 - 0.23 - 0.77) < 1e-12, False])

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — Cu2+ + Fe(s)")
num, den = quotient_tex(equations(Q["b1"]["enonce"])[0])
V.ok((num, den) == (r"[\ce{Fe^2+}]", r"[\ce{Cu^2+}]"), f"Qr = {num} / {den}")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], False)

V.titre("b3 — réaction inverse")
V.saisies(Q["b3"], 1 / 4.0e-4, tol=5)

V.titre("b4 — quotients des quatre réactions")
for g, d in zip(Q["b4"]["gauche"], Q["b4"]["droite"]):
    num, den = quotient_tex(equations(g)[0])
    attendu = rf"$\dfrac{{{num}}}{{{den}}}$" if den else num
    V.ok(d == attendu, f"{equations(g)[0]} -> {d}")

V.titre("b5 — HF")
t2, t3 = x_eq(6.8e-4, 1e-2) / 1e-2, x_eq(6.8e-4, 1e-3) / 1e-3
V.ok(abs(t2 - 0.229) < 0.001 and abs(t3 - 0.552) < 0.001, f"τ = {t2:.3f} puis {t3:.3f}")
V.ok([round(t, 3) for _, t in POINTS["b5"]] == [round(t2, 3), round(t3, 3)], "figure = calcul")
V.cle(Q["b5"], [t3 > t2, abs(1 / 6.8e-4 - 6.8e4) < 1, True, 1e7 > 1e4, 1e-6 > 1e4])

# ---------------------------------------------------------------- quiz 3
V.titre("c1, c2")
V.cle(Q["c1"], [True, False, False, False])
V.vf(Q["c2"], False)

V.titre("c3 — I2 + I- <=> I3-")
c3 = POINTS["c3"]
q3 = 0.020 / (1.0e-3 * 0.010)
V.ok(abs(q3 - 2000) < 1e-6 and abs(c3["Q"] - q3) < 1e-6 and q3 > c3["K"], f"Qr,i = {q3} > K : sens inverse")
num, den = quotient_tex(equations(Q["c3"]["enonce"])[0])
V.ok(num == r"[\ce{I3-}]" and den == r"[\ce{I2}]\,[\ce{I-}]", "expression du quotient")
V.saisies(Q["c3"], q3, tol=20)
V.cle(Q["c5"], [True, True, False, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — acide propanoïque")
ex = POINTS["ex"]
x = x_eq(1.3e-5, 5.0e-3)
V.ok(abs(x - 2.485e-4) < 1e-7 and abs(x * x / (5.0e-3 - x) - 1.3e-5) < 1e-12, f"x = {x:.4e}, Qr,éq = K")
V.ok(abs(-math.log10(x) - 3.60) < 0.005 and abs(x / 5.0e-3 - 0.050) < 0.0005, "pH 3,60 ; τ = 0,050")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], False)
num, den = quotient_tex(equations(EXO["contexte"])[0])
V.ok(Q["x3"]["choix"][0] == rf"$\dfrac{{{num}}}{{{den}}}$", "x3 : bonne expression")
V.cle(Q["x3"], [True, False, False, False])
V.saisies(Q["x5"], round(-math.log10(2.49e-4), 2), tol=0.01)
code = re.search(r"```python\n(.*?)```", Q["x6"]["enonce"], re.S).group(1)
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(code, {})
sortie = tampon.getvalue().strip()
V.ok(sortie == "2.49e-04 0.05", f"programme exécuté : {sortie}")
V.cle(Q["x6"], [c.strip("`") == sortie for c in Q["x6"]["choix"]])
qi = 1.0e-2 * x / (5.0e-3 - x)
V.ok(abs(qi - ex["Q"]) < 1e-12 and qi > 1.3e-5, f"Qr,i = {qi:.3e} > K")
V.saisies(Q["x7"], qi, tol=1e-5)
V.cle(Q["x8"], [qi > 1.3e-5, True, False, True, False])

V.fin()
