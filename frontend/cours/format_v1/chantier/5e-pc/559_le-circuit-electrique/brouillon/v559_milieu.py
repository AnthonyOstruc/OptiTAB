TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig559", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ok(len(BLOCS_) == 10, "10 exercices")
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]
for k_, bloc_ in enumerate(BLOCS_):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    ok(len(re.findall(r"\[IMAGE_\d+\]", CORRIGES_[k_])) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in F_ and F_[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) + list(PLAN_["fiches"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["561"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["499"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")

# niveau 5e : observations qualitatives, pas de lois ni d'intensité mesurée (4e)
for mot_ in (r"intensité", r"\bampères?\b", r"ampèremètre", r"voltmètre", r"\bohms?\b", r"\bloi d", r"additivité", r"unicité", r"dérivation",
             r"\ben série\b", r"électrons?", r"\batomes?\b", r"\bions?\b", r"Type brevet", r"\bforces?\b", r"chimique"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
for nom_, fig_ in F_.items():
    ok(re.search(r"intensité|ampère|dérivation|\$I\b|\$U\b", fig_) is None, f"{nom_} : aucune grandeur de 4e dans la figure")

# ---------------------------------------------------------------- symbole de la pile : trait long et fin = borne +
P_ = FM.corps("pile")
ok("(0.08,-0.34) -- (0.08,0.34)" in P_ and "line width=0.9pt] (0.08" in P_, "pile : trait long et fin en +0,08")
ok("line width=2.6pt] (-0.08,-0.18) -- (-0.08,0.18)" in P_, "pile : trait court et épais en −0,08")
ok("at (0.27," in P_.split("$+$")[0].split("\n")[-1] and "at (-0.27," in P_.split("$-$")[0].split("\n")[-1], "pile : « + » du côté du trait long, « − » du côté du trait court")
ok(FM.DEMI["pile"] == (0.08, 0.08), "pile : traits aux extrémités du dipôle")
# DEL : pointe du triangle vers (x2, y2), barre en +0,14
D_ = FM.corps("DEL")
ok("(-0.18,-0.2) -- (-0.18,0.2) -- (0.14,0) -- cycle" in D_ and "(0.14,-0.2) -- (0.14,0.2)" in D_, "DEL : triangle pointé vers la barre, sens passant x1 → x2")

# ---------------------------------------------------------------- modèle de boucle
ok({n: FM.passe(*c) for n, c in FM.CIRC2.items()} == {"A": True, "B": False, "C": False, "D": True}, "ex2 : A et D fonctionnent, B et C non")
for n_, c_ in FM.CIRC2.items():
    on_ = FM.passe(*c_)
    ok(f"{n_} : {'allumée' if on_ else 'éteinte'}" in F_["ex2_cor"], f"ex2_cor : légende de {n_}")
ok("A : la lampe s’allume" in CORRIGES_[1] and "B : la lampe ne s’allume pas" in CORRIGES_[1] and "C : la lampe ne s’allume pas" in CORRIGES_[1]
   and "D : la lampe s’allume et le moteur tourne" in CORRIGES_[1], "ex2 : corrigé conforme au modèle")
ok(FM.passe(["pile+"], ["R"], ["D+"], ["fil"]) and not FM.passe(["pile+"], ["R"], ["D-"], ["fil"]), "DEL : D+ passante, D- bloquante")
ok(FM.passe(["pile-"], ["R"], ["D-"], ["fil"]), "ex5 Q3 : pile retournée, la DEL du circuit 2 s’allume")
ok("La DEL du circuit 2 s’allume." in CORRIGES_[4] and "Seule la DEL du circuit 1 brille." in CORRIGES_[4], "ex5 : corrigé conforme au modèle")
g_, h_, d_, b_ = FM.C9
ok(not FM.passe(g_, h_, d_, b_), "ex9 : interrupteur ouvert, rien ne fonctionne")
ok(FM.passe(g_, ["Kf"], d_, b_) and not FM.passe(["pile-"], ["Kf"], d_, b_), "ex9 : fermé → tout fonctionne ; pile retournée → la DEL bloque tout")
ok("la DEL bloque le courant dans toute la boucle" in CORRIGES_[8], "ex9 : explication du blocage")
ok(F_["ex9_cor"].count("fill[yellow!50]") == 1 and F_["ex9_cor2"].count("fill[yellow!50]") == 0, "ex9 : DEL allumée seulement dans le premier corrigé")
ok("arc (60:-60:0.5)" in F_["ex9_cor"] and "arc (" not in F_["ex9_cor2"], "ex9 : le moteur ne tourne que lorsque la DEL est passante")
ok(F_["c_del"].count("fill[yellow!50]") == 1 and F_["ex5_cor"].count("fill[yellow!50]") == 1 and F_["en5_del"].count("fill[yellow!50]") == 0,
   "DEL : une seule allumée dans le cours et le corrigé, aucune dans l’énoncé")
RAYONS_ = "\\draw[otOrange,line width=0.9pt,line cap=round]"
ok(F_["c_ouvert_ferme"].count(RAYONS_) == 4, "c_ouvert_ferme : seule la lampe du circuit fermé brille")
ok(F_["ex2_cor"].count(RAYONS_) == 8, "ex2_cor : deux lampes allumées (A et D)")
ok(F_["c_court_lampe"].count(RAYONS_) == 4 and F_["ex8_cor"].count(RAYONS_) == 4, "court-circuit de L2 : seule L1 brille")
ok(F_["c_court_pile"].count(RAYONS_) == 0 and F_["ex8_cor2"].count(RAYONS_) == 0, "pile court-circuitée : la lampe est éteinte")
for nom_ in ("en2_circuits", "en4_sens", "en5_del", "en8_court", "en9_ventilo"):
    ok(F_[nom_].count(RAYONS_) == 0 and "fill[yellow!50]" not in F_[nom_] and "courant" not in F_[nom_], f"{nom_} : aucun état ni sens du courant dans l’énoncé")
ok("\\draw[fil,line cap=round] (-0.3,0) --" in F_["en9_ventilo"], "ex9 : interrupteur ouvert dans l’énoncé")


# ---------------------------------------------------------------- flèches du courant : de + vers − à l'extérieur de la pile
def fleches_(nom, W, H, sens, x0=0.0):
    n_ = 0
    for x1, y1, x2, y2 in re.findall(r"\\draw\[courant\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\)", F_[nom]):
        x1, y1, x2, y2 = (float(v) for v in (x1, y1, x2, y2))
        xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
        if not (x0 - 0.01 <= xm <= x0 + W + 0.01):
            continue
        n_ += 1
        if abs(ym - H) < 0.01:
            ok((x2 - x1) * sens > 0, f"{nom} : flèche du haut vers la {'droite' if sens == 1 else 'gauche'}")
        elif abs(ym) < 0.01:
            ok((x2 - x1) * sens < 0, f"{nom} : flèche du bas vers la {'gauche' if sens == 1 else 'droite'}")
        elif abs(xm - (x0 + W)) < 0.01:
            ok((y2 - y1) * sens < 0, f"{nom} : flèche de droite vers le {'bas' if sens == 1 else 'haut'}")
        else:
            ok(False, f"{nom} : flèche hors des fils ({xm}, {ym})")
    ok(n_ >= 2, f"{nom} : au moins deux flèches de courant ({n_})")


for nom_, W_, H_, s_ in (("c_sens", 3.6, 2.0, 1), ("ex3_cor2", 3.2, 2.0, 1), ("ex3_cor3", 3.2, 2.0, -1), ("ex4_cor", 3.6, 2.0, 1), ("ex4_cor2", 3.6, 2.0, -1),
                         ("ex7_cor", 3.0, 2.6, 1), ("ex9_cor", 3.4, 2.0, 1), ("ex5_cor", 2.4, 1.8, 1)):
    fleches_(nom_, W_, H_, s_)
ok("rotate=90.0]\n\\draw[otInk!90,line width=0.9pt] (0.08" in F_["c_sens"], "c_sens : pile verticale, borne + en haut")
ok("rotate=-90.0]\n\\draw[otInk!90,line width=0.9pt] (0.08" in F_["ex4_cor2"] and "rotate=90.0]\n\\draw[otInk!90,line width=0.9pt] (0.08" in F_["ex4_cor"],
   "ex4 : pile retournée dans le second corrigé")
ok("arc (150:30:0.5)" in F_["ex3_cor2"] and "arc (30:150:0.5)" in F_["ex3_cor3"], "ex3 : le moteur change de sens de rotation avec la pile")

# ---------------------------------------------------------------- conducteurs, lampe de poche, sécurité
OBJ_ = dict(FM.OBJ6)
ok(OBJ_ == {"clé en fer": True, "règle en plastique": False, "mine de crayon": True, "gomme": False, "pièce de monnaie": True}, "ex6 : résultats des tests")
for n_, c_ in FM.OBJ6:
    ok(f"{{{n_}}}" in F_["ex6_cor"] and n_.split(" ")[0] in ENONCES_[5], f"ex6 : {n_} dans l’énoncé et le tableau")
ok(F_["ex6_cor"].count("{conducteur}") == 3 and F_["ex6_cor"].count("{isolant}") == 2, "ex6 : 3 conducteurs, 2 isolants")
ok(F_["en7_lampe_poche"].count("$+$") == 2 and F_["ex7_cor"].count("line width=2.6pt") == 2, "ex7 : deux piles")
ok(F_["ex7_cor"].count("rotate=90.0]\n\\draw[otInk!90,line width=0.9pt] (0.08") == 2, "ex7 : les deux piles dans le même sens")
for k_ in range(1, 6):
    ok(f"{{{k_}}}" in F_["en7_lampe_poche"], f"ex7 : repère {k_} sur la lampe de poche")
ok("230" in F_["c_dangers"] and "$4{,}5$ V" in F_["ex10_cor2"] and "$230$ V" in F_["ex10_cor2"], "sécurité : 4,5 V et 230 V")
ok(230 / 4.5 > 50 and "plus de $50$ fois plus" in CORRIGES_[9], "ex10 : 230 V, plus de 50 fois 4,5 V")
ok(all(m not in F_["en10_dangers"] for m in ("danger", "électr", "incendie", "conduit")), "ex10 : dangers absents du schéma de l’énoncé")
ok(re.search(r"\{[^{}]*(pile|lampe|interrupteur|fils? )[^{}]*\}", F_["en1_montage"]) is None, "ex1 : noms absents du schéma de l’énoncé")
ok(all(m not in F_["en2_circuits"] for m in ("allumée", "éteinte", "boucle")), "ex2 : états absents du schéma de l’énoncé")
ok(all(m not in F_["en6_testeur"] for m in ("conducteur", "isolant")), "ex6 : réponses absentes du schéma de l’énoncé")
ok("\\fill[yellow!50]" not in F_["en5_del"] and "passant" not in F_["en5_del"] and "bloquant" not in F_["en5_del"], "ex5 : réponses absentes de l’énoncé")
