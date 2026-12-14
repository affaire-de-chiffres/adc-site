"""Publie dans la page Articles les publications APPROUVÉES dans le CRM.

Usage : python3 scripts/articles.py && python3 scripts/generer_en.py

Entrée : articles/donnees/*.json, un fichier par article, exporté du CRM
(page Publications, après l'approbation d'un CPA). Ce dépôt est PUBLIC :
n'y mettre qu'un texte approuvé, jamais un brouillon.
  {"slug": "2026-12-15-paie-2027", "date": "2026-12-15", "titre": "...",
   "corps": "...", "categorie": "linkedin",
   "source": {"nom": "Agence du revenu du Canada", "url": "https://www.canada.ca/...", "date": "2026-12-10"}}

Sortie : articles/<slug>.html (en-tête, pied, consentement et scripts repris
d'articles.html, chemins en ../) et la grille d'articles.html entre les
marqueurs ARTICLES. Le sitemap est réécrit par generer_en.py, qui inclut
articles/*.html. Ordre : pages_logiciels.py, articles.py, generer_en.py.
Articles en français seulement ; la page anglaise affiche les mêmes cartes.
Le texte est échappé : aucun HTML venu du CRM n'est interprété.
Normes : Code de déontologie des CPA, art. 91 et 94 (le registre vit dans le CRM).
"""
import json
import re
from html import escape, unescape
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SITE = "https://affairedechiffres.com/"
MENTION = "Information générale ; ne constitue pas un avis professionnel."
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
VIDE = """
          <div class="articles-vide">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" width="48" height="48" aria-hidden="true">
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
              <polyline points="14 2 14 8 20 8"/>
              <line x1="16" y1="13" x2="8" y2="13"/>
              <line x1="16" y1="17" x2="8" y2="17"/>
              <polyline points="10 9 9 9 8 9"/>
            </svg>
            <p>
              <span data-lang="fr">Les articles arrivent bientot. Revenez nous voir!</span>
              <span data-lang="en">Articles are coming soon. Stay tuned!</span>
            </p>
          </div>

          """
DEBUT, FIN = "<!-- ARTICLES:DEBUT -->", "<!-- ARTICLES:FIN -->"
_SLUG = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]{3,80}$")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Chemin relatif d'une ressource : la page vit dans articles/, d'où le ../
_RELATIF = re.compile(r'\b(href|src)="(?!https?:|/|#|data:|mailto:|tel:|\.\./)([^"]+)"')
_URL_SOURCE = re.compile(r"^https://([a-z0-9-]+\.)*(canada\.ca|gc\.ca|revenuquebec\.ca|quebec\.ca)/\S*$")


def date_longue(iso):
    a, m, j = iso.split("-")
    return f"{int(j)}{'er' if j == '01' else ''} {MOIS[int(m) - 1]} {a}"


def lire():
    articles = []
    for f in sorted((RACINE / "articles" / "donnees").glob("*.json")):
        a = json.loads(f.read_text(encoding="utf-8"))
        s = a.get("source") or {}
        if not (_SLUG.match(a.get("slug", "")) and _DATE.match(a.get("date", ""))
                and a.get("titre") and a.get("corps") and _URL_SOURCE.match(s.get("url", ""))):
            raise SystemExit(f"{f.name} : champs manquants ou invalides (slug, date, titre, corps, source.url officielle)")
        articles.append(a)
    return sorted(articles, key=lambda a: (a["date"], a["slug"]), reverse=True)


def blocs(corps, titre):
    """Paragraphes et listes « – » ; la première ligne est retirée si c'est le titre."""
    lignes = corps.replace("\r\n", "\n").strip().split("\n")
    if lignes and lignes[0].strip() == titre.strip():
        lignes = lignes[1:]
    html, liste = [], []
    for bloc in re.split(r"\n\s*\n", "\n".join(lignes).strip()):
        items = [l.strip() for l in bloc.split("\n") if l.strip()]
        if items and all(l.startswith(("– ", "- ")) for l in items):
            liste = "".join(f"<li>{escape(l[2:])}</li>" for l in items)
            html.append(f"<ul>{liste}</ul>")
        elif items:
            html.append(f"<p>{escape(' '.join(items))}</p>")
    return html


