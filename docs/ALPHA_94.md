# Alpha 94 · Matériaux de Shiva I

Le manifeste ajoute 16 champs indexés et conserve sans modification les 2385 entrées précédentes. Total : 2401 entrées, soit 2286 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7a2b2/0 | Âme de Shiva |
| data/text/txt_item.dtx/17f7a2b2/1 | Le cristal du cœur de glace / de Shiva, la reine impassible. |
| data/text/txt_item.dtx/17f7a2bc/0 | Front de Shiva |
| data/text/txt_item.dtx/17f7a2bc/1 | Un éclat de pierre magique / qui a ravi l’âme de nombreux / aventuriers. |
| data/text/txt_item.dtx/17f7a2c6/0 | Poitrine de Shiva |
| data/text/txt_item.dtx/17f7a2c6/1 | La pierre réputée la plus / froide parmi tous les joyaux. |
| data/text/txt_item.dtx/17f7a2d0/0 | Bras de Shiva |
| data/text/txt_item.dtx/17f7a2d0/1 | Un fragment prélevé sur son / bras. Il est très tendre. |
| data/text/txt_item.dtx/17f7a2da/0 | Ventre de Shiva |
| data/text/txt_item.dtx/17f7a2da/1 | Du sable lisse prélevé sur le / ventre de Shiva. |
| data/text/txt_item.dtx/17f7a2e4/0 | Taille de Shiva |
| data/text/txt_item.dtx/17f7a2e4/1 | Un bloc de roche dont la / taille aurait été amincie à / force d’être taillée. |
| data/text/txt_item.dtx/17f7a2ee/0 | Cuisses de Shiva |
| data/text/txt_item.dtx/17f7a2ee/1 | Du sable des terres de ses / cuisses, preuve d’un véritable / aventurier. |
| data/text/txt_item.dtx/17f7a2f8/0 | Genou de Shiva |
| data/text/txt_item.dtx/17f7a2f8/1 | Du sable blanc comme neige, / utilisé lors des fêtes. |

## Vérifications

Le test check_release.py 94 compare les 2401 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `7E45C2B4`, SHA-256 `0fc8d4d18c704e13ec9b20d85aa9c47f04507196fe266df0b9c6fe5ea62d7648`.
- Patch de 59659 octets, SHA-256 `cd31b83bdb36347d846c83d9231699a6a78b6141452e10652d4dddcb171ed0f3`.

Manifeste translations/alpha-94.json et rapport reports/build-alpha-94.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
