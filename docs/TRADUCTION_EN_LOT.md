# Traduction en un lot · Alpha 30

Le catalogue unifié contient les 7 642 champs indexés extraits des DTX, événements et crédits. Il conserve les sources JP/EN, identifiants stables, offsets, contrôles, liens script/texte, limites et traductions existantes. Les doublons partagent une empreinte de source, sans supprimer leurs emplacements ni présumer que leur contexte est identique.

Les textes complets extraits restent dans les fichiers locaux. Le dépôt public fournit les outils pour les reproduire depuis les images JP et EN fournies par le mainteneur.

## Exporter, traduire et reconstruire

```powershell
python tools/translation_workspace.py export jp.nds en.nds translations/alpha-30.json extracted/catalogue-complet.json
python tools/translation_workspace.py compile jp.nds extracted/catalogue-complet.json build/manifeste-complet.json
python tools/build_localization.py jp.nds build/manifeste-complet.json build/fr-lot.nds
python tools/build_patch.py jp.nds build/fr-lot.nds patches/fr-lot.xdelta
```

Après export, compléter les champs `fr` du catalogue. Une valeur `null` laisse la source intacte. Ne pas changer les identifiants, les sources, `brut_hex` ou `source_sha256`. Le compilateur refuse une source divergente, des doublons et un catalogue auquel il manque une entrée. Les 349 traductions Alpha 30 sont déjà préremplies. Les 6 458 champs restant à traduire comprennent des marqueurs et du débogage : ils ne représentent pas autant de phrases destinées au joueur. Les 835 champs vides ou composés d’espaces sont explicitement classés.

Les textes français doivent conserver les contrôles d’origine hors retour à la ligne. Les nouvelles lignes utilisent un retour réel ou `<FF21>`. Les options `nftr`, `limite_px` et `limite_lignes` peuvent être renseignées après connaissance des fenêtres ; une limite inconnue ne doit pas être présentée comme validée.

Les crédits sont réinsérés dans des champs fixes de 256 octets, avec 255 octets maximum avant le zéro terminal. Les métadonnées et les autres champs restent intacts. Une queue opaque non nulle après le zéro est refusée. Les noms des personnes et sociétés des crédits n’ont pas été modifiés dans les lots Alpha 26–30.

## Audit au-delà des index

```powershell
python -m pip install ndspy==4.2.0
python tools/text_audit.py jp.nds extracted/audit-brut.json
```

ndspy est nécessaire à la décompression des overlays dans cet audit seulement. Le constructeur et le catalogue indexé utilisent la bibliothèque standard Python. Sans ndspy, l’outil signale que les overlays restent non décompressés.

L’audit parcourt 15 270 ressources ou sous-ressources, dont 4 847 conteneurs DPK, NARC ou LZ10. Les trois overlays ARM9 sont décompressés et leurs tailles correspondent aux tailles RAM déclarées. ARM9, ARM7, les titres UTF-16 de bannière et les fichiers NitroFS sont inventoriés. Les signatures DPK sont reconnues par leur contexte de fichier, avant une éventuelle signature LZ10 ambiguë.

Les 218 104 candidats bruts sont des détections heuristiques, majoritairement du bruit binaire. Ce nombre n’est pas un nombre de textes. Cinq sous-ressources ayant une signature LZ10 ambiguë sont signalées avec erreur. Les titres de bannière sont identifiés ; les autres candidats demandent un examen humain avant toute traduction ou réinsertion. Les offsets des sous-ressources sont relatifs au contenu décompressé indiqué par leur chemin, et non à la ROM.

## Couverture non complète

Aucun OCR ni édition de texte dessiné dans les images n’a été réalisé. Les images, les formats opaques, les textes sans zéro terminal, les encodages non CP932 hors bannière et les mécanismes dynamiques peuvent encore cacher du texte. Le scan de CP932 entre zéros a des faux positifs et des faux négatifs. Les profondeurs et volumes de décompression sont bornés. Les ressources sonores et les polices ne sont pas scannées comme corpus.

Le catalogue permet une traduction en un lot de toutes les entrées indexées actuellement connues. Il ne permet pas de déclarer une extraction exhaustive, une traduction intégrale ou une validation en jeu. Les résultats graphiques et suspects restent des tâches d’audit séparées. Aucun service de traduction ni modèle tiers n’a reçu le corpus.

## Contrôles disponibles

```powershell
python tests/check_release.py 30 jp.nds build/fr-alpha-30.nds
python tests/check_workspace.py jp.nds en.nds build/fr-alpha-30.nds
```

Le second test contrôle le catalogue complet, le cycle catalogue → manifeste → ROM, les 67 rubriques de crédits et les refus de sources altérées, entrées supprimées, doublons et crédits trop longs. Les essais en émulateur restent à effectuer par le mainteneur.

## Mise à jour Alpha 40

Utiliser translations/alpha-40.json à l’export pour préremplir les 942 traductions. Le statut distingue maintenant les contrôles seuls, les cellules de saisie japonaises et les crédits à revoir. Aucun de ces champs conservés n’est compté comme français traduit. Le catalogue Alpha 40 contient 4 218 entrées à traduire et 192 crédits non traduits à revoir. Les 835 champs vides, 725 contrôles seuls et 730 cellules japonaises restent intacts.

Le test du catalogue Alpha 40 est : python tests/check_workspace.py jp.nds en.nds build/fr-alpha-40.nds 40.

## Mise à jour Alpha 50

Exporter avec translations/alpha-50.json pour préremplir 1 360 entrées. Restent 3 800 entrées à traduire et 192 crédits à revoir, en plus des contrôles et caractères conservés. Test du catalogue : python tests/check_workspace.py jp.nds en.nds build/fr-alpha-50.nds 50.

