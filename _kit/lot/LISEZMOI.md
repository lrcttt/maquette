# Kit « lot » — maquette une page à partir de la fiche Google (02/12/2026)

Chaîne complète pour un commerce sans site : fiche Google Maps → photos → page → 3 captures → brouillon Gmail.

1. `nav-maps.js` : dans le navigateur intégré, sur la fiche Maps. Donne infos + planche contact. `GET({hero:3,side:0,...})` puis `NEXT()` jusqu'à `_left:0`.
2. `python3 rd.py <bout du nom du fichier résultat> <cle>` : décode chaque résultat dans `/home/claude/lot/<cle>/` (hero.jpg, side.jpg, …).
3. Copier `exemple-klein.py`, remplir (rien d'inventé : textes de la fiche Google / page Facebook, avis réels). `h=None` si aucun horaire connu (voir `exemple-coin-sans-horaires.py`). `slug='xxxxxx-nom'` pour regénérer une page existante sans changer son adresse. `python3 <cle>.py` écrit le dossier dans le dépôt et affiche le slug.
4. `node shot.js <slug>` : captures 390 / 820 / 1280 dans /tmp + `apercu.jpg` ; signale tout débordement. Regarder les captures avant de publier.
5. Commit + push, attendre ~1 min, vérifier 200 sur la page et sur apercu.jpg.
6. `nav-gmail.js` : MK2 puis POS dans Gmail web u/1 ; destinataire tapé au clavier ; contrôle `list_drafts` (destinataire, lien jlc-service.fr, pas de google.com/url).

Critères : note ≥ 4,3, ≥ 15 avis, ≥ 5 vraies photos, aucun site (ollca, pourdebon, eatbu, saasfood, Google Sites = site), hors 50 et 14, anti-doublon dans les deux boîtes.
Google bloque les recherches `site:facebook.com` après ~10 requêtes rapprochées (page « sorry ») : espacer, 4 à 5 par quart d'heure.
