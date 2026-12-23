# DEVLOG — Conversion overhaul

Build-by-build log of the SUPERPLAN execution. Newest entries on top.

---

## 2026-12-23 : détection des secrets (KS-04)

- Flux `.github/workflows/securite.yml` : gitleaks (dossier et historique) à chaque poussée et PR ; refus d'un nom d'hôte interne ou d'une adresse privée. Contenu du site inchangé.
- `.gitleaksignore` : un faux positif (lien d'affiliation public).
- Le flux détecte après la poussée ; il ne la bloque pas. Le blocage à la poussée est un réglage GitHub.

## 2026-12-23 — Provenance de chaque réservation et programme d'affiliation retiré

- **Provenance** : chaque lien Bookings du site porte un `RefID` qui nomme la page (`SITE_accueil`, `SITE_en_accueil`, `SITE_comptable-sage`, etc.), lu dans la colonne « Tracking data » de l'export Bookings. `rendez-vous.html` garde le code de l'annonce ou du lien (`utm_content`), sinon `SITE_rendez-vous`. Aucun témoin ni nouveau script.
- **Politique** (accueil FR/EN, forfait Complet) : sections 2 et 3, la page ou le lien est joint à la réservation, et non seulement l'annonce.
- **Programme d'affiliation retiré** (choix de Charles) : `devenir-affilie.html`, périmée, redirige vers l'accueil ; `affiliate.js` est supprimé, avec son événement GA4 `booking_click` (le `RefID` mesure les réservations), et `consentement.js` efface l'ancien code gardé dans le navigateur.

## 2026-12-21 — Pixel Meta activé sur la page des publicités, avec accord distinct

- **consentement.js** : un choix par fin (Loi sur le privé, art. 8.1 et 14). Le pixel Meta (ensemble de données ADC-ads) a sa propre case, non cochée, et n'est chargé que sur `rendez-vous.html` (`<html data-pixel-pub>`) après l'accord ; les autres pages gardent le bandeau Google Analytics, sans nouvelle consultation. `autoConfig` désactivé : visite et ouverture du calendrier seulement.
- **Politique** (accueil FR/EN, forfait Complet) : sections 4 et 5, communication à Meta, usages et conservation.
- **Page des publicités** : bandeau à droite sur ordinateur et, sous 900 px, dans la page sous le bouton de réservation, pour ne pas le cacher.
- **Retrait** : un refus fait dans un autre onglet, ou avant un retour par le bouton Précédent, décharge aussi les scripts et efface les témoins.
- Politique, section 4 : accord à Google Analytics décrit sans nommer un bouton précis (approuvé par Charles).

## 2026-12-21 — Page rendez-vous : titre sans emphase sur le CPA

- Choix de Charles (carte) : « prise en charge par une équipe branchée et techno. »

## 2026-12-21 — Page rendez-vous : section « En 30 minutes » retirée

- Demandes de Charles : section retirée de `rendez-vous.html`, avec son style ; bouton « Afficher le calendrier » en noir à texte orange, police +2 pt ; ligne « Appel-vidéo de 30 minutes · Sans frais · Sans engagement » retirée sous le bouton du hero.

## 2026-12-21 — Réservations suivies par annonce (Microsoft Bookings)

- **rendez-vous.html** : le code de l'annonce (`utm_content`, sinon `utm_campaign`) est joint à la réservation par le paramètre `RefID` de Microsoft Bookings (documenté par Microsoft ; caractères permis : lettres, chiffres, `_`, `-`). Il ressort dans la colonne « Tracking data » de l'export Bookings. Aucun témoin ni envoi à Meta : le code nomme l'annonce, pas la personne.
- **Politique** (accueil FR/EN, forfait Complet) : sections 2 et 3, nom de l'annonce joint à la réservation.
- Le pixel Meta reste inactif (`consentement.js` inchangé).

## 2026-12-19 — Clientèle : entrepreneurs et entreprises du Québec

- Demande de Charles : le nombre d'employés (« 5 à 25 ») est retiré ; « les entrepreneurs et entreprises du Québec » / « Quebec entrepreneurs and businesses » dans le hero de l'accueil, la page rendez-vous et les pages par logiciel (descriptions et hero, via `pages_logiciels.py` et `generer_en.py`).
- Revue de code (sous-agent) : restes corrigés. JSON-LD des pages par logiciel (`audience` : `audienceType` au lieu de 5 à 25 employés, traduit en anglais), descriptions de l'accueil (meta, og, twitter, AccountingService) et de rendez-vous.html, FAQ (« 1 à 25 employés » retiré). Les titres gardent « PME » (mot-clé de recherche).

## 2026-12-19 — Revue des commits du 18-19 déc. : code mort retiré

- `script.js` : mise à jour des placeholders et du select de service des anciens formulaires, pré-remplissage du service par l'adresse (`#contact?service=`) et calculateur d'économies (ROI) retirés : aucun élément visé n'existe dans les pages.
- `styles.css` : règles de validation des formulaires (`.champ-erreur`, `.champ-invalide`, `.champs-obligatoires`) retirées.

## 2026-12-19 — Suites de la revue de code (SI2, SI3, SI4)

- **SI2** : `admin-affilies.html` retiré du dépôt public (authentification côté navigateur, mot de passe par défaut en clair).
- **SI3** : polices Inter et Inter Tight auto-hébergées (`fonts/`, latin et latin-ext, SIL OFL 1.1) ; plus aucune requête vers Google Fonts avant le consentement (toutes les pages et `pages_logiciels.py`).
- **SI4** (Code de déontologie des CPA, art. 91) : forfait-complet.html, « conforme Loi 25 » retiré de la statistique, « Temps de réponse garanti » → « Délai de réponse visé (jours ouvrables) », carte 01 → « Une personne vous répond » / « Nous visons une réponse en 24 h ouvrables » ; faq.html, « garantit la continuité » et « garantie de réponse » reformulés (texte et balisage).

## 2026-12-19 — Notes Markdown non publiées

- `_config.yml` : GitHub Pages (Jekyll, avec le module « optional front matter ») publiait les `.md` du dépôt comme pages du domaine (ex. `/DEVLOG.html`). `CLAUDE.md`, `DEVLOG.md`, `SUPERPLAN.md`, `articles/donnees/LISEZMOI.md` et `scripts/` sont exclus de la publication ; ils restent lisibles dans le dépôt public.

## 2026-12-19 — Responsable sans nom

- Politique (accueil FR/EN, modale du forfait Complet, connecteur QuickBooks) : nom du responsable retiré à la demande de Charles ; titre + conseils@ publiés, « Le nom du responsable est communiqué sur demande » (Loi 25, art. 3.1 : titre et coordonnées, le nom n'est pas exigé).

## 2026-12-19 — Politique de la page du forfait Complet

- forfait-complet.html : la modale gardait la politique du 5 avril 2026 (consentement présumé, aucun bandeau) ; remplacée par le texte à jour de l'accueil (responsable : Luc Pilon, CPA, conseils@, à la demande de Charles).

## 2026-12-18 — Funnel simplifié : Bookings seulement

- Formulaire « Ou écrivez-nous » et section Infolettre retirés de l'accueil ; gestionnaire Formspree retiré de `script.js` et styles `.adc-form*` / `.adc-infolettre*` de `home.css`. Le courriel conseils@ reste affiché.
- Politique de confidentialité (FR, EN) : mentions des formulaires, de l'infolettre et de Formspree retirées ; date au 18 décembre 2026.
- Contact : « Heures 9 h – 17 h » remplacé par les plages de rendez-vous Bookings (lun – ven 18 h 15 – 22 h, sam – dim 10 h – 17 h), aussi dans `openingHoursSpecification`.

## 2026-12-16 — Session 9 : passe de déontologie (Code de déontologie des CPA, art. 91)

- **faq.html** : « données hébergées sur des serveurs canadiens, chiffrées de bout en bout, 2FA par défaut » remplacé par le secret professionnel (art. 39-40) et le renvoi à la politique (fournisseurs hors Québec) ; « vraie différence dès le premier mois », « meilleurs tarifs partenaires », « coût total tout inclus », « Aucune surprise », « continuité parfaite », « Aucune interruption » retirés ou ramenés à des faits (FR, EN et balisage FAQ).
- **forfait-complet.html** : « Service tout-inclus » → « Comptabilité, fiscalité et accompagnement » ; carte « Données au Canada, conforme Loi 25 » → « Secret professionnel ».
- **Forfaits Essentiel et Complet** (carte « Uniformiser ») : même libellé dans les deux forfaits, « Intégration technologique et accompagnement » et « États financiers annuels » (accueil et page du forfait Complet, FR et EN).
- **forfait-complet.html** (carte « Retirer la mention ») : « Sans frais d'installation » retiré (pastille du hero et carte 02, devenue « Mois par mois »), car le Démarrage de 750 $ est facturé une fois (art. 93).
- **Premium** (carte) : « Gestion de la trésorerie et analyse financière (FP&A) selon vos besoins ».

## 2026-12-14 — Articles : publications approuvées dans le CRM

- **`scripts/articles.py`** : lit `articles/donnees/*.json` (textes approuvés par un CPA dans la page Publications du CRM, v2.33.0), génère `articles/<slug>.html` (en-tête, pied, consentement et scripts repris d'`articles.html`, chemins en `../`, données structurées Article, source officielle et mention « information générale ») et remplace la grille d'`articles.html` entre les marqueurs `ARTICLES`. Texte échappé. Ordre : `pages_logiciels.py`, `articles.py`, `generer_en.py` (qui ajoute `articles/*.html` au sitemap).
- **Filtres** de la page Articles branchés (`data-categorie` des cartes).
- **pages.css** : bloc « ARTICLES » (cartes sans pastille, filet du haut, titre en serif).
- Aucun article publié dans cette PR : la grille garde son état vide.

---

## 2026-12-14 — Session 8 : consentement (Loi 25) et formulaires Formspree

- **Bandeau de consentement aux témoins** (`consentement.js`, chargé par toutes les pages publiques à la place du code gtag) : Google Analytics n'est chargé qu'après « Accepter » ; « Refuser » a le même poids ; choix gardé dans le navigateur ; lien « Témoins » au bas de chaque page pour changer d'avis. Les suivis d'événements vérifient que `gtag` existe.
- **Formulaires** (accueil) : « Ou écrivez-nous » dans la section Contact (nom, courriel, besoin) et bande noire « Infolettre » en bas de page (nom, courriel, case de consentement non cochée). Un seul formulaire Formspree (`FORMSPREE` dans script.js, `A_REMPLACER` tant que Charles n'a pas donné l'identifiant) ; champ caché `formulaire` pour distinguer les deux ; pot de miel `_gotcha`. L'ancien gestionnaire du formulaire retiré est remplacé.
- **Politique de confidentialité** mise à jour : témoins et GA, Formspree, communication hors Québec, conservation de l'infolettre, retrait du consentement. Ouverture par `index.html#confidentialite` depuis les sous-pages.
- **À compléter par Charles** : identifiant Formspree, adresse postale (LCAP). Responsable de la protection des renseignements personnels : Luc Pilon, CPA, fondateur (demande de Charles, 14 déc.).
- **Version anglaise indexable (lot 4)** : `scripts/generer_en.py` écrit `en/` (accueil, FAQ, articles, 5 pages par logiciel) à partir des textes `data-lang="en"` existants : titre, description, og:*, canonical anglais, chemins corrigés. Pages FR et EN reliées par `hreflang` (fr-CA, en-CA, x-default) ; plan du site bilingue (16 adresses). `langue-page.js` : la langue vient de l'adresse et le bouton FR/EN change de page (les pages sans version anglaise gardent l'ancienne bascule). `script.js` ne réécrit plus le titre ni les balises SEO hors de l'accueil (il écrasait ceux de articles.html). Chemins des logos en JS rendus absolus (`/images/`). **Ordre de génération** : `python3 scripts/pages_logiciels.py && python3 scripts/generer_en.py` après toute modification d'une page.
- **Hero** (Charles) : « cabinet familial » → « cabinet boutique » (hero et À propos, FR/EN) ; lien « Nos services » retiré du hero (accueil et pages par logiciel : un seul appel à l'action, la réservation), sous-titre raccourci, « tout sous le même toit » (les logiciels sont déjà dans la grille). Les tuiles-liens Sage, Odoo et Xero ont maintenant un texte de remplacement (nom accessible du lien, utile aussi pour Google).
- **Conversion, point 2** (Charles, 14 déc.) : KNIME retiré de l'accueil (services, processus, forfait Premium, À propos) et du carrousel de l'ancienne page forfait-complet ; « Depuis 2017 » retiré du texte À propos (FR/EN ; `foundingDate` reste dans le balisage) ; pastille « Populaire » du forfait Complet et son style retirés.
- **À propos** (Charles) : paragraphe de présentation retiré ; le titre est suivi directement du profil du fondateur (trait de séparation retiré) ; nom de l'employeur du fondateur retiré de sa biographie.
- **Forfaits** (Charles) : estimations « ≈ … tout inclus avec logiciels » retirées (les logiciels sont facturés à part) ; intro « tout inclus » → « à tarif fixe » ; la note « logiciels tiers non inclus » reste.
- **Lot A conversion** : client cible dans le sous-titre du hero (« PME du Québec de 5 à 25 employés ») ; section « Vos questions, nos réponses » juste avant le CTA final (5 objections en `<details>` natif, sans JS : prix, contrat, changement de comptable, délai, confidentialité ; faits repris de faq.html, secret professionnel = Code de déontologie des CPA art. 39-40).
- **Vitesse mobile (lot A)** : deux polices seulement (Inter Tight et Inter ; Source Serif 4 et IBM Plex Mono retirées, `--adc-serif` et `--adc-mono` pointent vers elles) ; copies WebP des logos chargés par l'accueil (`scripts/images_web.py`, PNG d'origine gardés pour schema.org et og:image). Poids de l'accueil sur iPhone 13 : 751 Ko → 414 Ko.
- **Lot B : page d'atterrissage des publicités Meta** (`rendez-vous.html`, FR, `noindex`, hors plan du site) : aucun menu ni lien de sortie sauf transparence (forfaits, politique) ; hero noir avec grille de logos sans liens ; « En 30 minutes, vous repartez avec » ; calendrier Microsoft Bookings chargé dans la page au clic seulement (lien de secours vers un nouvel onglet) ; mêmes 5 questions ; pied minimal (Ordre, politique, témoins). Styles `rv-*` en fin de home.css.
- **Pixel Meta prêt mais INACTIF** (`consentement.js`, `META = 'A_REMPLACER'`) : une fois l'identifiant inscrit, texte du bandeau « avec Meta », nouvelle version de consentement (tous reconsultés), pixel chargé après « Accepter » seulement, témoins `_fbp`/`_fbc` effacés au refus ; événement `OuvrirCalendrier` sur la page rendez-vous. Avant d'activer : texte du bandeau approuvé et politique (sections 4 et 5) mise à jour.
- **Garanties** (carte de Charles, 14 déc. 17 h 23 UTC) : « Premier mois satisfait ou remboursé » retiré partout (accueil, page forfait-complet : pastille, liste, carte de garantie, métadonnées) ; titre des forfaits « Un tarif fixe. Zéro facture surprise. » → « Un tarif mensuel fixe, convenu d'avance. » ; forfait-complet « Tout est inclus. Zéro surprise. » → « Ce qui est compris. » (Code de déontologie des CPA, art. 91 et 93).
- **Plan d'action** (Charles) : précisé « pour automatiser votre comptabilité » (forfait Démarrage, question sur le délai, page rendez-vous).
- **Forfait Premium** (Charles) : « Accès direct au fondateur » retiré ; il reste « Réunion de suivi mensuelle ».
- **Forfaits** (Charles) : « Tenue de livres standard / complète » → « Tenue de livres » partout (accueil, forfait-complet).
- **Forfaits** (Charles) : « Réunion de suivi mensuelle » déplacée de Premium vers Complet (Premium la garde par « Tous les services du forfait Complet ») ; Premium : « Génération de rapports mensuels automatisés » ; « Intégration technologique avancée » → « Automatisations et intégration de flux personnalisés » ; nouvelle ligne « Services de gestion de la trésorerie (FP&A) selon vos besoins ».
- **Contact** : « Estimé sur mesure » (anglicisme) → « Estimation sur mesure ».
- **SEO technique, sans changement de design ni de contenu** (demande de Charles, 14 déc.) : image de partage 1200 × 630 (`images/og-affaire-de-chiffres.png`, nom ASCII ; l'ancienne bannière 2512 × 416 était déclarée 1584 × 396) sur toutes les pages ; données structurées reliées par `@id` (`#cabinet`, `#site`), nœud `WebSite`, logo schema.org = version foncée sur fond blanc (`Logo_Square_v1.png`, la blanche était invisible dans Google) ; fil d'Ariane (`BreadcrumbList`) sur les pages par logiciel ; pages anglaises : FAQ, Service, fil d'Ariane et description traduits automatiquement à partir du texte anglais affiché (`generer_en.py`, `donnees_en`) ; `<lastmod>` réel (git) dans sitemap.xml ; logos du hero chargés sans délai (LCP) ; page 404 (noindex, chemins absolus) ; image cassée retirée du pied de articles.html (elle était déjà masquée).
- **Favicon foncée** (carte de Charles, 14 déc. 19 h 30 UTC) : `images/favicon.png` (192 px, carré noir arrondi, logo blanc) et `images/apple-touch-icon.png` (180 px) sur toutes les pages et dans script.js ; l'ancienne icône blanche transparente était invisible sur fond clair et dans Google.

## 2026-12-12 — Session 7 : retouches de Charles (KISS)

- **Pages par logiciel refaites** (demande de Charles) : même hero noir que l'accueil, avec une carte qui montre le logiciel relié au cabinet et le suivi du mois ; cartes de services avec icônes au trait (la première est propre au logiciel) ; section « Ce que nous vérifions » en onglets (clic et flèches du clavier) ; étapes ; questions fréquentes en accordéon (+ données structurées FAQPage) ; fin sur fond noir avec tuiles vers les autres logiciels ; apparition au défilement. Chaque page garde du contenu propre au logiciel (tâche, 3 points vérifiés, 1 question) pour ne pas tomber dans les « pages satellites » des règles anti-spam de Google.

- **Pastilles retirées** : point ambre du hero, numéros encadrés 01-06 des sections, numéros 01-03 des services, puces des libellés, encadré des « Jour 1-7 », pastilles de garanties du forfait Complet, point des repères des sous-pages.
- **Carrousel des logos rétabli** sur fond noir (le design v4 l'avait remplacé par une grille fixe) : défilement continu, pause au survol, liste fixe si l'utilisateur réduit les animations.
- **Approche simplifiée** : retrait de la case « flux comptable » et des six petites cases ; il reste le titre et une carte avec l'appel à l'action.
- **Services** : plus de taux horaires (350 $/h, 250 $/h) ; seul « À partir de 450 $/mois » reste.
- **Boîte « Réserver un appel »** (bas d'écran) : texte et bouton plus grands.
- **Hero** sur fond noir (comme avant le v4), avec une carte sobre des logiciels de comptabilité infonuagique intégrés (QuickBooks Online, Acomba GO, Sage Comptabilité, Odoo, Xero) au lieu de la photo du fondateur. La photo reste dans « À propos ».
- **Bandeau des faits et carrousel** en noir sur toute la largeur (étape intermédiaire, retirés ensuite). Carrousel : Sage et Odoo ajoutés (icônes Simple Icons, CC0, recadrées), KNIME retiré ; « 7 » plateformes devient « 8 ».
- **Approche** réécrite dans un ton factuel (Code de déontologie des CPA, art. 20 et 91) : « Un cabinet familial. Des outils comptables modernes. » et « Votre dossier est supervisé par un CPA. »
- **Carte du hero** : grille de logos qui défile lentement (deux colonnes en sens inverse) avec « Nous nous connectons à vos logiciels et vous accompagnons à chaque étape ».
- **Barre de faits retirée** (année de fondation, 20 ans +, 24 h, 8 plateformes) ainsi que « Depuis 2017 » du hero : jugée inutile et source de confusion.
- **Bande du carrousel de logos retirée** (devenue inutile avec la grille du hero) ; le hero reprend ses coins arrondis en bas.
- **Libellé « Cabinet CPA familial · Montréal » du hero retiré** : pas caché, car du texte masqué pour le référencement va contre les règles anti-spam de Google ; « Montréal » reste dans le titre de la page, la meta description et le balisage LocalBusiness.
- **Section Approche retirée au complet** (et son lien dans la navigation de l'accueil, de la FAQ et des articles).
- **Apparition au défilement** plus marquée sur l'accueil (montée, fondu, léger flou) et en cascade entre éléments voisins ; désactivée si l'utilisateur réduit les animations.
- **Référencement (ICP : PME du Québec de 5 à 25 employés qui utilisent QuickBooks Online, Acomba GO, Sage, Odoo ou Xero)** : titre, meta description, mots-clés et sous-titre du hero réorientés (FR et EN, aussi dans script.js) ; « Fondé en 2017 » retiré des métadonnées ; balisage `knowsAbout` et zone « Québec » ; cinq pages par logiciel (`comptable-*.html`, générées par `scripts/pages_logiciels.py`, balisage `Service`) ; tuiles du hero et pied de page liés à ces pages ; plan du site à jour (forfait-complet reste exclu, il est en noindex).
- **Titre « CPA, CA » remplacé par « CPA »** partout (15 occurrences ; choix confirmé par Charles le 12 déc.) : la Loi sur les comptables professionnels agréés (art. 62) ne prévoyait les titres hérités que jusqu'au 16 mai 2022 ; le Code (art. 97) limite aux titres prévus par la Loi.

---

## 2026-11-26 — Session 6 : design v4 (inspiré de ramp.com, lechiffre.ca, pwc.com/ca)

Demande : revoir le design en s'inspirant de trois sites de référence (consultés par captures, puis retirés de la liste réseau).

### Ce qui est repris de chaque référence
- **Ramp** : fond blanc, cartes gris clair en « bento », titres bicolores (noir + gris), accent unique réservé au CTA (l'ambre de la marque), boutons compacts (rayon 8 px), grille de logos à filets, rangée de faits.
- **Le Chiffre** : hero gris doux à coins bas arrondis, portrait du fondateur en noir et blanc dans une arche, cercles au trait, lien secondaire souligné (« Nos services »).
- **PwC** : titres de tuiles en serif sobre (Source Serif 4) pour Services, Processus et À propos, petits libellés gras, filets et angles nets.

### Fichiers
- **`home.css`** réécrit (jetons `--adc-*` : blanc / gris / encre / ambre ; Inter Tight pour les titres, Source Serif 4 pour les tuiles ; Fraunces retirée).
- **`index.html`** : section Approche passée de deux piliers à une grille bento (2 grandes cases + 6 petites, mêmes textes) ; l'illustration « flux comptable » quitte le hero pour la case Technologie ; lien secondaire « Nos services » dans le hero ; formes géométriques derrière le portrait.
- **`pages.css`** : sous-pages basculées sur les mêmes jetons (hero gris, titres grotesques bicolores, bouton compact).
- Le texte ajouté en session 4 sur Ramp (« encadrer les dépenses… ») est retiré ; Ramp est simplement cité parmi les systèmes intégrés.

### À noter
- La photo du fondateur fait 400 × 400 px : suffisante à l'écran standard, un peu douce sur écran haute densité. Une photo plus grande (idéalement détourée) améliorerait le hero.

---

## 2026-11-26 — Session 5 : sous-pages alignées sur le design v3

- **`pages.css`** (nouveau) : habillage v3 pour `faq.html`, `articles.html`, `forfait-complet.html`, `devenir-affilie.html` — en-têtes papier avec titres Fraunces, repères mono, bouton ambre identique à l'accueil, cartes blanches/encre, carte du forfait Complet en « encre », bandeau CTA sombre au lieu de l'aplat orange.
- Ces pages chargent maintenant `styles.css` → `home.css` (jetons `--adc-*`, nav, pied de page) → `<style>` de la page → `pages.css`. Aucun contenu ni structure modifiés.
- Navigation de FAQ et Articles : mêmes liens que l'accueil (Approche · Services · Forfaits · À propos | Articles · FAQ) + bouton « Réserver un appel ». Forfait Complet : bouton de nav vers `#lp-booking`. Devenir affilié : pas de bouton client (la page vise les affiliés).
- Correctif : le sélecteur FR/EN de FAQ et Articles était invisible (classe `active` sans style).
- Non touché : `admin-affilies.html` (outil interne), `plus-info.html` (redirection).

---

## 2026-11-26 — Session 4 : refonte de la page d'accueil (design v3 — cabinet familial + technologie)

Objectif : repositionner l'accueil pour une clientèle d'entreprise à mandat plus élevé, autour d'un seul message (cabinet familial qui embrasse la technologie) et d'un seul appel à l'action (réservation de 30 min).

### Ce qui change
- **`index.html`** : `<main>` réécrit avec des classes `adc-*`. Sections : Hero → Bandeau preuves (faits + stack) → Approche (pilier familial / pilier technologique) → Services → Processus 90 jours → Forfaits (+ bandeau « Structure plus complexe ? ») → À propos → Contact.
  - Sections « Ce que vous recherchez », « Pourquoi nous » et « Outils » fusionnées dans « Approche » (même contenu factuel, moins de défilement).
  - **Un seul CTA** : tous les boutons mènent au calendrier Microsoft Bookings (`data-event` distincts : `nav_`, `hero_`, `approche_`, `services_`, `forfait_*`, `surmesure_`, `contact_booking_`, `sticky_cta_click`). Les CTA concurrents (« Voir le forfait », « Obtenir mon estimé », « En savoir plus ») sont retirés ; seul un lien texte vers `forfait-complet.html` subsiste.
  - Navigation : Approche · Services · Forfaits · À propos | Articles · FAQ + bouton « Réserver un appel ».
- **`home.css`** (nouveau, chargé seulement par l'accueil, après `styles.css`) : jetons `--adc-*`, Fraunces (titres) + Inter (texte) + IBM Plex Mono (repères techniques), fond papier / encre / ambre.
- **`script.js`** : l'observateur du lien actif suit aussi `.adc-sec` ; meta descriptions et aria-labels mis à jour. Le « scroll snap » ne s'applique plus à l'accueil (il cible `.section`).

### Non touché
- `styles.css` (les autres pages gardent le design v2), contenu des forfaits et des tarifs, politique de confidentialité, balisage Schema.org, GA4.

### À valider par le cabinet
- Le qualificatif « cabinet familial » n'est appuyé à l'écran que par le profil du fondateur : ajouter les autres membres de la famille (nom, titre, photo) dans « À propos ».
- Sous-pages (`faq`, `forfait-complet`, `articles`, `devenir-affilie`) à aligner sur le design v3 dans une étape ultérieure.

---

## 2026-04-10 — Session 3: Ramp-inspired visual rework (design system v2)

User asked for a heavy visual rework, section by section, taking inspiration for **boxes, flow and layout** from Ramp.com. No copy/structure loss — this is a pure design layer on top of the existing conversion-optimized markup.

### Design language extracted from Ramp
- Warm cream background (`#F4EFE5`), near-black ink (`#141414`), subtle 1px borders (`#E6DFD0`), amber accent (`#E8943A`)
- Large display headlines with tight negative letter-spacing, generous section padding (88–160px)
- Eyebrow pills (uppercase label + amber dot) above every headline
- Asymmetric bento grids, minimal shadows, pill-shaped buttons, arrow→ link motifs
- Alternating dark/cream section rhythm

### `styles.css` — v2 design layer (~1000 new lines appended)
- **Tokens (`:root`)**: ~65 new `--v2-*` custom properties (ink, cream, cream-2, line, accent, accent-soft, accent-ink, radii, shadows, `--v2-display-1/2`, `--v2-section-py`, `--v2-container-max`) — isolated from legacy `--couleur-*` to avoid collisions
- **Base overrides**: body cream bg, tightened section padding, display headings
- **Utilities**: `.eyebrow` (pill label with amber dot), `.v2-arrow` (→ link), `.v2-card` (cream / ink / outline variants), `.bento` grid system (`bento-2/3/4`, `bento-asym-3`, `bento-span-2`), `.v2-dark` section modifier
- **Section-specific overrides** for all 13 sections:
  - Hero: 2-col bento `hero-accroche` + `hero-aside` (stat card `+20 ans` + logo wall)
  - Chiffres-clés: 4-col strip with vertical dividers, left-aligned
  - Services: 3 cards with ✓ checkmark `cas-usage`, pill `tarif` blocks
  - Forfaits: 4-col grid (≥1024px), vedette card on ink bg, `bandeau-fondateur` as dark ink card
  - Outils: 2-col logo + benefit chip layout
  - Pourquoi nous: dark bg, 4-col translucent cards
  - Garanties: seamless 4-col grid with internal dividers
  - Comparaison: borderless table, pill pseudo-element chips (inline SVG data URI) — `font-size:0` hides raw ✓/✕/~ glyphs
  - Calculateur ROI: split bento (cream inputs + ink results), `.roi-output` positioned top-right of each champ
  - Roadmap: 4-col timeline with horizontal line decoration + `.roadmap-jour` pills
  - FAQ: divider-style accordion with `+`→`×` marker rotation
  - À propos: dark bg, founder dossier bento
  - Contact: split grid (ink infos + cream form)
- Button refinements (pill `border-radius: 999px`)

### `index.html` — structural changes per section
- **Hero** (~178–260): restructured into 2-col with `hero-accroche` + `aside.hero-aside` (stat card + moved logo wall); added eyebrow "Cabinet CPA · Montréal"
- **Services header**: eyebrow "Services" + "Trois expertises pour reprendre le contrôle de vos chiffres."
- **Forfaits header**: eyebrow "Forfaits" + "Un tarif fixe. Zéro facture surprise."
  - Bandeau fondateur restructured with `.bandeau-fondateur-titre` / `.bandeau-fondateur-desc` wrappers
- **Outils header**: eyebrow "Technologie" + "Les outils qui rendent votre comptabilité invisible."
- **Pourquoi nous**: added `v2-dark` class + eyebrow "Pourquoi nous" + "Un cabinet boutique, pas une usine à dossiers."
- **Garanties header**: eyebrow "Garanties" + "Vous prenez zéro risque. On prend le nôtre."
- **Comparaison header**: eyebrow "Comparaison" + "Trois options. Un seul bon choix."
- **Calculateur header**: eyebrow "Calculateur ROI" + "Faites glisser. Voyez combien vous économisez."
  - Added `.roi-entrees-titre` ("Votre entreprise") and `.roi-resultats-titre` ("Vos économies") wrapper labels
- **Roadmap header**: eyebrow "Processus 90 jours" + "De l'audit à l'autopilote. En 90 jours."
- **FAQ header**: eyebrow "FAQ" + "Tout ce que vous vouliez demander. Sans le jargon."
- **À propos header**: eyebrow "À propos" + "Vingt ans de terrain. Un seul interlocuteur."
- **Contact header**: eyebrow "Contact" + "Parlons-nous. Trente minutes, c'est souvent tout ce qu'il faut."

### Fixes during the rework
- Comparison table was rendering raw ✓/✕/~ text next to the pseudo-element pill chips → hid text with `font-size: 0; line-height: 0;`, let `::before` draw the colored SVG chip alone
- ROI `<output>` was a sibling of the `<label>`, not nested → CSS flex-aligned to top-right via `align-self: flex-end; margin-top: -32px`
- Bandeau fondateur had raw `<strong>`/`<span>` where CSS expected `.bandeau-fondateur-titre`/`.bandeau-fondateur-desc` → wrapped text in the expected classes

### Verification (preview server :8000)
- Body bg confirmed `rgb(244, 239, 229)` (#F4EFE5 cream) ✓
- 13 sections present, 13 `.eyebrow` labels rendered ✓
- All 12 content sections (hero + 11) have eyebrow + refined headline ✓
- Hero offsetHeight: 1128px (bento renders full) ✓
- No console errors or warnings ✓
- Screenshot timed out at 30s (likely large page + async font load) — eval probe used instead for structural verification

### What the user sees now
A coherent Ramp-style layout: warm cream canvas, alternating dark sections for rhythm (hero, chiffres, pourquoi-nous, à-propos), asymmetric bento grids replacing the old centered blocks, eyebrow pills framing every headline, pill-shaped buttons, ink-colored feature cards, and punchier headlines throughout. Legacy structure, copy, and JS behaviour all preserved.

---

## 2026-04-10 — Session 2: Placeholder resolution

Client supplied real values for all `[À DÉFINIR]` placeholders except the phone (deliberately kept private).

### Changes
- **`index.html`**
  - Removed phone `<li>` block from contact card entirely (no phone will be published)
  - Removed `"telephone"` key from `AccountingService`/`LocalBusiness` schema
  - Replaced all 4 `https://calendly.com/[À DÉFINIR]` occurrences (hero, a-propos CTA, contact RDV block, sticky CTA) with Microsoft Bookings URL: `https://outlook.office.com/book/ConsultationGratuite30Minutes@affairedechiffres.com/?ismsaljsauthenabled`
  - CPA Quebec member number now displayed in footer: **A116527** (FR + EN)
  - Footer social LinkedIn, founder profile LinkedIn, and schema `sameAs`/`founder.sameAs` all updated to `https://www.linkedin.com/in/affaire-de-chiffres-b327ab3b7/`
  - **Tax planning** service card: `À partir de 450 $ / mandat ponctuel` → `350 $ / heure` (tarif-detail: "Mandat ponctuel ou forfait annuel · Soumission gratuite en 24 h")
  - **Tech integration** service card: `À partir de 1 200 $ / implantation` → `250 $ / heure (hors forfait)` (tarif-detail: "Inclus sans frais additionnels dans les forfaits Complet et Premium")
- **`SUPERPLAN.md`**
  - Friction section: "Phone number visible" line swapped for "Microsoft Bookings link"
  - Removed Pillar 9 "Analytics & measurement" (deferred analytics block) — renumbered Technical polish to 9
  - Replaced "What needs your input later" list with a "Live values (resolved)" block

### Verification
- No `[À DÉFINIR]` remains in `index.html`
- Existing preview server reused; no new JS errors
- All 4 Bookings links resolve correctly

---

## 2026-04-10 — Session 1: Conversion overhaul kickoff

### Context
Pre-audit found a clean, bilingual, accessible site but with several conversion leaks: broken CPA badge, dead LinkedIn link, no phone, evasive pricing on 2/3 service cards, generic CTAs all pointing to one form, no FAQ, no differentiator section, no comparison, sole-founder concern not addressed, wheel-snap scroll hijack felt broken on trackpads, broken `data-cible` text counter on a non-numeric value.

### Plan
See `SUPERPLAN.md`. Phases 1–3 in this session. Phase 4 (lead magnets, video, analytics, content engine) requires external assets and is deferred.

### Placeholders requiring user input
Tagged `[À DÉFINIR: ...]` in the code so they're easy to find:
- Phone number
- CPA Québec member number
- Calendar booking URL (Cal.com / Calendly)
- Real prices for "À partir de" on Tax Planning, Tech Integration, Démarrage tier
- LinkedIn Company Page URL (footer)
- GA4 / Microsoft Clarity IDs

### Changes

#### `index.html`
- Added `hreflang` link tags (`fr-ca`, `en-ca`, `x-default`) after canonical
- Updated nav menu: added `Pourquoi nous`, `FAQ` entries (FR + EN)
- **Hero CTA** swapped to Calendly RDV URL (`[À DÉFINIR : URL Cal.com]`) with rassurance line "30 min gratuites · sans engagement · réponse en 24h"
- **Service cards** (3): replaced "Chaque situation est unique" with `À partir de $X` pricing block (`tarif-a-partir / tarif-suffixe / tarif-detail`); CTAs now carry URL hash params (`#contact?service=fiscalite`, `tech`, `comptabilite`)
- **Forfaits section**:
  - Added `Programme Membre Fondateur` banner (`bandeau-fondateur`) with 12/20 places counter
  - Added 4th tier `Démarrage` ($750 one-time cleanup + first month)
  - Added all-in pricing `forfait-prix-detail` notes on each forfait (incl. typical software passthroughs)
  - Updated Premium with founding-member access bullet + URL hash
- **6 new sections** inserted between `#outils` and `#a-propos`:
  - `#pourquoi-nous` — 4 differentiator cards (CPA senior, Tech-first, Bilingue, Forfaits fixes)
  - `#garanties` — 4 numbered guarantees (24h response, money-back 1st month, no commitment, Loi 25)
  - `#comparaison` — 7-row table DIY / freelance / ADC
  - `#calculateur` — ROI calculator (2 sliders × 3 outputs)
  - `#roadmap` — 90-day onboarding (Day 1-7 / 8-30 / 31-60 / 61-90)
  - `#faq` — 15 questions in `<details>`/`<summary>` accordion
- **Contact section**: added phone block `[À DÉFINIR : (514) 555-0000]`, business hours, Calendly RDV CTA block
- **Founder profile**: corrected "CA, CPA" → "CPA"; expanded bio; added `profil-points` bullet list
- **Footer**: fixed broken LinkedIn href; replaced broken CPA Quebec badge image with text+link block to the Order's directory
- **Schema.org**: upgraded to `@graph` with `AccountingService` + `LocalBusiness` (telephone, founder Person, sameAs LinkedIn, openingHoursSpecification); added `FAQPage` schema with 6 Q&A
- **Sticky CTA bar** appended just before `</main>` (FR/EN toggle)
- **Service select** (FR + EN): added `Démarrage` and `Programme Membre Fondateur` options
- Added `loading="lazy"` to all below-fold images (15/18 images now lazy)

#### `script.js`
- Disabled `initialiserSnapScroll()` call (wheel-hijack hurts trackpad UX; function kept for future)
- Added init calls: `initialiserPreRemplissageService()`, `initialiserCalculateurROI()`, `initialiserFAQ()`, `initialiserStickyCTA()`
- New `appliquerServiceDepuisHash()` reads `#contact?service=X` and pre-fills both FR/EN selects via `mappingService`
- New `initialiserCalculateurROI()` — formula: 2 min/transaction × 80% time-reduction; $35/h junior cost; $52k+ in-house annual benchmark
- New `initialiserFAQ()` — accordion behavior, accessible toggle
- New `initialiserStickyCTA()` — shows after hero, hides while in `#contact` section, uses `sticky-cta-visible` class

#### `styles.css`
- Appended ~700 lines covering all new components:
  - `.pourquoi-grille` 1→2→4 columns responsive
  - `.garanties-grille` 1→2 columns, numbered cards on charcoal bg
  - `.comparaison-tableau` with `td-oui`/`td-non`/`td-partiel`/`td-mise-en-avant`
  - `.roi-grille` 1→2 columns + custom range slider styling
  - `.roadmap-etapes` 1→2→4 with `.roadmap-jour` pill badge
  - `.faq-item` with custom `+`→`×` rotation marker on `[open]`
  - `.bandeau-fondateur` (gradient amber, counter)
  - `.forfait-prix-suffixe`, `.forfait-prix-detail`, 4-column forfaits at `min-width: 1024px`
  - `.tarif-a-partir`, `.tarif-suffixe`, `.tarif-detail` for service cards
  - `.sticky-cta` with slide-up `translateY(150% → 0)` transition + `.sticky-cta-visible`
  - `.profil-points` (founder bullet list)
  - `.footer-cpa-lien` (replaces broken badge)
  - `.contact-icone`, `.contact-rdv`, `.btn-rdv`, `.hero-rassurance`

### Verification (preview server :8000)
- 13 sections present, all 6 new sections render at full height
- 4 forfaits render in 4-column grid at 1280px viewport
- ROI calculator reactive: slider 400 transactions → 11 h, $373 saved
- FAQ accordion: 15 items, `<details>` toggle works
- Service URL hash pre-fill: `#contact?service=fiscalite` → both FR/EN selects updated
- Sticky CTA: appears on scroll past hero, hides in contact (verified via class toggle + computed transform)
- Schema validates: `AccountingService` + `LocalBusiness` graph + separate `FAQPage`
- hreflang `fr-ca`/`en-ca`/`x-default` present
- 15/18 images carry `loading="lazy"` (3 above-fold eager)
- No JS console errors

### Phase 4 deferred (needs external assets)
- PDF lead magnets (Guide fiscal PME, Calculateur salaire vs dividendes, Checklist 10 erreurs)
- 5 cornerstone articles for `articles.html` revival
- GA4 + Microsoft Clarity instrumentation
- Loi 25 cookie consent banner
- Founder intro video

## 18 déc. 2026 : pages de l’ADC Connector (ex-Claude Connector) pour Intuit
- `connecteur-quickbooks/confidentialite.html` et `conditions.html` (FR + EN, noindex, hors menu et hors sitemap) : URL exigées par Intuit (App details > EULA et politique de confidentialité) pour les clés de production du QBO Connector, déclaré « public, non listé » (choix de Charles du 18 déc.). Textes de conformité : publication sur carte.