## Mise à jour Alpha 60

Exporter avec translations/alpha-60.json pour préremplir 1 609 entrées. Restent 3 551 entrées à traduire et 192 crédits à revoir. Test du catalogue : python tests/check_workspace.py jp.nds en.nds build/fr-alpha-60.nds 60.

## Mise à jour Alpha 65

Le catalogue contient 1 711 traductions (1 596 champs DTX, 39 événements et 76 crédits), 3 449 entrées à traduire et 192 crédits à revoir. Il conserve aussi 835 champs vides, 725 contrôles seuls et 730 cellules du clavier japonais.

```powershell
python tools/translation_workspace.py export jp.nds en.nds translations/alpha-65.json extracted/catalogue-complet-alpha65.json
python tests/check_release.py 65 jp.nds build/fr-alpha-65.nds
python tests/check_workspace.py jp.nds en.nds build/fr-alpha-65.nds 65
```

L’aller-retour du catalogue complet vers le manifeste puis la ROM Alpha 65 est vérifié. Les nouvelles pages du guide ont un budget de six lignes dérivé des sources, contre quatre pour les objets. Le plafond prudent de 195 pixels ne représente pas une mesure des fenêtres réelles ; les expansions de contrôles inconnues restent sans largeur validée. Les essais en émulateur sont confiés au mainteneur.

## Mise à jour Alpha 70

Exporter avec translations/alpha-70.json pour préremplir 1 871 traductions. Restent 3 289 entrées à traduire et 192 crédits à revoir ; 835 champs vides, 725 contrôles seuls et 730 cellules japonaises sont conservés.

```powershell
python tools/translation_workspace.py export jp.nds en.nds translations/alpha-70.json extracted/catalogue-complet-alpha70.json
python tests/check_release.py 70 jp.nds build/fr-alpha-70.nds
python tests/check_workspace.py jp.nds en.nds build/fr-alpha-70.nds 70
```

L’aller-retour des 7 642 entrées vers le manifeste puis la ROM Alpha 70 est vérifié. Le catalogue complet reste local. Les limites de couverture décrites plus haut restent applicables. Aucun test en émulateur effectué.

## Mise à jour Alpha 80

Exporter avec translations/alpha-80.json pour préremplir 2 159 traductions. Restent 3 001 entrées à traduire et 192 crédits à revoir.

```powershell
python tools/translation_workspace.py export jp.nds en.nds translations/alpha-80.json extracted/catalogue-complet-alpha80.json
python tests/check_workspace.py jp.nds en.nds build/fr-alpha-80.nds 80
```

Les limites de couverture restent applicables. Aucun test en émulateur effectué.

## Mise à jour Alpha 100

Exporter avec translations/alpha-100.json pour préremplir 2 549 traductions. Restent 2 611 entrées à traduire et 192 crédits à revoir.

```powershell
python tools/translation_workspace.py export jp.nds en.nds translations/alpha-100.json extracted/catalogue-complet-alpha100.json
python tests/check_release.py 100 jp.nds build/fr-alpha-100.nds
python tests/check_workspace.py jp.nds en.nds build/fr-alpha-100.nds 100
```

L’aller-retour des 7 642 entrées est vérifié. Le catalogue complet reste local ; les limites de couverture restent applicables. Aucun test en émulateur effectué.

## Mise à jour Alpha 110

Exporter avec translations/alpha-110.json pour préremplir 2 763 traductions. Restent 2 397 entrées à traduire et 192 crédits à revoir.

```powershell
python tools/translation_workspace.py export jp.nds en.nds translations/alpha-110.json extracted/catalogue-complet-alpha110.json
python tests/check_release.py 110 jp.nds build/fr-alpha-110.nds
python tests/check_workspace.py jp.nds en.nds build/fr-alpha-110.nds 110
```

L’aller-retour des 7 642 entrées est vérifié. Le catalogue complet reste local ; les limites de couverture restent applicables. Aucun test en émulateur effectué.

## Alpha 120 — passe provisoire

Les 2 397 entrées restantes d’Alpha 110 sont renseignées. Total : 5 160 entrées FR, dont 2 397 brouillons à relire. Les autres statuts restent séparés : 835 vides, 725 contrôles seuls, 730 cellules du clavier japonais et 192 crédits à revoir. La traduction complète du jeu n’est pas établie.

```powershell
python tools/translation_workspace.py export jp.nds en.nds translations/alpha-120.json catalogue-complet-alpha120.json
python tests/check_alpha120_drafts.py jp.nds en.nds
python tests/check_workspace.py jp.nds en.nds fr-alpha-120.nds 120
```

Le catalogue complet reste local. `reports/relecture-alpha-120.json` expose les 2 397 entrées à relire sans publier le catalogue source complet. Les hauteurs ne sont pas validées.

## Alpha 121 — crédits relus et conservés

Le manifeste ajoute `credits_revus`, verrouillé aux octets et à l’empreinte des crédits JP. Le catalogue exporté conserve cette métadonnée et distingue `credit_revu_conserve` de `traduit`. La compilation rejette les relectures aux sources altérées, les doublons, une traduction manquante ou une modification d’un nom déclaré conservé.

```powershell
python tools/translation_workspace.py export jp.nds en.nds translations/alpha-121.json catalogue-complet-alpha121.json
python tools/translation_workspace.py compile jp.nds catalogue-complet-alpha121.json manifeste-recompile.json
python tests/check_alpha121_review.py jp.nds en.nds fr-alpha-121.nds
```

Les 188 champs relus conservés restent sans champ FR dans le catalogue et ne comptent pas comme nouvelles traductions. Toute décision nouvelle sur ces champs nécessite une mise à jour explicite de `credits_revus`. Le catalogue complet reste local.
