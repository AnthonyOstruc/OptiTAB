import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
FV1 = ICI.parent.parent.parent
M = pathlib.Path(r"C:/Users/SWEELCO-AT/.claude/projects/c--Users-SWEELCO-AT-Desktop-SWINDER-OptiTABV2/memory")
p = ICI / "figures" / "plan.json"
d = json.loads(p.read_text(encoding="utf-8"))
d["exercices"] = {str(6575 + int(k.split("-")[1])): v for k, v in d["exercices"].items()}
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
r = ICI / "RAPPORT.md"
t = r.read_text(encoding="utf-8").replace("- [ ]", "- [x]").replace("; [ ]", "; [x]")
t += ("\n## Bilan (23/11 13 h 41)\nEn ligne et actif. 12 exos 6576–6587 (plan.json converti en Id). 37 schémas (4 cours, 12 énoncés, "
      "21 corrigés ; ex6_cor2 mélange Hg + Na ajouté ; ombre/pénombre recalculées). verif_512 : 805 contrôles ; pédagogie : cours 14 112 car. ; "
      "MathJax : 457 formules, 0 erreur ; controle_base : 12 OK, cours 14 083 car., 4 images.\n")
r.write_text(t, encoding="utf-8")
f = FV1 / "FILE_PC_SECONDE.md"
s = f.read_text(encoding="utf-8")
a = "| 14 | Lumière et spectres | — | à créer |"
assert s.count(a) == 1
s = s.replace(a, "| 14 | Lumière et spectres | 512 (cours 514, fiche 452) | EN LIGNE et ACTIF (23/11 13 h 41) |")
s = s.rstrip("\n") + ("\n- 2026-11-23 13 h 41 : 512 « Lumière et spectres » ÉCRIT DE ZÉRO et ACTIVÉ (cours 514 : 14,1 k, 4 figures : ombre portée par "
                      "rayons limites, spectre visible coloré calculé depuis λ avec UV/IR, profils de Planck pour 3 températures, spectre continu et raies "
                      "de l’hydrogène ; fiche 452 ; 12 exos 6576–6587, 37 schémas dont 21 dans les corrigés (ombre et pénombre d’une source étendue "
                      "calculées, chambre noire par Thalès, raies H, He, Na, Hg, feux d’artifice) ; verif_512 : 805 contrôles (couleurs des raies, "
                      "maximums de Planck, programmes, conversions) ; MathJax 457 formules, 0 erreur). Suivant : chapitre 15 « Réfraction et dispersion ».\n")
f.write_text(s, encoding="utf-8")
m = M / "site-pc-seconde.md"
s = m.read_text(encoding="utf-8")
s = s.replace("chapitres 1 à 13 (499 → 511) écrits, publiés et activés ; GO PERMANENT : enchaîner 14 → 17",
              "chapitres 1 à 14 (499 → 512) écrits, publiés et activés ; GO PERMANENT : enchaîner 15 → 17")
lignes = s.split("\n")
i = max(k for k, l in enumerate(lignes) if l.startswith("- 511 "))
lignes.insert(i + 1, "- 512 « Lumière et spectres » (cours 514, fiche 452, exos 6576–6587, 805 contrôles) : publié et ACTIVÉ 23/11 13 h 41. "
                     "Couleurs des spectres : rgb(λ) (Bruton) + fill={rgb,255:red,…}, fond noir pour les raies (texte jamais dessus) ; profils de Planck "
                     "planck(λ, T) normalisés par profil ; ombre() avec source étendue (ombre ±0,4, pénombre ±1,6 vérifiées par la vérif) ; pas de spectre "
                     "d’absorption ni de loi de Wien en Seconde ; les types d’exercices sont vérifiés (3 D, 4 E, 3 P, 2 TE).")
m.write_text("\n".join(lignes), encoding="utf-8")
idx = M / "MEMORY.md"
t = idx.read_text(encoding="utf-8")
a = "ctx 57 ACTIF ; 499 → 511 en ligne et actifs (511 « Émission et perception d’un son », exos 6564–6575, 23/11 13 h 15 ; 508 repris à 11 h 17)"
assert t.count(a) == 1
t = t.replace(a, "ctx 57 ACTIF ; 499 → 512 en ligne et actifs (512 « Lumière et spectres », exos 6576–6587, 23/11 13 h 41 ; 508 repris à 11 h 17)")
idx.write_text(t, encoding="utf-8")
print("ok")
