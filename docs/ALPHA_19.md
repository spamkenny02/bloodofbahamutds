# Alpha 19 · Bilans et alertes de mission

Le manifeste ajoute 17 champs DTX et conserve sans modification les 192 entrées précédentes. Total : 209 entrées, soit 191 champs DTX et 18 champs événementiels.

Les ajouts ont des octets japonais vérifiés, une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 18244484 | Bonus d’exp. |
| 18244498 | Dégâts |
| 1824447a | Exp. de base |
| 1824448e | Temps réalisé |
| 182444a2 | Bonus d’alliés |
| 1825a41e | Il reste 10 minutes ! |
| 1825a428 | Il reste 5 minutes ! |
| 1825a432 | Il reste <FF17>3 minutes !<FF1F> |
| 1825a43c | Il reste <FF17>1 minute !<FF1F> |
| 182507ca | Poursuis l’histoire. |
| 182507d4 | Choisis le géant à affronter. |
| 182507e8 | Rejoue une mission / de l’histoire. |
| 182507f2 | Aucune mission disponible ! |
| 18272abe | <FF16>Missions terminées<FF1F> |
| 18272ac8 | <FF16>Rang S :<FF1F> |
| 18272ad2 | <FF16>Objets créés :<FF1F> |
| 18272adc | <FF16>Titres obtenus :<FF1F> |

## Vérifications

Le test check_release.py 19 compare les 209 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `2BA3D219`, SHA-256 `7ecada7beb71d5d6680f2c8df4162637a157776939ada73ab2d13818e8dfc7ff`.
- Patch de 7541 octets, SHA-256 `3d006c71a3a2600813007c2b635f0b566bddd5f7165d3bd1a8dcc0ea813d2959`.

Manifeste translations/alpha-19.json et rapport reports/build-alpha-19.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
