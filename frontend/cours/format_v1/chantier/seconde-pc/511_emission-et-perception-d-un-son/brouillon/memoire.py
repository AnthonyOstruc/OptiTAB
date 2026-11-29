import pathlib

M = pathlib.Path(r"C:/Users/SWEELCO-AT/.claude/projects/c--Users-SWEELCO-AT-Desktop-SWINDER-OptiTABV2/memory")
p = M / "site-pc-seconde.md"
s = p.read_text(encoding="utf-8")
s = s.replace("chapitres 1 à 12 (499 → 510) écrits, publiés et activés ; GO PERMANENT : enchaîner 13 → 17",
              "chapitres 1 à 13 (499 → 511) écrits, publiés et activés ; GO PERMANENT : enchaîner 14 → 17")
lignes = s.split("\n")
i = max(k for k, l in enumerate(lignes) if l.startswith("- 510 "))
lignes.insert(i + 1, "- 511 « Émission et perception d’un son » (cours 513, fiche 451, exos 6564–6575, 1036 contrôles) : publié et ACTIVÉ 23/11 13 h 15 ; "
                     "thème 142 « Ondes et signaux » créé par creer_pc_seconde.py 13 et activé avec la notion. Oscillogrammes par ecran() + periodique() "
                     "(sinus, flûte, violon = sommes d’harmoniques), cote_haut() pour les périodes ; fréquences sur échelle log (graduations en puissances de 10) ; "
                     "échelle dB echelle_db() avec étiquettes espacées ≥ 0,36 cm ; règle 85 dB / 8 h, ÷2 tous les +3 dB. Niveau d’intensité sonore : qualitatif en Seconde (pas de formule log). "
                     "Piège répété : le heredoc bash divise les antislashs (\\\\times → tabulation) → toute modification avec antislash via l’outil Write ou Edit.")
p.write_text("\n".join(lignes), encoding="utf-8")
m = M / "MEMORY.md"
t = m.read_text(encoding="utf-8")
a = "ctx 57 ACTIF ; 499 → 510 en ligne et actifs (510 « Le principe d’inertie », exos 6552–6563, 23/11 12 h 46 ; 508 repris à 11 h 17)"
assert t.count(a) == 1
t = t.replace(a, "ctx 57 ACTIF ; 499 → 511 en ligne et actifs (511 « Émission et perception d’un son », exos 6564–6575, 23/11 13 h 15 ; 508 repris à 11 h 17)")
m.write_text(t, encoding="utf-8")
print("ok")
