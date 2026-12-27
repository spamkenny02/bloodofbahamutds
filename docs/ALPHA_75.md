# Alpha 75 · Lances précieuses et sacrées

Le manifeste ajoute 24 champs indexés et conserve sans modification les 1971 entrées précédentes. Total : 1995 entrées, soit 1880 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61ce4/0 | Char de guerre |
| data/text/txt_item.dtx/17f61ce4/1 | Une lourde lance ardente que / même les flammes d’Ifrit ne / font pas fondre. |
| data/text/txt_item.dtx/17f61db6/0 | Hydre, lance de glace |
| data/text/txt_item.dtx/17f61db6/1 | Une lance précieuse / étincelante, purifiée à l’eau / pure d’un glacier endormi. |
| data/text/txt_item.dtx/17f61da2/0 | Lance du vent faucon |
| data/text/txt_item.dtx/17f61da2/1 | Une lance précieuse de / bravoure, façonnée avec des / gouttes pleines de vie. |
| data/text/txt_item.dtx/17f61dc0/0 | Ouroboros, lance de foudre |
| data/text/txt_item.dtx/17f61dc0/1 | Une lance précieuse sculptée / par les étincelles d’une foudre / retentissante. |
| data/text/txt_item.dtx/17f61dac/0 | Nâga, lance de feu |
| data/text/txt_item.dtx/17f61dac/1 | Une lance précieuse marquée / par les braises couvant sous / une terre calcinée. |
| data/text/txt_item.dtx/17f61dca/0 | Orochi, lance noire |
| data/text/txt_item.dtx/17f61dca/1 | Une lance précieuse de / ténèbres revêtue des plumes / d’un oiseau noir mort. |
| data/text/txt_item.dtx/17f61dd4/0 | Gungnir |
| data/text/txt_item.dtx/17f61dd4/1 | La lance sacrée d’un sage qui / déchiffre un avenir sans fin. |
| data/text/txt_item.dtx/17f61df2/0 | Fourche barbe-de-dragon |
| data/text/txt_item.dtx/17f61df2/1 | La lance sacrée de foudre / d’un guide qui mène vers / l’espoir. |
| data/text/txt_item.dtx/17f61dde/0 | Orichalque |
| data/text/txt_item.dtx/17f61dde/1 | La lance sacrée de feu d’un / soldat qui ouvre les chemins / les plus ardus. |
| data/text/txt_item.dtx/17f61dfc/0 | Longinus |
| data/text/txt_item.dtx/17f61dfc/1 | Une lance sacrée résolue à / combattre sans relâche les / ténèbres en soi. |
| data/text/txt_item.dtx/17f61de8/0 | Invincible |
| data/text/txt_item.dtx/17f61de8/1 | Une lance sacrée de glace, / pleine de sagesse, qui tranche / les hésitations du cœur. |
| data/text/txt_item.dtx/17f61e06/0 | Gae Bolg électrique |
| data/text/txt_item.dtx/17f61e06/1 | Une lance légendaire scellée / au fond de la mer de nuages. |

## Vérifications

Le test check_release.py 75 compare les 1995 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `FB84E52B`, SHA-256 `d453d7e0e19aea6b39a30dcff982e6fa46274835b20882209e4425b5ca4c43ef`.
- Patch de 50983 octets, SHA-256 `aa7d9fe54b95ea5723832b596d14b162ac60bf27b2bd96c9067729c4b352a451`.

Manifeste translations/alpha-75.json et rapport reports/build-alpha-75.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
