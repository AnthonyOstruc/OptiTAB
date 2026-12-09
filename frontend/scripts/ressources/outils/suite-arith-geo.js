/* Calculateur de suite arithmétique ou géométrique (1re spécialité).
 * Deux façons de définir la suite :
 *  - « Premier terme et raison » : u0 ou u1, la raison et un rang n
 *    → terme général, terme de rang n, somme des termes jusqu'à ce rang,
 *    sens de variation, premiers termes (tableau et nuage de points) ;
 *  - « Deux termes connus » : ui et uj → raison, u0, terme général et sens.
 * Tous les calculs sont faits en fractions exactes (BigInt). Seule une raison
 * géométrique qui n'est pas une racine exacte (q³ = 10 par exemple) est
 * approchée, et la page le dit.
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend le calculateur interactif ;
 *  - au build, scripts/ressources/suite-arith-geo.mjs l'exécute (sans document)
 *    pour écrire le résultat du premier exemple dans le HTML lisible sans
 *    JavaScript.
 * window.OTArithGeo expose le calcul ; contenu/exercices-corriges/suites-premiere/
 * verifier.py le compare au calcul exact de Python. */
(function () {
  'use strict'
  var MOINS = '−'
  var FINE = ' '                    // espace fine insécable (milliers)
  var MAX_RANG = { arith: 1000, geo: 200 }
  var MAX_TABLE = 11                     // termes du tableau et du nuage
  var NOMS = { arith: 'arithmétique', geo: 'géométrique' }

  // Exemples : [libellé, mode, type, champs].
  var EXEMPLES = [
    ['Arithmétique, u₀ = 5 et r = 3', 'raison', 'arith', { p: '0', u: '5', r: '3', n: '10' }],
    ['Géométrique, u₁ = 3 et q = 2', 'raison', 'geo', { p: '1', u: '3', r: '2', n: '8' }],
    ['Raison négative', 'raison', 'arith', { p: '0', u: '20', r: '-2,5', n: '12' }],
    ['Placement à 4 % par an', 'raison', 'geo', { p: '0', u: '1000', r: '1,04', n: '10' }],
    ['Raison à partir de u₃ et u₈', 'deux', 'arith', { i: '3', ui: '4', j: '8', uj: '16,5' }],
    ['Raison à partir de u₁ et u₄', 'deux', 'geo', { i: '1', ui: '6', j: '4', uj: '162' }]
  ]

  // ---------- Fractions exactes [numérateur, dénominateur > 0] ----------
  function pgcd(a, b) {
    if (a < 0n) a = -a
    if (b < 0n) b = -b
    while (b) { var t = a % b; a = b; b = t }
    return a
  }
  function fr(n, d) {
    if (d === undefined) d = 1n
    if (d < 0n) { n = -n; d = -d }
    var g = pgcd(n, d)
    return g > 1n ? [n / g, d / g] : [n, d]
  }
  function fAdd(a, b) { return fr(a[0] * b[1] + b[0] * a[1], a[1] * b[1]) }
  function fSub(a, b) { return fr(a[0] * b[1] - b[0] * a[1], a[1] * b[1]) }
  function fMul(a, b) { return fr(a[0] * b[0], a[1] * b[1]) }
  function fDiv(a, b) { return fr(a[0] * b[1], a[1] * b[0]) }
  function fCmp(a, b) { var d = a[0] * b[1] - b[0] * a[1]; return d > 0n ? 1 : d < 0n ? -1 : 0 }
  function fSigne(a) { return a[0] > 0n ? 1 : a[0] < 0n ? -1 : 0 }
  function fAbs(a) { return a[0] < 0n ? [-a[0], a[1]] : a }
  function fPow(a, k) { return fr(a[0] ** BigInt(k), a[1] ** BigInt(k)) }
  function fEnt(k) { return [BigInt(k), 1n] }
  var ZERO = [0n, 1n], UN = [1n, 1n]
  function absB(x) { return x < 0n ? -x : x }
  // Valeur approchée, même pour des fractions immenses (au-delà de 10^308 : ±Infinity).
  function fNum(a) {
    var n = absB(a[0]), d = a[1]
    if (n === 0n) return 0
    var dec = n.toString().length - d.toString().length
    var k = 17 - dec
    var m = k >= 0 ? n * 10n ** BigInt(k) / d : n / (d * 10n ** BigInt(-k))
    var x = k >= 0 ? Number(m) / Math.pow(10, k) : Number(m) * Math.pow(10, -k)
    if (!isFinite(x) && k < 0) x = Infinity
    return a[0] < 0n ? -x : x
  }

  // ---------- Lecture ----------
  function lireDecimal(s) {
    var m = /^([-+]?)(\d+)(?:[.,](\d+))?$/.exec(s)
    if (!m) return null
    var dec = m[3] || ''
    if (m[2].length + dec.length > 15) return null
    var n = BigInt(m[2] + dec)
    return fr(m[1] === '-' ? -n : n, 10n ** BigInt(dec.length))
  }
  // 2,5 ; −3 ; 1/3 ; 2,5/4 → fraction, ou null.
  function lire(texte) {
    var s = String(texte == null ? '' : texte).replace(/[\s  ]/g, '').replace(/[−–]/g, '-')
    if (!s) return null
    var p = s.split('/')
    if (p.length > 2) return null
    var x = lireDecimal(p[0])
    if (!x) return null
    if (p.length === 1) return x
    var y = lireDecimal(p[1])
    if (!y || fSigne(y) === 0 || /^-/.test(p[1])) return null
    return fDiv(x, y)
  }
  // Saisie qui s'écrit exactement : au plus 6 décimales, ou une fraction courte (sinon null).
  function lireCourt(texte) { var x = lire(texte); return x && exact(x) !== null ? x : null }
  function lireEntier(texte, max) {
    var s = String(texte == null ? '' : texte).trim()
    if (!/^\d{1,4}$/.test(s)) return null
    var k = Number(s)
    return k <= max ? k : null
  }

  // ---------- Écriture française ----------
  function milliers(ent) { return ent.replace(/\B(?=(\d{3})+(?!\d))/g, FINE) }
  // Écriture exacte : décimale (6 décimales au plus), sinon fraction courte, sinon null.
  function exact(a) {
    var n = absB(a[0]), d = a[1], neg = a[0] < 0n ? MOINS : ''
    for (var k = 0; k <= 6; k++) {
      var p = 10n ** BigInt(k)
      if ((n * p) % d === 0n) {
        var v = (n * p / d).toString()
        if (v.length - k > 16) return scientifique(n, d, neg)
        if (k === 0) return neg + milliers(v)
        while (v.length <= k) v = '0' + v
        return neg + milliers(v.slice(0, v.length - k)) + ',' + v.slice(v.length - k)
      }
    }
    var sc = scientifique(n, d, neg)
    if (sc) return sc
    if (n.toString().length <= 6 && d.toString().length <= 6) return neg + n.toString() + '/' + d.toString()
    return null
  }
  // Valeur exacte en puissance de 10, 6 chiffres significatifs au plus : 4 × 10^−7, 1,65 × 10^−22, 3 × 10^20 ; sinon null.
  function scientifique(n, d, neg) {
    if (n === 0n) return null
    var a2 = 0, a5 = 0, r = d
    while (r % 2n === 0n) { r /= 2n; a2++ }
    while (r % 5n === 0n) { r /= 5n; a5++ }
    if (r !== 1n) return null                 // pas un nombre décimal
    var K = Math.max(a2, a5)
    var M = n * 10n ** BigInt(K) / d          // valeur = M × 10^(−K)
    while (M % 10n === 0n) { M /= 10n; K-- }
    var t = M.toString()
    if (t.length > 6) return null
    var ex = t.length - 1 - K
    return neg + t[0] + (t.length > 1 ? ',' + t.slice(1) : '') + ' × 10<sup>' + (ex < 0 ? MOINS : '') + Math.abs(ex) + '</sup>'
  }
  // Valeur approchée : 4 décimales, notation scientifique au-delà de 10^12 ou en deçà de 10^−4.
  function approx(a) {
    var neg = a[0] < 0n, n = absB(a[0]), d = a[1]
    if (n === 0n) return '0'
    var s = neg ? MOINS : ''
    var ent = n / d
    if (ent >= 10n ** 12n || n * 10000n < d) {
      var e = n.toString().length - d.toString().length
      if (e >= 0 ? n < d * 10n ** BigInt(e) : n * 10n ** BigInt(-e) < d) e -= 1
      // mantisse arrondie à 3 décimales : round(n × 10^(3 − e) / d)
      var num = e <= 3 ? n * 10n ** BigInt(3 - e) : n, den = e <= 3 ? d : d * 10n ** BigInt(e - 3)
      var m = (2n * num + den) / (2n * den)
      if (m >= 10000n) { m = (m + 5n) / 10n; e += 1 }
      var t = m.toString()
      var mant = t[0] + (t.slice(1).replace(/0+$/, '') ? ',' + t.slice(1).replace(/0+$/, '') : '')
      return s + mant + ' × 10<sup>' + (e < 0 ? MOINS : '') + Math.abs(e) + '</sup>'
    }
    // 4 décimales, ou plus sous 1 pour garder 4 chiffres significatifs : 0,2147 ; 0,02341 ; 0,001450
    var D = 4
    if (ent === 0n) { var z = 0; while (n * 10n ** BigInt(z + 1) < d) z++; D = Math.max(4, z + 4) }
    var P = 10n ** BigInt(D)
    var r = (2n * n * P + d) / (2n * d)
    var ip = (r / P).toString(), dp = (r % P).toString()
    while (dp.length < D) dp = '0' + dp
    dp = dp.replace(/0+$/, '')
    return s + milliers(ip) + (dp ? ',' + dp : '')
  }
  function nb(a) { var x = exact(a); return x !== null ? x : approx(a) }
  // Écriture en fraction (« 1/3 »), à ne pas confondre avec la balise </sup> d'une puissance de 10.
  function fraction(t) { return /\d\/\d/.test(t) }
  // « = 2,5 » si la valeur s'écrit exactement, sinon « ≈ 0,1429 ».
  function vaut(a) { var x = exact(a); return x !== null ? ' = ' + x : ' ≈ ' + approx(a) }
  function exacts() { for (var i = 0; i < arguments.length; i++) if (exact(arguments[i]) === null) return false; return true }
  // « = valeur » si elle est exacte et courte, sinon « ≈ valeur ».
  function egal(a) {
    var x = exact(a)
    return x !== null && !fraction(x) ? ' = ' + x : x !== null ? ' = ' + x + ' ≈ ' + approx(a) : ' ≈ ' + approx(a)
  }
  // Facteur d'un produit ou base d'une puissance : parenthèses si négatif ou fraction.
  function par(a) {
    var t = nb(a)
    return fSigne(a) < 0 || fraction(t) || t.indexOf('×') >= 0 ? '(' + t + ')' : t
  }
  function fmtFlottant(x) {
    if (!isFinite(x)) return 'trop grand'
    if (x !== 0 && (Math.abs(x) >= 1e12 || Math.abs(x) < 1e-4)) {
      var e = Math.floor(Math.log10(Math.abs(x)))
      var m = x / Math.pow(10, e)
      if (Math.abs(Math.round(m * 1000) / 1000) >= 10) { m /= 10; e += 1 }
      return fmtFlottant(Math.round(m * 1000) / 1000) + ' × 10<sup>' + (e < 0 ? MOINS : '') + Math.abs(e) + '</sup>'
    }
    var r = Math.round(x * 1e4) / 1e4
    if (r === 0) r = 0
    var t = Math.abs(r).toFixed(4).replace(/\.?0+$/, '').split('.')
    return (r < 0 ? MOINS : '') + milliers(t[0]) + (t[1] ? ',' + t[1] : '')
  }
  // Valeur approchée d'une raison ou d'un premier terme : 4 chiffres significatifs au moins
  // (0,003186 et non 0,0032), notation scientifique en deçà de 10^−4 ou au-delà de 10^12.
  function fmtSig(x) {
    if (!isFinite(x) || x === 0 || Math.abs(x) >= 1e12 || Math.abs(x) < 1e-4) return fmtFlottant(x)
    var dec = Math.max(4, 3 - Math.floor(Math.log10(Math.abs(x))))
    var t = Math.abs(x).toFixed(dec).replace(/\.?0+$/, '').split('.')
    return (x < 0 ? MOINS : '') + milliers(t[0]) + (t[1] ? ',' + t[1] : '')
  }
  function texteBrut(h) {
    return String(h).replace(/<sup>(.*?)<\/sup>/g, function (m, x) {
      var t = x.replace(/<[^>]+>/g, '')
      return /\s/.test(t) ? '^(' + t + ')' : '^' + t
    }).replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&') }
  function e(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;') }

  function U(i) { return '<i>u</i><sub>' + i + '</sub>' }
  var UN_ = U('<i>n</i>')
  // c + r·n : « 5 + 3n », « 20 − 2,5n », « 3n », « −n + 4 » évité : la constante d'abord.
  function affine(c, r) {
    var s = fSigne(r), abs = fAbs(r)
    var co = fCmp(abs, UN) === 0 ? '' : nb(abs)
    var rn = (fraction(co) || co.indexOf('×') >= 0 ? '(' + co + ')' : co) + '<i>n</i>'     // « (1/3)n », jamais « 1/3n »
    if (s === 0) return nb(c)
    if (fSigne(c) === 0) return (s < 0 ? MOINS : '') + rn
    return nb(c) + (s < 0 ? ' ' + MOINS + ' ' : ' + ') + rn
  }
  // c × q^(exposant) : « 3 × 2<sup>n − 1</sup> », « 1 000 × 1,04<sup>n</sup> ».
  function geoTerme(c, q, expo) {
    if (fSigne(c) === 0) return '0'
    var coef = fCmp(c, UN) === 0 ? '' : fCmp(c, [-1n, 1n]) === 0 ? MOINS : nb(c) + ' × '
    return coef + par(q) + '<sup>' + expo + '</sup>'
  }

  // ---------- Sens de variation ----------
  function sensArith(r) {
    var s = fSigne(r)
    if (s > 0) return { code: 'croissante', texte: 'strictement croissante', pourquoi: 'la raison ' + (exacts(r) ? nb(r) + ' ' : '') + 'est positive : on ajoute un nombre positif d’un terme au suivant' }
    if (s < 0) return { code: 'decroissante', texte: 'strictement décroissante', pourquoi: 'la raison ' + (exacts(r) ? nb(r) + ' ' : '') + 'est négative : on ajoute un nombre négatif d’un terme au suivant' }
    return { code: 'constante', texte: 'constante', pourquoi: 'la raison est nulle : tous les termes sont égaux' }
  }
  // u : premier terme connu (de signe quelconque), q : raison (fraction exacte ou signe et position par rapport à 1).
  function sensGeo(u, q, debut) {
    var su = fSigne(u), sq = fSigne(q), c1 = fCmp(q, UN)
    if (su === 0) return { code: 'constante', texte: 'constante', pourquoi: 'le premier terme est nul, donc tous les termes sont nuls' }
    if (c1 === 0) return { code: 'constante', texte: 'constante', pourquoi: 'la raison vaut 1 : chaque terme est égal au précédent' }
    if (sq === 0) {
      return su > 0
        ? { code: 'decroissante-large', texte: 'décroissante', pourquoi: 'la raison est nulle : après ' + debut + ', positif, tous les termes valent 0' }
        : { code: 'croissante-large', texte: 'croissante', pourquoi: 'la raison est nulle : après ' + debut + ', négatif, tous les termes valent 0' }
    }
    if (sq < 0) return { code: 'alternee', texte: 'ni croissante ni décroissante', pourquoi: 'la raison est négative : les termes changent de signe d’un rang au suivant' }
    if (c1 > 0) {
      return su > 0
        ? { code: 'croissante', texte: 'strictement croissante', pourquoi: '<i>q</i> &gt; 1 et ' + debut + ' &gt; 0 : chaque terme est plus grand que le précédent' }
        : { code: 'decroissante', texte: 'strictement décroissante', pourquoi: '<i>q</i> &gt; 1 mais ' + debut + ' &lt; 0 : les termes s’éloignent de 0 vers le bas' }
    }
    return su > 0
      ? { code: 'decroissante', texte: 'strictement décroissante', pourquoi: '0 &lt; <i>q</i> &lt; 1 et ' + debut + ' &gt; 0 : les termes diminuent en se rapprochant de 0' }
      : { code: 'croissante', texte: 'strictement croissante', pourquoi: '0 &lt; <i>q</i> &lt; 1 et ' + debut + ' &lt; 0 : les termes remontent vers 0' }
  }

  // ---------- Mode « premier terme et raison » ----------
  function parRaison(c, type) {
    var p = c.p === '1' ? 1 : 0
    var u = lireCourt(c.u), r = lireCourt(c.r)
    var n = lireEntier(c.n, MAX_RANG[type])
    var faux = { u: !u, r: !r, n: n === null || n < p }
    if (faux.u || faux.r) return { erreur: 'Vérifiez ' + (faux.u ? 'le premier terme' : 'la raison') + ' : un nombre décimal (2,5 ; −3 ; au plus 6 décimales) ou une fraction courte (1/3).', faux: faux }
    if (faux.n) return { erreur: 'Le rang n doit être un nombre entier de ' + p + ' à ' + MAX_RANG[type] + '.', faux: faux }
    if (Math.abs(fNum(u)) > 1e9 || Math.abs(fNum(r)) > 1e9) return { erreur: 'Choisissez des nombres plus petits (au plus un milliard).', faux: { u: Math.abs(fNum(u)) > 1e9, r: Math.abs(fNum(r)) > 1e9 } }
    var N = n - p + 1, R = { mode: 'raison', type: type, p: p, n: n, N: N, u: u, raison: r, faux: faux }
    var Up = U(p), Un = U(n), lettre = type === 'arith' ? '<i>r</i>' : '<i>q</i>'
    R.nature = 'Suite ' + NOMS[type] + ' de raison ' + lettre + ' = ' + nb(r) + ' et de premier terme ' + Up + ' = ' + nb(u)
    var lignes = [], terme, somme = [], S, termes = []
    if (type === 'arith') {
      var u0 = fSub(u, fMul(fEnt(p), r)), eqF = exacts(u0) ? ' = ' : ' ≈ '
      R.formule = UN_ + eqF + affine(u0, r)
      R.etapes = p === 0
        ? ['Pour une suite arithmétique : ' + UN_ + ' = ' + U(0) + ' + <i>n</i> × <i>r</i> = ' + affine(u0, r) + '.']
        : ['Pour une suite arithmétique de premier terme ' + U(1) + ' : ' + UN_ + ' = ' + U(1) + ' + (<i>n</i> ' + MOINS + ' 1) × <i>r</i> = ' + nb(u) + ' + ' + par(r) + ' × (<i>n</i> ' + MOINS + ' 1)' + eqF + affine(u0, r) + '.']
      terme = fAdd(u, fMul(fEnt(n - p), r))
      lignes.push(Un + ' = ' + Up + ' + ' + (p ? '(' + n + ' ' + MOINS + ' ' + p + ')' : n) + ' × <i>r</i> = ' + nb(u) + ' + ' + (n - p) + ' × ' + par(r) + egal(terme))
      S = fDiv(fMul(fEnt(N), fAdd(u, terme)), fEnt(2))
      somme.push('<i>S</i> = nombre de termes × (premier + dernier) ÷ 2')
      somme.push('<i>S</i> = ' + N + ' × (' + (exacts(terme) ? nb(u) + ' + ' + par(terme) : Up + ' + ' + Un) + ') ÷ 2' + egal(S))
      R.sens = sensArith(r)
      for (var k = p; k <= Math.min(n, p + MAX_TABLE - 1); k++) termes.push([k, fAdd(u, fMul(fEnt(k - p), r))])
    } else {
      R.formule = UN_ + ' = ' + geoTerme(u, r, p === 0 ? '<i>n</i>' : '<i>n</i> ' + MOINS + ' 1')
      R.etapes = ['Pour une suite géométrique : ' + UN_ + ' = ' + Up + ' × <i>q</i><sup>' + (p === 0 ? '<i>n</i>' : '<i>n</i> ' + MOINS + ' 1') + '</sup>.']
      terme = fMul(u, fPow(r, n - p))
      lignes.push(Un + ' = ' + Up + ' × <i>q</i><sup>' + (n - p) + '</sup> = ' + par(u) + ' × ' + par(r) + '<sup>' + (n - p) + '</sup>' + egal(terme))
      if (fCmp(r, UN) === 0) {
        S = fMul(fEnt(N), u)
        somme.push('Avec <i>q</i> = 1, tous les termes sont égaux : <i>S</i> = nombre de termes × premier terme')
        somme.push('<i>S</i> = ' + N + ' × ' + par(u) + egal(S))
      } else {
        S = fDiv(fMul(u, fSub(UN, fPow(r, N))), fSub(UN, r))
        somme.push('<i>S</i> = premier terme × (1 ' + MOINS + ' <i>q</i><sup>nombre de termes</sup>) ÷ (1 ' + MOINS + ' <i>q</i>)')
        somme.push('<i>S</i> = ' + par(u) + ' × (1 ' + MOINS + ' ' + par(r) + '<sup>' + N + '</sup>) ÷ (1 ' + MOINS + ' ' + par(r) + ')' + egal(S))
      }
      R.sens = sensGeo(u, r, Up)
      for (var j = p; j <= Math.min(n, p + MAX_TABLE - 1); j++) termes.push([j, fMul(u, fPow(r, j - p))])
    }
    R.terme = { titre: 'Le terme de rang ' + n, lignes: lignes, valeur: terme }
    R.somme = { titre: 'La somme <i>S</i> = ' + Up + (N > 2 ? ' + … + ' : N === 2 ? ' + ' : '') + (N > 1 ? Un : '') + ' (' + N + ' terme' + (N > 1 ? 's' : '') + ')', lignes: somme, valeur: S }
    R.termes = termes.map(function (t) { return { k: t[0], v: t[1], x: fNum(t[1]) } })
    if (n > p + MAX_TABLE - 1) R.dernier = { k: n, v: terme, x: fNum(terme) }
    return R
  }

  // ---------- Mode « deux termes connus » ----------
  function racineEntiere(a, k) {          // plus grand x ⩾ 0 tel que x^k ⩽ a
    if (a < 2n) return a
    var K = BigInt(k)
    // départ au-dessus de la racine (2^⌈bits/k⌉) : la méthode de Newton descend vers elle
    var x = 1n << BigInt(Math.ceil(a.toString(2).length / k))
    for (var it = 0; it < 400; it++) {
      var y = ((K - 1n) * x + a / (x ** (K - 1n))) / K
      if (y >= x) break
      x = y
    }
    while (x ** K > a) x -= 1n
    while ((x + 1n) ** K <= a) x += 1n
    return x
  }
  function deuxTermes(c, type) {
    var max = MAX_RANG[type]
    var i = lireEntier(c.i, max), j = lireEntier(c.j, max), ui = lireCourt(c.ui), uj = lireCourt(c.uj)
    var faux = { i: i === null, j: j === null || (i !== null && j === i), ui: !ui, uj: !uj }
    if (faux.i || faux.j) return { erreur: i !== null && j === i ? 'Choisissez deux rangs différents.' : 'Les rangs doivent être des nombres entiers de 0 à ' + max + '.', faux: faux }
    if (faux.ui || faux.uj) return { erreur: 'Vérifiez la valeur des termes : un nombre décimal (2,5 ; −3 ; au plus 6 décimales) ou une fraction courte (1/3).', faux: faux }
    if (Math.abs(fNum(ui)) > 1e9 || Math.abs(fNum(uj)) > 1e9) return { erreur: 'Choisissez des nombres plus petits (au plus un milliard).', faux: { ui: Math.abs(fNum(ui)) > 1e9, uj: Math.abs(fNum(uj)) > 1e9 } }
    if (i > j) { var t = i; i = j; j = t; t = ui; ui = uj; uj = t }
    var k = j - i, Ui = U(i), Uj = U(j)
    var R = { mode: 'deux', type: type, i: i, j: j, faux: faux, etapes: [] }
    var raison = [], premier = [], termes = []
    if (type === 'arith') {
      var r = fDiv(fSub(uj, ui), fEnt(k))
      var u0 = fSub(ui, fMul(fEnt(i), r))
      raison.push('Entre ' + Ui + ' et ' + Uj + ', il y a ' + j + ' ' + MOINS + ' ' + i + ' = ' + k + ' pas de raison <i>r</i> : ' + Uj + ' = ' + Ui + ' + ' + k + '<i>r</i>.')
      raison.push('<i>r</i> = (' + nb(uj) + ' ' + MOINS + ' ' + par(ui) + ') ÷ ' + k + egal(r))
      if (i > 0) premier.push(U(0) + ' = ' + Ui + ' ' + MOINS + ' ' + i + ' × <i>r</i>' + (exacts(r) ? ' = ' + nb(ui) + ' ' + MOINS + ' ' + i + ' × ' + par(r) : '') + egal(u0))
      else premier.push(U(0) + ' = ' + nb(ui) + ' : c’est l’un des deux termes donnés.')
      R.raison = r; R.u0 = u0; R.exacte = true
      R.nature = 'Suite arithmétique de raison <i>r</i>' + vaut(r)
      R.formule = UN_ + (exacts(u0, r) ? ' = ' : ' ≈ ') + affine(u0, r)
      R.sens = sensArith(r)
      for (var n = 0; n < MAX_TABLE; n++) termes.push({ k: n, v: fAdd(u0, fMul(fEnt(n), r)) })
    } else {
      if (fSigne(ui) === 0 || fSigne(uj) === 0) return { erreur: 'Pour une suite géométrique, entrez deux termes non nuls.', faux: { ui: fSigne(ui) === 0, uj: fSigne(uj) === 0 } }
      var rho = fDiv(uj, ui)
      raison.push('Entre ' + Ui + ' et ' + Uj + ', on multiplie ' + k + ' fois par <i>q</i> : ' + Uj + ' = ' + Ui + ' × <i>q</i>' + (k > 1 ? '<sup>' + k + '</sup>' : '') + '.')
      raison.push('<i>q</i>' + (k > 1 ? '<sup>' + k + '</sup>' : '') + ' = ' + nb(uj) + ' ÷ ' + par(ui) + egal(rho))
      if (k % 2 === 0 && fSigne(rho) < 0) {
        return { erreur: 'Aucune suite géométrique ne convient : q' + (k > 1 ? '^' + k : '') + texteBrut(vaut(rho)) + ' est impossible, car une puissance paire n’est jamais négative.', faux: { ui: false, uj: false }, impossible: true }
      }
      var A = fAbs(rho), ra = racineEntiere(A[0], k), rb = racineEntiere(A[1], k)
      var signe = fSigne(rho) < 0 ? -1n : 1n    // exposant impair : même signe que rho
      var exacte = ra ** BigInt(k) === A[0] && rb ** BigInt(k) === A[1]
      var q = exacte ? fr(signe * ra, rb) : null
      var qx = (signe < 0n ? -1 : 1) * Math.pow(fNum(A), 1 / k)
      var qm = q && fr(-q[0], q[1])
      if (k === 1) raison.push('Donc <i>q</i>' + vaut(rho) + '.')
      else if (exacte) raison.push(k % 2 === 0
        ? 'Donc <i>q</i>' + vaut(q) + ' ou <i>q</i>' + vaut(qm) + (exacts(q, rho) ? ', car ' + par(q) + '<sup>' + k + '</sup> = ' + nb(rho) : '') + '. On poursuit avec <i>q</i>' + vaut(q) + ' (avec l’autre valeur, négative, les termes changeraient de signe à chaque rang).'
        : 'Donc <i>q</i>' + vaut(q) + (exacts(q, rho) ? ', car ' + par(q) + '<sup>' + k + '</sup> = ' + nb(rho) : '') + '.')
      else {
        var pas = k === 2 ? 'un carré exact' : k === 3 ? 'un cube exact' : 'une puissance ' + k + '<sup>e</sup> exacte'
        raison.push(k % 2 === 0
          ? 'Donc <i>q</i> ≈ ' + fmtSig(qx) + ' ou <i>q</i> ≈ ' + fmtSig(-qx) + ' : ' + (exacts(rho) ? nb(rho) : 'ce quotient') + ' n’est pas ' + pas + ', la raison est arrondie. On poursuit avec <i>q</i> ≈ ' + fmtSig(qx) + '.'
          : 'Donc <i>q</i> ≈ ' + fmtSig(qx) + ' : ' + (exacts(rho) ? nb(rho) : 'ce quotient') + ' n’est pas ' + pas + ', la raison est arrondie.')
      }
      if (k === 1) q = rho
      R.exacte = !!q
      R.deuxRacines = k % 2 === 0
      if (q) {
        var v0 = fDiv(ui, fPow(q, i))
        if (i > 0) premier.push(U(0) + ' = ' + Ui + ' ÷ <i>q</i>' + (i > 1 ? '<sup>' + i + '</sup>' : '') + (exacts(q) ? ' = ' + nb(ui) + ' ÷ ' + par(q) + (i > 1 ? '<sup>' + i + '</sup>' : '') : '') + egal(v0))
        else premier.push(U(0) + ' = ' + nb(ui) + ' : c’est l’un des deux termes donnés.')
        R.raison = q; R.u0 = v0
        R.nature = 'Suite géométrique de raison <i>q</i>' + vaut(q)
        R.formule = UN_ + (exacts(v0, q) ? ' = ' : ' ≈ ') + geoTerme(v0, q, '<i>n</i>')
        R.sens = sensGeo(v0, q, U(0))
        for (var m = 0; m < MAX_TABLE; m++) termes.push({ k: m, v: fMul(v0, fPow(q, m)) })
      } else {
        var x0 = fNum(ui) / Math.pow(qx, i)
        if (i > 0) premier.push(U(0) + ' = ' + Ui + ' ÷ <i>q</i>' + (i > 1 ? '<sup>' + i + '</sup>' : '') + ' ≈ ' + fmtSig(x0))
        else premier.push(U(0) + ' = ' + nb(ui) + ' : c’est l’un des deux termes donnés.')
        R.raisonX = qx; R.u0X = x0
        R.nature = 'Suite géométrique de raison <i>q</i> ≈ ' + fmtSig(qx)
        var x0t = fmtSig(x0), qxt = fmtSig(qx)
        R.formule = UN_ + ' ≈ ' + (x0t.indexOf('×') >= 0 ? '(' + x0t + ')' : x0t) + ' × ' + (qx < 0 || qxt.indexOf('×') >= 0 ? '(' + qxt + ')' : qxt) + '<sup><i>n</i></sup>'
        // Le sens ne dépend que du signe de u0, du signe de q et de sa position par
        // rapport à 1 : une raison représentative suffit. Si q < 0, la suite alterne ;
        // si q > 0, u0 = ui ÷ q^i a le signe de ui.
        var qRep = signe < 0n ? [-1n, 1n] : fCmp(A, UN) > 0 ? [2n, 1n] : [1n, 2n]
        R.sens = sensGeo(fSigne(ui) > 0 ? UN : [-1n, 1n], qRep, U(0))
        for (var w = 0; w < MAX_TABLE; w++) termes.push({ k: w, v: null, x: x0 * Math.pow(qx, w) })
      }
    }
    R.blocs = [{ titre: 'La raison', lignes: raison }, { titre: 'Le terme de rang 0', lignes: premier }]
    R.termes = termes.map(function (t) { return { k: t.k, v: t.v, x: t.v ? fNum(t.v) : t.x } })
    return R
  }

  function construire(mode, type, c) {
    type = type === 'geo' ? 'geo' : 'arith'
    c = c || {}
    return mode === 'deux' ? deuxTermes(c, type) : parRaison(c, type)
  }

  // ---------- Graphique (SVG) ----------
  function pasGraduation(etendue) {
    var brut = etendue / 5, p = Math.pow(10, Math.floor(Math.log10(brut))), m = brut / p
    return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 2.5 ? 2.5 : m <= 5 ? 5 : 10) * p
  }
  function graphique(R, W) {
    var pts = R.termes.filter(function (t) { return isFinite(t.x) })
    if (pts.length < 2) return ''
    W = Math.max(280, Math.min(720, Math.round(W || 560)))
    var H = W < 420 ? 240 : 280, g = 64, d = 16, h = 16, bas = 36
    var ys = pts.map(function (t) { return t.x }).concat([0])
    var mn = Math.min.apply(null, ys), mx = Math.max.apply(null, ys)
    if (mx - mn < 1e-12) { mn -= 1; mx += 1 }
    var st = pasGraduation(mx - mn)
    var y0 = Math.floor(mn / st) * st, y1 = Math.ceil(mx / st) * st
    var k0 = pts[0].k, k1 = pts[pts.length - 1].k
    var X = function (k) { return g + 12 + (W - g - d - 24) * (k - k0) / Math.max(1, k1 - k0) }
    var Y = function (v) { return h + (H - h - bas) * (y1 - v) / (y1 - y0) }
    var o = ['<svg class="sr__svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + e(descriptionGraphique(R)) + '">']
    for (var v = y0; v <= y1 + st / 2; v += st) {
      var yy = Y(v).toFixed(1)
      o.push('<line class="sr__grille" x1="' + g + '" x2="' + (W - d) + '" y1="' + yy + '" y2="' + yy + '"/>')
      o.push('<text class="sr__gy" x="' + (g - 8) + '" y="' + (Y(v) + 4).toFixed(1) + '">' + texteBrut(fmtFlottant(Math.abs(v) < st / 1e6 ? 0 : v)).replace(' × 10^', 'e') + '</text>')
    }
    pts.forEach(function (t) { o.push('<text class="sr__gx" x="' + X(t.k).toFixed(1) + '" y="' + (H - bas + 20) + '">' + t.k + '</text>') })
    o.push('<text class="sr__gx sr__gx--n" x="' + (W - d) + '" y="' + (H - 4) + '">n</text>')
    if (y0 < 0 && y1 > 0) o.push('<line class="sr__axe" x1="' + g + '" x2="' + (W - d) + '" y1="' + Y(0).toFixed(1) + '" y2="' + Y(0).toFixed(1) + '"/>')
    o.push('<line class="sr__axe" x1="' + g + '" x2="' + g + '" y1="' + h + '" y2="' + (H - bas) + '"/>')
    o.push('<line class="sr__axe" x1="' + g + '" x2="' + (W - d) + '" y1="' + (H - bas) + '" y2="' + (H - bas) + '"/>')
    pts.forEach(function (t) { o.push('<circle class="sr__pt" cx="' + X(t.k).toFixed(1) + '" cy="' + Y(t.x).toFixed(1) + '" r="4.4"/>') })
    o.push('</svg>')
    return o.join('')
  }
  function descriptionGraphique(R) {
    var a = R.termes[0], b = R.termes[R.termes.length - 1]
    return 'Nuage des ' + R.termes.length + ' premiers termes, de u' + a.k + ' ' + valeurBrute(a) + ' à u' + b.k + ' ' + valeurBrute(b) + ' ; la suite ' + verbe(R.sens) + ' ' + texteBrut(R.sens.texte) + '.'
  }
  function valeurBrute(t) { return texteBrut(t.v ? egal(t.v).trim() : '≈ ' + fmtFlottant(t.x)) }
  function valeurTable(t) { return t.v ? (exact(t.v) !== null && !fraction(exact(t.v)) ? exact(t.v) : '≈ ' + approx(t.v)) : '≈ ' + fmtSig(t.x) }

  // ---------- Rendu ----------
  // « La suite est croissante », mais « La suite n’est ni croissante ni décroissante ».
  function verbe(sens) { return sens.code === 'alternee' ? 'n’est' : 'est' }
  function bloc(titre, lignes) {
    return '<div class="ag__bloc"><p class="ag__titre">' + titre + '</p>' + lignes.map(function (l) { return '<p class="ag__calc">' + l + '</p>' }).join('') + '</div>'
  }
  function resultatHtml(R, largeur) {
    if (R.erreur) return '<p class="sr__erreur">' + e(R.erreur) + '</p>'
    var o = []
    o.push('<p class="sr__nature">' + R.nature + '</p>')
    o.push('<p class="sr__formule">' + R.formule + '</p>')
    if (R.etapes && R.etapes.length) o.push('<ul class="sr__etapes">' + R.etapes.map(function (x) { return '<li>' + x + '</li>' }).join('') + '</ul>')
    var blocs = R.mode === 'raison' ? [R.terme, R.somme] : R.blocs
    o.push('<div class="ag__blocs">' + blocs.map(function (b) { return bloc(b.titre, b.lignes) }).join('') + '</div>')
    o.push('<dl class="sr__faits"><div><dt>Sens de variation</dt><dd>La suite ' + verbe(R.sens) + ' <strong>' + R.sens.texte + '</strong> : ' + R.sens.pourquoi + '.</dd></div></dl>')
    var g = graphique(R, largeur)
    if (g) o.push('<figure class="sr__graph">' + g + '<figcaption>Les ' + R.termes.length + ' premiers termes' + (R.mode === 'raison' && R.p === 1 ? ', à partir de ' + texteBrut(U(1)) : '') + '.</figcaption></figure>')
    // Les termes en petites cartes (pas de <table> : les styles du texte de la page les écrasent).
    var cartes = R.termes.map(function (t) { return '<div class="ag__terme"><dt>' + U(t.k) + '</dt><dd>' + valeurTable(t) + '</dd></div>' })
    if (R.dernier) cartes.push('<div class="ag__terme ag__terme--trou" aria-hidden="true"><dt>…</dt><dd>…</dd></div><div class="ag__terme ag__terme--dernier"><dt>' + U(R.dernier.k) + '</dt><dd>' + valeurTable(R.dernier) + '</dd></div>')
    o.push('<p class="ag__titre">Les premiers termes</p><dl class="ag__termes">' + cartes.join('') + '</dl>')
    return o.join('')
  }
  function resultatTxt(R) {
    if (R.erreur) return R.erreur
    var t = R.nature + '. ' + R.formule + '. '
    if (R.mode === 'raison') t += 'Terme de rang ' + R.n + egal(R.terme.valeur) + '. Somme des ' + R.N + ' termes' + egal(R.somme.valeur) + '. '
    t += 'La suite ' + verbe(R.sens) + ' ' + R.sens.texte + '.'
    return texteBrut(t)
  }

  var api = { EXEMPLES: EXEMPLES, construire: construire, resultatHtml: resultatHtml, resultatTxt: resultatTxt, texteBrut: texteBrut, MAX_RANG: MAX_RANG }
  if (typeof window !== 'undefined') window.OTArithGeo = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="suite-arith-geo"]')
  if (!s) return
  var CLES = ['p', 'u', 'r', 'n', 'i', 'ui', 'j', 'uj']
  var champs = {}
  CLES.forEach(function (k) { champs[k] = s.querySelector('[data-ag-champ="' + k + '"]') })
  var zone = s.querySelector('[data-ag-resultat]'), annonce = s.querySelector('[data-ag-annonce]')
  var etat = { type: s.getAttribute('data-ag-type') || 'arith', mode: s.getAttribute('data-ag-mode') || 'raison' }
  var minuterie = null, larg = 0
  function presse(attr, val) {
    ;[].forEach.call(s.querySelectorAll('[' + attr + ']'), function (b) { b.setAttribute('aria-pressed', b.getAttribute(attr) === val ? 'true' : 'false') })
  }
  function afficherMode() {
    presse('data-ag-type', etat.type)
    presse('data-ag-mode', etat.mode)
    ;[].forEach.call(s.querySelectorAll('[data-ag-groupe]'), function (g) { g.hidden = g.getAttribute('data-ag-groupe') !== etat.mode })
    ;[].forEach.call(s.querySelectorAll('[data-ag-lettre]'), function (x) { x.textContent = etat.type === 'geo' ? 'q' : 'r' })
  }
  function maj() {
    var c = {}
    CLES.forEach(function (k) { c[k] = champs[k].value })
    var R = construire(etat.mode, etat.type, c)
    CLES.forEach(function (k) { champs[k].classList.toggle('is-faux', !!(R.faux && R.faux[k])) })
    larg = zone.clientWidth
    zone.innerHTML = resultatHtml(R, larg)
    s.classList.toggle('is-vide', !!R.erreur)
    clearTimeout(minuterie)
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(R) }, 600)
  }
  function sansExemple() { presse('data-ag-exemple', '') }
  s.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-ag-exemple], [data-ag-type], [data-ag-mode]')
    if (!b) return
    if (b.hasAttribute('data-ag-exemple')) {
      var x = EXEMPLES[Number(b.getAttribute('data-ag-exemple'))]
      etat.mode = x[1]; etat.type = x[2]
      Object.keys(x[3]).forEach(function (k) { champs[k].value = x[3][k] })
      presse('data-ag-exemple', b.getAttribute('data-ag-exemple'))
    } else {
      if (b.hasAttribute('data-ag-type')) etat.type = b.getAttribute('data-ag-type')
      else etat.mode = b.getAttribute('data-ag-mode')
      sansExemple()
    }
    afficherMode()
    maj()
  })
  CLES.forEach(function (k) {
    champs[k].addEventListener(k === 'p' ? 'change' : 'input', function () { sansExemple(); maj() })
  })
  var attente = null
  window.addEventListener('resize', function () {
    clearTimeout(attente)
    attente = setTimeout(function () { if (Math.abs(zone.clientWidth - larg) > 24) maj() }, 150)
  })
  afficherMode()
  maj()
})()
