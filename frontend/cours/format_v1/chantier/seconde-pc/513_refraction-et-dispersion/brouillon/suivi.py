import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
FV1 = ICI.parent.parent.parent
M = pathlib.Path(r"C:/Users/SWEELCO-AT/.claude/projects/c--Users-SWEELCO-AT-Desktop-SWINDER-OptiTABV2/memory")
p = ICI / "figures" / "plan.json"
d = json.loads(p.read_text(encoding="utf-8"))
d["exercices"] = {str(6587 + int(k.split("-")[1])): v for k, v in d["exercices"].items()}
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
r = ICI / "RAPPORT.md"
t = r.read_text(encoding="utf-8").replace("- [ ]", "- [x]").replace("; [ ]", "; [x]")
t += ("\n## Bilan (23/11 14 h 06)\nEn ligne et actif. 12 exos 6588–6599 (plan.json converti en Id). 33 schémas (4 cours, 12 énoncés, "
      "17 corrigés ; périscope corrigé : deux miroirs « \\ » parallèles ; ex7_cor2 ajouté pour la face courbe). verif_513 : 909 contrôles "
      "(chaque angle de réfraction, sens de dispersion du prisme, point de réfraction du poisson, programmes) ; pédagogie : cours 14 028 car. ; "
      "MathJax : 538 formules, 0 erreur ; controle_base : 12 OK, 4 images au cours.\n")
r.write_text(t, encoding="utf-8")
f = FV1 / "FILE_PC_SECONDE.md"
s = f.read_text(encoding="utf-8")
a = "| 15 | Réfraction et dispersion | — | à créer |"
assert s.count(a) == 1
s = s.replace(a, "| 15 | Réfraction et dispersion | 513 (cours 515, fiche 453) | EN LIGNE et ACTIF (23/11 14 h 06) |")
s = s.rstrip("\n") + ("\n- 2026-11-23 14 h 06 : 513 « Réfraction et dispersion » ÉCRIT DE ZÉRO et ACTIVÉ (cours 515 : 14,0 k, 4 figures : lois de "
                      "Snell-Descartes air/eau à 50°, droite sin i2 = f(sin i1), indice du flint selon λ (Cauchy), prisme avec réfraction vectorielle exacte "
                      "pour 6 couleurs ; fiche 453 ; 12 exos 6588–6599, 33 schémas dont 17 dans les corrigés ; tous les rayons tracés avec les angles "
                      "calculés ; relecture : périscope corrigé (miroirs « \\ » parallèles, sinon la lumière remonte) ; verif_513 : 909 contrôles ; "
                      "MathJax 538 formules, 0 erreur). Suivant : chapitre 16 « Lentilles minces et vision ».\n")
f.write_text(s, encoding="utf-8")
m = M / "site-pc-seconde.md"
s = m.read_text(encoding="utf-8")
s = s.replace("chapitres 1 à 14 (499 → 512) écrits, publiés et activés ; GO PERMANENT : enchaîner 15 → 17",
              "chapitres 1 à 15 (499 → 513) écrits, publiés et activés ; GO PERMANENT : enchaîner 16 → 17")
lignes = s.split("\n")
i = max(k for k, l in enumerate(lignes) if l.startswith("- 512 "))
lignes.insert(i + 1, "- 513 « Réfraction et dispersion » (cours 515, fiche 453, exos 6588–6599, 909 contrôles) : publié et ACTIVÉ 23/11 14 h 06. "
                     "dioptre() trace incident / réfléchi / réfracté avec refr() ; symboles d’angles dans les arcs, valeurs en légende (sinon le détecteur refuse) ; "
                     "prisme par refr_vec() (réfraction vectorielle) + Cauchy ; pas de réflexion totale en Seconde (seulement « sinus > 1 : pas de rayon réfracté »). "
                     "Piège relevé à la relecture : un miroir « / » renvoie vers le haut un rayon horizontal → périscope = deux miroirs « \\ » ; la vérif le contrôle.")
m.write_text("\n".join(lignes), encoding="utf-8")
idx = M / "MEMORY.md"
t = idx.read_text(encoding="utf-8")
a = "ctx 57 ACTIF ; 499 → 512 en ligne et actifs (512 « Lumière et spectres », exos 6576–6587, 23/11 13 h 41 ; 508 repris à 11 h 17)"
assert t.count(a) == 1
t = t.replace(a, "ctx 57 ACTIF ; 499 → 513 en ligne et actifs (513 « Réfraction et dispersion », exos 6588–6599, 23/11 14 h 06 ; 508 repris à 11 h 17)")
idx.write_text(t, encoding="utf-8")
print("ok")
