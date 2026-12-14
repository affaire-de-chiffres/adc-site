"""Génère la version anglaise indexable du site dans en/ (une adresse par langue).

Usage : python3 scripts/pages_logiciels.py && python3 scripts/articles.py && python3 scripts/generer_en.py
(articles.py vient du fil des publications LinkedIn ; generer_en.py réécrit sitemap.xml en dernier.)

Les pages gardent leurs textes FR et EN côte à côte (data-lang). Ce script :
  1. écrit en/<page> : seuls les éléments data-lang="en" restent, <html lang="en">,
     titre, description, og:*, canonical anglais, chemins relatifs corrigés ;
  2. ajoute aux pages FR et EN les liens hreflang (fr-CA, en-CA, x-default) et
     les attributs lus par langue-page.js (bouton FR/EN = changement de page).
Relancer après toute modification d'une page listée dans PAGES.
Référence : Google, « Gérer les sites multirégionaux et multilingues » (hreflang).
"""
import re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SITE = "https://affairedechiffres.com/"

LOGICIELS = {
    "comptable-quickbooks-online.html": "QuickBooks Online",
    "comptable-acomba-go.html": "Acomba GO",
    "comptable-sage.html": "Sage",
    "comptable-odoo.html": "Odoo",
    "comptable-xero.html": "Xero",
}

# page : (titre EN, description EN)
PAGES = {
    "index.html": ("CPA Accountant for Quebec SMBs | Affaire de Chiffres",
                   "CPA firm for Quebec SMBs using QuickBooks Online, Acomba GO, Sage, Odoo or Xero: bookkeeping, GST/QST, financial statements and tax."),
    "faq.html": ("FAQ | Affaire de Chiffres — CPA firm in Montréal",
                 "Frequently asked questions — Affaire de Chiffres, CPA firm in Montréal. Answers about our packages, onboarding, data security and migration."),
    "articles.html": ("Articles | Affaire de Chiffres — CPA firm in Montréal",
                      "Articles, LinkedIn posts and practical guides by Affaire de Chiffres, a CPA firm in Montréal."),
}
for f, nom in LOGICIELS.items():
    PAGES[f] = (f"CPA Accountant for {nom} Users in Quebec | Affaire de Chiffres",
                f"CPA firm for Quebec SMBs with 5 to 25 employees using {nom}: bookkeeping, GST/QST, "
                "financial statements and tax, directly in your file.")


def url(page, en=False):
    chemin = "" if page == "index.html" else page
    return SITE + ("en/" if en else "") + chemin


def retirer_langue(html, langue):
    """Retire chaque élément portant data-lang="<langue>" (balise équilibrée)."""
    ouverture = re.compile(r'<([a-zA-Z][a-zA-Z0-9]*)\b[^>]*\bdata-lang="' + langue + r'"[^>]*>')
    while True:
        m = ouverture.search(html)
        if not m:
            return html
        nom = m.group(1).lower()
        if m.group(0).endswith("/>"):
            html = html[:m.start()] + html[m.end():]
            continue
        balise = re.compile(r'<(/?)' + nom + r'\b[^>]*>', re.I)
        prof, pos = 1, m.end()
        while prof:
            t = balise.search(html, pos)
            if not t:
                raise ValueError(f"balise <{nom}> non fermée près de : {m.group(0)[:80]}")
            prof += -1 if t.group(1) else 1
            pos = t.end()
        html = html[:m.start()] + html[pos:]


def remplacer_meta(html, motif, valeur):
    """Remplace l'attribut content (ou href) de la balise qui correspond à motif."""
    def rempl(m):
        return re.sub(r'(content|href)="[^"]*"', lambda a: f'{a.group(1)}="{valeur}"', m.group(0), count=1)
    return re.sub(motif, rempl, html, count=1)


def chemins_en(html):
    """Dans en/, préfixe ../ aux chemins relatifs, sauf vers une page qui a sa version anglaise."""
    def rempl(m):
        attr, val = m.group(1), m.group(2)
        if re.match(r'^(https?:|mailto:|tel:|#|/|data:|javascript:)', val) or not val:
            return m.group(0)
        fichier = re.split(r'[#?]', val)[0]
        if fichier in PAGES:
            return m.group(0)
        return f'{attr}="../{val}"'
    return re.sub(r'\b(href|src)="([^"]*)"', rempl, html)


