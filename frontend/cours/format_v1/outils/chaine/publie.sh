#!/usr/bin/env bash
# publie.sh <niveau> <dossier relatif à format_v1> <id_notion>
# Publication BLOQUÉE tant que tout n'est pas propre :
#   1. verif_<id>.py doit finir par « TOUT EST JUSTE »
#   2. controle_pedagogie.py doit dire « conforme »
#   3. verifier_notion.py doit dire « OK »
#   4. controle_apercu.mjs (rendu du site, format téléphone) : 0 débordement, 0 erreur de formule, 0 image manquante
# Alors seulement : etat.json -> « pret », puis publier_lot.ps1 (import en PRODUCTION, avec sauvegarde automatique).
# Écrit en base de PRODUCTION : ne lancer qu'avec l'accord du propriétaire pour la session.
set -u
CH="$(cd "$(dirname "$0")" && pwd)"
cd "$CH/../.." || exit 1          # frontend/cours/format_v1
N=$1; D=$2; I=$3
R=$(cd "$D" && PYTHONUTF8=1 python "verif_$I.py" 2>&1 | tail -1); echo "verif : $R"
P=$(PYTHONUTF8=1 python outils/controle_pedagogie.py "$D" 2>&1 | tail -1); echo "pédagogie : $P"
if ! echo "$R" | grep -q "TOUT EST JUSTE" || ! echo "$P" | grep -q "conforme"; then echo "PUBLICATION BLOQUÉE"; exit 1; fi
T=$(mktemp -d "${TEMP:-/tmp}/publie.XXXXXX")     # dossier propre à ce lancement : deux sessions qui publient en même temps ne s’écrasent plus
# 5. Toutes les formules passées dans MathJax 3.2.2, le moteur du site (KaTeX accepte des formules que MathJax refuse,
#    ex. \mathrm{M_iM_{i+1}} : « Double subscripts »). Ajouté le 23/11 après une erreur vue en ligne au chapitre 508.
F=$(PYTHONUTF8=1 python "$CH/extraire_formules.py" "$T/formules.txt" "$D" > /dev/null && node "$CH/test_mathjax.cjs" "$(cd ../.. && pwd)" "$T/formules.txt" 2>&1)
echo "$F" | tail -1
if ! echo "$F" | tail -1 | grep -q ", 0 erreur"; then echo "PUBLICATION BLOQUÉE (formules refusées par MathJax)"; echo "$F" | head -8; exit 1; fi
v=$(PYTHONUTF8=1 timeout 300 python outils/verifier_notion.py "$D" 2>&1 | tail -1); echo "notion :$v"
timeout 420 node outils/controle_apercu.mjs "$D/apercu.html" --rapide > "$T/ca.out" 2> "$T/ca.err"; c=$?
echo "aperçu : code=$c lignes=$(grep -c '^\[' "$T/ca.out")"
bad=$(grep "^\[" "$T/ca.out" | grep -v "débordement 0px · erreurs formule 0 · \$ bruts 0 · images manquantes 0 · blocs en erreur 0 · éléments trop larges 0")
if [ -n "$bad" ] || [ "$(echo "$v" | grep -c OK)" = "0" ]; then
  echo "PUBLICATION BLOQUÉE"; echo "$bad" | head; grep "^    " "$T/ca.out" | head -5
  echo "(si « Id d'exercice inconnu en ligne » : relancer exporter.py <id> pour rafraîchir source_en_ligne/)"
  exit 1
fi
PYTHONUTF8=1 python "$CH/pret.py" "$D" && timeout 900 powershell -ExecutionPolicy Bypass -File outils/publier_lot.ps1 "$N" "$I" 2>&1 | grep -v "^. {}$" | tail -2
grep '"import"' "$D/etat.json"
