# Alpha 14 · Statistiques et informations

Le manifeste ajoute 20 champs DTX et conserve sans modification les 114 entrées précédentes. Total : 134 entrées, soit 116 champs DTX et 18 champs événementiels.

Les ajouts ont des octets japonais vérifiés, une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 1823cf86 | Détails 1 |
| 1823cf90 | Détails 2 |
| 1823cf9a | Détails 3 |
| 1823cfa4 | Détails 4 |
| 1823cfcc | min |
| 1823cffe | Prochain niveau |
| 1823d09e | Niv. requis |
| 1823d0b2 | Coût en PM |
| 1823d0b7 | Incantation |
| 1823d0bc | Attente |
| 1823d0c6 | Puissance |
| 1823d0d0 | Durée de l’effet |
| 1823d0ee | Quantité |
| 1823d0f8 | Matériaux requis |
| 1823d102 | Requis / Possédés |
| 1823d12a | Objectif |
| 1823d134 | Histoire |
| 1823d148 | Statistiques |
| 1823d166 | Statistiques |
| 1823d17a | Statistiques |

## Vérifications

Le test check_release.py 14 compare les 134 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `CB3CC26E`, SHA-256 `e84b2a334f97c1da1fb6b2c664e12acfec4923ae25b618a4930dcfc5128ed9dc`.
- Patch de 6455 octets, SHA-256 `61587022367c6a405b0748b048bf6d11007ecaf948ad27fd372ab7af447e56e4`.

Manifeste translations/alpha-14.json et rapport reports/build-alpha-14.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
