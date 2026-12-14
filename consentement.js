/* ================================================================
   CONSENTEMENT AUX TÉMOINS — Loi 25 (RLRQ c. P-39.1, art. 8.1)
   ----------------------------------------------------------------
   Google Analytics (G-VJ7J8CYD5E) n'est chargé QUE si la personne
   l'accepte. Par défaut, rien n'est chargé. « Refuser » a le même
   poids que « Accepter ». Le choix est gardé dans le navigateur
   (localStorage) et se modifie par tout lien [data-temoins].
   Chargé par toutes les pages publiques, à la place du code gtag.

   Pixel Meta : INACTIF tant que META vaut 'A_REMPLACER'. Une fois
   l'identifiant inscrit, le bandeau affiche le texte « avec Meta »,
   la version change (tout le monde est consulté de nouveau) et le
   pixel n'est chargé qu'après « Accepter ». Avant d'activer : texte
   du bandeau approuvé par Charles et politique de confidentialité
   à jour (sections 4 et 5).
   ================================================================ */
(function () {
  'use strict';
  var GA = 'G-VJ7J8CYD5E';
  var META = 'A_REMPLACER';
  var META_ACTIF = /^[0-9]{10,20}$/.test(META);
  var CLE = 'adc-temoins';
  var VERSION = META_ACTIF ? '2026-12-14-meta' : '2026-12-14';
  var TEXTES = {
    fr: {
      texte: 'Nous utilisons Google Analytics pour mesurer la fréquentation du site. Ces témoins ne sont activés que si vous les acceptez.',
      texteMeta: 'Nous utilisons Google Analytics pour mesurer la fréquentation du site et le pixel Meta pour mesurer l\'efficacité de nos publicités sur Facebook et Instagram. Ces témoins ne sont activés que si vous les acceptez.',
      accepter: 'Accepter', refuser: 'Refuser', politique: 'Politique de confidentialité'
    },
    en: {
      texte: 'We use Google Analytics to measure site traffic. These cookies are only turned on if you accept them.',
      texteMeta: 'We use Google Analytics to measure site traffic and the Meta pixel to measure the effectiveness of our ads on Facebook and Instagram. These cookies are only turned on if you accept them.',
      accepter: 'Accept', refuser: 'Decline', politique: 'Privacy policy'
    }
  };

  function lireChoix() {
    try {
      var c = JSON.parse(localStorage.getItem(CLE) || 'null');
      return c && c.version === VERSION ? c.choix : null;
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
    if (!META_ACTIF || window.fbq) return;
    var n = window.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
    if (!window._fbq) window._fbq = n;
    n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://connect.facebook.net/en_US/fbevents.js';
    document.head.appendChild(s);
    window.fbq('init', META);
    window.fbq('track', 'PageView');
  }

  function chargerMesures() { chargerGA(); chargerMeta(); }

  function effacerTemoinsGA() {
    document.cookie.split(';').forEach(function (c) {
      var nom = c.split('=')[0].trim();
      if (nom.indexOf('_ga') !== 0 && nom !== '_fbp' && nom !== '_fbc') return;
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

  function enregistrer(choix) {
    try { localStorage.setItem(CLE, JSON.stringify({ choix: choix, version: VERSION, date: new Date().toISOString() })); } catch (e) {}
    if (choix === 'accepte') {
      chargerMesures();
    } else {
      effacerTemoinsGA();
      if (window.__adcGA || window.fbq) location.reload(); // décharge GA et Meta si on retire l'accord
    }
  }

  function afficherBandeau() {
    var ancien = document.getElementById('bandeau-temoins');
    if (ancien) ancien.remove();
    var t = TEXTES[langue()];
    var texte = META_ACTIF ? t.texteMeta : t.texte;
    var lienPolitique = document.getElementById('modale-politique') ? '#' : 'index.html#confidentialite';
    var b = document.createElement('div');
    b.id = 'bandeau-temoins';
    b.className = 'bandeau-temoins';
    b.setAttribute('role', 'region');
    b.setAttribute('aria-label', t.politique);
    b.innerHTML =
      '<p>' + texte + ' <a href="' + lienPolitique + '"' + (lienPolitique === '#' ? ' data-ouvrir-politique' : '') + '>' + t.politique + '</a></p>' +
      '<div class="bandeau-temoins__boutons">' +
      '<button type="button" data-choix="refuse">' + t.refuser + '</button>' +
      '<button type="button" data-choix="accepte">' + t.accepter + '</button>' +
      '</div>';
    b.addEventListener('click', function (e) {
      var bouton = e.target.closest('[data-choix]');
      if (bouton) { enregistrer(bouton.getAttribute('data-choix')); b.remove(); return; }
      if (e.target.closest('[data-ouvrir-politique]') && typeof window.adcOuvrirPolitique === 'function') {
        e.preventDefault();
        window.adcOuvrirPolitique();
      }
    });
    document.body.appendChild(b);
  }

  function initialiser() {
    var choix = lireChoix();
    if (choix === 'accepte') chargerMesures();
    else if (choix === null) afficherBandeau();
    document.addEventListener('click', function (e) {
      if (e.target.closest('[data-temoins]')) { e.preventDefault(); afficherBandeau(); return; }
      // Changement de langue : le bandeau ouvert suit la nouvelle langue
      if (e.target.closest('[data-langue]') && document.getElementById('bandeau-temoins')) setTimeout(afficherBandeau, 0);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initialiser);
  else initialiser();
})();
