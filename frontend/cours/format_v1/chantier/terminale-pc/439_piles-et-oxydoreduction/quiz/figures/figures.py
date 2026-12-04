# -*- coding: utf-8 -*-
"""Figures du quiz « Piles et oxydoréduction » (physique-chimie Terminale, notion 439).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils du cours (../../figures/figures.py : pile(), poles(), electrons()). Énoncés : piles avec voltmètre, sans
polarité ; corrigés : pôles, électrons, ions du pont salin en vert.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig439_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}
pile, poles, electrons = _c.pile, _c.poles, _c.electrons
CUIVRE = "fill=otOrange!45"                      # couleur de l'électrode de droite dans pile()


def argent(fig):
    """L'électrode de droite est en argent : gris clair, pas orangé."""
    assert CUIVRE in fig
    return fig.replace(CUIVRE, "fill=otMuted!22")


# --------------------------------------------------------------- b3 : pile fer-cuivre, V sur le cuivre, + 0,78 V (voltmètre : la pile ne débite pas, pas de flèche d électrons)
POINTS["b3"] = dict(U=0.78, borne_V="Cu")
_fe_cu = dict(g=r"\cm{Fe}", d=r"\cm{Cu}", sol_g=r"\cm{Fe^2+}, \cm{SO4^2-}", sol_d=r"\cm{Cu^2+}, \cm{SO4^2-}",
              col_g="otGreen!14", col_d="otNavy!25", appareil="V", affichage=r"$+0{,}78$ V", bornes=("COM", "V"))
FIGURES["b3_enonce"] = pile(**_fe_cu)
FIGURES["b3_corrige"] = pile(**_fe_cu, annot=poles(r"pôle $-$\\anode", r"pôle $+$\\cathode", "otGreenDark")
                             + r"\node[legV,anchor=north] at (2.2,-0.85) {affichage positif :\\la borne V est sur le pôle $+$};" "\n")

# --------------------------------------------------------------- b5 : contact direct fer / ions cuivre(II) (gabarit du cours)
_ct = _c.FIGURES["c_contact"]
for a, b in ((r"{lame de zinc}", r"{lame de fer}"), (r"des ions \cm{Zn^2+} apparaissent", r"des ions \cm{Fe^2+} apparaissent")):
    assert a in _ct, a
    _ct = _ct.replace(a, b)
FIGURES["b5_corrige"] = _ct.replace(r"\end{tikzpicture}",
    r"\node[leg,text=otGreenDark,anchor=north,align=center] at (1.6,-0.75) {contact direct : les électrons passent\\du fer aux ions \cm{Cu^2+}, sans courant utilisable};"
    "\n" r"\end{tikzpicture}")

# --------------------------------------------------------------- c1 : usure d'une pile (cours)
FIGURES["c1_corrige"] = _c.FIGURES["c_usure"].replace(r"\end{axis}",
    r"\node[leg,text=otGreenDark,anchor=south west] at (axis cs:0.05,1.12) {tension maximale : pile neuve};" "\n" r"\end{axis}")

# --------------------------------------------------------------- épreuve : pile étain-argent, V sur l'étain, - 0,94 V
EX = dict(U=-0.94, m_Sn=1.20, M_Sn=118.7, c_Ag=0.080, V=0.0500, I=5.0e-3, F=96500, M_Ag=107.9, duree_h=2.0)
POINTS["ex"] = EX
_sn_ag = dict(g=r"\cm{Sn}", d=r"\cm{Ag}", sol_g=r"\cm{Sn^2+}, \cm{SO4^2-}", sol_d=r"\cm{Ag+}, \cm{NO3-}",
              col_g="otNavy!8", col_d="otNavy!8", appareil="V", affichage=r"$-0{,}94$ V", bornes=("V", "COM"))
FIGURES["ex_enonce"] = argent(pile(**_sn_ag))
FIGURES["x1_corrige"] = argent(pile(**_sn_ag, annot=poles(r"pôle $-$\\anode", r"pôle $+$\\cathode", "otGreenDark")
                                    + r"\node[legV,anchor=north] at (2.2,-0.85) {affichage négatif :\\la borne COM est sur le pôle $+$};" "\n"))
FIGURES["x4_corrige"] = argent(pile(r"\cm{Sn}", r"\cm{Ag}", r"\cm{Sn^2+}, \cm{SO4^2-}", r"\cm{Ag+}, \cm{NO3-}",
                                    appareil="R",
                                    annot=poles(r"pôle $-$", r"pôle $+$", "otGreenDark") + electrons(True, "otGreenDark")
                                    + r"\draw[fleche,otGreenDark] (2.7,2.95) -- (1.7,2.95); \node[legV,anchor=south] at (2.2,3.02) {\cm{NO3-}};" "\n"
                                    + r"\draw[fleche,otGreenDark] (1.7,2.08) -- (2.7,2.08); \node[legV,anchor=north] at (2.2,1.98) {\cm{K+}};" "\n"
                                    + r"\node[legV,anchor=north] at (0,-0.85) {\cm{Sn -> Sn^2+ + 2 e-}};" "\n"
                                    + r"\node[legV,anchor=north] at (4.4,-0.85) {\cm{Ag+ + e- -> Ag}};" "\n"))
