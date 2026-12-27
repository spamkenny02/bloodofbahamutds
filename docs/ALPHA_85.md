# Alpha 85 · Protection et attaques spéciales

Le manifeste ajoute 16 champs indexés et conserve sans modification les 2221 entrées précédentes. Total : 2237 entrées, soit 2122 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f681a2/0 | Élixir de sacrifice |
| data/text/txt_item.dtx/17f681a2/1 | Un élixir qui imprègne le corps / d’une odeur sauvage dont / raffolent les géants. |
| data/text/txt_item.dtx/17f68206/0 | Élixir du stratège niv. 1 |
| data/text/txt_item.dtx/17f68206/1 | Un élixir conçu par un / stratège légendaire pour / renforcer les attaques / spéciales. |
| data/text/txt_item.dtx/17f68210/0 | Élixir du stratège MAX |
| data/text/txt_item.dtx/17f68210/1 | Un élixir conçu par un / stratège légendaire pour / renforcer les attaques / spéciales. |
| data/text/txt_item.dtx/17f6826a/0 | Collyre du tireur |
| data/text/txt_item.dtx/17f6826a/1 | Rien de tel pour les yeux / fatigués d’avoir trop utilisé / les canons ! |
| data/text/txt_item.dtx/17f682ce/0 | Élixir anti-érosion |
| data/text/txt_item.dtx/17f682ce/1 | Un élixir qui empêche l’érosion / de réduire progressivement les / PV. |
| data/text/txt_item.dtx/17f682d8/0 | Élixir anti-stop |
| data/text/txt_item.dtx/17f682d8/1 | Un élixir qui empêche l’effet / stop d’immobiliser les actions. |
| data/text/txt_item.dtx/17f682e2/0 | Élixir anti-lenteur |
| data/text/txt_item.dtx/17f682e2/1 | Un élixir qui empêche l’effet / lenteur de ralentir les / actions. |
| data/text/txt_item.dtx/17f682ec/0 | Élixir de protection totale |
| data/text/txt_item.dtx/17f682ec/1 | Un élixir qui prévient toutes / les altérations d’état. |

## Vérifications

Le test check_release.py 85 compare les 2237 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `A3667971`, SHA-256 `aac55ed9f3d7da1f84b382769679677a3a6d87fda33479adcc98ba1507dc57f6`.
- Patch de 56055 octets, SHA-256 `3f8ba8d6a02d2e0018178427c2073b97e31384c24eb12b71c3a423c2f7361844`.

Manifeste translations/alpha-85.json et rapport reports/build-alpha-85.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
