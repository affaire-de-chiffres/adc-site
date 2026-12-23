/* ================================================================
   CONSENTEMENT AUX TÉMOINS — Loi 25 (RLRQ c. P-39.1, art. 8.1)
   ----------------------------------------------------------------
   Google Analytics (G-VJ7J8CYD5E) n'est chargé QUE si la personne
   l'accepte. Par défaut, rien n'est chargé. « Refuser » a le même
   poids que « Accepter ». Le choix est gardé dans le navigateur
   (localStorage) et se modifie par tout lien [data-temoins].
   Chargé par toutes les pages publiques, à la place du code gtag.

   Pixel Meta : inactif si META n'est pas un identifiant numérique. Une fois
   l'identifiant inscrit, il n'est chargé que sur la page des publicités
   (<html data-pixel-pub>, rendez-vous.html) et après un accord distinct
   de celui de Google Analytics : le consentement est demandé pour chaque
   fin (art. 14). Avant d'activer : texte du bandeau approuvé par Charles
   et politique de confidentialité à jour (sections 2 à 5).
   ================================================================ */
(function () {
  'use strict';
  var GA = 'G-VJ7J8CYD5E';
  var META = '2699167333933799';
  var META_ACTIF = /^[0-9]{10,20}$/.test(META);
  // Une clé par fin : ajouter Meta ne redemande pas l'accord déjà donné ou refusé pour Google Analytics.
  var FINS = {
    mesure: { cle: 'adc-temoins', version: '2026-12-14' },
    pub: { cle: 'adc-temoins-pub', version: '2026-12-21' }
  };
  var PAGE_PUB = META_ACTIF && document.documentElement.hasAttribute('data-pixel-pub');
  var TEXTES = {
    fr: {
      texte: 'Nous utilisons Google Analytics pour mesurer la fréquentation du site. Ces témoins ne sont activés que si vous les acceptez.',
      textePub: 'Témoins désactivés par défaut. Acceptez-vous qu\'ils servent à :',
      mesure: 'Mesurer la fréquentation du site (Google Analytics)',
      pub: 'Mesurer nos publicités Facebook et Instagram (pixel Meta). Meta peut associer votre visite à votre compte et s\'en servir pour personnaliser des publicités.',
      accepter: 'Accepter', refuser: 'Refuser', toutAccepter: 'Tout accepter', toutRefuser: 'Tout refuser',
      choisir: 'Enregistrer mes choix', politique: 'Politique de confidentialité'
    },
    en: {
      texte: 'We use Google Analytics to measure site traffic. These cookies are only turned on if you accept them.',
      textePub: 'Cookies are off by default. Do you accept their use to:',
      mesure: 'Measure site traffic (Google Analytics)',
      pub: 'Measure our Facebook and Instagram ads (Meta pixel). Meta may link your visit to your account and use it to personalize ads.',
      accepter: 'Accept', refuser: 'Decline', toutAccepter: 'Accept all', toutRefuser: 'Decline all',
      choisir: 'Save my choices', politique: 'Privacy policy'
    }
  };

  function lireChoix(fin) {
    try {
      var c = JSON.parse(localStorage.getItem(FINS[fin].cle) || 'null');
      return c && c.version === FINS[fin].version ? c.choix : null;
    } catch (e) { return null; }
  }

  function chargerGA() {
    if (window.__adcGA) return;
    window.__adcGA = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA;
    document.head.appendChild(s);
  }

  function chargerMeta() {
    if (!PAGE_PUB || window.fbq) return;
    var n = window.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
    if (!window._fbq) window._fbq = n;
    n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://connect.facebook.net/en_US/fbevents.js';
    document.head.appendChild(s);
    // Visite et ouverture du calendrier seulement : ni clics de boutons ni métadonnées envoyés d'office.
    window.fbq('set', 'autoConfig', false, META);
    window.fbq('init', META);
    window.fbq('track', 'PageView');
  }

  function effacerTemoins(motif) {
    document.cookie.split(';').forEach(function (c) {
      var nom = c.split('=')[0].trim();
      if (!motif.test(nom)) return;
      var domaine = location.hostname.replace(/^www\./, '');
      ['', '; domain=' + domaine, '; domain=.' + domaine].forEach(function (d) {
        document.cookie = nom + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + d;
      });
    });
  }

  function langue() {
    var l = null;
    try { l = localStorage.getItem('langue-adc'); } catch (e) {}
    return l === 'en' ? 'en' : 'fr';
  }

  function estCharge(fin) { return !!(fin === 'mesure' ? window.__adcGA : window.fbq); }
  function effacerFin(fin) { effacerTemoins(fin === 'mesure' ? /^_ga/ : /^_fb[pc]$/); }

  // choix : { mesure: true|false, pub: true|false } ; une fin absente du bandeau garde son choix.
  function enregistrer(choix) {
    var fins = Object.keys(choix);
    var recharger = false;
    fins.forEach(function (fin) {
      try {
        localStorage.setItem(FINS[fin].cle, JSON.stringify({
          choix: choix[fin] ? 'accepte' : 'refuse', version: FINS[fin].version, date: new Date().toISOString()
        }));
      } catch (e) {
        // Écriture impossible : ne jamais laisser un ancien accord survivre à un refus.
        if (!choix[fin]) { try { localStorage.removeItem(FINS[fin].cle); } catch (e2) {} }
      }
      if (choix[fin]) return;
      effacerFin(fin);
      if (estCharge(fin)) recharger = true;
    });
    // Retrait d'un accord : recharger décharge GA ou Meta ; ce qui est accepté se charge au retour.
    if (recharger) { location.reload(); return; }
    fins.forEach(function (fin) {
      if (choix[fin]) { if (fin === 'mesure') chargerGA(); else chargerMeta(); }
    });
  }

  // Retrait fait dans un autre onglet, ou avant un retour par le bouton Précédent.
  // Seul un refus enregistré compte : un choix illisible (localStorage bloqué) ne recharge rien.
  function appliquerRetrait() {
    var retirees = Object.keys(FINS).filter(function (fin) { return estCharge(fin) && lireChoix(fin) === 'refuse'; });
    if (!retirees.length) return;
    retirees.forEach(effacerFin);
    location.reload();
  }

  // dansLeFlux : sous le bouton de réservation (petit écran) plutôt que fixe, pour ne pas le cacher.
  function afficherBandeau(dansLeFlux) {
    var ancien = document.getElementById('bandeau-temoins');
    if (ancien) ancien.remove();
    var t = TEXTES[langue()];
    // Fin « pub » : sur la page des publicités, ou ailleurs si un choix existe déjà (pour le modifier).
    var avecPub = PAGE_PUB || (META_ACTIF && lireChoix('pub') !== null);
    function caseFin(fin) {
      return '<label class="bandeau-temoins__fin"><input type="checkbox" data-fin="' + fin + '"' +
        (lireChoix(fin) === 'accepte' ? ' checked' : '') + '><span>' + t[fin] + '</span></label>';
    }
    var lienPolitique = document.getElementById('modale-politique') ? '#' : 'index.html#confidentialite';
    var b = document.createElement('div');
    b.id = 'bandeau-temoins';
    var ancre = dansLeFlux ? document.querySelector('.adc-hero__cta') : null;
    b.className = 'bandeau-temoins' + (ancre ? ' bandeau-temoins--flux' : '');
    b.setAttribute('role', 'region');
    b.setAttribute('aria-label', t.politique);
    b.innerHTML =
      '<p>' + (avecPub ? t.textePub + '</p>' + caseFin('mesure') + caseFin('pub') + '<p class="bandeau-temoins__lien">' : t.texte + ' ') +
      '<a href="' + lienPolitique + '"' + (lienPolitique === '#' ? ' data-ouvrir-politique' : '') + '>' + t.politique + '</a></p>' +
      '<div class="bandeau-temoins__boutons">' +
      '<button type="button" data-choix="refuse">' + (avecPub ? t.toutRefuser : t.refuser) + '</button>' +
      '<button type="button" data-choix="accepte">' + (avecPub ? t.toutAccepter : t.accepter) + '</button>' +
      (avecPub ? '<button type="button" data-choix="cases">' + t.choisir + '</button>' : '') +
      '</div>';
    b.addEventListener('click', function (e) {
      var bouton = e.target.closest('[data-choix]');
      if (bouton) {
        var geste = bouton.getAttribute('data-choix');
        var choix = {};
        (avecPub ? ['mesure', 'pub'] : ['mesure']).forEach(function (fin) {
          choix[fin] = geste === 'cases' ? b.querySelector('[data-fin="' + fin + '"]').checked : geste === 'accepte';
        });
        b.remove();
        enregistrer(choix);
        return;
      }
      if (e.target.closest('[data-ouvrir-politique]') && typeof window.adcOuvrirPolitique === 'function') {
        e.preventDefault();
        window.adcOuvrirPolitique();
      }
    });
    if (ancre) ancre.insertAdjacentElement('afterend', b);
    else document.body.appendChild(b);
  }

  function initialiser() {
    // Ancien code d'affiliation (script retiré le 23 déc. 2026) : effacé du navigateur. À retirer à l'été 2027.
    try { localStorage.removeItem('adc_affiliate'); } catch (e) {}
    // Un script encore actif au moment d'un retrait peut récrire un témoin : on efface de nouveau.
    Object.keys(FINS).forEach(function (fin) { if (lireChoix(fin) === 'refuse') effacerFin(fin); });
    if (lireChoix('mesure') === 'accepte') chargerGA();
    if (lireChoix('pub') === 'accepte') chargerMeta();
    if (lireChoix('mesure') === null || (PAGE_PUB && lireChoix('pub') === null)) {
      afficherBandeau(PAGE_PUB && !window.matchMedia('(min-width: 900px)').matches);
    }
    document.addEventListener('click', function (e) {
      if (e.target.closest('[data-temoins]')) { e.preventDefault(); afficherBandeau(); return; }
      // Changement de langue : le bandeau ouvert suit la nouvelle langue
      var ouvert = document.getElementById('bandeau-temoins');
      if (ouvert && e.target.closest('[data-langue]')) {
        setTimeout(function () { afficherBandeau(ouvert.classList.contains('bandeau-temoins--flux')); }, 0);
      }
    });
    window.addEventListener('storage', appliquerRetrait);
    window.addEventListener('pageshow', function (e) { if (e.persisted) appliquerRetrait(); });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initialiser);
  else initialiser();
})();
