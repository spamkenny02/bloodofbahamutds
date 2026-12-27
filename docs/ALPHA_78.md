# Alpha 78 · Armures lourdes et robes

Le manifeste ajoute 28 champs indexés et conserve sans modification les 2053 entrées précédentes. Total : 2081 entrées, soit 1966 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f633d2/0 | Armure du ciel tonnant |
| data/text/txt_item.dtx/17f633d2/1 | Résiste à la foudre. Une / armure avec casque qui / protège des éclairs tombant / du ciel. |
| data/text/txt_item.dtx/17f633dc/0 | Armure sans bouclier |
| data/text/txt_item.dtx/17f633dc/1 | Une armure d’acier qui / permettrait de soutenir de / furieux assauts sans bouclier. |
| data/text/txt_item.dtx/17f633fa/0 | Maximilienne |
| data/text/txt_item.dtx/17f633fa/1 | Résiste à la glace. Une lourde / armure qui reposait dans les / plaines gelées de Shiva. |
| data/text/txt_item.dtx/17f633e6/0 | Carabinière |
| data/text/txt_item.dtx/17f633e6/1 | Une lourde armure qui résiste / même aux terribles chocs des / géants. |
| data/text/txt_item.dtx/17f63404/0 | Imperator |
| data/text/txt_item.dtx/17f63404/1 | Résiste à la foudre. Une / lourde armure qui peut aussi / servir de paratonnerre. |
| data/text/txt_item.dtx/17f633f0/0 | Écailles cramoisies |
| data/text/txt_item.dtx/17f633f0/1 | Résiste au feu. Une lourde / armure brûlée par les flammes / de l’enfer. |
| data/text/txt_item.dtx/17f6340e/0 | Armure Genji |
| data/text/txt_item.dtx/17f6340e/1 | Résiste aux ténèbres. Une / lourde armure portée par un / guerrier légendaire. |
| data/text/txt_item.dtx/17f6376a/0 | Habit de l’éclair |
| data/text/txt_item.dtx/17f6376a/1 | Résiste à la foudre. Une / tenue de combat où sont / cousus des éclairs scintillants. |
| data/text/txt_item.dtx/17f63792/0 | Habit d’ombre ardente |
| data/text/txt_item.dtx/17f63792/1 | Résiste au feu. Une tenue de / combat portée par un / guerrier sans visage. |
| data/text/txt_item.dtx/17f6379c/0 | Robe de soie |
| data/text/txt_item.dtx/17f6379c/1 | Résiste au feu et à la / foudre. Une robe faite de / soie douce. |
| data/text/txt_item.dtx/17f637c4/0 | Robe de druide |
| data/text/txt_item.dtx/17f637c4/1 | Résiste à la glace. La robe / d’un grand prêtre qui / atteignit l’éveil sur un / iceberg. |
| data/text/txt_item.dtx/17f63774/0 | Habit de flammes rouges |
| data/text/txt_item.dtx/17f63774/1 | Résiste au feu. Une tenue de / combat qui renferme la colère / de l’empereur des flammes. |
| data/text/txt_item.dtx/17f6377e/0 | Habit du moine errant |
| data/text/txt_item.dtx/17f6377e/1 | Résiste à la glace. Une tenue / de combat où sont tissés les / sermons d’un sage de glace. |
| data/text/txt_item.dtx/17f63788/0 | Habit du dieu de foudre |
| data/text/txt_item.dtx/17f63788/1 | Résiste à la foudre. Une / tenue de combat qui renferme / la fierté du dieu de foudre. |

## Vérifications

Le test check_release.py 78 compare les 2081 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `2A918E31`, SHA-256 `d1d1cf4e494b3975311808f7406b450c6ab69656c4503e348b5b5fb9a7ae0cb3`.
- Patch de 53139 octets, SHA-256 `98f512d6b002773f0e619cdf307df886a54bab3fb5837fb4377464c3dfe342a3`.

Manifeste translations/alpha-78.json et rapport reports/build-alpha-78.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
