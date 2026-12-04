# -*- coding: utf-8 -*-
"""Vérifications du quiz « Structure des molécules organiques » (notion 442).

Chaque molécule dessinée est relue sur son code chemfig (outils/quiz_chemfig.py) : formule brute, masse molaire,
familles, nom recalculé par les règles de nomenclature, identité des dessins d'énoncé et de corrigé (graphe), isomérie.
Formules semi-développées du texte recomptées ; degrés de polymérisation recalculés ; programme Python exécuté.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chemfig import Molecule, brute_txt, masse_txt, meme_nom  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS


def sd(formule):
    """Formule semi-développée (« CH3-CH(CH3)-CO-NH2 », « CH2=C(CH3)2 ») -> formule brute."""
    f = re.sub(r"\\bond\{-\}|[-=~]", "", formule)

    def groupe(s, i):
        c = Counter()
        while i < len(s):
            if s[i] == "(":
                sous, i = groupe(s, i + 1)
                m = re.match(r"\d+", s[i:])
                k = int(m.group()) if m else 1
                i += m.end() if m else 0
                for e, n in sous.items():
                    c[e] += n * k
            elif s[i] == ")":
                return c, i + 1
            else:
                m = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
                c[m.group(1)] += int(m.group(2)) if m.group(2) else 1
                i += m.end()
        return c, i

    return brute_txt(groupe(f, 0)[0])


def ce(texte):
    return re.findall(r"\\ce\{((?:[^{}]|\{[^{}]*\})*)\}", texte)


def M(code):
    return Molecule(code)


V.titre("structure")
V.structure()
for nom, tex in FIG.items():
    if nom.endswith("_enonce"):
        V.ok("otGreenDark" not in tex and r"\G{" not in tex, f"{nom} : aucune réponse en vert dans l'énoncé")

# ---------------------------------------------------------------- quiz 1
V.titre("a1 — 4-méthylpentan-2-one")
a1 = POINTS["a1"]
m1, m1sd = M(a1["topo"]), M(a1["semi"])
V.ok(m1.brute() == "C6H12O" and m1sd.brute() == "C6H12O", f"formule brute {m1.brute()} (topologique et semi-développée)")
V.ok(m1.empreinte() == m1sd.empreinte(), "le corrigé dessine la même molécule que l'énoncé")
V.ok(meme_nom("4-méthylpentan-2-one", m1.noms()), f"nom recalculé : {m1.noms()}")
V.cle(Q["a1"], [sd(ce(c)[0]) == m1.brute() for c in Q["a1"]["choix"]])

V.titre("a2")
V.vf(Q["a2"], False)
V.ok(meme_nom("propan-2-ol", M(POINTS["a2"]).noms()), "corrigé : propan-2-ol")

V.titre("a3 — familles")
a3 = POINTS["a3"]
for (code, fam), (code_v, leg), droite, lettre in zip(a3["enonce"], a3["corrige"], Q["a3"]["droite"], "ABCD"):
    m = M(code)
    V.ok(m.familles() == {fam} and droite == fam, f"{lettre} : {m.brute()}, familles {m.familles()}")
    V.ok(m.empreinte() == M(code_v).empreinte() and leg.startswith(lettre) and fam in leg, f"{lettre} : corrigé identique, légende « {fam} »")

V.titre("a4 — GABA")
m4 = M(POINTS["a4"]["enonce"])
f4 = m4.familles()
V.ok(m4.brute() == "C4H9NO2" and f4 == {"acide carboxylique", "amine"}, f"{m4.brute()}, {f4}")
V.ok(meme_nom("acide 4-aminobutanoïque", m4.noms()), f"nom : {m4.noms()}")
V.ok(m4.empreinte() == M(POINTS["a4"]["corrige"]).empreinte(), "corrigé identique")
V.cle(Q["a4"], ["acide carboxylique" in f4, "amide" in f4, "amine" in f4, m4.brute() == sd(ce(Q["a4"]["choix"][3])[0]),
                "ester" in f4])

V.titre("a5 — cyclohex-2-én-1-one")
m5 = M(POINTS["a5"]["enonce"])
V.ok(m5.brute() == "C6H8O" and m5.compte()["H"] == 8, f"{m5.brute()}")
V.ok(m5.empreinte() == M(POINTS["a5"]["corrige"]).empreinte(), "corrigé identique")
V.ok(2 * 6 + 2 - 3 * 2 == 8, "règle : 14 - 3 x 2 = 8")
V.saisies(Q["a5"], 8, tol=0)

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — pentan-2-ol")
mb1 = M(POINTS["b1"])
V.ok(sd(ce(Q["b1"]["enonce"])[0]) == mb1.brute() == "C5H12O", "formule de l'énoncé = figure du corrigé")
V.cle(Q["b1"], [meme_nom(c, mb1.noms()) for c in Q["b1"]["choix"]])

V.titre("b2 — éthanoate de propyle")
V.vf(Q["b2"], True)
mb2 = M(POINTS["b2"])
V.ok(meme_nom("éthanoate de propyle", mb2.noms()), f"nom : {mb2.noms()}")
V.ok(sd(ce(Q["b2"]["explication"])[-1]) == mb2.brute(), "formule de l'explication")

V.titre("b3 — formules et noms")
for (code, nom, semi), g, d in zip(POINTS["b3"], Q["b3"]["gauche"], Q["b3"]["droite"]):
    m = M(code)
    V.ok(meme_nom(nom, m.noms()) and d == nom, f"{nom} : nom recalculé {m.noms()}")
    V.ok(sd(ce(g)[0]) == sd(semi) == m.brute(), f"{nom} : {sd(ce(g)[0])}")
V.ok(len(set(Q["b3"]["droite"])) == 4, "noms distincts")

V.titre("b4 — 3-méthylpentan-2-one")
mb4 = M(POINTS["b4"])
V.ok(meme_nom("3-méthylpentan-2-one", mb4.noms()) and "3-méthylpentan-2-one" in Q["b4"]["etapes"][-1], f"nom : {mb4.noms()}")
V.ok(not meme_nom("3-éthylbutan-2-one", mb4.noms()), "le nom de l'erreur fréquente est bien faux")
V.ok(FIG["b4_enonce"].count(r"\draw") == FIG["b4_corrige"].count(r"\draw"), "même dessin dans l'énoncé et le corrigé")

V.titre("b5 — isomères")
b5 = {nom: M(code) for code, nom in POINTS["b5"]["enonce"]}
for nom, m in b5.items():
    V.ok(meme_nom(nom, m.noms()), f"{nom} : {m.brute()}, {m.noms()}")
for (c1, _), (c2, _) in zip(POINTS["b5"]["enonce"], POINTS["b5"]["corrige"]):
    V.ok(M(c1).empreinte() == M(c2).empreinte(), "corrigé identique")
al, one, ram, ol = b5["butanal"], b5["butanone"], b5["2-méthylpropanal"], b5["butan-2-ol"]
V.cle(Q["b5"], [
    al.brute() == one.brute() and al.familles() != one.familles(),
    al.brute() == ram.brute() and al.familles() == ram.familles() and al.empreinte() != ram.empreinte(),
    one.brute() == ol.brute(),
    len({m.brute() for m in b5.values()}) == 1,
    False,
])
V.ok(f"\\cm{{{ol.brute()}}}" in FIG["b5_corrige"] and f"\\cm{{{al.brute()}}}" in FIG["b5_corrige"], "formules du corrigé")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — polyisobutylène")
c1 = POINTS["c1"]
ch, mono = M(c1["chaine"]), M(c1["monomere"])
cc = ch.compte()
V.ok(all(cc[e] == 3 * n for e, n in mono.compte().items()) and len(cc) == 2, f"chaîne {ch.brute()} = 3 x {mono.brute()}")
quat = [k for k in ch.voisins if ch.at[k]["el"] == "C" and ch.at[k]["h"] == 0
        and sum(1 for v, _ in ch.voisins[k] if ch.at[v]["h"] == 3) == 2]
V.ok(len(quat) == 3, "trois carbones portant deux méthyles (un par motif)")
V.ok(meme_nom("2-méthylpropène", mono.noms()), f"monomère : {mono.noms()}")
choix_c1 = ["=[:30](-[:90])-[:-30]", "-[:30]=[:-30]-[:30]", "=[:30]-[:-30]", "-[:30](-[:90])-[:-30]"]
for c, code in zip(Q["c1"]["choix"], choix_c1):
    V.ok(sd(ce(c)[0]) == M(code).brute(), f"choix {ce(c)[0]} lu comme {M(code).noms()}")
V.cle(Q["c1"], [M(code).empreinte() == mono.empreinte() for code in choix_c1])

V.titre("c2, c3")
V.vf(Q["c2"], False)
Mm = masse_txt(mono.brute())
V.ok(Mm == 56.0, f"M(motif) = {Mm}")
V.saisies(Q["c3"], POINTS["c3"]["M"] / Mm, tol=5)
V.ok(abs(POINTS["c3"]["M"] / Mm - 1500) < 1e-9, "n = 1 500")
V.ok(round(POINTS["c3"]["M"] / masse_txt("C4H10")) == 1448, "erreur fréquente : 1 448 avec C4H10")

V.titre("c4 — rangement par degré de polymérisation")
rang = sorted(POINTS["c4"], key=lambda t: t[2] / masse_txt(t[1]))
for (nom, f, Mc), et in zip(rang, Q["c4"]["etapes"]):
    n = Mc / masse_txt(f)
    V.ok(et.startswith(nom) and f"\\ce{{{f}}}" in et, f"{nom} : n = {n:.0f}")
ns = [round(Mc / masse_txt(f)) for _, f, Mc in rang]
V.ok(ns == [1000, 1500, 2000, 2500] and all(f"{n:,}".replace(",", r"\,") in Q["c4"]["explication"] for n in ns), f"n = {ns}")
V.ok([t[0] for t in sorted(POINTS["c4"], key=lambda t: t[2])] != [t[0] for t in rang], "l'ordre des masses diffère : le piège existe")
V.ok([t[0] for t in POINTS["c4_tri"]] == [t[0] for t in rang], "figure rangée dans le même ordre")

V.titre("c5 — PHB")
c5 = POINTS["c5"]
mono5, ch5, ch5v = M(c5["monomere"]), M(c5["chaine"]), M(c5["chaine_v"])
V.ok(meme_nom("acide 3-hydroxybutanoïque", mono5.noms()) and mono5.familles() == {"acide carboxylique", "alcool"},
     f"monomère {mono5.brute()} : {mono5.noms()}")
motif = Counter({e: n // c5["motifs"] for e, n in ch5.compte().items()})
V.ok(all(n % c5["motifs"] == 0 for n in ch5.compte().values()) and brute_txt(motif) == "C4H6O2", f"motif {brute_txt(motif)}")
dM = masse_txt(mono5.brute()) - masse_txt(brute_txt(motif))
V.ok(masse_txt(mono5.brute()) == 104 and masse_txt(brute_txt(motif)) == 86 and dM == masse_txt("H2O"), f"104 - 86 = {dM} = M(H2O)")
V.ok(ch5.empreinte() == ch5v.empreinte() and "ester" in ch5.familles(), "corrigé identique ; groupes ester dans la chaîne")
V.cle(Q["c5"], [{"acide carboxylique", "alcool"} <= mono5.familles(), "alcène" in mono5.familles(), "ester" in ch5.familles(),
                dM == 0, dM == 18])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — MMA et PMMA")
ex = POINTS["ex"]
mma = M(ex["mma"])
V.ok(mma.empreinte() == M(ex["mma_v"]).empreinte(), "corrigé x1 identique au contexte")
fm = mma.familles()
V.ok(mma.brute() == "C5H8O2" and fm == {"ester", "alcène"}, f"MMA : {mma.brute()}, {fm}")
V.cle(Q["x1"], [fm == {"alcène", "ester"}, "acide carboxylique" in fm, fm == {"ester"}, {"cétone", "alcool"} <= fm])
Mmma = mma.masse()
V.ok(Mmma == 100.0, f"M(MMA) = {Mmma}")
V.saisies(Q["x2"], Mmma, tol=0.5)
V.ok(masse_txt("C4H6O2") == 86, "erreur fréquente : 86 pour C4H6O2")
V.vf(Q["x3"], "alcène" in fm)
V.cle(Q["x4"], [sd(ce(c)[0]) == mma.brute() for c in Q["x4"]["choix"]])
V.ok(sd(POINTS["x4"]["motif"]) == mma.brute() and r"\cm{C5H8O2}" in FIG["x4_corrige"], "motif de la figure = C5H8O2")
n5 = ex["M_chaine"] / Mmma
V.ok(n5 == 1200, f"n = {n5}")
V.saisies(Q["x5"], n5, tol=5)

V.titre("x6 — isomères")
x6 = {L: M(code) for code, L in POINTS["x6"]}
for L, m in x6.items():
    V.ok(f"{L} : " in FIG["x6_corrige"] and (f"\\cm{{{m.brute()}}}" in FIG["x6_corrige"]), f"{L} : {m.brute()}, {m.familles()}")
iso = {L: m.brute() == mma.brute() and m.empreinte() != mma.empreinte() for L, m in x6.items()}
V.cle(Q["x6"], [iso["A"], iso["B"], iso["C"], iso["D"],
                (x6["A"].familles() - {"alcène"}) == (x6["C"].familles() - {"alcène"})])

V.titre("x7 — programme Python")
code = re.search(r"```python\n(.*?)```", Q["x7"]["enonce"], re.S).group(1)


def executer(source):
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        exec(source, {})
    return tampon.getvalue().strip()


sortie = executer(code)
V.ok(sortie == "500 1200", f"programme exécuté : {sortie}")
V.cle(Q["x7"], [c.strip("`") == sortie for c in Q["x7"]["choix"]])
for f, c in (("C4H6O2", 1), ("C5H10O2", 2), ("C5H8", 3)):
    mot = dict(Counter({e: int(n) if n else 1 for e, n in re.findall(r"([A-Z])(\d*)", f)}))
    autre = executer(code.replace('motif = {"C": 5, "H": 8, "O": 2}', f"motif = {mot!r}").replace("motif[e]", "motif.get(e, 0)"))
    V.ok(f"`{autre}`" == Q["x7"]["choix"][c], f"distracteur {Q['x7']['choix'][c]} = motif {f}")

V.titre("x8 — bilan")
V.cle(Q["x8"], [True, False, abs(1200 * Mmma - 1.2e5) < 1e-6, False, sd(POINTS["x4"]["motif"]) == mma.brute()])

V.fin()
