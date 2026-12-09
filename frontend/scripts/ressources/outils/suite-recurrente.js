/* Simulateur de suite récurrente u(n+1) = a × u(n) + b (Terminale).
 * Pour u0, a, b donnés (décimaux ou fractions comme 1/3), il affiche :
 * la nature de la suite, sa formule explicite (valeurs EXACTES, fractions de
 * BigInt), son sens de variation, sa limite, le nuage de ses premiers termes,
 * leur tableau et, si un seuil est saisi, le premier rang qui l'atteint avec le
 * programme Python correspondant.
 *
 * Les termes sont calculés comme le ferait Python (u = a*u + b en nombres à
 * virgule flottante) : le rang du seuil est celui que le programme affiche.
 *
 * Ce fichier sert deux fois :
 *  - dans la page, il rend le simulateur interactif ;
 *  - au build, scripts/ressources/suites.mjs l'exécute (sans document) pour
 *    écrire le résultat du premier exemple dans le HTML lisible sans JavaScript.
 * window.OTSuite expose le calcul ; contenu/exercices-corriges/suites-terminale/
 * verifier.py le compare au calcul exact. */
(function () {
  'use strict'
  var MOINS = '−'
  var NBSP = ' '                    // espace fine insécable (milliers)
  var MAX_TERMES = 60
  var MAX_SEUIL = 1000000                // itérations au plus pour chercher le seuil

  // Exemples proposés : [libellé, u0, a, b, seuil, nombre de termes].
  var EXEMPLES = [
    ['Abonnés d’une lettre d’information', '500', '0,95', '120', '2000', '40'],
    ['Hauteur d’une balle qui rebondit', '5', '0,8', '0', '0,01', '30'],
    ['Arithmétique', '2', '1', '3', '50', '20'],
    ['Placement à 5 %', '1000', '1,05', '0', '2000', '20'],
    ['Termes alternés', '10', '-0,5', '6', '', '15']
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
  function fDiv(a, b) { return fr(a[0] * b[1], a[1] * b[0]) }
  function fCmp(a, b) { var d = a[0] * b[1] - b[0] * a[1]; return d > 0n ? 1 : d < 0n ? -1 : 0 }
  function fEq(a, b) { return a[0] === b[0] && a[1] === b[1] }
  function fSigne(a) { return a[0] > 0n ? 1 : a[0] < 0n ? -1 : 0 }
  function fNum(a) { return Number(a[0]) / Number(a[1]) }
  var ZERO = [0n, 1n], UN = [1n, 1n], MOINS_UN = [-1n, 1n]

  // Lecture d'un nombre : 0,9 ; -3 ; 1/3 ; 2,5/4. Renvoie { f: fraction, py: écriture Python } ou null.
  function lireDecimal(s) {
    var m = /^([-+]?)(\d+)(?:[.,](\d+))?$/.exec(s)
    if (!m) return null
    var dec = m[3] || ''
    if (m[2].length + dec.length > 15) return null
    var n = BigInt(m[2] + dec)
    return { f: fr(m[1] === '-' ? -n : n, 10n ** BigInt(dec.length)), py: (m[1] === '-' ? '-' : '') + m[2].replace(/^0+(?=\d)/, '') + (dec ? '.' + dec : '') }
  }
  function lire(texte) {
    var s = String(texte == null ? '' : texte).replace(/[\s  ]/g, '').replace(/[−–]/g, '-')
    if (!s) return null
    var p = s.split('/')
    if (p.length > 2) return null
    var x = lireDecimal(p[0])
    if (!x) return null
    if (p.length === 1) return x
    var y = lireDecimal(p[1])
    if (!y || fSigne(y.f) === 0 || /^-/.test(p[1])) return null
    return { f: fDiv(x.f, y.f), py: x.py + '/' + y.py }
  }

  // ---------- Écriture française ----------
  function milliers(ent) { return ent.replace(/\B(?=(\d{3})+(?!\d))/g, NBSP) }
  // Nombre exact (fraction) : décimal s'il a au plus 6 décimales, sinon p/q.
  function fracTexte(a) {
    var n = a[0] < 0n ? -a[0] : a[0], d = a[1]
    var neg = a[0] < 0n ? MOINS : ''
    for (var k = 0; k <= 6; k++) {
      var p = 10n ** BigInt(k)
      if ((n * p) % d === 0n) {
        var v = (n * p / d).toString()
        if (k === 0) return neg + milliers(v)
        while (v.length <= k) v = '0' + v
        return neg + milliers(v.slice(0, v.length - k)) + ',' + v.slice(v.length - k)
      }
    }
    return neg + milliers(n.toString()) + '/' + milliers(d.toString())
  }
  function estDecimal(a) { return fracTexte(a).indexOf('/') < 0 }
  // Nombre à virgule flottante : 4 décimales au plus, notation scientifique au-delà de 10^9.
  function fmt(x, dec) {
    if (!isFinite(x)) return 'trop grand'
    dec = dec == null ? 4 : dec
    if (x !== 0 && (Math.abs(x) >= 1e9 || Math.abs(x) < 1e-4)) {
      var exp = Math.floor(Math.log10(Math.abs(x)))
      var mant = x / Math.pow(10, exp)
      if (Math.abs(mant) >= 9.9995) { mant /= 10; exp += 1 }
      return fmt(mant, 3) + ' × 10<sup>' + (exp < 0 ? MOINS : '') + Math.abs(exp) + '</sup>'
    }
    var p = Math.pow(10, dec)
    var r = Math.round(x * p) / p
    if (r === 0) r = 0
    var t = Math.abs(r).toFixed(dec).replace(/\.?0+$/, '')
    var pts = t.split('.')
    return (r < 0 ? MOINS : '') + milliers(pts[0]) + (pts[1] ? ',' + pts[1] : '')
  }
  // « ≈ » quand la valeur affichée est arrondie.
  function approche(x) {
    if (!isFinite(x) || x === 0) return false
    if (Math.abs(x) >= 1e9 || Math.abs(x) < 1e-4) return true
    return Math.abs(Math.round(x * 1e4) / 1e4 - x) > 1e-9 * Math.max(1, Math.abs(x))
  }
  function texteBrut(h) { return String(h).replace(/<sup>/g, '^').replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&') }
  function e(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;') }

  var U = function (i) { return '<i>u</i><sub>' + i + '</sub>' }
  var UN_ = U('<i>n</i>'), UN1 = U('<i>n</i>+1'), U0 = U('0')
  // a^n, avec des parenthèses autour d'un nombre négatif ou d'une fraction.
  function puiss(a) {
    var t = fracTexte(a)
    return (fSigne(a) < 0 || t.indexOf('/') >= 0 ? '(' + t + ')' : t) + '<sup><i>n</i></sup>'
  }
  // c × a^n précédé de son signe : « + 1 000 × 0,9ⁿ », « − 1 000 × 0,9ⁿ ».
  function termeGeo(c, a, premier) {
    var s = fSigne(c)
    var abs = s < 0 ? fr(-c[0], c[1]) : c
    var coef = fEq(abs, UN) ? '' : fracTexte(abs) + ' × '
    if (premier) return (s < 0 ? MOINS : '') + coef + puiss(a)
    return (s < 0 ? ' ' + MOINS + ' ' : ' + ') + coef + puiss(a)
  }
  // « + 300 », « − 300 » : un nombre précédé de son signe.
  function signe(x) {
    return fSigne(x) < 0 ? ' ' + MOINS + ' ' + fracTexte(fr(-x[0], x[1])) : ' + ' + fracTexte(x)
  }
  // u0 + n × r : « 2 + 3n », « 2 − 3n », « 3n ».
  function exprArith(u0, r) {
    var s = fSigne(r), abs = s < 0 ? fr(-r[0], r[1]) : r
    var nr = (fEq(abs, UN) ? '' : fracTexte(abs)) + '<i>n</i>'
    if (fSigne(u0) === 0) return (s < 0 ? MOINS : '') + nr
    return fracTexte(u0) + (s < 0 ? ' ' + MOINS + ' ' : ' + ') + nr
  }

  // ---------- Calcul ----------
  function construire(su0, sa, sb, sseuil, snb) {
    var u0 = lire(su0), a = lire(sa), b = lire(sb)
    var seuilVide = String(sseuil == null ? '' : sseuil).trim() === ''
    var seuil = seuilVide ? null : lire(sseuil)
    var nbTexte = String(snb == null ? '' : snb).trim()
    var nb = nbTexte === '' ? 20 : Number(nbTexte)
    var faux = {
      u0: !u0, a: !a, b: !b, seuil: !seuilVide && !seuil,
      nb: !(Number.isInteger(nb) && nb >= 2 && nb <= MAX_TERMES)
    }
    if (faux.u0 || faux.a || faux.b || faux.seuil || faux.nb) {
      var quoi = faux.u0 ? 'u0' : faux.a ? 'a' : faux.b ? 'b' : faux.seuil ? 'le seuil' : 'le nombre de termes'
      return { erreur: faux.nb && !faux.u0 && !faux.a && !faux.b && !faux.seuil
        ? 'Le nombre de termes doit être un entier entre 2 et ' + MAX_TERMES + '.'
        : 'Vérifiez ' + quoi + ' : un nombre décimal (0,9 ; −3) ou une fraction (1/3).', faux: faux }
    }
    if ([u0, a, b, seuil].some(function (x) { return x && Math.abs(fNum(x.f)) > 1e9 })) {
      return { erreur: 'Choisissez des nombres plus petits (au plus un milliard).', faux: faux }
    }
    var A = a.f, B = b.f, U0f = u0.f
    var r = { u0: u0, a: a, b: b, seuil: seuil, nb: nb, faux: faux }

    // Termes calculés comme en Python (même suite d'opérations en flottants).
    var af = fNum(A), bf = fNum(B), u = fNum(U0f), termes = [u]
    for (var k = 1; k < nb; k++) { u = af * u + bf; termes.push(u) }
    r.termes = termes

    // Nature, formule explicite, limite, variations (valeurs exactes).
    var aUn = fEq(A, UN), bNul = fSigne(B) === 0, aNul = fSigne(A) === 0
    var L = null                                  // point fixe ℓ = b / (1 − a)
    if (!aUn) L = fDiv(B, fSub(UN, A))
    r.L = L
    var constante = (aUn && bNul) || (!aUn && fEq(U0f, L))
    var etapes = []
    if (constante) {
      r.nature = 'Suite constante'
      r.formule = UN_ + ' = ' + fracTexte(U0f) + ' pour tout <i>n</i>'
      etapes.push(aUn ? 'Avec <i>a</i> = 1 et <i>b</i> = 0, chaque terme est égal au précédent.'
        : U0 + ' = ' + fracTexte(U0f) + ' est le point fixe : ' + fracTexte(A) + ' × ' + fracTexte(U0f) + signe(B) + ' = ' + fracTexte(U0f) + '.')
      r.limite = { type: 'finie', valeur: U0f, texte: 'converge vers ' + fracTexte(U0f) + ' (elle est constante)' }
      r.variation = 'constante'
    } else if (aUn) {
      r.nature = 'Suite arithmétique de raison ' + fracTexte(B)
      r.formule = UN_ + ' = ' + U0 + ' + <i>n</i> × <i>r</i> = ' + exprArith(U0f, B)
      etapes.push('Avec <i>a</i> = 1, on ajoute ' + fracTexte(B) + ' à chaque étape : ' + UN1 + ' = ' + UN_ + signe(B) + '.')
      var monte = fSigne(B) > 0
      r.limite = { type: monte ? 'plus' : 'moins', texte: 'diverge vers ' + (monte ? '+∞' : MOINS + '∞') + ' (raison ' + (monte ? 'positive' : 'négative') + ')' }
      r.variation = monte ? 'strictement croissante' : 'strictement décroissante'
    } else if (aNul) {
      r.nature = 'Suite constante à partir du rang 1'
      r.formule = UN_ + ' = ' + fracTexte(B) + ' pour tout <i>n</i> ⩾ 1'
      etapes.push('Avec <i>a</i> = 0, ' + UN1 + ' = ' + fracTexte(B) + ' quel que soit ' + UN_ + '.')
      r.limite = { type: 'finie', valeur: B, texte: 'converge vers ' + fracTexte(B) + ' (constante dès le rang 1)' }
      r.variation = 'constante à partir du rang 1'
    } else {
      var C = fSub(U0f, L)                        // v0 = u0 − ℓ
      var geo = bNul
      r.nature = geo ? 'Suite géométrique de raison ' + fracTexte(A) : 'Suite arithmético-géométrique'
      if (geo) {
        r.formule = UN_ + ' = ' + U0 + ' × <i>q</i><sup><i>n</i></sup> = ' + termeGeo(U0f, A, true)
        etapes.push('Avec <i>b</i> = 0, on multiplie par ' + fracTexte(A) + ' à chaque étape.')
      } else {
        r.formule = UN_ + ' = ' + fracTexte(L) + termeGeo(C, A, false)
        etapes.push('Point fixe : ℓ = ' + fracTexte(A) + ' × ℓ' + signe(B) + ' donne ℓ = <i>b</i> ÷ (1 ' + MOINS + ' <i>a</i>) = ' + fracTexte(L) + (estDecimal(L) ? '' : ' ≈ ' + fmt(fNum(L))) + '.')
        etapes.push('La suite <i>v</i><sub><i>n</i></sub> = ' + UN_ + ' ' + MOINS + ' ℓ est géométrique de raison ' + fracTexte(A) + ' et de premier terme <i>v</i><sub>0</sub> = ' + fracTexte(C) + '.')
        etapes.push('Donc <i>v</i><sub><i>n</i></sub> = ' + termeGeo(C, A, true) + ' et ' + UN_ + ' = ℓ + <i>v</i><sub><i>n</i></sub>.')
      }
      var absA = fCmp(A, ZERO) < 0 ? fr(-A[0], A[1]) : A
      var cmpA = fCmp(absA, UN)                   // |a| < 1, = 1 ou > 1
      if (cmpA < 0) {
        r.limite = { type: 'finie', valeur: L, texte: 'converge vers ' + fracTexte(L) + (estDecimal(L) ? '' : ' ≈ ' + fmt(fNum(L))) + ' car ' + MOINS + '1 &lt; ' + fracTexte(A) + ' &lt; 1, donc ' + puiss(A) + ' → 0' }
      } else if (fEq(A, MOINS_UN)) {
        r.limite = { type: 'aucune', texte: 'n’a pas de limite : ses termes valent alternativement ' + fracTexte(U0f) + ' et ' + fracTexte(fSub(fAdd(L, L), U0f)) }
      } else if (fSigne(A) < 0) {
        r.limite = { type: 'aucune', texte: 'n’a pas de limite : ' + puiss(A) + ' change de signe à chaque rang et sa valeur absolue tend vers +∞' }
      } else {
        var haut = fSigne(C) > 0
        var facteur = geo ? (haut ? '' : ', et ' + U0 + ' &lt; 0') : ', et ' + U0 + ' ' + MOINS + ' ℓ = ' + fracTexte(C) + (haut ? ' &gt; 0' : ' &lt; 0')
        r.limite = { type: haut ? 'plus' : 'moins', texte: 'diverge vers ' + (haut ? '+∞' : MOINS + '∞') + ' car ' + fracTexte(A) + ' &gt; 1, donc ' + puiss(A) + ' → +∞' + facteur }
      }
      if (fSigne(A) < 0) r.variation = 'ni croissante ni décroissante (les termes alternent autour de ' + fracTexte(L) + ')'
      else {
        // u(n+1) − u(n) = (a − 1)(u0 − ℓ)aⁿ : signe de (a − 1)(u0 − ℓ).
        var s = (cmpA < 0 ? -1 : 1) * fSigne(C)
        r.variation = s > 0 ? 'strictement croissante' : 'strictement décroissante'
      }
    }
    r.etapes = etapes

    // Seuil : premier rang n où u(n) atteint le seuil, dans le sens où la suite part.
    if (seuil) {
      var S = fNum(seuil.f), monter = fNum(U0f) < S
      var n = 0, v = fNum(U0f), trouve = (v === S)
      if (!trouve) {
        while (n < MAX_SEUIL) {
          v = af * v + bf; n++
          if (!isFinite(v)) break
          if (monter ? v >= S : v <= S) { trouve = true; break }
        }
      }
      // Seuil égal à la limite : mathématiquement jamais atteint, même si les
      // arrondis de l'ordinateur finissent par donner exactement ce nombre.
      var limiteFinie = r.limite.type === 'finie' && r.variation !== 'constante'
      if (trouve && n > 0 && limiteFinie && fEq(seuil.f, r.limite.valeur)) trouve = false
      r.seuilRes = { monter: monter, trouve: trouve, n: trouve ? n : null, valeur: trouve ? v : null, S: S }
      if (!trouve) {
        var loin = (r.limite.type === 'plus' && monter) || (r.limite.type === 'moins' && !monter) ||
          (limiteFinie && /strictement/.test(r.variation) && (monter ? fCmp(seuil.f, r.limite.valeur) < 0 : fCmp(seuil.f, r.limite.valeur) > 0))
        r.seuilRes.pourquoi = loin ? 'il le serait, mais après plus d’un million de termes'
          : limiteFinie && fEq(seuil.f, r.limite.valeur) ? 'la suite tend vers ' + fracTexte(r.limite.valeur) + ' sans jamais l’atteindre (un ordinateur, qui arrondit, peut quand même finir par afficher cette valeur)'
            : r.limite.type === 'finie' ? 'la suite tend vers ' + fracTexte(r.limite.valeur) + ' et ne ' + (monter ? 'monte' : 'descend') + ' jamais jusqu’à ' + fmt(S)
              : 'la suite ne ' + (monter ? 'monte' : 'descend') + ' jamais jusqu’à ' + fmt(S)
      }
      var op = monter ? '<' : '>'
      var maj = aUn ? 'u = u ' + (fSigne(B) < 0 ? '- ' + b.py.replace(/^-/, '') : '+ ' + b.py)
        : 'u = ' + (/^-|\//.test(a.py) ? '(' + a.py + ')' : a.py) + ' * u' + (bNul ? '' : (fSigne(B) < 0 ? ' - ' + b.py.replace(/^-/, '') : ' + ' + b.py))
      r.python = 'u = ' + u0.py + '\nn = 0\nwhile u ' + op + ' ' + seuil.py + ':\n    ' + maj + '\n    n = n + 1\nprint(n)'
    }
    return r
  }

  // ---------- Graphique (SVG) ----------
  function pas(etendue) {
    var brut = etendue / 5, p = Math.pow(10, Math.floor(Math.log10(brut))), m = brut / p
    return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 2.5 ? 2.5 : m <= 5 ? 5 : 10) * p
  }
  // W : largeur réelle en pixels (le texte du dessin garde ainsi sa taille sur téléphone).
  function graphique(r, W) {
    W = Math.max(280, Math.min(720, Math.round(W || 560)))
    var H = W < 420 ? 250 : 300, g = 64, d = 14, h = 16, bas = 36
    var t = r.termes.filter(isFinite)
    if (t.length < 2) return ''
    var ys = t.slice()
    var lim = r.limite.type === 'finie' ? fNum(r.limite.valeur) : null
    if (lim !== null) ys.push(lim)
    var S = r.seuilRes ? r.seuilRes.S : null
    var mn = Math.min.apply(null, ys), mx = Math.max.apply(null, ys)
    // Le seuil n'est tracé que s'il tombe près des termes affichés (sinon il écraserait le dessin).
    if (S !== null && S >= mn - (mx - mn) * 0.6 && S <= mx + (mx - mn) * 0.6) { mn = Math.min(mn, S); mx = Math.max(mx, S) } else S = null
    if (mx - mn < 1e-12) { mn -= 1; mx += 1 }
    var st = pas(mx - mn)
    var y0 = Math.floor(mn / st) * st, y1 = Math.ceil(mx / st) * st
    var N = r.termes.length - 1
    var X = function (n) { return g + (W - g - d) * n / N }
    var Y = function (v) { return h + (H - h - bas) * (y1 - v) / (y1 - y0) }
    var o = ['<svg class="sr__svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + e(descriptionGraphique(r)) + '">']
    for (var v = y0; v <= y1 + st / 2; v += st) {
      var yy = Y(v).toFixed(1)
      o.push('<line class="sr__grille" x1="' + g + '" x2="' + (W - d) + '" y1="' + yy + '" y2="' + yy + '"/>')
      o.push('<text class="sr__gy" x="' + (g - 8) + '" y="' + (Y(v) + 4).toFixed(1) + '">' + texteBrut(fmt(Math.abs(v) < st / 1e6 ? 0 : v, 3)).replace(' × 10^', 'e') + '</text>')
    }
    var pasN = N <= (W < 420 ? 8 : 12) ? 1 : N <= 30 ? 5 : 10
    for (var n = 0; n <= N; n += pasN) o.push('<text class="sr__gx" x="' + X(n).toFixed(1) + '" y="' + (H - bas + 20) + '">' + n + '</text>')
    o.push('<text class="sr__gx sr__gx--n" x="' + (W - d) + '" y="' + (H - 4) + '">n</text>')
    if (y0 < 0 && y1 > 0) o.push('<line class="sr__axe" x1="' + g + '" x2="' + (W - d) + '" y1="' + Y(0).toFixed(1) + '" y2="' + Y(0).toFixed(1) + '"/>')
    o.push('<line class="sr__axe" x1="' + g + '" x2="' + g + '" y1="' + h + '" y2="' + (H - bas) + '"/>')
    o.push('<line class="sr__axe" x1="' + g + '" x2="' + (W - d) + '" y1="' + (H - bas) + '" y2="' + (H - bas) + '"/>')
    if (lim !== null && !(r.variation === 'constante')) {
      o.push('<line class="sr__lim" x1="' + g + '" x2="' + (W - d) + '" y1="' + Y(lim).toFixed(1) + '" y2="' + Y(lim).toFixed(1) + '"/>')
      o.push('<text class="sr__lim-t" x="' + (W - d - 4) + '" y="' + (Y(lim) - 6).toFixed(1) + '">limite ℓ</text>')
    }
    if (S !== null) {
      o.push('<line class="sr__seuil" x1="' + g + '" x2="' + (W - d) + '" y1="' + Y(S).toFixed(1) + '" y2="' + Y(S).toFixed(1) + '"/>')
      o.push('<text class="sr__seuil-t" x="' + (g + 6) + '" y="' + (Y(S) + (r.seuilRes.monter ? -6 : 14)).toFixed(1) + '">seuil</text>')
    }
    var ns = r.seuilRes && r.seuilRes.trouve ? r.seuilRes.n : -1
    for (n = 0; n <= N; n++) {
      if (!isFinite(r.termes[n])) continue
      o.push('<circle class="sr__pt' + (n === ns ? ' sr__pt--seuil' : '') + '" cx="' + X(n).toFixed(1) + '" cy="' + Y(r.termes[n]).toFixed(1) + '" r="' + (n === ns ? 6 : 4.2) + '"/>')
    }
    o.push('</svg>')
    return o.join('')
  }
  function descriptionGraphique(r) {
    return 'Nuage des ' + r.termes.length + ' premiers termes de la suite, de u0 = ' + texteBrut(fracTexte(r.u0.f)) + ' à u' + (r.termes.length - 1) + ' ' + (approche(r.termes[r.termes.length - 1]) ? '≈ ' : '= ') + texteBrut(fmt(r.termes[r.termes.length - 1])) + ' ; la suite ' + texteBrut(r.limite.texte) + '.'
  }

  // ---------- Rendu ----------
  function resultatHtml(r, largeur) {
    if (r.erreur) return '<p class="sr__erreur">' + e(r.erreur) + '</p>'
    var o = []
    o.push('<p class="sr__nature">' + r.nature + '</p>')
    o.push('<p class="sr__formule">' + r.formule + '</p>')
    if (r.etapes.length) o.push('<ul class="sr__etapes">' + r.etapes.map(function (x) { return '<li>' + x + '</li>' }).join('') + '</ul>')
    o.push('<dl class="sr__faits"><div><dt>Variations</dt><dd>' + r.variation + '</dd></div><div><dt>Limite</dt><dd>La suite ' + r.limite.texte + '.</dd></div></dl>')
    if (r.seuilRes) {
      var sr = r.seuilRes
      o.push('<div class="sr__seuil-res' + (sr.trouve ? '' : ' is-jamais') + '">' + (sr.trouve
        ? '<p><strong>Seuil atteint au rang <i>n</i> = ' + sr.n + '</strong> : ' + U(sr.n) + ' ' + (approche(sr.valeur) ? '≈' : '=') + ' ' + fmt(sr.valeur) + ' ' + (sr.monter ? '⩾' : '⩽') + ' ' + fmt(sr.S) + (sr.n > 0 ? ', alors que ' + U(sr.n - 1) + ' ' + (sr.monter ? '&lt;' : '&gt;') + ' ' + fmt(sr.S) : '') + '.</p>'
        : '<p><strong>Seuil jamais atteint</strong> : ' + sr.pourquoi + '.</p>') + '</div>')
      if (sr.trouve) o.push('<p class="sr__py-titre">Le programme Python du seuil (il affiche ' + sr.n + ')</p><pre class="sr__py"><code>' + e(r.python) + '</code></pre>')
    }
    o.push('<figure class="sr__graph">' + graphique(r, largeur) + '<figcaption>Les ' + r.termes.length + ' premiers termes' + (r.limite.type === 'finie' && r.variation !== 'constante' ? ' ; en rouge, la limite ℓ' : '') + (r.seuilRes ? ' ; en orange, le seuil' + (r.seuilRes.trouve && r.seuilRes.n < r.termes.length ? ', le premier terme qui l’atteint en vert' : '') : '') + '.</figcaption></figure>')
    o.push('<div class="sr__table-zone" tabindex="0" role="region" aria-label="Tableau des termes"><table class="sr__table"><thead><tr><th scope="col"><i>n</i></th><th scope="col">' + UN_ + '</th></tr></thead><tbody>' +
      r.termes.map(function (v, n) {
        var marque = r.seuilRes && r.seuilRes.trouve && r.seuilRes.n === n
        return '<tr' + (marque ? ' class="is-seuil"' : '') + '><td>' + n + '</td><td>' + (approche(v) ? '≈ ' : '') + fmt(v) + '</td></tr>'
      }).join('') + '</tbody></table></div>')
    return o.join('')
  }
  function resultatTxt(r) {
    if (r.erreur) return r.erreur
    var t = texteBrut(r.nature + '. ' + r.formule + '. La suite ' + r.limite.texte + '.')
    if (r.seuilRes) t += r.seuilRes.trouve ? ' Seuil atteint au rang ' + r.seuilRes.n + '.' : ' Seuil jamais atteint.'
    return t
  }

  var api = { EXEMPLES: EXEMPLES, construire: construire, resultatHtml: resultatHtml, resultatTxt: resultatTxt, lire: lire, fracTexte: fracTexte }
  if (typeof window !== 'undefined') window.OTSuite = api
  if (typeof document === 'undefined') return

  // ---------- Page ----------
  var s = document.querySelector('[data-outil="suite-recurrente"]')
  if (!s) return
  var champs = {}
  ;['u0', 'a', 'b', 'seuil', 'nb'].forEach(function (k) { champs[k] = s.querySelector('[data-sr-champ="' + k + '"]') })
  var zone = s.querySelector('[data-sr-resultat]'), annonce = s.querySelector('[data-sr-annonce]')
  var minuterie = null, larg = 0
  function maj() {
    var r = construire(champs.u0.value, champs.a.value, champs.b.value, champs.seuil.value, champs.nb.value)
    Object.keys(champs).forEach(function (k) { champs[k].classList.toggle('is-faux', !!(r.faux && r.faux[k])) })
    larg = zone.clientWidth
    zone.innerHTML = resultatHtml(r, larg)
    s.classList.toggle('is-vide', !!r.erreur)
    clearTimeout(minuterie)
    minuterie = setTimeout(function () { annonce.textContent = resultatTxt(r) }, 600)
  }
  s.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-sr-exemple]')
    if (!b) return
    var x = EXEMPLES[Number(b.getAttribute('data-sr-exemple'))]
    champs.u0.value = x[1]; champs.a.value = x[2]; champs.b.value = x[3]; champs.seuil.value = x[4]; champs.nb.value = x[5]
    ;[].forEach.call(s.querySelectorAll('[data-sr-exemple]'), function (y) { y.setAttribute('aria-pressed', y === b ? 'true' : 'false') })
    maj()
  })
  Object.keys(champs).forEach(function (k) {
    champs[k].addEventListener('input', function () {
      ;[].forEach.call(s.querySelectorAll('[data-sr-exemple]'), function (y) { y.setAttribute('aria-pressed', 'false') })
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
