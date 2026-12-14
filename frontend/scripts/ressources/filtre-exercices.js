/* Exercices corrigés : filtre par classe et recherche d'une méthode
 * (page /ressources-gratuites/exercices-corriges/).
 * Sans JavaScript, le bloc reste masqué et toutes les cartes restent visibles.
 * L'index est dans la page (#ex-index) : pour chaque page d'exercices, sa
 * classe, ses mots (titre, résumé, mots-clés, titres des exercices et des
 * questions) et ses exercices avec leur ancre. Une carte qui correspond à la
 * recherche annonce l'exercice trouvé et y mène directement. Rien trouvé : un
 * prof peut l'expliquer en cours particulier.
 * window.OTFiltreEx expose la recherche (contrôlée par filtre-exercices.test.mjs). */
(function () {
  'use strict'
  // Mots sans intérêt pour trouver une page (« exercice corrigé de … en pdf »).
  var VIDES = ' a au aux avec comment d de des du en et exercice exercices corrige corriges corrigee corrigees cours gratuit gratuits l la le les math maths mathematique mathematiques methode methodes niveau pdf pour sur un une '
  // Noms de classe ramenés à ceux de l'index (« première » ne doit pas trouver « nombres premiers »).
  var ALIAS = {
    '3eme': '3e', troisieme: '3e', '4eme': '4e', quatrieme: '4e', '5eme': '5e', cinquieme: '5e', '6eme': '6e', sixieme: '6e',
    tle: 'terminale', term: 'terminale', terminales: 'terminale', premiere: '1re', '1ere': '1re', seconde: '2de', '2nde': '2de'
  }
  // Terminaisons retirées : « factoriser », « factorisation » → « factoris ».
  var FINS = ['issements', 'issement', 'ations', 'ements', 'ement', 'ation', 'ites', 'ite', 'ees', 'er', 'ez', 'es', 'ee', 's', 'e']

  function norm(t) {
    return String(t || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase()
      .replace(/œ/g, 'oe').replace(/æ/g, 'ae').replace(/[^a-z0-9]+/g, ' ').trim()
  }
  function racine(m) {
    for (var i = 0; i < FINS.length; i++) {
      var f = FINS[i]
      if (m.length - f.length >= 4 && m.slice(-f.length) === f) return m.slice(0, -f.length)
    }
    return m
  }
  function mots(q) {
    return norm(q).split(' ').filter(function (m) { return m && VIDES.indexOf(' ' + m + ' ') < 0 })
      .map(function (m) { return racine(ALIAS[m] || m) })
  }
  // Distance d'édition au plus 1 (une lettre en trop, en moins ou changée).
  function proche(a, b) {
    if (Math.abs(a.length - b.length) > 1) return false
    var i = 0, j = 0, d = 0
    while (i < a.length && j < b.length) {
      if (a[i] === b[j]) { i++; j++; continue }
      if (++d > 1) return false
      if (a.length > b.length) i++
      else if (a.length < b.length) j++
      else { i++; j++ }
    }
    return d + (a.length - i) + (b.length - j) <= 1
  }
  // Un mot cherché est dans un texte : début d'un de ses mots, ou à une faute
  // de frappe près pour les mots de 5 lettres et plus (« pythagor », « pithagor »).
  function trouve(m, t) {
    if (t.k.indexOf(' ' + m) > -1) return true
    if (m.length < 5) return false
    for (var k = 0; k < t.w.length; k++) {
      var w = t.w[k]
      if (proche(m, w.slice(0, m.length)) || proche(m, w.slice(0, m.length + 1)) || proche(m, w.slice(0, m.length - 1))) return true
    }
    return false
  }
  function texte(s) {
    var k = norm(s)
    return { k: ' ' + k + ' ', w: k.split(' ') }
  }
  // index brut (JSON de la page) → index de recherche. Une page : ses mots et
  // ceux de tous ses exercices ; un exercice : son titre, ses mots et la classe.
  function preparer(brut) {
    return brut.map(function (p) {
      var exos = p.x.map(function (x) { return x[1] + ' ' + x[2] })
      return {
        slug: p.slug, s: p.s, page: texte(p.k + ' ' + exos.join(' ')),
        x: p.x.map(function (x, i) { return { id: x[0], t: x[1], m: texte(exos[i] + ' ' + (p.c || '')) } })
      }
    })
  }
  // Pour chaque page : dans la classe choisie ? trouvée par la recherche ?
  // Exercices trouvés (seulement s'ils ne le sont pas tous).
  function chercher(index, q, classe) {
    var m = mots(q)
    return index.map(function (p) {
      var dedans = m.every(function (w) { return trouve(w, p.page) })
      var exos = m.length && dedans ? p.x.filter(function (x) { return m.every(function (w) { return trouve(w, x.m) }) }) : []
      if (exos.length === p.x.length) exos = []
      // p.s : la classe de la page, ou la liste de ses niveaux (exercices du supérieur).
      var dansClasse = !classe || (Array.isArray(p.s) ? p.s.indexOf(classe) >= 0 : p.s === classe)
      return { slug: p.slug, classe: dansClasse, trouvee: dedans, exos: exos }
    })
  }

  window.OTFiltreEx = { norm: norm, racine: racine, mots: mots, proche: proche, preparer: preparer, chercher: chercher }
  if (typeof document === 'undefined') return
  // Le script est avant les cartes dans la page : on attend qu'elles soient lues.
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer)
  else demarrer()

  function demarrer() {
    var z = document.querySelector('[data-ex-filtre]')
    var source = document.getElementById('ex-index')
    if (!z || !source) return
    var index = preparer(JSON.parse(source.textContent))
    var champ = z.querySelector('input')
    var puces = z.querySelectorAll('[data-classe]')
    var etat = z.querySelector('[data-ex-etat]')
    var vide = document.querySelector('[data-ex-vide]')
    var cartes = {}
    document.querySelectorAll('.fm-card[data-ex]').forEach(function (a) {
      cartes[a.getAttribute('data-ex')] = { a: a, href: a.getAttribute('href'), ligne: a.querySelector('.ex-trouve') }
    })
    var classe = ''
    var nomsClasses = {}
    puces.forEach(function (b) { nomsClasses[b.getAttribute('data-classe')] = b.getAttribute('data-nom') || b.textContent.trim() })

    function pluriel(n, un, plusieurs) { return n + ' ' + (n > 1 ? plusieurs : un) }

    function appliquer(majAdresse) {
      var q = champ.value.trim()
      var res = chercher(index, q, classe)
      var actif = mots(q).length > 0
      var vues = 0, ailleurs = 0, nbExos = 0
      res.forEach(function (r) {
        var c = cartes[r.slug]
        if (!c) return
        var montre = r.classe && (!actif || r.trouvee)
        if (actif && r.trouvee && !r.classe) ailleurs++
        c.a.hidden = !montre
        if (montre) vues++
        if (montre && r.exos.length) {
          nbExos += r.exos.length
          c.a.setAttribute('href', c.href + '#' + r.exos[0].id)
          c.ligne.textContent = r.exos[0].t + (r.exos.length > 1 ? ' (et ' + pluriel(r.exos.length - 1, 'autre exercice', 'autres exercices') + ')' : '')
          c.ligne.hidden = false
        } else {
          c.a.setAttribute('href', c.href)
          c.ligne.textContent = ''
          c.ligne.hidden = true
        }
      })
      // Section vide masquée ; section réduite à une carte : la carte s'étale,
      // comme dans une section qui n'en a qu'une (ex-seule, formulaires.css).
      document.querySelectorAll('.fm-hub--exercices .fm-section').forEach(function (s) {
        var n = s.querySelectorAll('.fm-card[data-ex]:not([hidden])').length
        s.hidden = !n
        s.classList.toggle('ex-seule', n === 1)
      })
      puces.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-classe') === classe)) })

      var dans = classe ? ' en ' + nomsClasses[classe] : ''
      // Rien trouvé : l'encadré « un prof » s'affiche ; la ligne d'état, masquée à
      // l'écran, l'annonce aux lecteurs d'écran.
      etat.classList.toggle('rg-visually-hidden', !vues)
      if (!vues) {
        etat.textContent = 'Pas encore d’exercice corrigé sur « ' + q + ' »' + dans + '. ' + (z.getAttribute('data-prof') || 'Un prof') + ' peut te l’expliquer en cours particulier.'
        vide.hidden = false
        vide.querySelector('[data-ex-terme]').textContent = '« ' + q + ' »' + dans
        var tout = vide.querySelector('[data-ex-tout]')
        // « toutes les classes », ou « toutes les matières » (études supérieures) : nom de la première puce.
        tout.textContent = ailleurs ? 'Voir dans ' + (nomsClasses[''] || 'toutes les classes') + ' (' + pluriel(ailleurs, 'page', 'pages') + ')' : 'Voir tous les exercices'
        tout.setAttribute('data-ex-tout', ailleurs ? 'classes' : 'tout')
      } else {
        vide.hidden = true
        etat.textContent = actif
          ? (nbExos ? pluriel(nbExos, 'exercice trouvé', 'exercices trouvés') + ' dans ' + pluriel(vues, 'page', 'pages') : pluriel(vues, 'page trouvée', 'pages trouvées')) + ' pour « ' + q + ' »' + dans
          : (classe ? pluriel(vues, 'page d’exercices', 'pages d’exercices') + dans : '')
      }
      if (majAdresse && window.history && history.replaceState) {
        var p = new URLSearchParams()
        if (classe) p.set('classe', classe)
        if (q) p.set('q', q)
        var s = p.toString()
        history.replaceState(null, '', location.pathname + (s ? '?' + s : '') + location.hash)
      }
    }

    // État de départ : ?classe=3e&q=factoriser (lien partagé, retour arrière).
    var depart = new URLSearchParams(location.search)
    if (depart.get('classe') && nomsClasses[depart.get('classe')] !== undefined) classe = depart.get('classe')
    if (depart.get('q')) champ.value = depart.get('q').slice(0, 80)
    z.hidden = false

    var minuteur
    champ.addEventListener('input', function () { clearTimeout(minuteur); minuteur = setTimeout(function () { appliquer(true) }, 150) })
    champ.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && champ.value) { ev.preventDefault(); champ.value = ''; appliquer(true) }
      if (ev.key === 'Enter') {
        ev.preventDefault()
        var premiere = document.querySelector('.fm-card[data-ex]:not([hidden])')
        if (premiere && mots(champ.value).length) premiere.focus()
      }
    })
    puces.forEach(function (b) {
      b.addEventListener('click', function () { classe = b.getAttribute('data-classe'); appliquer(true) })
    })
    vide.querySelector('[data-ex-tout]').addEventListener('click', function (ev) {
      if (ev.currentTarget.getAttribute('data-ex-tout') === 'classes') classe = ''
      else { classe = ''; champ.value = '' }
      appliquer(true)
      champ.focus()
    })
    appliquer(false)
  }
})()
