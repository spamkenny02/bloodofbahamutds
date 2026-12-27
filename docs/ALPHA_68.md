# Alpha 68 · Armes sacrées et premières armes à feu

Le manifeste ajoute 32 champs indexés et conserve sans modification les 1775 entrées précédentes. Total : 1807 entrées, soit 1692 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f615dc/0 | Hache du commandant de feu |
| data/text/txt_item.dtx/17f615dc/1 | La hache de feu du / commandant des troupes / ardentes, gardien d’un cœur / brûlant. |
| data/text/txt_item.dtx/17f615fa/0 | Grand marteau de Benkei |
| data/text/txt_item.dtx/17f615fa/1 | La hache de ténèbres d’un / guerrier ogre légendaire à la / force prodigieuse. |
| data/text/txt_item.dtx/17f61622/0 | Léopard |
| data/text/txt_item.dtx/17f61622/1 | Une grande hache sacrée / d’argent violet, habitée par / la sagesse du lion. |
| data/text/txt_item.dtx/17f6160e/0 | Croissant |
| data/text/txt_item.dtx/17f6160e/1 | Une grande hache sacrée de / fer rouge, habitée par la / force d’un asura. |
| data/text/txt_item.dtx/17f6162c/0 | Armageddon |
| data/text/txt_item.dtx/17f6162c/1 | Une grande hache sacrée de / fer noir, habitée par la / cruauté d’un yaksha. |
| data/text/txt_item.dtx/17f61618/0 | Valkyrie |
| data/text/txt_item.dtx/17f61618/1 | Une grande hache sacrée / d’acier bleu, habitée par la / ferveur d’une déesse / guerrière. |
| data/text/txt_item.dtx/17f61604/0 | Marteau de Thor |
| data/text/txt_item.dtx/17f61604/1 | Une grande hache sacrée / d’or, habitée par un dieu / protecteur inébranlable. |
| data/text/txt_item.dtx/17f61636/0 | Marteau des membres |
| data/text/txt_item.dtx/17f61636/1 | Une hache légendaire scellée / au plus profond de la mer de / nuages. |
| data/text/txt_item.dtx/17f6182a/0 | Browning modifié |
| data/text/txt_item.dtx/17f6182a/1 | Une mitrailleuse longtemps / chérie, modifiée au gré de son / propriétaire. |
| data/text/txt_item.dtx/17f61852/0 | Black Hawk |
| data/text/txt_item.dtx/17f61852/1 | Une élégante mitrailleuse / peinte en gris acier. |
| data/text/txt_item.dtx/17f6183e/0 | Browning B |
| data/text/txt_item.dtx/17f6183e/1 | Une mitrailleuse épurée dont / la puissance de glace a été / renforcée. |
| data/text/txt_item.dtx/17f61848/0 | Browning V |
| data/text/txt_item.dtx/17f61848/1 | Une mitrailleuse au moteur / modifié pour renforcer sa / puissance de foudre. |
| data/text/txt_item.dtx/17f61906/0 | Sprut SD |
| data/text/txt_item.dtx/17f61906/1 | Un bazooka de glace utilisé / par les adorateurs de Shiva. |
| data/text/txt_item.dtx/17f61834/0 | Browning R |
| data/text/txt_item.dtx/17f61834/1 | Une mitrailleuse à la cylindrée / accrue pour renforcer sa / puissance de feu. |
| data/text/txt_item.dtx/17f618f2/0 | Lance-roquettes RPG-7 |
| data/text/txt_item.dtx/17f618f2/1 | Un bazooka allégé pour viser / plus facilement l’ennemi. |
| data/text/txt_item.dtx/17f6194c/0 | Mangouste |
| data/text/txt_item.dtx/17f6194c/1 | Un canon aux âmes maudites / dont la malveillance engloutit / même les ténèbres. |

## Vérifications

Le test check_release.py 68 compare les 1807 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `7DEDBEA8`, SHA-256 `f9700db8161654ac79f778f0cebcb0f96563bca87ab086008aab6c9c9a61aace`.
- Patch de 46052 octets, SHA-256 `a58de78dc76e2919949fbc2f6004cce63aa7cec5c4d30c948108c5958c4984d9`.

Manifeste translations/alpha-68.json et rapport reports/build-alpha-68.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
