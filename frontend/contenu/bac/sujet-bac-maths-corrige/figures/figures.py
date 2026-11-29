# -*- coding: utf-8 -*-
"""Figures de la page « Sujet de bac de maths corrigé » (ressources gratuites, rubrique bac).

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/bac/sujet-bac-maths-corrige --planche --jobs 1

Les figures du sujet sont celles du sujet 02 de la notion 369 (Terminale, « Sujets type bac »),
définies et contrôlées dans cours/format_v1/chantier/terminale/369_sujets-type-bac/figures/figures.py
(valeurs calculées, recontrôlées par verif_sujets.py) : on les reprend telles quelles, sans les recopier.
Seule la carte d'aperçu (vignette) est propre à cette page.
"""
import importlib.util
from pathlib import Path

ICI = Path(__file__).resolve().parent
SOURCE = ICI.parents[3] / "cours" / "format_v1" / "chantier" / "terminale" / "369_sujets-type-bac" / "figures" / "figures.py"
_spec = importlib.util.spec_from_file_location("figures_bac_369", SOURCE)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)

PREAMBULE_EXTRA = _mod.PREAMBULE_EXTRA

# Ordre des [IMAGE_k] de la page : énoncé (1 à 3), puis corrigé (4 à 12).
NOMS = ["s02_arbre_enonce", "s02_tetra_enonce", "s02_courbe_enonce", "s02_arbre", "s02_binomiale", "s02_bt",
        "s02_tetra", "s02_suite", "s02_edo", "s02_variations", "s02_tangente", "s02_aire"]
FIGURES = {nom: _mod.FIGURES[nom] for nom in NOMS}

# Carte d'aperçu : une copie de sujet avec ses quatre exercices et leurs points.
_EXOS = [("Ex. 1", "Probabilités", "5 pts"), ("Ex. 2", "Géométrie dans l’espace", "4 pts"),
         ("Ex. 3", "Suite, équation différentielle", "4 pts"), ("Ex. 4", "Fonction logarithme", "5 pts")]


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Bac de maths : sujet corrigé};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Spécialité Terminale · 4 heures · sur 20};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    for k, (ex, theme, pts) in enumerate(_EXOS):
        y = 3.0 - 0.66 * k
        t.append(rf"\node[anchor=base west, text=otGreenDark, inner sep=0pt, font=\otRegular\bfseries\fontsize{{11}}{{13}}\selectfont] at (0.45,{y:.2f}) {{{ex}}};")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (1.65,{y:.2f}) {{{theme}}};")
        t.append(rf"\node[anchor=base east, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{{11}}{{13}}\selectfont] at (8.45,{y:.2f}) {{{pts}}};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,0.4) {Langue : 2 pts · corrigé détaillé};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES["carte_sujet_bac"] = carte()
