# Alpha 95 · Matériaux de Shiva II

Le manifeste ajoute 16 champs indexés et conserve sans modification les 2401 entrées précédentes. Total : 2417 entrées, soit 2302 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7a302/0 | Nef de Shiva |
| data/text/txt_item.dtx/17f7a302/1 | Un joyau incrusté dans le / piédestal qui soutient la / reine. |
| data/text/txt_item.dtx/17f7a30c/0 | Éventail de Shiva |
| data/text/txt_item.dtx/17f7a30c/1 | Un éventail magique qui / donne une sensation / d’élégance quand on le tient. |
| data/text/txt_item.dtx/17f7a316/0 | Couronne de Shiva |
| data/text/txt_item.dtx/17f7a316/1 | Une couronne offerte par le / peuple en témoignage de / respect envers Shiva. |
| data/text/txt_item.dtx/17f7a320/0 | Peau de Shiva |
| data/text/txt_item.dtx/17f7a320/1 | La peau de la reine. Certains / seraient prêts à la payer / très cher. |
| data/text/txt_item.dtx/17f7a32a/0 | Carapace de Shiva |
| data/text/txt_item.dtx/17f7a32a/1 | Une carapace transparente / qui inflige des gelures au / contact direct. |
| data/text/txt_item.dtx/17f7a334/0 | Armure de Shiva |
| data/text/txt_item.dtx/17f7a334/1 | Une noble armure appelée « / habit sacré de la reine ». |
| data/text/txt_item.dtx/17f7a33e/0 | Iceberg de Shiva |
| data/text/txt_item.dtx/17f7a33e/1 | Un iceberg escarpé, première / épreuve des aventuriers. |
| data/text/txt_item.dtx/17f7a348/0 | Cendres de Shiva |
| data/text/txt_item.dtx/17f7a348/1 | Des cendres gelées par le / zéro absolu de la reine. |

## Vérifications

Le test check_release.py 95 compare les 2417 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `629F14F3`, SHA-256 `91551bd20b97e40b26e5a500b4b006e0d77e4d47939caf1fd87d1487d8f42df5`.
- Patch de 60082 octets, SHA-256 `0326b7bd540328d392a9aed0d141a427f48d6bd4525ba63487932480efec8f8a`.

Manifeste translations/alpha-95.json et rapport reports/build-alpha-95.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
