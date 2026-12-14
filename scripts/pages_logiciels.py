"""Génère une page par logiciel comptable (référencement, ICP : PME du Québec de 5 à 25 employés).

Usage : python3 scripts/pages_logiciels.py   (réécrit comptable-*.html à la racine)

Chaque page reprend le hero noir et les sections de l'accueil (home.css) et garde un
contenu propre au logiciel (tâche, points vérifiés, question) : Google traite les pages
quasi identiques visant des requêtes voisines comme des « pages satellites » (doorway).
Texte factuel : Code de déontologie des CPA, art. 20 et 91.
"""
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
BOOKINGS = "https://outlook.office.com/book/ConsultationGratuite30Minutes@affairedechiffres.com/?ismsaljsauthenabled"
SITE = "https://affairedechiffres.com/"

# Icônes au trait (24 x 24), sans cadre
ICONES = {
    "nuage": '<path d="M7 18a4.5 4.5 0 0 1-.6-8.96A6 6 0 0 1 18 9.5a4 4 0 0 1-.5 8.5H7z"/><path d="M12 11v5M9.5 13.5 12 11l2.5 2.5"/>',
    "livre": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5z"/><path d="M4 19a2 2 0 0 1 2-2h13M8 7h7M8 11h5"/>',
    "taxe": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2V3z"/><path d="M9 14l6-6M9.5 8.5h.01M14.5 13.5h.01"/>',
    "etats": '<path d="M4 20V4M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>',
    "impot": '<path d="M3 10 12 4l9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>',
    "lien": '<path d="M10 14a4 4 0 0 0 5.66 0l3-3a4 4 0 0 0-5.66-5.66l-1 1"/><path d="M14 10a4 4 0 0 0-5.66 0l-3 3a4 4 0 0 0 5.66 5.66l1-1"/>',
}
CROCHET = '<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 10.5l3.5 3.5 7.5-8"/></svg>'
FLECHE = '<svg class="adc-btn__arrow" viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10h12M11 5l5 5-5 5"/></svg>'
BOUCLIER = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6l7-3z"/><path d="M9 12l2.2 2.2L15.2 10"/></svg>'


def icone(nom):
    return (f'<svg class="lg-carte__icone" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONES[nom]}</svg>')


def b(fr, en):
    return f'<span data-lang="fr">{fr}</span><span data-lang="en">{en}</span>'


