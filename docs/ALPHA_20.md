# Alpha 20 · Personnages et consultation

Le manifeste ajoute 22 champs DTX et conserve sans modification les 209 entrées précédentes. Total : 231 entrées, soit 213 champs DTX et 18 champs événementiels.

Les ajouts ont des octets japonais vérifiés, une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 1823d13e | Puissance |
| 1823d152 | Puissance |
| 1823d15c | Recette |
| 1823d170 | Informations |
| 1823d184 | Infos de combat |
| 1823d18e | Histoire |
| 1823d198 | Attaque spéciale |
| 1823d1a2 | Techniques |
| 1823d1ac | Points faibles |
| 1823d0da | <FF17>Niveau insuffisant !<FF1F> |
| 1823d0e4 | <FF17>Équipement impossible !<FF1F> |
| 1824ba0e | Tablettes scellées |
| 1824ba0f | Résous les énigmes / des tablettes. |
| 18257cfa | Choisis ton personnage. |
| 18257d04 | Renommer |
| 1825cb1a | Choisis une tablette / à desceller. |
| 1825cb24 | Touche les symboles / dans le bon ordre. |
| 1825cb2e | Réessayer |
| 1825cb38 | Cette tablette est descellée. |
| 1826dc8a | Choisis un objet à consulter. |
| 1827039a | Choisis un titre à consulter. |
| 182751ba | Choisis un guide à consulter. |

## Vérifications

Le test check_release.py 20 compare les 231 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `50E703BE`, SHA-256 `0ccc7cded93008a25f38504ed7afcf3495cbf86d47b25dd818160e0b1fd0efd7`.
- Patch de 7796 octets, SHA-256 `30705ad69bd1b9e80f5ebf8eca2493d0b69e41e6bd2525885472ddce579812ff`.

Manifeste translations/alpha-20.json et rapport reports/build-alpha-20.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 20 reste une traduction partielle de 231 champs. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
