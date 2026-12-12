"""Génère une page par logiciel comptable (référencement local, ICP : PME du Québec de 5 à 25 employés).

Usage : python3 scripts/pages_logiciels.py   (réécrit comptable-*.html à la racine)
Le texte est volontairement factuel (Code de déontologie des CPA, art. 20 et 91).
"""
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
BOOKINGS = "https://outlook.office.com/book/ConsultationGratuite30Minutes@affairedechiffres.com/?ismsaljsauthenabled"
SITE = "https://affairedechiffres.com/"

LOGICIELS = [
    # (fichier, nom affiché, logo, tâche propre au logiciel FR, EN)
    ("comptable-quickbooks-online", "QuickBooks Online", "QuickBooks-greyscale.png",
     "Passage d'un logiciel de bureau à QuickBooks Online et nettoyage du fichier",
     "Moving from desktop software to QuickBooks Online and file clean-up"),
    ("comptable-acomba-go", "Acomba GO", "Acomba-greyscale.png",
     "Passage d'Acomba en version bureau à Acomba GO et mise en place du plan comptable",
     "Moving from desktop Acomba to Acomba GO and chart of accounts set-up"),
    ("comptable-sage", "Sage", "sage.svg",
     "Travail dans Sage 50 ou Sage Comptabilité, selon la version que vous utilisez",
     "Work in Sage 50 or Sage Accounting, whichever version you use"),
    ("comptable-odoo", "Odoo", "odoo.svg",
     "Configuration du module Comptabilité d'Odoo et des taxes canadiennes (TPS/TVQ)",
     "Set-up of the Odoo Accounting app and Canadian taxes (GST/QST)"),
    ("comptable-xero", "Xero", "Xero-greyscale.png",
     "Connexion des flux bancaires et des applications reliées à Xero",
     "Bank feed connections and apps linked to Xero"),
]

COMMUN = [
    ("Tenue de livres et catégorisation des transactions", "Bookkeeping and transaction categorization"),
    ("Conciliations bancaires et de cartes de crédit", "Bank and credit card reconciliations"),
    ("Déclarations TPS/TVQ", "GST/QST returns"),
    ("Fin d'exercice et états financiers", "Year-end and financial statements"),
    ("Déclarations de revenus des sociétés (T2 et CO-17)", "Corporate income tax returns (T2 and CO-17)"),
    ("Saisie des factures automatisée avec Dext, cartes de dépenses Ramp", "Automated bill capture with Dext, Ramp expense cards"),
]


def b(fr, en):
    return f'<span data-lang="fr">{fr}</span><span data-lang="en">{en}</span>'


def page(fichier, nom, logo, tache_fr, tache_en):
    url = f"{SITE}{fichier}.html"
    titre_fr = f"Comptable CPA {nom} pour PME au Québec | Affaire de Chiffres"
    desc_fr = (f"CPA pour les PME du Québec de 5 à 25 employés qui utilisent {nom} : tenue de livres, "
               "TPS/TVQ, états financiers et fiscalité, directement dans votre fichier.")
    services = "\n".join(f"            <li>{b(fr, en)}</li>" for fr, en in [(tache_fr, tache_en)] + COMMUN)
    autres = " · ".join(f'<a href="{f}.html">{n}</a>' for f, n, *_ in LOGICIELS if f != fichier)
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- Page générée par scripts/pages_logiciels.py : modifier le script, pas ce fichier. -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-VJ7J8CYD5E"></script>
  <script>window.dataLayer = window.dataLayer || []; function gtag(){{dataLayer.push(arguments);}} gtag('js', new Date()); gtag('config', 'G-VJ7J8CYD5E');</script>
  <title>{titre_fr}</title>
  <meta name="description" content="{desc_fr}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Affaire de Chiffres">
  <meta property="og:locale" content="fr_CA">
  <meta property="og:title" content="{titre_fr}">
  <meta property="og:description" content="{desc_fr}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}images/Bannière_Linked_In_ADC.png">
  <meta name="theme-color" content="#15140F">
  <link rel="icon" type="image/png" href="images/Logo_Carré_blanc_v1.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="home.css">
  <link rel="stylesheet" href="pages.css">
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Service",
    "name": "Services comptables CPA pour les utilisateurs de {nom}",
    "serviceType": "Tenue de livres, TPS/TVQ, états financiers et fiscalité",
    "url": "{url}",
    "areaServed": {{ "@type": "AdministrativeArea", "name": "Québec" }},
    "audience": {{ "@type": "BusinessAudience", "numberOfEmployees": {{ "@type": "QuantitativeValue", "minValue": 5, "maxValue": 25 }} }},
    "provider": {{ "@type": ["AccountingService", "LocalBusiness"], "name": "Affaire de Chiffres", "url": "{SITE}",
      "address": {{ "@type": "PostalAddress", "addressLocality": "Montréal", "addressRegion": "QC", "addressCountry": "CA" }} }}
  }}
  </script>
