# Alpha 71 · Dernières armes à feu

Le manifeste ajoute 22 champs indexés et conserve sans modification les 1871 entrées précédentes. Total : 1893 entrées, soit 1778 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61956/0 | Winchester |
| data/text/txt_item.dtx/17f61956/1 | Une arme de haute / technologie aux belles lignes / fuselées. |
| data/text/txt_item.dtx/17f61960/0 | Outsider |
| data/text/txt_item.dtx/17f61960/1 | Une arme de feu de haute / technologie exploitant / l’énergie des géants. |
| data/text/txt_item.dtx/17f6196a/0 | Tir antiémeute |
| data/text/txt_item.dtx/17f6196a/1 | Une arme de glace de haute / technologie à la belle lumière / bleue. |
| data/text/txt_item.dtx/17f61974/0 | Highbrow ST |
| data/text/txt_item.dtx/17f61974/1 | Une arme de foudre de haute / technologie à faible recul, / sans engourdissement. |
| data/text/txt_item.dtx/17f6197e/0 | Peine de mort |
| data/text/txt_item.dtx/17f6197e/1 | Une arme de ténèbres de / haute technologie au tir / d’une grande précision. |
| data/text/txt_item.dtx/17f619f6/0 | Arme fatale |
| data/text/txt_item.dtx/17f619f6/1 | Une arme de feu futuriste / qui laisse derrière ses tirs des / cendres mortelles. |
| data/text/txt_item.dtx/17f61a00/0 | Patriote |
| data/text/txt_item.dtx/17f61a00/1 | Une arme de glace futuriste / qui plonge aussitôt dans le / sommeil éternel au zéro / absolu. |
| data/text/txt_item.dtx/17f61a0a/0 | Sidewinder |
| data/text/txt_item.dtx/17f61a0a/1 | Une arme de foudre futuriste / qui inflige la douleur plus vite / que l’éclair. |
| data/text/txt_item.dtx/17f61a14/0 | Apocalypse |
| data/text/txt_item.dtx/17f61a14/1 | Une arme de ténèbres / futuriste qui sème la ruine / dans un grondement. |
| data/text/txt_item.dtx/17f619ec/0 | Ragnarök |
| data/text/txt_item.dtx/17f619ec/1 | Une arme futuriste née d’un / savoir qui défia la vérité / divine. |
| data/text/txt_item.dtx/17f61a1e/0 | Scud Famitsu |
| data/text/txt_item.dtx/17f61a1e/1 | Une arme à feu légendaire / scellée au fond de la mer de / nuages. |

## Vérifications

Le test check_release.py 71 compare les 1893 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `5CB9F454`, SHA-256 `09e2a727e4b0e8e8830f0f6e8ece8fd91e46c4b8914742220be6814e82054a7f`.
- Patch de 48253 octets, SHA-256 `025a0d88f6074a6bb479c51774b6678e6fa971c65a20c0d89ea69ffd6b68f476`.

Manifeste translations/alpha-71.json et rapport reports/build-alpha-71.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
