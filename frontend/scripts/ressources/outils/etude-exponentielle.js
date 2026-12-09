/* Étude d'une fonction f(x) = (ax + b)e^(cx) + d (Terminale).
 * Pour quatre nombres a, b, c, d (décimaux ou fractions comme 1/3, c non nul),
 * il affiche la dérivée calculée pas à pas, le signe de f′, l'extremum en
 * valeur EXACTE (fractions de BigInt et exponentielle), le tableau de
 * variations avec les limites et leur justification, la convexité, le point
 * d'inflexion et, si on la demande, la tangente en un point. La courbe est
 * tracée avec son asymptote horizontale y = d.
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend l'outil interactif ;
 *  - au build, scripts/ressources/etude-exponentielle.mjs l'exécute (sans
 *    document) pour écrire le résultat du premier exemple dans le HTML lisible
 *    sans JavaScript.
 * window.OTExpo expose le calcul ; contenu/exercices-corriges/exponentielle-terminale/
 * verifier.py le compare à un calcul indépendant. */
(function () {
  'use strict'
  var MOINS = '−'
  var NBSP = ' '                     // espace fine insécable (milliers)
  var MAX = 10000, MAX_C = 20

  // Exemples proposés : [libellé, a, b, c, d, tangente en].
  // Aucun n'est une fonction des exercices de la page : l'outil sert à vérifier, pas à donner les réponses.
  var EXEMPLES = [
    ['(x + 1)e⁻ˣ', '1', '1', '-1', '0', '2'],
    ['(3 − x)eˣ', '-1', '3', '1', '0', '0'],
    ['5x e^(−0,2x)', '5', '0', '-0,2', '0', ''],
    ['(x − 1)e²ˣ + 3', '1', '-1', '2', '3', ''],
    ['2e⁻ˣ + 1 (a = 0)', '0', '2', '-1', '1', '0']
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
  var ZERO = [0n, 1n], UN = [1n, 1n], DEUX = [2n, 1n]

  // Lecture d'un nombre : 0,5 ; -3 ; 1/3 ; 2,5/4. Renvoie une fraction ou null.
  function lireDecimal(s) {
    var m = /^([-+]?)(\d+)(?:[.,](\d+))?$/.exec(s)
    if (!m) return null
    var dec = m[3] || ''
    if (m[2].length + dec.length > 12) return null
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
  // Texte simple : « −2 », « 0,5 », « −2/3 ».
  function fracTexte(a) {
    var neg = fSigne(a) < 0 ? MOINS : ''
    var dec = decimalAbs(a)
    if (dec !== null) return neg + dec
    return neg + milliers((a[0] < 0n ? -a[0] : a[0]).toString()) + '/' + milliers(a[1].toString())
  }
  function fracHtml(haut, bas) {
    return '<span class="ee__frac"><span>' + haut + '</span><span>' + bas + '</span></span>'
  }
  // Nombre exact en HTML : décimal, ou fraction superposée précédée de son signe.
  function nb(a) {
    var neg = fSigne(a) < 0 ? MOINS : ''
    var dec = decimalAbs(a)
    if (dec !== null) return neg + dec
    return neg + fracHtml(milliers((a[0] < 0n ? -a[0] : a[0]).toString()), milliers(a[1].toString()))
  }
  function par(a) { return fSigne(a) < 0 ? '(' + nb(a) + ')' : nb(a) }
  function signe(a) { return fSigne(a) < 0 ? ' ' + MOINS + ' ' + nb(fOpp(a)) : ' + ' + nb(a) }
  // Valeur approchée : au plus 3 décimales, virgule, espaces des milliers.
  function approx(v) {
    if (!isFinite(v)) return v > 0 ? '+∞' : MOINS + '∞'
    var r = Math.round(v * 1000) / 1000
    if (r === 0) r = 0
    var t = Math.abs(r).toFixed(3).replace(/0+$/, '').replace(/\.$/, '')
    var p = t.split('.')
    return (r < 0 ? MOINS : '') + milliers(p[0]) + (p[1] ? ',' + p[1] : '')
  }
  function texteBrut(h) {
    return String(h).replace(/<span class="ee__frac"><span>([^<]*)<\/span><span>([^<]*)<\/span><\/span>/g, '$1/$2')
      .replace(/<sup>/g, '^(').replace(/<\/sup>/g, ')').replace(/<[^>]+>/g, '')
      .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')
  }
  function e(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;') }

  var X = '<i>x</i>', F = '<i>f</i>'
  // k·x : « 2x », « −x », « x », « 2/3 x ».
  function termeX(k) {
    if (fEq(k, UN)) return X
    if (fEq(k, fOpp(UN))) return MOINS + X
    return nb(k) + X
  }
  // « px + q »
  function lineaire(p, q) {
    if (fSigne(p) === 0) return nb(q)
    return termeX(p) + (fSigne(q) === 0 ? '' : signe(q))
  }
  // Exposant « cx » écrit en texte (dans un exposant, pas de fraction superposée).
  function expoX(c) {
    if (fEq(c, UN)) return X
    if (fEq(c, fOpp(UN))) return MOINS + X
    var t = fracTexte(c)
    return (t.indexOf('/') >= 0 ? '(' + t + ')' : t) + X
  }
  function puissE(expo) { return 'e<sup>' + expo + '</sup>' }
  // (px + q)·e^(cx), écrit comme au tableau.
  function produitExp(p, q, c) {
    var E = puissE(expoX(c))
    if (fSigne(p) === 0) {
      if (fSigne(q) === 0) return '0'
      if (fEq(q, UN)) return E
      if (fEq(q, fOpp(UN))) return MOINS + E
      return nb(q) + E
    }
    if (fSigne(q) === 0) return termeX(p) + ' ' + E
    return '(' + lineaire(p, q) + ')' + E
  }
  // Valeur exacte K·e^Q + D, et sa valeur approchée.
  function valeurExp(K, Q, D) {
    if (fSigne(K) === 0 || fSigne(Q) === 0) return { html: nb(fAdd(fSigne(Q) === 0 ? K : ZERO, D)), exact: true, v: fNum(fSigne(Q) === 0 ? K : ZERO) + fNum(D) }
    var E = fEq(Q, UN) ? 'e' : puissE(fracTexte(Q))
    var h = fEq(K, UN) ? E : fEq(K, fOpp(UN)) ? MOINS + E : nb(K) + NBSP + E
    if (fSigne(D) !== 0) h += signe(D)
    return { html: h, exact: false, v: fNum(K) * Math.exp(fNum(Q)) + fNum(D) }
  }
  // « mx + p » en valeurs approchées : « 1,5x − 0,368 », « −x », « 0,25 ».
  function affineApprox(m, p) {
    var nul = function (v) { return Math.abs(v) < 0.0005 }
    var h = nul(m) ? '' : Math.abs(m - 1) < 0.0005 ? X : Math.abs(m + 1) < 0.0005 ? MOINS + X : approx(m) + X
    if (!h) return approx(p)
    return nul(p) ? h : h + (p < 0 ? ' ' + MOINS + ' ' + approx(-p) : ' + ' + approx(p))
  }
  function avecApprox(val) { return val.exact ? val.html : val.html + ' ≈ ' + approx(val.v) }

  // ---------- Calcul ----------
  function construire(sa, sb, sc, sd, sx0) {
    var brut = { a: sa, b: sb, c: sc, d: sd, x0: sx0 }
    var v = {}, faux = {}
    Object.keys(brut).forEach(function (k) {
      var vide = String(brut[k] == null ? '' : brut[k]).trim() === ''
      v[k] = vide ? null : lire(brut[k])
      faux[k] = vide ? k !== 'x0' : !v[k]
    })
    if (faux.a || faux.b || faux.c || faux.d) {
      return { erreur: 'Saisissez les quatre nombres a, b, c et d : des nombres décimaux (2,5 ; −3) ou des fractions (1/3).', faux: faux }
    }
    if (faux.x0) return { erreur: 'Vérifiez l’abscisse du point de la tangente : un nombre décimal ou une fraction.', faux: faux }
    if (['a', 'b', 'd', 'x0'].some(function (k) { return v[k] && Math.abs(fNum(v[k])) > MAX }) ||
        ['a', 'b', 'c', 'd', 'x0'].some(function (k) { return v[k] && v[k][1] > 1000n })) {
      faux.a = faux.b = faux.d = true
      return { erreur: 'Choisissez des nombres plus simples : au plus 10 000, et des fractions de dénominateur au plus 1 000.', faux: faux }
    }
    var a = v.a, b = v.b, c = v.c, d = v.d, x0 = v.x0
    if (fSigne(c) === 0) {
      faux.c = true
      return { erreur: 'Avec c = 0, il n’y a plus d’exponentielle : e⁰ = 1 et f est une fonction affine. Choisissez c différent de 0.', faux: faux }
    }
    if (Math.abs(fNum(c)) > MAX_C) {
      faux.c = true
      return { erreur: 'Choisissez c entre −20 et 20 : au-delà, la courbe sort aussitôt de tout graphique lisible.', faux: faux }
    }
    if (fSigne(a) === 0 && fSigne(b) === 0) {
      faux.a = faux.b = true
      return { erreur: 'Avec a = 0 et b = 0, f(x) = d est constante : il n’y a rien à étudier. Choisissez a ou b différent de 0.', faux: faux }
    }
    var p = fMul(a, c), q = fAdd(a, fMul(b, c))                     // f′(x) = (px + q)e^(cx)
    var r = fMul(p, c), s = fMul(c, fAdd(fMul(DEUX, a), fMul(b, c)))   // f″(x) = (rx + s)e^(cx)
    var res = { a: a, b: b, c: c, d: d, x0: x0, p: p, q: q, r: r, s: s, faux: faux }
    var sa1 = fSigne(a), sc1 = fSigne(c)
    res.f = function (x) { return (fNum(a) * x + fNum(b)) * Math.exp(fNum(c) * x) + fNum(d) }
    res.formule = F + '(' + X + ') = ' + produitExp(a, b, c) + (fSigne(d) === 0 ? '' : signe(d))
    res.derivee = F + '′(' + X + ') = ' + produitExp(p, q, c)

    var etapes = []
    // Dérivée
    if (sa1 !== 0) {
      etapes.push('<strong>Dérivée</strong> : ' + F + '(' + X + ') = <i>u</i>(' + X + ')<i>v</i>(' + X + ')' + (fSigne(d) === 0 ? '' : signe(d)) + ' avec <i>u</i>(' + X + ') = ' + lineaire(a, b) +
        ' et <i>v</i>(' + X + ') = ' + puissE(expoX(c)) + ', donc <i>u</i>′(' + X + ') = ' + nb(a) + ' et <i>v</i>′(' + X + ') = ' + produitExp(ZERO, c, c) + '. ' +
        F + '′ = <i>u</i>′<i>v</i> + <i>uv</i>′ donne ' + F + '′(' + X + ') = ' + produitExp(ZERO, a, c) + ' + ' + par(c) + ' × (' + lineaire(a, b) + ')' + puissE(expoX(c)) +
        ' = ' + produitExp(p, q, c) + '.')
    } else {
      etapes.push('<strong>Dérivée</strong> : ' + F + '(' + X + ') = ' + produitExp(ZERO, b, c) + (fSigne(d) === 0 ? '' : signe(d)) +
        ' et (e<sup><i>u</i></sup>)′ = <i>u</i>′e<sup><i>u</i></sup>, donc ' + F + '′(' + X + ') = ' + par(b) + ' × ' + par(c) + puissE(expoX(c)) + ' = ' + produitExp(p, q, c) + '.')
    }
    // Signe et extremum
    var ext = null
    if (sa1 !== 0) {
      var xs = fDiv(fOpp(q), p)
      var valExt = valeurExp(fDiv(fOpp(a), c), fDiv(fOpp(q), a), d)   // f(x*) = −(a/c)e^(−q/a) + d
      ext = { x: xs, type: fSigne(p) > 0 ? 'minimum' : 'maximum', val: valExt }
      etapes.push('<strong>Signe de ' + F + '′</strong> : ' + puissE(expoX(c)) + ' > 0 pour tout ' + X + ', donc ' + F + '′(' + X + ') a le signe de ' + lineaire(p, q) +
        ', qui s’annule en ' + X + ' = ' + nb(xs) + ' : ' + F + ' est ' + (fSigne(p) > 0 ? 'décroissante puis croissante' : 'croissante puis décroissante') + '.')
      etapes.push('<strong>' + (ext.type === 'minimum' ? 'Minimum' : 'Maximum') + '</strong> : ' + F + '(' + nb(xs) + ') = ' + avecApprox(valExt) + '.')
    } else {
      var croit = fSigne(fMul(b, c)) > 0
      etapes.push('<strong>Signe de ' + F + '′</strong> : ' + puissE(expoX(c)) + ' > 0, donc ' + F + '′(' + X + ') a le signe de ' + nb(q) + ' : ' + F + ' est strictement ' +
        (croit ? 'croissante' : 'décroissante') + ' sur ℝ, sans extremum.')
    }
    res.extremum = ext

    // Limites
    function limite(cote) {    // cote = +1 (+∞) ou −1 (−∞)
      var croissante = sc1 * cote > 0     // e^(cx) → +∞ de ce côté
      var inf = cote > 0 ? '+∞' : MOINS + '∞'
      if (!croissante) {
        return {
          type: 'd',
          texte: 'en ' + inf + ', ' + puissE(expoX(c)) + ' → 0' + (sa1 !== 0 ? ' et, par croissances comparées, ' + X + ' ' + puissE(expoX(c)) + ' → 0' : '') +
            ' : ' + F + '(' + X + ') → ' + nb(d) + ' (asymptote horizontale <i>y</i> = ' + nb(d) + ').'
        }
      }
      var sg = sa1 !== 0 ? sa1 * cote : fSigne(b)
      return {
        type: sg > 0 ? 'plus' : 'moins',
        texte: 'en ' + inf + ', ' + puissE(expoX(c)) + ' → +∞' + (sa1 !== 0 ? ' et ' + lineaire(a, b) + ' → ' + (sa1 * cote > 0 ? '+∞' : MOINS + '∞') : '') +
          ' : ' + F + '(' + X + ') → ' + (sg > 0 ? '+∞' : MOINS + '∞') + '.'
      }
    }
    res.limMoins = limite(-1)
    res.limPlus = limite(1)
    etapes.push('<strong>Limites</strong> : ' + res.limMoins.texte + ' Et ' + res.limPlus.texte)

    // Convexité
    var inf2 = null
    if (sa1 !== 0) {
      var xi = fDiv(fOpp(s), r)
      // f(xi) = (a·xi + b)e^(c·xi) + d, avec a·xi + b = −2a/c
      var valI = valeurExp(fDiv(fMul(fOpp(DEUX), a), c), fMul(c, xi), d)
      inf2 = { x: xi, val: valI, ordre: sa1 > 0 ? 'concave puis convexe' : 'convexe puis concave' }
      etapes.push('<strong>Convexité</strong> : ' + F + '″(' + X + ') = ' + produitExp(r, s, c) + ' a le signe de ' + lineaire(r, s) + ', qui s’annule en changeant de signe en ' +
        X + ' = ' + nb(xi) + ' : ' + F + ' est ' + inf2.ordre + '. Point d’inflexion : (' + nb(xi) + ' ; ' + avecApprox(valI) + ').')
    } else {
      etapes.push('<strong>Convexité</strong> : ' + F + '″(' + X + ') = ' + produitExp(r, s, c) + ' a le signe de ' + nb(b) + ' : ' + F + ' est ' +
        (fSigne(b) > 0 ? 'convexe' : 'concave') + ' sur ℝ, sans point d’inflexion.')
    }
    res.inflexion = inf2

    // Tangente
    if (x0) {
      var K = fMul(c, x0)
      var vf = valeurExp(fAdd(fMul(a, x0), b), K, d)
      var vd = valeurExp(fAdd(fMul(p, x0), q), K, ZERO)
      var m = vd.v, pp = vf.v - vd.v * fNum(x0)
      var eqn
      if (fSigne(K) === 0) {
        var mE = fAdd(fMul(p, x0), q), pE = fSub(fAdd(fAdd(fMul(a, x0), b), d), fMul(mE, x0))
        eqn = '<i>y</i> = ' + lineaire(mE, pE)
      } else {
        eqn = '<i>y</i> ≈ ' + affineApprox(m, pp)
      }
      res.tangente = { x0: x0, m: m, p: pp, html: eqn, vf: vf, vd: vd }
      etapes.push('<strong>Tangente en ' + X + ' = ' + nb(x0) + '</strong> : ' + F + '(' + nb(x0) + ') = ' + avecApprox(vf) + ' et ' + F + '′(' + nb(x0) + ') = ' + avecApprox(vd) +
        ', donc <i>y</i> = ' + F + '′(' + nb(x0) + ')(' + X + (fSigne(x0) < 0 ? ' + ' + nb(fOpp(x0)) : ' ' + MOINS + ' ' + nb(x0)) + ') + ' + F + '(' + nb(x0) + ') : ' + eqn + '.')
    }
    res.etapes = etapes

    // Tableau de variations : [x], [signes de f′], [valeurs de f et sens]
    var limTxt = function (l) { return l.type === 'plus' ? '+∞' : l.type === 'moins' ? MOINS + '∞' : nb(d) }
    if (ext) {
      var descend = ext.type === 'minimum'
      res.tableau = {
        x: [MOINS + '∞', nb(ext.x), '+∞'],
        signes: [descend ? MOINS : '+', '0', descend ? '+' : MOINS],
        valeurs: [[limTxt(res.limMoins), descend ? 'haut' : 'bas'], [ext.val.html, descend ? 'bas' : 'haut'], [limTxt(res.limPlus), descend ? 'haut' : 'bas']],
        fleches: [descend ? 'descend' : 'monte', descend ? 'monte' : 'descend']
      }
    } else {
      var monte = fSigne(fMul(b, c)) > 0
      res.tableau = {
        x: [MOINS + '∞', '+∞'],
        signes: [monte ? '+' : MOINS],
        valeurs: [[limTxt(res.limMoins), monte ? 'bas' : 'haut'], [limTxt(res.limPlus), monte ? 'haut' : 'bas']],
        fleches: [monte ? 'monte' : 'descend']
      }
    }
    // Résumé numérique (contrôles et annonce)
    res.verif = {
      p: fracTexte(p), q: fracTexte(q), r: fracTexte(r), s: fracTexte(s),
      ext: ext ? { x: fNum(ext.x), y: ext.val.v, type: ext.type } : null,
      inf: inf2 ? { x: fNum(inf2.x), y: inf2.val.v, ordre: inf2.ordre } : null,
      limMoins: res.limMoins.type, limPlus: res.limPlus.type,
      tangente: res.tangente ? { m: res.tangente.m, p: res.tangente.p } : null
    }
    return res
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
  // Fenêtre : les points remarquables, plus ce qu'il faut du côté où la courbe
  // rejoint son asymptote (4/|c|) et un peu du côté où elle s'envole (1,5/|c|).
  function fenetre(r) {
    var c = fNum(r.c), L = 1 / Math.abs(c), f = r.f
    var px = [0]
    if (r.extremum) px.push(fNum(r.extremum.x))
    if (r.inflexion) px.push(fNum(r.inflexion.x))
    if (r.tangente) px.push(fNum(r.tangente.x0))
    var lo = Math.min.apply(null, px), hi = Math.max.apply(null, px)
    var x0 = lo - (c > 0 ? 4 : 1.5) * L, x1 = hi + (c > 0 ? 1.5 : 4) * L
    var cles = [fNum(r.d), f(0)]
    if (r.extremum) cles.push(r.extremum.val.v)
    if (r.inflexion) cles.push(r.inflexion.val.v)
    if (r.tangente) cles.push(r.tangente.vf.v)
    cles = cles.filter(isFinite)
    var ylo = Math.min.apply(null, cles), yhi = Math.max.apply(null, cles)
    var span = yhi - ylo
    if (!(span > 1e-9)) span = Math.max(Math.abs(fNum(r.b)), Math.abs(fNum(r.a)), 1)
    var smin = Infinity, smax = -Infinity
    for (var i = 0; i <= 400; i++) {
      var y = f(x0 + (x1 - x0) * i / 400)
      if (isFinite(y)) { smin = Math.min(smin, y); smax = Math.max(smax, y) }
    }
    var y0 = Math.max(ylo - 0.7 * span, smin - 0.1 * span), y1 = Math.min(yhi + 0.7 * span, smax + 0.1 * span)
    y0 = Math.min(y0, ylo - 0.1 * span); y1 = Math.max(y1, yhi + 0.1 * span)
    // l'axe des abscisses, s'il est proche, entre dans la fenêtre
    if (y0 > 0 && y0 < 0.6 * (y1 - y0)) y0 = -0.05 * (y1 - y0)
    if (y1 < 0 && -y1 < 0.6 * (y1 - y0)) y1 = 0.05 * (y1 - y0)
    return { x0: x0, x1: x1, y0: y0, y1: y1 }
  }
  function graphique(r, W) {
    W = Math.max(280, Math.min(720, Math.round(W || 560)))
    var H = W < 420 ? 280 : 330, g = 50, d = 14, h = 14, bas = 30
    var fe = fenetre(r)
    var sx = pas(fe.x1 - fe.x0, W < 420 ? 5 : 7), sy = pas(fe.y1 - fe.y0, 6)
    var x0 = Math.floor(fe.x0 / sx) * sx, x1 = Math.ceil(fe.x1 / sx) * sx
    var y0 = Math.floor(fe.y0 / sy) * sy, y1 = Math.ceil(fe.y1 / sy) * sy
    var PX = function (v) { return g + (W - g - d) * (v - x0) / (x1 - x0) }
    var PY = function (v) { return h + (H - h - bas) * (y1 - v) / (y1 - y0) }
    var f1 = function (v) { return v.toFixed(1) }
    var o = ['<svg class="sr__svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + e(descriptionGraphique(r)) + '">']
    o.push('<defs><clipPath id="ee-cadre"><rect x="' + g + '" y="' + h + '" width="' + (W - g - d) + '" height="' + (H - h - bas) + '"/></clipPath></defs>')
    var v
    for (v = x0; v <= x1 + sx / 2; v += sx) {
      o.push('<line class="sr__grille" x1="' + f1(PX(v)) + '" x2="' + f1(PX(v)) + '" y1="' + h + '" y2="' + (H - bas) + '"/>')
      o.push('<text class="sr__gx" x="' + f1(PX(v)) + '" y="' + (H - bas + 18) + '">' + court(Math.abs(v) < sx / 1e6 ? 0 : v) + '</text>')
    }
    for (v = y0; v <= y1 + sy / 2; v += sy) {
      o.push('<line class="sr__grille" x1="' + g + '" x2="' + (W - d) + '" y1="' + f1(PY(v)) + '" y2="' + f1(PY(v)) + '"/>')
      o.push('<text class="sr__gy" x="' + (g - 7) + '" y="' + f1(PY(v) + 4) + '">' + court(Math.abs(v) < sy / 1e6 ? 0 : v) + '</text>')
    }
    if (y0 <= 0 && 0 <= y1) o.push('<line class="sr__axe" x1="' + g + '" x2="' + (W - d) + '" y1="' + f1(PY(0)) + '" y2="' + f1(PY(0)) + '"/>')
    if (x0 <= 0 && 0 <= x1) o.push('<line class="sr__axe" x1="' + f1(PX(0)) + '" x2="' + f1(PX(0)) + '" y1="' + h + '" y2="' + (H - bas) + '"/>')
    var dd = fNum(r.d)
    o.push('<line class="ee__asym" x1="' + g + '" x2="' + (W - d) + '" y1="' + f1(PY(dd)) + '" y2="' + f1(PY(dd)) + '"/>')
    // tangente, coupée au cadre
    if (r.tangente) {
      var m = r.tangente.m, pp = r.tangente.p
      o.push('<line class="ee__tangente" clip-path="url(#ee-cadre)" x1="' + f1(PX(x0)) + '" y1="' + f1(PY(m * x0 + pp)) + '" x2="' + f1(PX(x1)) + '" y2="' + f1(PY(m * x1 + pp)) + '"/>')
    }
    // courbe : les ordonnées sont bornées pour garder des coordonnées raisonnables, le cadre fait le reste
    var marge = (y1 - y0) * 2, chemin = []
    for (var i = 0; i <= 320; i++) {
      var xv = x0 + (x1 - x0) * i / 320, yv = r.f(xv)
      if (!isFinite(yv)) yv = yv > 0 ? y1 + marge : y0 - marge
      yv = Math.max(y0 - marge, Math.min(y1 + marge, yv))
      chemin.push((i ? 'L' : 'M') + f1(PX(xv)) + ' ' + f1(PY(yv)))
    }
    o.push('<path class="ee__courbe" clip-path="url(#ee-cadre)" d="' + chemin.join('') + '"/>')
    function point(x, y, cls) {
      if (x < x0 || x > x1 || y < y0 || y > y1) return
      o.push('<circle class="ee__pt ' + cls + '" cx="' + f1(PX(x)) + '" cy="' + f1(PY(y)) + '" r="5"/>')
    }
    if (r.inflexion) point(fNum(r.inflexion.x), r.inflexion.val.v, 'ee__pt--inf')
    if (r.extremum) point(fNum(r.extremum.x), r.extremum.val.v, 'ee__pt--ext')
    if (r.tangente) point(fNum(r.tangente.x0), r.tangente.vf.v, 'ee__pt--tan')
    o.push('</svg>')
    return o.join('')
  }
  function descriptionGraphique(r) {
    var t = 'Courbe de ' + texteBrut(r.formule) + ', avec son asymptote horizontale y = ' + fracTexte(r.d)
    if (r.extremum) t += ', son ' + r.extremum.type + ' en x = ' + fracTexte(r.extremum.x)
    if (r.inflexion) t += ', son point d’inflexion en x = ' + fracTexte(r.inflexion.x)
    if (r.tangente) t += ' et sa tangente en x = ' + fracTexte(r.tangente.x0)
    return t + '.'
  }

  // ---------- Rendu ----------
  // Tableau de variations en grille (pas un <table> : les tableaux du texte de la
  // page ont leur propre style). Colonnes : en-tête, puis valeur, intervalle, valeur…
  function tableauHtml(t) {
    var n = t.x.length
    var c = function (cls, h) { return '<div class="ee__tv-c' + (cls ? ' ' + cls : '') + '">' + h + '</div>' }
    var lx = [c('ee__tv-tete', X)], ls = [c('ee__tv-tete ee__tv-l', F + '′(' + X + ')')], lf = [c('ee__tv-tete ee__tv-l ee__tv-f', F)]
    var phrases = []
    for (var k = 0; k < n; k++) {
      lx.push(c('', t.x[k]))
      ls.push(c('ee__tv-l', k > 0 && k < n - 1 ? '0' : ''))
      lf.push(c('ee__tv-l ee__tv-f ee__tv-' + t.valeurs[k][1], t.valeurs[k][0]))
      if (k < n - 1) {
        var monte = t.fleches[k] === 'monte'
        lx.push(c('', ''))
        ls.push(c('ee__tv-l ee__tv-signe', n === 2 ? t.signes[0] : t.signes[k === 0 ? 0 : 2]))
        lf.push(c('ee__tv-l ee__tv-f ee__tv-fl', monte ? '↗' : '↘'))
        phrases.push((monte ? 'croissante' : 'décroissante') + ' de ' + texteBrut(t.valeurs[k][0]) + ' à ' + texteBrut(t.valeurs[k + 1][0]) +
          ' entre ' + texteBrut(t.x[k]) + ' et ' + texteBrut(t.x[k + 1]))
      }
    }
    return '<div class="ee__tv-zone"><div class="ee__tv" role="img" aria-label="' + e('Tableau de variations : f est ' + phrases.join(', puis ') + '.') +
      '" style="--ee-cols:' + (2 * n - 1) + '">' + lx.join('') + ls.join('') + lf.join('') + '</div></div>'
  }
  function resultatHtml(r, largeur) {
    if (r.erreur) return '<p class="sr__erreur">' + e(r.erreur) + '</p>'
    var o = []
    o.push('<p class="sr__formule">' + r.formule + '</p>')
    o.push('<p class="sr__nature">' + r.derivee + '</p>')
    o.push('<ul class="sr__etapes">' + r.etapes.map(function (x) { return '<li>' + x + '</li>' }).join('') + '</ul>')
    o.push('<p class="ee__tv-titre">Tableau de variations</p>')
    o.push(tableauHtml(r.tableau))
    o.push('<figure class="sr__graph">' + graphique(r, largeur) + '<figcaption>La courbe de <i>f</i> en bleu, son asymptote horizontale <i>y</i> = ' + nb(r.d) + ' en pointillés rouges' +
      (r.extremum ? ', son ' + r.extremum.type + ' en vert' : '') + (r.inflexion ? ', son point d’inflexion en orange' : '') +
      (r.tangente ? ' et sa tangente en ' + X + ' = ' + nb(r.tangente.x0) + ' en gris bleuté' : '') + '.</figcaption></figure>')
    return o.join('')
  }
  function resultatTxt(r) {
    if (r.erreur) return r.erreur
    var t = texteBrut(r.formule) + ' ; ' + texteBrut(r.derivee) + '.'
    if (r.extremum) t += ' ' + (r.extremum.type === 'minimum' ? 'Minimum' : 'Maximum') + ' en x = ' + fracTexte(r.extremum.x) + ' : ' + texteBrut(avecApprox(r.extremum.val)) + '.'
    if (r.inflexion) t += ' Point d’inflexion en x = ' + fracTexte(r.inflexion.x) + '.'
    if (r.tangente) t += ' Tangente : ' + texteBrut(r.tangente.html) + '.'
    return t
  }

  var api = { EXEMPLES: EXEMPLES, construire: construire, resultatHtml: resultatHtml, resultatTxt: resultatTxt, lire: lire, fracTexte: fracTexte, graphique: graphique }
  if (typeof window !== 'undefined') window.OTExpo = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="etude-exponentielle"]')
  if (!s) return
  var CHAMPS = ['a', 'b', 'c', 'd', 'x0']
  var champs = {}
  CHAMPS.forEach(function (k) { champs[k] = s.querySelector('[data-ee-champ="' + k + '"]') })
  var zone = s.querySelector('[data-ee-resultat]'), annonce = s.querySelector('[data-ee-annonce]')
  var minuterie = null, larg = 0
  function maj() {
    var r = construire(champs.a.value, champs.b.value, champs.c.value, champs.d.value, champs.x0.value)
    CHAMPS.forEach(function (k) { champs[k].classList.toggle('is-faux', !!(r.faux && r.faux[k])) })
    larg = zone.clientWidth
    zone.innerHTML = resultatHtml(r, larg)
    s.classList.toggle('is-vide', !!r.erreur)
    clearTimeout(minuterie)
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(r) }, 600)
  }
  s.addEventListener('click', function (ev) {
    var bouton = ev.target.closest('[data-ee-exemple]')
    if (!bouton) return
    var x = EXEMPLES[Number(bouton.getAttribute('data-ee-exemple'))]
    CHAMPS.forEach(function (k, i) { champs[k].value = x[i + 1] })
    ;[].forEach.call(s.querySelectorAll('[data-ee-exemple]'), function (y) { y.setAttribute('aria-pressed', y === bouton ? 'true' : 'false') })
    maj()
  })
  CHAMPS.forEach(function (k) {
    champs[k].addEventListener('input', function () {
      ;[].forEach.call(s.querySelectorAll('[data-ee-exemple]'), function (y) { y.setAttribute('aria-pressed', 'false') })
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
