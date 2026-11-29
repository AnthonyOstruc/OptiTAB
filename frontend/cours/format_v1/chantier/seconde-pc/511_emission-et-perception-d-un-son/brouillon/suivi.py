import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
FV1 = ICI.parent.parent.parent
# plan.json : clés nouveau-N -> Id réels
p = ICI / "figures" / "plan.json"
d = json.loads(p.read_text(encoding="utf-8"))
d["exercices"] = {str(6563 + int(k.split("-")[1])): v for k, v in d["exercices"].items()}
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
# RAPPORT
r = ICI / "RAPPORT.md"
t = r.read_text(encoding="utf-8").replace("- [ ]", "- [x]").replace("; [ ]", "; [x]")
t += ("\n## Bilan (23/11 13 h 15)\nEn ligne et actif (thème 142 « Ondes et signaux » activé avec la notion). 12 exos 6564–6575 "
      "(plan.json converti en Id). 40 schémas (5 cours, 12 énoncés, 23 corrigés, dont ex6_cor2 et ex11_cor3 ajoutés pour les "
      "questions de timbre et d’émission). verif_511 : 1036 contrôles ; pédagogie : cours 14 607 car., corrigé moyen 3 164 car. ; "
      "MathJax : 687 formules, 0 erreur ; controle_base : 12 OK, cours 14 566 car., 5 images.\n")
r.write_text(t, encoding="utf-8")
# FILE_PC_SECONDE.md
f = FV1 / "FILE_PC_SECONDE.md"
s = f.read_text(encoding="utf-8")
a = "| 13 | Émission et perception d’un son | — | à créer |"
assert s.count(a) == 1
s = s.replace(a, "| 13 | Émission et perception d’un son | 511 (cours 513, fiche 451) | EN LIGNE et ACTIF (23/11 13 h 15) |")
s = s.rstrip("\n") + ("\n- 2026-11-23 13 h 15 : 511 « Émission et perception d’un son » ÉCRIT DE ZÉRO et ACTIVÉ (nouveau thème 142 « Ondes et signaux », "
                      "activé avec la notion ; cours 513 : 14,6 k, 5 figures : haut-parleur et compressions/dilatations calculées, période sur un "
                      "oscillogramme, hauteur et timbre (sinus / somme d’harmoniques), domaines de fréquences sur échelle logarithmique, échelle des "
                      "niveaux en dB avec zones de danger ; fiche 451 ; 12 exos 6564–6575, 40 schémas dont 23 dans les corrigés ; oscillogrammes "
                      "calculés, lectures écrites dans les énoncés ; verif_511 : 1036 contrôles (programmes, échos, règle des 3 dB, cohérence "
                      "figures/énoncés) ; MathJax 687 formules, 0 erreur). Suivant : chapitre 14 « Lumière et spectres ».\n")
f.write_text(s, encoding="utf-8")
print("ok")
