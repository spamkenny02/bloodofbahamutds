# Alpha 25 · Géants ultimes

Le manifeste ajoute 11 champs indexés et conserve sans modification les 271 entrées précédentes. Total : 282 entrées, soit 264 champs DTX, 18 champs événementiels et 0 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| 1823d34b | Gigant ultime |
| 1823d34c | Fenrir ultime |
| 1823d34d | Ifrit ultime |
| 1823d34e | Gilgamesh ultime |
| 1823d34f | Shiva ultime |
| 1823d350 | Bahamut ultime |
| 1823d351 | Gladion ultime |
| 1823d352 | Vanargand ultime |
| 1823d353 | Belzébuth ultime |
| 1823d354 | Durga ultime |
| 1823d355 | Chaos-Bahamut |

## Vérifications

Le test check_release.py 25 compare les 282 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `BF0C1362`, SHA-256 `fdd5efa2047226afd21fbb1965d4be09d27f4a8d068e4e78256da040a8b1f882`.
- Patch de 8832 octets, SHA-256 `0e064382afc439339ee71eced0b6656946a288489f0c577037a60382e762d3c4`.

Manifeste translations/alpha-25.json et rapport reports/build-alpha-25.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