LOGICIELS = [
    {
        "fichier": "comptable-quickbooks-online", "nom": "QuickBooks Online", "logo": "QuickBooks-greyscale.webp", "cle": "QuickBooks",
        "tache": (("Migration et nettoyage", "Migration and clean-up"),
                  ("Passage de QuickBooks Desktop ou d'un autre logiciel à QuickBooks Online, puis nettoyage des comptes et des soldes d'ouverture.",
                   "Moving from QuickBooks Desktop or other software to QuickBooks Online, then cleaning up accounts and opening balances.")),
        "verifs": [
            (("Règles bancaires", "Bank rules"),
             ("Une règle bancaire mal réglée classe la même dépense dans le mauvais compte, mois après mois. Nous révisons vos règles et corrigeons les écritures touchées.",
              "A poorly set bank rule puts the same expense in the wrong account, month after month. We review your rules and correct the affected entries.")),
            (("Codes de taxes", "Tax codes"),
             ("Un code de TPS/TVQ manquant ou erroné sur une facture fausse la déclaration. Nous contrôlons les codes avant chaque production.",
              "A missing or wrong GST/QST code on an invoice skews the return. We check the codes before every filing.")),
            (("Doublons des flux bancaires", "Bank feed duplicates"),
             ("Les flux bancaires créent parfois une transaction en double. Nous concilions chaque compte bancaire et chaque carte de crédit pour les repérer.",
              "Bank feeds sometimes create duplicate transactions. We reconcile every bank account and credit card to catch them.")),
        ],
        "faq": (("Avez-vous besoin de mon mot de passe QuickBooks ?", "Do you need my QuickBooks password?"),
                ("Non. Vous nous invitez comme comptable à partir de votre fichier, avec notre propre accès. Vous pouvez le retirer en tout temps.",
                 "No. You invite us as your accountant from your file, with our own access. You can remove it at any time.")),
    },
    {
        "fichier": "comptable-acomba-go", "nom": "Acomba GO", "logo": "Acomba-greyscale.webp", "cle": "Acomba",
        "tache": (("Passage à Acomba GO", "Moving to Acomba GO"),
                  ("Transfert des données d'Acomba en version bureau vers Acomba GO et mise en place du plan comptable.",
                   "Transfer of desktop Acomba data to Acomba GO and chart of accounts set-up.")),
        "verifs": [
            (("Soldes après migration", "Balances after migration"),
             ("Après un transfert, nous comparons les soldes de l'ancien et du nouveau fichier, compte par compte, pour confirmer que rien n'a changé.",
              "After a transfer, we compare balances between the old and new file, account by account, to confirm nothing changed.")),
            (("Remises de la paie", "Payroll remittances"),
             ("Nous vérifions que les remises de retenues à la source à Revenu Québec et à l'ARC concordent avec vos registres de paie.",
              "We check that source deduction remittances to Revenu Québec and the CRA match your payroll records.")),
            (("Taxes des clients et fournisseurs", "Customer and supplier taxes"),
             ("Nous contrôlons les codes de TPS/TVQ de vos clients et fournisseurs, y compris les fournitures exonérées et détaxées.",
              "We check the GST/QST codes on your customers and suppliers, including exempt and zero-rated supplies.")),
        ],
        "faq": (("Acomba GO convient-il à mon entreprise ?", "Is Acomba GO right for my business?"),
                ("Cela dépend de votre volume, de vos besoins en inventaire et en paie. Nous en discutons pendant l'appel ; si un autre logiciel convient mieux, nous vous le disons.",
                 "It depends on your volume and your inventory and payroll needs. We discuss it during the call; if other software fits better, we tell you.")),
    },
    {
        "fichier": "comptable-sage", "nom": "Sage", "logo": "sage.svg", "cle": "Sage",
        "tache": (("Sage 50 ou Sage Comptabilité", "Sage 50 or Sage Accounting"),
                  ("Travail dans la version que vous utilisez : Sage 50 sur votre poste ou Sage Comptabilité en ligne.",
                   "Work in the version you use: Sage 50 on your computer or Sage Accounting online.")),
        "verifs": [
            (("Accès et sauvegardes", "Access and backups"),
             ("Avec Sage 50, nous convenons avec vous de l'accès au fichier (à distance ou par copie) et de la fréquence des sauvegardes.",
              "With Sage 50, we agree with you on how we access the file (remotely or by copy) and how often it is backed up.")),
            (("Fin d'exercice", "Year-end"),
             ("Nous vérifions la fermeture de l'exercice et le report des soldes avant d'entamer la nouvelle année.",
              "We check the year-end close and the carry-forward of balances before starting the new year.")),
            (("Auxiliaires clients et fournisseurs", "Receivables and payables ledgers"),
             ("Chaque mois, nous rapprochons les comptes clients et fournisseurs du grand livre.",
              "Each month, we reconcile receivables and payables to the general ledger.")),
        ],
        "faq": (("Dois-je passer de Sage 50 à une version en ligne ?", "Should I move from Sage 50 to an online version?"),
                ("Pas nécessairement. Nous travaillons dans les deux. Le choix dépend de vos besoins d'accès à distance et de vos autres outils.",
                 "Not necessarily. We work in both. The choice depends on your remote access needs and your other tools.")),
    },
    {
        "fichier": "comptable-odoo", "nom": "Odoo", "logo": "odoo.svg", "cle": "Odoo",
        "tache": (("Configuration d'Odoo Comptabilité", "Odoo Accounting set-up"),
                  ("Mise en place du module Comptabilité, du plan comptable canadien et des taxes TPS/TVQ.",
                   "Set-up of the Accounting app, the Canadian chart of accounts and GST/QST.")),
        "verifs": [
            (("Localisation fiscale", "Tax localization"),
             ("Nous vérifions la localisation canadienne, les positions fiscales et les taux de TPS/TVQ appliqués à vos clients du Québec et d'ailleurs.",
              "We check the Canadian localization, fiscal positions and GST/QST rates applied to your customers in Quebec and elsewhere.")),
            (("Écritures des autres modules", "Entries from other apps"),
             ("Dans Odoo, les ventes, les achats et l'inventaire passent leurs écritures automatiquement. Nous contrôlons les comptes de contrepartie.",
              "In Odoo, sales, purchases and inventory post their entries automatically. We check the offsetting accounts.")),
            (("Rapprochement bancaire", "Bank reconciliation"),
             ("Nous rapprochons les relevés importés des paiements enregistrés dans les autres modules.",
              "We match imported statements with payments recorded in the other apps.")),
        ],
        "faq": (("Quelle version d'Odoo utilisez-vous ?", "Which Odoo version do you work with?"),
                ("Celle que vous utilisez. Pendant l'appel, nous regardons quels modules sont installés et comment votre comptabilité y est tenue.",
                 "Yours. During the call, we look at which apps are installed and how your books are kept in them.")),
    },
    {
        "fichier": "comptable-xero", "nom": "Xero", "logo": "Xero-greyscale.webp", "cle": "Xero",
        "tache": (("Flux bancaires et applications", "Bank feeds and apps"),
                  ("Connexion des flux bancaires et des applications reliées à Xero, comme Dext pour la saisie des factures.",
                   "Connection of bank feeds and apps linked to Xero, such as Dext for bill capture.")),
        "verifs": [
            (("Taux de TPS et de TVQ", "GST and QST rates"),
             ("Nous configurons et vérifions les taux de TPS et de TVQ dans Xero pour que vos déclarations reflètent vos ventes et vos achats.",
              "We set up and check GST and QST rates in Xero so your returns reflect your sales and purchases.")),
            (("Règles de rapprochement", "Reconciliation rules"),
             ("Nous révisons les règles qui classent automatiquement vos transactions bancaires.",
              "We review the rules that automatically categorize your bank transactions.")),
            (("Devises étrangères", "Foreign currencies"),
             ("Si vous achetez ou vendez en dollars américains, nous vérifions les écarts de change et la réévaluation des soldes en devises.",
              "If you buy or sell in US dollars, we check exchange differences and the revaluation of foreign currency balances.")),
        ],
        "faq": (("Pouvez-vous reprendre un fichier Xero en retard ?", "Can you take over a Xero file that is behind?"),
                ("Oui. Nous commençons par un rattrapage (conciliations, codes de taxes, soldes d'ouverture), puis nous passons au suivi mensuel.",
                 "Yes. We start with a catch-up (reconciliations, tax codes, opening balances), then move to monthly follow-up.")),
    },
]

