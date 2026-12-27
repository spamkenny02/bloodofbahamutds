# Alpha 87 · Or et essences de synthèse

Le manifeste ajoute 12 champs indexés et conserve sans modification les 2245 entrées précédentes. Total : 2257 entrées, soit 2142 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f78f2a/0 | Pépite d’or de géant |
| data/text/txt_item.dtx/17f78f2a/1 | Une pierre scintillante dont / les Draconiens raffoleraient. |
| data/text/txt_item.dtx/17f78f34/0 | Essence de force |
| data/text/txt_item.dtx/17f78f34/1 | Un cristal mystérieux qui / confère de la force à la / synthèse. |
| data/text/txt_item.dtx/17f78f3e/0 | Essence de feu |
| data/text/txt_item.dtx/17f78f3e/1 | Un cristal mystérieux qui / confère l’élément feu à la / synthèse. |
| data/text/txt_item.dtx/17f78f48/0 | Essence de glace |
| data/text/txt_item.dtx/17f78f48/1 | Un cristal mystérieux qui / confère l’élément glace à la / synthèse. |
| data/text/txt_item.dtx/17f78f52/0 | Essence de foudre |
| data/text/txt_item.dtx/17f78f52/1 | Un cristal mystérieux qui / confère l’élément foudre à la / synthèse. |
| data/text/txt_item.dtx/17f78f5c/0 | Essence de ténèbres |
| data/text/txt_item.dtx/17f78f5c/1 | Un cristal mystérieux qui / confère l’élément ténèbres à / la synthèse. |

## Vérifications

Le test check_release.py 87 compare les 2257 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `42E8320D`, SHA-256 `c08d238f78f17f9e293d2eced86b6480f5c6ea7d22ef7ffd6ae53603e422fa51`.
- Patch de 56301 octets, SHA-256 `fcdde660b7ec9a9f7c3609c4a8b05c153441b2e0785d7af72009834d23788191`.

Manifeste translations/alpha-87.json et rapport reports/build-alpha-87.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
