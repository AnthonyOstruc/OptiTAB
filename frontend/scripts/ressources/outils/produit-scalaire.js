/* Produit scalaire et angle de deux vecteurs (1re).
 * On entre les coordonnées de deux vecteurs u et v, ou de trois points A, B, C
 * (vecteurs AB et AC), dans un repère orthonormé. L'outil calcule, en valeurs
 * EXACTES (fractions et racines carrées simplifiées, BigInt) :
 *  - le produit scalaire xx′ + yy′ ;
 *  - les normes √(x² + y²) ;
 *  - le cosinus de l'angle, u·v / (‖u‖ × ‖v‖), racine au numérateur ;
 *  - l'angle : exact s'il est remarquable (0°, 45°, 90°, 135°, 180°…), sinon
 *    arrondi au dixième de degré, toujours écrit avec « ≈ » ;
 *  - la conclusion : vecteurs orthogonaux, angle aigu ou obtus, colinéaires ;
 * et trace les deux vecteurs avec l'angle (SVG).
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend l'outil interactif ;
 *  - au build, scripts/ressources/produit-scalaire.mjs l'exécute (sans
 *    document) pour écrire le résultat du premier exemple dans le HTML lisible
 *    sans JavaScript.
 * window.OTScalaire expose le calcul ; contenu/exercices-corriges/
 * produit-scalaire-premiere/verifier.py le compare à un calcul exact indépendant. */