COMMUN = [
    ("livre", ("Tenue de livres", "Bookkeeping"),
     ("Catégorisation des transactions et conciliations bancaires et de cartes de crédit, chaque mois.",
      "Transaction categorization and bank and credit card reconciliations, every month.")),
    ("taxe", ("TPS/TVQ", "GST/QST"),
     ("Préparation et production de vos déclarations, avec contrôle des codes de taxes.",
      "Preparation and filing of your returns, with a check of tax codes.")),
    ("etats", ("États financiers", "Financial statements"),
     ("Fin d'exercice, écritures d'ajustement et états financiers pour votre banque et vos actionnaires.",
      "Year-end, adjusting entries and financial statements for your bank and shareholders.")),
    ("impot", ("Impôt des sociétés", "Corporate tax"),
     ("Déclarations T2 (fédéral) et CO-17 (Québec), et planification fiscale avec un CPA.",
      "T2 (federal) and CO-17 (Quebec) returns, and tax planning with a CPA.")),
    ("lien", ("Outils reliés", "Connected tools"),
     ("Saisie automatisée des factures et cartes de dépenses, lorsqu'elles s'intègrent à votre logiciel.",
      "Automated bill capture and expense cards, where they integrate with your software.")),
]

ETAPES = [
    (("Appel de 30 minutes", "30-minute call"), ("Sans frais, pour comprendre vos besoins et votre fichier.", "Free of charge, to understand your needs and your file.")),
    (("Accès à votre fichier", "Access to your file"), ("Vous nous donnez un accès utilisateur ; vous pouvez le retirer en tout temps.", "You give us user access; you can remove it at any time.")),
    (("Lettre de mission", "Engagement letter"), ("Elle précise la portée du travail et les honoraires avant le début.", "It sets out the scope of work and fees before we start.")),
    (("Suivi mensuel", "Monthly follow-up"), ("Nous tenons vos livres et vous présentons vos chiffres.", "We keep your books and walk you through your numbers.")),
]


