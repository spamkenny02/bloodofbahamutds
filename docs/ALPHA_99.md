# Alpha 99 · Matériaux de Vanargand

Le manifeste ajoute 32 champs indexés et conserve sans modification les 2483 entrées précédentes. Total : 2515 entrées, soit 2400 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7be0a/0 | Âme de Vanargand |
| data/text/txt_item.dtx/17f7be0a/1 | Une topaze qui renferme la / malveillance de Vanargand. |
| data/text/txt_item.dtx/17f7be14/0 | Œil de Vanargand |
| data/text/txt_item.dtx/17f7be14/1 | L’œil rouge et injecté de / sang de la bête électrique, / plein de profondes ténèbres. |
| data/text/txt_item.dtx/17f7be1e/0 | Langue de Vanargand |
| data/text/txt_item.dtx/17f7be1e/1 | La langue de la bête / électrique, qui serait teinte / du sang de ses proies. |
| data/text/txt_item.dtx/17f7be28/0 | Front de Vanargand |
| data/text/txt_item.dtx/17f7be28/1 | Un éclat de minerai scellé / sous sa corne. |
| data/text/txt_item.dtx/17f7be32/0 | Corne droite de Vanargand |
| data/text/txt_item.dtx/17f7be32/1 | La corne droite de la bête / électrique, d’un blanc laiteux / terne. |
| data/text/txt_item.dtx/17f7be3c/0 | Corne gauche de Vanargand |
| data/text/txt_item.dtx/17f7be3c/1 | La corne gauche de la bête / électrique, marquée / d’innombrables blessures. |
| data/text/txt_item.dtx/17f7be46/0 | Patte av. D de Vanargand |
| data/text/txt_item.dtx/17f7be46/1 | Un bloc de roche difforme / prélevé sur sa patte avant / droite. |
| data/text/txt_item.dtx/17f7be50/0 | Patte av. G de Vanargand |
| data/text/txt_item.dtx/17f7be50/1 | Un bloc arrondi et lisse / prélevé sur sa patte avant / gauche. |
| data/text/txt_item.dtx/17f7be5a/0 | Pattes arrière de Vanargand |
| data/text/txt_item.dtx/17f7be5a/1 | Une poudre prélevée sur les / pattes arrière, à l’odeur de / fer. |
| data/text/txt_item.dtx/17f7be64/0 | Genou de Vanargand |
| data/text/txt_item.dtx/17f7be64/1 | Un fragment de paroi / rocheuse gratté sur le genou / de la bête électrique. |
| data/text/txt_item.dtx/17f7be6e/0 | Queue de Vanargand |
| data/text/txt_item.dtx/17f7be6e/1 | La queue hirsute et / ébouriffée de la bête / électrique. |
| data/text/txt_item.dtx/17f7be78/0 | Peau de Vanargand |
| data/text/txt_item.dtx/17f7be78/1 | La peau sale de la bête / électrique, utilisée pour vêtir / les criminels. |
| data/text/txt_item.dtx/17f7be82/0 | Carapace de Vanargand |
| data/text/txt_item.dtx/17f7be82/1 | La carapace de la bête / électrique, qui dissimule sa / silhouette dans l’obscurité. |
| data/text/txt_item.dtx/17f7be8c/0 | Armure de Vanargand |
| data/text/txt_item.dtx/17f7be8c/1 | Un blindage ensanglanté qui / couvre la queue du loup noir. |
| data/text/txt_item.dtx/17f7be96/0 | Cendres de Vanargand |
| data/text/txt_item.dtx/17f7be96/1 | Des restes de poils du loup / noir, brûlés par la foudre. |
| data/text/txt_item.dtx/17f7bea0/0 | Corne-lame de Vanargand |
| data/text/txt_item.dtx/17f7bea0/1 | La corne-lame du loup noir / solitaire, qui appelle la lune / rouge. |

## Vérifications

Le test check_release.py 99 compare les 2515 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `D59FD907`, SHA-256 `d1cd38dba837f9e9d4c1121c81658d54244e47d988d2f8c5442d4eaba7f481c5`.
- Patch de 62303 octets, SHA-256 `c148d4817afc4e9c416f02afc7aa12e2239d8bd8152df4620296132eb41903e2`.

Manifeste translations/alpha-99.json et rapport reports/build-alpha-99.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