def entete_langue(html, page, en):
    """hreflang + attributs de langue-page.js + chargement de langue-page.js."""
    html = re.sub(r'\n\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", html)
    html = re.sub(r'\n\s*<script src="(\.\./)?langue-page\.js"></script>', "", html)
    liens = (f'\n  <link rel="alternate" hreflang="fr-CA" href="{url(page)}">'
             f'\n  <link rel="alternate" hreflang="en-CA" href="{url(page, True)}">'
             f'\n  <link rel="alternate" hreflang="x-default" href="{url(page)}">'
             f'\n  <script src="langue-page.js"></script>')  # chemins_en() ajoute ../ dans en/
    html = re.sub(r'(<link rel="canonical" href="[^"]*">)', lambda m: m.group(1) + liens, html, count=1)
    autre = ("../" + ("" if page == "index.html" else page)) if en else ("en/" + ("" if page == "index.html" else page))
    langue = "en" if en else "fr"
    html = re.sub(r'<html\b[^>]*>', f'<html lang="{langue}" data-page-langue="{langue}" data-autre-langue="{autre}">', html, count=1)
    return html


def generer(page):
    source = RACINE / page
    fr = source.read_text(encoding="utf-8")
    if 'rel="canonical"' not in fr:
        raise SystemExit(f"{page} : aucune balise canonical")
    fr = entete_langue(fr, page, en=False)
    source.write_text(fr, encoding="utf-8")

    titre, desc = PAGES[page]
    en = retirer_langue(fr, "fr")
    en = entete_langue(en, page, en=True)
    en = re.sub(r"<title>.*?</title>", f"<title>{titre}</title>", en, count=1, flags=re.S)
    en = remplacer_meta(en, r'<meta name="description"[^>]*>', desc)
    en = remplacer_meta(en, r'<meta property="og:title"[^>]*>', titre)
    en = remplacer_meta(en, r'<meta property="og:description"[^>]*>', desc)
    en = remplacer_meta(en, r'<meta property="og:locale"[^>]*>', "en_CA")
    en = remplacer_meta(en, r'<meta property="og:url"[^>]*>', url(page, True))
    en = remplacer_meta(en, r'<meta name="twitter:title"[^>]*>', titre)
    en = remplacer_meta(en, r'<meta name="twitter:description"[^>]*>', desc)
    en = remplacer_meta(en, r'<link rel="canonical"[^>]*>', url(page, True))
    en = re.sub(r'<meta name="keywords"[^>]*>\n?', "", en)
    en = chemins_en(en)
    en = en.replace("<!-- Page générée par scripts/pages_logiciels.py : modifier le script, pas ce fichier. -->",
                    "<!-- Page générée par scripts/generer_en.py : modifier la page française, puis relancer le script. -->")
    if "<!-- Page générée par scripts/generer_en.py" not in en:
        en = en.replace("<head>", "<head>\n  <!-- Page générée par scripts/generer_en.py : modifier la page française, puis relancer le script. -->", 1)
    cible = RACINE / "en" / page
    cible.parent.mkdir(exist_ok=True)
    cible.write_text(en, encoding="utf-8")
    print(f"en/{page}")


def plan_du_site():
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES:
        prio = "1.0" if page == "index.html" else "0.9" if page in LOGICIELS else "0.6"
        for en in (False, True):
            lignes += ["  <url>", f"    <loc>{url(page, en)}</loc>",
                       f'    <xhtml:link rel="alternate" hreflang="fr-CA" href="{url(page)}"/>',
                       f'    <xhtml:link rel="alternate" hreflang="en-CA" href="{url(page, True)}"/>',
                       f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url(page)}"/>',
                       f"    <priority>{prio}</priority>", "  </url>"]
    # Articles publiés (scripts/articles.py) : français seulement, sans hreflang
    for art in sorted((RACINE / "articles").glob("*.html")):
        lignes += ["  <url>", f"    <loc>{SITE}articles/{art.name}</loc>", "    <priority>0.5</priority>", "  </url>"]
    lignes.append("</urlset>")
    (RACINE / "sitemap.xml").write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print("sitemap.xml")


if __name__ == "__main__":
    for p in PAGES:
        generer(p)
    plan_du_site()
