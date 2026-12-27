# Alpha 82 · Élixirs de vitesse et de feu

Le manifeste ajoute 14 champs indexés et conserve sans modification les 2185 entrées précédentes. Total : 2199 entrées, soit 2084 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f67ee6/0 | Élixir de vivacité niv. 1 |
| data/text/txt_item.dtx/17f67ee6/1 | Un élixir de poudre de géant / infusée qui renforce la / vitesse d’action. |
| data/text/txt_item.dtx/17f67ef0/0 | Élixir de vivacité MAX |
| data/text/txt_item.dtx/17f67ef0/1 | Un élixir de poudre de géant / infusée qui renforce la / vitesse d’action. |
| data/text/txt_item.dtx/17f67f4a/0 | Élixir de coureur niv. 1 |
| data/text/txt_item.dtx/17f67f4a/1 | Un élixir de poudre de géant / infusée qui renforce la / vitesse de déplacement. |
| data/text/txt_item.dtx/17f67f54/0 | Élixir de coureur MAX |
| data/text/txt_item.dtx/17f67f54/1 | Un élixir de poudre de géant / infusée qui renforce la / vitesse de déplacement. |
| data/text/txt_item.dtx/17f67fae/0 | Élixir de feu niv. 1 |
| data/text/txt_item.dtx/17f67fae/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance au feu. |
| data/text/txt_item.dtx/17f67fb8/0 | Élixir de feu niv. 2 |
| data/text/txt_item.dtx/17f67fb8/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance au feu. |
| data/text/txt_item.dtx/17f67fc2/0 | Élixir de feu MAX |
| data/text/txt_item.dtx/17f67fc2/1 | Un élixir de poudre de géant / infusée qui renforce la / résistance au feu. |

## Vérifications

Le test check_release.py 82 compare les 2199 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `0805369F`, SHA-256 `d4b35eb8265d5e595039c6222aaa8c705d30aa894780a31603dae343b1e98647`.
- Patch de 55498 octets, SHA-256 `dec75ff92b14db6563cf23177009465a1503801243861a9de9c0c41e02c6799f`.

Manifeste translations/alpha-82.json et rapport reports/build-alpha-82.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
