# Alpha 27 · Crédits du récit et du son

Le manifeste ajoute 11 champs indexés et conserve sans modification les 300 entrées précédentes. Total : 311 entrées, soit 264 champs DTX, 18 champs événementiels et 29 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/credit.bst/101/0 | <FF17>Scénario |
| data/text/credit.bst/104/0 | <FF17>Direction des événements |
| data/text/credit.bst/107/0 | <FF17>Assistance au scénario |
| data/text/credit.bst/111/0 | <FF17>Conception du logo |
| data/text/credit.bst/117/0 | <FF17>Musique |
| data/text/credit.bst/120/0 | <FF17>Conception sonore |
| data/text/credit.bst/123/0 | <FF17>Gestion du projet |
| data/text/credit.bst/126/0 | <FF17>Assistance au projet |
| data/text/credit.bst/133/0 | <FF17>Coordination de localisation |
| data/text/credit.bst/137/0 | <FF17>Traduction anglaise |
| data/text/credit.bst/140/0 | <FF17>Remerciements |

## Vérifications

Le test check_release.py 27 compare les 311 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `548D2B90`, SHA-256 `ac890420f9518ffbadd0d8fab24273f46151b11de8f0e8cb1f30fdb04bbc1b36`.
- Patch de 9425 octets, SHA-256 `cb4bbcdc15f6561b4ddbb182a294236afe6fc01771695b345e76f077443b5281`.

Manifeste translations/alpha-27.json et rapport reports/build-alpha-27.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
