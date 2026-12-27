# Alpha 84 · Élixirs de ténèbres et du saint

Le manifeste ajoute 10 champs indexés et conserve sans modification les 2211 entrées précédentes. Total : 2221 entrées, soit 2106 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f680da/0 | Élixir de ténèbres niv. 1 |
| data/text/txt_item.dtx/17f680da/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance aux ténèbres. |
| data/text/txt_item.dtx/17f680e4/0 | Élixir de ténèbres niv. 2 |
| data/text/txt_item.dtx/17f680e4/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance aux ténèbres. |
| data/text/txt_item.dtx/17f680ee/0 | Élixir de ténèbres MAX |
| data/text/txt_item.dtx/17f680ee/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance aux ténèbres. |
| data/text/txt_item.dtx/17f6813e/0 | Élixir de saint niv. 1 |
| data/text/txt_item.dtx/17f6813e/1 | Un élixir de poudre de géant / infusée qui renforce toutes / les résistances. |
| data/text/txt_item.dtx/17f68148/0 | Élixir de saint MAX |
| data/text/txt_item.dtx/17f68148/1 | Un élixir de poudre de géant / infusée qui renforce toutes / les résistances. |

## Vérifications

Le test check_release.py 84 compare les 2221 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `90FFBDD6`, SHA-256 `a201af7164647831e41e357a199af7814cbdb5fcd622f4731d5b49bcb68995c1`.
- Patch de 55656 octets, SHA-256 `7f049db5eeb991ebdb5e4fda86cdd8d89900974859d981fe6d6dcd1c1d188de2`.

Manifeste translations/alpha-84.json et rapport reports/build-alpha-84.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
