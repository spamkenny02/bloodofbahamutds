# Alpha 29 · Crédits de soutien et production

Le manifeste ajoute 14 champs indexés et conserve sans modification les 321 entrées précédentes. Total : 335 entrées, soit 264 champs DTX, 18 champs événementiels et 53 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/credit.bst/203/0 | <FF17>Service client |
| data/text/credit.bst/206/0 | <FF17>Centre d’information |
| data/text/credit.bst/209/0 | <FF17>Équipe de soutien |
| data/text/credit.bst/220/0 | <FF17>Conseil en classification |
| data/text/credit.bst/224/0 | <FF17>Responsable classification |
| data/text/credit.bst/230/0 | <FF17>Équipe juridique |
| data/text/credit.bst/237/0 | <FF17>Vice-présidence principale |
| data/text/credit.bst/240/0 | <FF17>Direction générale |
| data/text/credit.bst/243/0 | <FF17>Responsable principal |
| data/text/credit.bst/246/0 | <FF17>Responsables |
| data/text/credit.bst/251/0 | <FF17>Équipe |
| data/text/credit.bst/352/0 | <FF17>Coproduction |
| data/text/credit.bst/360/0 | <FF17>Production |
| data/text/credit.bst/368/0 | <FF17>Direction de production |

## Vérifications

Le test check_release.py 29 compare les 335 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `894BA567`, SHA-256 `77b9d375e589b21814cb60c9a5f361832608005bfe3f257707e50ec46fdef1f5`.
- Patch de 9797 octets, SHA-256 `5b2e947402a2b8ebda67a2551bb47c230dff2cea3d4a66533da4ef122b82751c`.

Manifeste translations/alpha-29.json et rapport reports/build-alpha-29.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
