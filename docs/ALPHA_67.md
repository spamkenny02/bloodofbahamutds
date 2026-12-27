# Alpha 67 · Haches et marteaux III

Le manifeste ajoute 32 champs indexés et conserve sans modification les 1743 entrées précédentes. Total : 1775 entrées, soit 1660 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61564/0 | Vampire |
| data/text/txt_item.dtx/17f61564/1 | Une hache de pierre qui / errerait la nuit en quête de / sang. |
| data/text/txt_item.dtx/17f6149c/0 | Tomahawk des ténèbres |
| data/text/txt_item.dtx/17f6149c/1 | Une hache d’acier qui / fracasse tout d’un choc de / ténèbres. |
| data/text/txt_item.dtx/17f61488/0 | Glacies Zoa |
| data/text/txt_item.dtx/17f61488/1 | Une hache d’acier dont la / lame inflige des gelures à / chaque coup. |
| data/text/txt_item.dtx/17f61500/0 | Marteau runique |
| data/text/txt_item.dtx/17f61500/1 | Un marteau de ténèbres noir / de jais, symbole d’un soldat / insoumis. |
| data/text/txt_item.dtx/17f6151e/0 | Massue de l’ogre bleu |
| data/text/txt_item.dtx/17f6151e/1 | Une hache de glace funeste, / imprégnée des larmes amères / des vaincus. |
| data/text/txt_item.dtx/17f615be/0 | Marteau grondant |
| data/text/txt_item.dtx/17f615be/1 | Un marteau mécanique dont / le tonnerre fait trembler / l’ennemi. |
| data/text/txt_item.dtx/17f614ba/0 | Avalanche |
| data/text/txt_item.dtx/17f614ba/1 | Une massue de blizzard qui / barre la marche aux généraux / valeureux. |
| data/text/txt_item.dtx/17f614ce/0 | Destructeur |
| data/text/txt_item.dtx/17f614ce/1 | Une massue de ténèbres qui / balaie les ennemis embusqués. |
| data/text/txt_item.dtx/17f61578/0 | Triomphe |
| data/text/txt_item.dtx/17f61578/1 | Un lourd marteau ardent / réservé aux chefs de guerre / passionnés. |
| data/text/txt_item.dtx/17f615aa/0 | Marteau flamboyant |
| data/text/txt_item.dtx/17f615aa/1 | Un marteau mécanique dont / les détonations de feu font / fléchir l’ennemi. |
| data/text/txt_item.dtx/17f61596/0 | Balestarius |
| data/text/txt_item.dtx/17f61596/1 | Un lourd marteau de ténèbres / réservé aux généraux divins / implacables. |
| data/text/txt_item.dtx/17f61582/0 | Viking |
| data/text/txt_item.dtx/17f61582/1 | Un lourd marteau de neige et / de glace réservé aux / généraux avisés. |
| data/text/txt_item.dtx/17f615e6/0 | Éventail de la paix |
| data/text/txt_item.dtx/17f615e6/1 | La hache de glace d’un / stratège érudit qui connaît / toutes les tactiques. |
| data/text/txt_item.dtx/17f615c8/0 | Maillet magique |
| data/text/txt_item.dtx/17f615c8/1 | Un marteau mécanique de / ténèbres dont nul ne sait ce / qui jaillira. |
| data/text/txt_item.dtx/17f615b4/0 | Marteau fracassant |
| data/text/txt_item.dtx/17f615b4/1 | Un marteau mécanique qui / engloutit l’ennemi dans le / fracas d’une avalanche. |
| data/text/txt_item.dtx/17f615f0/0 | Onimaru, hache de foudre |
| data/text/txt_item.dtx/17f615f0/1 | Une hache de foudre qui / décapita un ogre vivant au / fond des brumes. |

## Vérifications

Le test check_release.py 67 compare les 1775 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `387F8D78`, SHA-256 `87929e2eef92d84ce8588e1f45343d1100368d0df78df0211494f971e5f97267`.
- Patch de 45252 octets, SHA-256 `baf0d8ee9556cb9b4057945b03a4167ac4edd45f0aec98f4432b7b2b36ce7465`.

Manifeste translations/alpha-67.json et rapport reports/build-alpha-67.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
