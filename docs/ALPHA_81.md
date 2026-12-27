# Alpha 81 · Élixirs de vitalité, attaque et défense

Le manifeste ajoute 26 champs indexés et conserve sans modification les 2159 entrées précédentes. Total : 2185 entrées, soit 2070 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f67dba/0 | Élixir de vitalité niv. 1 |
| data/text/txt_item.dtx/17f67dba/1 | Un élixir de poudre de géant / infusée qui renforce la / vitalité. |
| data/text/txt_item.dtx/17f67dc4/0 | Élixir de vitalité niv. 2 |
| data/text/txt_item.dtx/17f67dc4/1 | Un élixir de poudre de géant / infusée qui renforce la / vitalité. |
| data/text/txt_item.dtx/17f67dce/0 | Élixir de vitalité MAX |
| data/text/txt_item.dtx/17f67dce/1 | Un élixir de poudre de géant / infusée qui renforce la / vitalité. |
| data/text/txt_item.dtx/17f67e1e/0 | Élixir de guerrier niv. 1 |
| data/text/txt_item.dtx/17f67e1e/1 | Un élixir de poudre de géant / infusée qui renforce / l’attaque. |
| data/text/txt_item.dtx/17f67e28/0 | Élixir de guerrier niv. 2 |
| data/text/txt_item.dtx/17f67e28/1 | Un élixir de poudre de géant / infusée qui renforce / l’attaque. |
| data/text/txt_item.dtx/17f67e32/0 | Élixir de guerrier niv. 3 |
| data/text/txt_item.dtx/17f67e32/1 | Un élixir de poudre de géant / infusée qui renforce / l’attaque. |
| data/text/txt_item.dtx/17f67e3c/0 | Élixir de guerrier niv. 4 |
| data/text/txt_item.dtx/17f67e3c/1 | Un élixir de poudre de géant / infusée qui renforce / l’attaque. |
| data/text/txt_item.dtx/17f67e46/0 | Élixir de guerrier MAX |
| data/text/txt_item.dtx/17f67e46/1 | Un élixir de poudre de géant / infusée qui renforce / l’attaque. |
| data/text/txt_item.dtx/17f67e82/0 | Élixir de gardien niv. 1 |
| data/text/txt_item.dtx/17f67e82/1 | Un élixir de poudre de géant / infusée qui renforce la / défense. |
| data/text/txt_item.dtx/17f67e8c/0 | Élixir de gardien niv. 2 |
| data/text/txt_item.dtx/17f67e8c/1 | Un élixir de poudre de géant / infusée qui renforce la / défense. |
| data/text/txt_item.dtx/17f67e96/0 | Élixir de gardien niv. 3 |
| data/text/txt_item.dtx/17f67e96/1 | Un élixir de poudre de géant / infusée qui renforce la / défense. |
| data/text/txt_item.dtx/17f67ea0/0 | Élixir de gardien niv. 4 |
| data/text/txt_item.dtx/17f67ea0/1 | Un élixir de poudre de géant / infusée qui renforce la / défense. |
| data/text/txt_item.dtx/17f67eaa/0 | Élixir de gardien MAX |
| data/text/txt_item.dtx/17f67eaa/1 | Un élixir de poudre de géant / infusée qui renforce la / défense. |

## Vérifications

Le test check_release.py 81 compare les 2185 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `8E80E255`, SHA-256 `d7da8a8d8ff13de13ebc7d23507f885fc7480c1bac83b8e934d868c50851c7e8`.
- Patch de 55352 octets, SHA-256 `6545a211a6e30bfaf6b4b3cae7ed3da02bea94fa57990490f710617615a2330c`.

Manifeste translations/alpha-81.json et rapport reports/build-alpha-81.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