def tuile(l, courant=False, lien=True):
    paresseux = ' loading="lazy"' if lien else ""  # tuile du hero : chargée tout de suite (LCP)
    img = f'<img src="images/Carrousel/{l["logo"]}" alt="" data-logo="{l["cle"]}"{paresseux}>'
    contenu = f'{img}<span>{l["nom"]}</span>'
    if not lien:
        return f'<div class="lg-tuile">{contenu}</div>'
    return f'<a class="lg-tuile scroll-reveal" href="{l["fichier"]}.html">{contenu}</a>'


def page(l):
    nom, fichier = l["nom"], l["fichier"]
    url = f"{SITE}{fichier}.html"
    titre_fr = f"Comptable CPA {nom} pour PME au Québec | Affaire de Chiffres"
    desc_fr = (f"CPA pour les PME du Québec de 5 à 25 employés qui utilisent {nom} : tenue de livres, "
               "TPS/TVQ, états financiers et fiscalité, directement dans votre fichier.")
    (t_fr, t_en), (d_fr, d_en) = l["tache"]
    cartes = [f"""          <article class="lg-carte lg-carte--vedette scroll-reveal">
            {icone("nuage")}
            <h3>{b(t_fr, t_en)}</h3>
            <p>{b(d_fr, d_en)}</p>
          </article>"""]
    for ic, (h_fr, h_en), (p_fr, p_en) in COMMUN:
        cartes.append(f"""          <article class="lg-carte scroll-reveal">
            {icone(ic)}
            <h3>{b(h_fr, h_en)}</h3>
            <p>{b(p_fr, p_en)}</p>
          </article>""")
    onglets, panneaux = [], []
    for i, ((h_fr, h_en), (p_fr, p_en)) in enumerate(l["verifs"]):
        sel = "true" if i == 0 else "false"
        onglets.append(f'            <button type="button" role="tab" id="onglet-{i}" aria-controls="panneau-{i}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">{b(h_fr, h_en)}</button>')
        panneaux.append(f"""          <div class="lg-panneau" role="tabpanel" id="panneau-{i}" aria-labelledby="onglet-{i}"{"" if i == 0 else " hidden"}>
            <img src="images/Carrousel/{l["logo"]}" alt="" data-logo="{l["cle"]}">
            <h3>{b(h_fr, h_en)}</h3>
            <p>{b(p_fr, p_en)}</p>
            <p class="lg-panneau__note">{CROCHET}{b("Vérifié à chaque fin de mois", "Checked at every month-end")}</p>
          </div>""")
    etapes = "\n".join(f"""          <li class="adc-etape scroll-reveal">
            <span class="adc-etape__jour">{b(f"Étape {i}", f"Step {i}")}</span>
            <h3>{b(h_fr, h_en)}</h3>
            <p>{b(p_fr, p_en)}</p>
          </li>""" for i, ((h_fr, h_en), (p_fr, p_en)) in enumerate(ETAPES, 1))
    (q_fr, q_en), (r_fr, r_en) = l["faq"]
    faq = [((q_fr, q_en), (r_fr, r_en)),
           (("Dois-je changer de logiciel ?", "Do I need to change software?"),
            (f"Non. Nous travaillons dans {nom}. Si un autre outil convient mieux à votre entreprise, nous en discutons avec vous avant toute décision.",
             f"No. We work in {nom}. If another tool would suit your business better, we discuss it with you before any decision.")),
           (("Combien coûtent vos services ?", "How much do your services cost?"),
            ('Les honoraires dépendent du volume de transactions et des services retenus. Consultez nos <a href="index.html#forfaits">forfaits</a> ou réservez un appel pour une soumission.',
             'Fees depend on transaction volume and the services you choose. See our <a href="index.html#forfaits">packages</a> or book a call for a quote.'))]
    faq_html = "\n".join(f"""          <details class="lg-faq__item scroll-reveal">
            <summary>{b(qf, qe)}<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M10 4v12M4 10h12"/></svg></summary>
            <p>{b(rf, re)}</p>
          </details>""" for (qf, qe), (rf, re) in faq)
    autres = "\n".join("            " + tuile(a) for a in LOGICIELS if a["fichier"] != fichier)
    mois = [("Transactions catégorisées", "Transactions categorized"), ("Comptes conciliés", "Accounts reconciled"),
            ("TPS/TVQ préparées", "GST/QST prepared"), ("Rapport mensuel remis", "Monthly report delivered")]
    lignes = "\n".join(f'                <li style="--i:{i}">{CROCHET}{b(fr, en)}</li>' for i, (fr, en) in enumerate(mois))
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- Page générée par scripts/pages_logiciels.py : modifier le script, pas ce fichier. -->
  <script src="consentement.js" defer></script>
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
  <meta property="og:image" content="{SITE}images/og-affaire-de-chiffres.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="theme-color" content="#0E0E0C">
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
    "provider": {{ "@type": ["AccountingService", "LocalBusiness"], "@id": "{SITE}#cabinet", "name": "Affaire de Chiffres", "url": "{SITE}",
      "address": {{ "@type": "PostalAddress", "addressLocality": "Montréal", "addressRegion": "QC", "addressCountry": "CA" }} }}
  }}
  </script>
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {{ "@type": "ListItem", "position": 1, "name": "Accueil", "item": "{SITE}" }},
      {{ "@type": "ListItem", "position": 2, "name": "Comptable {nom}", "item": "{url}" }}
    ]
  }}
  </script>
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [{", ".join('{{ "@type": "Question", "name": "{}", "acceptedAnswer": {{ "@type": "Answer", "text": "{}" }} }}'.format(qf, rf.replace('<a href="index.html#forfaits">', '').replace('</a>', '').replace('"', '\\"')) for (qf, _), (rf, _) in faq)}]
  }}
  </script>
