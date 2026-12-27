# Alpha 21 · Noms et identité

Le manifeste ajoute 12 champs indexés et conserve sans modification les 231 entrées précédentes. Total : 243 entrées, soit 225 champs DTX, 18 champs événementiels et 0 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_general.dtx/187f5cd4/0 | Nom du joueur |
| data/text/txt_general.dtx/187f5cde/0 | Ibuki |
| data/text/txt_general.dtx/187f5ce8/0 | Ren |
| data/text/txt_general.dtx/187f5cf2/0 | Yui |
| data/text/txt_general.dtx/187f5cfc/0 | Kamo |
| data/text/txt_general.dtx/187f5d06/0 | Ryuma |
| data/text/txt_general.dtx/187f5d10/0 | Santiago |
| data/text/txt_chara.dtx/17d78407/0 | Aslan |
| data/text/txt_chara.dtx/17d78433/0 | Musca |
| data/text/txt_chara.dtx/17d78434/0 | Yukine |
| data/text/txt_chara.dtx/17d78435/0 | Santiago |
| data/text/txt_chara.dtx/17d78436/0 | Soldat d’Ifrit |

## Vérifications

Le test check_release.py 21 compare les 243 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `95FC7F10`, SHA-256 `f57fef50db76567cb2d2e8d46d7539871b2bf277eed169f73991a437f7b7a8c8`.
- Patch de 7968 octets, SHA-256 `76c2d8ffe813accd4d4276f5335e10cd7b48ec683fbb7fca8e433fa62b38e72b`.

Manifeste translations/alpha-21.json et rapport reports/build-alpha-21.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
