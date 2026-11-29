# -*- coding: utf-8 -*-
"""creer_verif.py <dossier_notion> <milieu.py>

Assemble <dossier>/verif_<id>.py = verif_tete.py + <milieu.py> (contrôles propres à la notion) + verif_pied.py.
Le milieu recalcule TOUTES les valeurs écrites dans le cours, la fiche et les corrigés, relit les données des
figures (importer figures/figures.py, voir l'exemple ci-dessous) et exécute les programmes Python.

Exemple de milieu :
    import importlib.util
    spec_ = importlib.util.spec_from_file_location("fig", ICI / "figures" / "figures.py")
    FM = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(FM)
    egal(1.0e-3 / (6.63e-34 * 3.00e8 / 532e-9) / 1e15, 2.675, 3, "photons par seconde")
    ok(lance(BLOCS_PYTHON[0]) == "3.11\\n2.11\\n1.55", "sortie du programme du cours")
    ok("```console\\n3.11\\n2.11\\n1.55\\n```" in COURS, "bloc console du cours")
Pour 10 exercices (5e → CP), définir au début du milieu :
    TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 2 + ["Synthèse"] * 2
Lancer ensuite : PYTHONUTF8=1 python <dossier>/verif_<id>.py   → doit finir par « TOUT EST JUSTE ».
"""
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
dossier, milieu = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
ident = dossier.name.split("_")[0]
texte = ((ICI / "verif_tete.py").read_text(encoding="utf-8") + "\n\n# ================================================================ "
         f"contrôles propres à la notion {ident}\n" + milieu.read_text(encoding="utf-8") + "\n"
         + (ICI / "verif_pied.py").read_text(encoding="utf-8"))
sortie = dossier / f"verif_{ident}.py"
sortie.write_text(texte, encoding="utf-8")
print("écrit :", sortie)
