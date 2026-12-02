# -*- coding: utf-8 -*-
"""Figures du quiz « Probabilités conditionnelles et succession d'épreuves » (Terminale, notion 179).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Arbres : outil commun outils/quiz_arbres.py (probabilités posées à côté des branches, jamais dessus).
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "outils"))
from quiz_arbres import arbre  # noqa: E402

FIGURES = {}
POINTS = {}
B, NB = "B", r"\overline{B}"

# --------------------------------------------------------------- a3 : P(A) = 0,3 ; P_A(B) = 0,6 ; P_Abar(B) = 0,2
A3 = [("A", "0{,}3", [(B, "0{,}6", []), (NB, "0{,}4", [])]),
      (r"\overline{A}", "0{,}7", [(B, "0{,}2", []), (NB, "0{,}8", [])])]
FIGURES["a3_enonce"], _ = arbre(A3, dx=2.0, dy=0.62)
FIGURES["a3_corrige"], _ = arbre(A3, dx=2.0, dy=0.62, vert=lambda ch: ch[-1] == B,
                                 feuille=lambda ch: ({"A": r"$0{,}18$", r"\overline{A}": r"$0{,}14$"}[ch[0]] if ch[-1] == B else ""))
POINTS["a3"] = {"PA": 0.3, "PAB": 0.6, "PAbB": 0.2}

# --------------------------------------------------------------- b5 : trois tirs réussis avec la probabilité 0,7
def tirs(n):
    return [] if n == 0 else [("S", "0{,}7", tirs(n - 1)), ("E", "0{,}3", tirs(n - 1))]


deux = lambda ch: ch.count("S") == 2
FIGURES["b5_corrige"], feuilles = arbre(tirs(3), dx=1.75, dy=0.5, vert=deux,
                                        feuille=lambda ch: r"$0{,}147$" if deux(ch) else "")
POINTS["b5"] = [ch for ch in feuilles if deux(ch)]

# --------------------------------------------------------------- épreuve : ordinateur (60 %) / téléphone (40 %), achat 5 % / 3 %
ACH, NACH = "A", r"\overline{A}"
EX = [("O", "0{,}6", [(ACH, "0{,}05", []), (NACH, "0{,}95", [])]),
      ("T", "0{,}4", [(ACH, "0{,}03", []), (NACH, "0{,}97", [])])]
FIGURES["ex_contexte"], _ = arbre(EX, dx=2.0, dy=0.62)
FIGURES["x2_corrige"], _ = arbre(EX, dx=2.0, dy=0.62, vert=lambda ch: ch[-1] == ACH,
                                 feuille=lambda ch: ({"O": r"$0{,}03$", "T": r"$0{,}012$"}[ch[0]] if ch[-1] == ACH else ""))
