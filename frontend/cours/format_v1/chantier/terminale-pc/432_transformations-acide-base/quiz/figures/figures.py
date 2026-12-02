# -*- coding: utf-8 -*-
"""Figures du quiz « Transformations acide-base » (physique-chimie Terminale, notion 432).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils et styles du cours (../../figures/figures.py : schémas de Lewis, échelle de pH). Réponses en vert ;
aucun texte sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig432_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}

# b5 : acide éthanoïque et ion éthanoate (groupes caractéristiques en vert)
FIGURES["b5_corrige"] = _c.lewis_ligne(_c.LEWIS_ACIDE_ETH, _c.LEWIS_ETHANOATE, "acide éthanoïque", "ion éthanoate",
                                       "groupe carboxyle", "groupe carboxylate")

# c3 : [H3O+] = 2,0 × 10^-3 mol/L -> pH = 2,70
POINTS["c3"] = 2.70
FIGURES["c3_corrige"] = _c.echelle_ph([(2.70, r"notre solution : pH $= 2{,}70$", 2.7)], couleur="otGreenDark")

# épreuve : piscine, pH 7,8 puis 7,2 (plage recommandée 7,0 à 7,4)
POINTS["ex"] = (7.8, 7.2)
FIGURES["x2_corrige"] = _c.echelle_ph([(7.8, r"avant : pH $= 7{,}8$", 8.9), (7.2, r"après : pH $= 7{,}2$", 6.1)],
                                      couleur="otGreenDark")

# ====================================================================== schémas ajoutés (consigne du 02/12 : schémas
# nécessaires dans les énoncés et les corrigés de physique-chimie)


def transfert(a1, b1, b2, a2):
    """Transfert d'un ion H+ de l'acide 1 vers la base 2 (gabarit du cours c_transfert)."""
    t = _c.FIGURES["c_transfert"]
    for ancien, cle in ((r"\cm{CH3COO-}", "@B1@"), (r"\cm{CH3COOH}", "@A1@"), (r"\cm{NH4+}", "@A2@"), (r"\cm{NH3}", "@B2@")):
        assert ancien in t, ancien
        t = t.replace(ancien, r"\cm{" + cle + "}")
    for cle, esp in (("@A1@", a1), ("@B1@", b1), ("@B2@", b2), ("@A2@", a2)):
        t = t.replace(cle, esp)
    return t


POINTS["transferts"] = {"a5": ("HCOOH", "HCOO-", "CH3NH2", "CH3NH3+"), "x4": ("HSO4-", "SO4^2-", "H2O", "H3O+")}
FIGURES["a5_corrige"] = transfert(*POINTS["transferts"]["a5"])
FIGURES["x4_corrige"] = transfert(*POINTS["transferts"]["x4"])

# b1 : les deux espèces amphotères du cours (eau, ion hydrogénocarbonate)
FIGURES["b1_corrige"] = _c.FIGURES["c_amphotere"]

# b3 : schéma de Lewis de la méthylamine, doublet non liant en vert
FIGURES["b3_corrige"] = _c.lewis_seul(
    r"{\setchemfig{atom sep=1.9em}\dnlVert\chemfig{H-C(-[2]H)(-[6]H)-\charge{90=\|}{N}(-[6]H)-H}}",
    "méthylamine", r"6 liaisons + 1 doublet non liant = 7 doublets")

# c1, c2 : échelle de pH
FIGURES["c1_corrige"] = _c.echelle_ph([(3.0, r"pH $= 3{,}00$", 3.0)], couleur="otGreenDark")
FIGURES["c2_corrige"] = _c.echelle_ph([(4.0, r"$[\ce{H3O+}] = 10^{-4}$ : pH $= 4$", 4.8),
                                       (2.0, r"$\times 100$ : pH $= 2$", 1.6)], couleur="otGreenDark")

# c4 : dilution d'un facteur 10 (10,0 mL dans une fiole de 100,0 mL), schéma du cours
FIGURES["c4_corrige"] = _c.FIGURES["c_dilution"]

# x8 : schéma de Lewis de HClO, liaison O–H en vert
FIGURES["x8_corrige"] = _c.lewis_seul(
    r"{\setchemfig{atom sep=2.2em}\chemfig{\G{H}-[" + _c.VB + r"]\charge{90=\|,270=\|}{\G{O}}-\charge{0=\|,90=\|,270=\|}{Cl}}}",
    "acide hypochloreux", r"l'ion \cm{H+} cédé vient de la liaison O{-}H")
