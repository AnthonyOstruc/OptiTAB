# -*- coding: utf-8 -*-
"""Ajoute un paragraphe au RAPPORT.md d'un chapitre et une ligne au FILE_<niveau>.md, en gardant les fins de ligne.

    python noter_suivi.py <dossier_chapitre> <FILE_xx.md> <fichier_texte_rapport> "<ligne du FILE>"
"""
import sys
from pathlib import Path


def ajouter(chemin, texte):
    t = chemin.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in t else "\n"
    chemin.write_bytes((t.rstrip() + nl + texte.replace("\r\n", "\n").replace("\n", nl) + nl).encode("utf-8"))


dossier, file_md, rapport_txt, ligne = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
ajouter(dossier / "RAPPORT.md", "\n" + rapport_txt.read_text(encoding="utf-8").strip())
ajouter(file_md, ligne)
print("noté")
