# Alpha 26 · Crédits de création

Le manifeste ajoute 18 champs indexés et conserve sans modification les 282 entrées précédentes. Total : 300 entrées, soit 264 champs DTX, 18 champs événementiels et 18 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/credit.bst/1/0 | <FF17>Réalisation |
| data/text/credit.bst/6/0 | <FF17>Coréalisation |
| data/text/credit.bst/11/0 | <FF17>Conception du jeu |
| data/text/credit.bst/16/0 | <FF17>Illustration des personnages |
| data/text/credit.bst/20/0 | <FF17>Direction artistique |
| data/text/credit.bst/24/0 | <FF17>Responsable graphique |
| data/text/credit.bst/28/0 | <FF17>Personnages en pixels 2D |
| data/text/credit.bst/32/0 | <FF17>Musique |
| data/text/credit.bst/39/0 | <FF17>Direction du développement |
| data/text/credit.bst/42/0 | <FF17>Conception principale |
| data/text/credit.bst/45/0 | <FF17>Conception |
| data/text/credit.bst/51/0 | <FF17>Programmation principale |
| data/text/credit.bst/54/0 | <FF17>Programmation |
| data/text/credit.bst/61/0 | <FF17>Effets graphiques |
| data/text/credit.bst/67/0 | <FF17>Animation |
| data/text/credit.bst/79/0 | <FF17>Graphismes des cartes |
| data/text/credit.bst/82/0 | <FF17>Graphismes 2D |
| data/text/credit.bst/94/0 | <FF17>Remerciements |

## Vérifications

Le test check_release.py 26 compare les 300 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `6BD806CF`, SHA-256 `25fa830bf7700b992e3fc96cacf243d80cd70c26176268417aefc28ad23a6a75`.
- Patch de 9233 octets, SHA-256 `b99f70cd19e99e4f126e763b3e4ee95027f7c134e98dab2a105d2f5c0c0e003c`.

Manifeste translations/alpha-26.json et rapport reports/build-alpha-26.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
