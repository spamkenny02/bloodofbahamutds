# Alpha 86 · Élixirs de butin et de rareté

Le manifeste ajoute 8 champs indexés et conserve sans modification les 2237 entrées précédentes. Total : 2245 entrées, soit 2130 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f68332/0 | Élixir d’auto-vie |
| data/text/txt_item.dtx/17f68332/1 | Un élixir rassurant en cas de / mise hors de combat / accidentelle. |
| data/text/txt_item.dtx/17f68396/0 | Cordial draconique |
| data/text/txt_item.dtx/17f68396/1 | Un élixir qui permettrait de / ramasser du butin à / profusion. |
| data/text/txt_item.dtx/17f683a0/0 | Élixir de rareté niv. 1 |
| data/text/txt_item.dtx/17f683a0/1 | Un élixir qui permettrait / d’obtenir des matériaux rares. |
| data/text/txt_item.dtx/17f683aa/0 | Élixir de rareté MAX |
| data/text/txt_item.dtx/17f683aa/1 | Un élixir qui permettrait / d’obtenir des matériaux rares. |

## Vérifications

Le test check_release.py 86 compare les 2245 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `04F84259`, SHA-256 `35774d4b114c6d22180d11b3732df5a20dec292355d2f234a8e6e8653342a3a5`.
- Patch de 56134 octets, SHA-256 `7f5e68c53e35ba6e03e4486a44a6e56a4a75c0ea1b07c7b46d01893c5a5b7489`.

Manifeste translations/alpha-86.json et rapport reports/build-alpha-86.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
