# Alpha 83 · Élixirs de glace et de foudre

Le manifeste ajoute 12 champs indexés et conserve sans modification les 2199 entrées précédentes. Total : 2211 entrées, soit 2096 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f68012/0 | Élixir de glace niv. 1 |
| data/text/txt_item.dtx/17f68012/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance à la glace. |
| data/text/txt_item.dtx/17f6801c/0 | Élixir de glace niv. 2 |
| data/text/txt_item.dtx/17f6801c/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance à la glace. |
| data/text/txt_item.dtx/17f68026/0 | Élixir de glace MAX |
| data/text/txt_item.dtx/17f68026/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance à la glace. |
| data/text/txt_item.dtx/17f68076/0 | Élixir de foudre niv. 1 |
| data/text/txt_item.dtx/17f68076/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance à la foudre. |
| data/text/txt_item.dtx/17f68080/0 | Élixir de foudre niv. 2 |
| data/text/txt_item.dtx/17f68080/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance à la foudre. |
| data/text/txt_item.dtx/17f6808a/0 | Élixir de foudre MAX |
| data/text/txt_item.dtx/17f6808a/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance à la foudre. |

## Vérifications

Le test check_release.py 83 compare les 2211 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `99F98252`, SHA-256 `dc1f784b58a4f19c95620c2c2a7b85f7adb8b02f453384cb56e6bf5a1dc16a5c`.
- Patch de 55559 octets, SHA-256 `e5b383168397f9f7a37dc4c32e2b7d91aeac4636f32930d4f8a59d9926e8c641`.

Manifeste translations/alpha-83.json et rapport reports/build-alpha-83.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
