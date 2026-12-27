# Alpha 22 · Profils des personnages

Le manifeste ajoute 6 champs indexés et conserve sans modification les 243 entrées précédentes. Total : 249 entrées, soit 231 champs DTX, 18 champs événementiels et 0 champs de crédits.

Les ajouts ont des octets sources vérifiés (les rubriques de crédits sont déjà en anglais dans la base JP), une limite prudente de 195 pixels et quatre lignes maximum. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_chara.dtx/17d78401/1 | Jeune invocateur luttant / pour rebâtir sa patrie. / Épéiste équilibré / en attaque et en défense. |
| data/text/txt_chara.dtx/17d78402/1 | Il rêve de devenir un héros / et défie les géants. / Un combattant plus habile / que puissant. |
| data/text/txt_chara.dtx/17d78403/1 | Une jeune fille douce / à la volonté de fer. / Elle soutient ses alliés / par la magie et les soins. |
| data/text/txt_chara.dtx/17d78404/1 | Ancien général / de l’armée d’Ifrit. / Un guerrier redoutable / à la force écrasante. |
| data/text/txt_chara.dtx/17d78405/1 | Vagabond libre venu / de Shiva. Tireur d’élite, / il vise les géants / avec son fusil mécanique. |
| data/text/txt_chara.dtx/17d78406/1 | Vieux guerrier érudit / du peuple de Fenrir. / Sa lance frappe vite / et couvre une large zone. |

## Vérifications

Le test check_release.py 22 compare les 249 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `D1FB469D`, SHA-256 `73c5c244beb53f6194809e2f2e64855785a72058b6b1e91931dabe5168bb1b0a`.
- Patch de 8399 octets, SHA-256 `9e60facf38a8d1eb8054525625b188866a82bc6f9d0cfbf66074aa98ff2cb42f`.

Manifeste translations/alpha-22.json et rapport reports/build-alpha-22.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
