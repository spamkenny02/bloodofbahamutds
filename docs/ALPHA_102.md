# Alpha 102 · Matériaux de Durga II

Le manifeste ajoute 18 champs indexés et conserve sans modification les 2569 entrées précédentes. Total : 2587 entrées, soit 2472 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7c63e/0 | Nef de Durga |
| data/text/txt_item.dtx/17f7c63e/1 | Une plaque de cuivre aux / somptueux ornements. |
| data/text/txt_item.dtx/17f7c648/0 | Poitrine de Durga |
| data/text/txt_item.dtx/17f7c648/1 | Une poudre grattée sur sa / poitrine, utilisée pour / fabriquer des explosifs. |
| data/text/txt_item.dtx/17f7c652/0 | Dos de Durga |
| data/text/txt_item.dtx/17f7c652/1 | Une roche prélevée sur son / dos, contenant un joyau en / son centre. |
| data/text/txt_item.dtx/17f7c65c/0 | Corne de Durga |
| data/text/txt_item.dtx/17f7c65c/1 | Une corne tordue marquée / d’innombrables blessures. |
| data/text/txt_item.dtx/17f7c666/0 | Canon de Durga |
| data/text/txt_item.dtx/17f7c666/1 | Un canon dont les rayons / percent jusqu’aux confins de / la mer de nuages. |
| data/text/txt_item.dtx/17f7c670/0 | Peau de Durga |
| data/text/txt_item.dtx/17f7c670/1 | La peau de Durga, lisse au / toucher. |
| data/text/txt_item.dtx/17f7c67a/0 | Carapace de Durga |
| data/text/txt_item.dtx/17f7c67a/1 | Une carapace légère / couvrant les bras, idéale pour / les armures féminines. |
| data/text/txt_item.dtx/17f7c684/0 | Armure de Durga |
| data/text/txt_item.dtx/17f7c684/1 | Une armure aux mille / blessures gravées par la / folie. |
| data/text/txt_item.dtx/17f7c68e/0 | Cendres de Durga |
| data/text/txt_item.dtx/17f7c68e/1 | Des restes embrasés par la / malédiction de Durga. |

## Vérifications

Le test check_release.py 102 compare les 2587 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `84CDBCBC`, SHA-256 `abc4dd37d031c2b05d5763b1fc0b0f8cd4ed9fae22144411bb487d71600e7c88`.
- Patch de 63836 octets, SHA-256 `ba2ed4ec82d55e79f3421afff03c16c0b39d172cc3245e223caf6612954aad96`.

Manifeste translations/alpha-102.json et rapport reports/build-alpha-102.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
