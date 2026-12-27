# Alpha 107 · Matériaux d’Ifrit ultime

Le manifeste ajoute 28 champs indexés et conserve sans modification les 2659 entrées précédentes. Total : 2687 entrées, soit 2572 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7e902/0 | Âme d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e902/1 | Le cristal de l’âme scellée / d’Ifrit ultime. |
| data/text/txt_item.dtx/17f7e90c/0 | Œil d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e90c/1 | L’œil d’Ifrit ultime, où brûle la / plus ancienne flamme du / monde. |
| data/text/txt_item.dtx/17f7e916/0 | Cou d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e916/1 | Un minerai qui porte aussitôt / à ébullition l’eau où on le / plonge. |
| data/text/txt_item.dtx/17f7e920/0 | Dos d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e920/1 | Un fragment de lave léger, / rempli de bulles. |
| data/text/txt_item.dtx/17f7e92a/0 | Bras droit d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e92a/1 | Le bras droit de la bête de / feu ultime, qui puisa les / flammes infernales. |
| data/text/txt_item.dtx/17f7e934/0 | Bras gauche d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e934/1 | Le bras gauche d’Ifrit ultime, / qui faucha les mirages de / chaleur. |
| data/text/txt_item.dtx/17f7e93e/0 | Nuque d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e93e/1 | Un sable rouge sombre qui / serait imprégné du sang du / peuple guerrier. |
| data/text/txt_item.dtx/17f7e948/0 | Genou d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e948/1 | Un sable de fer très lourd, / qui absorbe la chaleur et se / liquéfie. |
| data/text/txt_item.dtx/17f7e952/0 | Ventre d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e952/1 | Un bloc de roche qui reste à / très haute température, / appelé bloc de feu. |
| data/text/txt_item.dtx/17f7e95c/0 | Avant-bras d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e95c/1 | Un acier précieux qui servit / de matériau à une épée / légendaire. |
| data/text/txt_item.dtx/17f7e966/0 | Corne d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e966/1 | Une corne d’ogre. Toutes les / mères en gardent une cachée. |
| data/text/txt_item.dtx/17f7e970/0 | Bombe d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e970/1 | Une bombe qui ressemble à / une bouteille d’alcool et en a / l’odeur. |
| data/text/txt_item.dtx/17f7e97a/0 | Volcan d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e97a/1 | Un volcan gigantesque dont / les éruptions grondent / jusqu’au bout du monde. |
| data/text/txt_item.dtx/17f7e998/0 | Armure d’Ifrit ultime |
| data/text/txt_item.dtx/17f7e998/1 | Une armure dont la surface / brûlante allie attaque et / défense. |

## Vérifications

Le test check_release.py 107 compare les 2687 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `C08A3B8F`, SHA-256 `c461febe87ad741ca20decde5525c65ce588343338c46d200a8f55b685b4f417`.
- Patch de 66198 octets, SHA-256 `ae81e0b2b2d9b2aaf9ac3d6208129f5cb7a56cefbaf47c3b75c3d34288d9fe87`.

Manifeste translations/alpha-107.json et rapport reports/build-alpha-107.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
