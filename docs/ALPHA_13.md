# Alpha 13 · Menu de base

Le manifeste ajoute 20 champs DTX et conserve sans modification les 94 entrées précédentes. Total : 114 entrées, soit 96 champs DTX et 18 champs événementiels.

Les ajouts ont des octets japonais vérifiés, une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 1824b9b4 | Rejoindre |
| 1824b9b5 | Rejoins la mission / d’un autre joueur. |
| 1824b9be | Boutique |
| 1824b9bf | Crée ou vends des objets. |
| 1824b9c8 | Équipement |
| 1824b9c9 | Équipe tes objets. |
| 1824b9d2 | Compétences |
| 1824b9d3 | Apprends, améliore et / assigne tes compétences. |
| 1824b9dc | Sauvegarder |
| 1824b9dd | Enregistre ta progression. |
| 1824b9e6 | Divers |
| 1824b9e7 | Ouvre le menu Divers. |
| 1824b9f0 | Inventaire |
| 1824b9f1 | Consulte tes objets. |
| 1824b9fa | Titres |
| 1824b9fb | Consulte tes titres obtenus. |
| 1824ba04 | Personnage |
| 1824ba05 | Change de personnage. |
| 1824ba18 | Conseils |
| 1824ba19 | Apprends les bases du jeu. |

## Vérifications

Le test check_release.py 13 compare les 114 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `04C3210E`, SHA-256 `54a207224d5630c350ab13f384b8d646c6dd0ee39fd1d300b0e8f8fe54bc123a`.
- Patch de 6268 octets, SHA-256 `31494f8602eab9486f73430b780eee058f51aaf9f18815fd7f0184ed1cd225a0`.

Manifeste translations/alpha-13.json et rapport reports/build-alpha-13.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
