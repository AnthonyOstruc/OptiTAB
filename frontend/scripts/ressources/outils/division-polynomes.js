/* Calculateur de division euclidienne de polynômes (réels ou complexes).
 * Calcul EXACT : chaque coefficient est un complexe dont les parties réelle et
 * imaginaire sont des fractions de BigInt (aucune erreur d'arrondi).
 * Saisie : 2X^4 + 3X^3 - X^2 + 4X - 5, (1+2i)X^2 - iX + 1/2, (X-1)(X+2), X²…
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend le calculateur interactif ;
 *  - au build, scripts/ressources/division-polynomes.mjs l'exécute (sans document)
 *    pour écrire le résultat de l'exemple dans le HTML lisible sans JavaScript.
 * window.OTDivPoly expose le calcul ; contenu/formulaires/division-euclidienne-polynomes/
 * verifier.py le compare à sympy sur des milliers de divisions. */
(function () {
  'use strict'
  var MOINS = '−'
  var MAX_DEGRE = 60
  var MAX_POSEE = 14                                  // division posée dessinée jusqu'à ce degré

  // Exemples proposés (le premier de chaque liste est affiché au chargement).
  var EXEMPLES = {
    reel: [
      ['Degré 4 par degré 2', '2X^4 + 3X^3 - X^2 + 4X - 5', 'X^2 + X - 2'],
      ['Par X − a', 'X^3 - 3X^2 + 4X - 2', 'X - 1'],
      ['Puissances manquantes', 'X^4 + 1', 'X^2 + 1'],
      ['Avec des fractions', 'X^3 + 1/2X - 3', '2X - 1']
    ],
    complexe: [
      ['Diviseur complexe', 'X^3 + 2iX^2 - X + 3', 'X^2 + iX + 1'],
      ['Par X − i', 'X^3 + (1-2i)X^2 + (3-i)X + 2i', 'X - i'],
      ['X⁵ par X² + 1', 'X^5', 'X^2 + 1'],
      ['Coefficient dominant complexe', 'X^3 - 2X + 1', '(1+i)X - 2']
    ]
  }

  // ---------- Fractions de BigInt [numérateur, dénominateur > 0] ----------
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

  // ---------- Complexes {r, i} à parties fractionnaires ----------
  function cx(r, i) { return { r: r, i: i || [0n, 1n] } }
  var ZERO = cx([0n, 1n]), UN = cx([1n, 1n]), I = cx([0n, 1n], [1n, 1n])
  function nul(c) { return c.r[0] === 0n && c.i[0] === 0n }
  function cAdd(a, b) { return cx(fAdd(a.r, b.r), fAdd(a.i, b.i)) }
  function cSub(a, b) { return cx(fSub(a.r, b.r), fSub(a.i, b.i)) }
  function cMul(a, b) { return cx(fSub(fMul(a.r, b.r), fMul(a.i, b.i)), fAdd(fMul(a.r, b.i), fMul(a.i, b.r))) }
  function cDiv(a, b) {
    var n = fAdd(fMul(b.r, b.r), fMul(b.i, b.i))
    var p = cMul(a, cx(b.r, fr(-b.i[0], b.i[1])))
    return cx(fDiv(p.r, n), fDiv(p.i, n))
  }

  // ---------- Polynômes : tableau de coefficients, indice = degré ----------
  function net(p) { while (p.length && nul(p[p.length - 1])) p.pop(); return p }
  function deg(p) { return p.length - 1 }               // −1 pour le polynôme nul
  function pAdd(a, b, signe) {
    var n = Math.max(a.length, b.length), s = []
    for (var k = 0; k < n; k++) {
      var x = a[k] || ZERO, y = b[k] || ZERO
      s.push(signe < 0 ? cSub(x, y) : cAdd(x, y))
    }
    return net(s)
  }
  function pMul(a, b) {
    if (!a.length || !b.length) return []
    if (deg(a) + deg(b) > MAX_DEGRE) throw new Error('degre')
    var s = []
    for (var k = 0; k <= deg(a) + deg(b); k++) s.push(ZERO)
    for (var i = 0; i < a.length; i++) for (var j = 0; j < b.length; j++) s[i + j] = cAdd(s[i + j], cMul(a[i], b[j]))
    return net(s)
  }
  function constante(c) { return net([c]) }
  function monome(c, k) { var m = []; for (var j = 0; j < k; j++) m.push(ZERO); m.push(c); return net(m) }
  function estReelP(p) { return p.every(function (c) { return c.i[0] === 0n }) }

  // ---------- Lecture d'une expression ----------
  var EXPOSANTS = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9' }
  function jetons(brut) {
    var s = String(brut)
      .replace(/[−–—]/g, '-').replace(/[×·⋅∙]/g, '*').replace(/÷/g, '/')
      .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, function (m) { return '^' + m.split('').map(function (c) { return EXPOSANTS[c] }).join('') })
      .replace(/(\d),(\d)/g, '$1.$2')
      .replace(/[\s  ]/g, '')
    if (!s || s.length > 4000) return null
    var t = [], m, re = /(\d+(?:\.\d+)?)|([XxZzTt])|(i)|([-+*/^()])/y
    while (re.lastIndex < s.length) {
      var debut = re.lastIndex
      m = re.exec(s)
      if (!m || m.index !== debut) return null
      if (m[1]) {
        if (m[1].replace('.', '').length > 30) return null
        var parts = m[1].split('.')
        var dec = parts[1] || ''
        t.push({ n: fr(BigInt(parts[0] + dec), 10n ** BigInt(dec.length)) })
      } else if (m[2]) t.push({ v: m[2] })
      else if (m[3]) t.push({ i: true })
      else t.push({ o: m[4] })
    }
    return t
  }

  // Renvoie { p, lettre, complexe } ou { erreur } ou null (écriture non reconnue).
  function lire(brut) {
    var t = jetons(brut)
    if (!t || !t.length) return null
    var pos = 0, lettre = null, complexe = false
    function voir() { return t[pos] }
    function est(o) { return t[pos] && t[pos].o === o }
    function expr() {
      var signe = 1
      if (est('+') || est('-')) { signe = t[pos].o === '-' ? -1 : 1; pos++ }
      var p = terme()
      if (signe < 0) p = pAdd([], p, -1)
      while (est('+') || est('-')) {
        var s = t[pos].o; pos++
        p = pAdd(p, terme(), s === '-' ? -1 : 1)
      }
      return p
    }
    function commenceFacteur(x) { return x && (x.n || x.v || x.i || x.o === '(') }
    function terme() {
      var p = puissance()
      for (;;) {
        if (est('*')) { pos++; p = pMul(p, puissance()) }
        else if (est('/')) {
          pos++
          var d = puissance()
          if (deg(d) !== 0) throw new Error('division')
          p = pMul(p, constante(cDiv(UN, d[0])))
        } else if (commenceFacteur(voir())) p = pMul(p, puissance())
        else return p
      }
    }
    function puissance() {
      var p = atome()
      if (est('^')) {
        pos++
        var x = voir()
        if (!x || !x.n || x.n[1] !== 1n) throw new Error('syntaxe')
        if (x.n[0] > BigInt(MAX_DEGRE)) throw new Error('exposant')
        pos++
        var r = [UN], n = Number(x.n[0])
        for (var k = 0; k < n; k++) r = pMul(r, p)
        return r
      }
      return p
    }
    function atome() {
      var x = voir()
      if (!x) throw new Error('fin')
      pos++
      if (x.n) return constante(cx(x.n))
      if (x.i) { complexe = true; return constante(I) }
      if (x.v) { if (!lettre) lettre = x.v; return [ZERO, UN] }
      if (x.o === '(') {
        var p = expr()
        if (!est(')')) throw new Error('parenthese')
        pos++
        return p
      }
      if (x.o === '-') return pAdd([], atome(), -1)
      throw new Error('syntaxe')
    }
    var p
    try {
      p = expr()
      if (pos !== t.length) return null
    } catch (err) { return { erreur: err.message } }
    return { p: p, lettre: lettre, complexe: complexe }
  }

  // ---------- Écriture française (texte et HTML) ----------
  function e(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;') }
  function ent(n) { return (n < 0n ? MOINS : '') + (n < 0n ? -n : n).toLocaleString('fr-FR') }
  function fTxt(f) { return f[1] === 1n ? ent(f[0]) : ent(f[0]) + '/' + ent(f[1]) }
  function fAbs(f) { return f[0] < 0n ? [-f[0], f[1]] : f }
  function estUn(f) { return f[0] === 1n && f[1] === 1n }
  function estReel(c) { return c.i[0] === 0n }
  function estImag(c) { return c.r[0] === 0n && c.i[0] !== 0n }
  function imagTxt(b) {                              // b > 0 : « i », « 2i », « (1/2)i »
    if (estUn(b)) return 'i'
    return (b[1] === 1n ? ent(b[0]) : '(' + fTxt(b) + ')') + 'i'
  }
  function cTxt(c) {
    if (estReel(c)) return fTxt(c.r)
    if (c.r[0] === 0n) return (c.i[0] < 0n ? MOINS : '') + imagTxt(fAbs(c.i))
    return fTxt(c.r) + (c.i[0] < 0n ? ' − ' : ' + ') + imagTxt(fAbs(c.i))
  }

  // Morceaux signés { neg, coef, k } d'un polynôme, degrés décroissants.
  function morceaux(p) {
    var m = []
    for (var k = deg(p); k >= 0; k--) {
      var c = p[k]
      if (nul(c)) continue
      if (k === 0) {                                  // constante : partie réelle puis imaginaire
        if (c.r[0] !== 0n) m.push({ neg: c.r[0] < 0n, coef: fTxt(fAbs(c.r)), k: 0 })
        if (c.i[0] !== 0n) m.push({ neg: c.i[0] < 0n, coef: imagTxt(fAbs(c.i)), k: 0 })
      } else if (estReel(c)) {
        var a = fAbs(c.r)
        m.push({ neg: c.r[0] < 0n, coef: estUn(a) ? '' : a[1] === 1n ? ent(a[0]) : '(' + fTxt(a) + ')', k: k })
      } else if (estImag(c)) {
        m.push({ neg: c.i[0] < 0n, coef: imagTxt(fAbs(c.i)), k: k })
      } else {
        m.push({ neg: false, coef: '(' + cTxt(c) + ')', k: k })
      }
    }
    return m
  }
  var SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹'
  function varTxt(k, x) { return k === 0 ? '' : k === 1 ? x : x + String(k).split('').map(function (d) { return SUP[d] }).join('') }
  function varHtml(k, x) { return k === 0 ? '' : k === 1 ? '<i>' + x + '</i>' : '<i>' + x + '</i><sup>' + k + '</sup>' }
  function joindre(m, rendu, signeTete) {
    return m.map(function (t, i) {
      var s = t.neg ? MOINS : '+'
      if (i === 0) return (t.neg || signeTete ? s : '') + rendu(t)
      return ' ' + s + ' ' + rendu(t)
    }).join('')
  }
  function pTxt(p, x) {
    var m = morceaux(p)
    return m.length ? joindre(m, function (t) { return t.coef + varTxt(t.k, x) }) : '0'
  }
  function pHtml(p, x) {
    var m = morceaux(p)
    return m.length ? joindre(m, function (t) { return e(t.coef) + varHtml(t.k, x) }) : '0'
  }
  function facteurHtml(p, x) { var s = pHtml(p, x); return morceaux(p).length > 1 ? '(' + s + ')' : s }
  function facteurTxt(p, x) { var s = pTxt(p, x); return morceaux(p).length > 1 ? '(' + s + ')' : s }

  // ---------- Division euclidienne ----------
  function diviser(A, B) {
    var R = A.slice(), Q = [], etapes = []
    while (R.length && deg(R) >= deg(B)) {
      var c = cDiv(R[deg(R)], B[deg(B)])
      var mono = monome(c, deg(R) - deg(B))
      var tete = monome(R[deg(R)], deg(R))
      var produit = pMul(mono, B)
      Q = pAdd(Q, mono, 1)
      R = pAdd(R, produit, -1)
      etapes.push({ tete: tete, mono: mono, produit: produit, reste: R.slice() })
    }
    return { Q: Q, R: R, etapes: etapes }
  }
  function valeur(p, a) {                             // méthode de Horner
    var v = ZERO
    for (var k = deg(p); k >= 0; k--) v = cAdd(cMul(v, a), p[k])
    return v
  }

  // ---------- Calcul complet d'une saisie ----------
  function messageLecture(lu, nom) {
    if (!lu) return 'Écriture non reconnue. Exemple : 2X^4 + 3X^3 − X^2 + 4X − 5.'
    if (lu.erreur === 'degre' || lu.erreur === 'exposant') return 'Degré limité à ' + MAX_DEGRE + '.'
    if (lu.erreur === 'division') return 'On ne peut diviser que par un nombre non nul.'
    if (lu.erreur === 'parenthese') return 'Une parenthèse n’est pas refermée.'
    return 'Écriture incomplète ou non reconnue.'
  }

  // Aperçu « ce que le calculateur a compris » pour un champ.
  function apercu(brut, mode, nom) {
    if (!String(brut).trim()) return { vide: true, html: 'Saisissez le polynôme ' + nom + '.' }
    var lu = lire(brut)
    if (!lu || lu.erreur) return { erreur: true, html: e(messageLecture(lu, nom)) }
    if (mode === 'reel' && lu.complexe) return { erreur: true, complexe: true, html: 'Le nombre i n’est pas réel : choisissez « Coefficients complexes ».' }
    var x = lu.lettre || 'X'
    var d = lu.p.length ? 'degré ' + deg(lu.p) : 'polynôme nul'
    return { lu: lu, html: '<span class="dp__lu">' + pHtml(lu.p, x) + '</span><span class="dp__deg">' + d + '</span>' }
  }

  function construire(a, b, mode) {
    var pa = apercu(a, mode, 'A'), pb = apercu(b, mode, 'B')
    var r = { apercuA: pa, apercuB: pb }
    if (pa.vide || pb.vide) { r.erreur = 'Saisissez les deux polynômes A et B.'; return r }
    if (pa.erreur || pb.erreur) {
      r.erreur = (pa.erreur ? 'A : ' + pa.html.replace(/<[^>]+>/g, '') : 'B : ' + pb.html.replace(/<[^>]+>/g, ''))
      r.versComplexe = pa.complexe || pb.complexe
      return r
    }
    var A = pa.lu.p, B = pb.lu.p
    if (!B.length) { r.erreur = 'Le diviseur B doit être non nul : on ne peut pas diviser par le polynôme nul.'; return r }
    var x = pa.lu.lettre || pb.lu.lettre || 'X'
    if (x === 'x' && (pa.lu.lettre === 'X' || pb.lu.lettre === 'X')) x = 'X'
    var d = diviser(A, B)
    r.A = A; r.B = B; r.Q = d.Q; r.R = d.R; r.etapes = d.etapes; r.x = x; r.mode = mode
    return r
  }

  // ---------- Rendu HTML du résultat ----------
  function cellules(p, cols, signeTete, x) {
    var parDeg = {}
    var m = morceaux(p)
    m.forEach(function (t, i) { (parDeg[t.k] = parDeg[t.k] || []).push({ t: t, tete: i === 0 }) })
    return cols.map(function (k) {
      var l = parDeg[k]
      if (!l) return ''
      return l.map(function (o, j) {
        var s = o.t.neg ? MOINS : '+'
        var signe = o.tete && !signeTete && !o.t.neg ? '' : s
        return (j ? ' ' : '') + signe + (j ? ' ' : '') + e(o.t.coef) + varHtml(o.t.k, x)
      }).join('')
    })
  }

  function poseeHtml(r) {
    var x = r.x, n = Math.max(deg(r.A), 0), cols = []
    for (var k = n; k >= 0; k--) cols.push(k)
    var lignes = [{ cls: 'dp-pose__a', p: r.A, tete: false }]
    r.etapes.forEach(function (et, i) {
      lignes.push({ cls: 'dp-pose__moins', p: pAdd([], et.produit, -1), tete: true, trait: true })
      lignes.push({ cls: i === r.etapes.length - 1 ? 'dp-pose__reste' : 'dp-pose__partiel', p: et.reste, tete: false })
    })
    var h = '<div class="dp-pose" tabindex="0" role="group" aria-label="Division posée de A par B">' +
      '<div class="dp-pose__grille" style="grid-template-columns:repeat(' + cols.length + ',auto) auto">'
    function cel(cls, v) { return '<span class="dp-c' + (cls ? ' ' + cls : '') + '">' + v + '</span>' }
    lignes.forEach(function (l, i) {
      var c = cellules(l.p, cols, l.tete, x)
      if (!l.p.length) c[c.length - 1] = '0'
      var hautK = l.p.length ? deg(l.p) : 0, basK = l.p.length ? morceaux(l.p).slice(-1)[0].k : 0
      h += c.map(function (v, j) {
        var trait = l.trait && cols[j] <= hautK && cols[j] >= basK
        return cel(l.cls + (trait ? ' dp-pose__trait' : ''), v)
      }).join('')
      h += i === 0 ? cel('dp-pose__d dp-pose__b', pHtml(r.B, x))
        : i === 1 ? cel('dp-pose__d dp-pose__q', pHtml(r.Q, x))
          : i === lignes.length - 1 && r.R.length ? cel('dp-pose__d dp-pose__lib', 'reste') : cel('dp-pose__d', '')
    })
    if (lignes.length === 1) h += cols.map(function () { return cel('', '') }).join('') + cel('dp-pose__d dp-pose__q', '0')
    return h + '</div></div>'
  }

  function resultatHtml(r) {
    if (r.erreur) {
      return '<p class="dp__erreur">' + e(r.erreur) + '</p>' +
        (r.versComplexe ? '<button type="button" class="dp__bouton" data-dp-mode="complexe">Passer en coefficients complexes</button>' : '')
    }
    var x = r.x, h = ''
    var degQ = r.Q.length ? 'degré ' + deg(r.Q) : 'nul'
    var degR = r.R.length ? 'degré ' + deg(r.R) : 'nul'
    h += '<div class="dp__cartes">' +
      '<div class="dp__carte dp__carte--q"><p class="dp__carte-lib"><span>Quotient <i>Q</i></span><span class="dp__badge">' + degQ + '</span></p><p class="dp__carte-val">' + pHtml(r.Q, x) + '</p></div>' +
      '<div class="dp__carte dp__carte--r"><p class="dp__carte-lib"><span>Reste <i>R</i></span><span class="dp__badge">' + degR + '</span></p><p class="dp__carte-val">' + pHtml(r.R, x) + '</p></div>' +
      '</div>'
    if (!r.R.length) h += '<p class="dp__statut dp__statut--ok"><span aria-hidden="true">✓</span><span>Le reste est nul : <i>B</i> divise <i>A</i>.</span></p>'
    else h += '<p class="dp__statut"><span aria-hidden="true">✓</span><span>deg <i>R</i> = ' + deg(r.R) + ' &lt; deg <i>B</i> = ' + deg(r.B) + ' : la division est terminée.</span></p>'
    h += '<p class="dp__egalite"><span class="dp__petit">Égalité de la division</span>' + pHtml(r.A, x) + ' = ' + facteurHtml(r.B, x) + ' × ' + facteurHtml(r.Q, x) +
      (r.R.length ? (morceaux(r.R)[0].neg ? ' ' + MOINS + ' ' + pHtml(r.R, x).slice(1) : ' + ' + pHtml(r.R, x)) : ' + 0') + '</p>'
    if (deg(r.A) <= MAX_POSEE) {
      h += '<p class="dp__petit">Division posée</p>' + poseeHtml(r) +
        '<p class="dp__glisser">Faites glisser la division posée vers la gauche pour la voir en entier.</p>' +
        '<p class="dp__legende">En gris : l’opposé de chaque produit, que l’on additionne. En vert : le quotient. En orange : le reste.</p>'
    }
    var details = []
    if (deg(r.A) < deg(r.B)) details.push('deg A &lt; deg B : on s’arrête tout de suite, Q = 0 et R = A.')
    if (deg(r.B) === 0) details.push('B est une constante non nulle : on divise chaque coefficient de A, le reste est nul.')
    r.etapes.forEach(function (et, n) {
      details.push('Étape ' + (n + 1) + ' : ' + facteurHtml(et.tete, x) + ' ÷ ' + facteurHtml(monome(r.B[deg(r.B)], deg(r.B)), x) + ' = ' + pHtml(et.mono, x) +
        ' ; on retranche ' + facteurHtml(et.mono, x) + ' × ' + facteurHtml(r.B, x) + ', il reste ' + pHtml(et.reste, x) + '.')
    })
    if (deg(r.B) === 1) {
      var a = cDiv(cSub(ZERO, r.B[0]), r.B[1])
      var at = estReel(a) || estImag(a) ? cTxt(a) : '(' + cTxt(a) + ')'
      details.push('Contrôle : B s’annule en ' + x + ' = ' + e(cTxt(a)) + ', et A(' + e(at) + ') = ' + e(cTxt(valeur(r.A, a))) + ' : c’est bien le reste.')
    }
    if (r.mode === 'complexe' && estReelP(r.A) && estReelP(r.B)) details.push('A et B sont à coefficients réels : le quotient et le reste sont les mêmes dans <span class="dp__ens">ℝ</span>[X].')
    if (details.length) h += '<details class="dp__details"' + (deg(r.A) > MAX_POSEE ? ' open' : '') + '><summary>Étapes détaillées et vérification</summary><ol>' +
      details.map(function (l) { return '<li>' + l + '</li>' }).join('') + '</ol></details>'
    return h
  }

  // Texte du résultat (lecteurs d'écran, contrôle automatique).
  function resultatTxt(r) {
    if (r.erreur) return r.erreur
    return 'Q = ' + pTxt(r.Q, r.x) + ' ; R = ' + pTxt(r.R, r.x)
  }

  var D = {
    EXEMPLES: EXEMPLES, lire: lire, diviser: diviser, pTxt: pTxt, pHtml: pHtml, facteurTxt: facteurTxt,
    apercu: apercu, construire: construire, resultatHtml: resultatHtml, resultatTxt: resultatTxt
  }
  if (typeof window !== 'undefined') window.OTDivPoly = D
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="division-polynomes"]')
  if (!s) return
  var champA = s.querySelector('[data-dp-champ="a"]'), champB = s.querySelector('[data-dp-champ="b"]')
  var apA = s.querySelector('[data-dp-apercu="a"]'), apB = s.querySelector('[data-dp-apercu="b"]')
  var zone = s.querySelector('[data-dp-resultat]'), exemples = s.querySelector('[data-dp-exemples]')
  var annonce = s.querySelector('[data-dp-annonce]')
  var dernier = champA, mode = 'reel'

  function poserApercu(el, ap) {
    el.innerHTML = ap.html
    el.classList.toggle('is-erreur', !!ap.erreur)
  }
  function maj() {
    var r = construire(champA.value, champB.value, mode)
    poserApercu(apA, r.apercuA); poserApercu(apB, r.apercuB)
    champA.classList.toggle('is-faux', !!r.apercuA.erreur)
    champB.classList.toggle('is-faux', !!r.apercuB.erreur)
    zone.innerHTML = resultatHtml(r)
    zone.classList.toggle('is-vide', !!r.erreur)
    largeur()
    annonce.textContent = resultatTxt(r)
  }
  // Division posée plus large que l'écran : on l'indique (elle défile dans son cadre).
  function largeur() {
    var pose = zone.querySelector('.dp-pose')
    if (pose) pose.classList.toggle('is-large', pose.scrollWidth > pose.clientWidth + 2)
  }
  window.addEventListener('resize', largeur)
  function dessinerExemples() {
    exemples.innerHTML = EXEMPLES[mode].map(function (x, i) {
      return '<button type="button" class="dp__exemple" data-dp-exemple="' + i + '">' + e(x[0]) + '</button>'
    }).join('')
  }
  function choisirMode(m, charger) {
    mode = m
    s.setAttribute('data-mode', m)
    ;[].forEach.call(s.querySelectorAll('[data-dp-mode-choix]'), function (b) {
      b.setAttribute('aria-checked', b.getAttribute('data-dp-mode-choix') === m ? 'true' : 'false')
      b.tabIndex = b.getAttribute('data-dp-mode-choix') === m ? 0 : -1
    })
    dessinerExemples()
    // En repassant en réel, une saisie avec i est remplacée par un exemple réel.
    if (charger || (m === 'reel' && (/i/.test(champA.value) || /i/.test(champB.value)))) {
      champA.value = EXEMPLES[m][0][1]; champB.value = EXEMPLES[m][0][2]
    }
    maj()
  }

  s.addEventListener('click', function (ev) {
    var b = ev.target.closest('button')
    if (!b || !s.contains(b)) return
    if (b.hasAttribute('data-dp-mode-choix')) choisirMode(b.getAttribute('data-dp-mode-choix'), false)
    else if (b.hasAttribute('data-dp-mode')) choisirMode(b.getAttribute('data-dp-mode'), false)
    else if (b.hasAttribute('data-dp-exemple')) {
      var x = EXEMPLES[mode][Number(b.getAttribute('data-dp-exemple'))]
      champA.value = x[1]; champB.value = x[2]; maj()
    } else if (b.hasAttribute('data-dp-touche')) {
      var t = b.getAttribute('data-dp-touche'), c = dernier
      var debut = c.selectionStart == null ? c.value.length : c.selectionStart
      var fin = c.selectionEnd == null ? c.value.length : c.selectionEnd
      c.value = c.value.slice(0, debut) + t + c.value.slice(fin)
      c.focus()
      c.setSelectionRange(debut + t.length, debut + t.length)
      maj()
    } else if (b.hasAttribute('data-dp-effacer')) {
      dernier.value = ''; dernier.focus(); maj()
    }
  })
  // Choix réel / complexe au clavier (flèches), comme des boutons radio.
  s.querySelector('[data-dp-modes]').addEventListener('keydown', function (ev) {
    if (ev.key !== 'ArrowRight' && ev.key !== 'ArrowLeft') return
    ev.preventDefault()
    choisirMode(mode === 'reel' ? 'complexe' : 'reel', false)
    s.querySelector('[data-dp-mode-choix="' + mode + '"]').focus()
  })
  ;[champA, champB].forEach(function (c) {
    c.addEventListener('focus', function () { dernier = c })
    c.addEventListener('input', maj)
  })
  choisirMode('reel', false)
})()