</head>
<body>
  <header class="nav-header" id="nav-header">
    <nav class="nav-container" role="navigation" aria-label="Navigation principale">
      <a href="index.html" class="nav-logo"><img src="images/Logo_Rectangle_blanc_v1.webp" alt="Logo Affaire de Chiffres" class="nav-logo-img" width="160" height="40"></a>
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

  <main id="contenu-principal" role="main" class="adc">

    <section class="adc-sec adc-hero lg-hero" aria-label="{nom}">
      <div class="adc-wrap adc-hero__grille">
        <div class="adc-hero__texte">
          <h1 class="adc-hero__titre lg-hero__titre adc-anim" style="--d:.08s">{b(f"Comptable CPA pour les PME <em>qui utilisent {nom}.</em>", f"CPA accountant for SMBs <em>using {nom}.</em>")}</h1>
          <p class="adc-hero__sous-titre adc-anim" style="--d:.16s">{b(
              f"Nous accompagnons les PME du Québec de 5 à 25 employés qui tiennent leur comptabilité dans {nom}. Nous travaillons directement dans votre fichier : vous gardez votre logiciel, vos données et votre accès.",
              f"We support Quebec SMBs with 5 to 25 employees that keep their books in {nom}. We work directly in your file: you keep your software, your data and your access.")}</p>
          <div class="adc-hero__cta adc-anim" style="--d:.24s">
            <a href="{BOOKINGS}" target="_blank" rel="noopener noreferrer" class="adc-btn" data-event="logiciel_cta_click">{b("Réserver un appel de 30 minutes", "Book a 30-minute call")}{FLECHE}</a>
            <p class="adc-cta-note">{b("Sans frais · Sans engagement · Réponse en 24&nbsp;h ouvrables", "No charge · No commitment · Reply within 24 business hours")}</p>
          </div>
          <p class="adc-hero__ordre adc-anim" style="--d:.32s">{BOUCLIER}{b("Membre en règle de l'Ordre des CPA du Québec", "Member in good standing of the Ordre des CPA du Québec")}</p>
        </div>

        <div class="adc-hero__visuel adc-anim" style="--d:.3s">
          <div class="adc-nuage lg-connexion">
            <p class="adc-nuage__titre">{b("Comptabilité infonuagique", "Cloud accounting")}</p>
            <p class="adc-nuage__intro">{b(f"Nous nous connectons à votre fichier {nom}.", f"We connect to your {nom} file.")}</p>
            <div class="lg-connexion__schema" aria-hidden="true">
              {tuile(l, lien=False)}
              <span class="lg-connexion__fil"></span>
              <div class="lg-tuile lg-tuile--adc"><img src="images/Logo_Carré_blanc_v1.png" alt=""><span>Affaire de Chiffres</span></div>
            </div>
            <div class="lg-connexion__mois">
              <p>{b("Chaque mois", "Every month")}</p>
              <ul>
{lignes}
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="services" class="adc-sec lg-services" aria-label="Services">
      <div class="adc-wrap">
        <header class="adc-entete">
          <h2 class="scroll-reveal">{b(f"Ce que nous faisons <em>dans {nom}.</em>", f"What we do <em>in {nom}.</em>")}</h2>
          <p class="adc-entete__intro scroll-reveal">{b("Le travail est fait par notre équipe et révisé par un CPA. Vous choisissez les services dont vous avez besoin.", "The work is done by our team and reviewed by a CPA. You choose the services you need.")}</p>
        </header>
        <div class="lg-cartes">
{chr(10).join(cartes)}
        </div>
      </div>
    </section>

    <section class="adc-sec lg-verifs" aria-label="Points vérifiés">
      <div class="adc-wrap lg-verifs__grille">
        <header class="adc-entete">
          <h2 class="scroll-reveal">{b(f"Ce que nous vérifions <em>dans votre fichier {nom}.</em>", f"What we check <em>in your {nom} file.</em>")}</h2>
          <p class="adc-entete__intro scroll-reveal">{b("Trois points qui reviennent souvent dans les dossiers de PME. Choisissez-en un pour le détail.", "Three points that often come up in SMB files. Pick one for details.")}</p>
          <div class="lg-onglets scroll-reveal" role="tablist" aria-label="{nom}">
{chr(10).join(onglets)}
          </div>
        </header>
        <div class="lg-panneaux scroll-reveal">
{chr(10).join(panneaux)}
        </div>
      </div>
    </section>

    <section class="adc-sec adc-roadmap lg-etapes" aria-label="Comment ça fonctionne">
      <div class="adc-wrap">
        <header class="adc-entete">
          <h2 class="scroll-reveal">{b("Comment ça fonctionne, <em>en quatre étapes.</em>", "How it works, <em>in four steps.</em>")}</h2>
        </header>
        <ol class="adc-etapes">
{etapes}
        </ol>
      </div>
    </section>

    <section class="adc-sec lg-faq" aria-label="Questions fréquentes">
      <div class="adc-wrap lg-faq__grille">
        <header class="adc-entete">
          <h2 class="scroll-reveal">{b("Questions <em>fréquentes.</em>", "Frequently asked <em>questions.</em>")}</h2>
          <p class="adc-entete__intro scroll-reveal">{b('D\'autres réponses dans notre <a href="faq.html">FAQ</a>.', 'More answers in our <a href="faq.html">FAQ</a>.')}</p>
        </header>
        <div class="lg-faq__liste">
{faq_html}
        </div>
      </div>
    </section>

    <section class="adc-sec lg-fin" aria-label="Réserver un appel">
      <div class="adc-wrap">
        <div class="lg-fin__appel scroll-reveal">
          <h2>{b(f"Parlons de votre <em>fichier {nom}.</em>", f"Let's talk about <em>your {nom} file.</em>")}</h2>
          <a href="{BOOKINGS}" target="_blank" rel="noopener noreferrer" class="adc-btn" data-event="logiciel_fin_cta_click">{b("Réserver un appel de 30 minutes", "Book a 30-minute call")}{FLECHE}</a>
        </div>
        <div class="lg-fin__autres">
          <p class="scroll-reveal">{b("Nous travaillons aussi avec", "We also work with")}</p>
          <div class="lg-fin__tuiles">
{autres}
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer" role="contentinfo">
    <div class="footer-inner">
      <div class="footer-top">
        <div class="footer-cpa-lien" aria-label="Membre en règle de l'Ordre des CPA du Québec">
          <span class="footer-cpa-texte">{b("Membre en règle<br><strong>Ordre des CPA du Québec</strong><br><span class=\"footer-cpa-num\">N° de membre : A116527</span>", "Member in good standing<br><strong>Ordre des CPA du Québec</strong><br><span class=\"footer-cpa-num\">Member #: A116527</span>")}</span>
        </div>
      </div>
      <div class="footer-bottom">
        <p>{b("&copy; 2026 Affaire de Chiffres. Tous droits réservés.", "&copy; 2026 Affaire de Chiffres. All rights reserved.")}</p>
        <p class="footer-politique"><a href="index.html#confidentialite" class="lien-politique">{b("Politique de confidentialité", "Privacy policy")}</a> · <a href="#" class="lien-politique" data-temoins>{b("Témoins", "Cookies")}</a></p>
        <a href="index.html" class="footer-retour-haut">{b("Retour à l'accueil", "Back to home")}</a>
      </div>
    </div>
  </footer>

  <script>
  (function () {{
    'use strict';
    document.body.classList.add('js-enabled');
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

    // Onglets « Ce que nous vérifions » (clic et flèches du clavier)
    var onglets = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
    function choisir(o) {{
      onglets.forEach(function (t) {{
        var actif = t === o;
        t.setAttribute('aria-selected', actif); t.tabIndex = actif ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !actif;
      }});
    }}
    onglets.forEach(function (o, i) {{
      o.addEventListener('click', function () {{ choisir(o); }});
      o.addEventListener('keydown', function (e) {{
        var d = e.key === 'ArrowDown' || e.key === 'ArrowRight' ? 1 : e.key === 'ArrowUp' || e.key === 'ArrowLeft' ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        var c = onglets[(i + d + onglets.length) % onglets.length]; choisir(c); c.focus();
      }});
    }});

    // Apparition au défilement, en cascade
    var el = document.querySelectorAll('.scroll-reveal');
    if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{
      for (var k = 0; k < el.length; k++) el[k].classList.add('visible');
      return;
    }}
    var obs = new IntersectionObserver(function (entrees) {{
      entrees.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add('visible'); obs.unobserve(e.target); }} }});
    }}, {{ threshold: 0.15 }});
    Array.prototype.forEach.call(el, function (x) {{
      var freres = Array.prototype.filter.call(x.parentElement.children, function (f) {{ return f.classList.contains('scroll-reveal'); }});
      var rang = freres.indexOf(x);
      if (rang > 0) x.style.setProperty('--delai', Math.min(rang * 0.1, 0.5) + 's');
      obs.observe(x);
    }});
  }})();
  </script>
</body>
</html>
"""


if __name__ == "__main__":
    for l in LOGICIELS:
        (RACINE / f"{l['fichier']}.html").write_text(page(l), encoding="utf-8")
        print(f"{l['fichier']}.html")