</head>
<body>
  <header class="nav-header" id="nav-header">
    <nav class="nav-container" role="navigation" aria-label="Navigation principale">
      <a href="index.html" class="nav-logo"><img src="images/Logo_Rectangle_blanc_v1.png" alt="Logo Affaire de Chiffres" class="nav-logo-img" width="160" height="40"></a>
      <ul class="nav-links" id="nav-links" role="menubar">
        <li role="none"><a href="index.html#services" role="menuitem">{b("Services", "Services")}</a></li>
        <li role="none"><a href="index.html#forfaits" role="menuitem">{b("Forfaits", "Pricing")}</a></li>
        <li role="none"><a href="index.html#a-propos" role="menuitem">{b("À propos", "About")}</a></li>
        <li role="none" class="nav-separateur" aria-hidden="true"></li>
        <li role="none" class="nav-item-externe"><a href="faq.html" role="menuitem">{b("FAQ", "FAQ")}</a></li>
      </ul>
      <div class="nav-droite">
        <div class="nav-langue">
          <button type="button" class="btn-langue" id="btn-fr" data-langue="fr" aria-label="Passer en français">FR</button>
          <span class="langue-separateur">|</span>
          <button type="button" class="btn-langue" id="btn-en" data-langue="en" aria-label="Switch to English">EN</button>
        </div>
        <a href="{BOOKINGS}" target="_blank" rel="noopener noreferrer" class="adc-nav-cta" data-event="nav_cta_click">{b("Réserver un appel", "Book a call")}</a>
        <button type="button" class="hamburger" id="hamburger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav-links">
          <span class="hamburger-barre"></span><span class="hamburger-barre"></span><span class="hamburger-barre"></span>
        </button>
      </div>
    </nav>
  </header>

  <main id="contenu-principal" role="main">
    <section class="articles-hero">
      <div class="articles-hero-inner">
        <img class="logiciel-logo" src="images/Carrousel/{logo}" alt="{nom}" height="40">
        <h1>{b(f"Comptable CPA pour les PME qui utilisent {nom}", f"CPA accountant for SMBs using {nom}")}</h1>
        <p class="articles-hero-desc">{b(
            f"Nous accompagnons les PME du Québec de 5 à 25 employés qui tiennent leur comptabilité dans {nom}. "
            "Nous travaillons directement dans votre fichier : vous gardez votre logiciel et vos données.",
            f"We support Quebec SMBs with 5 to 25 employees that keep their books in {nom}. "
            "We work directly in your file: you keep your software and your data.")}</p>
        <a href="{BOOKINGS}" target="_blank" rel="noopener noreferrer" class="adc-btn" data-event="logiciel_cta_click">{b("Réserver un appel de 30 minutes", "Book a 30-minute call")}</a>
      </div>
    </section>

    <section class="logiciel">
      <div class="logiciel__wrap">
        <h2>{b(f"Ce que nous faisons dans {nom}", f"What we do in {nom}")}</h2>
        <ul class="logiciel__liste">
{services}
        </ul>

        <h2>{b("Comment ça fonctionne", "How it works")}</h2>
        <ol class="logiciel__etapes">
          <li>{b("Un appel de 30 minutes, sans frais, pour comprendre vos besoins.", "A free 30-minute call to understand your needs.")}</li>
          <li>{b(f"Vous nous donnez un accès utilisateur à votre fichier {nom} ; vous pouvez le retirer en tout temps.", f"You give us user access to your {nom} file; you can remove it at any time.")}</li>
          <li>{b("Nous vous remettons une lettre de mission qui précise la portée du travail et les honoraires.", "We provide an engagement letter setting out the scope of work and fees.")}</li>
          <li>{b("Nous assurons le suivi mensuel et vous présentons vos chiffres.", "We handle the monthly follow-up and walk you through your numbers.")}</li>
        </ol>

        <h2>{b("Questions fréquentes", "Frequently asked questions")}</h2>
        <details class="faq-item"><summary>{b("Dois-je changer de logiciel ?", "Do I need to change software?")}</summary>
          <p>{b(f"Non. Nous travaillons dans {nom}. Si un autre outil convient mieux à votre entreprise, nous en discutons avec vous avant toute décision.", f"No. We work in {nom}. If another tool would suit your business better, we discuss it with you before any decision.")}</p></details>
        <details class="faq-item"><summary>{b("Combien coûtent vos services ?", "How much do your services cost?")}</summary>
          <p>{b('Les honoraires dépendent du volume de transactions et des services retenus. Consultez nos <a href="index.html#forfaits">forfaits</a> ou réservez un appel pour une soumission.', 'Fees depend on transaction volume and the services you choose. See our <a href="index.html#forfaits">packages</a> or book a call for a quote.')}</p></details>

        <p class="logiciel__autres">{b("Nous travaillons aussi avec :", "We also work with:")} {autres}</p>
      </div>
    </section>
  </main>

  <footer class="footer" role="contentinfo">
    <div class="footer-inner">
      <div class="footer-bottom">
        <p>{b("&copy; 2026 Affaire de Chiffres. Tous droits réservés.", "&copy; 2026 Affaire de Chiffres. All rights reserved.")}</p>
        <a href="index.html" class="footer-retour-haut">{b("Retour à l'accueil", "Back to home")}</a>
      </div>
    </div>
  </footer>

  <script>
  (function () {{
    'use strict';
    function langue(l) {{
      var el = document.querySelectorAll('[data-lang]');
      for (var i = 0; i < el.length; i++) el[i].style.display = el[i].getAttribute('data-lang') === l ? '' : 'none';
      document.getElementById('btn-fr').classList.toggle('active', l === 'fr');
      document.getElementById('btn-en').classList.toggle('active', l === 'en');
      document.documentElement.lang = l;
      try {{ localStorage.setItem('langue-adc', l); }} catch (e) {{}}
    }}
    document.getElementById('btn-fr').addEventListener('click', function () {{ langue('fr'); }});
    document.getElementById('btn-en').addEventListener('click', function () {{ langue('en'); }});
    var h = document.getElementById('hamburger'), n = document.getElementById('nav-links');
    h.addEventListener('click', function () {{ var o = n.classList.toggle('menu-ouvert'); h.classList.toggle('actif', o); h.setAttribute('aria-expanded', o); }});
    var s = null; try {{ s = localStorage.getItem('langue-adc'); }} catch (e) {{}}
    langue(s === 'en' ? 'en' : 'fr');
  }})();
  </script>
</body>
</html>
"""


if __name__ == "__main__":
    for args in LOGICIELS:
        (RACINE / f"{args[0]}.html").write_text(page(*args), encoding="utf-8")
        print(f"{args[0]}.html")
