TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
import importlib.util
import json as js_
import math

spec_ = importlib.util.spec_from_file_location("fig555", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
PLAN_ = js_.loads((ICI / "figures" / "plan.json").read_text(encoding="utf-8"))
F_ = FM.FIGURES
P_ = FM.P

# ---------------------------------------------------------------- consignes 5e
ok(9000 <= len(COURS) <= 12500, f"cours de 5e : 9 000 à 12 500 caractères ({len(COURS)})")
ok(COURS.count("[IMAGE_") >= 8, "cours : au moins 8 figures")
for k_, bloc_ in enumerate([b for b in EXOS.split("\n===\n") if "Id: " in b]):
    id_ = re.search(r"Id: (\S+)", bloc_).group(1)
    et_ = bloc_.split("Étapes:")[1].split("Solution:")[0]
    ok(len(re.findall(r"\[IMAGE_\d+\]", et_)) >= 2, f"{id_} : au moins deux images dans le corrigé")
    ok(len(list(PLAN_["exercices"].values())[k_]) == len(set(re.findall(r"\[IMAGE_\d+\]", bloc_))), f"{id_} : plan et images alignés")
ok(all(n in F_ and F_[n] for v in PLAN_["exercices"].values() for n in v), "toutes les figures du plan existent")
ok(all(n in PLAN_["alt"] for v in list(PLAN_["exercices"].values()) + list(PLAN_["cours"].values()) for n in v), "textes de remplacement")
ok(len(PLAN_["cours"]["557"]) == COURS.count("[IMAGE_"), "cours : plan et images alignés")
ok(len(PLAN_["fiches"]["495"]) == FICHE.count("[IMAGE_"), "fiche : plan et images alignés")
# niveau 5e : pas de puissances de dix, pas d'année-lumière ni de vitesse de la lumière (4e), pas de « force » ni de gravitation
for mot_ in (r"\b[Ii]ons?\b", r"\batomes?\b", r"\bmolécules?\b", r"\bnewtons?\b", r"\bforces?\b", r"Type brevet", r"10\^", r"année-lumière", r"années-lumière",
             r"vitesse de la lumière", r"gravitation", r"\bgalaxie"):
    ok(re.search(mot_, TOUT) is None, f"niveau 5e : pas de « {mot_} »")
BLOCS_ = [b for b in EXOS.split("\n===\n") if "Id: " in b]
ENONCES_ = [b.split("Énoncé:")[1].split("Étapes:")[0] for b in BLOCS_]
CORRIGES_ = [b.split("Étapes:")[1] for b in BLOCS_]

# ---------------------------------------------------------------- données astronomiques
noms_ = [n for n, *_ in FM.PLANETES]
ok(noms_ == ["Mercure", "Vénus", "Terre", "Mars", "Jupiter", "Saturne", "Uranus", "Neptune"], "ordre des huit planètes")
ok(all(a[1] < b[1] for a, b in zip(FM.PLANETES, FM.PLANETES[1:])), "distances au Soleil croissantes")
ok(all(a[3] < b[3] for a, b in zip(FM.PLANETES, FM.PLANETES[1:])), "durées de révolution croissantes avec la distance")
ok([t for *_, t, _ in FM.PLANETES] == ["rocheuse"] * 4 + ["gazeuse"] * 4, "quatre rocheuses puis quatre gazeuses")
ok(max(FM.PLANETES, key=lambda r: r[2])[0] == "Jupiter" and min(FM.PLANETES, key=lambda r: r[2])[0] == "Mercure", "Jupiter la plus grosse, Mercure la plus petite")
ok(P_["Terre"]["ua"] == 1 and FM.UA_KM == 150, "1 ua = distance Terre – Soleil ≈ 150 millions de km")
ok(abs(FM.SOLEIL_D / P_["Terre"]["diam"] - 109) < 1 and abs(P_["Jupiter"]["diam"] / P_["Terre"]["diam"] - 11) < 0.1, "Soleil ≈ 109 Terres ; Jupiter ≈ 11 Terres")
ok(abs(FM.TERRE_LUNE - 384400) < 1 and abs(P_["Mars"]["rev"] - 687) < 1 and P_["Terre"]["rev"] == 365, "Terre – Lune 384 400 km ; année de Mars 687 j")

# ---------------------------------------------------------------- figures à l'échelle
for n in noms_:
    r_ = FM.r_ech(P_[n]["diam"])
    ok(f"circle ({r_:.3f})" in F_["c_tailles"], f"c_tailles : {n} dessinée avec un rayon de {r_:.3f} cm (1 cm pour 65 000 km)")
    if P_[n]["type"] == "gazeuse":
        ok(f"({P_[n]['ua'] * FM.CM_UA:.3f},0) circle (0.05)" in F_["c_distances"], f"c_distances : {n} placée à {P_[n]['ua']} ua × 0,24 cm")
ok("65~000" in F_["c_tailles"] and FM.KM_CM_T == 65000, "c_tailles : échelle annoncée = échelle utilisée")
ok(all(("non respectées" in F_[f]) for f in ("c_systeme", "en1_ordre", "c_lune", "en8_lune")), "schémas hors échelle signalés")
ok(abs(FM.r_ech(FM.D6["Jupiter"], 60000) / FM.r_ech(FM.D6["Terre"], 60000) - 11) < 0.1, "en6 : Jupiter dessinée 11 fois plus grande que la Terre")
# comète : Soleil au foyer, queue à l'opposé du Soleil
ok(abs(FM.C10 - (FM.A10 ** 2 - FM.B10 ** 2) ** 0.5) < 1e-9 and FM.A10 - FM.C10 > 0.3, "ex10 : le Soleil est au foyer de l’ellipse ; périhélie hors du disque solaire")
d10_ = [((FM.C10 + FM.A10 * math.cos(math.radians(t))) ** 2 + (FM.B10 * math.sin(math.radians(t))) ** 2) ** 0.5 for t in FM.T10]
ok(d10_[2] < d10_[1] < d10_[0], "ex10 : position 3 la plus proche du Soleil, position 1 la plus lointaine")
ok("cyan!12" not in F_["en10_comete"] and F_["ex10_cor"].count("cyan!12") == 2, "ex10 : pas de queue dans l’énoncé ; queues seulement près du Soleil dans le corrigé")
# rotation de la Terre : demi-tour en 12 h
ok("A" in F_["ex3_cor2"] and F_["ex3_cor2"].count("filldraw[fill=red!75!black") == 2, "ex3 : A et B échangent leur côté après 12 h")

# ---------------------------------------------------------------- calculs des exercices
ok([d * 150 for _, d in FM.UA4] == [225.0, 780.0, 1425.0, 4500] and "$1~425$" in CORRIGES_[3], "ex4 : 225, 780, 1 425, 4 500 millions de km")
ok(round(365 / 88, 1) == 4.1 and round(687 / 365, 1) == 1.9, "ex5 : 365 ÷ 88 ≈ 4,1 ; 687 ÷ 365 ≈ 1,9")
ok(round(140000 / 12700) == 11 and round(1400000 / 12700, -1) == 110 and round(12700 / 3500, 1) == 3.6, "ex6 : rapports 11 ; 110 ; 3,6")
ok(30.1 > FM.COULOIR > 19.2 and round(5.2 - 1.5, 1) == 3.7 and round(3.7 * 150) == 555, "ex7 : Neptune hors du couloir ; 3,7 m ; 555 millions de km")
ok(round(365 / 27, 1) == 13.5 and round(150000000 / 384000, -1) == 390, "ex8 : 13,5 tours ; 390 fois")
ok(1.5 * 150 == 225 and round(6800 / 12700, 2) == 0.54, "ex9 : 225 millions de km ; 0,54")
ok(1986 - 1910 == 76 and 1986 + 76 == 2062, "ex10 : 76 ans ; 2062")

# ---------------------------------------------------------------- réponses absentes des énoncés
ok(all(n not in F_["en1_ordre"] for n in noms_), "ex1 : noms des planètes absents de l’énoncé")
ok(all(m not in F_["en2_objets"] for m in ("étoile", "satellite", "planète")), "ex2 : natures absentes du schéma")
ok(all(m not in F_["en3_jour"] for m in ("jour", "nuit")), "ex3 : jour / nuit absents du schéma de l’énoncé")
ok("225" not in ENONCES_[3] + F_["en4_ua"] and "Jupiter" not in F_["en7_maquette"], "ex4, ex7 : résultats absents des énoncés")
ok("$390$" not in ENONCES_[7] and "$225$" not in ENONCES_[8] + F_["en9_mars"] and "$76$" not in ENONCES_[9], "ex8 à ex10 : résultats absents des énoncés")
