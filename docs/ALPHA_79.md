# Alpha 79 · Robes et tenues draconiques

Le manifeste ajoute 30 champs indexés et conserve sans modification les 2081 entrées précédentes. Total : 2111 entrées, soit 1996 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f637ce/0 | Garde de l’assassin |
| data/text/txt_item.dtx/17f637ce/1 | Résiste aux ténèbres. Une / armure portée par ceux qui / se tapissent dans l’ombre des / combats. |
| data/text/txt_item.dtx/17f637ba/0 | Robe de chaman |
| data/text/txt_item.dtx/17f637ba/1 | Résiste à la foudre. La robe / d’un devin béni par le loup de / foudre. |
| data/text/txt_item.dtx/17f637a6/0 | Robe de sorcier |
| data/text/txt_item.dtx/17f637a6/1 | Résiste au feu. La robe d’un / mage béni par le démon de / feu. |
| data/text/txt_item.dtx/17f637b0/0 | Robe d’ermite |
| data/text/txt_item.dtx/17f637b0/1 | Résiste à la glace. La robe / d’un ermite béni par le dieu / de glace. |
| data/text/txt_item.dtx/17f637ec/0 | Harnais électrique |
| data/text/txt_item.dtx/17f637ec/1 | Résiste à la foudre. Une / armure sacrée renforcée par / les coups de langue du loup / de foudre. |
| data/text/txt_item.dtx/17f637d8/0 | Harnais ardent |
| data/text/txt_item.dtx/17f637d8/1 | Résiste au feu. Une armure / sacrée qui permet de marcher / sans peine au milieu des / brasiers. |
| data/text/txt_item.dtx/17f637e2/0 | Harnais de givre |
| data/text/txt_item.dtx/17f637e2/1 | Résiste à la glace. Une / armure sacrée embrassée par / la reine des glaces. |
| data/text/txt_item.dtx/17f637f6/0 | Gardien des ténèbres |
| data/text/txt_item.dtx/17f637f6/1 | Résiste aux ténèbres. Une / armure sacrée à l’image de / celle du gardien du / purgatoire. |
| data/text/txt_item.dtx/17f63b52/0 | Tenue du dragon ascendant |
| data/text/txt_item.dtx/17f63b52/1 | Une tenue de combat / draconique conçue par un / mystérieux marchand ambulant / et son enfant. |
| data/text/txt_item.dtx/17f63b70/0 | Tenue du dragon de foudre |
| data/text/txt_item.dtx/17f63b70/1 | Une tenue de combat du / dragon de foudre. On dirait / une mascotte… |
| data/text/txt_item.dtx/17f63b5c/0 | Tenue du dragon de feu |
| data/text/txt_item.dtx/17f63b5c/1 | Une tenue de combat du / dragon de feu. Espiègle et / adorable. |
| data/text/txt_item.dtx/17f63b66/0 | Tenue du dragon de glace |
| data/text/txt_item.dtx/17f63b66/1 | Une tenue de combat du / dragon de glace. Ce serait en / fait un pyjama. |
| data/text/txt_item.dtx/17f63b7a/0 | Tenue du dragon noir |
| data/text/txt_item.dtx/17f63b7a/1 | Une tenue de combat du / dragon noir, aussi appelée « / tenue de salamandre ». |
| data/text/txt_item.dtx/17f656a1/0 | Amulette d’invocateur |
| data/text/txt_item.dtx/17f656a1/1 | Un talisman porté par / l’invocateur depuis ses années / d’apprentissage. |
| data/text/txt_item.dtx/17f656a2/0 | Bracelet du patriote |
| data/text/txt_item.dtx/17f656a2/1 | Un bracelet de métal gravé / de l’emblème de Gigant, sa / patrie. |

## Vérifications

Le test check_release.py 79 compare les 2111 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `BC406FC2`, SHA-256 `93cf80f519681f4faf3ec276a489fb02f05b3299010191d5553367f6a6c55004`.
- Patch de 53894 octets, SHA-256 `2c7638572f15e1dbb7000d785e1c1fb436d02385082f65f84638cf1ed5fe8797`.

Manifeste translations/alpha-79.json et rapport reports/build-alpha-79.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
