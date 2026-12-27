# Alpha 104 · Matériaux de Shin-Bahamut II

Le manifeste ajoute 16 champs indexés et conserve sans modification les 2603 entrées précédentes. Total : 2619 entrées, soit 2504 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7d1e2/0 | Queue de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1e2/1 | La queue du dieu, qui régit / les ondulations de la mer de / nuages. |
| data/text/txt_item.dtx/17f7d1ec/0 | Corne de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1ec/1 | La corne du dieu, que nul n’a / touchée, pas même un géant. |
| data/text/txt_item.dtx/17f7d1f6/0 | Forteresse de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1f6/1 | La forteresse divine où / vivaient des prêtres appelés / anges. |
| data/text/txt_item.dtx/17f7d200/0 | Peau de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d200/1 | La peau du dieu, qui renferme / le pouvoir de la lumière / sacrée. |
| data/text/txt_item.dtx/17f7d20a/0 | Carapace de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d20a/1 | La carapace du dieu, qui / serait née du néant. |
| data/text/txt_item.dtx/17f7d214/0 | Armure de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d214/1 | Un blindage couvrant les / épaules du dieu, qui portent / lumière et ténèbres. |
| data/text/txt_item.dtx/17f7d21e/0 | Cendres de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d21e/1 | Une coque impure restée / après le passage des flammes / sacrées. |
| data/text/txt_item.dtx/17f7d228/0 | Lame de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d228/1 | L’épée du dieu, qui graverait / leur destin sur les géants. |

## Vérifications

Le test check_release.py 104 compare les 2619 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `C910D720`, SHA-256 `e6924bbae743ac1e36c18181717aa7e4b411b709ee3d8182b8ae4c22d0aec70b`.
- Patch de 64603 octets, SHA-256 `cf83cf0f05f1802632f13716fa4b5f6016446a1cde7cdc9cb41a101a1521eada`.

Manifeste translations/alpha-104.json et rapport reports/build-alpha-104.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
