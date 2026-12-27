# Alpha 96 · Matériaux de Bahamut

Le manifeste ajoute 30 champs indexés et conserve sans modification les 2417 entrées précédentes. Total : 2447 entrées, soit 2332 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7aa82/0 | Âme de Bahamut |
| data/text/txt_item.dtx/17f7aa82/1 | Le cristal de l’âme de / Bahamut, dieu qui règne sur / le purgatoire. |
| data/text/txt_item.dtx/17f7aa8c/0 | Œil de Bahamut |
| data/text/txt_item.dtx/17f7aa8c/1 | L’œil divin qui refléterait le / monde entier. |
| data/text/txt_item.dtx/17f7aa96/0 | Poitrine de Bahamut |
| data/text/txt_item.dtx/17f7aa96/1 | Un minerai gratté sur la / poitrine du dieu. Il brille / faiblement. |
| data/text/txt_item.dtx/17f7aaa0/0 | Aile de Bahamut |
| data/text/txt_item.dtx/17f7aaa0/1 | La poudre d’un fragment / d’aile, si légère qu’elle / s’envole d’elle-même. |
| data/text/txt_item.dtx/17f7aaaa/0 | Dos de Bahamut |
| data/text/txt_item.dtx/17f7aaaa/1 | Un minerai prélevé sur le dos / du dieu. Il est extrêmement / lourd. |
| data/text/txt_item.dtx/17f7aab4/0 | Bras droit de Bahamut |
| data/text/txt_item.dtx/17f7aab4/1 | Le bras droit du dieu, qui / réveillerait les géants / endormis. |
| data/text/txt_item.dtx/17f7aabe/0 | Bras gauche de Bahamut |
| data/text/txt_item.dtx/17f7aabe/1 | Le bras gauche du dieu, qui / apaiserait les géants / déchaînés. |
| data/text/txt_item.dtx/17f7aac8/0 | Genou de Bahamut |
| data/text/txt_item.dtx/17f7aac8/1 | Un fragment de stèle / funéraire dressée aux pieds / du dieu. |
| data/text/txt_item.dtx/17f7aad2/0 | Queue de Bahamut |
| data/text/txt_item.dtx/17f7aad2/1 | La queue du dieu, qui / fendrait la mer de nuages / d’un seul mouvement. |
| data/text/txt_item.dtx/17f7aadc/0 | Corne de Bahamut |
| data/text/txt_item.dtx/17f7aadc/1 | La corne du dieu, qui connaît / le point le plus haut du / purgatoire. |
| data/text/txt_item.dtx/17f7aae6/0 | Forteresse de Bahamut |
| data/text/txt_item.dtx/17f7aae6/1 | Une majestueuse forteresse / bâtie pour glorifier le dieu. |
| data/text/txt_item.dtx/17f7aaf0/0 | Peau de Bahamut |
| data/text/txt_item.dtx/17f7aaf0/1 | Une peau qui aurait servi de / support aux récits / mythologiques. |
| data/text/txt_item.dtx/17f7aafa/0 | Carapace de Bahamut |
| data/text/txt_item.dtx/17f7aafa/1 | La carapace divine, couverte / de magnifiques ornements. |
| data/text/txt_item.dtx/17f7ab04/0 | Armure de Bahamut |
| data/text/txt_item.dtx/17f7ab04/1 | L’armure du dieu, marquée de / l’empreinte des terres / anciennes. |
| data/text/txt_item.dtx/17f7ab0e/0 | Cendres de Bahamut |
| data/text/txt_item.dtx/17f7ab0e/1 | Les restes du dieu, / majestueux jusque dans leurs / cendres. |

## Vérifications

Le test check_release.py 96 compare les 2447 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `F9A933DC`, SHA-256 `e26f4d658c0a7ab2407cc0f51f3ce2fbd7cabb5284d9d2f72b168d13cd454836`.
- Patch de 60732 octets, SHA-256 `05f80195855c6f5f95fe0c087c1b0d532ac97994e9c3d08939518e94230627d5`.

Manifeste translations/alpha-96.json et rapport reports/build-alpha-96.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
