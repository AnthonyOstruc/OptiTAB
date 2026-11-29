TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig392", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES


def cts_(prix):
    """« 2,40 » → 240 ; « 2 » → 200."""
    if "," in prix:
        e, c = prix.split(",")
        ok(len(c) == 2, f"centimes sur deux chiffres : {prix}")
        return 100 * int(e) + int(c)
    return 100 * int(prix)


# ---------------------------------------------------------------- calculs du texte et des figures
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 20, f"calculs relus ({len(TOUS_)})")
FX_ = faux(TOUT)
ok(not FX_, "calculs faux : " + " | ".join(c[0] for c in FX_))
OK[0] += len(TOUS_)
TXT_FIG_ = " ; ".join(re_.findall(r"\{([^{}]*\d[^{}]*)\};", "".join(F_.values()))).replace("\\\\", " ; ").replace("\\,", "")
ok(not faux(TXT_FIG_), "calculs faux dans les figures : " + " | ".join(c[0] for c in faux(TXT_FIG_)))
PLAT_ = (TOUT + " ; " + TXT_FIG_).replace("**", "").replace("\u00a0", "").replace("\\,", "")

# ---------------------------------------------------------------- conversions « x,yy € = n centimes » et « n centimes = x,yy € » (texte et figures)
n_conv_ = 0
for p_, n_ in re_.findall(r"(\d+(?:,\d\d)?) € = (\d+) (?:centimes|c)\b", PLAT_):
    ok(cts_(p_) == int(n_), f"conversion fausse : {p_} € = {n_} c")
    n_conv_ += 1
for n_, p_ in re_.findall(r"(?<!€ et )(?<!\d)(\d+) (?:centimes|c) = (\d+(?:,\d\d)?) €", PLAT_):
    ok(cts_(p_) == int(n_), f"conversion fausse : {n_} c = {p_} €")
    n_conv_ += 1
ok(n_conv_ >= 15, f"conversions relues ({n_conv_})")
for e_, c_, p_ in re_.findall(r"(\d+) € et (\d+) (?:centimes|c)(?:,? soit| =) (\d+,\d\d) €", PLAT_):
    ok(100 * int(e_) + int(c_) == cts_(p_), f"{e_} € et {c_} c = {p_} €")
for e_, c_, p_ in re_.findall(r"(\d+) € et (\d+) centimes s’écrit (?:\*\*)?(\d+,\d\d) €", TOUT):
    ok(100 * int(e_) + int(c_) == cts_(p_), f"{e_} € et {c_} centimes s’écrit {p_} €")

# ---------------------------------------------------------------- pièces dessinées : la somme écrite sous les pièces
VAL_ = {"2 €": 200, "1 €": 100, "50 c": 50, "20 c": 20, "10 c": 10, "5 c": 5, "2 c": 2, "1 c": 1}
for nom_, total_ in {"en1": 165, "ex1_q2": 65, "ex5_q1": 80, "ex5_q2": 80, "c_lire": 230, "ex7_q4": 120, "ex8_q5": 120}.items():
    vals_ = re_.findall(r"\\node\[petit,text=otInk(?:,font=[^\]]*)?,anchor=center\][^{]*\{(\d+ (?:€|c))\}", F_[nom_])
    ok(sum(VAL_[v] for v in vals_) == total_, f"{nom_} : pièces {vals_} ≠ {total_} c")

# ---------------------------------------------------------------- monnaie rendue : droite de a à b
for nom_, (a_, b_) in {"ex3_q5": (405, 450), "ex4_q5": (190, 200), "ex7_q3": (380, 500), "ex8_q4": (380, 500), "ex10_q3": (300, 500), "c_monnaie": (650, 1000)}.items():
    f_ = F_[nom_].replace("1\\,000", "1000")
    ok(f"{{{a_}}}" in f_ and f"{{{b_}}}" in f_ and f"{{+{b_ - a_} c}}" in f_, f"{nom_} : de {a_} à {b_}")
ok(1000 - 650 == 350 and "350 centimes, soit **3,50 €**" in COURS, "cours : monnaie sur 10 €")

# ---------------------------------------------------------------- rangements d’étiquettes (croissants)
for nom_ in ("ex4_q4", "c_comparer"):
    prix_ = re_.findall(r"\\node\[moy,text=otGreenDark,anchor=center\][^{]*\{(\d+(?:,\d\d)?) €\}", F_[nom_]) or \
            re_.findall(r"\\node\[moy,text=otNavy,anchor=center\][^{]*\{(\d+(?:,\d\d)?) €\}", F_[nom_])
    c_ = [cts_(p) for p in prix_]
    ok(len(c_) >= 3 and c_ == sorted(c_), f"{nom_} : rangement {prix_}")
ok(cts_("4,05") < cts_("4,50") and 450 - 405 == 45, "5157")
for v_ in ("2,30 €", "3,05 €", "6,50 €"):
    ok(v_ not in EXOS, f"le cours réutilise {v_}")
