# Fil SITE & TECH — domaine, mail pro, site vitrine, programme d'envoi, admin

Lire d'abord `claude/00-pilote.md` (§ 2 et 3).

## Rôle
Tout ce qui est outil, compte ou réglage de JLC Service, plus l'administratif de la micro-entreprise.
**Ne fait pas** : le site d'un client (→ Production), le contenu des réseaux et de la fiche Google (→ Visibilité).
**Règle** : ne jamais saisir d'identifiant ni de mot de passe ; Jul le fait lui-même.

## Docs du fil
- `claude/envoi-auto.gs` : ancien programme d'envoi Apps Script (v8.1) — NON installé, remplacé par la tâche planifiée.

## État (26/11)
**Domaine jlc-service.fr** (OVH, compte ko109908-ovh, acheté le 23/11, renouvellement auto le 23/11/2027)
- DNS : 4 A vers GitHub Pages, `www` en CNAME `lrcttt.github.io.`, fichier CNAME dans `lrcttt/maquette`. La vitrine répond en HTTPS.

**Mail pro contact@jlc-service.fr (Zimbra Starter gratuit, 15 Go) — créé le 26/11 18 h 33**
- Organisation Zimbra « JLC Service », domaine jlc-service.fr en configuration DNS recommandée : MX vers Zimbra, SPF `include:mx.ovh.com`, DKIM (2 CNAME `ovhmo-selector-1/2._domainkey`). Diagnostics OVH : MX, SPF, DKIM « Configuration OK ».
- DMARC ajouté le 26/11 : `_dmarc` TXT `v=DMARC1; p=none; rua=mailto:contact@jlc-service.fr`.
- Webmail : https://webmail.mail.ovh.net/ (mot de passe connu de Jul seul).
- Suite : test d'envoi vers Gmail (en-têtes : SPF/DKIM/DMARC = pass), signature, puis envois de prospection progressifs depuis cette adresse (5/jour la 1re semaine).

**Site vitrine** (v2.2, jugé « pas mal » le 23/11 : on n'y touche plus)
- 15 pages + 7 démos 100 % fictives, aucun prix, téléphone retiré. Aperçu : https://claude.ai/artifact/4mhe4zm5SSE2L4o5pbbCC8
- Formulaires Tally : 0Veab9 (demande de maquette), PRDyMb (question).

**Envoi des mails de prospection (depuis le 25/11)**
- **Tâche planifiée « JLC — envoi d'une maquette »** (trig_018caWGTGU8Wxmpspyc2cw4o), lun.–sam. à HH:23 (8-11 h, 13-17 h), 1 brouillon par passage, envoyé TEL QUEL par draftId, ≤ 10/jour, ≥ 40 min d'écart. N'envoie que les brouillons équipés (`alt="Aperçu de la maquette"`, lien jlc-service.fr). Se désactive seule en cas de rebond ou si les liens sortent en google.com/url. 26/11 : 9 envois.
- **Format d'un brouillon équipé** : lien maquette `https://jlc-service.fr/<dossier>/`, juste dessous l'image hébergée `https://jlc-service.fr/<dossier>/apercu.jpg` (largeur 300, cliquable), signature « … Création de sites internet · jlc-service.fr (lien) · 06 98 23 23 35 · SIREN … ».
- **Méthode d'équipement** : dans Gmail web (`mail.google.com/mail/u/1/`), ouvrir le brouillon par `#drafts?compose=<thread-a…%2Bmsg-a…>`, modifier le DOM du `div[aria-label="Corps du message"]` sans innerHTML, événement `input`, puis clic `[aria-label="Enregistrer et fermer"]`. Vérifier par list_drafts FULL.
- **Piège connecteur Gmail** : tout mail ou brouillon créé avec contenu par le connecteur a ses liens réécrits en `google.com/url?q=…`. Ne jamais créer de mail de prospection par le connecteur.
- 26 anciens brouillons (sans « Je crée des sites pour ») : jamais envoyés ; 7 sans `apercu.jpg`. À trancher par Jul.

**Outils**
- Maquettes : GitHub Pages, dépôt public `lrcttt/maquette` (noindex). Visites : GoatCounter (julianjulian.goatcounter.com).
- Sites clients : Cloudflare (gratuit). Espace gérant : Supabase `julian-lorcet-web` (plan gratuit). Paiement prévu : Stripe + SEPA.

**Micro-entreprise**
- Créée le 17/11/2026. SIREN 132 892 753 (SIRET … 00014). « TVA non applicable, art. 293 B du CGI » sur chaque facture. Accord Orano du 02/11.

## À faire
1. Test d'envoi contact@jlc-service.fr → Gmail, vérifier SPF/DKIM/DMARC « pass » ; signature Zimbra.
2. Décider : envois de prospection depuis contact@ (via Zimbra) ou rester sur Gmail.
3. Jul : GitHub → dépôt `maquette` → Settings → Pages → « Enforce HTTPS ».
4. Mentions légales du site : nom et adresse (ou domiciliation) manquants.
5. Vérifier l'adresse du contact titulaire chez OVH (« tue » au lieu de « rue » ?). Demander l'ACRE.

## Pour le Pilote (3 lignes max)
- 26/11 : contact@jlc-service.fr créé (Zimbra), SPF/DKIM/DMARC en place. Décision à prendre : passer la prospection sur cette adresse.

## Journal (10 lignes max)
- 24/11 : fiche créée.
- 25/11 : tâche planifiée d'envoi créée ; 40 brouillons équipés.
- 26/11 : Zimbra configuré, contact@jlc-service.fr créé, DMARC ajouté ; diagnostics MX/SPF/DKIM OK.
