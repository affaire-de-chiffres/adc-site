/* ================================================================
   LANGUE PAR ADRESSE — chargé tôt dans <head> des pages qui ont une
   version française ET une version anglaise (/en/).
   La langue de la page vient de l'adresse (<html data-page-langue>),
   pas du dernier choix : Google indexe ainsi chaque langue à part.
   Le bouton de l'autre langue mène à la page correspondante
   (<html data-autre-langue>). Généré par scripts/generer_en.py.
   ================================================================ */
(function () {
  'use strict';
  var html = document.documentElement;
  var page = html.getAttribute('data-page-langue');
  var autre = html.getAttribute('data-autre-langue');
  if (!page) return;
  try { localStorage.setItem('langue-adc', page); } catch (e) {}
  // Phase de capture : passe avant les gestionnaires des boutons FR / EN
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('#btn-fr, #btn-en');
    if (!b || !autre) return;
    var voulue = b.id === 'btn-en' ? 'en' : 'fr';
    if (voulue === page) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    try { localStorage.setItem('langue-adc', voulue); } catch (err) {}
    location.href = autre + location.hash;
  }, true);
})();
