# Alpha 23 · Types de combat

Le manifeste ajoute 12 champs indexés et conserve sans modification les 249 entrées précédentes. Total : 261 entrées, soit 243 champs DTX, 18 champs événementiels et 0 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_chara.dtx/17d7846f/0 | Trésor |
| data/text/txt_chara.dtx/17d78479/0 | Corps à corps |
| data/text/txt_chara.dtx/17d78483/0 | À distance |
| data/text/txt_chara.dtx/17d7848d/0 | Défense |
| data/text/txt_chara.dtx/17d78497/0 | Division |
| data/text/txt_chara.dtx/17d784a1/0 | Vol |
| data/text/txt_chara.dtx/17d784ab/0 | Entrave |
| data/text/txt_chara.dtx/17d784b5/0 | Élément |
| data/text/txt_chara.dtx/17d784bf/0 | Incident |
| data/text/txt_chara.dtx/17d784c9/0 | Soins |
| data/text/txt_chara.dtx/17d784d3/0 | Boss terrestre |
| data/text/txt_chara.dtx/17d784dd/0 | Boss volant |

## Vérifications

Le test check_release.py 23 compare les 261 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `F37A10E2`, SHA-256 `75b88e1e9515572fd3ed2ed234f7b95388d762e67f20c81e4296f8f5677b4e21`.
- Patch de 8553 octets, SHA-256 `61f38cc0271d3c9926cce3c35a8fc74e4e67b89116a7cf2629092e7dbbc2e5d9`.

Manifeste translations/alpha-23.json et rapport reports/build-alpha-23.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
