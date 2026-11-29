# -*- coding: utf-8 -*-
"""Données de la notion 441 (électrolyse) : source unique des énoncés, figures et contrôles."""
F = 96500.0          # C/mol
VM = 24.0            # L/mol (20 °C, 1 bar)
M = {"Cu": 63.5, "Ag": 107.9, "Zn": 65.4, "Al": 27.0, "Pb": 207.2, "Li": 6.9, "H2": 2.0, "C": 12.0, "CO2": 44.0}
RHO = {"Cu": 8.96, "Zn": 7.14}   # g/cm3

def n_e(I, t):
    return I * t / F
