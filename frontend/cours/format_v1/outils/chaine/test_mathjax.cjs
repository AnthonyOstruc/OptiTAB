// Teste des formules avec MathJax 3.2.2, configuré comme le site (index.html : textmacros + mhchem).
// KaTeX accepte des formules que MathJax refuse (ex. \mathrm{M_iM_{i+1}} : « Double subscripts ») : seul ce test fait foi.
// Usage : node test_mathjax.cjs <dossier frontend> <fichier produit par extraire_formules.py>
// Code de sortie 1 s’il y a au moins une erreur.
const fs = require('fs');
const racine = process.argv[2];
const MJ = require(racine + '/node_modules/mathjax');
const lignes = fs.readFileSync(process.argv[3], 'utf8').split('\n').filter(Boolean);
MJ.init({
  // tex-full : toutes les extensions déjà chargées (dans le navigateur, le site les charge à la demande).
  loader: { load: ['input/tex-full', 'output/svg'] },
  tex: { packages: { '[+]': ['textmacros', 'mhchem'] } },
}).then((MathJax) => {
  let n = 0;
  for (const l of lignes) {
    const [ou, f] = l.includes('\t') ? l.split('\t') : ['', l];
    let svg;
    try {
      svg = MathJax.startup.adaptor.outerHTML(MathJax.tex2svg(f, { display: false }));
    } catch (e) {
      n++; console.log('ERREUR MathJax :', String(e.message || e).slice(0, 80), '|', ou, '|', f); continue;
    }
    const err = svg.match(/data-mjx-error="([^"]*)"/);
    if (err) { n++; console.log('ERREUR MathJax :', err[1], '|', ou, '|', f); }
  }
  console.log(`MathJax : ${lignes.length} formules testées, ${n} erreur(s)`);
  process.exit(n ? 1 : 0);
}).catch((e) => { console.log('échec', e.message); process.exit(2); });
