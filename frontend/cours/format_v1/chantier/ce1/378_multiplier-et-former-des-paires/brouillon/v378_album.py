TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import re as re_
import sys as sys_

sys_.path.insert(0, str(ICI.parents[2] / "outils"))
from verif_calculs import calculs, faux  # noqa: E402

spec_ = importlib.util.spec_from_file_location("fig378", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
F_ = FM.FIGURES

# ---------------------------------------------------------------- additions et soustractions du texte
TOUS_ = calculs(TOUT)
ok(len(TOUS_) >= 40, f"au moins 40 calculs relus ({len(TOUS_)})")
FAUX_ = faux(TOUT)
ok(not FAUX_, "calculs faux : " + " | ".join(c[0] for c in FAUX_))
OK[0] += len(TOUS_)

# ---------------------------------------------------------------- toutes les multiplications écrites
PLAT_ = TOUT.replace("**", "").replace("\u00a0", " ")
MULT_ = re_.findall(r"(?<![\d,])(\d+) × (\d+) = (\d+)(?![\d,])(?! ×)", PLAT_)
for a_, b_, c_, d_, e_ in re_.findall(r"(\d+) × (\d+) = (\d+) × (\d+) = (\d+)", PLAT_):
    ok(int(a_) * int(b_) == int(c_) * int(d_) == int(e_), f"chaîne fausse : {a_} × {b_} = {c_} × {d_} = {e_}")
ok(len(MULT_) >= 60, f"au moins 60 multiplications relues ({len(MULT_)})")
for a_, b_, c_ in MULT_:
    ok(int(a_) * int(b_) == int(c_), f"multiplication fausse : {a_} × {b_} = {c_}")

# ---------------------------------------------------------------- figures : écriture et nombre d’objets dessinés
ECR_ = re_.compile(r"\\textcolor\{(?:colG|otGreenDark|otMuted)\}\{(\d+|\?)\} × \\textcolor\{(?:otNavy|otGreenDark|otMuted)\}\{(\d+|\?)\}"
                   r" = \\textcolor\{(?:otGreenDark|otMuted)\}\{(\d+|\?)\}")


def objets_(nom):
    """Objets dessinés et non retirés (points, cubes, bracelets)."""
    f = F_[nom]
    return (len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!45,", f))
            + len(re_.findall(r"\\filldraw\[fill=(?:otNavy|otGreenDark)!35,draw=(?:otNavy|otGreenDark),line width=0.9pt,rounded corners=1pt\]", f))
            + len(re_.findall(r"\\draw\[(?:otNavy|otGreenDark),line width=2.2pt\]", f)))


SANS_COMPTE_ = {"c_pas_egaux", "c_addition", "ex6_q1", "en2"}
n_eq_ = 0
for nom_, f_ in F_.items():
    for a_, b_, c_ in ECR_.findall(f_):
        if "?" in (a_, b_, c_):
            continue
        n_eq_ += 1
        ok(int(a_) * int(b_) == int(c_), f"{nom_} : {a_} × {b_} ≠ {c_}")
        if nom_ not in SANS_COMPTE_:
            ok(objets_(nom_) == int(c_), f"{nom_} : {objets_(nom_)} objets dessinés pour {a_} × {b_} = {c_}")
ok(n_eq_ >= 40, f"au moins 40 écritures dans les figures ({n_eq_})")
ok(objets_("en1") == 24 and objets_("en2") == 28 and objets_("en7") == 24 and objets_("en8") == 17 and objets_("en10") == 16,
   "nombre d’objets des énoncés")
ok(objets_("en9") == 24 and objets_("en3") == 0, "énoncés 3 et 9")
ok(objets_("ex6_q1") == 8, "ex6 Q1 : 8 objets (1 × 8), rien pour 0 × 6 et 5 × 0")

# ---------------------------------------------------------------- figures de paires : « k paires » et « seul »
PAIRES_ = {"c_impair": 13, "c_pair": 14, "ex8_q1": 17, "ex8_q2": 18, "ex8_q3": 16, "ex8_q4": 19, "ex10_q2": 16, "ex10_q3": 17,
           "ex10_q5": 18}
for nom_, n_ in PAIRES_.items():
    f_ = F_[nom_]
    ok(objets_(nom_) == n_, f"{nom_} : {objets_(nom_)} objets au lieu de {n_}")
    p_ = re_.search(r"\{(\d+) paires?\}", f_)
    ok(p_ and int(p_.group(1)) == n_ // 2, f"{nom_} : nombre de paires")
    ok(("{seul}" in f_) == (n_ % 2 == 1), f"{nom_} : objet seul")
    ok(f_.count("draw=colG") == 0 and f_.count("\\draw[colG,") == n_ // 2, f"{nom_} : paires entourées")

# ---------------------------------------------------------------- pair / impair : couleur du chiffre des unités et étiquette
PAR_ = re_.compile(r"\{(\d*)\\textcolor\{(otGreenDark|red!70!black)\}\{\\underline\{(\d)\}\}\}")
n_par_ = 0
for nom_, f_ in F_.items():
    trouves_ = PAR_.findall(f_)
    for debut_, col_, u_ in trouves_:
        n_par_ += 1
        ok((col_ == "otGreenDark") == (int(u_) % 2 == 0), f"{nom_} : couleur du chiffre {debut_}{u_}")
    if trouves_:
        etiq_ = re_.findall(r"\{(pair|impair)\}", f_)
        ok(etiq_ == ["pair" if int(u_) % 2 == 0 else "impair" for _, _, u_ in trouves_], f"{nom_} : étiquettes pair / impair")
ok(n_par_ >= 10, f"cartes pair / impair ({n_par_})")
for nom_ in ("en4",):
    ok(not PAR_.findall(F_[nom_]) and "{pair}" not in F_[nom_], "en4 : pas de réponse dans l’énoncé")

# ---------------------------------------------------------------- décompositions en paires (exercice 4)
for nom_, n_, total_ in (("ex4_q2", 124, "62 paires, 0 seul"), ("ex4_q3", 305, "152 paires et 1 seul"), ("ex4_q5", 912, "456 paires")):
    f_ = F_[nom_]
    morceaux_ = [int(v) for v in re_.findall(r"\\node\[moy,text=otNavy,anchor=center\][^{]*\{(\d+)\}", f_)]
    seuls_ = len(re_.findall(r"\\node\[moy,text=red!70!black,anchor=center\][^{]*\{1\}", f_))
    paires_ = [int(v) for v in re_.findall(r"\{(\d+)\\\\paires\}", f_)]
    ok(sum(morceaux_) + seuls_ == n_ and seuls_ == n_ % 2, f"{nom_} : morceaux {morceaux_}")
    ok(all(m % 2 == 0 for m in morceaux_) and paires_ == [m // 2 for m in morceaux_], f"{nom_} : paires {paires_}")
    ok(sum(paires_) == n_ // 2 and total_ in f_, f"{nom_} : total")
    ok(f"{n_ // 2} paires" in EXOS, f"{nom_} : réponse écrite")
ok("50 + 10 + 2 = 62" in EXOS and "150 + 2 = 152" in EXOS and "450 + 6 = 456" in EXOS, "sommes des paires")

# ---------------------------------------------------------------- suites de 2 en 2
for nom_ in ("ex5_q1", "ex5_q5", "c_suite", "ex5_q2", "ex5_q3"):
    vals_ = [int(v) for v in re_.findall(r"\{(\d{2,3})\};", F_[nom_])]
    ok(len(vals_) >= 3 and all(v % 2 == 0 for v in vals_) and all(b - a == 2 for a, b in zip(vals_, vals_[1:])), f"{nom_} : {vals_}")
ok([int(v) for v in re_.findall(r"\{(\d{3})\};", F_["ex5_q1"])] == list(range(768, 779, 2)), "ex5 : liste 768 → 778")
ok(len(range(768, 779, 2)) == 6 and "**6 nombres**" in EXOS, "ex5 : 6 nombres")
ok(773 % 2 == 1 and 780 == 778 + 2 and 766 == 768 - 2, "ex5 : 773, 780, 766")

# ---------------------------------------------------------------- réponses des paires dans le texte
ok(17 // 2 == 8 and 17 % 2 == 1 and "8 paires et 1 cube seul" in EXOS, "ex8 Q1")
ok(18 // 2 == 9 and 16 // 2 == 8 and 19 // 2 == 9 and 19 % 2 == 1, "ex8 Q2 à Q4")
ok(16 // 2 == 8 and "8 paires et 1 bracelet seul" in EXOS and "18 bracelets, soit 9 paires" in EXOS, "ex10")
ok(13 // 2 == 6 and "13 = 6 paires et 1 seul" in COURS and 14 // 2 == 7 and "14 = 7 paires" in COURS, "cours : paires")
ok(256 % 2 == 0 and 347 % 2 == 1, "cours : 256 pair, 347 impair")
ok(all(n % 2 == 0 for n in (124, 678, 912)) and all(n % 2 == 1 for n in (305, 911, 679)), "ex4 : parités")

# ---------------------------------------------------------------- les exemples du cours n’utilisent pas les nombres des exercices
PRODUITS_EXOS_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", EXOS.replace("**", ""))}
PRODUITS_COURS_ = {(int(a), int(b)) for a, b, _ in re_.findall(r"(\d+) × (\d+) = (\d+)", COURS.replace("**", ""))}
ok(not (PRODUITS_COURS_ & PRODUITS_EXOS_), f"cours et exercices partagent {PRODUITS_COURS_ & PRODUITS_EXOS_}")
