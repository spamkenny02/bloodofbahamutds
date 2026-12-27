# Alpha 69 · Armes à feu et canons

Le manifeste ajoute 32 champs indexés et conserve sans modification les 1807 entrées précédentes. Total : 1839 entrées, soit 1724 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61924/0 | Cobra royal |
| data/text/txt_item.dtx/17f61924/1 | Un canon destructeur dont / les énormes boulets broient / même les bêtes puissantes. |
| data/text/txt_item.dtx/17f6192e/0 | Rambo M16 |
| data/text/txt_item.dtx/17f6192e/1 | Un canon thermique dont les / rayons brûlants consument / même les bêtes de feu. |
| data/text/txt_item.dtx/17f61938/0 | Bismarck |
| data/text/txt_item.dtx/17f61938/1 | Un canon réfrigérant dont / l’onde glaciale fait frissonner / même les bêtes de glace. |
| data/text/txt_item.dtx/17f61942/0 | Hypérion |
| data/text/txt_item.dtx/17f61942/1 | Un canon électromagnétique / dont les ondes frappent même / les bêtes les plus vives. |
| data/text/txt_item.dtx/17f6187a/0 | Canon basilic |
| data/text/txt_item.dtx/17f6187a/1 | Une mitrailleuse lourde qui / émet un puissant champ / électrique paralysant. |
| data/text/txt_item.dtx/17f61870/0 | Canon requin |
| data/text/txt_item.dtx/17f61870/1 | Une mitrailleuse lourde dont / les rafales de rayons glacés / sont grisantes. |
| data/text/txt_item.dtx/17f61884/0 | Desperado |
| data/text/txt_item.dtx/17f61884/1 | Une mitrailleuse lourde de / ténèbres au sobre corps de / métal noir. |
| data/text/txt_item.dtx/17f6199c/0 | Sauve-la-Reine |
| data/text/txt_item.dtx/17f6199c/1 | Une somptueuse arme / précieuse ornée de la reine / des neiges. |
| data/text/txt_item.dtx/17f61866/0 | Feu infernal |
| data/text/txt_item.dtx/17f61866/1 | Une mitrailleuse lourde / cramoisie qui crache une / fumée brûlante. |
| data/text/txt_item.dtx/17f61992/0 | Dragounov |
| data/text/txt_item.dtx/17f61992/1 | Une arme précieuse / étincelante ornée du dieu / démon du feu. |
| data/text/txt_item.dtx/17f619a6/0 | Croc-de-loup |
| data/text/txt_item.dtx/17f619a6/1 | Une arme précieuse raffinée / ornée du loup blanc de la / foudre. |
| data/text/txt_item.dtx/17f6185c/0 | Brummbär MG |
| data/text/txt_item.dtx/17f6185c/1 | Une mitrailleuse lourde / robuste, au toucher rugueux. |
| data/text/txt_item.dtx/17f618fc/0 | Panzerfaust |
| data/text/txt_item.dtx/17f618fc/1 | Le bazooka de feu d’un tireur / qui chasse pour de l’argent. |
| data/text/txt_item.dtx/17f619b0/0 | Fusil noir de Fûma |
| data/text/txt_item.dtx/17f619b0/1 | Une arme précieuse / majestueuse ornée du maître / d’armes des ténèbres. |
| data/text/txt_item.dtx/17f61988/0 | Soleil levant |
| data/text/txt_item.dtx/17f61988/1 | Une arme précieuse aux / ornements éblouissants d’un / ancien dieu de la guerre. |
| data/text/txt_item.dtx/17f6191a/0 | Canon Gerlich |
| data/text/txt_item.dtx/17f6191a/1 | Le bazooka d’un joueur qui / renverse le cours du destin. |

## Vérifications

Le test check_release.py 69 compare les 1839 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `90B862AA`, SHA-256 `a14f1a2019cd77b6dbbfee32338948d0f5a8dc536ee009d1b5a0e8fddfc7a6ed`.
- Patch de 46907 octets, SHA-256 `e0a6280c57b40de71f88816962826e6dd3b1b1345cc70a0fea60c0be0bf42517`.

Manifeste translations/alpha-69.json et rapport reports/build-alpha-69.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