def resume(a):
    for b in blocs(a["corps"], a["titre"]):
        if b.startswith("<p>"):
            texte = unescape(re.sub(r"<[^>]+>", "", b))
            return texte if len(texte) <= 220 else texte[:217].rsplit(" ", 1)[0] + "…"
    return ""


def page(a, gabarit):
    url = f"{SITE}articles/{a['slug']}.html"
    s = a["source"]
    titre, desc = escape(a["titre"]), escape(resume(a))
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Article", "headline": a["titre"],
        "datePublished": a["date"], "inLanguage": "fr-CA", "mainEntityOfPage": url,
        "author": {"@type": "Organization", "name": "Affaire de Chiffres"},
        "publisher": {"@type": "Organization", "name": "Affaire de Chiffres"},
        "isBasedOn": s["url"]}, ensure_ascii=False).replace("</", "<\\/")
    corps = "\n          ".join(blocs(a["corps"], a["titre"]))
    source = escape(s.get("nom") or "Source officielle")
    if s.get("date") and _DATE.match(s["date"]):
        source += f", {date_longue(s['date'])}"
    main = f"""<main id="contenu-principal" role="main">
    <section class="articles-hero">
      <div class="articles-hero-inner">
        <p class="articles-hero-desc"><time datetime="{a['date']}">{date_longue(a['date'])}</time></p>
        <h1>{titre}</h1>
      </div>
    </section>
    <section class="articles-section">
      <div class="articles-inner article-corps">
          {corps}
          <p class="article-source">Source : <a href="{escape(s['url'])}" target="_blank" rel="noopener noreferrer">{source}</a></p>
          <p class="article-mention">{MENTION}</p>
          <p><a href="articles.html">Tous les articles</a></p>
      </div>
    </section>
    <script type="application/ld+json">{ld}</script>
  </main>"""
    h = re.sub(r"<main\b.*?</main>", lambda _: main, gabarit, count=1, flags=re.S)
    h = re.sub(r"<title>.*?</title>", f"<title>{titre} | Affaire de Chiffres</title>", h, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description"[^>]*content=")[^"]*', lambda m: m.group(1) + desc, h, count=1)
    h = re.sub(r'(<meta (?:property="og|name="twitter):(?:title)"[^>]*content=")[^"]*', lambda m: m.group(1) + titre, h)
    h = re.sub(r'(<meta (?:property="og|name="twitter):(?:description)"[^>]*content=")[^"]*', lambda m: m.group(1) + desc, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h, count=1)
    h = h.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', h, count=1)
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", h)   # article en français seulement
    h = h.replace('aria-current="page"', "")
    h = h.replace('data-autre-langue="en/articles.html"', 'data-autre-langue="../en/articles.html"')
    return _RELATIF.sub(lambda m: f'{m.group(1)}="../{m.group(2)}"', h)


def carte(a):
    return (f'<a class="article-carte" href="articles/{a["slug"]}.html" data-categorie="{escape(a.get("categorie", "linkedin"))}">'
            f'<time class="article-carte__date" datetime="{a["date"]}">{date_longue(a["date"])}</time>'
            f'<h2 class="article-carte__titre">{escape(a["titre"])}</h2>'
            f'<p class="article-carte__resume">{escape(resume(a))}</p></a>')


def remplacer(texte, contenu, fichier):
    if DEBUT not in texte or FIN not in texte:
        raise SystemExit(f"{fichier} : marqueurs {DEBUT} / {FIN} absents")
    avant, reste = texte.split(DEBUT, 1)
    return avant + DEBUT + contenu + FIN + reste.split(FIN, 1)[1]


def main():
    articles = lire()
    gabarit = (RACINE / "articles.html").read_text(encoding="utf-8")
    dossier = RACINE / "articles"
    for vieux in dossier.glob("*.html"):
        vieux.unlink()
    for a in articles:
        (dossier / f"{a['slug']}.html").write_text(page(a, gabarit), encoding="utf-8")
    if articles:
        grille = ("\n          <p class=\"articles-langue\" data-lang=\"en\">Our articles are published in French.</p>\n          "
                  + "\n          ".join(carte(a) for a in articles) + "\n          ")
    else:
        grille = VIDE
    (RACINE / "articles.html").write_text(remplacer(gabarit, grille, "articles.html"), encoding="utf-8")
    print(f"{len(articles)} article(s) dans articles.html. Lancer ensuite : python3 scripts/generer_en.py")


if __name__ == "__main__":
    main()
