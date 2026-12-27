# Alpha 105 · Matériaux de Gigant ultime

Le manifeste ajoute 18 champs indexés et conserve sans modification les 2619 entrées précédentes. Total : 2637 entrées, soit 2522 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7e132/0 | Âme de Gigant ultime |
| data/text/txt_item.dtx/17f7e132/1 | Le cristal de l’âme scellée de / Gigant ultime. |
| data/text/txt_item.dtx/17f7e13c/0 | Œil de Gigant ultime |
| data/text/txt_item.dtx/17f7e13c/1 | L’œil de Gigant ultime, qui / refléterait le ciel ancien. |
| data/text/txt_item.dtx/17f7e146/0 | Bouche de Gigant ultime |
| data/text/txt_item.dtx/17f7e146/1 | Un fragment de pierre dont / la tranche en couches est / magnifique. |
| data/text/txt_item.dtx/17f7e150/0 | Bras droit de Gigant ultime |
| data/text/txt_item.dtx/17f7e150/1 | La preuve d’une victoire sur / le bras du stratège ultime. |
| data/text/txt_item.dtx/17f7e15a/0 | Main droite de Gigant ultime |
| data/text/txt_item.dtx/17f7e15a/1 | Une poudre de terre collante / utilisée pour modeler l’argile. |
| data/text/txt_item.dtx/17f7e164/0 | Genou de Gigant ultime |
| data/text/txt_item.dtx/17f7e164/1 | Un sable très fin qui donne / une eau délicieuse après / filtration. |
| data/text/txt_item.dtx/17f7e16e/0 | Poumon D de Gigant ultime |
| data/text/txt_item.dtx/17f7e16e/1 | Un bloc de pierre que seule la / pierre du poumon gauche / pourrait entamer. |
| data/text/txt_item.dtx/17f7e178/0 | Poumon G de Gigant ultime |
| data/text/txt_item.dtx/17f7e178/1 | Un bloc de pierre que seule la / pierre du poumon droit / pourrait entamer. |
| data/text/txt_item.dtx/17f7e182/0 | Taille de Gigant ultime |
| data/text/txt_item.dtx/17f7e182/1 | Une lourde dalle où se trouve / enfouie une graine inconnue. |

## Vérifications

Le test check_release.py 105 compare les 2637 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `6CAAF633`, SHA-256 `21c1b11006063dde1784535e985cca653e18c583dd13a307f4d1eb08ed2c2380`.
- Patch de 65016 octets, SHA-256 `9dc2153eaf8dc50e070d4fd6e4c700d74cd7a766924b0348e5ba90db94551186`.

Manifeste translations/alpha-105.json et rapport reports/build-alpha-105.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
