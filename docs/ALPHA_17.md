# Alpha 17 · Sauvegarde et chargement

Le manifeste ajoute 15 champs DTX et conserve sans modification les 164 entrées précédentes. Total : 179 entrées, soit 161 champs DTX et 18 champs événementiels.

Les ajouts ont des octets japonais vérifiés, une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 18255608 | Sauvegarde en cours… |
| 18255612 | Sauvegarde terminée. |
| 18255626 | Chargement en cours… |
| 18255630 | Chargement terminé. |
| 18255644 | Lecture impossible. / Éteins la console et / réinsère la carte de jeu. |
| 18255658 | Initialisation des données. |
| 18255662 | Sauvegarder |
| 18255676 | Revenir à l’écran titre ? / Confirmer ? |
| 182555ea | Sauvegarde ces données. |
| 182555f4 | Charge ces données. |
| 182555fe | Sauvegarder les données ? / Confirmer ? |
| 1825561c | Charger cette partie ? |
| 1825563a | Écriture impossible. / Éteins la console et / réinsère la carte de jeu. |
| 1825564e | Données corrompues. / Elles ont été effacées. |
| 1825566c | Charger |

## Vérifications

Le test check_release.py 17 compare les 179 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `F130056B`, SHA-256 `fa71743b0cf0276da409383e118e84dc4bbf2eb1a13b9aff75397070f1a993ec`.
- Patch de 7109 octets, SHA-256 `e43a45b91e42da2f01f920c68b13a76669618a30894b9b8cfc99006ce4508c22`.

Manifeste translations/alpha-17.json et rapport reports/build-alpha-17.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
