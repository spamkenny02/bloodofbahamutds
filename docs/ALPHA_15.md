# Alpha 15 · Équipement et catégories

Le manifeste ajoute 18 champs DTX et conserve sans modification les 134 entrées précédentes. Total : 152 entrées, soit 134 champs DTX et 18 champs événementiels.

Les ajouts ont des octets japonais vérifiés, une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 1823d328 | Aucun |
| 1823d329 | Épée à deux mains |
| 1823d32a | Katana |
| 1823d32b | Bâton |
| 1823d32c | Marteau |
| 1823d32d | Fusil |
| 1823d32e | Lance |
| 1823d332 | Armure standard |
| 1823d333 | Armure défensive |
| 1823d334 | Armure élémentaire |
| 1823d335 | Accessoire |
| 1823d336 | Remède |
| 1823d337 | Fragment de compétence |
| 1823d33e | Matériau |
| 1823d33f | Matériau mystérieux |
| 1824e0ba | Choisis l’équipement / à modifier. |
| 1824e0c4 | Choisis un objet à équiper. |
| 18252f34 | Ne rien équiper |

## Vérifications

Le test check_release.py 15 compare les 152 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `A500D312`, SHA-256 `6d57a8a9e4152478d28a26a168384697d9b20f2d8558063b3a938dc2f1179cd3`.
- Patch de 6646 octets, SHA-256 `6506bc599cd9fb73212d9e50bb0636199f94f62067515e079e302d8c98b7d7e4`.

Manifeste translations/alpha-15.json et rapport reports/build-alpha-15.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
