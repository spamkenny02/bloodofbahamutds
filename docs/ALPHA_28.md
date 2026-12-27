# Alpha 28 · Crédits techniques

Le manifeste ajoute 10 champs indexés et conserve sans modification les 311 entrées précédentes. Total : 321 entrées, soit 264 champs DTX, 18 champs événementiels et 39 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/credit.bst/150/0 | <FF17>Conception |
| data/text/credit.bst/153/0 | <FF17>Coordination |
| data/text/credit.bst/156/0 | <FF17>Coordination adjointe |
| data/text/credit.bst/161/0 | <FF17>Ingénierie technique |
| data/text/credit.bst/166/0 | <FF17>Assistance technique |
| data/text/credit.bst/170/0 | <FF17>Tests |
| data/text/credit.bst/188/0 | <FF17>Responsable |
| data/text/credit.bst/191/0 | <FF17>Responsable principal |
| data/text/credit.bst/194/0 | <FF17>Direction générale |
| data/text/credit.bst/200/0 | <FF17>Responsable |

## Vérifications

Le test check_release.py 28 compare les 321 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `0C821173`, SHA-256 `2a1070ba52ae50b5bfd2939a96b6f0ad0031c888cacd83ca409c510e5bb4e936`.
- Patch de 9570 octets, SHA-256 `1fc1752778631b3f95eb9ac4845d6e2f3bb15e12a319723b936c20f1ece7c9cb`.

Manifeste translations/alpha-28.json et rapport reports/build-alpha-28.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
