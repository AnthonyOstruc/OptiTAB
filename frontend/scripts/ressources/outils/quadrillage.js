/* Outil « Aire et périmètre sur quadrillage » (6e, primaire).
 * L'élève colorie des carreaux : l'aire (nombre de carreaux) et le périmètre
 * (nombre de côtés de carreau sur le bord) s'affichent aussitôt, avec le plus
 * petit et le plus grand périmètre possibles pour la même aire.
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend le quadrillage interactif ;
 *  - au build, scripts/ressources/quadrillage.mjs l'exécute (sans document)
 *    pour écrire la première figure et son résultat dans le HTML.
 * window.OTQuadrillage expose le calcul ; contenu/exercices-corriges/
 * perimetres-aires-6e/verifier.py le contrôle sur des milliers de figures. */
(function () {
  'use strict'
  var COLS = 10, LIGNES = 8

  function rect(x0, y0, l, h) {
    var c = []
    for (var y = y0; y < y0 + h; y++) for (var x = x0; x < x0 + l; x++) c.push(x + ',' + y)
    return c
  }
  // Figures proposées : [libellé, cases « colonne,ligne » (ligne 0 en haut)].
  var EXEMPLES = [
    ['Rectangle 4 × 3', rect(3, 2, 4, 3)],
    ['Rectangle 6 × 2', rect(2, 3, 6, 2)],
    ['Escalier', rect(2, 5, 5, 1).concat(rect(2, 4, 4, 1), rect(2, 3, 3, 1))],
    ['Peigne', rect(2, 5, 5, 1).concat(rect(2, 3, 1, 2), rect(4, 3, 1, 2), rect(6, 2, 1, 3))],
    ['Carré 3 × 3', rect(3, 2, 3, 3)],
    ['Tout effacer', []]
  ]

  function ensemble(cases) {
    var s = {}
    cases.forEach(function (k) { s[k] = true })
    return s
  }
  function voisins(x, y) { return [[x, y - 1], [x + 1, y], [x, y + 1], [x - 1, y]] }

  // Aire, périmètre, morceaux, trous et bords de chaque case pleine.
  function calculer(cases) {
    var plein = ensemble(cases)
    var liste = Object.keys(plein)
    var aire = liste.length, perimetre = 0, bords = {}
    liste.forEach(function (k) {
      var p = k.split(',').map(Number)
      var b = voisins(p[0], p[1]).map(function (v) { return !plein[v[0] + ',' + v[1]] })
      b.forEach(function (libre) { if (libre) perimetre++ })
      bords[k] = b                                   // haut, droite, bas, gauche
    })
    // morceaux (cases reliées par un côté)
    var vu = {}, morceaux = 0
    liste.forEach(function (k) {
      if (vu[k]) return
      morceaux++
      var pile = [k]
      vu[k] = true
      while (pile.length) {
        var p = pile.pop().split(',').map(Number)
        voisins(p[0], p[1]).forEach(function (v) {
          var c = v[0] + ',' + v[1]
          if (plein[c] && !vu[c]) { vu[c] = true; pile.push(c) }
        })
      }
    })
    // trous : cases vides que l'on ne peut pas rejoindre depuis l'extérieur
    var dehors = {}, file = ['-1,-1']
    dehors['-1,-1'] = true
    while (file.length) {
      var q = file.pop().split(',').map(Number)
      voisins(q[0], q[1]).forEach(function (v) {
        if (v[0] < -1 || v[1] < -1 || v[0] > COLS || v[1] > LIGNES) return
        var c = v[0] + ',' + v[1]
        if (!plein[c] && !dehors[c]) { dehors[c] = true; file.push(c) }
      })
    }
    var trous = 0
    for (var y = 0; y < LIGNES; y++) for (var x = 0; x < COLS; x++) {
      var c = x + ',' + y
      if (!plein[c] && !dehors[c]) trous++
    }
    var r = { aire: aire, perimetre: perimetre, morceaux: morceaux, trous: trous, bords: bords }
    if (aire) {
      r.min = 2 * Math.ceil(2 * Math.sqrt(aire) - 1e-9)   // figure la plus « ramassée »
      r.max = 2 * aire + 2                               // figure en ligne ou en peigne
    }
    return r
  }

  function pluriel(n, mot) { return n + ' ' + mot + (n > 1 ? 's' : '') }

  function resultatHtml(r) {
    if (!r.aire) return '<p class="qd__vide">Cliquez sur des carreaux pour dessiner une figure.</p>'
    var o = []
    o.push('<dl class="qd__faits"><div><dt>Aire</dt><dd><strong>' + pluriel(r.aire, 'carreau').replace('carreaus', 'carreaux') + '</strong><small>soit ' + r.aire + ' cm² si un carreau mesure 1 cm de côté</small></dd></div>' +
      '<div><dt>Périmètre</dt><dd><strong>' + pluriel(r.perimetre, 'côté') + ' de carreau</strong><small>soit ' + r.perimetre + ' cm si un carreau mesure 1 cm de côté</small></dd></div></dl>')
    if (r.morceaux > 1) o.push('<p class="qd__note">La figure est en ' + r.morceaux + ' morceaux : son périmètre est la somme des contours de chaque morceau.</p>')
    else if (r.trous) o.push('<p class="qd__note">La figure a un trou : le bord du trou compte aussi dans le périmètre.</p>')
    else if (r.min === r.max) {
      o.push('<p class="qd__note">' + (r.aire === 1 ? 'Un seul carreau : son périmètre vaut toujours 4 côtés.'
        : 'Avec ' + r.aire + ' carreaux d’un seul morceau, le périmètre vaut toujours ' + r.min + ' : ajoutez des carreaux pour voir l’aire et le périmètre se séparer.') + '</p>')
    } else {
      var place = r.perimetre === r.min ? ' C’est le plus petit possible : la figure est la plus « ramassée ».'
        : r.perimetre === r.max ? ' C’est le plus grand possible : la figure est toute en longueur ou en branches, comme une ligne ou un peigne.' : ''
      o.push('<p class="qd__note">Avec ' + r.aire + ' carreaux, le périmètre d’une figure d’un seul morceau, sans trou, va de ' + r.min + ' à ' + r.max + '.' + place + '</p>')
    }
    return o.join('')
  }
  function resultatTxt(r) {
    if (!r.aire) return 'Quadrillage vide.'
    return 'Aire : ' + r.aire + ' carreaux. Périmètre : ' + r.perimetre + ' côtés de carreau.'
  }
  // Classes d'une case : pleine, et bords du contour (haut, droite, bas, gauche).
  function classes(r, k) {
    var b = r.bords[k]
    if (!b) return 'qd__c'
    return 'qd__c is-plein' + (b[0] ? ' qd-h' : '') + (b[1] ? ' qd-d' : '') + (b[2] ? ' qd-b' : '') + (b[3] ? ' qd-g' : '')
  }

  var api = { COLS: COLS, LIGNES: LIGNES, EXEMPLES: EXEMPLES, calculer: calculer, resultatHtml: resultatHtml, resultatTxt: resultatTxt, classes: classes }
  if (typeof window !== 'undefined') window.OTQuadrillage = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="quadrillage"]')
  if (!s) return
  var grille = s.querySelector('[data-qd-grille]')
  var zone = s.querySelector('[data-qd-resultat]'), annonce = s.querySelector('[data-qd-annonce]')
  var cellules = [].slice.call(grille.querySelectorAll('[data-qd-case]'))
  var plein = {}
  cellules.forEach(function (c) { if (c.getAttribute('aria-pressed') === 'true') plein[c.getAttribute('data-qd-case')] = true })
  var minuterie = null
  function maj(silence) {
    var r = calculer(Object.keys(plein))
    cellules.forEach(function (c) {
      var k = c.getAttribute('data-qd-case')
      c.className = classes(r, k)
      c.setAttribute('aria-pressed', plein[k] ? 'true' : 'false')
    })
    zone.innerHTML = resultatHtml(r)
    clearTimeout(minuterie)
    if (silence) return
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(r) }, 500)
  }
  function choisir(b) {
    ;[].forEach.call(s.querySelectorAll('[data-qd-exemple]'), function (y) { y.setAttribute('aria-pressed', y === b ? 'true' : 'false') })
  }
  s.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-qd-exemple]')
    if (b) {
      plein = ensemble(EXEMPLES[Number(b.getAttribute('data-qd-exemple'))][1])
      choisir(b)
      maj()
      return
    }
    var c = ev.target.closest('[data-qd-case]')
    if (!c) return
    var k = c.getAttribute('data-qd-case')
    if (plein[k]) delete plein[k]
    else plein[k] = true
    choisir(null)
    maj()
  })
  // Clavier : flèches pour se déplacer dans le quadrillage (une seule case dans l'ordre de tabulation).
  var actif = cellules.filter(function (c) { return c.getAttribute('tabindex') === '0' })[0] || cellules[0]
  grille.addEventListener('keydown', function (ev) {
    var c = ev.target.closest('[data-qd-case]')
    if (!c) return
    var p = c.getAttribute('data-qd-case').split(',').map(Number)
    var d = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[ev.key]
    if (!d) return
    ev.preventDefault()
    var x = Math.min(COLS - 1, Math.max(0, p[0] + d[0])), y = Math.min(LIGNES - 1, Math.max(0, p[1] + d[1]))
    var cible = grille.querySelector('[data-qd-case="' + x + ',' + y + '"]')
    actif.setAttribute('tabindex', '-1')
    cible.setAttribute('tabindex', '0')
    actif = cible
    cible.focus()
  })
  maj(true)
})()
