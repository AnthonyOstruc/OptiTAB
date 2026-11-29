import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
FV1 = ICI.parent.parent.parent
M = pathlib.Path(r"C:/Users/SWEELCO-AT/.claude/projects/c--Users-SWEELCO-AT-Desktop-SWINDER-OptiTABV2/memory")

# plan.json : clés nouveau-N -> Id réels (6601 → 6612)
p = ICI / "figures" / "plan.json"
d = json.loads(p.read_text(encoding="utf-8"))
if any(k.startswith("nouveau-") for k in d["exercices"]):
    d["exercices"] = {str(6600 + int(k.split("-")[1])): v for k, v in d["exercices"].items()}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

r = ICI / "RAPPORT.md"
t = r.read_text(encoding="utf-8").replace("- [ ]", "- [x]").replace("; [ ]", "; [x]")
t += ("\n## Bilan (23/11 14 h 41)\nEn ligne et actif. 12 exos 6601–6612 (plan.json converti en Id). 37 schémas (4 cours, 12 énoncés, "
      "21 corrigés : un par rayon particulier à l’ex. 3, axe orienté à l’ex. 9 Q1, accommodation à l’ex. 11). Toutes les constructions "
      "à l’échelle, positions d’image calculées pour que les trois rayons se coupent exactement. Relecture : ex. 9 passé à f′ = 6,0 cm "
      "(ses valeurs reprenaient l’exemple du cours) ; ex. 11 : pointe de l’image remise exactement sur le rayon passant par O "
      "(erreur trouvée par la vérif). verif_514 : 965 contrôles (rayons par O, images sur les rayons, énoncés sans réponse, "
      "programmes) ; cours 14 208 car. ; corrigé moyen 3 014 car. ; MathJax 545 formules, 0 erreur ; controle_base : 12 OK, 4 images au cours.\n")
r.write_text(t, encoding="utf-8")

f = FV1 / "FILE_PC_SECONDE.md"
s = f.read_text(encoding="utf-8")
a = "| 16 | Lentilles minces et vision | — | à créer |"
assert s.count(a) == 1
s = s.replace(a, "| 16 | Lentilles minces et vision | 514 (cours 516, fiche 454) | EN LIGNE et ACTIF (23/11 14 h 41) |")
s = s.rstrip("\n") + ("\n- 2026-11-23 14 h 41 : 514 « Lentilles minces et vision » ÉCRIT DE ZÉRO et ACTIVÉ (cours 516 : 14,2 k, 4 figures : "
                      "foyer image, trois rayons particuliers, construction à l’échelle, œil réel et œil réduit ; tableau œil / appareil photo ; "
                      "fiche 454 ; 12 exos 6601–6612, 37 schémas dont 21 dans les corrigés ; verif_514 : 965 contrôles dont rayons passant "
                      "exactement par O et pointes d’image sur les rayons ; MathJax 545 formules, 0 erreur). Suivant : chapitre 17 « Signaux et capteurs ».\n")
f.write_text(s, encoding="utf-8")

m = M / "site-pc-seconde.md"
s = m.read_text(encoding="utf-8")
a = "chapitres 1 à 15 (499 → 513) écrits, publiés et activés ; GO PERMANENT : enchaîner 16 → 17"
assert s.count(a) == 1
s = s.replace(a, "chapitres 1 à 16 (499 → 514) écrits, publiés et activés ; GO PERMANENT : enchaîner 17 (dernier)")
lignes = s.split("\n")
i = max(k for k, l in enumerate(lignes) if l.startswith("- 513 "))
lignes.insert(i + 1, "- 514 « Lentilles minces et vision » (cours 516, fiche 454, exos 6601–6612, 965 contrôles) : publié et ACTIVÉ 23/11 14 h 41. "
                     "construction() + image_de() : positions d’image calculées (relation de conjugaison en interne, jamais écrite : hors programme) "
                     "pour que les 3 rayons se coupent exactement ; un schéma par rayon particulier ; vérif = chaque rayon unique (œil, appareil, "
                     "projecteur) passe par O ET la pointe de l’image est sur ce rayon (bug trouvé : décalage de la lentille oublié). "
                     "Valeurs des exercices différentes de celles du cours (ex. 9 changé pour ça).")
m.write_text("\n".join(lignes), encoding="utf-8")

idx = M / "MEMORY.md"
t = idx.read_text(encoding="utf-8")
a = "ctx 57 ACTIF ; 499 → 513 en ligne et actifs (513 « Réfraction et dispersion », exos 6588–6599, 23/11 14 h 06 ; 508 repris à 11 h 17)"
assert t.count(a) == 1
t = t.replace(a, "ctx 57 ACTIF ; 499 → 514 en ligne et actifs (514 « Lentilles minces et vision », exos 6601–6612, 23/11 14 h 41 ; 508 repris à 11 h 17)")
idx.write_text(t, encoding="utf-8")
print("ok")
