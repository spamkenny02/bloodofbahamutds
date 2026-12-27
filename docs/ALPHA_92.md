# Alpha 92 · Matériaux de Gilgamesh I

Le manifeste ajoute 20 champs indexés et conserve sans modification les 2347 entrées précédentes. Total : 2367 entrées, soit 2252 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f79eca/0 | Âme de Gilgamesh |
| data/text/txt_item.dtx/17f79eca/1 | Le cristal de l’âme de / Gilgamesh, empreint de folie. |
| data/text/txt_item.dtx/17f79ed4/0 | Œil de Gilgamesh |
| data/text/txt_item.dtx/17f79ed4/1 | L’œil du gardien, bouillonnant / d’une lueur inquiétante. |
| data/text/txt_item.dtx/17f79ede/0 | Yeux composés de Gilgamesh |
| data/text/txt_item.dtx/17f79ede/1 | Les yeux composés de l’autre / visage de Gilgamesh. |
| data/text/txt_item.dtx/17f79ee8/0 | Main de Gilgamesh |
| data/text/txt_item.dtx/17f79ee8/1 | La preuve d’une victoire sur / le poing qui brandit l’épée du / jugement. |
| data/text/txt_item.dtx/17f79ef2/0 | Nodachi de Gilgamesh |
| data/text/txt_item.dtx/17f79ef2/1 | L’un des sabres du gardien. / Une lame simple et massive. |
| data/text/txt_item.dtx/17f79efc/0 | Grand sabre de Gilgamesh |
| data/text/txt_item.dtx/17f79efc/1 | L’un des sabres du gardien. Il / fend même les parois / rocheuses. |
| data/text/txt_item.dtx/17f79f06/0 | Sabre de feu de Gilgamesh |
| data/text/txt_item.dtx/17f79f06/1 | L’un des sabres du gardien. / Sa lame est enveloppée de / flammes. |
| data/text/txt_item.dtx/17f79f10/0 | Sabre de givre de Gilgamesh |
| data/text/txt_item.dtx/17f79f10/1 | L’un des sabres du gardien. Il / déchaîne des blizzards. |
| data/text/txt_item.dtx/17f79f1a/0 | Sabre de foudre de Gilgamesh |
| data/text/txt_item.dtx/17f79f1a/1 | L’un des sabres du gardien. Il / fait gronder le tonnerre. |
| data/text/txt_item.dtx/17f79f24/0 | Sabre noir de Gilgamesh |
| data/text/txt_item.dtx/17f79f24/1 | Ce ne serait apparemment / pas la sainte épée Excalibur… |

## Vérifications

Le test check_release.py 92 compare les 2367 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `C516E7BD`, SHA-256 `78ed260ddf6902d13ea275a66a962157428527fea81fbcf5eaadf0a1e6fa78f6`.
- Patch de 58872 octets, SHA-256 `3188dbe353790ca88f33c5c2efa831fb8820d0105161ade59ef1e62659500264`.

Manifeste translations/alpha-92.json et rapport reports/build-alpha-92.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
