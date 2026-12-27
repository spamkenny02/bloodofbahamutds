# Alpha 103 · Matériaux de Shin-Bahamut I

Le manifeste ajoute 16 champs indexés et conserve sans modification les 2587 entrées précédentes. Total : 2603 entrées, soit 2488 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7d192/0 | Âme de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d192/1 | Un concentré de la vie de / Shin-Bahamut, créateur du / purgatoire. |
| data/text/txt_item.dtx/17f7d19c/0 | Œil de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d19c/1 | L’œil du dieu qui veille depuis / toujours sur le cycle du / purgatoire. |
| data/text/txt_item.dtx/17f7d1a6/0 | Poitrine de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1a6/1 | Un cristal de la poitrine du / dieu, marqué d’innombrables / traces de sang. |
| data/text/txt_item.dtx/17f7d1b0/0 | Aile de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1b0/1 | Le sable d’une aile sacrée, / brûlé par le soleil et / resplendissant. |
| data/text/txt_item.dtx/17f7d1ba/0 | Dos de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1ba/1 | Un fragment du dos divin, / appelé paradis céleste. |
| data/text/txt_item.dtx/17f7d1c4/0 | Bras D de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1c4/1 | Le bras droit du dieu, qui / aurait porté les humains lors / de la destruction. |
| data/text/txt_item.dtx/17f7d1ce/0 | Bras G de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1ce/1 | Le bras gauche du dieu, qui / aurait sauvé un continent en / le soulevant. |
| data/text/txt_item.dtx/17f7d1d8/0 | Genou de Shin-Bahamut |
| data/text/txt_item.dtx/17f7d1d8/1 | Le genou du dieu, qui ne céda / pas même sous le poids d’un / continent. |

## Vérifications

Le test check_release.py 103 compare les 2603 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `F2566012`, SHA-256 `7ba8526bf18c7618c1279f35c4920cc684fdce661e74f2044b006ed4a78e5819`.
- Patch de 64239 octets, SHA-256 `945ca39b7ed52073f747f7409456e7efd79b2c9ccc9ba991816324cef597ee8e`.

Manifeste translations/alpha-103.json et rapport reports/build-alpha-103.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
