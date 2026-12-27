# Alpha 24 · Géants principaux

Le manifeste ajoute 10 champs indexés et conserve sans modification les 261 entrées précédentes. Total : 271 entrées, soit 253 champs DTX, 18 champs événementiels et 0 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 1823d340 | Gigant le manchot |
| 1823d341 | Fenrir le loup d’argent |
| 1823d342 | Ifrit l’ardent |
| 1823d343 | Gilgamesh aux lames funestes |
| 1823d344 | Gladion aux bras puissants |
| 1823d345 | Shiva, reine des neiges |
| 1823d346 | Vanargand, loup nocturne |
| 1823d347 | Belzébuth, démon des brumes |
| 1823d348 | Durga, bête de guerre impie |
| 1823d349 | Bahamut, dieu des géants |

## Vérifications

Le test check_release.py 24 compare les 271 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `FA9B88D4`, SHA-256 `0861be30b8c4a3413b6861f393f7c0f2ddf8205318dd75e25d259ce2764db878`.
- Patch de 8742 octets, SHA-256 `92e6548519b6bdbc0a50134cc8ac6fa08b54ca77a803cb247a354300ae89f7e7`.

Manifeste translations/alpha-24.json et rapport reports/build-alpha-24.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
