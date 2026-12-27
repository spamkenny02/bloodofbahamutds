# Alpha 40 · Services des crédits et suivi du corpus

Le manifeste ajoute 9 champs indexés et conserve sans modification les 933 entrées précédentes. Total : 942 entrées, soit 827 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/credit.bst/115/0 | <FF16>Service du son |
| data/text/credit.bst/131/0 | <FF16>Service de localisation |
| data/text/credit.bst/148/0 | <FF16>Assurance qualité |
| data/text/credit.bst/198/0 | <FF16>Communauté et services |
| data/text/credit.bst/218/0 | <FF16>Service de classification |
| data/text/credit.bst/228/0 | <FF16>Service juridique |
| data/text/credit.bst/235/0 | <FF16>Ventes et marketing |
| data/text/credit.bst/275/0 | <FF16>Service de promotion |
| data/text/credit.bst/314/0 | <FF16>Remerciements |

## Vérifications

Le test check_release.py 40 compare les 942 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `2E79D555`, SHA-256 `a6921a913efa0462c143f8d42f534ddaac40ff0049f8e157a43426ff824f0302`.
- Patch de 18401 octets, SHA-256 `834a6a2714938fed2e6da33f7b95da0907a6f94fc2c2e71ef20ed4bdecf7fefd`.

Manifeste translations/alpha-40.json et rapport reports/build-alpha-40.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 40 reste une traduction partielle de 942 champs. Le catalogue compte 4 218 textes encore à traduire, 835 champs vides ou espaces, 725 contrôles seuls, 730 cellules du clavier japonais conservées et 192 champs de crédits encore à revoir. Les 6 458 entrées initiales ne sont pas toutes traduites. Voir TRADUCTION_EN_LOT.md pour les commandes et les limites de couverture. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
