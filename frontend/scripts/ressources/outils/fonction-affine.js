/* Fonction affine passant par deux points (3e).
 * Pour deux points A(xA ; yA) et B(xB ; yB) (décimaux ou fractions comme 1/3),
 * il affiche la fonction f(x) = ax + b, sa nature (affine, linéaire,
 * constante), chaque étape du calcul de a et de b en valeurs EXACTES
 * (fractions de BigInt), la vérification avec B, et, si on les demande,
 * l'image d'un nombre et l'antécédent d'un nombre. La droite est tracée avec
 * son triangle de pente.
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend l'outil interactif ;
 *  - au build, scripts/ressources/fonction-affine.mjs l'exécute (sans document)
 *    pour écrire le résultat du premier exemple dans le HTML lisible sans
 *    JavaScript.
 * window.OTAffine expose le calcul ; contenu/exercices-corriges/fonctions-3e/
 * verifier.py le compare à un calcul exact indépendant. */
(function () {
  'use strict'
  var MOINS = '−'
  var NBSP = ' '                     // espace fine insécable (milliers)
  var MAX = 1000000000

  // Exemples proposés : [libellé, xA, yA, xB, yB, image de, antécédent de].
  var EXEMPLES = [
    ['Deux points', '-1', '5', '3', '-3', '5', '-1'],
    ['Un tarif : 4 séances 70 €, 10 séances 145 €', '4', '70', '10', '145', '15', '270'],
    ['Coefficient en fraction', '0', '1', '3', '3', '6', '0'],
    ['Fonction linéaire', '5', '6', '10', '12', '25', '18'],
    ['Fonction constante', '-2', '4', '5', '4', '3', '4'],
    ['Même abscisse', '2', '1', '2', '5', '', '']
  ]

  // ---------- Fractions exactes [numérateur, dénominateur > 0] (BigInt) ----------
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
  function fEq(a, b) { return a[0] === b[0] && a[1] === b[1] }
  function fSigne(a) { return a[0] > 0n ? 1 : a[0] < 0n ? -1 : 0 }
  function fNum(a) { return Number(a[0]) / Number(a[1]) }
  function fOpp(a) { return [-a[0], a[1]] }
  var UN = [1n, 1n]

  // Lecture d'un nombre : 0,9 ; -3 ; 1/3 ; 2,5/4. Renvoie une fraction ou null.
  function lireDecimal(s) {
    var m = /^([-+]?)(\d+)(?:[.,](\d+))?$/.exec(s)
    if (!m) return null
    var dec = m[3] || ''
    if (m[2].length + dec.length > 15) return null
    var n = BigInt(m[2] + dec)
    return fr(m[1] === '-' ? -n : n, 10n ** BigInt(dec.length))
  }
  function lire(texte) {
    var s = String(texte == null ? '' : texte).replace(/[\s  ]/g, '').replace(/[−–]/g, '-')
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

  // ---------- Écriture française ----------
  function milliers(ent) { return ent.replace(/\B(?=(\d{3})+(?!\d))/g, NBSP) }
  // Valeur absolue d'un nombre exact : décimal s'il a au plus 6 décimales, sinon null.
  function decimalAbs(a) {
    var n = a[0] < 0n ? -a[0] : a[0], d = a[1]
    for (var k = 0; k <= 6; k++) {
      var p = 10n ** BigInt(k)
      if ((n * p) % d === 0n) {
        var v = (n * p / d).toString()
        if (k === 0) return milliers(v)
        while (v.length <= k) v = '0' + v
        return milliers(v.slice(0, v.length - k)) + ',' + v.slice(v.length - k)
      }
    }
    return null
  }
  // Texte simple : « −2 », « 12,5 », « −2/3 ».
  function fracTexte(a) {
    var neg = fSigne(a) < 0 ? MOINS : ''
    var dec = decimalAbs(a)
    if (dec !== null) return neg + dec
    return neg + milliers((a[0] < 0n ? -a[0] : a[0]).toString()) + '/' + milliers(a[1].toString())
  }
  // Fraction superposée (HTML) : numérateur au-dessus du dénominateur.
  function fracHtml(haut, bas) {
    return '<span class="fa__frac"><span>' + haut + '</span><span>' + bas + '</span></span>'
  }
  // Nombre exact en HTML : décimal, ou fraction superposée précédée de son signe.
  function nb(a) {
    var neg = fSigne(a) < 0 ? MOINS : ''
    var dec = decimalAbs(a)
    if (dec !== null) return neg + dec
    return neg + fracHtml(milliers((a[0] < 0n ? -a[0] : a[0]).toString()), milliers(a[1].toString()))
  }
  // Entre parenthèses s'il est négatif : « (−2) ».
  function par(a) { return fSigne(a) < 0 ? '(' + nb(a) + ')' : nb(a) }
  // « + 3 », « − 5 » : un nombre précédé de son signe.
  function signe(a) { return fSigne(a) < 0 ? ' ' + MOINS + ' ' + nb(fOpp(a)) : ' + ' + nb(a) }
  function texteBrut(h) {
    return String(h).replace(/<span class="fa__frac"><span>([^<]*)<\/span><span>([^<]*)<\/span><\/span>(?=<i>x<\/i>)/g, '($1/$2)')
      .replace(/<span class="fa__frac"><span>([^<]*)<\/span><span>([^<]*)<\/span><\/span>/g, '$1/$2')
      .replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')
  }
  function e(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;') }

  var X = '<i>x</i>', F = '<i>f</i>'
  // a·x écrit proprement : « 2x », « −x », « x », « 2/3 x ».
  function termeX(a) {
    if (fEq(a, UN)) return X
    if (fEq(a, fOpp(UN))) return MOINS + X
    return nb(a) + X
  }
  // Expression complète « ax + b ».
  function expression(a, b) {
    if (fSigne(a) === 0) return nb(b)
    return termeX(a) + (fSigne(b) === 0 ? '' : signe(b))
  }
  // « a × x0 + b » avec ses parenthèses, pour une image.
  function calculImage(a, b, x) {
    return nb(a) + ' × ' + par(x) + (fSigne(b) === 0 ? '' : signe(b))
  }

  // ---------- Calcul ----------
  function construire(sxA, syA, sxB, syB, sx0, sy0) {
    var brut = { xA: sxA, yA: syA, xB: sxB, yB: syB, x0: sx0, y0: sy0 }
    var v = {}, faux = {}
    Object.keys(brut).forEach(function (k) {
      var vide = String(brut[k] == null ? '' : brut[k]).trim() === ''
      v[k] = vide ? null : lire(brut[k])
      faux[k] = vide ? (k === 'x0' || k === 'y0' ? false : true) : !v[k]
    })
    if (faux.xA || faux.yA || faux.xB || faux.yB) {
      return { erreur: 'Saisissez les coordonnées des deux points : des nombres décimaux (2,5 ; −3) ou des fractions (1/3).', faux: faux }
    }
    if (faux.x0 || faux.y0) {
      return { erreur: 'Vérifiez ' + (faux.x0 ? 'le nombre dont on cherche l’image' : 'le nombre dont on cherche l’antécédent') + ' : un nombre décimal ou une fraction.', faux: faux }
    }
    if (Object.keys(v).some(function (k) { return v[k] && Math.abs(fNum(v[k])) > MAX })) {
      return { erreur: 'Choisissez des nombres plus petits (au plus un milliard).', faux: faux }
    }
    var xA = v.xA, yA = v.yA, xB = v.xB, yB = v.yB
    var dx = fSub(xB, xA), dy = fSub(yB, yA)
    if (fSigne(dx) === 0) {
      return {
        erreur: fSigne(dy) === 0
          ? 'Les points A et B sont confondus : par un seul point passent une infinité de droites. Choisissez deux points différents.'
          : 'Les points A et B ont la même abscisse, ' + fracTexte(xA) + ' : la droite (AB) est verticale. Elle ne représente pas une fonction, car le nombre ' + fracTexte(xA) + ' aurait deux images, ' + fracTexte(yA) + ' et ' + fracTexte(yB) + '.',
        faux: faux
      }
    }
    var a = fDiv(dy, dx)
    var b = fSub(yA, fMul(a, xA))
    var r = { xA: xA, yA: yA, xB: xB, yB: yB, a: a, b: b, faux: faux }
    r.nature = fSigne(a) === 0 ? 'Fonction constante : sa droite est parallèle à l’axe des abscisses.'
      : fSigne(b) === 0 ? 'Fonction linéaire (b = 0) : sa droite passe par l’origine du repère.'
        : 'Fonction affine : sa droite ne passe pas par l’origine du repère.'
    r.formule = F + '(' + X + ') = ' + expression(a, b)

    var etapes = []
    // a
    var quotient = fracHtml(nb(yB) + ' ' + MOINS + ' ' + par(yA), nb(xB) + ' ' + MOINS + ' ' + par(xA))
    var ecart = fEq(dx, UN) || fracTexte(a) === fracTexte(dy) + '/' + fracTexte(dx) ? '' : ' = ' + fracHtml(nb(dy), nb(dx))
    etapes.push('<strong>Coefficient directeur</strong> : <i>a</i> = ' + fracHtml('<i>y</i><sub>B</sub> ' + MOINS + ' <i>y</i><sub>A</sub>', '<i>x</i><sub>B</sub> ' + MOINS + ' <i>x</i><sub>A</sub>') +
      ' = ' + quotient + ecart + ' = ' + nb(a) + '.')
    // b
    if (fSigne(a) === 0) {
      etapes.push('<strong>Ordonnée à l’origine</strong> : <i>a</i> = 0, donc ' + F + '(' + X + ') = <i>b</i> pour tout nombre ' + X + ', et <i>b</i> = ' + F + '(' + nb(xA) + ') = ' + nb(b) + '.')
    } else if (fSigne(xA) === 0) {
      etapes.push('<strong>Ordonnée à l’origine</strong> : A est sur l’axe des ordonnées, donc <i>b</i> = <i>y</i><sub>A</sub> = ' + nb(b) + '.')
    } else {
      var produit = fMul(a, xA)
      etapes.push('<strong>Ordonnée à l’origine</strong> : ' + F + '(' + nb(xA) + ') = ' + nb(yA) + ' donne <i>a</i> × ' + par(xA) + ' + <i>b</i> = ' + nb(yA) +
        ', donc <i>b</i> = ' + nb(yA) + ' ' + MOINS + ' ' + par(a) + ' × ' + par(xA) + ' = ' + nb(yA) + ' ' + MOINS + ' ' + par(produit) + ' = ' + nb(b) + '.')
    }
    // vérification
    etapes.push('<strong>Vérification avec B</strong> : ' + F + '(' + nb(xB) + ') = ' +
      (fSigne(a) === 0 ? '' : calculImage(a, b, xB) + ' = ') + nb(yB) + ', l’ordonnée de B ✓')
    r.etapes = etapes

    // image et antécédent demandés
    if (v.x0) {
      var im = fAdd(fMul(a, v.x0), b)
      r.image = { x: v.x0, y: im, html: F + '(' + nb(v.x0) + ') = ' + (fSigne(a) === 0 ? '' : calculImage(a, b, v.x0) + ' = ') + nb(im) }
    }
    if (v.y0) {
      if (fSigne(a) === 0) {
        r.antecedent = fEq(v.y0, b)
          ? { tous: true, y: v.y0, html: 'Tous les nombres sont des antécédents de ' + nb(v.y0) + ' : la fonction vaut toujours ' + nb(b) + '.' }
          : { aucun: true, y: v.y0, html: nb(v.y0) + ' n’a aucun antécédent : la fonction vaut toujours ' + nb(b) + '.' }
      } else {
        var xs = fDiv(fSub(v.y0, b), a)
        var haut = fSigne(b) === 0 ? nb(v.y0) : nb(v.y0) + ' ' + MOINS + ' ' + par(b)
        r.antecedent = {
          x: xs, y: v.y0,
          html: expression(a, b) + ' = ' + nb(v.y0) + ' donne ' + X + ' = ' + fracHtml(haut, nb(a)) + ' = ' + nb(xs)
        }
      }
    }
    return r
  }

  // ---------- Graphique (SVG) ----------
  function pas(etendue, n) {
    var brut = etendue / n, p = Math.pow(10, Math.floor(Math.log10(brut))), m = brut / p
    return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 2.5 ? 2.5 : m <= 5 ? 5 : 10) * p
  }
  function court(x) {
    var t = Math.abs(x) >= 1e6 ? x.toExponential(1).replace('e+', 'e') : String(Math.round(x * 1e6) / 1e6)
    return t.replace('-', MOINS).replace('.', ',')
  }
  // W : largeur réelle en pixels (le texte du dessin garde ainsi sa taille sur téléphone).
  function graphique(r, W) {
    W = Math.max(280, Math.min(720, Math.round(W || 560)))
    var H = W < 420 ? 280 : 330, g = 46, d = 14, h = 14, bas = 30
    var a = fNum(r.a), b = fNum(r.b)
    var xs = [fNum(r.xA), fNum(r.xB), 0], ys = [fNum(r.yA), fNum(r.yB), b, 0]
    if (r.image) { xs.push(fNum(r.image.x)); ys.push(fNum(r.image.y)) }
    if (r.antecedent && r.antecedent.x) { xs.push(fNum(r.antecedent.x)); ys.push(fNum(r.antecedent.y)) }
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs)
    var y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys)
    var mx = (x1 - x0) * 0.12 || 1, my = (y1 - y0) * 0.12 || 1
    x0 -= mx; x1 += mx; y0 -= my; y1 += my
    var sx = pas(x1 - x0, W < 420 ? 5 : 7), sy = pas(y1 - y0, 6)
    x0 = Math.floor(x0 / sx) * sx; x1 = Math.ceil(x1 / sx) * sx
    y0 = Math.floor(y0 / sy) * sy; y1 = Math.ceil(y1 / sy) * sy
    var PX = function (v) { return g + (W - g - d) * (v - x0) / (x1 - x0) }
    var PY = function (v) { return h + (H - h - bas) * (y1 - v) / (y1 - y0) }
    var f1 = function (v) { return v.toFixed(1) }
    var o = ['<svg class="sr__svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + e(descriptionGraphique(r)) + '">']
    var v
    for (v = x0; v <= x1 + sx / 2; v += sx) {
      o.push('<line class="sr__grille" x1="' + f1(PX(v)) + '" x2="' + f1(PX(v)) + '" y1="' + h + '" y2="' + (H - bas) + '"/>')
      o.push('<text class="sr__gx" x="' + f1(PX(v)) + '" y="' + (H - bas + 18) + '">' + court(Math.abs(v) < sx / 1e6 ? 0 : v) + '</text>')
    }
    for (v = y0; v <= y1 + sy / 2; v += sy) {
      o.push('<line class="sr__grille" x1="' + g + '" x2="' + (W - d) + '" y1="' + f1(PY(v)) + '" y2="' + f1(PY(v)) + '"/>')
      o.push('<text class="sr__gy" x="' + (g - 7) + '" y="' + f1(PY(v) + 4) + '">' + court(Math.abs(v) < sy / 1e6 ? 0 : v) + '</text>')
    }
    o.push('<line class="sr__axe" x1="' + g + '" x2="' + (W - d) + '" y1="' + f1(PY(0)) + '" y2="' + f1(PY(0)) + '"/>')
    o.push('<line class="sr__axe" x1="' + f1(PX(0)) + '" x2="' + f1(PX(0)) + '" y1="' + h + '" y2="' + (H - bas) + '"/>')
    // lectures (image, antécédent) en pointillés
    ;[r.image, r.antecedent && r.antecedent.x ? r.antecedent : null].forEach(function (p) {
      if (!p) return
      var px = PX(fNum(p.x)), py = PY(fNum(p.y))
      o.push('<path class="fa__guide" d="M' + f1(px) + ' ' + f1(PY(0)) + 'V' + f1(py) + 'H' + f1(PX(0)) + '"/>')
    })
    // droite y = ax + b, coupée au cadre
    var pts = []
    ;[[x0, a * x0 + b], [x1, a * x1 + b]].forEach(function (p) { pts.push(p) })
    if (a !== 0) [[(y0 - b) / a, y0], [(y1 - b) / a, y1]].forEach(function (p) { pts.push(p) })
    pts = pts.filter(function (p) { return p[0] >= x0 - 1e-9 && p[0] <= x1 + 1e-9 && p[1] >= y0 - 1e-9 && p[1] <= y1 + 1e-9 })
      .sort(function (p, q) { return p[0] - q[0] })
    if (pts.length >= 2) {
      var p0 = pts[0], p1 = pts[pts.length - 1]
      o.push('<line class="fa__droite" x1="' + f1(PX(p0[0])) + '" y1="' + f1(PY(p0[1])) + '" x2="' + f1(PX(p1[0])) + '" y2="' + f1(PY(p1[1])) + '"/>')
    }
    // triangle de pente : de A, on avance jusqu'à l'abscisse de B, puis on monte ou on descend
    var xa = PX(fNum(r.xA)), ya = PY(fNum(r.yA)), xb = PX(fNum(r.xB)), yb = PY(fNum(r.yB))
    var dX = fSub(r.xB, r.xA), dY = fSub(r.yB, r.yA)
    o.push('<line class="fa__pas-h" x1="' + f1(xa) + '" y1="' + f1(ya) + '" x2="' + f1(xb) + '" y2="' + f1(ya) + '"/>')
    o.push('<text class="fa__lab fa__lab--h" x="' + f1((xa + xb) / 2) + '" y="' + f1(yb < ya ? ya + 17 : ya - 8) + '">' + (fSigne(dX) > 0 ? '+' : '') + texteBrut(fracTexte(dX)) + '</text>')
    if (fSigne(dY) !== 0) {
      o.push('<line class="fa__pas-v" x1="' + f1(xb) + '" y1="' + f1(ya) + '" x2="' + f1(xb) + '" y2="' + f1(yb) + '"/>')
      var aDroite = xb > xa
      o.push('<text class="fa__lab fa__lab--v" text-anchor="' + (aDroite ? 'start' : 'end') + '" x="' + f1(xb + (aDroite ? 7 : -7)) + '" y="' + f1((ya + yb) / 2 + 4) + '">' + (fSigne(dY) > 0 ? '+' : '') + texteBrut(fracTexte(dY)) + '</text>')
    }
    // points
    o.push('<circle class="fa__pt fa__pt--b" cx="' + f1(PX(0)) + '" cy="' + f1(PY(b)) + '" r="4.5"/>')
    ;[r.image, r.antecedent && r.antecedent.x ? r.antecedent : null].forEach(function (p) {
      if (p) o.push('<circle class="fa__pt fa__pt--lecture" cx="' + f1(PX(fNum(p.x))) + '" cy="' + f1(PY(fNum(p.y))) + '" r="4.5"/>')
    })
    // A et B : leur nom est écrit perpendiculairement à la droite, du côté
    // opposé au triangle de pente (jamais sur la droite ni dans le triangle).
    var ux = xb - xa, uy = yb - ya, lg = Math.sqrt(ux * ux + uy * uy) || 1
    var nx = -uy / lg, ny = ux / lg
    if (ux * nx > 1e-9 || Math.abs(uy) < 1e-9) { nx = -nx; ny = -ny }   // le coin (xB ; yA) est de l'autre côté
    if (Math.abs(uy) < 1e-9) { nx = 0; ny = 1 }                          // droite horizontale : noms dessous
    o.push('<circle class="fa__pt" cx="' + f1(xa) + '" cy="' + f1(ya) + '" r="5"/>')
    o.push('<circle class="fa__pt" cx="' + f1(xb) + '" cy="' + f1(yb) + '" r="5"/>')
    ;[['A', xa, ya], ['B', xb, yb]].forEach(function (p) {
      o.push('<text class="fa__nom" x="' + f1(p[1] + nx * 15) + '" y="' + f1(p[2] + ny * 15 + 5) + '">' + p[0] + '</text>')
    })
    o.push('</svg>')
    return o.join('')
  }
  function descriptionGraphique(r) {
    return 'Droite représentant f(x) = ' + texteBrut(expression(r.a, r.b)) + ', passant par A(' + fracTexte(r.xA) + ' ; ' + fracTexte(r.yA) +
      ') et B(' + fracTexte(r.xB) + ' ; ' + fracTexte(r.yB) + '), avec le triangle de pente de A vers B.'
  }

  // ---------- Rendu ----------
  function resultatHtml(r, largeur) {
    if (r.erreur) return '<p class="sr__erreur">' + e(r.erreur) + '</p>'
    var o = []
    o.push('<p class="sr__nature">' + r.nature + '</p>')
    o.push('<p class="sr__formule">' + r.formule + '</p>')
    o.push('<ul class="sr__etapes">' + r.etapes.map(function (x) { return '<li>' + x + '</li>' }).join('') + '</ul>')
    var faits = []
    if (r.image) faits.push('<div><dt>Image de ' + nb(r.image.x) + '</dt><dd>' + r.image.html + '</dd></div>')
    if (r.antecedent) faits.push('<div><dt>Antécédent de ' + nb(r.antecedent.y) + '</dt><dd>' + r.antecedent.html + '</dd></div>')
    if (faits.length) o.push('<dl class="sr__faits">' + faits.join('') + '</dl>')
    o.push('<figure class="sr__graph">' + graphique(r, largeur) + '<figcaption>La droite de <i>f</i> passe par A et B. ' +
      (fSigne(r.a) === 0
        ? 'En vert, on avance de A jusqu’à B sans monter ni descendre : le coefficient directeur est 0.'
        : 'En vert, on avance de A jusqu’à l’abscisse de B ; en orange, on monte ou on descend jusqu’à B : le coefficient directeur est le quotient des deux.') +
      ' Le point vert de l’axe des ordonnées donne <i>b</i>' +
      (r.image || (r.antecedent && r.antecedent.x) ? ' ; en orange pointillé, les lectures demandées' : '') + '.</figcaption></figure>')
    return o.join('')
  }
  function resultatTxt(r) {
    if (r.erreur) return r.erreur
    var t = texteBrut(r.formule) + ' : a = ' + fracTexte(r.a) + ', b = ' + fracTexte(r.b) + '.'
    if (r.image) t += ' Image de ' + fracTexte(r.image.x) + ' : ' + fracTexte(r.image.y) + '.'
    if (r.antecedent) t += r.antecedent.x ? ' Antécédent de ' + fracTexte(r.antecedent.y) + ' : ' + fracTexte(r.antecedent.x) + '.' : ' ' + texteBrut(r.antecedent.html)
    return t
  }

  var api = { EXEMPLES: EXEMPLES, construire: construire, resultatHtml: resultatHtml, resultatTxt: resultatTxt, lire: lire, fracTexte: fracTexte }
  if (typeof window !== 'undefined') window.OTAffine = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="fonction-affine"]')
  if (!s) return
  var champs = {}
  ;['xA', 'yA', 'xB', 'yB', 'x0', 'y0'].forEach(function (k) { champs[k] = s.querySelector('[data-fa-champ="' + k + '"]') })
  var zone = s.querySelector('[data-fa-resultat]'), annonce = s.querySelector('[data-fa-annonce]')
  var minuterie = null, larg = 0
  function maj() {
    var r = construire(champs.xA.value, champs.yA.value, champs.xB.value, champs.yB.value, champs.x0.value, champs.y0.value)
    Object.keys(champs).forEach(function (k) { champs[k].classList.toggle('is-faux', !!(r.faux && r.faux[k])) })
    larg = zone.clientWidth
    zone.innerHTML = resultatHtml(r, larg)
    s.classList.toggle('is-vide', !!r.erreur)
    clearTimeout(minuterie)
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(r) }, 600)
  }
  s.addEventListener('click', function (ev) {
    var bouton = ev.target.closest('[data-fa-exemple]')
    if (!bouton) return
    var x = EXEMPLES[Number(bouton.getAttribute('data-fa-exemple'))]
    ;['xA', 'yA', 'xB', 'yB', 'x0', 'y0'].forEach(function (k, i) { champs[k].value = x[i + 1] })
    ;[].forEach.call(s.querySelectorAll('[data-fa-exemple]'), function (y) { y.setAttribute('aria-pressed', y === bouton ? 'true' : 'false') })
    maj()
  })
  Object.keys(champs).forEach(function (k) {
    champs[k].addEventListener('input', function () {
      ;[].forEach.call(s.querySelectorAll('[data-fa-exemple]'), function (y) { y.setAttribute('aria-pressed', 'false') })
      maj()
    })
  })
  // Le graphique est redessiné à la largeur de l'écran (rotation du téléphone…).
  var attente = null
  window.addEventListener('resize', function () {
    clearTimeout(attente)
    attente = setTimeout(function () { if (Math.abs(zone.clientWidth - larg) > 24) maj() }, 150)
  })
  maj()
})()
