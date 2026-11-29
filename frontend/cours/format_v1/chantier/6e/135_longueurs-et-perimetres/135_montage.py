# -*- coding: utf-8 -*-
"""Planches de relecture des captures téléphone (bandes de 1 200 px côte à côte)."""
import sys
from PIL import Image
from pathlib import Path
ICI = Path(__file__).resolve().parent / "captures_refonte"
def bandes(fichiers, h=1200):
    out = []
    for f in fichiers:
        im = Image.open(ICI / f).convert("RGB")
        for y in range(0, im.height, h):
            out.append(im.crop((0, y, im.width, min(y + h, im.height))))
    return out
def planche(nom, fichiers, par=4):
    b = bandes(fichiers)
    for i in range(0, len(b), par):
        g = b[i:i + par]
        W = sum(x.width for x in g) + 10 * (len(g) - 1)
        H = max(x.height for x in g)
        P = Image.new("RGB", (W, H), (60, 60, 60))
        x = 0
        for im in g:
            P.paste(im, (x, 0)); x += im.width + 10
        P.save(ICI.parent / f"135_planche_{nom}_{i // par + 1}.png")
planche("cours", ["mobile-c137-%d.png" % k for k in range(1, 6)] + ["mobile-f208-1.png", "mobile-f208-2.png"])
planche("exos", ["mobile-ex01-enonce.png", "mobile-ex01-etapes.png", "mobile-ex05-etapes.png", "mobile-ex07-etapes.png", "mobile-ex08-etapes.png", "mobile-ex10-etapes.png"])
