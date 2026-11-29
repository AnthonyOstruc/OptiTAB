# -*- coding: utf-8 -*-
"""Planches de relecture des captures téléphone (bandes de 1 600 px côte à côte)."""
import sys
from pathlib import Path

from PIL import Image

ICI = Path(__file__).resolve().parent / "captures_refonte"


def bandes(fichiers, h=1600):
    out = []
    for f in fichiers:
        im = Image.open(ICI / f).convert("RGB")
        for y in range(0, im.height, h):
            out.append(im.crop((0, y, im.width, min(y + h, im.height))))
    return out


def planche(nom, fichiers, par=5):
    b = bandes(fichiers)
    for i in range(0, len(b), par):
        g = b[i:i + par]
        W = sum(x.width for x in g) + 12 * (len(g) - 1)
        H = max(x.height for x in g)
        P = Image.new("RGB", (W, H), (60, 60, 60))
        x = 0
        for im in g:
            P.paste(im, (x, 0))
            x += im.width + 12
        P.save(ICI.parent / f"139_planche_{nom}_{i // par + 1}.png")


if __name__ == "__main__":
    if "--passe2" in sys.argv:
        planche("p2_cours", ["mobile-c147-%d.png" % k for k in range(1, 5)] + ["mobile-f210-1.png", "mobile-f210-2.png"])
        planche("p2_enonces", ["mobile-ex%02d-enonce.png" % k for k in range(1, 11)])
        planche("p2_corriges", ["mobile-ex%02d-etapes.png" % k for k in (1, 5, 6, 8)])
    else:
        planche("cours", ["mobile-c147-%d.png" % k for k in range(1, 5)] + ["mobile-f210-1.png", "mobile-f210-2.png"])
        planche("exos", ["mobile-ex01-enonce.png", "mobile-ex02-enonce.png"]
                + ["mobile-ex%02d-etapes.png" % k for k in range(1, 11)])
