# Alpha 30 · Crédits de communication et catalogue unifié

Le manifeste ajoute 14 champs indexés et conserve sans modification les 335 entrées précédentes. Total : 349 entrées, soit 264 champs DTX, 18 champs événementiels et 67 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/credit.bst/277/0 | <FF17>Vice-présidence principale |
| data/text/credit.bst/280/0 | <FF17>Promotion principale |
| data/text/credit.bst/283/0 | <FF17>Promotion |
| data/text/credit.bst/286/0 | <FF17>Assistance à la promotion |
| data/text/credit.bst/289/0 | <FF17>Coordination artistique |
| data/text/credit.bst/293/0 | <FF17>Coordination Web |
| data/text/credit.bst/297/0 | <FF17>Marketing international |
| data/text/credit.bst/300/0 | <FF17>Coordination internationale |
| data/text/credit.bst/303/0 | <FF17>Assistance internationale |
| data/text/credit.bst/304/0 | <FF17>Coordination marketing |
| data/text/credit.bst/307/0 | <FF17>Équipe de promotion |
| data/text/credit.bst/330/0 | <FF17>Noms des armes |
| data/text/credit.bst/343/0 | <FF17>Équipe de gestion du projet |
| data/text/credit.bst/378/0 | <FF17>Joueurs légendaires |

## Vérifications

Le test check_release.py 30 compare les 349 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `A8DD0E8D`, SHA-256 `d6d2a21af8a97238a0a9a704efa8324e848a9bd12206186072e5670322ffd5d8`.
- Patch de 10013 octets, SHA-256 `9718a841018ad8aee84c258b7629b9d9dd63ea9c080d0aea2ee692e24fb3c7bf`.

Manifeste translations/alpha-30.json et rapport reports/build-alpha-30.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 30 reste une traduction partielle de 349 champs. Le catalogue unifié contient 7 642 entrées, avec 349 traductions préremplies et 835 champs vides ou espaces. Voir TRADUCTION_EN_LOT.md pour les commandes et les limites de couverture. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
