# Alpha 16 · Gestion des compétences

Le manifeste ajoute 12 champs DTX et conserve sans modification les 152 entrées précédentes. Total : 164 entrées, soit 146 champs DTX et 18 champs événementiels.

Les ajouts ont des octets japonais vérifiés, une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 18252eda | Compétence 1 |
| 18252ee4 | Compétence 2 |
| 18252eee | Compétence 3 |
| 18252ef8 | Apprendre / Améliorer |
| 18252f02 | Choisis la compétence / à modifier. |
| 18252f07 | Apprends ou améliore / une compétence. |
| 18252f0c | Choisis la compétence / à assigner. |
| 18252f16 | Apprendre la compétence ? / Confirmer ? |
| 18252f20 | Améliorer la compétence ? / Confirmer ? |
| 18252f48 | Choisis la compétence / à apprendre ou à améliorer. |
| 18252f52 | <FF17>Objets insuffisants !<FF1F> |
| 18252f5c | <FF17>Compétence maîtrisée !<FF1F> |

## Vérifications

Le test check_release.py 16 compare les 164 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `2EC6B1CD`, SHA-256 `11c8c38cc41de549535071cbae3c0ad92b39b9ab90840f1e400b983a5ede1283`.
- Patch de 6820 octets, SHA-256 `07ed790f9336eedf069f30a765048c060768136803c00a3ae233518b8d5f9212`.

Manifeste translations/alpha-16.json et rapport reports/build-alpha-16.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
