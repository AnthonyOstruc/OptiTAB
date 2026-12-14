// Gabarits HTML des ressources gratuites. Pages statiques complètes : texte,
// formules et figures sont dans le HTML (lisibles par Google et les IA).
import { titreDePage } from './titres.mjs'
// Matières et niveaux des cours particuliers : même liste que la page /cours-particuliers.
import { coursMatieresEnTexte, coursPortee } from '../../src/config/vitrineCoursParticuliers.js'
// Présentation d'OptiTAB : même phrase que le pied de page du site (source unique).
import { vitrineFooter } from '../../src/config/vitrineContent.js'

export const SITE = 'https://www.optitab.net'
export const RACINE = '/ressources-gratuites/'

const ESC = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }
export const e = (t) => String(t ?? '').replace(/[&<>"']/g, (c) => ESC[c])

// ---------- Adresses ----------
export const urlClasse = (classe) => `${RACINE}${classe.matiere?.slug || 'maths'}/${classe.slug}/`
export const urlCours = (ch) => `${urlClasse(ch.classe)}${ch.slug}/`
export const urlFiche = (ch) => `${urlCours(ch)}fiche/`
export const urlExercices = (ch) => `${urlCours(ch)}exercices/`
export const urlMarkdown = (ch) => `${urlCours(ch)}index.md`
export const absolu = (chemin) => SITE + chemin

// ---------- Icônes (traits, 24 px) ----------
const ICONES = {
  cours: '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
  exercices: '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
  fleche: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  prof: '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
  check: '<path d="m5 12 5 5L20 7"/>',
  imprimer: '<path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 14h12v7H6z"/>',
  compte: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="10" r="3"/><path d="M6.2 18.7a6.8 6.8 0 0 1 11.6 0"/>',
  // Rubriques de l'accueil des ressources
  formule: '<path d="M18 4H6l6 8-6 8h12"/>',
  table: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9.5h18M3 14.5h18M9 4v16M15 4v16"/>',
  calcul: '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M8.5 6.5h7v3h-7z"/><path d="M8.5 13.5h.01M12 13.5h.01M15.5 13.5h.01M8.5 17.5h.01M12 17.5h.01M15.5 17.5h.01"/>',
  operation: '<path d="M7 3.5v7M3.5 7h7M14 7h6.5M4.5 15.5l5 5M9.5 15.5l-5 5M14 18h6.5"/><path d="M17.25 15.25h.01M17.25 20.75h.01"/>',
  physique: '<path d="M9 3h6M10 3v6.5L4.6 18.4A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.4-2.6L14 9.5V3"/><path d="M7.5 15h9"/>',
  chevron: '<path d="m6 9 6 6 6-6"/>',
  calendrier: '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>'
}
const icone = (nom, cls = 'rg-ico') => `<svg class="${cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">${ICONES[nom]}</svg>`

// ---------- En-tête et pied de page ----------
// Même en-tête que les pages du site (components/vitrine/VitrineHeader.vue) :
// le logo, « Cours particuliers », « Se connecter » et « S’abonner ». Les autres
// pages sont dans le pied de page. Sous 1024 px : le logo et les deux boutons.
function entete() {
  return `<header class="rg-header">
  <div class="rg-wrap rg-header__inner">
    <a href="/" class="rg-brand" aria-label="OptiTAB, cours en ligne — accueil" data-track="nav" data-nav-name="home" data-nav-location="header_ressources"><img src="/logo-optitab.png" alt="OptiTAB" width="132" height="43"></a>
    <!-- En-tête réduit à « Se connecter » et « S'abonner » (choix du propriétaire, 30/11) :
         l'action mise en avant est l'abonnement ; les cours particuliers sont dans le pied de page. -->
    <div class="rg-header__actions">
      <a href="/?compte=connexion" class="rg-login" aria-label="Se connecter" data-cta-name="login" data-cta-location="header_ressources">${icone('compte', 'rg-login__ico')}<span class="rg-login__texte">Se connecter</span></a>
      <a href="/tarifs" class="rg-btn rg-btn--primary rg-btn--sm rg-header__cta" data-cta-name="pricing" data-cta-location="header_ressources">S’abonner</a>
    </div>
  </div>
</header>`
}

// Colonnes : exercices corrigés par classe, fiches de physique-chimie, outils
// gratuits, OptiTAB. Les cours gratuits (maths, physique-chimie) sont retirés depuis le 07/12/2026.
// catalogue.exercicesCorriges = donneesAccueil().exercices (rempli par generer.mjs).
const FICHES_PC_PIED = [
  ['formules-physique-chimie-brevet', 'Formules du brevet'],
  ['formules-de-mecanique', 'Formules de mécanique'],
  ['lois-de-l-electricite', 'Lois de l’électricité'],
  ['quantite-de-matiere-concentration', 'Quantité de matière'],
  ['tableau-periodique', 'Tableau périodique'],
  ['unites-si-constantes-physiques', 'Unités SI et constantes']
]

function pied(catalogue) {
  const exos = catalogue.exercicesCorriges
  const colonnes = (exos?.classes.length
    ? `<div class="rg-footer__col"><p class="rg-footer__title">Exercices corrigés</p><ul>${exos.classes.map((c) => `<li><a href="${c.url}">Maths ${e(/^\d/.test(c.cle) ? c.cle : c.titre)}</a></li>`).join('')}<li><a href="${exos.url}">Tous les exercices</a></li></ul></div>`
    : '') + `<div class="rg-footer__col"><p class="rg-footer__title">Physique-chimie</p><ul><li><a href="${RACINE}exercices-corriges-physique-chimie/">Exercices corrigés</a></li>${FICHES_PC_PIED.map(([slug, texte]) => `<li><a href="${RACINE}physique-chimie/${slug}/">${texte}</a></li>`).join('')}<li><a href="${RACINE}physique-chimie/">Toutes les fiches</a></li></ul></div>`
  return `<footer class="rg-footer">
  <div class="rg-wrap rg-footer__grid">
    <div class="rg-footer__brand">
      <img src="/logo-optitab.png" alt="OptiTAB" width="132" height="43" loading="lazy">
      <p>${e(vitrineFooter.accroche)} Et des profs disponibles en cours particuliers.</p>
      <p class="rg-footer__contact"><a href="mailto:contact@optitab.net">contact@optitab.net</a> · <a href="https://wa.me/33764040251" rel="noopener">WhatsApp 07 64 04 02 51</a></p>
    </div>
    ${colonnes}
    <div class="rg-footer__col"><p class="rg-footer__title">Outils gratuits</p><ul>
      <li><a href="${RACINE}formulaires/">Formulaires de maths</a></li>
      <li><a href="${RACINE}tables/">Tables de maths</a></li>
      <li><a href="${RACINE}methodes/">Méthodes de calcul</a></li>
      <li><a href="${RACINE}operations/">Poser les opérations</a></li>
      <li><a href="${RACINE}fiches-a-imprimer/">Fiches à imprimer</a></li>
      <li><a href="${RACINE}bac/">Sujets de bac corrigés</a></li>
      <li><a href="${RACINE}maternelle/">Maths en maternelle</a></li>
    </ul></div>
    <div class="rg-footer__col"><p class="rg-footer__title">OptiTAB</p><ul>
      <li><a href="/cours-particuliers">Cours particuliers</a></li>
      <li><a href="/tarifs">Tarifs</a></li>
      <li><a href="/about">À propos</a></li>
      <li><a href="/blog">Blog</a></li>
      <li><a href="/contact">Contact</a></li>
    </ul></div>
  </div>
  <div class="rg-wrap rg-footer__legal">
    <span>© ${new Date().getFullYear()} OptiTAB</span>
    <a href="/legal">Mentions légales</a><a href="/confidentialite">Confidentialité</a><a href="/cookies">Cookies</a><a href="/cgu">CGU</a><a href="/cgv">CGV</a>
  </div>
</footer>`
}

// ---------- Squelette ----------
export function gabarit({ titre, description, chemin, contenu, catalogue, ctx, jsonld = [], image, type = 'website', markdown, motsCles, meta = '' }) {
  const canonique = absolu(chemin)
  const titrePage = titreDePage(titre)
  // Image de partage 1200 × 630 (la même que la vitrine) quand la page n'en a pas.
  const img = image || `${SITE}/og/optitab.png`
  return `<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>${e(titrePage)}</title>
<meta name="description" content="${e(description)}">
<link rel="canonical" href="${canonique}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">
${motsCles ? `<meta name="keywords" content="${e(motsCles)}">\n` : ''}<meta name="theme-color" content="#1b3c8e">
<meta name="color-scheme" content="light">
<meta property="og:site_name" content="OptiTAB">
<meta property="og:locale" content="fr_FR">
<meta property="og:type" content="${type}">
<meta property="og:title" content="${e(titre)}">
<meta property="og:description" content="${e(description)}">
<meta property="og:url" content="${canonique}">
<meta property="og:image" content="${e(img)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${e(titre)}">
<meta name="twitter:description" content="${e(description)}">
<meta name="twitter:image" content="${e(img)}">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/favicon-192.png">
${markdown ? `<link rel="alternate" type="text/markdown" href="${markdown}" title="Version texte (Markdown)">\n` : ''}<link rel="preload" href="/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/montserrat.css">
<link rel="stylesheet" href="${ctx.css}">
${meta}${ctx.suivi || ''}
${jsonld.map((j) => `<script type="application/ld+json">${JSON.stringify(j).replace(/</g, '\\u003c')}</script>`).join('\n')}
</head>
<body class="rg">
${ctx.suiviCorps || ''}
<a class="rg-skip" href="#contenu">Aller au contenu</a>
${entete()}
<main id="contenu">
${contenu}
</main>
${pied(catalogue)}
${BANDEAU_COOKIES}
<script>${SCRIPT}${SCRIPT_COOKIES}</script>
</body>
</html>
`
}

// Bandeau des cookies : même texte, même enregistrement (clé, durée de 6 mois,
// cookie + stockage local) et mêmes événements que le bandeau de l'application
// (components/common/CookieConsent.vue). Un choix fait ici vaut pour tout le site.
const BANDEAU_COOKIES = `<section class="rg-cookies" id="rg-cookies" role="dialog" aria-label="Gestion des cookies" hidden>
  <div class="rg-cookies__text"><strong>Votre vie privée compte.</strong>
    <p>OptiTAB utilise des cookies essentiels pour le fonctionnement du site et des cookies de statistiques et marketing/publicité pour mesurer l’audience et personnaliser nos campagnes. Vous pouvez accepter, refuser ou personnaliser votre choix. <a href="/cookies">En savoir plus</a>.</p>
    <div class="rg-cookies__choix" hidden>
      <label><input type="checkbox" data-consent="analytics"> Statistiques (Google Analytics, Microsoft Clarity)</label>
      <label><input type="checkbox" data-consent="marketing"> Publicité (Google Ads, Meta, TikTok)</label>
    </div>
  </div>
  <div class="rg-cookies__actions">
    <button type="button" class="rg-btn rg-btn--primary rg-btn--sm" data-cookies="tout">Tout accepter</button>
    <button type="button" class="rg-btn rg-btn--ghost rg-btn--sm" data-cookies="rien">Tout refuser</button>
    <button type="button" class="rg-btn rg-btn--ghost rg-btn--sm" data-cookies="choix">Personnaliser</button>
  </div>
</section>`

const SCRIPT_COOKIES = `(function(){var K='optitab_cookie_consent_v1',b=document.getElementById('rg-cookies');if(!b)return;
function lire(){var s=null;try{s=JSON.parse(localStorage.getItem(K))}catch(e){}if(!s){var m=document.cookie.match(/(?:^|; )optitab_cookie_consent_v1=([^;]*)/);if(m){try{s=JSON.parse(decodeURIComponent(m[1]))}catch(e){}}}return s&&s.expiresAt&&s.expiresAt>Date.now()?s:null}
if(lire())return;b.hidden=false;
function enregistrer(a,m){var d=new Date(),f=new Date(d);f.setMonth(f.getMonth()+6);var p={analytics:a?'granted':'denied',marketing:m?'granted':'denied',updatedAt:d.toISOString(),expiresAt:f.getTime()},t=JSON.stringify(p);try{localStorage.setItem(K,t)}catch(e){}
document.cookie=K+'='+encodeURIComponent(t)+'; expires='+f.toUTCString()+'; path=/; SameSite=Lax'+(location.protocol==='https:'?'; Secure':'');
window.dataLayer=window.dataLayer||[];var g=window.gtag||function(){dataLayer.push(arguments)};window.gtag=g;
g('consent','update',{analytics_storage:p.analytics,ad_storage:p.marketing,ad_user_data:p.marketing,ad_personalization:p.marketing});
dataLayer.push({event:'optitab_consent_updated',analytics_consent:p.analytics,marketing_consent:p.marketing});if(m)dataLayer.push({event:'optitab_marketing_consent_granted',marketing_consent:p.marketing});if((a||m)&&window.optitabChargerGtm)window.optitabChargerGtm();b.hidden=true}
var choix=b.querySelector('.rg-cookies__choix'),perso=b.querySelector('[data-cookies="choix"]');
b.querySelector('[data-cookies="tout"]').addEventListener('click',function(){enregistrer(true,true)});
b.querySelector('[data-cookies="rien"]').addEventListener('click',function(){enregistrer(false,false)});
perso.addEventListener('click',function(){if(choix.hidden){choix.hidden=false;perso.textContent='Enregistrer'}else{enregistrer(b.querySelector('[data-consent="analytics"]').checked,b.querySelector('[data-consent="marketing"]').checked)}})})();`

// Impression avec les corrections ouvertes.
const SCRIPT = `(function(){var p=document.querySelector('[data-imprimer]');if(p){p.addEventListener('click',function(){window.print()})}window.addEventListener('beforeprint',function(){document.querySelectorAll('details').forEach(function(d){d.setAttribute('data-ferme',d.open?'':'1');d.open=true})});window.addEventListener('afterprint',function(){document.querySelectorAll('details[data-ferme="1"]').forEach(function(d){d.open=false})})})();`

// ---------- Recherche (accueil des ressources) ----------
// L'index (recherche.json : chapitres, formulaires, tables, méthodes…) n'est
// chargé qu'au premier usage de la case. Sans JavaScript, la case est masquée.
const SCRIPT_RECHERCHE = `(function(){var z=document.querySelector('[data-recherche]');if(!z)return;z.hidden=false;
var i=z.querySelector('input'),r=z.querySelector('.rg-search__res'),et=document.getElementById('rg-search-etat'),idx=null,att=null;
function n(t){return ' '+String(t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim()+' '}
function charger(){if(!att){att=fetch(z.getAttribute('data-recherche')||'/ressources-gratuites/recherche.json').then(function(x){return x.json()}).then(function(d){idx=d.map(function(e){return {t:e[0],s:e[1],u:e[2],k:n(e[0]+' '+e[1]+' '+(e[3]||''))}});return idx}).catch(function(){att=null;return []})}return att}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function montrer(){var q=n(i.value).trim();if(q.length<2){r.hidden=true;r.innerHTML='';et.textContent='';return}
charger().then(function(d){var m=q.split(' ').filter(function(w){return w.length>1}).map(function(w){return w.length>5?w.slice(0,5):w});if(!m.length)m=[q];var s=function(e){var t=n(e.t);return (t.indexOf(' '+q)>-1?6:0)+(e.k.indexOf(' '+q)>-1?3:0)+m.filter(function(w){return t.indexOf(' '+w)>-1}).length},res=d.filter(function(e){return m.every(function(w){return e.k.indexOf(' '+w)>-1})});res.sort(function(a,b){return s(b)-s(a)});res=res.slice(0,8);
r.innerHTML=res.length?res.map(function(e){return '<li><a href="'+e.u+'"><strong>'+esc(e.t)+'</strong><span>'+esc(e.s)+'</span></a></li>'}).join(''):'<li class="rg-search__vide">'+esc(z.getAttribute('data-vide')||'Aucun résultat. Essaie un autre mot, ou choisis ta classe ci-dessous.')+'</li>';
r.hidden=false;et.textContent=res.length?res.length+' résultat'+(res.length>1?'s':''):'Aucun résultat'})}
var tm;i.addEventListener('focus',charger);i.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(montrer,120)});
i.addEventListener('keydown',function(ev){if(ev.key==='Escape'){i.value='';montrer()}if(ev.key==='Enter'){var a=r.querySelector('a');if(a){ev.preventDefault();location.href=a.href}}})})();`

// Case de recherche réutilisable (accueil des ressources, blog) : `index` = fichier
// JSON chargé au premier usage, `vide` = message quand rien ne correspond.
export function blocRecherche({ index = '', libelle = 'Rechercher une leçon, un chapitre ou une formule', placeholder = 'Fractions, Pythagore, dérivée…', vide = '' } = {}) {
  return `<div class="rg-search" data-recherche${index ? `="${index}"` : ''}${vide ? ` data-vide="${e(vide)}"` : ''} hidden>
        <label class="rg-search__box">
          <span class="rg-visually-hidden">${e(libelle)}</span>
          <svg class="rg-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg>
          <input type="search" placeholder="${e(placeholder)}" autocomplete="off" enterkeyhint="search" aria-controls="rg-search-res" aria-describedby="rg-search-etat">
        </label>
        <p class="rg-visually-hidden" id="rg-search-etat" aria-live="polite"></p>
        <ul class="rg-search__res" id="rg-search-res" hidden></ul>
      </div>
      <script>${SCRIPT_RECHERCHE}</script>`
}

const RECHERCHE = `<div class="rg-search" data-recherche hidden>
        <label class="rg-search__box">
          <span class="rg-visually-hidden">Rechercher un exercice, une formule ou une méthode</span>
          <svg class="rg-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg>
          <input type="search" placeholder="Pythagore, factoriser, PGCD…" autocomplete="off" enterkeyhint="search" aria-controls="rg-search-res" aria-describedby="rg-search-etat">
        </label>
        <p class="rg-visually-hidden" id="rg-search-etat" aria-live="polite"></p>
        <ul class="rg-search__res" id="rg-search-res" hidden></ul>
      </div>
      <script>${SCRIPT_RECHERCHE}</script>`

// ---------- Blocs communs ----------
export function filAriane(etapes) {
  return `<nav class="rg-crumbs" aria-label="Fil d’Ariane"><ol>${etapes.map(([texte, href], i) => (
    i === etapes.length - 1 ? `<li aria-current="page">${e(texte)}</li>` : `<li><a href="${href}">${e(texte)}</a></li>`
  )).join('')}</ol></nav>`
}

// Ligne d'aide (cours particuliers) à gauche du bouton Imprimer : visible dès
// l'arrivée, sans gêner la lecture (fiches de physique-chimie, exercices corrigés).
export function ligneAide(question, lieu) {
  return `<a class="rg-aide" href="/cours-particuliers" data-cta-name="tutoring" data-cta-location="${lieu}">${icone('prof')}<span>${question} <strong>Un prof t’explique en cours particulier</strong></span>${icone('fleche')}</a>`
}

// Encadré « cours particuliers » placé au milieu d'une longue page (physique-chimie).
export function encartProf({ titre, texte, lieu }) {
  return `<aside class="rg-encart" aria-label="Cours particuliers">
  <span class="rg-encart__ico">${icone('prof')}</span>
  <div class="rg-encart__texte"><p class="rg-encart__titre">${e(titre).replace(/(\S+-\S+)/g, '<span class="rg-insecable">$1</span>')}</p><p>${e(texte)}</p></div>
  <a class="rg-btn rg-btn--green rg-btn--sm" href="/cours-particuliers" data-cta-name="tutoring" data-cta-location="${lieu}">Réserver un cours ${icone('fleche')}</a>
</aside>`
}

// Encadrés de fin de page : l'abonnement et les cours particuliers.
export function appelsAction(lieu) {
  return `<section class="rg-ctas" aria-label="Aller plus loin">
  <div class="rg-cta rg-cta--plateforme">
    <p class="rg-cta__kicker">Plateforme <span class="marque">OptiTAB</span></p>
    <h2 class="rg-cta__title">S’entraîner jusqu’à maîtriser</h2>
    <p>Tous les exercices corrigés pas à pas, le suivi de tes progrès et des révisions guidées.</p>
    <a class="rg-btn rg-btn--primary" href="/tarifs" data-cta-name="pricing" data-cta-location="${lieu}">Découvrir l’abonnement ${icone('fleche')}</a>
  </div>
  <div class="rg-cta rg-cta--prof">
    <p class="rg-cta__kicker">${icone('prof')} Cours particuliers</p>
    <h2 class="rg-cta__title">Un prof de maths, en ligne</h2>
    <p>Des séances individuelles en ligne en ${coursMatieresEnTexte}, ${coursPortee}, avec un professeur expérimenté.</p>
    <a class="rg-btn rg-btn--green" href="/cours-particuliers" data-cta-name="tutoring" data-cta-location="${lieu}">Réserver un cours particulier ${icone('fleche')}</a>
  </div>
</section>`
}

// ---------- Accueil des ressources ----------
// Refait le 11/12/2026 (consigne du propriétaire : « pas trop dense, meilleure pour le
// SEO et les IA, les choses importantes visibles, une page professionnelle »).
//   1. En-tête : titre, phrase d'introduction, recherche, atouts, date de mise à jour.
//   2. Toutes les rubriques : grandes cartes (exercices, formulaires, tables, méthodes),
//      puis petites cartes (opérations, fiches, bac, maternelle).
//   3. Choisir sa classe : une ligne par matière, une puce par classe.
//   4. Le détail : les thèmes de chaque classe, repliés (details/summary).
//   5. Cours particuliers, pages les plus recherchées, offres, questions fréquentes.
// Tous les liens sont dans le HTML (aucun ne dépend de JavaScript). Tout le contenu vient
// de donneesAccueil (formulaires.mjs) : une nouvelle page apparaît toute seule. Classes
// « ra- » propres à cette page (ressources.css).
// Atouts de l'en-tête (repris par la version texte, seo.mjs).
export const ATOUTS_ACCUEIL = ['Gratuit et sans inscription', 'Corrigés détaillés pas à pas', 'Conformes aux programmes officiels']

const pluriel = (n, un, plusieurs) => `${n} ${n > 1 ? plusieurs : un}`
const majuscule = (t) => t.charAt(0).toUpperCase() + t.slice(1)
// Mot composé jamais coupé au trait d'union (« physique-chimie »).
const insecable = (t) => e(t).replace(/(\S+-\S+)/g, '<span class="rg-insecable">$1</span>')

export function pageAccueil(faq, blocs) {
  const { exercices, exercicesPC: pc, maternelle } = blocs
  const principales = blocs.rubriques.filter((r) => r.principale)
  const autres = blocs.rubriques.filter((r) => !r.principale)
  const nomMatiere = (cle) => majuscule(blocs.matieres.find((m) => m.cle === cle)?.nomCourt || '')
  const croissant = (classes) => [...classes].sort((a, b) => a.rang - b.rang)
  const teinte = (matiere) => (matiere === 'physique-chimie' ? ' ra-pc' : '')

  // Grandes cartes : titre, ce qu'elles contiennent, nombre et classes (ou public : « prépa,
  // BUT, BTS, licence » pour les exercices du supérieur).
  const carte = (r) => `<li><a class="ra-carte${teinte(r.matiere)}" href="${r.url}">
        <span class="ra-carte__ico">${icone(r.icone)}</span>
        <span class="ra-carte__corps">
          <h3 class="ra-carte__titre">${insecable(r.titre)}</h3>
          <span class="ra-carte__texte">${e(r.texte)}</span>
          <span class="ra-carte__meta"><strong>${e(r.compte)}</strong>${r.public || r.etendue ? `<span>${e(majuscule(r.public || r.etendue))}</span>` : ''}</span>
        </span>
        ${icone('fleche', 'rg-ico ra-carte__fleche')}
      </a></li>`
  const petite = (r) => `<li><a class="ra-mini${teinte(r.matiere)}" href="${r.url}">
        <span class="ra-mini__ico">${icone(r.icone)}</span>
        <span class="ra-mini__corps"><h3 class="ra-mini__titre">${e(r.titre)}</h3><span class="ra-mini__meta">${e(r.compte)}</span></span>
      </a></li>`

  // Choisir sa classe : une ligne par matière (exercices corrigés) et la maternelle ;
  // les classes sont groupées par cycle (Primaire, Collège, Lycée, Supérieur).
  const classes = (bloc) => croissant(bloc.classes).map((c) => ({ texte: c.libelle, groupe: c.cycle, url: c.url }))
  const lignes = [
    exercices.classes.length && { id: 'maths', titre: nomMatiere('maths'), sous: 'Exercices corrigés', ico: 'formule', cache: exercices.titre, liens: classes(exercices) },
    pc.classes.length && { id: 'physique-chimie', titre: nomMatiere('physique-chimie'), sous: 'Exercices corrigés', ico: 'physique', cache: pc.titre, liens: classes(pc) },
    maternelle.sections.length && { id: 'maternelle', titre: 'Maternelle', sous: 'Activités illustrées', ico: 'cours', cache: maternelle.titre, liens: maternelle.sections.map((s) => ({ texte: s.titre, groupe: '', url: s.url })) }
  ].filter(Boolean)
  const groupes = (liens) => liens.reduce((g, x) => {
    if (g.length && g[g.length - 1].nom === x.groupe) g[g.length - 1].liens.push(x)
    else g.push({ nom: x.groupe, liens: [x] })
    return g
  }, [])
  const ligne = (l) => `<div class="ra-choix__ligne ra-choix__ligne--${l.id}">
        <div class="ra-choix__tete">
          <span class="ra-choix__ico">${icone(l.ico)}</span>
          <span><h3 class="ra-choix__matiere" id="ra-classe-${l.id}">${insecable(l.titre)}</h3><span class="ra-choix__sous">${e(l.sous)}</span></span>
        </div>
        <div class="ra-puces" role="group" aria-labelledby="ra-classe-${l.id}">
          ${groupes(l.liens).map((g) => `<div class="ra-groupe">${
            // Pas de nom de groupe quand il redit la classe (« Supérieur »).
            g.nom && !(g.liens.length === 1 && g.liens[0].texte === g.nom) ? `<span class="ra-groupe__nom">${e(g.nom)}</span>` : ''
          }<ul class="ra-groupe__liste">${g.liens.map((x) => `<li><a class="ra-puce" href="${x.url}"><span class="rg-visually-hidden">${e(l.cache)}, </span>${e(x.texte)}</a></li>`).join('')}</ul></div>`).join('\n          ')}
        </div>
      </div>`

  // Le détail : une colonne par matière, une classe par volet replié.
  const volets = (bloc, matiere) => {
    if (!bloc.classes.length) return ''
    const nom = nomMatiere(matiere)
    return `<div class="ra-detail__col${teinte(matiere)}">
        <div class="ra-detail__tete">
          <h3 class="ra-detail__matiere">${insecable(nom)}</h3>
          <a class="ra-lien" href="${bloc.url}">Tout voir<span class="rg-visually-hidden"> : ${e(bloc.titre.toLowerCase())}</span> ${icone('fleche')}</a>
        </div>
        <div class="ra-volets">
        ${croissant(bloc.classes).map((c) => `<details class="ra-volet" id="${matiere}-${c.cle}">
          <summary class="ra-volet__resume"><span class="ra-volet__classe">${e(c.libelle)}</span><span class="ra-volet__meta">${pluriel(c.pages.length, 'thème', 'thèmes')} · ${pluriel(c.n, 'exercice', 'exercices')}</span>${icone('chevron', 'rg-ico ra-volet__chevron')}</summary>
          <div class="ra-volet__corps">
            <ul class="ra-volet__themes">${c.pages.map((p) => `<li><a href="${p.url}">${e(p.titre)}</a></li>`).join('')}</ul>
            <a class="ra-lien" href="${c.url}">Les exercices de ${e(nom.toLowerCase())} ${e(c.en)} ${icone('fleche')}</a>
          </div>
        </details>`).join('\n        ')}
        </div>
      </div>`
  }

  return `<header class="ra-hero">
  <div class="rg-wrap ra-hero__inner">
    ${filAriane([['Accueil', '/'], ['Ressources gratuites', RACINE]])}
    <h1 class="ra-h1">${e(blocs.titreDebut)} <span class="ra-h1__suite">${insecable(blocs.titreSuite)}</span></h1>
    <p class="ra-lead">${insecable(blocs.chapo)}</p>
    ${RECHERCHE}
    <ul class="ra-atouts">
      ${ATOUTS_ACCUEIL.map((a) => `<li>${icone('check')}<span>${e(a)}</span></li>`).join('\n      ')}
    </ul>
    ${blocs.modifie ? `<p class="ra-maj">${icone('calendrier')}<span>Mis à jour le <time datetime="${blocs.modifie}">${e(blocs.modifieTexte)}</time></span></p>` : ''}
  </div>
</header>
<section class="ra-bande" aria-labelledby="ra-rubriques">
  <div class="rg-wrap">
    <h2 class="ra-titre" id="ra-rubriques">Toutes les rubriques</h2>
    <ul class="ra-cartes">
      ${principales.map(carte).join('\n      ')}
    </ul>
    ${autres.length ? `<p class="ra-sous-titre">Aussi en accès libre</p>
    <ul class="ra-minis">
      ${autres.map(petite).join('\n      ')}
    </ul>` : ''}
  </div>
</section>
${lignes.length ? `<div class="ra-bande ra-bande--douce">
  <div class="rg-wrap">
    <section aria-labelledby="ra-classes">
      <h2 class="ra-titre" id="ra-classes">Choisir sa classe</h2>
      <p class="ra-intro">Les exercices corrigés de ta classe, en un clic.</p>
      <div class="ra-choix">
      ${lignes.map(ligne).join('\n      ')}
      </div>
    </section>
    ${exercices.classes.length || pc.classes.length ? `<section class="ra-section--detail" aria-labelledby="ra-detail">
      <h2 class="ra-titre" id="ra-detail">Tous les exercices corrigés, thème par thème</h2>
      <p class="ra-intro">Ouvre une classe pour voir ses thèmes.</p>
      <div class="ra-detail">
      ${volets(exercices, 'maths')}
      ${volets(pc, 'physique-chimie')}
      </div>
    </section>` : ''}
  </div>
</div>` : ''}
<div class="rg-wrap ra-suite">
  ${encartProf({ titre: 'Bloqué sur un exercice\u00a0?', texte: `Un prof te l’explique pas à pas, en cours particulier en ligne : ${coursMatieresEnTexte}, ${coursPortee}.`, lieu: 'ressources_accueil_milieu' })}
  <section class="ra-section" aria-labelledby="ra-populaires">
    <h2 class="ra-titre" id="ra-populaires">Les plus recherchées</h2>
    <ul class="ra-populaires">${blocs.acces.map((a) => `<li><a href="${a.url}">${e(a.titre)}</a></li>`).join('')}</ul>
  </section>
  ${appelsAction('ressources_accueil')}
  <section class="rg-faq ra-faq" aria-labelledby="faq-title">
    <h2 class="ra-titre" id="faq-title">Questions fréquentes</h2>
    ${faq.map(([q, r]) => `<details class="rg-faq__item"><summary>${e(insecables(q))}</summary><p>${insecables(r)}</p></details>`).join('\n    ')}
  </section>
</div>`
}

// Espace insécable avant « ? ! : ; » (pas de ponctuation seule en début de ligne).
const insecables = (texte) => String(texte).replace(/ ([?!:;])/g, '\u00a0$1')

// Page de redirection (adresse retirée ou déplacée) : la page canonique est la
// page d'arrivée sans ses paramètres (?classe=3e).
export function pageRedirection(cible, nom = 'Ressources gratuites') {
  const url = absolu(cible.replace(/[?#].*$/, ''))
  return `<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>${e(nom)} | OptiTAB</title>
<meta name="robots" content="noindex,follow"><link rel="canonical" href="${url}">
<meta http-equiv="refresh" content="0; url=${e(cible)}"><script>location.replace(${JSON.stringify(cible)})</script></head>
<body><p><a href="${e(cible)}">${e(nom)}</a></p></body></html>
`
}
