# Règles du dépôt adc-site

Site public d'Affaire de Chiffres (affairedechiffres.com), HTML statique publié par GitHub Pages à chaque fusion dans `main`. Fil propriétaire : « Site web ADC ».

**Ce dépôt est PUBLIC.** Rien sur l'infrastructure interne (serveurs, ports, noms d'hôtes, apps internes), aucun secret, aucun brouillon, aucun renseignement personnel.

## Contexte commun

Les règles communes du cabinet sont dans `../adc-stack/CLAUDE.md` quand ce dépôt est cloné à côté. Rappels qui valent même sans lui : français québécois, explications impartiales et sources citées ; textes de conformité (politique, consentement, allégations au sens du Code de déontologie) sur carte de Charles. Les fusions (= publications) sont automatiques après une revue de code dont les correctifs sont appliqués (choix de Charles, 19 déc. 2026).

## Commandes

- Générateurs, dans l'ordre : `python3 scripts/pages_logiciels.py`, `python3 scripts/articles.py`, `python3 scripts/generer_en.py` (réécrit le sitemap). `scripts/images_web.py` produit les copies WebP.
- Journal : `DEVLOG.md`, entrée la plus récente en haut.

## Règles de contenu

- Ton conforme au Code de déontologie des CPA (art. 91, 93, 94) ; « CPA » seulement ; aucune promesse non démontrée ; logiciels facturés à part (jamais « tout inclus »).
- Simple : un seul appel à l'action, aucun élément « IA », aucune pastille ni surtitre.
- Prise de rendez-vous par Bookings seulement (18 déc. 2026). Les heures affichées suivent les plages Bookings.
- Politique de confidentialité : responsable désigné par son titre et `conseils@`, sans nom (19 déc. 2026).
- Articles : seulement des textes approuvés et exportés du CRM ; le texte est échappé.
- Version anglaise générée par `generer_en.py` ; garder FR et EN alignés.
