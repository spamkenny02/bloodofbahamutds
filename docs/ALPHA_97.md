# Alpha 97 · Matériaux de Gladion I

Le manifeste ajoute 18 champs indexés et conserve sans modification les 2447 entrées précédentes. Total : 2465 entrées, soit 2350 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7ba22/0 | Âme de Gladion |
| data/text/txt_item.dtx/17f7ba22/1 | Une pierre cristalline habitée / par la fureur de Gladion. |
| data/text/txt_item.dtx/17f7ba2c/0 | Œil de Gladion |
| data/text/txt_item.dtx/17f7ba2c/1 | L’œil de la bête de roche, / doté d’une puissante source / d’énergie. |
| data/text/txt_item.dtx/17f7ba36/0 | Bouche de Gladion |
| data/text/txt_item.dtx/17f7ba36/1 | Un fragment de pierre bleue / qui se dissout aussitôt au / contact de l’eau. |
| data/text/txt_item.dtx/17f7ba40/0 | Bras droit de Gladion |
| data/text/txt_item.dtx/17f7ba40/1 | Un bras droit plus petit que / celui de Gigant, mais noueux. |
| data/text/txt_item.dtx/17f7ba4a/0 | Main droite de Gladion |
| data/text/txt_item.dtx/17f7ba4a/1 | Une poudre à l’odeur de bois, / grattée sur le bras droit de / la bête de roche. |
| data/text/txt_item.dtx/17f7ba54/0 | Genou de Gladion |
| data/text/txt_item.dtx/17f7ba54/1 | Une poudre de terre prélevée / sur son genou, idéale pour les / cultures. |
| data/text/txt_item.dtx/17f7ba5e/0 | Poumon droit de Gladion |
| data/text/txt_item.dtx/17f7ba5e/1 | Un bloc de terre rocheuse du / torse droit, où auraient vécu / les cultivateurs. |
| data/text/txt_item.dtx/17f7ba68/0 | Poumon gauche de Gladion |
| data/text/txt_item.dtx/17f7ba68/1 | Un bloc de terre rocheuse du / torse gauche, où auraient / vécu les artisans. |
| data/text/txt_item.dtx/17f7ba72/0 | Taille de Gladion |
| data/text/txt_item.dtx/17f7ba72/1 | Un fragment de terre / fermement tassée. |

## Vérifications

Le test check_release.py 97 compare les 2465 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `3472E097`, SHA-256 `54d594504d243df35cbf60faff6691879cd747aedeb119efe41c8f445b312ccf`.
- Patch de 61175 octets, SHA-256 `c883f4202f86cda2fc652570a0a7630b1365e0fb38013ba52428b8fc132fbd87`.

Manifeste translations/alpha-97.json et rapport reports/build-alpha-97.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
