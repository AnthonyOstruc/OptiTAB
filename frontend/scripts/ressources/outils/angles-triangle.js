/* Outil « Calculer les angles d'un triangle » (5e).
 * Trois cas : deux angles connus ; triangle isocèle (angle au sommet ou angle
 * à la base) ; triangle rectangle (un angle aigu). L'outil donne l'angle qui
 * manque avec le calcul rédigé, la nature du triangle et un dessin dont les
 * angles sont exacts (seules les longueurs sont libres).
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend l'outil interactif ;
 *  - au build, scripts/ressources/angles-triangle.mjs l'exécute (sans document)
 *    pour écrire le premier exemple et son résultat dans le HTML.
 * window.OTAngles expose le calcul ; contenu/exercices-corriges/angles-5e/
 * verifier.py le contrôle sur des milliers de triangles. */
(function () {
  'use strict'
  var MOINS = '−'

  // Cas proposés : [mode, libellé de l'onglet].
  var MODES = [
    ['deux', 'Deux angles connus'],
    ['isocele', 'Triangle isocèle'],
    ['rectangle', 'Triangle rectangle']
  ]
  // Valeurs de départ de chaque cas.
  var DEPART = { deux: { a: '52', b: '71' }, isocele: { quoi: 'sommet', a: '30' }, rectangle: { a: '23' } }

  function lire(s) {
    s = String(s == null ? '' : s).replace(/[\s  °]/g, '').replace(',', '.')
    if (s === '') return null
    if (!/^(\d+(\.\d*)?|\.\d+)$/.test(s)) return NaN
    return parseFloat(s)
  }
  function arr(x) { return Math.round(x * 1000) / 1000 }
  function nb(x) {
    var r = arr(x)
    if (r === 0) r = 0
    var t = String(Math.abs(r)).replace('.', ',')
    return (r < 0 ? MOINS : '') + t
  }
  function deg(x) { return nb(x) + '°' }
  function egaux(x, y) { return Math.abs(x - y) < 1e-9 }

  var SAISIE = 'Écrivez une mesure en degrés, par exemple 47 ou 47,5.'

  // valeurs : { a, b, quoi } (chaînes saisies). Résultat :
  // { angles: [A, B, C], donnes: [bool ×3], etapes: [...], nature } ou { erreur } ou { vide }.
  function calculer(mode, v) {
    var a = lire(v.a), b = lire(v.b)
    if (mode === 'deux') {
      if (a === null || b === null) return { vide: 'Tapez la mesure de deux angles du triangle.' }
      if (isNaN(a) || isNaN(b)) return { erreur: SAISIE }
      if (a <= 0 || b <= 0) return { erreur: 'Un angle d’un triangle mesure plus de 0°.' }
      if (a + b >= 180 - 1e-9) {
        return { erreur: 'Les deux angles mesurent déjà ' + deg(a + b) + ' à eux deux. Comme la somme des trois angles d’un triangle vaut 180°, il ne reste rien pour le troisième : ce triangle n’existe pas.' }
      }
      var c = 180 - a - b
      return complet([a, b, c], [true, true, false], [
        'Dans un triangle, la somme des trois angles vaut 180°.',
        'Angle C = 180° ' + MOINS + ' (angle A + angle B)',
        'Angle C = 180° ' + MOINS + ' (' + deg(a) + ' + ' + deg(b) + ') = 180° ' + MOINS + ' ' + deg(a + b) + ' = ' + deg(c)
      ])
    }
    if (mode === 'isocele') {
      if (a === null) return { vide: 'Tapez la mesure de l’angle connu.' }
      if (isNaN(a)) return { erreur: SAISIE }
      if (a <= 0) return { erreur: 'Un angle d’un triangle mesure plus de 0°.' }
      if (v.quoi === 'base') {
        if (a >= 90 - 1e-9) {
          return { erreur: 'Les deux angles à la base mesureraient ' + deg(2 * a) + ' à eux deux : il ne resterait rien pour l’angle au sommet. Dans un triangle isocèle, un angle à la base est toujours aigu, inférieur à 90°.' }
        }
        var s = 180 - 2 * a
        return complet([s, a, a], [false, true, false], [
          'Le triangle est isocèle en A : ses deux angles à la base, en B et en C, sont égaux.',
          'Angle C = angle B = ' + deg(a),
          'Angle A = 180° ' + MOINS + ' 2 × ' + deg(a) + ' = 180° ' + MOINS + ' ' + deg(2 * a) + ' = ' + deg(s)
        ])
      }
      if (a >= 180 - 1e-9) return { erreur: 'L’angle au sommet doit mesurer moins de 180°, sinon il ne reste rien pour les deux angles à la base.' }
      var base = (180 - a) / 2
      return complet([a, base, base], [true, false, false], [
        'Le triangle est isocèle en A : ses deux angles à la base, en B et en C, sont égaux.',
        'Angle B + angle C = 180° ' + MOINS + ' ' + deg(a) + ' = ' + deg(180 - a),
        'Angle B = angle C = ' + deg(180 - a) + ' ÷ 2 = ' + deg(base)
      ])
    }
    // rectangle en A
    if (a === null) return { vide: 'Tapez la mesure d’un angle aigu du triangle.' }
    if (isNaN(a)) return { erreur: SAISIE }
    if (a <= 0 || a >= 90 - 1e-9) return { erreur: 'Dans un triangle rectangle, les deux autres angles sont aigus : tapez une mesure entre 0° et 90°.' }
    var autre = 90 - a
    return complet([90, a, autre], [true, true, false], [
      'Le triangle est rectangle en A : angle A = 90°.',
      'Angle B + angle C = 180° ' + MOINS + ' 90° = 90° : les deux angles aigus sont complémentaires.',
      'Angle C = 90° ' + MOINS + ' ' + deg(a) + ' = ' + deg(autre)
    ])
  }

  function complet(angles, donnes, etapes) {
    return { angles: angles, donnes: donnes, etapes: etapes, nature: nature(angles) }
  }

  function nature(t) {
    var A = arr(t[0]), B = arr(t[1]), C = arr(t[2])
    var max = Math.max(A, B, C)
    var forme = max === 90 ? 'Il a un angle droit : c’est un triangle rectangle.'
      : max > 90 ? 'Il a un angle obtus, de ' + deg(max) + '.'
      : 'Ses trois angles sont aigus.'
    var egal
    if (A === B && B === C) egal = 'Ses trois angles sont égaux à 60° : c’est un triangle équilatéral.'
    else if (B === C) egal = 'Les angles en B et en C sont égaux : il est isocèle en A.'
    else if (A === C) egal = 'Les angles en A et en C sont égaux : il est isocèle en B.'
    else if (A === B) egal = 'Les angles en A et en B sont égaux : il est isocèle en C.'
    else egal = ''
    return [forme, egal].filter(Boolean).join(' ')
  }

  // ---------- Dessin (SVG) : base AB horizontale, C au-dessus ----------
  var W = 340, H = 230, MARGE = 36
  function dessin(r) {
    var t = r.angles.map(function (x) { return x * Math.PI / 180 })
    var b = Math.sin(t[1]) / Math.sin(t[2])               // AC, avec AB = 1
    var P = [[0, 0], [1, 0], [b * Math.cos(t[0]), b * Math.sin(t[0])]]
    var xs = P.map(function (p) { return p[0] }), ys = P.map(function (p) { return p[1] })
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys)
    var s = Math.min((W - 2 * MARGE) / (x1 - x0), (H - 2 * MARGE) / Math.max(y1 - y0, 1e-6))
    var dx = (W - (x1 - x0) * s) / 2 - x0 * s, dy = (H + (y1 - y0) * s) / 2 + y0 * s
    var Q = P.map(function (p) { return [p[0] * s + dx, dy - p[1] * s] })   // repère SVG (y vers le bas)
    var f = function (x) { return (Math.round(x * 10) / 10).toString() }
    var o = []
    o.push('<svg class="at__svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Triangle ABC dessiné avec ses angles : angle A ' + deg(r.angles[0]) + ', angle B ' + deg(r.angles[1]) + ', angle C ' + deg(r.angles[2]) + '">')
    o.push('<polygon class="at__tri" points="' + Q.map(function (q) { return f(q[0]) + ',' + f(q[1]) }).join(' ') + '"/>')
    var noms = ['A', 'B', 'C']
    for (var i = 0; i < 3; i++) {
      var p = Q[i], u = Q[(i + 1) % 3], w = Q[(i + 2) % 3]
      var d1 = unitaire(u, p), d2 = unitaire(w, p)
      var cote = Math.min(dist(p, u), dist(p, w))
      var bis = unitaire([d1[0] + d2[0] + p[0], d1[1] + d2[1] + p[1]], p)
      var cls = r.donnes[i] ? 'at__arc' : 'at__arc is-calcule'
      var rayon = Math.max(12, Math.min(30, 0.32 * cote))
      if (egaux(arr(r.angles[i]), 90)) {
        var k = Math.min(14, 0.25 * cote)
        var c1 = [p[0] + d1[0] * k, p[1] + d1[1] * k], c2 = [p[0] + d2[0] * k, p[1] + d2[1] * k], c3 = [c1[0] + d2[0] * k, c1[1] + d2[1] * k]
        o.push('<path class="' + cls + '" d="M' + f(c1[0]) + ' ' + f(c1[1]) + 'L' + f(c3[0]) + ' ' + f(c3[1]) + 'L' + f(c2[0]) + ' ' + f(c2[1]) + '"/>')
        rayon = k * 1.2
      } else {
        var a1 = [p[0] + d1[0] * rayon, p[1] + d1[1] * rayon], a2 = [p[0] + d2[0] * rayon, p[1] + d2[1] * rayon]
        var sens = (d1[0] * d2[1] - d1[1] * d2[0]) > 0 ? 1 : 0
        o.push('<path class="' + cls + '" d="M' + f(a1[0]) + ' ' + f(a1[1]) + 'A' + f(rayon) + ' ' + f(rayon) + ' 0 0 ' + sens + ' ' + f(a2[0]) + ' ' + f(a2[1]) + '"/>')
      }
      // mesure le long de la bissectrice, à l'intérieur (plus loin pour un angle aigu très fermé)
      var loin = rayon + (r.angles[i] < 35 ? 26 : 17)
      o.push('<text class="' + (r.donnes[i] ? 'at__mesure' : 'at__mesure is-calcule') + '" x="' + f(p[0] + bis[0] * loin) + '" y="' + f(p[1] + bis[1] * loin + 4.5) + '" text-anchor="middle">' + deg(r.angles[i]) + '</text>')
      // nom du sommet, à l'extérieur
      o.push('<text class="at__sommet" x="' + f(p[0] - bis[0] * 16) + '" y="' + f(p[1] - bis[1] * 16 + 5) + '" text-anchor="middle">' + noms[i] + '</text>')
    }
    o.push('</svg>')
    return o.join('')
  }
  function dist(p, q) { return Math.sqrt((p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1])) }
  function unitaire(q, p) {
    var d = dist(p, q) || 1
    return [(q[0] - p[0]) / d, (q[1] - p[1]) / d]
  }

  function e(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;') }

  function resultatHtml(r) {
    if (r.vide) return '<p class="at__vide">' + e(r.vide) + '</p>'
    if (r.erreur) return '<p class="at__erreur">' + e(r.erreur) + '</p>'
    var noms = ['Angle A', 'Angle B', 'Angle C']
    return '<div class="at__grille">' +
      '<figure class="at__dessin">' + dessin(r) + '<figcaption>Les angles sont dessinés exactement ; les longueurs des côtés sont libres. En vert, l’angle calculé.</figcaption></figure>' +
      '<div class="at__texte">' +
      '<dl class="at__angles">' + r.angles.map(function (x, i) {
        return '<div' + (r.donnes[i] ? '' : ' class="is-calcule"') + '><dt>' + noms[i] + '</dt><dd>' + deg(x) + '</dd></div>'
      }).join('') + '</dl>' +
      '<ol class="at__etapes">' + r.etapes.map(function (x) { return '<li>' + e(x) + '</li>' }).join('') + '</ol>' +
      '<p class="at__nature">' + e(r.nature) + '</p>' +
      '<p class="at__controle">Contrôle : ' + r.angles.map(deg).join(' + ') + ' = 180°.</p>' +
      '</div></div>'
  }
  function resultatTxt(r) {
    if (r.vide) return r.vide
    if (r.erreur) return r.erreur
    return 'Angle A : ' + deg(r.angles[0]) + '. Angle B : ' + deg(r.angles[1]) + '. Angle C : ' + deg(r.angles[2]) + '. ' + r.nature
  }

  var api = { MODES: MODES, DEPART: DEPART, calculer: calculer, nature: nature, dessin: dessin, resultatHtml: resultatHtml, resultatTxt: resultatTxt, lire: lire }
  if (typeof window !== 'undefined') window.OTAngles = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="angles-triangle"]')
  if (!s) return
  var zone = s.querySelector('[data-at-resultat]'), annonce = s.querySelector('[data-at-annonce]')
  var onglets = [].slice.call(s.querySelectorAll('[data-at-mode]'))
  var panneaux = [].slice.call(s.querySelectorAll('[data-at-panneau]'))
  var mode = 'deux', minuterie = null

  function valeurs() {
    var p = s.querySelector('[data-at-panneau="' + mode + '"]')
    var v = {}
    ;[].forEach.call(p.querySelectorAll('[data-at-k]'), function (c) { v[c.getAttribute('data-at-k')] = c.value })
    return v
  }
  function maj(silence) {
    var v = valeurs()
    var r = calculer(mode, v)
    zone.innerHTML = resultatHtml(r)
    ;[].forEach.call(s.querySelectorAll('[data-at-panneau="' + mode + '"] input'), function (c) {
      var x = lire(c.value)
      c.classList.toggle('is-faux', x !== null && isNaN(x))
    })
    clearTimeout(minuterie)
    if (silence) return
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(r) }, 600)
  }
  function choisir(m, focus) {
    mode = m
    onglets.forEach(function (t) {
      var actif = t.getAttribute('data-at-mode') === m
      t.setAttribute('aria-selected', actif ? 'true' : 'false')
      t.tabIndex = actif ? 0 : -1
      if (actif && focus) t.focus()
    })
    panneaux.forEach(function (p) { p.hidden = p.getAttribute('data-at-panneau') !== m })
    maj()
  }
  onglets.forEach(function (t, i) {
    t.addEventListener('click', function () { choisir(t.getAttribute('data-at-mode')) })
    t.addEventListener('keydown', function (ev) {
      var d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0
      if (!d) return
      ev.preventDefault()
      choisir(onglets[(i + d + onglets.length) % onglets.length].getAttribute('data-at-mode'), true)
    })
  })
  s.addEventListener('input', function () { maj() })
  s.addEventListener('change', function () { maj() })
  maj(true)
})()
