# Alpha 18 · Connexion et groupe

Le manifeste ajoute 13 champs DTX et conserve sans modification les 179 entrées précédentes. Total : 192 entrées, soit 174 champs DTX et 18 champs événementiels.

Les ajouts ont des octets japonais vérifiés, une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 18241d6a | Choisis l’hôte à rejoindre. |
| 18241d88 | En attente de l’hôte… |
| 18241d92 | Commencer |
| 18246b8a | Établir la connexion ? / Confirmer ? |
| 18246b94 | Erreur de communication. |
| 18246b9e | Communication sans fil DS / impossible. |
| 18246ba8 | En attente des joueurs… |
| 1825a446 | Erreur de communication. / Tu as dissous le groupe. |
| 1825a450 | Erreur de communication. / Le groupe a été dissous. |
| 1825a45a | Erreur de communication. / Tu as quitté le groupe. |
| 1825a464 | Erreur de communication. / Un membre est parti. |
| 1825a46e | L’hôte a abandonné. |
| 1825a478 | Un membre est parti. |

## Vérifications

Le test check_release.py 18 compare les 192 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `AAC57CC3`, SHA-256 `f7d6896b3e6ed447c4ec89e5c7454b5570921b414182378110a25a9036651797`.
- Patch de 7308 octets, SHA-256 `8ba776c6205d8020024d3b327c9ff0935e434e4e380c3cbff5ff54e6827da6a7`.

Manifeste translations/alpha-18.json et rapport reports/build-alpha-18.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
