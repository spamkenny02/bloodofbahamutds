# Alpha 91 · Matériaux d’Ifrit II

Le manifeste ajoute 18 champs indexés et conserve sans modification les 2329 entrées précédentes. Total : 2347 entrées, soit 2232 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f79b32/0 | Ventre d’Ifrit |
| data/text/txt_item.dtx/17f79b32/1 | Un fragment de la roche qui / couvre le ventre d’Ifrit. |
| data/text/txt_item.dtx/17f79b3c/0 | Avant-bras d’Ifrit |
| data/text/txt_item.dtx/17f79b3c/1 | Une plaque de roche où est / inscrite la recette de la / poudre explosive. |
| data/text/txt_item.dtx/17f79b46/0 | Corne d’Ifrit |
| data/text/txt_item.dtx/17f79b46/1 | Une corne rouge de chaleur / dont les éclats servent à / repousser le mal. |
| data/text/txt_item.dtx/17f79b50/0 | Bombe d’Ifrit |
| data/text/txt_item.dtx/17f79b50/1 | Une bombe portée à la taille, / bourrée de poudre explosive. |
| data/text/txt_item.dtx/17f79b5a/0 | Volcan d’Ifrit |
| data/text/txt_item.dtx/17f79b5a/1 | Un volcan actif sans fond / qui crache des flammes / intenses. |
| data/text/txt_item.dtx/17f79b64/0 | Peau d’Ifrit |
| data/text/txt_item.dtx/17f79b64/1 | La peau d’Ifrit. Attention : / elle peut s’enflammer / spontanément. |
| data/text/txt_item.dtx/17f79b6e/0 | Carapace d’Ifrit |
| data/text/txt_item.dtx/17f79b6e/1 | La carapace d’Ifrit, / excellente pour isoler et / conserver la chaleur. |
| data/text/txt_item.dtx/17f79b78/0 | Armure d’Ifrit |
| data/text/txt_item.dtx/17f79b78/1 | Une armure de roche spéciale / qui résiste à la chaleur du / corps d’Ifrit. |
| data/text/txt_item.dtx/17f79b82/0 | Cendres d’Ifrit |
| data/text/txt_item.dtx/17f79b82/1 | Des restes d’Ifrit consumés / par des flammes intenses. |

## Vérifications

Le test check_release.py 91 compare les 2347 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `EDAA9DE5`, SHA-256 `353be0f494041e3b652881db14dd657319f75ebf62f9a4e15751f452544d29af`.
- Patch de 58398 octets, SHA-256 `8eb840272ae6b18543e9e7efa5c0f95033bc9fa0bf40eb398bc4b588665a8058`.

Manifeste translations/alpha-91.json et rapport reports/build-alpha-91.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
