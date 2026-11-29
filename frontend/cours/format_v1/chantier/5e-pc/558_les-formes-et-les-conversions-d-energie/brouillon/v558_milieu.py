TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_

spec_ = importlib.util.spec_from_file_location("fig558", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]
for k_, bloc_ in enumerate(BLOCS_):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    ok(len(re.findall(r"\[IMAGE_\d+\]", CORRIGES_[k_])) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in F_ and F_[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) + list(PLAN_["fiches"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["560"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["498"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
for t_ in ENONCES_:
    ok(all(len([c for c in l.split("|") if c.strip()]) <= 4 for l in t_.splitlines() if l.startswith("|")), "tableaux d’énoncé : au plus 4 colonnes (téléphone)")

# niveau 5e : ni énergie chimique, ni joule, ni E = P × t, ni force
for mot_ in (r"chimique", r"\bjoules?\b", r"\bkWh\b", r"kilowattheure", r"E\s*=\s*P", r"P\s*\\times\s*t", r"\b[Ff]orces?\b", r"\bnewtons?\b",
             r"énergie nucléaire", r"énergie de position", r"cinétique", r"potentielle", r"conservation de l’énergie", r"\batomes?\b", r"\bmolécules?\b",
             r"Type brevet", r"\brendement"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
for nom_, fig_ in F_.items():
    ok(re.search(r"chimique|joule|kWh|\bforce", fig_) is None, f"{nom_} : aucun vocabulaire hors programme dans la figure")

# ---------------------------------------------------------------- couleurs : une couleur par forme d'énergie, partout
FORMES_ = {"électrique": "blue!65!black", "lumineuse": "orange!85!black", "thermique": "red!75!black", "de mouvement": "otGreenDark"}
ok(FM.COUL == FORMES_, "code couleur des formes d’énergie")
nb_lab_ = 0
for nom_, fig_ in F_.items():
    for col_, forme_ in re.findall(r"text=([^,\]]+),anchor=[a-z ]+\] at \([^)]*\) \{énergie(?:\\\\| )(électrique|lumineuse|thermique|de mouvement)", fig_):
        nb_lab_ += 1
        ok(col_ == FORMES_[forme_], f"{nom_} : « énergie {forme_} » écrite en {FORMES_[forme_]} ({col_})")
ok(nb_lab_ >= 40, f"légendes d’énergie colorées contrôlées ({nb_lab_})")


# ---------------------------------------------------------------- diagrammes : reçue, utile, perdue
def diag_ok(nom, recue, sorties):
    f = F_[nom]
    ok(f"énergie\\\\{recue}" in f, f"{nom} : énergie reçue {recue}")
    for forme, st in sorties:
        ok(f"énergie\\\\{forme}\\\\({st})" in f, f"{nom} : énergie {forme} ({st})")
    ok(f.count("-{Stealth[length=2.8mm]}") == 1 + len(sorties), f"{nom} : {1 + len(sorties)} flèches")


for nom_ in ("c_diag_lampe", "ex3_cor"):
    diag_ok(nom_, "électrique", [("lumineuse", "utile"), ("thermique", "perdue")])
for nom_ in ("c_diag_moteur", "ex10_cor"):
    diag_ok(nom_, "électrique", [("de mouvement", "utile"), ("thermique", "perdue")])
diag_ok("ex4_cor2", "de mouvement", [("électrique", "utile"), ("thermique", "perdue")])
diag_ok("ex8_cor2", "lumineuse", [("électrique", "utile"), ("thermique", "perdue")])
diag_ok("ex7_cor2", "lumineuse", [("thermique", "la boîte chauffe")])
for nom_ in ("c_chaine", "ex5_cor"):
    f_ = F_[nom_]
    ok(all(m in f_ for m in ("{cycliste}", "{dynamo}", "{lampe du vélo}", "énergie de mouvement}", "énergie électrique}", "énergie\\\\lumineuse\\\\(utile)",
                             "énergie\\\\thermique\\\\(perdue)")), f"{nom_} : chaîne cycliste → dynamo → lampe complète")
    ok(f_.index("{cycliste}") < f_.index("{dynamo}") < f_.index("{lampe du vélo}"), f"{nom_} : maillons dans l’ordre")
ok(all(m in F_["ex9_cor"] for m in ("{eau qui descend}", "{turbine et alternateur}", "{lampe de la maison}", "énergie de mouvement}", "énergie électrique}")),
   "ex9 : chaîne du barrage complète")
ok("{radiateur}" in F_["ex8_cor"] and "énergie\\\\thermique\\\\(utile)" in F_["ex8_cor"], "ex8 : la chaleur du radiateur est utile")

# ---------------------------------------------------------------- sources : classement juste
RENOUV_ = {"le Soleil": True, "le pétrole": False, "le vent": True, "le charbon": False, "l’eau d’un barrage": True, "le gaz naturel": False}
ok(dict(FM.SRC2) == RENOUV_, "ex2 : classement renouvelable / non renouvelable des six sources")
for k_, (nom_, ren_) in enumerate(FM.SRC2):
    ok(f"{k_ + 1}. {nom_}\\\\{'renouvelable' if ren_ else 'non renouvelable'}" in F_["ex2_cor"], f"ex2_cor : {nom_} bien classé")
ok(sum(RENOUV_.values()) == 3 and "$3$ sources renouvelables sur $6$" in CORRIGES_[1], "ex2 : 3 sources renouvelables sur 6")
ok("{le bois}" in F_["c_sources"] and F_["c_sources"].index("{le bois}") > F_["c_sources"].index("{l’eau des rivières}"), "cours : le bois parmi les renouvelables")

# ---------------------------------------------------------------- puissances
ok([v for _, v in FM.PUISS] == sorted(v for _, v in FM.PUISS), "c_puissance : appareils rangés par puissance croissante")
for n_, p_ in FM.PUISS:
    ok(f"${FM.nb(p_)}$ W" in F_["c_puissance"] and f"${FM.nb(p_)}$ W" in COURS, f"c_puissance : {n_} {p_} W (figure et cours)")
APP_ = dict(FM.APP6)
ok(APP_ == {"bouilloire": 2000, "lampe": 10, "télévision": 100, "aspirateur": 800}, "ex6 : valeurs des plaques")
for n_, p_ in FM.APP6:
    ok(f"{n_.upper()}" in F_["en6_plaques"] and f"${FM.nb(p_)}$ W" in F_["en6_plaques"] and f"${FM.nb(p_)}$ W" in F_["ex6_cor"], f"ex6 : {n_} {p_} W (énoncé et corrigé)")
rang_ = [n for n, _ in sorted(FM.APP6, key=lambda r: r[1])]
ok(rang_ == ["lampe", "télévision", "aspirateur", "bouilloire"] and "Lampe, télévision, aspirateur, bouilloire." in CORRIGES_[5], "ex6 : classement")
ok(APP_["télévision"] / APP_["lampe"] == 10 and "$10$ fois plus puissante" in CORRIGES_[5], "ex6 : télévision = 10 × lampe")
ok(APP_["bouilloire"] / 1000 == 2 and "$2$ kW" in CORRIGES_[5], "ex6 : 2 000 W = 2 kW")
ok(max(APP_, key=APP_.get) == "bouilloire", "ex6 : la bouilloire est la plus puissante")
ok(FM.P10_MOTEUR / FM.P10_CYCLISTE == 2.5 and "$2{,}5$ fois plus puissant" in CORRIGES_[9], "ex10 : moteur = 2,5 × cycliste")
ok(f"${FM.P10_MOTEUR}$ W" in ENONCES_[9] and f"${FM.P10_CYCLISTE}$ W" in ENONCES_[9], "ex10 : puissances dans l’énoncé")
ok("$60$ W" in F_["ex3_cor2"] and "$8$ W" in F_["ex3_cor2"] and "$60$ W" in ENONCES_[2] and "$8$ W" in ENONCES_[2], "ex3 : 60 W et 8 W")

# ---------------------------------------------------------------- boîtes noire et blanche
ok(FM.NOIRE[0][1] == FM.BLANCHE[0][1] == 20, "ex7 : même température de départ")
d_noire_, d_blanche_ = FM.NOIRE[-1][1] - FM.NOIRE[0][1], FM.BLANCHE[-1][1] - FM.BLANCHE[0][1]
ok((d_noire_, d_blanche_) == (18, 7), "ex7 : augmentations 18 °C et 7 °C")
ok(f"${d_noire_}$ °C" in CORRIGES_[6] and f"${d_blanche_}$ °C" in CORRIGES_[6], "ex7 : augmentations dans le corrigé")
ok(all(a[1] > b[1] for a, b in zip(FM.NOIRE[1:], FM.BLANCHE[1:])), "ex7 : la boîte noire toujours plus chaude après le départ")
for (t_, a_), (_, b_) in zip(FM.NOIRE, FM.BLANCHE):
    ok(f"| ${t_}$ | ${FM.fr(a_, 1) if a_ % 1 else int(a_)}$ | ${FM.fr(b_, 1) if b_ % 1 else int(b_)}$ |" in ENONCES_[6], f"ex7 : relevé à {t_} min dans l’énoncé")
ok(all(FM.NOIRE[i][1] < FM.NOIRE[i + 1][1] and FM.BLANCHE[i][1] < FM.BLANCHE[i + 1][1] for i in range(len(FM.NOIRE) - 1)), "ex7 : températures croissantes")
ok("$38$ °C (noire) et $27$ °C (blanche)" in F_["ex7_cor"], "ex7 : lecture finale du graphique")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(m not in F_["en1_situations"] for m in ("thermique", "lumineuse", "électrique", "mouvement", "énergie")), "ex1 : formes absentes du schéma")
ok("renouvelable" not in F_["en2_sources"], "ex2 : classement absent du schéma")
ok(all(m not in F_["en3_lampe"] for m in ("électrique", "lumineuse", "thermique", "utile", "perdue")), "ex3 : diagramme vide dans l’énoncé")
ok(all(c_ not in F_["en3_lampe"] for c_ in FORMES_.values()), "ex3 : flèches non colorées dans l’énoncé")
ok(all(m not in F_["en4_convertisseurs"] for m in ("électrique", "lumineuse", "thermique", "mouvement", "\\to")), "ex4 : conversions absentes du schéma")
ok(all(m not in F_["en5_dynamo"] + F_["en8_maison"] + F_["en9_barrage"] + F_["en10_velo"] for m in ("électrique", "lumineuse", "thermique", "mouvement")),
   "ex5, ex8, ex9, ex10 : formes d’énergie absentes des schémas")
ok("°C" not in F_["en7_boites"].replace("indiquent $20$ °C", ""), "ex7 : seule la température de départ figure sur le schéma")