(function () {
  'use strict'
  var MOINS = '−'
  var FINE = '\u202f'
  var MAX = 100n                 // coordonnées entre −100 et 100
  var DEN_MAX = 12n              // fractions : dénominateur de 12 au plus

  // Exemples proposés : [libellé, mode, champs]. Aucun n'est un calcul de la page ni n'en donne une réponse.
  var EXEMPLES = [
    ['Angle de deux vecteurs', 'vecteurs', { ux: '−2', uy: '1', vx: '3', vy: '4' }],
    ['Vecteurs orthogonaux', 'vecteurs', { ux: '6', uy: '−4', vx: '2', vy: '3' }],
    ['Avec trois points', 'points', { ax: '0', ay: '1', bx: '3', by: '5', cx: '7', cy: '1' }],
    ['Vecteurs colinéaires', 'vecteurs', { ux: '2', uy: '−1', vx: '−6', vy: '3' }],
    ['Coordonnées en fractions', 'vecteurs', { ux: '1/2', uy: '3', vx: '4', vy: '−1/3' }],
    ['Coordonnées décimales', 'points', { ax: '1,5', ay: '−2', bx: '4', by: '0,5', cx: '−1', cy: '3' }]
  ]
  var NOMS = {
    ux: 'l’abscisse de u', uy: 'l’ordonnée de u', vx: 'l’abscisse de v', vy: 'l’ordonnée de v',
    ax: 'l’abscisse de A', ay: 'l’ordonnée de A', bx: 'l’abscisse de B', by: 'l’ordonnée de B', cx: 'l’abscisse de C', cy: 'l’ordonnée de C'
  }

  function e(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;') }
  function Erreur(message) { this.message = message }
  function err(m) { return new Erreur(m) }

  // ---------- Nombres rationnels exacts [n, d] (BigInt, d > 0) ----------
  function absB(a) { return a < 0n ? -a : a }
  function pgcd(a, b) { a = absB(a); b = absB(b); while (b) { var t = a % b; a = b; b = t } return a }
  function fr(n, d) { if (d < 0n) { n = -n; d = -d } var g = pgcd(n, d) || 1n; return [n / g, d / g] }
  function add(a, b) { return fr(a[0] * b[1] + b[0] * a[1], a[1] * b[1]) }
  function sub(a, b) { return fr(a[0] * b[1] - b[0] * a[1], a[1] * b[1]) }
  function mul(a, b) { return fr(a[0] * b[0], a[1] * b[1]) }
  function signe(a) { return a[0] > 0n ? 1 : a[0] < 0n ? -1 : 0 }
  function ppcm(a, b) { return a / pgcd(a, b) * b }
  function num(a) { return Number(a[0]) / Number(a[1]) }

  function lire(t, cle) {
    var brut = String(t == null ? '' : t).trim()
    var s = brut.replace(/[−‒–—﹣－]/g, '-').replace(/\s/g, '').replace(',', '.')
    var nom = NOMS[cle]
    if (!s) throw err('Il manque ' + nom + '.')
    var m, v
    if ((m = /^([+-]?)(\d{1,3})$/.exec(s))) v = [BigInt((m[1] === '-' ? '-' : '') + m[2]), 1n]
    else if ((m = /^([+-]?)(\d{1,3})\.(\d+)$/.exec(s))) {
      if (m[3].length > 2) throw err('Au plus 2 décimales pour ' + nom + ' (par exemple 2,75), ou une fraction (1/3).')
      v = fr(BigInt((m[1] === '-' ? '-' : '') + m[2] + m[3]), 10n ** BigInt(m[3].length))
    } else if ((m = /^([+-]?)(\d{1,4})\/(\d{1,4})$/.exec(s))) {
      var d = BigInt(m[3])
      if (d === 0n) throw err('Dénominateur nul dans ' + nom + ' : « ' + brut + ' » n’a pas de sens.')
      if (d > DEN_MAX) throw err('Fraction : un dénominateur de ' + DEN_MAX + ' au plus pour ' + nom + '.')
      v = fr(BigInt((m[1] === '-' ? '-' : '') + m[2]), d)
    } else throw err('« ' + brut + ' » (' + nom + ') n’est pas un nombre : écrivez un entier (−3), un décimal (2,5) ou une fraction (1/3).')
    if (absB(v[0]) > MAX * v[1]) throw err('Coordonnées entre −100 et 100 : ' + nom + ' vaut « ' + brut + ' ».')
    return v
  }

  // ---------- Racines carrées ----------
  // M entier ≥ 0 (Number, < 2^53) → [k, m] avec M = k²·m et m sans facteur carré.
  // On retire les premiers p ≤ ∛M ; le reste a au plus deux facteurs premiers : 1, p, pq ou p².
  function racine(M) {
    if (M === 0) return [0, 1]
    var k = 1, m = 1, r = M
    for (var p = 2; p * p * p <= M; p += p === 2 ? 1 : 2) {
      var ex = 0
      while (r % p === 0) { r /= p; ex++ }
      for (var i = 0; i < ex >> 1; i++) k *= p
      if (ex & 1) m *= p
    }
    var s = Math.round(Math.sqrt(r))
    if (s * s === r) k *= s
    else m *= r
    return [k, m]
  }
  // Norme du vecteur (x ; y) : √(x² + y²) = k√m / L.
  function norme(x, y) {
    var L = ppcm(x[1], y[1])
    var X = x[0] * (L / x[1]), Y = y[0] * (L / y[1])
    var M = X * X + Y * Y
    var r = racine(Number(M))
    var k = BigInt(r[0]), g = pgcd(k, L) || 1n
    return { k: k / g, m: BigInt(r[1]), L: L / g, carre: fr(M, L * L) }
  }

  // ---------- Écriture des nombres ----------
  var FRAC = false        // fractions tapées : on écrit en fractions ; sinon en décimaux quand c'est possible
  function ent(n) {
    var s = absB(n).toString()
    if (s.length > 4) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, FINE)
    return (n < 0n ? MOINS : '') + s
  }
  function decimal(a) {
    var d = a[1], d2 = d
    while (d2 % 2n === 0n) d2 /= 2n
    while (d2 % 5n === 0n) d2 /= 5n
    if (d2 !== 1n) return null
    var k = 0, p = 1n
    while (p % d !== 0n) { p *= 10n; k++ }
    if (k > 6) return null
    var s = (absB(a[0]) * (p / d)).toString()
    while (s.length <= k) s = '0' + s
    var ip = s.slice(0, s.length - k), dp = s.slice(s.length - k)
    return (a[0] < 0n ? MOINS : '') + ent(BigInt(ip)).replace(MOINS, '') + (dp ? ',' + dp : '')
  }
  function fracH(n, d) { return '<span class="cr__frac"><span>' + n + '</span><span>' + d + '</span></span>' }
  // Rationnel : entier, décimal (saisies décimales) ou fraction en hauteur.
  function nb(a) {
    if (a[1] === 1n) return ent(a[0])
    if (!FRAC) { var dc = decimal(a); if (dc) return dc }
    return (a[0] < 0n ? MOINS : '') + fracH(ent(absB(a[0])), ent(a[1]))
  }
  function estNeg(a) { return a[0] < 0n }
  function facteur(a) { return estNeg(a) ? '(' + nb(a) + ')' : nb(a) }
  function rad(x) { return '√<span class="ps__rad">' + x + '</span>' }
  // k√m / L
  function racH(k, m, L) {
    var haut = m === 1n ? ent(k) : (k === 1n ? '' : ent(k)) + rad(ent(m))
    if (L === 1n) return haut
    if (!FRAC && m !== 1n) { var c = decimal(fr(k, L)); if (c) return (c === '1' ? '' : c) + rad(ent(m)) }
    if (m === 1n) return nb(fr(k, L))
    return fracH(haut, ent(L))
  }
  function vec(n) { return '<span class="ps__v">' + n + '</span>' }
  function approx(x, k) {
    var s = Math.abs(x).toFixed(k).replace(/0+$/, '').replace(/\.$/, '').replace('.', ',')
    return (x < 0 && Number(s.replace(',', '.')) !== 0 ? MOINS : '') + s
  }

  // ---------- Calcul ----------
  function construire(mode, champs) {
    var c = champs || {}
    var cles = mode === 'points' ? ['ax', 'ay', 'bx', 'by', 'cx', 'cy'] : ['ux', 'uy', 'vx', 'vy']
    var v = {}
    try {
      cles.forEach(function (k) { v[k] = lire(c[k], k) })
    } catch (x) {
      if (x instanceof Erreur) return { erreur: x.message }
      throw x
    }
    FRAC = cles.some(function (k) { return String(c[k]).indexOf('/') >= 0 })
    var pts = mode === 'points'
    var nu = pts ? 'AB' : 'u', nv = pts ? 'AC' : 'v'
    var u, w, blocs = []
    if (pts) {
      u = [sub(v.bx, v.ax), sub(v.by, v.ay)]
      w = [sub(v.cx, v.ax), sub(v.cy, v.ay)]
      var coord = function (n, P, xs, ys, r) {
        return '<p class="ag__calc">' + vec(n) + '(<i>x</i><sub>' + P + '</sub> ' + MOINS + ' <i>x</i><sub>A</sub> ; <i>y</i><sub>' + P + '</sub> ' + MOINS +
          ' <i>y</i><sub>A</sub>) = (' + nb(xs) + ' ' + MOINS + ' ' + facteur(v.ax) + ' ; ' + nb(ys) + ' ' + MOINS + ' ' + facteur(v.ay) + ') = (' + nb(r[0]) + ' ; ' + nb(r[1]) + ')</p>'
      }
      blocs.push({ titre: 'Les coordonnées des vecteurs', html: coord('AB', 'B', v.bx, v.by, u) + coord('AC', 'C', v.cx, v.cy, w) })
    } else {
      u = [v.ux, v.uy]
      w = [v.vx, v.vy]
    }
    var p1 = mul(u[0], w[0]), p2 = mul(u[1], w[1]), p = add(p1, p2)
    var somme = nb(p1) + (estNeg(p2) ? ' ' + MOINS + ' ' + nb(fr(-p2[0], p2[1])) : ' + ' + nb(p2))
    var ps = vec(nu) + ' · ' + vec(nv)
    blocs.push({
      titre: 'Le produit scalaire',
      html: '<p class="ag__calc">' + ps + ' = <i>x</i><i>x</i>′ + <i>y</i><i>y</i>′</p><p class="ag__calc">' + ps + ' = ' + facteur(u[0]) + ' × ' + facteur(w[0]) + ' + ' +
        facteur(u[1]) + ' × ' + facteur(w[1]) + ' = ' + somme + ' = <strong>' + nb(p) + '</strong></p>'
    })
    var n1 = norme(u[0], u[1]), n2 = norme(w[0], w[1])
    var ligneNorme = function (n, a, N) {
      var carre = function (x) { return (estNeg(x) || FRAC && x[1] !== 1n ? '(' + nb(x) + ')' : nb(x)) + '<sup>2</sup>' }
      var carres = carre(a[0]) + ' + ' + carre(a[1])
      var s1 = mul(a[0], a[0]), s2 = mul(a[1], a[1])
      var fin = racH(N.k, N.m, N.L)
      var mid = rad(nb(s1) + ' + ' + nb(s2))
      var tot = rad(nb(N.carre))
      return '<p class="ag__calc">‖' + vec(n) + '‖ = ' + rad(carres) + ' = ' + mid + (tot !== fin && tot !== mid ? ' = ' + tot : '') + ' = <strong>' + fin + '</strong></p>'
    }
    blocs.push({ titre: 'Les normes', html: ligneNorme(nu, u, n1) + ligneNorme(nv, w, n2) })
    var R = { mode: mode, u: u, v: w, nu: nu, nv: nv, p: p, n1: n1, n2: n2, blocs: blocs, frac: FRAC }
    if (n1.m === 1n && n1.k === 0n || n2.m === 1n && n2.k === 0n) {
      R.nul = n1.k === 0n ? nu : nv
      R.nature = pts
        ? (R.nul === 'AB' ? 'Les points A et B sont confondus' : 'Les points A et C sont confondus') + ' : le vecteur ' + vec(R.nul) + ' est nul, son produit scalaire avec tout vecteur vaut 0 et l’angle n’est pas défini.'
        : 'Le vecteur ' + vec(R.nul) + ' est nul : son produit scalaire avec tout vecteur vaut 0, et l’angle n’est pas défini.'
      R.html = { formule: ps + ' = ' + nb(p) }
      return R
    }
    // cos θ = p / (‖u‖‖v‖) ; ‖u‖‖v‖ = k1 k2 √(m1 m2) / (L1 L2) = K √m' / D
    var g = pgcd(n1.m, n2.m)
    var K = n1.k * n2.k * g, mp = (n1.m / g) * (n2.m / g), D = n1.L * n2.L
    var gK = pgcd(K, D) || 1n
    var prod = { k: K / gK, m: mp, L: D / gK }
    // cos = p·D / (K √m') = p·D √m' / (K m')
    var cosR = fr(p[0] * prod.L, p[1] * prod.k * mp)
    R.cos = { c: cosR, m: mp }
    var c2 = mul(mul(cosR, cosR), [mp, 1n])        // cos² (rationnel)
    var cosV = num(cosR) * Math.sqrt(Number(mp))
    R.cosApprox = cosV
    var remarquables = [[[1n, 1n], 0, 180], [[3n, 4n], 30, 150], [[1n, 2n], 45, 135], [[1n, 4n], 60, 120], [[0n, 1n], 90, 90]]
    var exact = null
    remarquables.forEach(function (x) { if (c2[0] === x[0][0] && c2[1] === x[0][1]) exact = signe(p) >= 0 ? x[1] : x[2] })
    R.angle = exact
    var deg = exact !== null ? exact : Math.acos(Math.max(-1, Math.min(1, cosV))) * 180 / Math.PI
    R.angleApprox = deg
    var cosH = mp === 1n ? nb(cosR) : (function () {
      var a = absB(cosR[0]), hautC = (a === 1n ? '' : ent(a)) + rad(ent(mp))
      return (cosR[0] < 0n ? MOINS : '') + (cosR[1] === 1n ? hautC : fracH(hautC, ent(cosR[1])))
    })()
    var lettre = pts ? '<span class="ps__angle">BAC</span>' : '<i>θ</i>'
    var cosL = 'cos ' + lettre
    var lignes = ['<p class="ag__calc">' + cosL + ' = ' + fracH(ps, '‖' + vec(nu) + '‖ × ‖' + vec(nv) + '‖') + '</p>']
    if (p[0] === 0n) lignes.push('<p class="ag__calc">' + cosL + ' = ' + fracH('0', racH(n1.k, n1.m, n1.L) + ' × ' + racH(n2.k, n2.m, n2.L)) + ' = <strong>0</strong></p>')
    else {
      var den1 = racH(n1.k, n1.m, n1.L) + ' × ' + racH(n2.k, n2.m, n2.L)
      var den2 = racH(prod.k, prod.m, prod.L)
      var etapes = [fracH(nb(p), den1)]
      if (den2 !== den1 && prod.L === 1n) etapes.push(fracH(nb(p), den2))   // pas de fraction de fraction
      var dernier = '<strong>' + cosH + '</strong>'
      if (etapes[etapes.length - 1] !== cosH) etapes.push(dernier)
      else etapes[etapes.length - 1] = dernier
      lignes.push('<p class="ag__calc">' + cosL + ' = ' + etapes.join(' = ') + (mp === 1n && decimal(cosR) ? '' : ' ≈ ' + approx(cosV, 3)) + '</p>')
    }
    blocs.push({ titre: 'Le cosinus de l’angle', html: lignes.join('') })
    R.angleTxt = exact !== null ? exact + '°' : approx(deg, 1) + '°'
    var angleH
    if (exact === 90) angleH = 'Le produit scalaire est nul : ' + lettre + ' = <strong>90°</strong>.'
    else if (exact !== null) angleH = 'cos ' + lettre + ' = ' + cosH + ' est une valeur remarquable : ' + lettre + ' = <strong>' + exact + '°</strong>.'
    else angleH = 'La touche cos<sup>−1</sup> (ou arccos) de la calculatrice, en degrés, donne ' + lettre + ' ≈ <strong>' + approx(deg, 1) + '°</strong> au dixième de degré.'
    blocs.push({ titre: 'L’angle', html: '<p class="ag__calc">' + angleH + '</p>' })
    var les = pts ? 'les vecteurs ' + vec('AB') + ' et ' + vec('AC') : 'les vecteurs ' + vec('u') + ' et ' + vec('v')
    if (p[0] === 0n) R.nature = 'Produit scalaire nul : ' + les + ' sont orthogonaux' + (pts ? ', le triangle ABC est rectangle en A.' : '.')
    else if (exact === 0) R.nature = 'cos ' + lettre + ' = 1 : ' + les + ' sont colinéaires et de même sens.'
    else if (exact === 180) R.nature = 'cos ' + lettre + ' = −1 : ' + les + ' sont colinéaires et de sens contraires.'
    else if (signe(p) > 0) R.nature = 'Produit scalaire positif : l’angle ' + lettre + ' est aigu, ' + lettre + (exact !== null ? ' = ' : ' ≈ ') + R.angleTxt + '.'
    else R.nature = 'Produit scalaire négatif : l’angle ' + lettre + ' est obtus, ' + lettre + (exact !== null ? ' = ' : ' ≈ ') + R.angleTxt + '.'
    R.html = { formule: ps + ' = ' + nb(p) }
    R.cosH = cosH
    return R
  }

  // ---------- Figure ----------
  function figure(R) {
    var U = [num(R.u[0]), num(R.u[1])], V = [num(R.v[0]), num(R.v[1])]
    var minx = Math.min(0, U[0], V[0]), maxx = Math.max(0, U[0], V[0])
    var miny = Math.min(0, U[1], V[1]), maxy = Math.max(0, U[1], V[1])
    var w = maxx - minx, h = maxy - miny
    var s = Math.min(w ? 250 / w : Infinity, h ? 190 / h : Infinity)
    var pad = 38
    var W = w * s + 2 * pad, H = h * s + 2 * pad
    var dx = W < 220 ? (220 - W) / 2 : 0
    W = Math.max(W, 220)
    var X = function (x) { return pad + dx + (x - minx) * s }
    var Y = function (y) { return pad + (maxy - y) * s }
    var f = function (x) { return (Math.round(x * 10) / 10).toString() }
    var ox = X(0), oy = Y(0)
    var o = ['<svg class="sr__svg ps__svg" viewBox="0 0 ' + f(W) + ' ' + f(H) + '" role="img" aria-label="Les vecteurs ' +
      (R.mode === 'points' ? 'AB et AC tracés depuis le point A' : 'u et v tracés depuis un même point') + ', et l’angle entre eux">']
    var svgU = [X(U[0]) - ox, Y(U[1]) - oy], svgV = [X(V[0]) - ox, Y(V[1]) - oy]
    var lu = Math.hypot(svgU[0], svgU[1]), lv = Math.hypot(svgV[0], svgV[1])
    var du = [svgU[0] / lu, svgU[1] / lu], dv = [svgV[0] / lv, svgV[1] / lv]
    // angle
    if (R.angle === 90) {
      var r1 = 11
      o.push('<path d="M' + f(ox + r1 * du[0]) + ' ' + f(oy + r1 * du[1]) + ' L' + f(ox + r1 * (du[0] + dv[0])) + ' ' + f(oy + r1 * (du[1] + dv[1])) +
        ' L' + f(ox + r1 * dv[0]) + ' ' + f(oy + r1 * dv[1]) + '" fill="none" stroke="#c77d12" stroke-width="1.6"/>')
    } else if (R.angle !== 0) {
      var a1 = Math.atan2(du[1], du[0]), a2 = Math.atan2(dv[1], dv[0])
      var diff = a2 - a1
      while (diff <= -Math.PI) diff += 2 * Math.PI
      while (diff > Math.PI) diff -= 2 * Math.PI
      var r = Math.max(16, Math.min(32, 0.35 * Math.min(lu, lv)))
      o.push('<path d="M' + f(ox + r * du[0]) + ' ' + f(oy + r * du[1]) + ' A' + f(r) + ' ' + f(r) + ' 0 0 ' + (diff > 0 ? 1 : 0) + ' ' +
        f(ox + r * dv[0]) + ' ' + f(oy + r * dv[1]) + '" fill="rgba(240,162,59,0.16)" stroke="#c77d12" stroke-width="1.6"/>')
      var am = a1 + diff / 2
      o.push('<text x="' + f(ox + (r + 13) * Math.cos(am)) + '" y="' + f(oy + (r + 13) * Math.sin(am)) + '" text-anchor="middle" dominant-baseline="central" class="ps__th">θ</text>')
    }
    var fleche = function (d, l, coul) {
      var hl = Math.min(12, l * 0.35), hw = hl * 0.42
      var tx = ox + d[0] * l, ty = oy + d[1] * l, bx = tx - d[0] * hl, by = ty - d[1] * hl
      return '<line x1="' + f(ox) + '" y1="' + f(oy) + '" x2="' + f(bx) + '" y2="' + f(by) + '" stroke="' + coul + '" stroke-width="2.6" stroke-linecap="round"/>' +
        '<polygon points="' + f(tx) + ',' + f(ty) + ' ' + f(bx - d[1] * hw) + ',' + f(by + d[0] * hw) + ' ' + f(bx + d[1] * hw) + ',' + f(by - d[0] * hw) + '" fill="' + coul + '"/>'
    }
    o.push(fleche(du, lu, '#1B3C8E'), fleche(dv, lv, '#3B8544'))
    var etiquette = function (d, l, txt, coul, vecteur) {
      var x = ox + d[0] * (l + 15), y = oy + d[1] * (l + 15)
      var t = '<text x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle" dominant-baseline="central" class="ps__lib" fill="' + coul + '">' + txt + '</text>'
      if (vecteur) t += '<path d="M' + f(x - 6) + ' ' + f(y - 12) + ' H' + f(x + 5) + ' M' + f(x + 2) + ' ' + f(y - 14.5) + ' L' + f(x + 5.5) + ' ' + f(y - 12) + ' L' + f(x + 2) + ' ' + f(y - 9.5) + '" fill="none" stroke="' + coul + '" stroke-width="1.3"/>'
      return t
    }
    if (R.mode === 'points') {
      o.push(etiquette(du, lu, 'B', '#1B3C8E', false), etiquette(dv, lv, 'C', '#3B8544', false))
      var bis = [-(du[0] + dv[0]), -(du[1] + dv[1])], lb = Math.hypot(bis[0], bis[1])
      if (lb < 1e-6) bis = [-du[1], du[0]]; else bis = [bis[0] / lb, bis[1] / lb]
      o.push('<circle cx="' + f(ox) + '" cy="' + f(oy) + '" r="3" fill="#1C2130"/>')
      o.push('<text x="' + f(ox + bis[0] * 15) + '" y="' + f(oy + bis[1] * 15) + '" text-anchor="middle" dominant-baseline="central" class="ps__lib" fill="#1C2130">A</text>')
    } else {
      o.push(etiquette(du, lu, 'u', '#1B3C8E', true), etiquette(dv, lv, 'v', '#3B8544', true))
      o.push('<circle cx="' + f(ox) + '" cy="' + f(oy) + '" r="3" fill="#1C2130"/>')
    }
    o.push('</svg>')
    return o.join('')
  }

  // ---------- Rendu ----------
  function resultatHtml(R) {
    if (R.erreur) return '<p class="sr__erreur">' + e(R.erreur) + '</p>'
    var o = ['<p class="sr__formule ps__formule">' + R.html.formule + '</p>', '<p class="sr__nature">' + R.nature + '</p>']
    if (!R.nul) o.push('<figure class="sr__graph ps__graph">' + figure(R) + '<figcaption>' + (R.mode === 'points' ? 'Les vecteurs tracés depuis A' : 'Les deux vecteurs tracés depuis un même point') +
      ', dans un repère orthonormé ; l’angle est marqué en orange.</figcaption></figure>')
    o.push('<div class="ag__blocs">' + R.blocs.map(function (b) { return '<div class="ag__bloc"><p class="ag__titre">' + b.titre + '</p>' + b.html + '</div>' }).join('') + '</div>')
    return o.join('')
  }
  // Texte lisible (annonce pour les lecteurs d'écran, vérification) : fractions a/b, racines √(…), vecteurs nommés.
  function texteBrut(h) {
    var s = String(h).replace(/<sup>2<\/sup>/g, '²').replace(/<sup>−1<\/sup>/g, '⁻¹').replace(/<sub>([^<]*)<\/sub>/g, '$1')
      .replace(/<span class="ps__(?:v|angle)">([^<]*)<\/span>/g, '$1').replace(/<\/?(?:i|strong)>/g, '')
    // racines et fractions s'emboîtent dans les deux sens : on réécrit toujours la plus intérieure
    var avant = null
    while (avant !== s) {
      avant = s
      s = s.replace(/√<span class="ps__rad">([^<]*)<\/span>/g, function (m, x) { return /^\d+$/.test(x.split(FINE).join('')) ? '√' + x : '√(' + x + ')' })
      s = s.replace(/<span class="cr__frac"><span>([^<]*)<\/span><span>([^<]*)<\/span><\/span>/g, function (m, a, b) {
        // « 12/2√85 » se lirait (12/2)√85 : un produit écrit sans signe (2√85) est mis entre parenthèses
        var par = function (x) { return /[ ×+−]|[\d)]√/.test(x.replace(/^−/, '')) ? '(' + x + ')' : x }
        return par(a) + '/' + par(b)
      })
    }
    return s.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&')
  }
  function resultatTxt(R) {
    if (R.erreur) return R.erreur
    return texteBrut(R.html.formule) + '. ' + texteBrut(R.nature)
  }

  var api = { EXEMPLES: EXEMPLES, construire: construire, resultatHtml: resultatHtml, resultatTxt: resultatTxt, texteBrut: texteBrut, racine: racine }
  if (typeof window !== 'undefined') window.OTScalaire = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var sec = document.querySelector('[data-outil="produit-scalaire"]')
  if (!sec) return
  var zone = sec.querySelector('[data-ps-resultat]'), annonce = sec.querySelector('[data-ps-annonce]')
  var minuterie = null
  function mode() { return sec.getAttribute('data-ps-mode') }
  function valeurs() {
    var o = {}
    ;[].forEach.call(sec.querySelectorAll('[data-ps-champ]'), function (x) { o[x.getAttribute('data-ps-champ')] = x.value })
    return o
  }
  function maj() {
    var R = construire(mode(), valeurs())
    ;[].forEach.call(sec.querySelectorAll('[data-ps-champ]'), function (x) {
      var k = x.getAttribute('data-ps-champ')
      x.classList.toggle('is-faux', !!R.erreur && R.erreur.indexOf(NOMS[k]) >= 0)
    })
    zone.innerHTML = resultatHtml(R)
    sec.classList.toggle('is-vide', !!R.erreur)
    clearTimeout(minuterie)
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(R) }, 700)
  }
  function choisirMode(m) {
    sec.setAttribute('data-ps-mode', m)
    ;[].forEach.call(sec.querySelectorAll('[data-ps-mode-bouton]'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-ps-mode-bouton') === m ? 'true' : 'false') })
    ;[].forEach.call(sec.querySelectorAll('[data-ps-groupe]'), function (g) { g.hidden = g.getAttribute('data-ps-groupe') !== m })
  }
  function relacher() {
    ;[].forEach.call(sec.querySelectorAll('[data-ps-exemple]'), function (y) { y.setAttribute('aria-pressed', 'false') })
  }
  sec.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-ps-exemple]')
    if (b) {
      var ex = EXEMPLES[Number(b.getAttribute('data-ps-exemple'))]
      choisirMode(ex[1])
      Object.keys(ex[2]).forEach(function (k) { var x = sec.querySelector('[data-ps-champ="' + k + '"]'); if (x) x.value = ex[2][k] })
      ;[].forEach.call(sec.querySelectorAll('[data-ps-exemple]'), function (y) { y.setAttribute('aria-pressed', y === b ? 'true' : 'false') })
      maj()
      return
    }
    var m = ev.target.closest('[data-ps-mode-bouton]')
    if (m) { choisirMode(m.getAttribute('data-ps-mode-bouton')); relacher(); maj() }
  })
  sec.addEventListener('input', function (ev) { if (ev.target.hasAttribute('data-ps-champ')) { relacher(); maj() } })
  maj()
})()
